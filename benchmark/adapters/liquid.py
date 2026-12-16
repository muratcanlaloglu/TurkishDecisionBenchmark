from .base import DecisionsAPIAdapter


class LiquidAdapter(DecisionsAPIAdapter):
    provider = "liquid"
    default_model = "d1:free"
    api_key_env = "LIQUID_API_KEY"
    url = "https://api.liquid.ai/decisions/v1/systemone"
