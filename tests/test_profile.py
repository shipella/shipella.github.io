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
    end=text.index(f'            <div data-anchor="page{n+1}"',start) if n<7 else text.index('        </div>\n    </div>\n',start)
    return text[start:end]

class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.index=(ROOT/"index.html").read_text(encoding="utf-8")
    def test_original_pages_restored_exactly(self):
        for n in (1,2,5,6,7):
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
    def test_updated_experience_original_format(self):
        experience=section(self.index,3).split('<h4 class="title-uppercase">Experience</h4>')[1].split('<div data-anchor="certificates"')[0]
        self.assertEqual(experience.count('class="resume-row"'),7)
        for role in ("Lipa Supervisor and Lead Data Analyst","ICT Business Analyst and Digital Marketing","ICT Technician","ICT Officer II","Technical Operational Manager","ICT Quality Assurance Officer"):
            self.assertIn(role,experience)
        for company in ("MEMA Holdings Limited","Vodacom Tanzania","Matheostechs","Ministry of Lands","Darego Enterprise","Tanzania Bureau of Standards"):
            self.assertIn(company,experience)
        self.assertIn("10 April 2025",experience)
        self.assertNotIn('class="resume-text"',experience)
    def test_no_new_profile_styles_on_original_pages(self):
        self.assertNotIn('href="css/profile.css"',self.index)
        self.assertNotIn("hero-profile",self.index)
        self.assertNotIn("profile-section",self.index)
        self.assertTrue('data-menuanchor="certificates"' in self.index)
    def test_integrated_certificates_after_education(self):
        anchors=re.findall(r'<div data-anchor="([^"]+)"',self.index)
        self.assertEqual(anchors,["page1","page2","page3","certificates","page4","page5","page6","page7"])
        content=self.index.split('<div data-anchor="certificates"')[1].split('<div data-anchor="page4"')[0]
        for value in ("AI-Native Development","24 October 2026","JavaScript","TypeScript","React","Next.js","HTML","CSS","Node.js","MySQL","Dart","Kotlin","Tizen"):
            self.assertIn(value,content)
        scripts=(ROOT/"js/scripts.js").read_text(encoding="utf-8")
        self.assertIn("'page3','certificates','page4'",scripts)
    def test_all_latest_projects_first_person_preview_repository(self):
        projects=section(self.index,4)
        descriptions=re.findall(r'<p class="work-description">(.*?)</p>',projects)
        self.assertEqual(len(descriptions),11)
        self.assertTrue(all(text.startswith(("I ","I’m ","My ")) for text in descriptions))
        self.assertEqual(projects.count('class="project-preview"'),11)
        self.assertEqual(projects.count('class="repository-button"'),11)
        self.assertNotIn("Request access",projects)
        self.assertIn('<dialog id="project-preview-dialog"',self.index)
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
