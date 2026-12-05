# Reference record schema, vocabularies and evidence method

Every analyst writes records in exactly this shape so the database stays queryable. Tags outside a vocabulary are allowed only as `other:<kebab-tag>` (the synthesis pass normalizes them).

## Evidence levels (use these words exactly)

| Level | Means | Example |
|---|---|---|
| VERIFIED | Directly measured or read from pixels/source | hex sampled with PIL; headline text read; page height |
| STRONG | Highly plausible from visual evidence | "neo-grotesque sans, tight tracking"; DPR 1 |
| WEAK | Possible, thin support | "probably animated on scroll" |
| UNKNOWN | Cannot be determined | original font family; JS library from a screenshot |

Never name a font family, library or technique as fact from a screenshot. Candidate fonts go in `candidate_fonts` with a reason; libraries only come from the live-site forensics pass.

## Measuring (use PIL on the ORIGINAL file, not on tiles)

```python
from PIL import Image
im = Image.open(os.path.join(os.environ["KL_CORPUS"], "<file>")).convert("RGB")
patch = im.crop((x0, y0, x1, y1))            # sample a flat area
print('#%02x%02x%02x' % patch.resize((1,1), Image.BOX).getpixel((0,0)))
```

- Colours: sample flat patches; report hex; mark `VERIFIED (sampled, JPEG ±3)`.
- Sizes: find bounding boxes of foreground pixels (threshold against the local background). Full pages: px = CSS px at a 1920 viewport (STRONG). Concepts: report as % of artboard width, or normalized to a 1440-wide frame, marked WEAK.
- Font size from cap height: `font_size ≈ cap_height / 0.70` (grotesques 0.68–0.73; serifs vary) → STRONG ±8 %. Line height = baseline-to-baseline distance.
- Container: left/right edges of the main content column across ≥3 sections.
- Section padding: vertical gap between the last element of one section and the first of the next.
- Radii/shadows: crop at native resolution and look; estimate radius from the corner curve (± 4 px).

## Capture artifacts are clues, not design decisions

Blank or half-faded blocks ⇒ likely scroll-triggered reveal that never fired (motion clue, STRONG). Missing images ⇒ lazy loading. Repeated or absent header ⇒ sticky/fixed nav (STRONG). Record these under `capture_artifacts` and `motion.inferred`.

## Observation format (in the batch markdown)

`OBS-<ref#>-<nnn> | region | kind | confidence | statement | numbers`
- region: nav, hero, section-<n>, transition-<n>-<n+1>, footer, global
- kind: observed | measured | inferred
- Example: `OBS-011-004 | hero | measured | VERIFIED | Headline 2 lines, cap height 62 px ⇒ ≈ 88 px font size; centred; second line #8a8a8a | cap=62, lh=96`

## YAML record (`research/refs/REF-XXX.yaml`)

