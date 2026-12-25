import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import digest_audio


class DigestAudioTests(unittest.TestCase):
    def test_extracts_the_article_without_controls_or_navigation(self):
        parser = digest_audio.Narration()
        parser.feed('''<nav>Skip</nav><article><h1>Digest title</h1>
          <p class="meta">Written by AI · 3 min read</p>
          <p class="digest-note">AI notice.</p><section>Listen now</section>
          <div class="digest-body"><p>Intro.</p><h2>What matters</h2><p>A <em>useful</em> result.<br>More text.</p></div>
          <aside class="digest-source">Source: <a>Paper</a></aside><nav>Other article</nav></article>''')
        self.assertEqual(parser.segments(), [
            ["Digest title", digest_audio.PAUSE_AFTER_TITLE],
            ["Intro.", digest_audio.PAUSE_BEFORE_HEADING],
            ["What matters", digest_audio.PAUSE_AFTER_HEADING],
            ["A useful result.\nMore text.", 0],
        ])

    def test_plan_skips_current_and_creates_missing_releases(self):
        articles = [
            {"name": "2026-12-01-one", "tag": "digest-audio-2026-12", "version": "abc", "segments": [["one", 0]]},
            {"name": "2026-12-02-two", "tag": "digest-audio-2026-12", "version": "def", "segments": [["two", 0]]},
            {"name": "2026-11-01-three", "tag": "digest-audio-2026-11", "version": "ghi", "segments": [["three", 0]]},
        ]
        with tempfile.TemporaryDirectory() as temp:
            out, output = Path(temp) / "plan.json", Path(temp) / "output"
            args = type("Args", (), {"site": temp, "out": str(out), "target": "abc123"})()
            releases = {"digest-audio-2026-12": {"2026-12-01-one.mp3": "abc", "2026-12-02-two.mp3": "old"}, "digest-audio-2026-11": None}
            with patch.dict(os.environ, {"GH_REPO": "owner/repo", "GITHUB_OUTPUT": str(output)}), \
                 patch.object(digest_audio, "KEEP_BEFORE", "2026-12-01"), \
                 patch.object(digest_audio, "entries", return_value=iter(articles)), \
                 patch.object(digest_audio, "release_assets", side_effect=lambda repo, tag: releases[tag]), \
                 patch.object(digest_audio, "run") as run:
                digest_audio.plan(args)
            self.assertEqual([x["name"] for x in json.loads(out.read_text())], ["2026-12-02-two", "2026-11-01-three"])
            self.assertIn("count=2", output.read_text())
            self.assertEqual(run.call_count, 1)
            self.assertEqual(run.call_args.args[3], "digest-audio-2026-11")


    def test_plan_keeps_existing_recordings_of_older_posts(self):
        names = ["2026-12-01-kept", "2026-12-01-missing", "2026-12-01-redo", "2026-12-09-new"]
        articles = [{"name": n, "tag": "digest-audio-2026-12", "version": "v2", "segments": []} for n in names]
        assets = {n + ".mp3": "v1" for n in names if n != "2026-12-01-missing"}
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "plan.json"
            args = type("Args", (), {"site": temp, "out": str(out), "target": "abc123"})()
            with patch.dict(os.environ, {"GH_REPO": "owner/repo", "GITHUB_OUTPUT": str(Path(temp) / "output")}), \
                 patch.object(digest_audio, "KEEP_BEFORE", "2026-12-05"), \
                 patch.object(digest_audio, "RERECORD", {"2026-12-01-redo"}), \
                 patch.object(digest_audio, "entries", return_value=iter(articles)), \
                 patch.object(digest_audio, "release_assets", return_value=assets):
                digest_audio.plan(args)
            self.assertEqual([x["name"] for x in json.loads(out.read_text())], names[1:])


if __name__ == "__main__":
    unittest.main()
