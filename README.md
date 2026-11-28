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
- `certificates/` and `images/certificates/`: the three explicitly supplied documents and optimized previews
- `cv.pdf`: my public-safe CV; private home/birth/referee details are omitted

The original portfolio layout, About me, Contact, skills and home CV button are preserved. Education lists qualifications, schools and dates only. The separate certificates page is linked from the menu. Full professional history stays in the CV download. The Cisco document's validity ended on 24 October 2026; the site does not claim a current renewal or independent issuer verification.

Content/privacy/regression checks: `python -m unittest discover -s tests -v` (Python and `pypdf` required for the PDF check). The website itself still has no build-time dependency.

Project screenshots may show references or older builds and do not certify current release functionality. Existing template, library, artwork and third-party credits remain applicable. Brian Shipella's signature identifies the portfolio developer, not ownership of third-party trademarks or artwork.
