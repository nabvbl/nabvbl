# NABVBL profile design system

The profile introduces Mohd Nabil through a short identity panel, a few projects with public evidence, and links to the engineering archive. Use the portfolio for longer case studies and the profile for a quick technical read.

## Brand and typography

| Role | Value | Use |
| --- | --- | --- |
| Official cobalt | `#2854D8` | Logo, hero rule, active region, diagram strokes |
| Obsidian | `#11151E` | Hero text field |
| Deep graphite blue | `#15213D` | Kestrel memory diagram |
| Pale blue | `#E8EDFA` | Hero logo field |
| Platinum | `#F4F6FB` | Hero title |
| Steel blue | `#BCC8E2` | Secondary hero type |

The original supplied SVG lives at `assets/brand/NABVBL-05C-cobalt.svg`. Its paths, view box, fill, and transparent canvas are preserved. The same cobalt is present in fully opaque pixels of the supplied PNG. The hero places the original mark on a solid pale field so it has the same contrast in GitHub light and dark themes.

GitHub sets the README typography. SVGs use system sans-serif fonts with no font requests. The three illustrations have fixed internal coordinates and scale to their container. Pair diagram labels with descriptive alt text and explain the capability in the surrounding Markdown.

## Asset generation

Run `python scripts/build-hero.py` from the repository root with Python 3.10 or later. The script embeds the official logo in the hero and writes deterministic UTF-8 SVG. Commit the generated hero with its source changes. Project diagrams in `assets/projects/` are hand-authored SVGs. Keep SVG illustrations self-contained and use relative paths in the README so GitHub resolves them against the branch being reviewed.

## Content maintenance

- Feature a project when there is a source repository, release, product page, or other evidence a reader can inspect. Start with the problem and explain the implementation in one or two short paragraphs. Add a diagram when it clarifies the project.
- Use the research interests section for work in progress. Add a separate dated item with a public link when a publication, advisory, or write-up is available.
- When updating engineering activity, verify the repository count via the [public GitHub profile API](https://api.github.com/users/nabvbl) and update its date. Link to the source release directly. GitHub provides the live repository index and contribution history.
- The profile uses no scheduled workflows. The dated repository count needs occasional manual updates, and the README renders without external widgets or calls to GitHub's API from the page.

## Review previews

The comparison images show the same opening portion of each README at the same viewport width. The baseline is commit `a6ec784`. Both previews use HTML from GitHub's Markdown API and GitHub-style CSS.

- [Desktop comparison, light theme](desktop-comparison.webp)
- [Mobile comparison, dark theme](mobile-comparison.webp)
