# Brian Shipella — Portfolio

**Author:** Brian Shipella

**Developer signature:** SHIPELLA.STUDIO

[Live portfolio](https://shipella.github.io/) · [Latest projects — Page 4](https://shipella.github.io/#page4)

The latest-projects section showcases eleven project workspaces using locally hosted, optimized previews from their supplied screenshot folders. Private repositories are explicitly marked and offer an access-request link. PDF TZ is a screenshot-only archive, not a runnable application.

## Run locally

```powershell
python -m http.server 8080
```

Open `http://localhost:8080/#page4`. This is a static site; it does not need Node dependencies or a build step. Existing JavaScript dependencies are vendored in `js/`; Google Fonts requires network access.

## Structure

- `index.html`: seven portfolio sections, with Latest Projects at `#page4` and the original project cards and hover backgrounds preserved separately at `#page5`
- `css/projects.css`: responsive project showcase styles
- `images/projects/`: optimized project previews
- `js/scripts.js`: existing page navigation and interactions
- `certificates.html`: my three supplied certificate documents and software skills
- `css/profile.css`: styling for the separate certificate page only; not loaded by the original portfolio
- `css/portfolio-updates.css`: isolated latest-project tiles, integrated credentials section and preview dialog styles
- `js/portfolio-updates.js`: click-to-enlarge image previews, focus restoration and background-scroll handling
- `certificates/` and `images/certificates/`: the three explicitly supplied documents and optimized previews
- `cv.pdf`: my public-safe CV; private home/birth/referee details are omitted

Home, core skills, Earlier Projects, About me and Contact retain their original markup and style. Education lists qualifications, schools and dates only. Experience includes the six updated CV roles plus the earlier website-listed Techno Brain role, in the original résumé row format.

Certificates and coding/frontend skills are together in the scrolling portfolio immediately after Page 3 (`#certificates`). The older `certificates.html` URL remains available. Existing `#page4`–`#page7` links keep their destinations; pagepiling now has eight sections.

All 11 Latest Projects tiles use first-person descriptions, clickable enlarged previews and a yellow **View repository** link, including private repositories. The viewer closes via Close, Escape or the backdrop and restores focus. Private repository permissions are unchanged. The Cisco document's validity ended on 24 October 2026; no renewal or independent issuer verification is claimed.

Content/privacy/regression checks: `python -m unittest discover -s tests -v` (Python and `pypdf` required for the PDF check). The website itself still has no build-time dependency.

Project screenshots may show references or older builds and do not certify current release functionality. Existing template, library, artwork and third-party credits remain applicable. Brian Shipella's signature identifies the portfolio developer, not ownership of third-party trademarks or artwork.
