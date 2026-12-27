# Contributing to TurkishDecisionBenchmark

For a new model, include the model identifier, provider, command and full
unfiltered public result in your pull request. Check the [leaderboard rules](README.md#leaderboard-rule)
and remove any credentials or private information before submitting.

For a case correction, include the case ID, the proposed Turkish wording and
the reason for the expected label. Use synthetic messages. Edit the source
for new pairs in `scripts/build_v03.py` and follow the [dataset workflow](README.md#dataset-workflow).
Keep dataset changes separate from model submissions because they change the
hashes used to compare runs.

Run both checks before opening a pull request.

```bash
python scripts/validate_dataset.py
python scripts/baseline_report.py
```
