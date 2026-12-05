# Verifying motion
> **Read when:** you finish or review a page with an entrance, reveal, loop, pin or interaction and must say what was and was not verified. **Rules:** MOTION-001, 003, 004, 011, 012, 013; gates QA-001, QA-004. **Evidence:** ../killer-landing/references-db/research/motion.md (1.1 "Timing resolution", 8); capture.py header and footer.

## Core idea
Frames prove that motion occurred, in what order, and the final state. They do not prove timing below about 300 ms, easing quality or feel. Verify occurrence with the script, timing from source, feel by hand, and report each separately (QA-005).

## Decisions

### Three runs (script: `../killer-landing/scripts/capture.py`; add `--viewports desktop,mobile`)
| # | Command | Produces | Proves |
|---|---|---|---|
| 1 | `python capture.py <url or file> <out>/m1 --frames 0,120,240,480,960,1920` | `-fold`, `-full`, `-motion` (entrance strip), `-scroll-motion` (strip after scrolling one viewport), report | entrance order, final state, reveals firing |
| 2 | same plus `--reduced-motion`, into `<out>/m1-rm` | same files under `reduce` | no travel, nothing hidden, static marquee, no pin |
| 3 | `python capture.py <url or file> <out>/m1-nojs --no-js` | `-fold` and `-full` only (no strips) | content visible without JavaScript |

- Default frames are `0,150,300,600,1200`; the study used the longer set to cover a 1 s entrance. Keep one set for before/after comparisons. `--frames ""` skips strips.
- Pass an entry file or URL; a local path is served over a temporary http server.
- Run 1 is the baseline: never add `--reduced-motion` to it.
- Mobile runs: no pinned stage may appear; nothing hidden behind hover.

### Read in this order
1. `report.md` header: `Reduced motion emulated` and `JavaScript disabled` match the intended run. Run 3: footer "JavaScript was DISABLED for this capture (--no-js)" and `"no_js": true` in `report.json`.
2. `-motion.jpg`: frame 0 legible (no empty hero, no ghost-only H1 beyond the first frame); lead first, then support, then CTA; last frame final, CTA visible.
3. `-scroll-motion.jpg`: the section below the fold revealed by the last frame; sticky nav shows its scrolled state.
4. `-full.jpg`: no blank run of 600 px or more (QA-004). Read region by region (QA-002).
5. Run 3: headings, copy, CTA and images visible, nothing overlapping. Blank regions need JS (MOTION-001).
6. Report: console errors 0 (no `play()` AbortError, MOTION-011); no overflow; FLAGS line copied into the delivery note (QA-003).

| Field | Meaning | Trap |
|---|---|---|
| `reducedMotionCss` | a stylesheet has a reduced-motion rule | cross-origin sheets unreadable; a rule inside `@layer` can read false: grep the CSS |
| `reducedMotionJs` | an inline script mentions it | the line `JS: False` is this field; it does not mean JavaScript was off |
| `prefersReducedMotion` ("page sees reduce") | what the media query returned | should match the run's flag |

### What frames can and cannot prove
| Question | Answer from |
|---|---|
| Entrance happened, in what order; final state; scroll reveal fired; hidden without JS or under reduce | frames (runs 1-3) |
| Duration, a 40 ms stagger, a 100-300 ms press or hover | **not frames**: CSS/JS source, curve maths (motion-system.md), DevTools Animations panel at 10-25 % speed |
| Does it feel right, is the easing right | **not frames**: manual checklist |
| Does a pinned stage paint | `-scroll-motion`; `-full.jpg` is unreliable (Dockset showed a 1660 px void where a stage exists) |

Why timing is unreadable: each frame is a sequential full PNG screenshot over CDP. The loop sleeps until the label time and does not sleep when already late; no timestamp is stored. A frame labelled 120 ms was taken at 120 ms or later by an unmeasured amount. Labels are sequence numbers, not milliseconds. Cross-check from the study: Tripsy's source needs at least 0.47 s yet looks complete at the "240" frame. Also: the strip is a warm reload (cold first paint unmeasured), and image loading can look like choreography.

UNRESOLVED: sub-300 ms timing. A rerun recording `performance.now()` per frame, or a CDP screencast with timestamps, would settle it. Not built.

### Reduced-motion leak
- capture.py sets `prefers-reduced-motion` explicitly (`no-preference` unless `--reduced-motion`) because the OS setting leaks into headless browsers otherwise. A default run shows entrances even on a machine set to "reduce".
- Other tools (browser MCP, DevTools, a colleague's laptop) inherit the OS setting. If a strip shows no entrance, check `prefersReducedMotion` or `matchMedia('(prefers-reduced-motion: reduce)').matches` before concluding there is none.
- Run 2 cannot catch an unfired scroll reveal (nothing is hidden under `reduce`); run 1 and run 3 do. Run all three.

### Source checks that replace timing from frames
| Rule | Check |
|---|---|
| MOTION-001 | grep: no `opacity:0`, `visibility:hidden`, `translate` on reveal selectors outside `[data-motion]`/`.js`; no inline `opacity:0` on content |
| MOTION-002 | easings resolve to tokens or `linear`; at most 4 distinct non-loop easings |
| MOTION-003 | 90 % point at most about 350 ms (`(.16,1,.3,1)`: 33 % of duration) |
| MOTION-004 | delays not all equal; largest delay + duration at most about 1.5 s; CTA not `pointer-events:none` |
| MOTION-013 | 0 hits: `transition:\s*all`, `transition-property:\s*all`, `transition-all`; `will-change` at most 5 |
| INTERACT-001/002 | `:active` scale .95-.98; transform/opacity hovers inside `(hover:hover)`. If not run: NOT VERIFIED |
| INTERACT-004 | dispatch arrow keys on `[role=tab]`; read `aria-selected` and the panel |

## How it changes by archetype
| Archetype | Emphasis |
|---|---|
| Near-static (paper, Swiss, editorial) | runs 1-3 quick; press, hover, focus by grep |
| Product stage with micro-demo | `-scroll-motion` frames differ when the demo is visible; run 3 shows the finished state |
| Pinned story | scroll frames on desktop; mobile has no pin; run 3 shows every state stacked; runway at most 150 vh per state |
| Ambient | loops paused when scrolled out; run 2 shows no running infinite animation in the hero |

## Failure modes
| Failure | Fix |
|---|---|
| "Frames show it moves, so it's verified" | write "occurrence verified; timing from source; feel not tested" |
| Strip shows nothing moving | check `prefersReducedMotion` and the emulation flag first |
| Void in `full.jpg` | confirm with `-scroll-motion` and run 3 before blaming the reveal |
| Reduced-motion run judged alone | pair with runs 1 and 3 |

## Checks
- Three runs exist, header lines match (QA-001); QA-004 passes on runs 1 and 3; MOTION-012 passes on run 2.
- Each claim names its method: frames, source, DevTools, hand test, or NOT VERIFIED.

## Manual checklist for feel (real browser; write the result down)
- Slow motion at 10-25 %: lead arrives first; nothing overshoots, snaps or stops short. Look again the next day.
- Interrupt: hover on and off mid-transition, drag away from a pressed button, scroll during the entrance. Click the CTA mid-entrance. Tab through: ring appears instantly.
- 390 px touch emulation: no hover sticks; nothing reachable only by hover.
- CPU throttle 4x: smooth; no Layout or Paint per frame (MOTION-013).
- OS "reduce motion" on, reload: calm and complete.
- Pinned story with wheel and trackpad: no trap; skip link works.
- State what was not tested (devices, Safari blur).
