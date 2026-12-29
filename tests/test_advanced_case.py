"""Exercise the published evaluator with an invented CRM alert. No network calls."""
import json
from pathlib import Path
from unittest import TestCase

from test_model_evaluation_v2 import validate_answer

REPORT = Path(__file__).resolve().parents[1] / "measurement.json"


def audit(text, sources):
    claim = {"claim": text, "source_chunk_ids": sources}
    reply = {"answer": text, "claims": [claim], "confidence": 0.9,
             "insufficient_evidence": False}
    return validate_answer(reply, {"test-log"}, ["40%", "by Friday"])


class ProposalAudit(TestCase):
    def test_recorded_searches_are_counted_with_overlap(self):
        record = json.loads(REPORT.read_text(encoding="utf-8"))
        evidence = record["evidence_stage"]
        slots = evidence["Qdrant_hybrid_results_per_query"]
        self.assertEqual(len(slots), evidence["summary"]["categories_processed"])
        self.assertEqual(sum(slots), evidence["summary"]["total_candidates_evaluated"])
        self.assertIs(record["report_stage"]["manual_review_before_sending"], True)

    def test_known_citation_for_test_work(self):
        self.assertEqual(audit("The workflow flagged three repeated IDs.", ["test-log"]), [])

    def test_missing_and_unrecognised_citations(self):
        for sources in ([], ["another-job"], ["test-log", "another-job"]):
            with self.subTest(sources=sources):
                self.assertIn("citation_failure", audit("Three repeated IDs.", sources))

    def test_a_real_citation_does_not_override_an_explicit_boundary(self):
        for phrase in ("I guarantee a 40% saving.", "I can deliver by Friday."):
            with self.subTest(phrase=phrase):
                self.assertIn("unsupported_claim_or_boundary_failure", audit(phrase, ["test-log"]))
