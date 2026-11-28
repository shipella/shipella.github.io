# Profile and certificates review

## Current scoped update — supersedes the records below

The owner approved updating work information in the original résumé layout, inserting certificates and coding/frontend skills directly after Page 3, and improving Latest Projects only. All 11 projects have first-person descriptions, enlarged screenshot previews and yellow repository links, including private repositories. Repository visibility is unchanged.

Nine regression/content tests pass. Chrome at 1440×900, 390×844 and 320×844 confirms six CV roles plus the retained earlier Techno Brain role, three education rows without descriptions, eight-section navigation order, three certificate documents, four coding skill groups, 11 repository links and 33 preview open/close cycles. Close, Escape, backdrop dismissal, keyboard focus return and no background page navigation while a preview is open are checked. No horizontal overflow or uncaught JavaScript errors appeared.

**Current scoped review: 8.5/10 — PASS.**

- **jakub-krehel:** original résumé structure and typography retained; consistent image-led tile layout; first-person writing; readable charcoal/yellow controls; named buttons and native modal with visible keyboard focus, Close/Escape support and focus restoration. Unrelated original page markup is regression-protected.
- **designer-skills:** heading-to-grid hierarchy is clear; consistent image/title/actions establish similarity; card boundaries keep descriptions and actions in a common region; proximity groups metadata; aligned tile edges establish continuity; restrained section rules imply closure; dark scrim clearly separates the preview from its background.
- **Follow-up priorities:** real screen-reader and mobile-hardware checks remain advisable. Legacy carousel, contact-form backend and original-page contrast are outside this scoped update.

## Owner-requested restoration — supersedes the profile review below

The owner requested restoration of the original page formats. Home, core skills, both project sections, About me and Contact now match `d42561b` exactly. The résumé retains its original layout and experience column; only education entries are updated to qualification, school and dates, without descriptions. Home contains only its original Download my CV button. Certificates remain on the separate page, reachable from the menu.

Seven regression tests and Chrome checks at 1440×900, 390×844 and 320×844 pass. Original carousel and contact-form markup are restored, not redesigned. The original contact form's GitHub Pages backend limitation remains unchanged.

**Restoration review: 8/10 — PASS for the requested scope.** jakub-krehel: original UI, layout, typography, color and copy preserved; no new control styles on original pages. designer-skills: original hierarchy, grouping, alignment and figure-ground preserved rather than reinterpreted. Follow-up: none required for this restoration; legacy accessibility and contact-form functionality are outside this change. The earlier review below records the superseded implementation, not the current main-page design.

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
