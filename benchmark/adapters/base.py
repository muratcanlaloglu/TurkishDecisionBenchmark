import os
import time

import requests


QUESTION_KEY = "benchmark_question"


class AdapterError(RuntimeError):
    """The provider could not produce a usable prediction."""


class InvalidPrediction(AdapterError):
    """The provider answered, but the answer is not one of the task's classes."""


def normalize_answer(body, question):
    """Turn a Decisions-style response body into {choice, probabilities}.

    Expects ``{"answers": {QUESTION_KEY: {"choice", "probabilities"}}}``.
    The choice must be one of the task's criteria keys; probabilities are
    optional and restricted to known classes.
    """
    try:
        answer = body["answers"][QUESTION_KEY]
    except (KeyError, TypeError) as exc:
        raise AdapterError(f"Unexpected response shape: {str(body)[:300]}") from exc

    classes = list(question["criteria"])
    choice = answer.get("choice")
    if choice not in classes:
        raise InvalidPrediction(f"choice={choice!r} not in {classes}")

    probabilities = {}
    for label, value in (answer.get("probabilities") or {}).items():
        if label in classes and isinstance(value, (int, float)):
            probabilities[label] = float(value)

    return {"choice": choice, "probabilities": probabilities}


class DecisionAdapter:
    """Common interface: ``predict(state, question) -> {choice, probabilities, raw}``.

    ``protocol`` describes how the question reaches the model
    (``decisions`` API or ``local`` checkpoint).
    """

    provider = None
    default_model = None
    protocol = None

    def __init__(self, model=None):
        self.model = model or self.default_model

    @classmethod
    def from_args(cls, args):
        return cls(model=args.model)

    def config(self):
        return {"protocol": self.protocol}

    def predict(self, state, question):
        raise NotImplementedError


class HTTPAdapter(DecisionAdapter):
    """Authenticated JSON POST with retries on 429 / 5xx / network errors."""

    url = None
    api_key_env = None

    def __init__(self, api_key, model=None, timeout=60, max_retries=3):
        super().__init__(model)
        if not api_key:
            raise AdapterError(f"{self.api_key_env} is not set.")
        self.api_key = api_key
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()

    @classmethod
    def from_args(cls, args):
        api_key = args.api_key or os.getenv(cls.api_key_env)
        if not api_key:
            raise SystemExit(f"{cls.api_key_env} bulunamadı (.env veya ortam değişkeni).")
        return cls(
            api_key,
            model=args.model,
            timeout=args.timeout,
            max_retries=args.max_retries,
        )

    def post(self, payload):
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

        for attempt in range(self.max_retries + 1):
            try:
                response = self.session.post(
                    self.url, headers=headers, json=payload, timeout=self.timeout
                )
            except (requests.ConnectionError, requests.Timeout) as exc:
                if attempt == self.max_retries:
                    raise AdapterError(f"{type(exc).__name__}: {exc}") from exc
                time.sleep(2 ** attempt)
                continue

            if response.status_code == 429 or response.status_code >= 500:
                if attempt < self.max_retries:
                    retry_after = response.headers.get("Retry-After", "")
                    delay = float(retry_after) if retry_after.isdigit() else 2 ** attempt
                    time.sleep(delay)
                    continue

            if not response.ok:
                raise AdapterError(f"HTTP {response.status_code}: {response.text[:300]}")

            try:
                return response.json()
            except ValueError as exc:
                raise AdapterError(f"Non-JSON response: {response.text[:300]}") from exc

        raise AdapterError("Retries exhausted.")


class DecisionsAPIAdapter(HTTPAdapter):
    """Hosted System One / Decisions APIs (Liquid, OpenRouter) sharing one schema."""

    protocol = "decisions"

    def predict(self, state, question):
        body = self.post({
            "model": self.model,
            "state": state,
            "questions": {QUESTION_KEY: question},
        })
        return {**normalize_answer(body, question), "raw": body}
