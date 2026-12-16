from pathlib import Path

from ..dataset import ROOT
from .base import QUESTION_KEY, AdapterError, DecisionAdapter, normalize_answer

DEFAULT_JULIA_PATH = ROOT / "models" / "Julia-1"


class JuliaAdapter(DecisionAdapter):
    """Local SupersonicLabs Julia-1 checkpoint (``scripts/setup_julia.sh``)."""

    provider = "julia"
    default_model = "SupersonicLabs/Julia-1"
    protocol = "local"

    def __init__(self, model=None, path=None, device="cpu", max_len=8192, head_len=512):
        super().__init__(model)
        self.path = Path(path or DEFAULT_JULIA_PATH)
        self.device = device
        self.max_len = max_len
        self.head_len = head_len

        if not (self.path / "julia_config.json").exists():
            raise AdapterError(
                f"Julia-1 checkpoint not found at {self.path}. Run: bash scripts/setup_julia.sh"
            )
        try:
            from julia import load_model
        except ImportError as exc:
            raise AdapterError(
                "The 'julia' package is not installed. Run: bash scripts/setup_julia.sh"
            ) from exc

        self.engine = load_model(
            str(self.path),
            device=device,
            strict_encoding=True,
            max_length=max_len,
            head_length=head_len,
        )

    @classmethod
    def from_args(cls, args):
        return cls(model=args.model, path=args.julia_path, device=args.device or "cpu")

    def config(self):
        return {
            **super().config(),
            "device": self.device,
            "max_length": self.max_len,
            "head_length": self.head_len,
            "strict_encoding": True,
        }

    def predict(self, state, question):
        body = self.engine.predict(state=state, questions={QUESTION_KEY: question})
        return {**normalize_answer(body, question), "raw": body}
