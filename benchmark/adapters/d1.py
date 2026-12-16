from .base import QUESTION_KEY, AdapterError, DecisionAdapter, normalize_answer


def pick_device(torch, device):
    if device:
        return device
    if torch.cuda.is_available():
        return "cuda"
    mps = getattr(torch.backends, "mps", None)
    if mps is not None and mps.is_available():
        return "mps"
    return "cpu"


class D1OmniAdapter(DecisionAdapter):
    """Local Liquid d1-omni checkpoint. Text decisions via system_one; no API call."""

    provider = "d1"
    default_model = "LiquidAI/d1-omni-600M"
    protocol = "local"

    def __init__(self, model=None, device=None):
        super().__init__(model)
        try:
            import torch
            from transformers import AutoModel
        except ImportError as exc:
            raise AdapterError(
                "transformers and torch are required for the d1 provider. "
                "Install with: pip install -r requirements-d1.txt"
            ) from exc

        self.device = pick_device(torch, device)
        dtype = torch.float32 if self.device == "cpu" else torch.float16
        try:
            self.engine = AutoModel.from_pretrained(
                self.model, trust_remote_code=True, dtype=dtype
            ).to(self.device)
        except Exception as exc:
            raise AdapterError(f"Could not load {self.model}: {exc}") from exc
        self.engine.eval()
        self.dtype = str(dtype).removeprefix("torch.")

    @classmethod
    def from_args(cls, args):
        return cls(model=args.model, device=args.device)

    def config(self):
        return {**super().config(), "device": self.device, "dtype": self.dtype}

    def predict(self, state, question):
        body = self.engine.system_one(state, {QUESTION_KEY: question})
        return {**normalize_answer(body, question), "raw": body}
