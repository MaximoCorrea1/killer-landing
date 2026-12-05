# Sourcing and licensing
> **Read when:** an asset, icon, 3D model, animation or photo comes from outside the repo, or before shipping any file you cannot cite a licence for. **Rules:** IMG-004, IMG-005, IMG-006, ILLUS-001, 3D-004, ART-007, COPY-007, TYPO-022. **Evidence:** ../killer-landing/references-db/research/assets.md (sections 8, 8.1, 9.1; corrections log G12).

## Core idea
Visible is not licensed. A licence you cannot cite with a URL is no licence. Tier 0: nothing ships without a provenance row, nothing is hotlinked, no reference image is reused. Licence terms below were read by the research specialist from the cited pages on 2026-12-02 and change over time: re-open the page at use time and record the retrieval date.

**Verification status.** Reviewer-confirmed (re-fetched): unDraw's ban on AI/ML training, Poly Haven CC0, Spline's watermark-free export being paid. **Unsplash and Pexels: fetched by the specialist, not re-verified by the reviewer (401/403): treat as unconfirmed until someone opens the pages.** Every other row: read by the specialist only. Not re-fetched in this build.

## Decisions

### Licence table
| Source | What it permits | Attribution | Restrictions stated | URL |
|---|---|---|---|---|
| Unsplash (unconfirmed) | free download and use, commercial and non-commercial | not required (appreciated) | no selling unmodified; no compiling into a competing service. Identifiable people, trademarks, hotlinking: not addressed on the page | https://unsplash.com/license |
| Pexels (unconfirmed) | free photos and videos, edit allowed | not required | no selling unaltered; no implying endorsement by identifiable people; no use as trademark or business name; no redistribution on other stock sites | https://www.pexels.com/license/ |
| Poly Haven | CC0: HDRIs, textures, 3D models | none | CC0 covers assets only (site text, logos, user renders need permission); ToS bans scraping; AI training not addressed | https://polyhaven.com/license |
| Kenney | public domain CC0, commercial OK | none | none stated; game-style assets rarely fit a premium page | https://kenney.nl/support |
| ambientCG | CC0 1.0, previews included | optional | none listed; PBR textures for Blender and CSS | https://docs.ambientcg.com/license/ |
| Spline community files | CC BY 4.0 (a search summary claiming CC0 was wrong) | required: credit, licence link, indicate changes | plan limits on export (next row) | https://docs.spline.design/basics/community-platform |
| Spline plans | free: web exports carry a watermark; code export Pro and above; Hobby and above remove the 3D watermark | n/a | commercial use per plan not stated on the pricing page; export menu lists GLB/GLTF, PNG/JPG, MP4/WebM, limits per plan NOT CHECKED. Spline library models: NOT VERIFIED | https://www.spline.design/pricing |
| LottieFiles free animations | commercial use allowed | optional | no extra terms imposed; modifications are derivatives under the same terms; resale, standalone use, trademark, AI training not addressed. Per-file overrides NOT CHECKED | https://lottiefiles.com/page/license |
| Rive community and marketplace | shared under CC BY | required | Rive page silent on commercial use; CC BY permits it with credit (https://creativecommons.org/licenses/by/4.0/); CC BY version not stated; Rive runtime licence NOT CHECKED | https://www.rive.app/docs/community/marketplace-overview |
| Lucide | ISC, plus MIT for Feather-derived icons | copyright notice stays in copies | keep the licence note in the repo | https://lucide.dev/license |
| Phosphor | MIT | notice in copies | as MIT | https://github.com/phosphor-icons/core |
| Heroicons | MIT (Tailwind Labs) | notice in copies | as MIT | https://github.com/tailwindlabs/heroicons/blob/master/LICENSE |
| unDraw | free commercial and non-commercial | not required | no packs or redistribution; no competing service; **no AI/ML training or fine-tuning without written permission**; included logos belong to their owners | https://undraw.co/license |
| Open Peeps | CC0 (Pablo Stanley) | not required | none stated | https://www.openpeeps.com/ |
| Humaaans | CC0 (Pablo Stanley) | not stated | none stated | https://www.humaaans.com/ |
| three.js, React Three Fiber | MIT | notice in copies | as MIT | github.com/mrdoob/three.js, github.com/pmndrs/react-three-fiber (raw LICENSE files read) |
| lottie-web | MIT | notice | as MIT | per the specialist (Bodymovin 2015) |
| Blender | GPL software; the specialist records the output as yours, textures from CC0 sources only | none | not re-fetched here | blender.org |

Fit note: Open Peeps, Humaaans and unDraw are corporate-Memphis people packs. ILLUS-001 and ANTI-003 forbid them by default; a playful brand may use a CC0 pack as its deliberate medium (ART-003).

### Fonts
Font licences, hosting and loading belong to ../killer-landing/knowledge/typography.md (TYPO-022). Do not duplicate them here; a font with no licence line is a tier 0 finding like an image.

### Procedure
1. Prefer real material from the repo, product or user. Log it `origin: user-supplied` and ask the user to confirm they may use it.
2. Need an external file: pick a source above, download, **self-host**, record the page URL (not the CDN link) and the retrieval date.
3. Check the restriction column against the use. Examples: Pexels portraits are mood only, never "customers"; CC BY needs a visible credit line on the page or in a credits page; free Spline exports are not for client work.
4. Process (crop, grade, convert) per recipes.md, then fill the provenance row with real weights.
5. `rg -n "https?://(images\.unsplash|images\.pexels|cdn\.)" src` returns nothing (IMG-004).
6. Reference images (repo-root screenshots, Dribbble/X concepts, corpus files) are evidence, never assets (IMG-005). Measuring their colours or proportions is fine. Check: PIL average-hash every shipped image against the references; Hamming distance 6 or less means a copy; none allowed.

### Visible is not licensed
| Thought | Reality |
|---|---|
| "It is on Google Images / Dribbble / the competitor's site" | Not a licence. Rebuild the idea from licensed or authored material |
| "The pack is CC0, so people-illustration is fine" | Licence yes, fit no (ILLUS-001); log it |
| "Free to use means free to hotlink" | Self-host; hotlinking is a dependency and a risk |
| "Stock face = customer" | Endorsement risk and fake proof (Pexels; COPY-007) |
| "The Spline embed works" | Free-plan watermark; CC BY credit still due (3D-004) |

### AI-generated imagery: open licensing gap
Not researched. This kit makes no claim about ownership, registrability, the generator's terms, reproduction of protected works, or disclosure duties. No generator is configured in this environment, so the case arises only when the user supplies output or configures one. Interim handling (IMG-004): provenance row with `origin: generated-external`, generator name and version, terms URL, retrieval date, `licence: UNVERIFIED`; ship only after the user confirms. The agent decides nothing. unDraw's AI-training ban concerns using unDraw assets to train models, not generated output.

### Provenance record template
One row per asset in `assets/PROVENANCE.yaml` (code-authored CSS, SVG and shaders use `origin: authored-code`, no external licence).
```yaml
- id: hero-sky
  job: "metaphor | proof | depth | guide | tactility"      # ILLUS-002
  class: product | supplied | authored | rendered | typographic | stock-generic   # ANTI-003
  art_direction_fit: "light/material/era/palette/camera match to ART-001"
  origin: downloaded | user-supplied | authored-code | rendered-local | generated-external
  source_url: ""            # the page, not the CDN link
  retrieved: 2026-12-02
  type: photo | render | svg | css | webgl | video | icon | font-link
  licence: "CC0 | Unsplash | Pexels | CC BY 4.0 | MIT | ISC | proprietary | UNVERIFIED | n/a"
  licence_url: ""
  attribution: "text and where it appears, or none required"
  restrictions: "e.g. no selling unmodified; no implied endorsement"
  format: "avif+webp | svg | mp4+webm"
  dimensions: "1600x1000 @1x, 3200x2000 @2x"
  weight_kb: {avif: 0, webp: 0}        # real file sizes, never estimates
  loading: "eager+fetchpriority=high (LCP) | lazy | on-interaction"
  dependencies: "none | three@<pinned> (MIT) | rive-canvas"
  performance_impact: "LCP candidate? blur area? GPU frame cost? capture.py figures"
  alt_or_aria: "alt text, or aria-hidden with the reason"
  fidelity_vs_intent: "F1-F4 and the one-line gap"           # ART-007
  placeholder: false        # true: a slot awaits the real asset
```
Rendered assets also record the script path, the textures' licences and the tool version (3D-005). Spline and Rive community files: `attribution: "<title> by <author>, Spline Community, CC BY 4.0"`, `restrictions: indicate changes`.

## How it changes by archetype
| Archetype | Sourcing pressure |
|---|---|
| Quiet Product Stage, Night Stage, Blueprint | mostly authored code and one icon family; few external files |
| Sky and Glass | one licensed or baked sky; the rest authored |
| Scene as Place, Editorial, Documentary | the licence-heavy ones: licensed or user imagery, one grade, real captions; no stock faces |
| Object Stage | own Blender render; textures CC0 with rows |
| Playful World | own pixel or vector cast; a CC0 pack only as a declared medium |
| Playful Maximalist | own shapes, stickers and characters from one system; a CC0 pack only as a declared medium; licensed hand-drawn marks get a row (GENERAL RECOMMENDATION, no corpus) |
| Typeset / Printed Ephemera | lightest asset load: authored CSS and SVG rules and ornaments; the licence pressure is the fonts (TYPO-022), any textures or scans of real printed matter (owned or licence row), and no stock vintage packs; no images to host (GENERAL RECOMMENDATION, no corpus) |

## Failure modes
| Failure | Fix |
|---|---|
| Remote `<img src="https://images.unsplash.com/...">` | download, self-host, row |
| CC BY animation with no credit | credit line plus row |
| Watermarked Spline embed on a client page | export GLB/PNG/video from a paid plan or drop it |
| Reference crop shipped | replace; hash check (IMG-005) |
| Generated image shipped as final | `licence: UNVERIFIED`, user confirms |
| Licence page changed since 2026-12-02 | re-read at use time and update the row |

## Checks
- Asset files equal provenance rows; each has licence, licence_url, attribution, weight (IMG-004).
- Zero third-party image origins in HTML/CSS (IMG-004 grep).
- Every `generated-external` row has generator, terms URL, `licence: UNVERIFIED` until confirmed.
- Average-hash distance to every reference image is above 6 (IMG-005).
- Credits present for each CC BY row; `data-placeholder` items listed in the report (ART-007, ANTI-006).
