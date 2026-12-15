# NABVBL GitHub profile implementation handover

## A. Repository overview

- Repository · [nabvbl/nabvbl](https://github.com/nabvbl/nabvbl)
- Review branch · [`redesign/sculptural-engineering`](https://github.com/nabvbl/nabvbl/tree/redesign/sculptural-engineering)
- Audited implementation commit · `a034025b355b1c67e2e33f2f4dea33fca1c47f20`
- Base · `6b820c1872857a32cf7511d2f5f5994a2597955f` on `main`
- Pull request · [PR #2](https://github.com/nabvbl/nabvbl/pull/2)
- Starting working tree · Clean. The review branch was created from `origin/main`. The final documentation commit adds this handover and the latest visual evidence to the audited implementation. The ZIP’s `REVIEW_SNAPSHOT.md` records the final branch tip and working-tree status after that documentation commit.

```text
./
  README.md
  assets/brand/NABVBL-05C-cobalt.svg
  assets/hero/sculptural-engineering.webp
  assets/projects/kestrel-structure.webp
  assets/projects/snapnotes-capture.webp
  docs/design-system.md
  docs/review/EXTERNAL_ARTWORK_REQUESTS.md
  docs/review/IMPLEMENTATION_HANDOVER.md
  docs/review/PREVIOUS_IMPLEMENTATION.md
  docs/review/screenshots/desktop-before-after.webp
  docs/review/screenshots/featured-projects-light-1200.png
  docs/review/screenshots/latest-dark-1200.png
  docs/review/screenshots/latest-dark-390.png
  docs/review/screenshots/latest-dark-768.png
  docs/review/screenshots/latest-light-1200.png
  docs/review/screenshots/latest-light-390.png
  docs/review/screenshots/latest-light-768.png
  docs/review/screenshots/logo-comparison.png
  docs/review/screenshots/mobile-before-after.webp
  docs/review/screenshots/original-dark-390.png
  docs/review/screenshots/original-light-1200.png
  docs/review/screenshots/previous-dark-390.png
  docs/review/screenshots/previous-light-1200.png
  scripts/prepare-artwork.py
```

## B. Previous implementation summary

The extended [before-change audit](PREVIOUS_IMPLEMENTATION.md) lists every file added, removed, or modified by PR #1, along with the branches, history, generator, existing functionality, and open limitations.

The first redesign used a split SVG banner with the original cobalt logo and two original SVG project diagrams. A standard-library Python script embedded the official mark. The README placed three projects above grouped capabilities, research interests, a dated repository count, and contact. Additional work and professional background were available through native disclosures. A date-stamped public repository count relied on a manual update. There were no Actions workflows. The light logo field, geometric rules, and similarly proportioned diagrams made the profile feel flatter and more uniform than the supplied reference.

## C. Current implementation summary

- **Hero** · The supplied Reference A PNG is encoded at its original resolution and aspect ratio as WebP. All text, surfaces, and mark placement come from the source. The flat SVG and its embedding script were retired.
- **Featured projects** · Kestrel uses a crop of its official demo, with its cyan controls and visible scan results. SnapNotes uses a smaller crop from the official product screenshot, with its dark interface and lime controls. The images illustrate different interactions. Visual Cryptography stays text-led and links to example output.
- **Editorial hierarchy** · The introduction is a single paragraph with compact professional links. Project platform and release links are above the description. Four plain-language capability domains, two dated activity items, and a one-paragraph contact section let readers scan. All important content remains in Markdown.
- **Security** · Research interests are explicitly identified. The public security tooling and archived academic prototype link to their documentation. The section can accept dated research or disclosure entries when public evidence exists.
- **Continuity** · The official SVG, verified project links, education, role, grouped technical content, and native disclosures were retained. Existing portfolio links cover the additional private projects at the same public level of detail.
- **Documentation** · The new design system records the rules actually used. The original comparison files remain recoverable from `main` at the base commit and are superseded on this branch by screenshots of GitHub-rendered revisions.

## D. Complete README source

````markdown
![Mohd Nabil — Software. Systems. Security. The cobalt NABVBL mark sits within sculpted obsidian surfaces.](assets/hero/sculptural-engineering.webp)

I’m **Mohd Nabil**. I write tools for inspecting Windows processes, turning screenshots into searchable notes, and automating day-to-day operations.

[Portfolio](https://nabvbl.my/) · [LinkedIn](https://www.linkedin.com/in/nabvbl/)

## Selected work

### Kestrel

Windows x64 · [v1.0.0 release](https://github.com/nabvbl/kestrel/releases/tag/v1.0.0)

Kestrel brings live memory scans and structure inspection into one desktop workspace. Its Rust backend scans in parallel through Win32 APIs. The Tauri v2 interface lets you compare typed values, view raw bytes, and inspect loaded modules.

![Kestrel’s cyan-accented interface showing memory scan results beside the live structure inspector.](assets/projects/kestrel-structure.webp)

[Source](https://github.com/nabvbl/kestrel) · [Security policy](https://github.com/nabvbl/kestrel/security/policy)

### SnapNotes

Chrome extension · [Chrome Web Store](https://chromewebstore.google.com/detail/beeecpdopcpnffelegcphkgficlclcjm)

Select text in a slide, PDF, or video frame and save it as a searchable note. The Manifest V3 extension runs bundled Tesseract.js on-device and stores notes in IndexedDB. It also offers a separate Google Translate shortcut.

<img src="assets/projects/snapnotes-capture.webp" width="480" alt="SnapNotes’ lime-accented interface with a selected area above the extracted text and Save Note button." />

[Source](https://github.com/nabvbl/snapnotes) · [Privacy policy](https://nabvbl.github.io/snapnotes-privacy/)

### Visual Cryptography

A Python desktop prototype for visual secret sharing. Pillow and NumPy split a black-and-white image into two shares that reconstruct it when combined. Tkinter provides the image-selection and preview interface.

[Source and example output](https://github.com/nabvbl/visual-cryptography-python)

<details>
<summary>More projects</summary>

- [pwguard](https://nabvbl.my/#pwguard) · A local password audit and rotation tracker that checks breach exposure with HIBP’s k-anonymity API.
- [MailVault](https://nabvbl.my/#mailvault) · A self-hosted inbox for multiple Gmail accounts.
- [Boss Tracker](https://nabvbl.my/#boss-tracker) · A trading operations dashboard with MT5 balance imports.

</details>

## Engineering capabilities

**Systems software** · Windows process inspection with Rust and Win32, plus desktop UI work in Tauri, React, and TypeScript.

**Browser extensions and local data** · Manifest V3, JavaScript, local OCR with WebAssembly, and IndexedDB.

**Application security and delivery** · Audited an internal PHP/MySQL CRM for broken access control and implemented role-based permissions. Published a [reusable CI security baseline](https://github.com/nabvbl/devsecops-toolkit/blob/main/docs/baseline.md).

**Workflow automation** · Built AI-assisted messaging workflows, order reconciliation in Google Apps Script, and scheduled publishing with Python and Linux cron.

<details>
<summary>Experience, education, and certifications</summary>

**IT & AI Operations Intern** · AdDar Global Sdn. Bhd. (Addar Beauty), Kuala Lumpur · Sep–Dec 2026

- Implemented role-based permissions for sales agents and administrators in the internal CRM.
- Built customer service workflows and comment triage with keyword and negation filters and a deduplication window.
- Automated order reconciliation, scheduled publishing across 10 brand pages, and wrote system procedures and handover documentation.
- Helped assess prospective IT interns.

**Diploma studies in Computer Science (Cyber Security)** · UNIMY

- Dean’s List recognition with a 3.49 CGPA and Best Poster recognition for a final-year security auditing prototype.
- Served as Vice President of the UNIMY Cybersecurity Club and represented the school on the Student Representative Council.
- [Certification records](https://nabvbl.my/#certifications) cover Microsoft SC-900, ethical hacking, cryptography, databases, IoT, and security governance.

</details>

## Security work and research interests

My current interests are Windows internals, reverse engineering, and digital forensics. My public projects include [Kestrel](https://github.com/nabvbl/kestrel) for hands-on memory inspection and [Visual Cryptography](https://github.com/nabvbl/visual-cryptography-python) for experimenting with visual secret sharing. My [final-year security auditing prototype](https://nabvbl.my/#vulnerability-scanner) is documented in the portfolio and has been archived.

## Engineering activity

- **7 Dec 2026** · [Kestrel v1.0.0](https://github.com/nabvbl/kestrel/releases/tag/v1.0.0) shipped for Windows x64.
- **15 Dec 2026 snapshot** · [8 public repositories](https://github.com/nabvbl?tab=repositories). GitHub shows the [live contribution history](https://github.com/nabvbl).

## Contact

[Email me](mailto:mohdnabil805@gmail.com) about software, security tooling, or workflow automation. The [work log](https://nabvbl.my/diary) has longer notes on what I’m building.
````

## E. Visual asset inventory

| Path | Dimensions | Format | Bytes | Purpose and origin |
| --- | --- | --- | --- | --- |
| `assets/brand/NABVBL-05C-cobalt.svg` | 479.46 × 479.46 viewBox | SVG | 1,244 | Supplied official standalone mark and geometry reference |
| `assets/hero/sculptural-engineering.webp` | 2172 × 724 | WEBP | 297,708 | Supplied Reference A, same canvas, Pillow WebP encoding |
| `assets/projects/kestrel-structure.webp` | 909 × 280 | WEBP | 30,464 | Programmatic crop of public 1280 × 720 Kestrel demo still |
| `assets/projects/snapnotes-capture.webp` | 751 × 626 | WEBP | 35,930 | Programmatic crop of public SnapNotes screenshot |
| `docs/review/screenshots/desktop-before-after.webp` | 1128 × 875 | WEBP | 108,076 | Programmatic side-by-side excerpt from the two actual GitHub renders |
| `docs/review/screenshots/featured-projects-light-1200.png` | 758 × 1220 | PNG | 219,560 | Section excerpt from the actual desktop GitHub capture |
| `docs/review/screenshots/latest-dark-1200.png` | 758 × 2495 | PNG | 546,800 | Actual GitHub README browser capture |
| `docs/review/screenshots/latest-dark-390.png` | 324 × 2740 | PNG | 238,242 | Actual GitHub README browser capture |
| `docs/review/screenshots/latest-dark-768.png` | 406 × 2567 | PNG | 289,511 | Actual GitHub README browser capture |
| `docs/review/screenshots/latest-light-1200.png` | 758 × 2495 | PNG | 556,993 | Actual GitHub README browser capture |
| `docs/review/screenshots/latest-light-390.png` | 324 × 2740 | PNG | 240,790 | Actual GitHub README browser capture |
| `docs/review/screenshots/latest-light-768.png` | 406 × 2567 | PNG | 292,262 | Actual GitHub README browser capture |
| `docs/review/screenshots/logo-comparison.png` | 840 × 390 | PNG | 253,708 | Programmatic comparison of the official PNG and a crop from supplied Reference A |
| `docs/review/screenshots/mobile-before-after.webp` | 684 × 1164 | WEBP | 137,420 | Programmatic side-by-side excerpt from the two actual GitHub renders |
| `docs/review/screenshots/original-dark-390.png` | 324 × 6850 | PNG | 494,065 | Actual GitHub README browser capture |
| `docs/review/screenshots/original-light-1200.png` | 758 × 5436 | PNG | 848,017 | Actual GitHub README browser capture |
| `docs/review/screenshots/previous-dark-390.png` | 324 × 2383 | PNG | 123,768 | Actual GitHub README browser capture |
| `docs/review/screenshots/previous-light-1200.png` | 758 × 2136 | PNG | 158,049 | Actual GitHub README browser capture |
| `source-artwork/reference-a.png` (ZIP) | 2172 × 724 | PNG | 2,189,351 | Supplied RGB hero master |
| `source-artwork/kestrel-demo-frame.png` (ZIP) | 1280 × 720 | PNG | 524,725 | Programmatically extracted public demo frame |
| `source-artwork/snapnotes-original.png` (ZIP) | 1280 × 800 | PNG | 377,532 | Original public project capture |
| `source-artwork/NABVBL-05C-cobalt.png` (ZIP) | 2048 × 2048 | PNG | 59,964 | Supplied official transparent logo PNG |

No asset has separate light and dark variants. The mode pairs in the screenshot directory are captures of the same branch and assets under the two GitHub themes.

## F. Design system

See the [implemented design system](../design-system.md) for the actual palette, type hierarchy, image sizing, spacing, and workflow. The official accent is `#2854D8`. The hero pairs obsidian with lit cobalt relief and platinum typography. GitHub system sans-serif text, native H2 rules, and H3 project titles carry the rest of the page. The official mark and authentic UI serve as the imagery. The profile uses a single column, one full-width hero, a wide Kestrel excerpt, and a narrower SnapNotes figure.

## G. Automation and engineering

- Python with Pillow prepares the three WebPs in `scripts/prepare-artwork.py`. Validation used Pillow 11.3.0. The input hero was supplied by the owner. The Kestrel frame and SnapNotes source are from pinned versions of the public repositories. The exact input files are in `source-artwork/` in the local ZIP. They are sufficient to reproduce the three outputs without fetching from a service.
- GitHub reported zero registered workflows, and the branch contains no `.github/workflows/` files. There are no Actions permissions, deployment jobs, tokens in the code, analytics, externally hosted image widgets, or runtime API requests from the README.
- GitHub’s public repository API was used once to verify the count of eight. The dated count is manually maintained. Release, store, portfolio, and contribution destinations update independently.
- The local visual passes used GitHub’s Markdown API and GitHub-style CSS. The published validation used GitHub’s actual README renderer in Chromium/Edge and the GitHub light and dark colour modes. The automated screenshot helper is included in the ZIP as optional review tooling. The generated profile artwork itself needs no browser dependencies.

## H. Visual evidence

The full README screenshots below are from GitHub. Width refers to the browser viewport. The article occupies the available GitHub content column. GitHub’s sticky repository navigation was neutralized during capture to avoid covering the article in long screenshots.

| Revision | Desktop, 1200 px | Tablet, 768 px | Mobile, 390 px |
| --- | --- | --- | --- |
| Before PR #1 | [Light](screenshots/original-light-1200.png) | — | [Dark](screenshots/original-dark-390.png) |
| Before this correction | [Light](screenshots/previous-light-1200.png) | — | [Dark](screenshots/previous-dark-390.png) |
| This correction | [Light](screenshots/latest-light-1200.png) · [Dark](screenshots/latest-dark-1200.png) | [Light](screenshots/latest-light-768.png) · [Dark](screenshots/latest-dark-768.png) | [Light](screenshots/latest-light-390.png) · [Dark](screenshots/latest-dark-390.png) |

- [Desktop before and after](screenshots/desktop-before-after.webp)
- [Mobile before and after](screenshots/mobile-before-after.webp)
- [Featured project images and links at desktop width](screenshots/featured-projects-light-1200.png)
- [Official logo silhouette beside the mark in Reference A](screenshots/logo-comparison.png)

The first preview pass identified the small embedded hero copy, the low-resolution first Kestrel excerpt, and crowded project metadata at phone width. The second used a focused crop of the higher-resolution Kestrel video, simplified the platform rows, and set the SnapNotes image to a smaller desktop width. The actual GitHub view was checked again at all six combinations.

## I. Validation results

| Check | Result |
| --- | --- |
| Links | 18 unique HTTPS links checked. Seventeen returned HTTP 200. LinkedIn rejected the automated request with 999, and its address matches the site’s published profile link. Email uses the address already published on the portfolio. |
| Portfolio fragments | Section IDs for career credentials and project references were checked against the published portfolio HTML. |
| Image paths | All three README images resolved and loaded on GitHub at all six viewports and theme combinations. Each image has descriptive alt text. |
| Browser and responsive layout | GitHub’s rendered article had no horizontal overflow at 1200, 768, and 390 px. The disclosures opened and closed at each width in both themes. |
| Workflows | GitHub Actions reported zero workflows. There was no workflow run to validate. |
| Hero fidelity and size | Source PNG 2,189,351 bytes. WebP 297,708 bytes at the same 2172 × 724 size. It is about 86% smaller, with a measured full-image PSNR of 40.34 dB. No crop, stretch, artwork regeneration, or overlay was applied. |
| Accessibility | Links and content remain selectable. Images supply alt text and nearby descriptions. The project screenshots are illustrations, so their small embedded UI text does not carry essential content. The full-page comparison is supplemental. |
| Reproducibility | All three WebPs reproduced byte for byte with the same Pillow version and shipped inputs. |

## J. Outstanding design concerns

- The sculptural face recognizably follows the official silhouette, but the artwork’s perspective, lighting, and occlusion change its outlines. Exact geometry would require editing the original layered artwork or masking the official vector under the highlights and foreground. A flat replacement would lose depth.
- The smallest text in the 3:1 hero is very small at 390 px, and the dark blue lettering has lower contrast than the name. Both are baked into the supplied image. The Markdown introduction stays readable. A separately art-directed mobile master could give the supporting line more space at the cost of managing a second hero asset.
- The Kestrel excerpt is sharper than the first draft, but the demo already has motion treatment and antialiasing baked into it. A purpose-shot, near-native screenshot would improve small controls. SnapNotes has a tiny published source UI, and its left-aligned narrow capture leaves intentionally open space on desktop.
- The capability and research sections are the most conventional visually. They use GitHub’s native type and spacing to stay accessible. A future documented research release would give that area a stronger editorial anchor.
- The repository snapshot requires manual maintenance. The branch awaits approval before any merge to `main`.

## K. External artwork requests

The [production brief](EXTERNAL_ARTWORK_REQUESTS.md) provides a complete prompt and deliverable specification for an optional geometry-accurate hero master. The current branch is reviewable with the existing artwork, and the other sections have no dependency on that external work.
