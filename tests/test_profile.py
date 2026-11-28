"""Run: python -m unittest discover -s tests -v."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
class Tags(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.tags = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

def section(text, number):
    return re.search(r'            <div data-anchor="page'+str(number)+r'".*?(?=            <div data-anchor="page'+str(number+1)+r'")',text,re.S).group()

class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.index = (ROOT/"index.html").read_text(encoding="utf-8")
    def test_project_sections_unchanged(self):
        baseline = subprocess.check_output(["git","show","d42561b:index.html"],cwd=ROOT).decode("utf-8")
        for number in (4,5):
            self.assertEqual(section(self.index,number),section(baseline,number))
    def test_career_highlights_not_full_cv(self):
        for company in ("MEMA Holdings Limited","Vodacom Tanzania",
                        "Ministry of Lands","Tanzania Bureau of Standards"):
            self.assertTrue(company in self.index,f"Missing role: {company}")
        self.assertIn("Lipa Supervisor and Lead Data Analyst",self.index)
        self.assertIn("10 April 2025",self.index)
        self.assertEqual(self.index.count('class="career-entry"'),4)
        self.assertIn("My full employment history is in my CV",self.index)
    def test_education_dates(self):
        for value in ("2013–2016","2010–2013","2006–2009"):
            self.assertTrue(value in self.index,f"Missing education period: {value}")
    def test_software_skills_and_no_invented_ratings(self):
        for value in ("JavaScript","TypeScript","React","Node.js","MySQL","Flutter","Kotlin"):
            self.assertTrue(value in self.index,f"Missing skill: {value}")
        self.assertNotIn("98%",self.index)
        self.assertNotIn("70%",self.index)
    def test_first_person_profile(self):
        self.assertIn("I build",self.index)
        self.assertIn("I supervise",self.index)
        self.assertIn("I speak Swahili",self.index)
    def test_certificate_page_and_disclosure(self):
        text=(ROOT/"certificates.html").read_text(encoding="utf-8")
        for value in ("AI-Native Development","20 February 2026","24 October 2023",
                      "24 October 2026","23 November 2026","1 minute","Validity ended"):
            self.assertIn(value,text)
        self.assertIn("I",text)
        self.assertIn("certificates.html",self.index)
    def test_certificate_asset_links(self):
        text=(ROOT/"certificates.html").read_text(encoding="utf-8")
        doc=Tags(text)
        for tag,attrs in doc.tags:
            for attr in ("href","src"):
                value=attrs.get(attr,"")
                if value.startswith(("certificates/","images/certificates/","css/")):
                    self.assertTrue((ROOT/value).is_file(),value)
        self.assertEqual(len(list((ROOT/"certificates").glob("*.pdf"))),3)
    def test_no_private_cv_details_in_public_copy(self):
        from pypdf import PdfReader
        text="\n".join(p.extract_text() or "" for p in PdfReader(ROOT/"cv.pdf").pages)
        for value in ("Date of birth","P.O. Box","RECOMMENDATIONS"):
            self.assertNotIn(value,text)
            self.assertNotIn(value,self.index)
        emails=set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",text))
        self.assertEqual(emails,{"bshipella@gmail.com"})
        self.assertNotRegex(text,r"\b\d{2}/\d{2}/\d{4}\b")
        self.assertIn("MEMA",text)
        self.assertIn("References available on request",text)
    def test_anchor_order_preserved(self):
        anchors=[a["data-anchor"] for t,a in Tags(self.index).tags if "data-anchor" in a]
        self.assertEqual(anchors,[f"page{i}" for i in range(1,8)])

if __name__ == "__main__":
    unittest.main()
