from .base import DecisionsAPIAdapter


class OpenRouterDecisionAdapter(DecisionsAPIAdapter):
    """Any model on the OpenRouter Decisions API."""

    provider = "openrouter"
    default_model = "typesafe/jev-1.14"
    api_key_env = "OPENROUTER_API_KEY"
    url = "https://openrouter.ai/api/alpha/decisions"
