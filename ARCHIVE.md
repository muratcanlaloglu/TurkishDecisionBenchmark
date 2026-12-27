# TurkishDecisionBenchmark v0.2 archive

[Back to v0.3](README.md) · [Cases](dataset/v0.2/public.jsonl) · [Results](results/v0.2)

396 total cases · 354 scored · 42 ambiguous controls · 8 domains

These historical runs use a different denominator. Some endpoints are no longer available.

| Rank | Model | Correct | Accuracy | Group consistency |
| ---: | :--- | ---: | ---: | ---: |
| 1 | `google/gemini-decision-2` | 351/354 | 99.15% | 97.10% |
| 2 | `google/gemini-decision-1` | 348/354 | 98.31% | 92.75% |
| 3 | `nace-ai/drex-max-v2` | 345/354 | 97.46% | 89.86% |
| 4 | `liquid/d1.3-ultra` | 344/354 | 97.18% | 89.86% |
| 5 | `baseten/bison-1` | 344/354 | 97.18% | 89.86% |
| 6 | `liquid/d1-ultra` | 343/354 | 96.89% | 91.30% |
| 7 | `liquid/d1.2-ultra` | 343/354 | 96.89% | 89.86% |
| 8 | `baseten/mammoth-1` | 343/354 | 96.89% | 88.41% |
| 9 | `nace-ai/drex-max-finance` | 343/354 | 96.89% | 88.41% |
| 10 | `morph/reflex` | 342/354 | 96.61% | 86.96% |
| 11 | `perplexity/pplx-decider-v1.2` | 341/354 | 96.33% | 88.41% |
| 12 | `heygen/heygen-decision-1-turbo` | 341/354 | 96.33% | 86.96% |
| 13 | `perplexity/pplx-decider-v1.1-27b` | 341/354 | 96.33% | 85.51% |
| 14 | `subquadratic/subq-snap-1.3` | 340/354 | 96.05% | 88.41% |
| 15 | `openai/gpt-6-luna-decisions` | 340/354 | 96.05% | 86.96% |
| 16 | `liquid/d1.3` | 340/354 | 96.05% | 85.51% |
| 17 | `liquid/d1.2` | 340/354 | 96.05% | 85.51% |
| 18 | `baseten/groundhog-1` | 340/354 | 96.05% | 85.51% |
| 19 | `nace-ai/drex-max` | 340/354 | 96.05% | 85.51% |
| 20 | `typesafe/jev-1.16` | 339/354 | 95.76% | 85.51% |
| 21 | `heygen/heygen-decision-1` | 338/354 | 95.48% | 85.51% |
| 22 | `liquid/d1.1` | 337/354 | 95.20% | 85.51% |
| 23 | `perplexity/guardian-1-decider` | 337/354 | 95.20% | 84.06% |
| 24 | `inception/mercury-decide` | 337/354 | 95.20% | 82.61% |
| 25 | `microsoft/microsoft-decision-1.1` | 333/354 | 94.07% | 84.06% |
| 26 | `microsoft/microsoft-decision-1` | 332/354 | 93.79% | 84.06% |
| 27 | `cloudflare/clef` | 332/354 | 93.79% | 76.81% |
| 28 | `levanto/sage2` | 330/354 | 93.22% | 78.26% |
| 29 | `respan/span-02` | 330/354 | 93.22% | 76.81% |
| 30 | `typesafe/jev-1.14` | 328/354 | 92.66% | 82.61% |
| 31 | `celeris/celeris-1.1-decision` | 327/354 | 92.37% | 79.71% |
| 32 | `scaledown/classify-1` | 325/354 | 91.81% | 79.71% |
| 33 | `baseten/elephant-1` | 324/354 | 91.53% | 76.81% |
| 34 | `cloudflare/clef-2` | 318/354 | 89.83% | 72.46% |
| 35 | `LiquidAI/d1` | 317/354 | 89.55% | 66.67% |
| 36 | `nvidia/nemotron-3.5-decision-8b` | 312/354 | 88.14% | 71.01% |
| 37 | `parallel/decisions-fast` | 304/354 | 85.88% | 65.22% |
| 38 | `perplexity/pplx-decider-flash-v1.2` | 303/354 | 85.59% | 68.12% |
| 39 | `cloudflare/clef-flash` | 300/354 | 84.75% | 63.77% |
| 40 | `upstage/solar-decide` | 297/354 | 83.90% | 56.52% |
| 41 | `nace-ai/drex-v2.0` | 296/354 | 83.62% | 59.42% |
| 42 | `cloudflare/clef-omni` | 291/354 | 82.20% | 57.97% |
| 43 | `nace-ai/drex-v1.5` | 290/354 | 81.92% | 60.87% |
| 44 | `togethercomputer/tev1-4b-experimental` | 277/354 | 78.25% | 56.52% |
| 45 | `jaredpalmer/kev-4b` | 267/354 | 75.42% | 52.17% |
| 46 | `upstage/solar-decide-flash` | 232/354 | 65.54% | 27.54% |
| 47 | `baseten/joey-1` | 212/354 | 59.89% | 24.64% |
| 48 | `fastino/GLiNER2.5-multi-Decide` | 153/354 | 43.22% | 7.25% |
| 49 | `convaiinnovations/laya-multilingual` | 123/354 | 34.75% | 5.80% |
| 50 | `SupersonicLabs/Julia-1` | 107/354 | 30.23% | 1.45% |
| 51 | `LiquidAI/d1-omni-600M` | 102/354 | 28.81% | 0.00% |

## Availability during the v0.3 run

OpenRouter returned no endpoint for the following model IDs. They have been
removed from the active presets. Their historical results are preserved above.

- `togethercomputer/tev1-4b-experimental`
- `nace-ai/drex-v1.5`
- `nace-ai/drex-v2.0`
- `nace-ai/drex-max`
- `nace-ai/drex-max-finance`
- `perplexity/pplx-decider-v1.1-27b`
- `liquid/d1.1`
- `liquid/d1.2-ultra`
- `inception/mercury-decide`

`scaledown/classify-1` returned HTTP 504. Its preset remains available for retry.
The direct Liquid endpoint and four local checkpoints were not run for this release.
