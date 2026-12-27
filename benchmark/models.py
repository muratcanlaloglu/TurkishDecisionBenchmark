import os

from .dataset import ROOT

PRESETS = {
    "liquid-d1-free": ("liquid", "d1:free"),
    "jev-1.14": ("openrouter", "typesafe/jev-1.14"),
    "kev-4b": ("openrouter", "jaredpalmer/kev-4b"),
    "solar-decide": ("openrouter", "upstage/solar-decide"),
    "solar-decide-flash": ("openrouter", "upstage/solar-decide-flash"),
    "clef-flash": ("openrouter", "cloudflare/clef-flash"),
    "clef": ("openrouter", "cloudflare/clef"),
    "tev1-4b": ("openrouter", "togethercomputer/tev1-4b-experimental"),
    "microsoft-decision-1": ("openrouter", "microsoft/microsoft-decision-1"),
    "drex-v1.5": ("openrouter", "nace-ai/drex-v1.5"),
    "drex-v2.0": ("openrouter", "nace-ai/drex-v2.0"),
    "drex-max": ("openrouter", "nace-ai/drex-max"),
    "decider-v1.1-27b": ("openrouter", "perplexity/pplx-decider-v1.1-27b"),
    "decider-v1.2": ("openrouter", "perplexity/pplx-decider-v1.2"),
    "decider-flash-v1.2": ("openrouter", "perplexity/pplx-decider-flash-v1.2"),
    "gpt-6-luna-decisions": ("openrouter", "openai/gpt-6-luna-decisions"),
    "classify-1": ("openrouter", "scaledown/classify-1"),
    "d1-ultra": ("openrouter", "liquid/d1-ultra"),
    "span-02": ("openrouter", "respan/span-02"),
    "joey-1": ("openrouter", "baseten/joey-1"),
    "d1.1": ("openrouter", "liquid/d1.1"),
    "mammoth-1": ("openrouter", "baseten/mammoth-1"),
    "elephant-1": ("openrouter", "baseten/elephant-1"),
    "clef-omni": ("openrouter", "cloudflare/clef-omni"),
    "mercury-decide": ("openrouter", "inception/mercury-decide"),
    "reflex": ("openrouter", "morph/reflex"),
    "bison-1": ("openrouter", "baseten/bison-1"),
    "groundhog-1": ("openrouter", "baseten/groundhog-1"),
    "gemini-decision-1": ("openrouter", "google/gemini-decision-1"),
    "heygen-decision-1": ("openrouter", "heygen/heygen-decision-1"),
    "heygen-decision-1-turbo": ("openrouter", "heygen/heygen-decision-1-turbo"),
    "d1.2": ("openrouter", "liquid/d1.2"),
    "d1.2-ultra": ("openrouter", "liquid/d1.2-ultra"),
    "d1.3-ultra": ("openrouter", "liquid/d1.3-ultra"),
    "microsoft-decision-1.1": ("openrouter", "microsoft/microsoft-decision-1.1"),
    "drex-max-finance": ("openrouter", "nace-ai/drex-max-finance"),
    "decisions-fast": ("openrouter", "parallel/decisions-fast"),
    "clef-2": ("openrouter", "cloudflare/clef-2"),
    "gemini-decision-2": ("openrouter", "google/gemini-decision-2"),
    "d1.3": ("openrouter", "liquid/d1.3"),
    "drex-max-v2": ("openrouter", "nace-ai/drex-max-v2"),
    "nemotron-decision-8b": ("openrouter", "nvidia/nemotron-3.5-decision-8b"),
    "celeris-1.1": ("openrouter", "celeris/celeris-1.1-decision"),
    "sage2": ("openrouter", "levanto/sage2"),
    "guardian-1-decider": ("openrouter", "perplexity/guardian-1-decider"),
    "subq-snap-1.3": ("openrouter", "subquadratic/subq-snap-1.3"),
    "jev-1.16": ("openrouter", "typesafe/jev-1.16"),
    "laya-multilingual": ("laya", "convaiinnovations/laya-multilingual"),
    "julia-1": ("julia", "SupersonicLabs/Julia-1"),
    "d1-omni-600m": ("d1", "LiquidAI/d1-omni-600M"),
    "gliner-multi-decide": ("gliner", "fastino/GLiNER2.5-multi-Decide"),
    "baseline-majority": ("baseline", "majority"),
    "baseline-overlap": ("baseline", "overlap"),
    "baseline-last-clause": ("baseline", "last_clause"),
    "baseline-first-clause": ("baseline", "first_clause"),
}


def load_dotenv(path=ROOT / ".env"):
    """Minimal KEY=VALUE loader; real environment variables take precedence."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip().removeprefix("export ").strip()
        value = value.strip().strip("'\"")
        if key and value and key not in os.environ:
            os.environ[key] = value
