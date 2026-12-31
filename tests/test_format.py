"""Check the standalone rainbow template without a network or an editor."""
from html import escape
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "rainbow-wechat-format"
TEMPLATE = (SKILL / "assets" / "template.html").read_text(encoding="utf-8")


class FormatTests(unittest.TestCase):
    def test_single_skill_install_has_mobile_styles(self):
        self.assertIn('<meta name="viewport"', TEMPLATE)
        self.assertIn("@media (max-width: 480px)", TEMPLATE)
        self.assertIn('class="section-badge"', TEMPLATE)
        self.assertNotRegex(TEMPLATE, r"<(?:link|script)\b|@import\b")

    def test_article_contains_only_supplied_text(self):
        fields = dict(title="A & B", lead="导语", number="1", heading="第一节",
                      paragraph="价格 < 100", conclusion="小结")
        article = TEMPLATE
        for key, value in fields.items():
            article = article.replace("{{" + key + "}}", escape(value))
        body = article.split("<body>", 1)[1]
        self.assertNotIn("{{", article)
        self.assertIn("<title>A &amp; B</title>", article)
        self.assertNotIn('href=', body)
        parts = re.sub(r"<[^>]*>", " ", body).split()
        expected = " ".join(escape(v) for v in fields.values()).split()
        self.assertEqual(parts, expected)

    def test_lead_does_not_change_section_colors(self):
        for parity in ("odd", "even"):
            self.assertIn(f".section:nth-of-type({parity})", TEMPLATE)
        self.assertNotIn(".section:nth-child(", TEMPLATE)
