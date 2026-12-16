from .base import AdapterError, DecisionAdapter, InvalidPrediction
from .baselines import BaselineAdapter
from .d1 import D1OmniAdapter
from .gliner import GLiNERDecideAdapter
from .julia import JuliaAdapter
from .laya import LayaAdapter
from .liquid import LiquidAdapter
from .openrouter import OpenRouterDecisionAdapter

ADAPTERS = {
    cls.provider: cls
    for cls in (
        LiquidAdapter,
        OpenRouterDecisionAdapter,
        LayaAdapter,
        JuliaAdapter,
        D1OmniAdapter,
        GLiNERDecideAdapter,
        BaselineAdapter,
    )
}

__all__ = [
    "ADAPTERS",
    "AdapterError",
    "D1OmniAdapter",
    "GLiNERDecideAdapter",
    "DecisionAdapter",
    "InvalidPrediction",
    "JuliaAdapter",
    "LayaAdapter",
    "LiquidAdapter",
    "OpenRouterDecisionAdapter",
]
