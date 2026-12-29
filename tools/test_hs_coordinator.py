import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import hs_coordinator as hs


class Coordinator(unittest.TestCase):
    @patch.object(hs, "login")
    def test_handoff_tracks_evidence_and_ignores_journal_updates(self, login):
        self.command("config", "receive.denyCurrentBranch", "updateInstead")
        self.commit("session_log.md", "# Project HS session log\n")
        self.commit("evidence.md", "Catalog only")
        request = {"id": "stock", "question": "Does the evidence establish delivery?",
                   "sources": ["docs/evidence.md"]}
        self.commit("agent_handoff.json", json.dumps(request))
        with patch.object(hs, "ask", return_value="REVISE\nDelivery unknown") as ask:
            self.assertIn("QUEUED", hs.process(self.folder, handoff=True))
            hs.process(self.folder, True, shared=True, handoff=True)
            hs.process(self.folder, True, shared=True, handoff=True)
            self.assertEqual([call.args[0] for call in ask.call_args_list], ["claude", "codex"])
            self.assertIn("Delivery unknown", ask.call_args.args[1])
            self.assertIn("Catalog only", ask.call_args.args[1])
            self.commit("evidence.md", "Updated catalog")
            hs.process(self.folder, True, shared=True, handoff=True)
            self.assertEqual(ask.call_count, 4)

    @patch.object(hs, "login")
    def test_components(self, login):
        self.command("config", "receive.denyCurrentBranch", "updateInstead")
        self.commit("session_log.md", "# Project HS session log\n\nHistory\n")
        self.commit("component_search.md", "test research method")
        self.commit("component_search.csv", "test register")
        self.commit("component_queries.csv", "query evidence")
        with patch.object(hs, "ask", return_value="APPROVE\nmethod only") as ask:
            for _ in range(2):
                hs.process(self.folder, True, shared=True, components=True)
            self.assertEqual([x.args[0] for x in ask.call_args_list], ["claude", "codex"])
            self.assertIn("test research method", ask.call_args.args[1])
            self.assertIn("query evidence", ask.call_args.args[1])
            self.assertIn("method only", ask.call_args.args[1])
            self.assertIn("QUEUED", hs.process(self.folder))

    @patch.object(hs, "login")
    def test_lost_push_response(self, login):
        self.command("config", "receive.denyCurrentBranch", "updateInstead")
        self.commit("session_log.md", "# Project HS session log\n\nEarlier entry\n")
        real = hs.git

        def interrupted(*args, **kwargs):
            result = real(*args, **kwargs)
            if args[0] == "push" and "codex turn" in (
                self.docs / "session_log.md"
            ).read_text(encoding="utf8"):
                raise OSError("lost reply")
            return result

        with patch.object(hs, "ask", return_value="REVISE\nexample") as ask:
            with patch.object(hs, "git", side_effect=interrupted), self.assertRaises(
                OSError
            ):
                hs.process(self.folder, True, shared=True)
            hs.process(self.folder, True, shared=True)
            self.assertEqual(ask.call_count, 2)
            self.assertEqual(
                (self.docs / "session_log.md")
                .read_text(encoding="utf8")
                .count("codex turn"),
                1,
            )

    @patch.object(hs, "login")
    def test_publish(self, login):
        self.command("config", "receive.denyCurrentBranch", "updateInstead")
        self.commit("session_log.md", "# Project HS session log\n\nEarlier entry\n")
        head = hs.git("rev-parse", "HEAD")
        with patch.object(hs, "ask", return_value="APPROVE\nreview example") as ask:
            hs.process(self.folder, True, shared=True)
            journal = (self.docs / "session_log.md").read_text(encoding="utf8")
            self.assertEqual(journal.count("review example"), 2)
            self.assertIn("AGREE APPROVE", journal)
            self.assertIn("Earlier entry", journal)
            hs.process(self.folder, True, shared=True)
            self.assertEqual(ask.call_count, 2)
            self.commit("3d_builds_prompt_v0.11.md", "new")
            hs.process(self.folder, True, shared=True)
            self.assertIn("review example", ask.call_args.args[1])
            self.assertEqual(hs.git("rev-parse", "HEAD"), head)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.remote = base / "upstream"
        self.local = base / "consumer"
        self.folder = base / "reports"
        self.folder.mkdir()
        self.remote.mkdir()
        self.docs = self.remote / "docs"
        self.docs.mkdir()
        self.command("init", "-b", hs.BRANCH)
        self.command("config", "user.name", "Test")
        self.command("config", "user.email", "test@example.org")
        (self.docs / "prototype_review.md").write_text("context")
        (self.docs / "3d_builds_prompt_v0.9.md").write_text("previous")
        self.commit("3d_builds_prompt_v0.10.md", "current")
        self.command("clone", str(self.remote), str(self.local))
        self.root = patch.object(hs, "ROOT", self.local)
        self.root.start()
        self.addCleanup(self.root.stop)

    def command(self, *args):
        subprocess.run(["git", *args], cwd=self.remote, check=True, capture_output=True)

    def commit(self, name, text):
        (self.docs / name).write_text(text)
        self.command("add", "docs")
        self.command("commit", "-m", "update")

    def test_queue(self):
        with patch.object(hs, "cli", side_effect=AssertionError):
            self.assertIn("v0.10 QUEUED", hs.process(self.folder))

    @patch.object(hs, "login")
    def test_handoff_and_dedup(self, login):
        review = self.local / "docs/prototype_review.md"
        review.write_text("unsaved")
        head = hs.git("rev-parse", "HEAD")
        with patch.object(hs, "ask", return_value="APPROVE\nlooks good") as ask:
            self.assertIn("AGREE APPROVE", hs.process(self.folder, True))
            self.assertEqual(
                [c.args[0] for c in ask.call_args_list], ["codex", "claude"]
            )
            self.assertIn("looks good", ask.call_args.args[1])
            self.commit("prototype_review.md", "handoff response")
            hs.process(self.folder, True)
            self.assertEqual(ask.call_count, 2)
            self.commit("3d_builds_prompt_review_request_v0.10.md", "please review")
            hs.process(self.folder, True)
            self.assertEqual(ask.call_count, 4)
        self.assertEqual(review.read_text(), "unsaved")
        self.assertEqual(hs.git("rev-parse", "HEAD"), head)

    @patch.object(hs, "login")
    def test_limit(self, login):
        with patch.object(
            hs, "ask", side_effect=["REVISE\nfix", "APPROVE\nok"] * 3
        ) as ask:
            self.assertIn("TEAM DECISION", hs.process(self.folder, True))
            hs.process(self.folder, True)
            self.assertEqual(ask.call_count, 6)

    @patch.object(hs, "login")
    def test_pause_resume(self, login):
        with patch.object(
            hs, "ask", side_effect=["REVISE\nfix", "error", "REVISE\nfix"]
        ) as ask:
            with self.assertRaises(ValueError):
                hs.process(self.folder, True)
            self.assertIn("PAUSED", hs.process(self.folder, True))
            self.assertIn("AGREE REVISE", hs.process(self.folder, True, True))
            self.assertEqual(ask.call_count, 3)

    def test_auth(self):
        codex = subprocess.CompletedProcess([], 0, "", "Logged in using ChatGPT")
        for method in ["api_key", "claude.ai"]:
            auth = json.dumps(
                dict(loggedIn=True, authMethod=method, apiProvider="firstParty")
            )
            with patch.object(
                hs,
                "cli",
                side_effect=[codex, subprocess.CompletedProcess([], 0, auth, "")],
            ):
                if method == "api_key":
                    with self.assertRaises(ValueError):
                        hs.login()
                else:
                    hs.login()


if __name__ == "__main__":
    unittest.main()
