from .base import QUESTION_KEY, AdapterError, DecisionAdapter, normalize_answer


class LayaAdapter(DecisionAdapter):
    """Local Laya checkpoint. The state is passed as ``{"body": state}``."""

    provider = "laya"
    default_model = "convaiinnovations/laya-multilingual"
    protocol = "local"

    def __init__(self, model=None, max_len=None):
        super().__init__(model)
        try:
            import laya
        except ImportError as exc:
            raise AdapterError(
                "The 'laya' package is required for the laya provider. "
                "Install with: pip install -r requirements-laya.txt"
            ) from exc

        self.max_len = max_len
        self.agent = laya.load(self.model)

    @classmethod
    def from_args(cls, args):
        return cls(model=args.model, max_len=args.laya_max_len)

    def config(self):
        return {**super().config(), "max_len": self.max_len}

    def predict(self, state, question):
        kwargs = {}
        if self.max_len is not None:
            kwargs["max_len"] = self.max_len

        body = self.agent.predict({"body": state}, {QUESTION_KEY: question}, **kwargs)
        return {**normalize_answer(body, question), "raw": body}
