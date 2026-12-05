# Stage 6 — Visual QA (look at the real thing, every time)

Compiling proves nothing about how the page looks. Capture the rendered page, look at every image, fix, recapture.

## 0. Run the page
| Project | How to get a URL for capture.py |
|---|---|
| Static files | pass the HTML file or folder; capture.py serves it over a temporary HTTP server |
| Vite / Astro / Next / SvelteKit … | use the project's own script (`package.json` → `dev`, `start` or `preview`); dependencies already declared in the lockfile may be installed with the project's package manager (`npm ci`, `pnpm i`) — adding new ones needs the user's approval |
| Production-like check | `build` then `preview`/`start` — dev servers can hide layout shift, font and image-optimisation behaviour |

Start the server in the background, wait until it answers (poll the port with a short loop or read its "ready on" line), pass the URL to capture.py, and stop the server when done. A page that needs a backend or auth to render: ask for a seed/mock mode or a staging URL; never capture an error page and call it QA. `python "<skill dir>/scripts/capture.py" --help` proves only that Python works — the first real capture proves the browser.

## 1. Capture

```bash
python <skill dir>/scripts/capture.py <entry file or URL> <qa dir>/self-<n> --viewports desktop,tablet,mobile
python <skill dir>/scripts/capture.py <entry> <qa dir>/self-<n>-rm --viewports desktop,mobile --reduced-motion
python <skill dir>/scripts/capture.py <entry> <qa dir>/self-<n>-nojs --viewports desktop --no-js --frames ""
```

Then the checks the report does not make on its own (H1 lines, CTA cadence, section spacing variance, anatomy runs, eyebrow repetition, distinct radii/shadows/accents, content still hidden after scrolling): `--eval review/qa-snippets.js` — field meanings and blind spots in review/qa-snippets.md (QA-006).

Viewports: desktop 1440×900, tablet 834×1194, mobile 390×844 (@2x). Add a 1280×720 laptop pass when the fold matters (it usually does). If the page ships a dark theme (`prefers-color-scheme`), capture once more with `--dark`; run one `--forced-colors` pass (Windows High Contrast) to confirm controls, focus and icons survive. A local file is served over HTTP automatically; a dev server URL works as-is. Put `<qa dir>` (e.g. `.landing-qa/`) in .gitignore.

Outputs per viewport: `-fold.jpg` (first view), `-full.jpg` (whole page after a scroll-through that fires reveals), `-motion.jpg` (entrance frames from DOMContentLoaded), `-scroll-motion.jpg` (frames after a one-viewport scroll), and `report.md` with:

Full-page captures taller than ~14,000 device px (long pages at mobile DPR 2) are shot in chunks and stitched; a sticky or fixed header can then appear mid-page in `-full.jpg`, and a contrast FLAG on a sticky-header element can be that artifact. Before calling a flag an artifact, read the header's real background and text colours at the scroll positions where it overlaps content. capture.py forces `scroll-behavior: auto` so smooth-scrolling pages are not measured mid-scroll, and flags duplicate ids and in-page links whose target does not exist.
- errors, failed requests, horizontal overflow and its offending elements, broken images, fonts loaded/failed;
- headings, h1 count, heading-level skips, landmarks and skip link, dead links, unlabeled buttons, missing alt, interactive targets < 24 px (inline text links exempt);
- media hygiene: largest above-fold image without `fetchpriority=high`, lazy images above the fold, images without dimensions, autoplay videos not muted + playsinline;
- a keyboard pass over the first 12 Tab stops (flags stops with neither outline nor box-shadow — confirm by eye, a background change may be the style);
- contrast of ~60 sampled text elements: exact against a resolved solid background, or the worst decile of the rendered pixels when text sits over imagery, gradients or video (a heuristic: verify each flag in the image);
- lab CLS/LCP (unthrottled, not field Core Web Vitals) and initial-load transfer with the cache disabled.
Viewports: `desktop` 1440×900, `laptop` 1280×720, `tablet` 834×1194, `mobile` 390×844@2x.

The capture forces `prefers-reduced-motion: no-preference` unless `--reduced-motion` is given: operating systems with animations turned off otherwise make every entrance animation invisible in headless captures.

## 2. Read report.md FLAGS first
Every flag is fixed or justified in writing. Horizontal overflow, console errors, failed requests, broken images, fonts that failed, h1 count ≠ 1, dead links and unlabeled buttons are defects, not style choices.

## 3. Look at every image, region by region
Long captures: crop into viewport-height slices with PIL and look at each — a downscaled full page hides everything that matters.

| Check | What failure looks like |
|---|---|
| Alignment | edges that almost line up; text columns that drift between sections |
| Typography | widows/orphans in headlines, awkward breaks, tracking too loose at display size, line length > ~75 ch, fallback font rendered |
| Overflow and clipping | content cut at the right edge, text over images unreadable, sticky elements covering content |
| Spacing | gaps that are uniform everywhere (no rhythm) or random (no system) |
| Imagery | blurry or stretched assets, bad crops (faces, UI cut mid-element), mismatched lighting or styles |
| Section transitions | abrupt field-colour changes without intent; two adjacent sections with the same anatomy |
| Buttons and nav | inconsistent heights/radii, low-contrast nav over the hero, missing hover/focus states (tab through the page in a quick manual check if a browser is available) |
| Responsive | mobile that is only "stacked desktop", hero visual lost or tiny, tap targets < 44 px, text too small |
| Motion frames | nothing moves (broken), everything moves (noisy), content invisible at frame 0 for too long, reduced-motion capture still animating large movements |
| No-JS capture | blank regions = content hidden until JS runs; reveal states must default to visible |
| Consistency | more radii, shadows or accent colours than the token system defines |

## 4. Fix and repeat
List defects → fix → recapture → re-inspect until FLAGS are clean and the images show no defect you can name. Then Stage 7 (templates/self-critique.md), then the independent review.

## 5. When capture is impossible
State it in the completion report: "Visual browser QA not performed: <reason>". Do the strongest static validation: compute contrast from tokens, check for fixed widths > 360 px, overflow-prone patterns (100vw, negative margins, long unbroken strings), image dimensions, semantic structure. Never write "verified" for anything you did not see.
