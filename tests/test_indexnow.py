"""Offline tests for scripts/indexnow.py."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("indexnow", HERE.parent / "scripts" / "indexnow.py")
ix = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ix)

KEY = "0123456789abcdef0123456789abcdef"
INDEX = """<?xml version="1.0" encoding="utf-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<sitemap><loc>https://example.test/en/sitemap.xml</loc></sitemap><sitemap><loc>https://example.test/ko/sitemap.xml</loc></sitemap></sitemapindex>"""
URLSET = """<?xml version="1.0" encoding="utf-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{}</urlset>"""


def urlset(*locs: str) -> str:
    return URLSET.format("".join(f"<url><loc>{u}</loc></url>" for u in locs))


class IndexNowTests(unittest.TestCase):
    def test_follows_a_local_sitemap_index_and_builds_the_payload(self):
        with tempfile.TemporaryDirectory() as tmp:
            pub, static = Path(tmp, "public"), Path(tmp, "static")
            (pub / "en").mkdir(parents=True)
            (pub / "ko").mkdir()
            static.mkdir()
            (pub / "sitemap.xml").write_text(INDEX)
            (pub / "en" / "sitemap.xml").write_text(urlset("https://example.test/", "https://example.test/docs/"))
            (pub / "ko" / "sitemap.xml").write_text(urlset("https://example.test/ko/", "https://example.test/"))
            (static / f"{KEY}.txt").write_text(KEY + "\n")
            (static / "notes.txt").write_text("not a key")
            body = ix.payload(ix.sitemap_urls(str(pub / "sitemap.xml")), ix.find_key(static))
        self.assertEqual(body["host"], "example.test")
        self.assertEqual(body["key"], KEY)
        self.assertEqual(body["keyLocation"], f"https://example.test/{KEY}.txt")
        self.assertEqual(
            body["urlList"],
            ["https://example.test/", "https://example.test/docs/", "https://example.test/ko/"],
        )

    def test_key_file_must_hold_its_own_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, f"{KEY}.txt").write_text("something else")
            with self.assertRaises(SystemExit):
                ix.find_key(Path(tmp))

    def test_urls_on_two_hosts_are_refused(self):
        with self.assertRaises(SystemExit):
            ix.payload(["https://a.test/", "https://b.test/"], KEY)

    def test_exit_status_follows_the_http_answer(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "sitemap.xml").write_text(urlset("https://example.test/"))
            Path(tmp, f"{KEY}.txt").write_text(KEY)
            args = ["--sitemap", str(Path(tmp, "sitemap.xml")), "--static", tmp]
            for status, rc in ((200, 0), (202, 0), (403, 1), (422, 1)):
                with mock.patch.object(ix, "submit", return_value=status), mock.patch("builtins.print"):
                    self.assertEqual(ix.main(args), rc, status)
            with mock.patch.object(ix, "submit") as sent, mock.patch("builtins.print"):
                self.assertEqual(ix.main(args + ["--dry-run"]), 0)
                sent.assert_not_called()


if __name__ == "__main__":
    unittest.main()
