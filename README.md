---
title: TurkishDecisionBenchmark
emoji: 🏆
colorFrom: red
colorTo: indigo
sdk: gradio
sdk_version: 6.29.0
app_file: app.py
pinned: false
short_description: Turkish typed-decision / classification model leaderboard
---

# TurkishDecisionBenchmark

**396 Total Cases · 354 Scored · 42 Ambiguous · 8 Domains**

[![Hugging Face Space](https://img.shields.io/badge/🤗%20Hugging%20Face-Live%20leaderboard-FFD21E)](https://huggingface.co/spaces/muratcanlaloglu/TurkishDecisionBenchmark) [![Dataset](https://img.shields.io/badge/v0.2-396%20cases-3953a4)](dataset/v0.2/public.jsonl)

**TurkishDecisionBenchmark (TDB)** is a benchmark for typed decision /
classification models on difficult Turkish language understanding. Each case is
a Turkish customer message paired with a typed `choice` question. Scored cases
have one gold answer. Ambiguous controls allow multiple valid answers and are
excluded from headline accuracy.

## Leaderboard snapshot

Top five of 51 models on the v0.2 public split. Four baseline runs are excluded from the leaderboard. [Explore all models and errors](https://huggingface.co/spaces/muratcanlaloglu/TurkishDecisionBenchmark).

| Rank | Model | Accuracy | Group consistency |
| ---: | :--- | ---: | ---: |
| 1 | `google/gemini-decision-2` | 99.15% | 97.10% |
| 2 | `google/gemini-decision-1` | 98.31% | 92.75% |
| 3 | `nace-ai/drex-max-v2` | 97.46% | 89.86% |
| 4 | `liquid/d1.3-ultra` | 97.18% | 89.86% |
| 5 | `baseten/bison-1` | 97.18% | 89.86% |

[Run a model](#installation) · [Contribute](CONTRIBUTING.md) · [Cite this benchmark](CITATION.cff)

## v0.2 (current)

- 396 cases: 354 scored + 42 deliberately ambiguous, unscored controls
- 8 domains: e-commerce, banking, subscription, telecom, shipping, health (admin),
  public services, travel — 22 domain tasks + 2 shared tasks (urgency, which of two items)
- 10 phenomena, 32–38 scored cases each (see below)
- 69 contrast groups (minimal edits of one message that flip the answer) covering 195 cases
- Decisive span balanced across the message: start 110, middle 98, end 113, n/a 33
- Difficulty (scored): easy 28, medium 144, hard 182
- Label balance: in every task the most frequent label is at most 2× the least frequent

SHA-256 (both are checked before a result is admitted to the leaderboard):

```text
dataset/v0.2/public.jsonl  d2be12688bd957bdce7573440c9d5f3caa04bdb9e6985fab5583e433967e848c
dataset/v0.2/tasks.json    88627dddf653f51ef707d4e704e545422ad4780cfab195fbfb0c13c306662846
```

### Shortcut resistance

Every case set was rewritten until no surface rule can solve it. The acceptance
gate (`scripts/baseline_report.py`) requires the overlap, last-clause and
first-clause baselines to stay at or below 45% overall and 55% per category.

| Baseline | Accuracy | Group consistency |
|---|---|---|
| majority | 28% | 0% |
| overlap (message ↔ option words) | 30% | 1% |
| last_clause | 30% | 0% |
| first_clause | 29% | 3% |

### Categories

| Category | Focus |
|---|---|
| negation | Polarity, double negation, *ne … ne* |
| correction | Latest intent after self-correction |
| implicit_intent | Indirect requests, stated consequences |
| temporal_reasoning | Resolved past problem vs current one |
| conditional | *-sA / -sAydI*, conditions met or not by other facts |
| reported_speech | Someone else's words vs the writer's intent |
| numeric_date | Date / amount / count arithmetic |
| distractor | Words pointing to wrong options |
| coreference_scope | Which item, whose request, quantifier scope |
| noisy_turkish | ASCII, typos, colloquial spelling |
| ambiguous | Multi-valid controls; unscored |

### Review status

All v0.2 cases are **draft**: written by the authors, then labelled blind by an
independent LLM annotator (`dataset/v0.2/annotations/llm/grok.csv`), which agreed
on 352/354 scored cases (κ = 0.99); both disagreements were rewritten. Model labels
never mark a case as reviewed. Human review is pending
(`dataset/v0.2/annotations/<name>.csv`, see [Dataset workflow](#dataset-workflow)).

Known limitation: a strong general-purpose LLM solves almost every case. Real runs
separate the decision models from each other and from the surface baselines
(best baseline 29.9%).

## Installation

API models + leaderboard:

```bash
pip install -r requirements.txt
```

Local models (optional):

```bash
pip install -r requirements-laya.txt   # Laya
pip install -r requirements-d1.txt     # d1-omni-600M (local, no API key)
pip install -r requirements-gliner.txt  # GLiNER2.5-multi-Decide (local, no API key)
bash scripts/setup_julia.sh            # Julia-1 → models/Julia-1 (Python 3.11+, ~550 MiB)
```

API keys go in `.env` (git-ignored; `runner.py` loads it automatically):

```bash
cp .env.example .env
```

## Run benchmark

### Presets

| Preset | Provider | Model | Interface |
|---|---|---|---|
| `liquid-d1-free` | liquid | `LiquidAI/d1` (`d1:free`) | decisions |
| `jev-1.14` | openrouter | `typesafe/jev-1.14` | decisions |
| `kev-4b` | openrouter | `jaredpalmer/kev-4b` | decisions |
| `solar-decide` | openrouter | `upstage/solar-decide` | decisions |
| `solar-decide-flash` | openrouter | `upstage/solar-decide-flash` | decisions |
| `clef-flash` | openrouter | `cloudflare/clef-flash` | decisions |
| `clef` | openrouter | `cloudflare/clef` | decisions |
| `tev1-4b` | openrouter | `togethercomputer/tev1-4b-experimental` | decisions |
| `microsoft-decision-1` | openrouter | `microsoft/microsoft-decision-1` | decisions |
| `drex-v1.5` | openrouter | `nace-ai/drex-v1.5` | decisions |
| `drex-v2.0` | openrouter | `nace-ai/drex-v2.0` | decisions |
| `drex-max` | openrouter | `nace-ai/drex-max` | decisions |
| `decider-v1.1-27b` | openrouter | `perplexity/pplx-decider-v1.1-27b` | decisions |
| `decider-v1.2` | openrouter | `perplexity/pplx-decider-v1.2` | decisions |
| `decider-flash-v1.2` | openrouter | `perplexity/pplx-decider-flash-v1.2` | decisions |
| `gpt-6-luna-decisions` | openrouter | `openai/gpt-6-luna-decisions` | decisions |
| `classify-1` | openrouter | `scaledown/classify-1` | decisions |
| `d1-ultra` | openrouter | `liquid/d1-ultra` | decisions |
| `span-02` | openrouter | `respan/span-02` | decisions |
| `joey-1` | openrouter | `baseten/joey-1` | decisions |
| `d1.1` | openrouter | `liquid/d1.1` | decisions |
| `mammoth-1` | openrouter | `baseten/mammoth-1` | decisions |
| `elephant-1` | openrouter | `baseten/elephant-1` | decisions |
| `clef-omni` | openrouter | `cloudflare/clef-omni` | decisions |
| `mercury-decide` | openrouter | `inception/mercury-decide` | decisions |
| `reflex` | openrouter | `morph/reflex` | decisions |
| `bison-1` | openrouter | `baseten/bison-1` | decisions |
| `groundhog-1` | openrouter | `baseten/groundhog-1` | decisions |
| `gemini-decision-1` | openrouter | `google/gemini-decision-1` | decisions |
| `heygen-decision-1` | openrouter | `heygen/heygen-decision-1` | decisions |
| `heygen-decision-1-turbo` | openrouter | `heygen/heygen-decision-1-turbo` | decisions |
| `d1.2` | openrouter | `liquid/d1.2` | decisions |
| `d1.2-ultra` | openrouter | `liquid/d1.2-ultra` | decisions |
| `d1.3-ultra` | openrouter | `liquid/d1.3-ultra` | decisions |
| `microsoft-decision-1.1` | openrouter | `microsoft/microsoft-decision-1.1` | decisions |
| `drex-max-finance` | openrouter | `nace-ai/drex-max-finance` | decisions |
| `decisions-fast` | openrouter | `parallel/decisions-fast` | decisions |
| `clef-2` | openrouter | `cloudflare/clef-2` | decisions |
| `gemini-decision-2` | openrouter | `google/gemini-decision-2` | decisions |
| `d1.3` | openrouter | `liquid/d1.3` | decisions |
| `drex-max-v2` | openrouter | `nace-ai/drex-max-v2` | decisions |
| `nemotron-decision-8b` | openrouter | `nvidia/nemotron-3.5-decision-8b` | decisions |
| `celeris-1.1` | openrouter | `celeris/celeris-1.1-decision` | decisions |
| `sage2` | openrouter | `levanto/sage2` | decisions |
| `guardian-1-decider` | openrouter | `perplexity/guardian-1-decider` | decisions |
| `subq-snap-1.3` | openrouter | `subquadratic/subq-snap-1.3` | decisions |
| `jev-1.16` | openrouter | `typesafe/jev-1.16` | decisions |
| `laya-multilingual` | laya | `convaiinnovations/laya-multilingual` | local |
| `julia-1` | julia | `SupersonicLabs/Julia-1` | local |
| `d1-omni-600m` | d1 | `LiquidAI/d1-omni-600M` | local (no API) |
| `gliner-multi-decide` | gliner | `fastino/GLiNER2.5-multi-Decide` | local (no API) |
| `baseline-majority` / `-overlap` / `-last-clause` / `-first-clause` | baseline | — | baseline (offline reference) |

```bash
python runner.py --preset kev-4b
python runner.py --provider openrouter --model <any-decisions-model>
python scripts/run_all.py                       # all presets with an available key
python scripts/run_all.py kev-4b solar-decide -- --limit 5   # smoke test, goes to results/v0.2/partial/
```

The Liquid free endpoint is slow; raise `--timeout` above 60 if you see read timeouts.
Failed calls count as incorrect. `--retry-errors results/v0.2/<file>.json` reruns only
the failed cases of a finished run and merges them back in.

Only models that answer `choice` questions are benchmarked. Respan Span-01 / Span-01 Lite
accept only yes/no (`noul`) behavior questions and are therefore not included.

### d1-omni-600M

[LiquidAI/d1-omni-600M](https://huggingface.co/LiquidAI/d1-omni-600M) runs on the machine
that starts `runner.py`. It does not call the Liquid Decisions API, so this preset
has no API cost. The hosted `liquid-d1-free` preset is unchanged.

```bash
python runner.py --preset d1-omni-600m
```

### GLiNER2.5-multi-Decide

[fastino/GLiNER2.5-multi-Decide](https://huggingface.co/fastino/GLiNER2.5-multi-Decide)
is a local multilingual classifier. Each case is one exclusive label, with the
task instruction as the prompt and the option descriptions as label text.
Parentheses in those texts are removed first, because GLiNER treats them as
prompt markers.

```bash
python runner.py --preset gliner-multi-decide
```

### Laya options

```bash
python runner.py \
  --provider laya \
  --model convaiinnovations/laya-multilingual \
  --laya-max-len 8192
```

### Runner options

| Flag | Meaning |
|---|---|
| `--version` | Benchmark version (default `0.2`) |
| `--category`, `--difficulty`, `--limit N` | Partial run; written to `.../partial/` (git-ignored, never on the leaderboard) |
| `--scored-only` | Skip the ambiguous controls (they run by default so ambiguous metrics are reported) |
| `--timeout`, `--max-retries` | HTTP providers; 429 / 5xx / network errors are retried with backoff |
| `--retry-errors FILE` | Rerun only the failed cases of a result file and merge them back in |
| `--delay S` | Wait S seconds between cases (rate-limited endpoints) |
| `--julia-path`, `--device` | Julia-1 checkpoint path (default `models/Julia-1`). `--device` is `cpu` / `cuda` / `mps` for Julia and d1-omni |
| `--output` | Custom output path |

Results go to `results/v0.2/<provider>__<model>.json`.

Every provider implements the same adapter interface
(`benchmark/adapters/base.py`): `predict(state, question) -> {choice, probabilities, raw}`.
A choice outside the task's classes is recorded as an `invalid_prediction` error.

## Metrics

- **Accuracy** over all scored cases. API errors and invalid labels stay in the
  denominator and count as incorrect.
- **Group consistency**: share of contrast groups where every variant is correct.
- **High-confidence error rate**: wrong answers with `p >= 0.90`, divided by scored cases.
- **Mean gold p**: mean probability assigned to the gold label (answered cases).
- **Ambiguous valid-choice rate** and **ambiguous mean max-probability**
  (overconfidence on cases without a single correct answer).
- Breakdowns by category, domain and difficulty.

## Leaderboard Space

The [live leaderboard](https://huggingface.co/spaces/muratcanlaloglu/TurkishDecisionBenchmark) runs on Gradio.

`app.py` reads committed JSON result files and displays:

- 🏆 Overall leaderboard (accuracy → group consistency → high-conf error → mean gold p)
- 🧩 Category, 🗂️ domain and 🔥 difficulty breakdowns
- 🔎 Per-model error explorer
- ℹ️ Methodology and excluded result files

The Space does **not** expose or consume private API keys for public visitors.
Benchmark runs are executed with `runner.py`, then the produced result JSON is
committed under `results/v0.2/`.

### Leaderboard rule

A result file is shown only if it matches the benchmark version, the public
split, the dataset **and** tasks SHA-256, is unfiltered, and covers all scored
cases. Everything else is listed as "excluded" in the Methodology tab.
Results from an older case set are not comparable and must not be committed.

## Dataset workflow

Cases live in `scripts/v02_cases/<domain>.py`; the JSONL is generated — do not edit it.

```bash
python scripts/build_v02.py                 # → dataset/v0.2/public.jsonl
python scripts/validate_dataset.py          # schema, labels, groups, balance
python scripts/baseline_report.py           # shortcut baselines + acceptance gate

# one module on its own
python scripts/build_v02.py --module travel --out /tmp/travel.jsonl
python scripts/validate_dataset.py --dataset /tmp/travel.jsonl
python scripts/baseline_report.py --dataset /tmp/travel.jsonl
```

Blind human annotation:

```bash
python scripts/annotation.py export --annotator <name>    # shuffled sheet, no gold labels
# fill `etiket` (option number or key, `?` if unsure), `dogal_degil`, `not`
python scripts/annotation.py compare --annotator <name>   # agreement, kappa, disagreements
python scripts/build_v02.py                               # merges labels, marks cases reviewed
```

Changing any case changes the dataset SHA-256; rerun the baselines and models afterwards.

## Development roadmap

### v0.2 remaining
- Human review of a sample (or all) cases; adjudicate disagreements
- Real model runs to check for a ceiling effect
- Hidden evaluation split (~1/3, git-ignored)

### v0.3
- Task gaps found while writing v0.2 (add-on service cancellation, delivered-to-neighbour,
  grandchild / in-law patients, delay that will cause a missed connection)
- Longer, multi-turn contexts
- Brier score / ECE calibration metrics
- Repeated-run variance
