# NABVBL sculptural engineering design system

## Colour and material

| Role | Reference | Application |
| --- | --- | --- |
| Official cobalt | `#2854D8` | Original NABVBL brand SVG and geometry reference |
| Obsidian | `#080C14` | Approximate shadows sampled from the hero |
| Platinum | `#F0F0F2` | Approximate high-value hero typography |
| Steel | `#C3C7D2` | Approximate hero supporting copy |
| Product accents | Kestrel cyan and SnapNotes lime | Original UI accents in the public project captures |

The hero carries the material texture, subtle construction lines, and directional cobalt lighting. Its title sits in the quiet dark left field. Larger curved surfaces lead into the sculptural mark at right. The delivery asset preserves the entire 3:1 source composition. Product images preserve their original colours and use real interfaces as evidence of what the prose describes.

## Type, spacing, and structure

The supplied hero typography remains part of the artwork. Important identity and project information also appear in selectable text. GitHub controls the README system type, margins, link colours, and heading dividers. H2 headings divide work, capabilities, research, activity, and contact. H3 headings introduce projects, followed by a compact platform and release line. Body text uses short paragraphs, and native disclosures keep additional project and career information available.

There is no custom icon set. The official mark is the central brand reference, and the product visuals show their own UI. Native GitHub heading rules separate major sections. Regular paragraph breaks control spacing without empty rows or forced line breaks.

## Responsive artwork

The single-column README follows GitHub’s available width. The hero and Kestrel excerpt scale down together with the article. SnapNotes is capped at 480 px wide and scales below that. Images have alt text. The hero’s smallest embedded line is fine detail at phone widths, so the readable introduction and project summaries carry the profile’s meaning. The assets are self-contained and the same files are served in both themes. GitHub supplies the surrounding surfaces, body contrast, and focus treatment.

## Asset production

`scripts/prepare-artwork.py` uses Python and Pillow with WebP support. The public repo includes the optimised outputs. The local review ZIP includes all three generator inputs under `source-artwork/`. The Kestrel PNG input is a still extracted at approximately 00:09.333 from the [pinned public MP4](https://github.com/nabvbl/kestrel/blob/516bd9108150c1e5141e0c49c59154cd03ca2c2b/public/brand/kestrel-demo.mp4). The SnapNotes PNG is the [pinned repository screenshot](https://github.com/nabvbl/snapnotes/blob/141348096c00998c9af8a9ec96cb972c6b24a31e/screenshots/screenshot-1.png). Run from the repository or ZIP root:

```sh
python scripts/prepare-artwork.py --hero source-artwork/reference-a.png --kestrel source-artwork/kestrel-demo-frame.png --snapnotes source-artwork/snapnotes-original.png
```

For future features, add a release or evidence link beside the project, explain the implementation in text, and add a local graphic when it clarifies the work. For published research, append dated entries with primary links under Security work and research interests. Update the repository snapshot with a date and a verified count.

The [review packet](review/IMPLEMENTATION_HANDOVER.md) records the audited snapshot, visual evidence, and remaining limitations.
