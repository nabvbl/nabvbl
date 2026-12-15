# External artwork request

## Optional hero master with a geometry-accurate mark

The review branch already ships the supplied hero. Request this variant if the sculptural mark needs to match the official vector exactly. The official silhouette has no perspective skew, and the artwork’s lower diagonal foreground plane obscures part of the mark. That combination makes a simple flat overlay unsuitable.

| Field | Specification |
| --- | --- |
| Asset name | NABVBL sculptural hero geometry master |
| README section | Opening profile hero |
| Canvas | 2172 × 724 px, 3:1 |
| Composition | Use the supplied hero as the base. Keep left typography, layout guides, framing, and the foreground plane. Limit edits to the logo and its material effects. |
| Direction | Obsidian, directional cobalt edge light, fine material grain, and deep relief consistent with Reference A. Keep the official cobalt anchor at `#2854D8`. |
| Required copy | Preserve **NABVBL**, **Mohd Nabil**, **Software. Systems. Security.**, and **Building practical tools, exploring complex systems, and engineering solutions that matter.** in their original positions. |
| Inputs | `source-artwork/reference-a.png` and `assets/brand/NABVBL-05C-cobalt.svg` from the local review ZIP |
| Outputs | Full-resolution RGB PNG master plus an optional separate transparent mark layer. Deliver the optimised WebP at `assets/hero/sculptural-engineering.webp`. |

### Prompt to send with both assets

> Edit the supplied 2172 × 724 NABVBL hero. Use the original artwork as the base image and keep the existing type, colours, composition, crop, and sculptural background. In the right-hand sculpture only, replace the existing cobalt face geometry with the supplied NABVBL vector as an immutable mask. Preserve the upper curve, the negative-space cut, both stems, and the fine inner tail at their original proportions. Transform the whole mask uniformly if it needs to fit the composition. Apply the existing material texture, directional cobalt highlights and shadows within the exact face mask. Let the existing foreground plane occlude the same lower region by using a separate mask. Keep the logo placement and apparent scale consistent with Reference A. Keep the title and supporting copy pixel-identical to Reference A. Deliver a 2172 × 724 RGB PNG plus, if possible, a separate logo layer before foreground occlusion. Provide a vector overlay on the unoccluded layer so the silhouette can be checked. If the editor cannot retain the exact mask or protect the title, return a layered compositing brief for a designer instead of inventing a new mark.

The Kestrel and SnapNotes images are authentic public product captures. Future improvements to those images can come from fresh native-resolution captures of the projects.
