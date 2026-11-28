# Profile and certificates review

## Scope

My updated profile sections, certificates page and public CV, retaining my existing charcoal/yellow identity. The two project sections are protected by byte-for-byte regression tests. This is a local implementation review, not independent certificate authentication or a full legacy-site accessibility audit.

## Checks

- Nine content/privacy/preservation tests pass.
- Chrome checks at 1440×900, 390×844 and 320×844: headings are in the viewport after page transitions, no horizontal overflow, three loaded certificate previews, PDF view/download links, menu round trip, 11 current and three earlier project cards.
- Certificate-page keyboard checks: 13 named links with visible focus indicators; skip link activates.
- Reflow checked at 640 CSS px, equivalent to a 1280px desktop viewport at 200% zoom.
- Sample contrast ratios: body/card 9.56:1, secondary/card 9.18:1, accent/card 12.03:1, body/page 10.56:1, primary button 13.29:1.
- Reduced-motion preference disables new certificate-page transitions.
- Two-page public CV inspected visually and by text extraction; no home address, date of birth or referee contacts.
- JavaScript syntax check and Gitleaks directory scan pass. Project source/assets are not rewritten.
- CodeRabbit CLI is unavailable; review is local. Screen-reader speech, RTL and real mobile hardware are not verified.

## Final review score

**8/10 — PASS for this scope.**

- **jakub-krehel:** readable typography, consistent framing, clear download actions, first-person writing, visible focus and responsive layouts. The mobile overflow from an inherited global flex rule was corrected with page-scoped document/body styles.
- **designer-skills:** one clear page heading establishes entry; aligned columns and stacked mobile cards guide continuity; proximity associates dates/actions with each certificate; shared card styling establishes similarity/common region; section rules imply closure without extra panels; light document previews separate clearly from the dark ground.
- **Follow-up priorities:** validate with a screen reader and real mobile device; review legacy pagepiling/menu accessibility separately; add renewed Cisco evidence or other certificate documents only when supplied.

The website contains career highlights only. My downloadable CV holds my full professional history.
