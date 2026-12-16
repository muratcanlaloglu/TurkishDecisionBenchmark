import re
from collections import Counter

from ..dataset import load_cases, load_tasks
from .base import AdapterError, DecisionAdapter

CLAUSE_SPLIT = re.compile(r"[.;:!?]|\b(?:ama|fakat|ancak|yani|sonra)\b")
WORD = re.compile(r"\w+")
STEM_LEN = 5
STOPWORDS = {
    "ve", "veya", "ile", "bir", "bu", "şu", "o", "de", "da", "ki", "mi", "mı", "mu", "mü",
    "için", "gibi", "çok", "daha", "en", "ne", "ya", "hiç", "her", "şey", "olarak",
    "kullanıcı", "kullanıcının", "istiyor", "yukarıdakilerin", "hiçbiri",
}


def tr_lower(text):
    return text.replace("I", "ı").replace("İ", "i").lower()


def stems(text):
    return {w[:STEM_LEN] for w in WORD.findall(tr_lower(text)) if w not in STOPWORDS}


def overlap_scores(text, question):
    """Shared 5-char stems between the text and each class description (no hand lexicon)."""
    text_stems = stems(text)
    scores = {}
    for label, description in question["criteria"].items():
        class_stems = stems(f"{label.replace('_', ' ')} {description}")
        scores[label] = len(text_stems & class_stems) / max(len(class_stems), 1) ** 0.5
    return scores


def pick(scores, classes):
    best = max(scores.values())
    return next(c for c in classes if scores[c] == best)


class BaselineAdapter(DecisionAdapter):
    """Reference baselines that never call a model.

    - ``majority``: most frequent scored label per task in the evaluated dataset
    - ``overlap``: stem overlap between state and class descriptions (dataset-agnostic)
    - ``last_clause`` / ``first_clause``: overlap on the last / first clause that hits;
      together they catch answer-position shortcuts
    """

    provider = "baseline"
    default_model = "overlap"
    protocol = "baseline"
    MODELS = ("majority", "overlap", "last_clause", "first_clause")

    def __init__(self, model=None, cases=None, tasks=None):
        super().__init__(model)
        if self.model not in self.MODELS:
            raise AdapterError(f"Unknown baseline {self.model!r}; choose from {self.MODELS}")
        cases = load_cases() if cases is None else cases
        tasks = load_tasks() if tasks is None else tasks
        counts = {}
        for case in cases:
            if case.get("scored", True) and case["task_id"] in tasks:
                key = frozenset(tasks[case["task_id"]]["criteria"])
                counts.setdefault(key, Counter())[case["expected"]] += 1
        self.majority = {k: c.most_common(1)[0][0] for k, c in counts.items()}

    @classmethod
    def from_args(cls, args):
        return cls(model=args.model, cases=load_cases(args.dataset), tasks=load_tasks(args.tasks))

    def predict(self, state, question):
        classes = list(question["criteria"])

        if self.model == "majority":
            choice = self.majority.get(frozenset(classes), classes[0])
        elif self.model == "overlap":
            choice = pick(overlap_scores(state, question), classes)
        else:
            choice = self._clause(state, question, last=self.model == "last_clause")

        return {"choice": choice, "probabilities": {}, "raw": {"baseline": self.model}}

    @staticmethod
    def _clause(state, question, last):
        clauses = [c for c in CLAUSE_SPLIT.split(state) if c and c.strip()]
        for clause in reversed(clauses) if last else clauses:
            scores = overlap_scores(clause, question)
            if any(scores.values()):
                return pick(scores, list(question["criteria"]))
        return pick(overlap_scores(state, question), list(question["criteria"]))
