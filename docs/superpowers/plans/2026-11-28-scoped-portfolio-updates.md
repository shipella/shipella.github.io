# Scoped portfolio updates

**Approved scope:** Update CV work information within the original résumé design; insert certificates and coding/frontend skills immediately after Page 3; improve Latest Projects only with first-person tile descriptions, image enlargement and yellow repository buttons for every repository.

**Preserve:** Home and its original CV button, core skills, education list format, Earlier Projects, About me and Contact. Do not change repository visibility or add unrelated personal content.

## Inline execution

- Add failing tests in `tests/test_profile.py`: six CV roles, unchanged surrounding pages, certificates directly after Page 3, 11 first-person project tiles/preview controls/repository buttons.
- Update only the résumé experience rows in `index.html`, keeping `.col-resume`, `.resume-row`, `.resume-type`, `.resume-study` and `.resume-date`.
- Insert `data-anchor="certificates"` after Page 3. Reuse supplied assets and accurate dates; place JavaScript, TypeScript, HTML, CSS, React, Next.js, Node.js, MySQL, Flutter/Dart, Kotlin/Compose and Tizen in compact skill groups on that same section.
- Update the pagepiling anchor list and menu order, preserving existing `#page4`–`#page7` links.
- Update Latest Projects descriptions, screenshot buttons and yellow repository links. Preserve all 11 repositories and clearly identify private access without changing permissions.
- Add isolated `css/portfolio-updates.css` and `js/portfolio-updates.js`. Use a native preview dialog, Escape/close/backdrop dismissal, keyboard focus restoration, reduced-motion handling and disabled background pagepiling while open.
- Test content, original-page preservation, 320/390/1440px layouts, navigation order, all previews and repository links, zoom/reflow and PDF assets. Review only the requested changed surfaces.
- Commit intended files, push and verify the matching Pages build and live committed assets.
