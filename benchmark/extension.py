"""Validated, resumable extension of an existing v0.2 public run."""
import json

from .dataset import BENCHMARK_NAME, load_cases, sha256_file, version_paths

FIELDS = ("id", "state", "task_id", "expected", "valid_answers", "scored",
          "group_id", "category", "domain", "difficulty")


def validate_records(cases, records):
    if len(records) != len(cases):
        raise ValueError("Incomplete case coverage")
    for case, record in zip(cases, records):
        if any(record.get(k) != case.get(k) for k in FIELDS):
            raise ValueError(f"Case mismatch at {case['id']}")
        if not record.get("error") and not record.get("predicted"):
            raise ValueError(f"Missing prediction at {case['id']}")


def prepare(path, adapter, cases):
    source, tasks = version_paths("0.2")
    if sha256_file(tasks) != sha256_file(version_paths("0.3")[1]):
        raise ValueError("Task definitions changed")
    prior = json.loads(path.read_text(encoding="utf-8"))
    required = dict(benchmark=BENCHMARK_NAME, benchmark_version="0.2", split="public",
                    provider=adapter.provider, model=adapter.model, adapter=adapter.config(),
                    dataset_sha256=sha256_file(source), tasks_sha256=sha256_file(tasks))
    for key, value in required.items():
        if prior.get(key) != value:
            raise ValueError(f"Cannot reuse {path.name}: {key} mismatch")
    if adapter.provider == "baseline":
        raise ValueError("Recompute dataset-dependent baselines with a full run")
    original = load_cases(source)
    if cases[:len(original)] != [dict(c, version="0.3") for c in original]:
        raise ValueError("Original cases changed")
    if len(set(c["id"] for c in cases)) != len(cases):
        raise ValueError("Duplicate case IDs")
    if len(cases) - len(original) != 46 or not all(c["scored"] for c in cases[len(original):]):
        raise ValueError("Expected 46 new scored cases")
    validate_records(original, prior["results"])
    return prior["results"], dict(source_sha256=sha256_file(path),
                                  source_created_at_utc=prior["created_at_utc"],
                                  reused=len(original), added=len(cases) - len(original))


def resume(checkpoint, cases):
    records = []
    if checkpoint.exists():
        records = [json.loads(line) for line in checkpoint.read_text().splitlines()]
        validate_records(cases[:len(records)], records)
    return records
