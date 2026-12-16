from .base import QUESTION_KEY, AdapterError, DecisionAdapter, normalize_answer


def _plain(text):
    """GLiNER treats parentheses as prompt markers, so descriptions cannot keep them."""
    return text.replace("(", " ").replace(")", " ")


class GLiNERDecideAdapter(DecisionAdapter):
    """Local GLiNER2.5 multi-Decide checkpoint. One exclusive label, no API call."""

    provider = "gliner"
    default_model = "fastino/GLiNER2.5-multi-Decide"
    protocol = "local"

    def __init__(self, model=None, device=None):
        super().__init__(model)
        try:
            from gliner2.classification import ClassificationSchema, Classifier
        except ImportError as exc:
            raise AdapterError(
                "gliner2 and torch are required for the gliner provider. "
                "Install with: pip install -r requirements-gliner.txt"
            ) from exc

        # The scorer keeps some tensors on CPU, so an MPS device raises at predict time.
        self.device = device if device in ("cpu", "cuda") else "cpu"
        self._schema_cls = ClassificationSchema
        try:
            self.engine = Classifier.from_pretrained(self.model, device=self.device).eval()
        except Exception as exc:
            raise AdapterError(f"Could not load {self.model}: {exc}") from exc

    @classmethod
    def from_args(cls, args):
        return cls(model=args.model, device=args.device)

    def config(self):
        return {**super().config(), "device": self.device}

    def predict(self, state, question):
        schema = self._schema_cls().single(
            QUESTION_KEY,
            {key: _plain(text) for key, text in question["criteria"].items()},
            instruction=_plain(question["instructions"]),
        )
        result = self.engine.classify(state, schema)
        choice = result.value(QUESTION_KEY)
        probabilities = {
            key: float(value)
            for key, value in result.probabilities(QUESTION_KEY).items()
        }
        body = {
            "answers": {
                QUESTION_KEY: {"choice": choice, "probabilities": probabilities},
            }
        }
        return {**normalize_answer(body, question), "raw": body}