```yaml
id: REF-0XX
identity:
  site: ""                  # brand as visible
  site_confidence: STRONG
  url: null                 # only if visible in the image
  category: ""              # vocab: industries
  source_type: live-capture | design-concept
  files: {original: "", tiles_dir: "research/tiles/REF-0XX", overview: "research/overviews/REF-0XX_overview.jpg", crops: []}
  viewport: {width_css: 1920, confidence: STRONG}
  page_height_px: 0
aesthetic:
  primary: []               # vocab: aesthetics (1-2)
  secondary: []             # 0-3
  mode: light | dark | mixed
  one_line: ""              # what it feels like, specific
hero:
  composition: ""           # vocab: hero compositions
  alignment: center | left | right | split
  dominant_focal_point: ""
  eye_path: []              # first, second, third
  headline: {text: "", lines: 0, cap_height_px: 0, font_size_est_px: 0, line_height_est: 0, max_width_px: 0, confidence: ""}
  subheadline: {text: "", font_size_est_px: 0, max_width_px: 0}
  ctas: [{label: "", role: primary|secondary, style: "", height_px: 0, radius: ""}]
  nav: {style: "", height_px: 0, items: 0, cta_in_nav: "", logo: ""}
  fold: ""                  # what sits at y=1080 and why
typography:
  display: {classification: "", character: "", weight_est: "", tracking: tight|normal|loose, case: ""}
  body: {classification: "", size_est_px: 0, line_height_est: 0, color: ""}
  accents: []               # e.g. serif italic word, mono labels
  scale_observed_px: []     # distinct sizes seen, largest→smallest
  candidate_fonts: []       # [{name, reason}] only with visible evidence
  confidence: ""
color:
  background: []            # sampled hex + where
  text: []
  accents: []
  gradients: []             # stops + direction + where
  distribution: ""          # how colour is spent across the page
  confidence: VERIFIED (sampled)
layout:
  container_px: 0
  content_width_px: 0
  grid: ""
  gutter_px: 0
  section_padding_px: [min, max]
  density_profile: ""       # where dense, where airy
  rhythm: ""
sections:                   # ordered narrative, every section
  - {order: 1, y: [0, 0], type: "", summary: "", composition: "", why_here: ""}
visual_assets:
  - {type: "", where: "", purpose: "", essential: true, creation_hypothesis: "", implementation_candidates: [], confidence: ""}
surfaces: {radii_px: [], shadows: "", borders: "", glass: "", textures: ""}
motion:
  observed: false           # screenshots never prove motion
  inferred: []              # [{pattern, evidence, confidence}]
capture_artifacts: []
copy:
  headline_formula: ""
  voice: ""
  cta_language: []
  proof_devices: []
  narrative_arc: ""
signature_moves: []         # what makes it memorable
expensive_because: []
removable_without_harm: []
essential_to_identity: []
weaknesses: []              # critical eye: what is generic, unbalanced, broken
reusable_principles: []     # transferable, phrased as decisions
reference_specific: []      # only works for this brand
implementation_complexity: low | medium | high | very-high
observation_ids: []
limitations: []
```

## Vocabularies

**industries:** ai-saas, dev-tool, fintech-payments, consumer-app, health-fitness, travel, productivity, creative-tool, agency-services, design-tool, event-community, os-concept, other:<x>

**aesthetics:** atmospheric-sky, clean-light-saas, editorial, dark-technical, glass-3d, iridescent-holographic, playful-3d, painterly-illustrative, apple-product-marketing, minimal-typographic, warm-paper-tactile, bold-color-block, retro-nostalgic, cinematic-photographic, monochrome, other:<x>

**hero compositions:** centered-stack-over-product, centered-stack-floating-objects, centered-stack-atmospheric, split-text-visual, editorial-left-panels, device-in-hand, 3d-focal-object, framed-scene, oversized-type-as-image, inset-card-hero, icon-grid-hero, bento-hero, input-cta-hero, other:<x>

**nav styles:** floating-pill, full-width-bar, inset-bar, minimal-text, transparent-over-hero, dark-pill, other:<x>

**section types:** hero, logo-wall, metrics-proof, testimonial-wall, testimonial-single, awards-press, feature-bento, feature-alternating, feature-tabs, feature-sticky-scroll, feature-card-grid, product-showcase, how-it-works-steps, stats, comparison, integrations, use-cases, pricing, faq, final-cta, footer, newsletter, manifesto-statement, gallery, video, interactive-demo, download-platforms, security-compliance, community, resources-blog, team, other:<x>

**asset types:** product-ui-screenshot, product-ui-html, device-mockup, photography, painterly-illustration, vector-illustration, hand-drawn, character-mascot, 3d-render-object, 3d-render-scene, glass-3d, sky-clouds, gradient-mesh, grain-texture, grid-paper-texture, icon-set-3d, icon-set-flat, logo-wall, avatars, video, data-viz, emoji, abstract-shapes, light-effects, map-globe, other:<x>

**typography classes:** neo-grotesque, grotesque, geometric-sans, humanist-sans, rounded-sans, transitional-serif, didone, old-style-serif, slab, mono, display-expressive, script
