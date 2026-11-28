# CV and Certificates Implementation Plan

**Goal:** Update my portfolio from the supplied CV and add a first-person certificates showcase without changing either project section.

**Approved approach:** Standalone `certificates.html`, revised existing skills/résumé/about/contact sections, and a public-safe `cv.pdf`.

**Architecture:** Keep the static HTML/CSS/jQuery site and its seven page anchors. Add scoped styles for revised profile content and a separate responsive certificate page. Publish only the three explicitly supplied certificate documents, never other files from the certificates directory.

## Tasks

- [x] Add failing content/privacy/regression tests: four career highlights, education dates, certificate metadata and expiry, first-person copy, existing project sections unchanged.
- [x] Inspect the three supplied PDFs. Produce optimized preview images and copies under `certificates/`. Treat issuer links as issuer links, not independent validation.
- [x] Generate a new public-safe CV from the approved information using ReportLab. Omit birth date, home address and referee contact details; retain professional contact information and “References available on request.”
- [x] Update `index.html`: introduction, actual skill categories rather than unsupported percentages, four short career highlights, education, about and professional contact links. Keep full role details in the CV download. Preserve project markup and project assets exactly.
- [x] Add `certificates.html`: three document cards, issue/validity information, PDF view/download links and a concise software skill list. Link to the CV rather than listing all other qualifications.
- [x] Add `css/profile.css` with the existing charcoal/yellow/Montserrat identity, readable type, focus styles, responsive layouts and reduced-motion handling.
- [x] Run content tests, PDF text/privacy checks, JavaScript syntax checks, secret scan and browser checks at desktop, 390px and 320px. Check all certificate assets and original project navigation.
- [ ] Review the rendered output and report a scoped final review score. Commit only intended files, push normally, verify the matching GitHub Pages build and live page/assets.

## Content rules

- New and revised prose uses “I” and “my”; do not claim sole authorship of third-party software.
- Current role: Lipa Supervisor and Lead Data Analyst, MEMA Holdings Limited, 10 April 2025–present.
- Cisco credential: earned 24 October 2023; supplied document valid through 24 October 2026; validity ended and no renewal supplied.
- Information Classification and Data Protection Training: completed 23 November 2026, one-minute course as stated by the document; do not invent an issuer.
- AI-Native Development: issued 20 February 2026 by certificates.dev as printed; no independent authenticity assertion.
- JavaScript, MySQL, React, Node.js and TypeScript qualifications are CV-listed only unless supporting documents are supplied.
- User clarified: update existing information with highlights only, not a transcription of the full CV. Do not add referees or exhaustive employment/qualification lists to the website.
