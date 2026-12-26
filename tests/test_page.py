"""Browser regression checks. Setup:
    pip install playwright && playwright install chromium
    python3 -m unittest discover -s tests -v
"""
import os
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

# PAGE lets you point the same checks at another copy of the page.
PAGE = Path(os.environ.get("PAGE", Path(__file__).parent.parent / "index.html")).resolve().as_uri()


class PageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def open(self, width=1366, js=True):
        context = self.browser.new_context(viewport={"width": width, "height": 800},
                                           java_script_enabled=js)
        self.addCleanup(context.close)
        page = context.new_page()
        page.set_default_timeout(3000)
        page.goto(PAGE)
        return page

    def fill(self, page, name="Alex", contact="alex@example.com", service=True):
        page.fill("#name", name)
        page.fill("#contact", contact)
        if service:
            page.select_option("#service", label="Landing page")
        page.click("#submitButton")

    def test_demo_label_visible_on_phones(self):
        self.assertTrue(self.open(390).locator(".demo-badge").is_visible())

    def test_no_horizontal_scroll(self):
        for width in (320, 390, 768, 1366):
            with self.subTest(width=width):
                page = self.open(width)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)

    def test_without_javascript_nothing_reaches_the_url(self):
        page = self.open(js=False)
        page.fill("#name", "Test Person")
        page.press("#name", "Enter")
        page.wait_for_timeout(300)
        self.assertNotIn("Test", page.url)

    def test_focus_moves_to_first_error(self):
        page = self.open()
        self.fill(page, name="")
        self.assertEqual(page.evaluate("document.activeElement.id"), "name")
        self.assertEqual(page.get_attribute("#name", "aria-invalid"), "true")

    def test_overlong_telegram_username_rejected(self):
        page = self.open()
        self.fill(page, contact="@" + "a" * 50)
        self.assertEqual(page.get_attribute("#contact", "aria-invalid"), "true")

    def test_demo_submit_keeps_text_and_sends_nothing(self):
        page = self.open()
        sent = []
        page.on("request", lambda request: sent.append(request.url))
        self.fill(page)
        self.assertIn("alex@example.com", page.inner_text("#preview"))
        self.assertEqual(page.input_value("#name"), "Alex")
        self.assertEqual(sent, [])


if __name__ == "__main__":
    unittest.main()
