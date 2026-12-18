"""Run from the project with /usr/bin/python3 -B -m unittest test_reflex."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import reflex as r


class Loop(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        state = patch.object(r, "STATE", Path(d.name) / "memory")
        state.start()
        self.addCleanup(state.stop)

    def test_resume_and_trace(self):
        text = "Första tanken\nÄr data evidens?"
        r.save(text)
        r.save(text)
        self.assertEqual(len(list(r.episodes())), 1)
        r.save("Ny text")
        new, old = list(r.episodes())
        self.assertEqual(r.read_note(old), text)
        self.assertIn(old.name, new.read_text())
        self.assertEqual(r.read_note(r.STATE / "WORKING.md"), "Ny text")
        self.assertIn(new.name, (r.STATE / "WORKING.md").read_text())
        self.assertEqual(old.stat().st_mode & 0o777, 0o600)
        self.assertEqual(r.STATE.stat().st_mode & 0o777, 0o700)
        self.assertIn(old.name, r.search("tanken")[0])

    def test_do_not_destroy_unknown_file(self):
        for text in ("", "  ", "x" * 16001):
            with self.assertRaises(ValueError):
                r.save(text)
        p = r.directory() / "WORKING.md"
        p.write_text("Manuellt")
        with self.assertRaises(ValueError):
            r.save("Ny text")
        self.assertEqual(p.read_text(), "Manuellt")

    def test_question_and_negation(self):
        with patch("subprocess.Popen") as launch:
            for phrase in ("Öppna webbläsaren?", "Öppna inte terminalen", "Lås skärmen",
                           "Öppna webbläsaren och terminalen", "öppna terminalen; whoami",
                           "Kan du öppna terminalen", "Öppna terminalen\nrm", "Öppna terminalen | cat"):
                self.assertIsNone(r.plan(phrase), phrase)
            self.assertEqual(r.plan("Öppna webbläsaren."), "webbläsaren")
            self.assertEqual(r.plan("Öppna terminalen!"), "terminalen")
            launch.assert_not_called()

    def test_project_links(self):
        self.assertIn("PROTOCOL.md:", "\n".join(r.search("ROS-T006")))
        self.assertIn("C11", "\n".join(r.search("backup")))
        self.assertEqual(r.search("???"), [])

    def test_memory_is_not_model_context(self):
        r.save("Hex PRIVATMARKÖR")
        self.assertIn("PRIVATMARKÖR", "\n".join(r.search("Hex")))
        for provider, data in [("Ollama", {"response":"test"}),
                               ("Colibri", {"choices":[{"message":{"content":"test"}}]})]:
            with patch("http.client.HTTPConnection") as factory:
                conn = factory.return_value
                response = conn.getresponse.return_value
                response.status = 200
                response.read.return_value = json.dumps(data).encode()
                self.assertIn("test", r.ask(provider, "Hex"))
                self.assertEqual(factory.call_args.args[0], "127.0.0.1")
                self.assertNotIn("PRIVATMARK", conn.request.call_args.args[2].decode())
                conn.close.assert_called_once()

    def test_fail_closed(self):
        with patch("http.client.HTTPConnection") as factory:
            factory.return_value.request.side_effect = ConnectionRefusedError()
            self.assertIn("Ingen vidarekoppling", r.ask("Ollama", "Hex"))
            factory.assert_called_once()

    def test_probe_format(self):
        with patch("subprocess.run") as run:
            run.return_value.returncode = 1
            run.return_value.stdout = "short"
            with self.assertRaises(ValueError):
                r.probe()
            self.assertFalse(r.STATE.exists())


    def fixture(self, **overrides):
        import re
        keys = re.findall(r"^check (C[0-9]+) ([^ ]+)", (r.ROOT / "probe.sh").read_text(), re.M)
        return "trace\ttime\tcapability\tprobe\tresult\n" + "".join(
            f"ROS-T003\t2026-12-18T10:00:00+01:00\t{cap}\t{name}\t{overrides.get(name, 'observed')}\n"
            for cap, name in keys)

    def test_reflection_empty_and_no_side_effects(self):
        with patch("subprocess.Popen") as launch, patch("http.client.HTTPConnection") as http:
            self.assertEqual(r.reflect()["suggestions"][0]["kind"], "Baslinje")
            self.assertFalse(r.STATE.exists())
            r.save("Privatmarkör och lokal diktering")
            (r.STATE / "probe.tsv").write_text(self.fixture(**{"hex-control":"unconfirmed"}))
            before = {p.name:p.read_bytes() for p in r.STATE.iterdir()}
            result = r.reflect()
            self.assertEqual(result["texts"], 1)
            self.assertEqual(result, r.reflect())
            self.assertEqual(result["suggestions"][0]["kind"], "Minne och drift")
            self.assertNotIn("Privatmarkör", str(result))
            self.assertEqual(before, {p.name:p.read_bytes() for p in r.STATE.iterdir()})
            launch.assert_not_called()
            http.assert_not_called()

    def test_baseline_and_loss(self):
        good = self.fixture()
        bad = self.fixture(**{"ollama-catalog":"unconfirmed", "ollama-review-model":"unconfirmed"})
        with patch("subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = good
            r.probe()
            self.assertFalse(r.reflect()["suggestions"])
            run.return_value.stdout = bad.replace("10:00:", "10:01:")
            run.return_value.returncode = 1
            r.probe()
            self.assertEqual((r.STATE / "previous.tsv").read_text(), good)
            self.assertEqual([x["kind"] for x in r.reflect()["suggestions"]],
                             ["Förändring", "Arbetsöversikt"])
            run.return_value.stdout = self.fixture(**{"ollama-review-model":"unconfirmed"})
            r.probe()
            self.assertEqual([x["kind"] for x in r.reflect()["suggestions"]], ["Modellval"])
            run.return_value.stdout = good
            r.probe()
            self.assertFalse(r.reflect()["suggestions"])

    def test_copy_and_provenance(self):
        a = ("a", "Källa: A\nLokal diktering sparar tid för analys")
        b = ("b", "Källa: B\nLokal diktering sparar inte tid för granskning")
        derived = ("c", "Härledd från: A\nLokal diktering kan spara resurser")
        same = ("d", "Källa: A\nLokal diktering kräver kontroll")
        self.assertEqual(list(r.memory_links([a,derived,same,("copy",a[1].upper())])), [])
        matches = list(r.memory_links([a,b,derived,("copy",a[1])]))
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0][:2], ("a","b"))
        self.assertTrue(matches[0][-1])

    def test_draft_decision_and_probe(self):
        (r.directory() / "probe.tsv").write_text(self.fixture(**{"external-mount":"unconfirmed"}))
        report = r.reflect("Backup och " + ("ROS-T002" if r.reference("STATUS").name == "STATUS.md" else "ROS-T006"))
        kinds = [s["kind"] for s in report["suggestions"]]
        self.assertEqual(kinds, ["Återställning", "Tidigare beslut", "Minne och drift"])
        self.assertEqual(report["episodes"], 0)
        self.assertEqual(len(set(x["id"] for x in report["suggestions"])), 3)
        self.assertFalse((r.STATE / "WORKING.md").exists())

    def test_damaged_probe_not_treated_as_outage(self):
        (r.directory() / "probe.tsv").write_text(self.fixture().replace("cpu-info", "gpu-query"))
        with self.assertRaises(ValueError):
            r.reflect()

    def test_feedback_loop_requires_review_and_records_outcome(self):
        proposal = r.reflect()["suggestions"][0]
        with self.assertRaises(ValueError):
            r.record_outcome(proposal["id"], "improved", "före granskning")
        review = r.record_feedback(proposal["id"], "accepted")
        self.assertEqual(review["experiment"], proposal["experiment"])
        self.assertEqual((r.STATE / "feedback.jsonl").stat().st_mode & 0o777, 0o600)
        with self.assertRaises(ValueError):
            r.record_feedback(proposal["id"], "accepted")
        outcome = r.record_outcome(proposal["id"], "improved", "Samma kontroll bekräftades.")
        self.assertEqual(outcome["experiment"], proposal["experiment"])
        with self.assertRaises(ValueError):
            r.record_outcome(proposal["id"], "no_change")
        enriched = r.reflect()["suggestions"][0]
        self.assertEqual(enriched["prior_review"]["accepted"], 1)
        self.assertEqual(enriched["prior_outcomes"]["improved"], 1)
        self.assertIn("historik, inte automatisk inlärning", r.reflection_text(r.reflect()))

    def test_pending_outcomes_survives_restart(self):
        self.assertEqual(r.pending_outcomes([]), [])
        rejected = {"type": "review", "id": "ROS-R" + "0" * 16, "decision": "rejected"}
        self.assertEqual(r.pending_outcomes([rejected]), [])
        accepted = r.reflect()["suggestions"][0]
        r.record_feedback(accepted["id"], "accepted")
        # A fresh read of the file stands in for a restarted desktop session.
        waiting = r.pending_outcomes(r.reviewed_items() + [rejected])
        self.assertEqual([x["id"] for x in waiting], [accepted["id"]])
        r.record_outcome(accepted["id"], "no_change", "Ingen skillnad i samma session.")
        self.assertEqual(r.pending_outcomes(r.reviewed_items()), [])

    def test_modified_review_keeps_revised_experiment(self):
        proposal = r.reflect()["suggestions"][0]
        revised = "Jämför två mätningar med samma sessionsvillkor."
        event = r.record_feedback(proposal["id"], "modified", revised)
        self.assertEqual(event["experiment"], revised)
        self.assertEqual(r.record_outcome(proposal["id"], "inconclusive")["experiment"], revised)

    def test_rejected_suggestion_cannot_have_experiment_outcome(self):
        proposal = r.reflect()["suggestions"][0]
        r.record_feedback(proposal["id"], "rejected")
        with self.assertRaises(ValueError):
            r.record_outcome(proposal["id"], "improved")

    def test_feedback_can_review_unsaved_desktop_draft(self):
        proposal = r.reflect("ROS-T002") ["suggestions"][0]
        event = r.record_feedback(proposal["id"], "accepted", proposal=proposal)
        self.assertEqual(event["id"], proposal["id"])

if __name__ == "__main__":
    unittest.main()
