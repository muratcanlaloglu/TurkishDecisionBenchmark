import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import runner
from benchmark.adapters import AdapterError
from benchmark.adapters.openrouter import OpenRouterDecisionAdapter
from benchmark.dataset import load_cases, results_dir, sha256_file
from benchmark.extension import prepare, validate_records
from benchmark.metrics import evaluate
from scripts.build_v03 import build


class ExtensionTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases()
        self.path = results_dir("0.2") / "openrouter__google_gemini-decision-2.json"
        self.adapter = OpenRouterDecisionAdapter("offline", "google/gemini-decision-2")

    def test_frozen_prefix(self):
        self.assertEqual(build(), self.cases)
        prior, meta = prepare(self.path, self.adapter, self.cases)
        self.assertEqual((len(prior), meta["added"]), (396, 46))
        self.assertEqual(sum(c["scored"] for c in self.cases), 400)
        for a, b in zip(self.cases[396::2], self.cases[397::2]):
            self.assertEqual(a["group_id"], b["group_id"])
            self.assertNotEqual(a["expected"], b["expected"])

    def test_fail_closed(self):
        self.cases[2]["state"] += "!"
        with self.assertRaises(ValueError):
            prepare(self.path, self.adapter, self.cases)
        self.adapter.model = "different"
        with self.assertRaises(ValueError):
            prepare(self.path, self.adapter, load_cases())

    def test_resume(self):
        requests = []

        def predict(state, task):
            requests.append(state)
            if len(requests) == 4:
                raise AdapterError("interrupted")
            return {"choice": next(iter(task["criteria"])), "probabilities": {}}

        self.adapter.predict = predict
        with tempfile.TemporaryDirectory() as tmp, patch.object(
            runner, "results_dir", lambda v: results_dir(v) if v == "0.2" else Path(tmp)
        ), patch.object(runner, "make_adapter", return_value=self.adapter), patch(
            "sys.argv", ["runner.py", "--preset", "gemini-decision-2", "--extend-v02"]
        ), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(SystemExit, "paused"):
                runner.main()
            self.assertFalse((Path(tmp) / self.path.name).exists())
            runner.main()
            self.assertEqual(requests[:3] + requests[4:], [c["state"] for c in self.cases[396:]])
            with self.assertRaisesRegex(SystemExit, "already exists"):
                runner.main()
            self.assertEqual(len(requests), 47)
            result = json.loads((Path(tmp) / self.path.name).read_text())
            self.assertEqual(result["report"]["scored_total"], 400)
            self.assertEqual(result["report"]["ambiguous_total"], 42)

    def test_published_extensions(self):
        for path in results_dir("0.3").glob("*.json"):
            payload = json.loads(path.read_text())
            if "extension" not in payload:
                continue
            with self.subTest(path=path.name):
                original = results_dir("0.2") / path.name
                self.assertEqual(sha256_file(original), payload["extension"]["source_sha256"])
                records = payload["results"]
                validate_records(self.cases, records)
                self.assertEqual(records[:396], json.loads(original.read_text())["results"])
                self.assertEqual(evaluate(records), payload["report"])
