import json
import tempfile
import unittest
from pathlib import Path

from kt3.adapters.junkie_ref import Sandbox
from kt3.common import KT3, jsonl
from kt3.runtime import ToolError
from kt3.telemetry import record_analysis
from kt4.upload import batches


class PrivacyTest(unittest.TestCase):
    def test_only_hashes_in_log_and_both_projects(self):
        saved = KT3 / "results" / "kt4-freeze-rules"
        artifact = json.loads((saved / "traces/S01.json").read_bytes())
        trace = artifact["trace"]
        secret = "blocked-payload-619c"
        trace["session"]["query"] = secret
        tool = trace["spans"]["search_documents"]
        tool["status_message"] = secret
        tool["output"]["attempts"] = [{"error": secret}]
        trace["spans"]["parse_query"]["model_parameters"]["key"] = secret
        trace["spans"]["parse_query"]["usage"]["extra"] = secret
        tool["output"]["results"] = [{"doc_id": "doc_001", "snippet": secret, "source": secret}]
        trace["final"]["results"] = tool["output"]["results"]

        class Offline(Sandbox):
            def read_source(self):
                raise ToolError(secret)

            def read_index(self, version):
                raise ToolError("unavailable")

            def check_version(self, version):
                return False

        adapter = Offline.__new__(Offline)
        adapter.trace = trace
        summary = json.loads((saved / "summary.json").read_bytes())
        with tempfile.TemporaryDirectory() as folder:
            log = Path(folder) / "events.jsonl"
            record_analysis(log, "test", summary, "S01", 1, trace["trace_id"], secret, adapter, mode="baseline")
            self.assertNotIn(secret, log.read_text())
            env = {"LANGFUSE_HOST": "http://127.0.0.1", "LANGFUSE_PROJECT_ID": "a", "LANGFUSE_AGENT_PROJECT_ID": "b"}
            versions = json.loads(Path(__file__).with_name("prompt-versions.json").read_bytes())
            payload = [list(group) for _, group in batches(jsonl(log), env, versions)]
            self.assertEqual(len(payload), 2)
            self.assertIn("snippet_sha256", json.dumps(payload))
            self.assertNotIn(secret, json.dumps(payload))
