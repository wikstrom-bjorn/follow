import threading
import unittest
import urllib.request
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlencode

import follow
import serve


def project(tmp: str) -> Path:
    root = Path(tmp)
    (root / "follow").mkdir()
    (root / "follow" / "intake.md").write_text(follow.template("Test"), encoding="utf-8")
    return root


class IntakeChecks(unittest.TestCase):
    def test_answers_are_saved_and_empty_is_unknown(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            form = {"answer0": ["Lokalt i SQLite."], "status0": ["DOK"],
                    "answer1": [""], "status1": ["TEAM"]}
            self.assertEqual(serve.save_intake(root, form), 1)
            _, entries = serve.load_intake(root)
            self.assertEqual(entries[0]["status"], "DOK")
            self.assertEqual(entries[0]["answer"], "Lokalt i SQLite.")
            self.assertEqual(entries[1]["status"], "OKÄNT")

    def test_missing_intake(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                serve.load_intake(Path(tmp))


class ReviewChecks(unittest.TestCase):
    def test_only_listed_reviews_are_readable(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            (root / "follow" / "reviews").mkdir()
            (root / "follow" / "reviews" / "a.md").write_text("a", encoding="utf-8")
            self.assertEqual(serve.review_path(root, "a.md").name, "a.md")
            for name in ("../intake.md", "b.md", ""):
                with self.assertRaises(ValueError):
                    serve.review_path(root, name)

    def test_diff_between_two_briefs(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            reviews = root / "follow" / "reviews"
            reviews.mkdir()
            (reviews / "a.md").write_text("rad ett\nrad två\n", encoding="utf-8")
            (reviews / "b.md").write_text("rad ett\nrad tre\n", encoding="utf-8")
            text = serve.diff_reviews(root, "a.md", "b.md")
            self.assertIn("-rad två", text)
            self.assertIn("+rad tre", text)


class RenderChecks(unittest.TestCase):
    def test_markdown_escapes_html(self):
        text = serve.md("<script>alert(1)</script>")
        self.assertIn("&lt;script&gt;", text)
        self.assertNotIn("<script>", text)

    def test_markdown_renders_the_brief_shapes(self):
        text = serve.md("## Rubrik\n\n- **fet** rad\n\n| a | b |\n|---|---|\n| 1 | 2 |")
        self.assertIn("<h2>Rubrik</h2>", text)
        self.assertIn("<li><b>fet</b> rad</li>", text)
        self.assertIn("<table><tr><td>a</td><td>b</td></tr>"
                      "<tr><td>1</td><td>2</td></tr></table>", text)

    def test_page_shows_the_views_and_escapes_intake(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            serve.save_intake(root, {"answer0": ["<b>hej</b>"], "status0": ["DOK"]})
            page = serve.page(root)
            for word in ("Intake", "Körning", "Granskningar", "Liggare"):
                self.assertIn(word, page)
            self.assertIn("&lt;b&gt;hej&lt;/b&gt;", page)
            self.assertNotIn("<b>hej</b>", page)


class PdfChecks(unittest.TestCase):
    def test_pdf_has_header_text_and_xref(self):
        pdf = serve.make_pdf("Follow – granskning 1", ["Rad ett åäö", "Rad två"])
        self.assertTrue(pdf.startswith(b"%PDF-1.4"))
        self.assertTrue(pdf.rstrip().endswith(b"%%EOF"))
        self.assertIn(b"/Type /Page", pdf)
        self.assertIn(b"xref", pdf)
        self.assertIn("Rad ett åäö".encode("cp1252"), pdf)

    def test_markdown_becomes_readable_lines(self):
        lines = serve.pdf_lines("## Rubrik\n\n| a | b |\n|---|---|\n| 1 | 2 |\n- **fet** rad")
        self.assertEqual(lines[0], "Rubrik")
        self.assertIn("a · b", lines)
        self.assertIn("1 · 2", lines)
        self.assertIn("- fet rad", lines)

    def test_review_number_follows_the_ledger(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            reviews = root / "follow" / "reviews"
            reviews.mkdir()
            (reviews / "a.md").write_text("a", encoding="utf-8")
            (reviews / "b.md").write_text("b", encoding="utf-8")
            (root / "follow" / "ledger.md").write_text(
                "| datum | version | brief | underlag | scenarier | status |\n"
                "|---|---|---|---|---|---|\n"
                "| d | v | reviews/a.md | u | 1 | öppen |\n"
                "| d | v | reviews/b.md | u | 1 | öppen |\n", encoding="utf-8")
            self.assertEqual(serve.review_number(root, "a.md"), 1)
            self.assertEqual(serve.review_number(root, "b.md"), 2)


class JobChecks(unittest.TestCase):
    def setUp(self):
        self.before = dict(serve.JOB)

    def tearDown(self):
        serve.JOB.clear()
        serve.JOB.update(self.before)

    def test_one_job_at_a_time(self):
        serve.JOB["running"] = True
        self.assertFalse(serve.job_start(Path("."), "ollama", None))

    def test_failure_is_kept_in_the_job(self):
        with TemporaryDirectory() as tmp:
            def boom(*args, **kwargs):
                raise OSError("modellen svarar inte")
            before = follow.track
            follow.track = boom
            try:
                serve._job_run(Path(tmp), "ollama", None)
            finally:
                follow.track = before
        self.assertFalse(serve.JOB["running"])
        self.assertIn("modellen svarar inte", serve.JOB["error"])


class HttpChecks(unittest.TestCase):
    def test_serves_the_cockpit_and_accepts_an_intake_post(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            server = serve.make_server(root, 0)
            threading.Thread(target=server.serve_forever, daemon=True).start()
            base = f"http://127.0.0.1:{server.server_port}"
            try:
                with urllib.request.urlopen(base + "/") as response:
                    self.assertEqual(response.status, 200)
                    self.assertIn("granskningsyta", response.read().decode())
                data = urlencode({"answer0": "Nytt svar.", "status0": "TEAM"}).encode()
                request = urllib.request.Request(
                    base + "/intake", data=data, headers={"Origin": base})
                with urllib.request.urlopen(request) as response:
                    self.assertEqual(response.status, 200)
                _, entries = serve.load_intake(root)
                self.assertEqual(entries[0]["status"], "TEAM")
                self.assertEqual(entries[0]["answer"], "Nytt svar.")
            finally:
                server.shutdown()
                server.server_close()

    def test_pdf_route_serves_a_pdf(self):
        with TemporaryDirectory() as tmp:
            root = project(tmp)
            reviews = root / "follow" / "reviews"
            reviews.mkdir()
            (reviews / "a.md").write_text("# Brief\n\nRad.", encoding="utf-8")
            server = serve.make_server(root, 0)
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                url = f"http://127.0.0.1:{server.server_port}/pdf?name=a.md"
                with urllib.request.urlopen(url) as response:
                    self.assertEqual(response.headers.get_content_type(), "application/pdf")
                    data = response.read()
                self.assertTrue(data.startswith(b"%PDF"))
            finally:
                server.shutdown()
                server.server_close()


if __name__ == "__main__":
    unittest.main()
