"""Guard the owner's original layout; only education and certificates may change."""
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import unittest

ROOT=Path(__file__).resolve().parents[1]
BASELINE=subprocess.check_output(["git","show","d42561b:index.html"],cwd=ROOT).decode()

def section(text,n):
    start=text.index(f'            <div data-anchor="page{n}"')
    end=text.index(f'            <div data-anchor="page{n+1}"',start) if n<7 else text.index('        </div>\n    </div>\n    <script',start)
    return text[start:end]

class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.index=(ROOT/"index.html").read_text(encoding="utf-8")
    def test_original_pages_restored_exactly(self):
        for n in (1,2,4,5,6,7):
            self.assertTrue(section(self.index,n)==section(BASELINE,n),f"Original page {n} changed")
    def test_home_only_original_cv_button(self):
        home=section(self.index,1)
        self.assertNotIn("certificates.html",home)
        self.assertIn('class="glow-on-hover"',home)
        self.assertIn("Download my CV",home)
    def test_education_list_only(self):
        education=section(self.index,3).split('<h4 class="title-uppercase">Experience</h4>')[0]
        for text in ("2013–2016","2010–2013","2006–2009","Computer Science","Kibaha Boys","Carmel"):
            self.assertIn(text,education)
        self.assertEqual(education.count('class="resume-row"'),3)
        self.assertNotIn('class="resume-text"',education)
        self.assertNotIn("profile-heading",education)
        self.assertNotIn("continued learning",education)
    def test_experience_unchanged(self):
        marker='<h4 class="title-uppercase">Experience</h4>'
        self.assertEqual(section(self.index,3).split(marker)[1],section(BASELINE,3).split(marker)[1])
    def test_no_new_profile_styles_on_original_pages(self):
        self.assertNotIn('href="css/profile.css"',self.index)
        self.assertNotIn("hero-profile",self.index)
        self.assertNotIn("profile-section",self.index)
        self.assertIn('<li><a href="certificates.html">My certificates</a></li>',self.index)
    def test_certificate_assets_and_skills(self):
        text=(ROOT/"certificates.html").read_text(encoding="utf-8")
        for value in ("AI-Native Development","Validity ended","24 October 2026","JavaScript","TypeScript","React","Node.js","MySQL"):
            self.assertIn(value,text)
        for value in re.findall(r'(?:href|src)="((?:certificates/|images/certificates/)[^"]+)"',text):
            self.assertTrue((ROOT/value).is_file(),value)
        self.assertEqual(len(list((ROOT/"certificates").glob("*.pdf"))),3)
    def test_public_cv_retained_without_referee_contacts(self):
        from pypdf import PdfReader
        text="\n".join(p.extract_text() or "" for p in PdfReader(ROOT/"cv.pdf").pages)
        self.assertIn("MEMA",text)
        self.assertEqual(set(re.findall(r"[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}",text)),{"bshipella@gmail.com"})

if __name__=="__main__":
    unittest.main()
