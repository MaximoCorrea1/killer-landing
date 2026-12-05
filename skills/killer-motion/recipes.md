# Motion recipes
> **Read when:** you are about to write the code for a reveal, hero entrance, hover or press state, marquee, pinned story, parallax, counter, Rive/Lottie embed or view transition. **Rules:** MOTION-001 to 013, INTERACT-001, 002, 006, 009; focus ring A11Y-003; library choice IMPL-004. **Evidence:** ../killer-landing/references-db/research/motion.md (sections 3, 5, 6, 7); tokens in motion-system.md.

## Core idea
Every recipe has the same shape: the base state is the finished, readable page; the enhancement is added only when JS works and motion is allowed; the animation touches `opacity` and `transform`/`translate` only. All snippets assume the tokens `--ease-out-expo`, `--ease-out`, `--ease-soft` from motion-system.md. Snippets are starting points: check each against the page before shipping.

## Decisions
| Need | Recipe | Technique step (motion-system.md) |
|---|---|---|
| Section content appears on scroll | 1 | CSS + IntersectionObserver |
| Hero entrance | 2, 3 | CSS keyframes, no JS |
| Press, hover, focus | 4 | CSS |
| Logo bar or chip tape | 5 | CSS |
| Scroll position drives states | 6 | GSAP + ScrollTrigger (+ Lenis) |
| Depth on scroll | 7 | rAF + `translate` |
| Animated numbers | 8 | rAF on one text node |
| Rive, Lottie, video | 9 | lazy runtime behind a poster |
| Tab or theme swap, page change | 10 | View Transitions |

## Recipes

### 1. Progressive-enhancement reveal (MOTION-001, MOTION-006)
Pattern read on Artec (SOURCE): hidden state exists only under `[data-motion]`, set by the observer's own callback, inside `no-preference`. The hide has no transition (instant, off-screen); the reveal carries the transition.
```html
<script>
if('IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const io=new IntersectionObserver(es=>{
    es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}});
    document.documentElement.setAttribute('data-motion','');   // arm after the observer works
  },{rootMargin:'0px 0px -10% 0px',threshold:.2});
  document.querySelectorAll('[data-reveal]').forEach(el=>io.observe(el));
}
</script>
<style>
@media (prefers-reduced-motion:no-preference){
  [data-motion] [data-reveal]:not(.is-in){opacity:0;translate:0 16px}
  [data-reveal].is-in{transition:opacity .7s var(--ease-soft),translate .7s var(--ease-soft);transition-delay:var(--d,0s)}}
@media print{[data-reveal]{opacity:1!important;translate:none!important}}
</style>
```
- Elements in view on the first callback get `.is-in` before the attribute is set, in one task: nothing visible flashes out. Do not observe above-fold hero elements (recipe 2 handles them).
- Taller-than-viewport elements: `threshold:0`. One observer; `unobserve` after the first hit; never re-hide on scroll-out.
- Performance: one observer for the page; no scroll listener; `translate`/`opacity` stay on the compositor. Do not add `will-change`.
- Never copy emil's `.reveal{clip-path:inset(0 0 100% 0)}` base style (MOTION-001 overrides it).

### 2. Hero entrance, line or element rise (MOTION-004, MOTION-005)
No JS. A `from`-only keyframe plus `animation-fill-mode: both`: if the animation never runs, the element is simply visible.
```html
<h1 data-rise style="--d:.08s">Headline</h1>
<p data-rise style="--d:.12s">Sub copy</p>
<a class="btn" data-rise style="--d:.16s" href="#start">Start</a>
```
```css
@keyframes rise{from{opacity:0;translate:0 18px}}
@media (prefers-reduced-motion:no-preference){
  .hero [data-rise]{animation:rise .8s var(--ease-out-expo) both;animation-delay:var(--d,0s)}
}
@media (prefers-reduced-motion:reduce){   /* optional: a 200 ms fade, no travel */
  .hero [data-rise]{animation:fade .2s both}}
@keyframes fade{from{opacity:0}}
```
- Values (SOURCE): WorkOS `.8s (.16,1,.3,1)`, 18 px, delays .08/.12/.16 s. 90 % of travel arrives at about 263 ms (motion-system.md).
- Reduced-motion branch: the base is the final state; the optional fade replaces travel. Under `reduce` the first frame equals the last, apart from the fade.
- Never `pointer-events:none` during the entrance; CTA settled by about 1.5 s.
- Large product frame instead of text: `from{opacity:.35;translate:0 28px;scale:.965}` (Cap).
- Blur variant (Dockset, Cap): `from{opacity:0;filter:blur(4px)}`, .36 s. Animated blur at most 5 px and test Safari (MOTION-013); drop it under `reduce`.
- Performance: transform-class properties plus opacity; no layout during the entrance.

### 2b. Word rise in a mask, H1 only (MOTION-007; archetypes with short display headlines)
Split at build time, not in client JS. The full headline stays readable as one name.
```html
<h1 aria-label="Create content on Easy Mode">
  <span class="w" aria-hidden="true"><span style="--i:0">Create</span></span>
  <span class="w" aria-hidden="true"><span style="--i:1">content</span></span> <!-- one span per word -->
</h1>
```
```css
.w{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.22em;margin-bottom:-.22em}
.w>span{display:inline-block}
@keyframes word-rise{from{translate:0 110%}}
@media (prefers-reduced-motion:no-preference){
  .w>span{animation:word-rise .55s var(--ease-out) both;animation-delay:calc(var(--i)*.1s)}}
```
- Source: Cluely, 5 words, 0.1 s steps, .55 s, `translateY(1.25em)`. Total (last delay + duration) at most 1 s: for 10+ words use recipe 2 on the whole line.
- First word at delay 0 so the LCP text is not held back. The padding on `.w` stops descenders (g, y, p) clipping: check the last frame.
- Under `reduce` no animation applies, the text is in place. Check the accessible name equals the full headline.

### 3. Stagger (MOTION-004, MOTION-006)
Order carries meaning; steps are non-uniform and short; no uniform `i*0.1` on every child.
```html
<ul class="cards"><li data-reveal>…</li><li data-reveal>…</li><li data-reveal>…</li></ul>
<script>
document.querySelectorAll('.cards').forEach(g=>{
  [...g.children].forEach((c,i)=>c.style.setProperty('--d',Math.min(i,4)*.08+'s')); // cap at 5 steps
});
</script>
```
- Hero steps come from source: 40 ms inside a text block (WorkOS .08/.12/.16 s), 100 ms between words (Cluely), 150-300 ms between blocks (Raycast .2/.35/.5 s, Artec .3 s). Sibling cards under a reveal: 60-120 ms, at most 5 steps.
- Reveal only lead elements (heading, media), not every paragraph. One entrance per container: if the parent animates, its children do not.
- Product UI (menus, lists): 30-80 ms; no stagger on keyboard-triggered UI.
- Performance: delays are a CSS variable; no timers.

### 4. Hover, press, focus (INTERACT-001, INTERACT-002, A11Y-003)
```css
.btn{transition:transform .16s var(--ease-out),background-color .2s var(--ease-out),color .2s var(--ease-out)}
.btn:active{transform:scale(.97)}                         /* range .95-.98; large cards .99 */
.card{transition:translate .2s var(--ease-out),box-shadow .2s var(--ease-out)}
@media (hover:hover) and (pointer:fine){
  .btn:hover{background-color:var(--btn-hover)}
  .card:hover{translate:0 -2px}
}
:focus-visible{outline:2px solid var(--focus-ring);outline-offset:3px}  /* instant: no transition */
@media (prefers-reduced-motion:reduce){.btn:active{transform:none}.card:hover{translate:none}}
```
- Press feedback is instant (starts on pointer-down) and not gated by `hover`. Observed: Cap .12/.18 s, Cluely `.16s ease-out`, Dockset .18 s (SOURCE).
- Hover transforms and reveals only inside `(hover:hover) and (pointer:fine)` (6 of 6 sites). Pure colour changes on links may be ungated. Nothing essential sits behind hover: captions and quotes are visible by default on touch.
- Focus: 2 px solid, 2-3 px offset, at least 3:1 against element and background; appears instantly; not removed under reduced motion; dark UI uses a light ring plus an inner dark ring (A11Y-003 owns the values).
- List properties; never `transition: all`. Tailwind: `transition-[transform,background-color]`.
- Decorative spring hover (INTERACT-009, playful brands only): `.hero-float{transition:transform .44s cubic-bezier(.2,1.5,.35,1)}` inside `(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)`.

### 5. Marquee and logo bar (MOTION-009, MOTION-012)
Base is a static wrapped row; the track animates only under `no-preference`. Six or fewer logos: keep the static row, it proves more.
```html
<div class="marquee"><div class="track">
  <ul>…logos…</ul><ul aria-hidden="true">…same logos…</ul></div>
  <button class="marquee-pause" aria-pressed="false">Pause</button></div>
```
```css
.track>ul{display:flex;flex-wrap:wrap;gap:48px;padding-right:48px;justify-content:center}
.track>ul[aria-hidden],.marquee-pause{display:none}
@media (prefers-reduced-motion:no-preference){
  .marquee-pause{display:block}
  .marquee{overflow:hidden;mask-image:linear-gradient(90deg,#0000,#000 8%,#000 92%,#0000)}
  .track{display:flex;width:max-content;animation:marquee 40s linear infinite}
  .track>ul,.track>ul[aria-hidden]{display:flex;flex-wrap:nowrap;flex:none}
  .marquee:is(:hover,:focus-within,[data-paused]) .track{animation-play-state:paused}}
@keyframes marquee{to{translate:-50%}}
```
`document.querySelector('.marquee-pause').onclick=e=>{const m=e.target.closest('.marquee');e.target.setAttribute('aria-pressed',m.toggleAttribute('data-paused'))}`
- Gap on items plus equal end padding, so `-50%` is an exact loop; the track is at least 2x the container wide.
- Observed (SOURCE): Cluely 20 s and 60 s, Cap 30 s, Dockset wall 80 s (paused until in view). Linear is correct for constant motion.
- A visible pause control is needed for anything that moves over 5 s (WCAG 2.2.2, MOTION-012). Hover pause alone is not enough.
- Performance: `translate` only; the track is one compositor layer. Offscreen: pause with the IntersectionObserver as in recipe 8 for long walls.
- Logos must be real customers (COPY-007, ANTI-006).

### 6. Pinned scrollytelling: GSAP ScrollTrigger + Lenis, static fallback, skip link (MOTION-010)
Use only when scroll position changes the visual (3+ sequential states) and the states cannot be tabs or a stack. Patterns: Bevel (GSAP 3.15 + ScrollTrigger `scrub` + `new Lenis()`, SOURCE); Dockset (a tall `.hero-scroll` track with a sticky 100svh stage, CSS only; JS bundle not read). Build the stacked page first; it must be complete alone.
```html
<a class="skip-story" href="#after-story">Skip the story</a>
<section class="story"><div class="state s1">…</div><div class="state s2">…</div><div class="state s3">…</div></section>
<div id="after-story"></div>
```
```css
.skip-story{position:absolute;left:-999px}.skip-story:focus{left:8px;top:8px;z-index:99}
.story-pinned .story{position:relative;height:100svh;overflow:hidden}
.story-pinned .state{position:absolute;inset:0}
```
```js
gsap.registerPlugin(ScrollTrigger);
gsap.matchMedia().add('(min-width:1024px) and (prefers-reduced-motion:no-preference)',()=>{
  document.documentElement.classList.add('story-pinned');
  const lenis=new Lenis(), raf=t=>lenis.raf(t*1000);         // Lenis only inside the story
  lenis.on('scroll',ScrollTrigger.update); gsap.ticker.add(raf); gsap.ticker.lagSmoothing(0);
  gsap.timeline({scrollTrigger:{trigger:'.story',start:'top top',end:'+=300%',pin:true,scrub:.6}})
    .from('.s2',{opacity:0}).from('.s3',{opacity:0});
  return ()=>{gsap.ticker.remove(raf);lenis.destroy();document.documentElement.classList.remove('story-pinned')};
});
document.fonts.ready.then(()=>ScrollTrigger.refresh());
```
- The Lenis/GSAP wiring is the documented integration (Lenis README, fetched 2026-12-02). `destroy()` removes Lenis events; the docs do not say it removes your ticker callback, so the cleanup removes it.
- `matchMedia` reverts the timeline when the query stops matching; the cleanup return handles the rest. Under `reduce`, on touch-width screens or without JS the stacked page shows: every state visible in reading order.
- Runway about 100-150 vh per state (`end:'+=300%'` for 3 states); never an empty 2000-4000 px runway (REF-011 spends 46 % of its height on one). QA-004 flags blank runs over 600 px.
- Sticky variant, CSS only (no scrub): `.track{height:260svh}` `.track>.stage{position:sticky;top:0;height:100svh}`, states switched by one IntersectionObserver.
- Skip link target is after the pinned section; it is the first focusable item before it. The pinned sections contain no keyboard traps; inner scrollers get `data-lenis-prevent`.
- Performance: pinning forces layout recalculation on refresh; refresh after fonts and images; one scroll engine only. Smooth-scroll libraries never run outside a scrubbed story or under reduced motion.
- Check with scroll frames: `full.jpg` can drop a sticky stage (Dockset showed a 1660 px void where a stage exists). See verification.md.

### 7. Parallax limits (MOTION-005)
Parallax is optional, one or two layers, never on text people read in place. Cap the offset at about 72 px (Artec, SOURCE); rAF-throttled, passive listener, transform only, off under reduced motion.
```js
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const els=[...document.querySelectorAll('[data-rise-px]')].slice(0,6); let tick=false;
  const update=()=>{tick=false;const vh=innerHeight;
    els.forEach(el=>{const p=Math.min(1,Math.max(0,(vh-el.getBoundingClientRect().top)/(vh*.42)));
      el.style.setProperty('--rise',(1-p)*72+'px')})};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(update)}},{passive:true});
}
```
```css
@media (prefers-reduced-motion:no-preference){[data-rise-px]{translate:0 var(--rise,0px)}}
```
- Base state is the resting position (`--rise` unset, 0): content is placed without JS.
- At most 6 elements; `getBoundingClientRect` per frame forces layout reads, so keep the list short. Set the variable on the moving element, not a parent.
- Ambient drift (not scroll-linked) is different: MOTION-008, 9-13 s cycle, at most +-4 px, paused off-screen.

### 8. Number counters and one product-UI tick (INTERACT-006)
The served number is the final number. Count only real values (ANTI-006).
```html
<span class="stat" data-from="0" data-to="81">81</span>
```
```js
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;io.unobserve(e.target);
    const el=e.target,a=+el.dataset.from,b=+el.dataset.to,t0=performance.now();
    const step=t=>{const p=Math.min(1,(t-t0)/1000),k=1-(1-p)**3;el.textContent=Math.round(a+(b-a)*k);
      if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)}),{threshold:.3});
  document.querySelectorAll('.stat').forEach(el=>io.observe(el));
}
```
```css
.stat{font-variant-numeric:tabular-nums;display:inline-block;min-width:3ch}
```
- Observed: Artec's score ticks 72 to 81 across the first second (frames).
- Update one text node; tabular numerals and a reserved width keep layout still. Under `reduce` or no JS the final value shows.
- Looping product-UI demos (type, filter, count): 3-8 s loop, 2-6 s pause, start at 30 % visible, pause off-screen, at most 2 moving elements, finished state as the still (INTERACT-006).

### 9. Rive, Lottie and video with a poster (MOTION-011)
Poster at final dimensions first; runtime loaded only when visible; no autoplay under reduced motion or save-data.
```html
<div class="rive" style="aspect-ratio:4/3"><img src="poster.webp" alt="…" width="800" height="600">
  <canvas hidden></canvas></div>
```
```js
const box=document.querySelector('.rive'), calm=matchMedia('(prefers-reduced-motion: reduce)').matches||navigator.connection?.saveData;
if(!calm)new IntersectionObserver(async([e],io)=>{
  if(!e.isIntersecting)return; io.disconnect();
  const {Rive}=await import('@rive-app/canvas-lite');       // package name per Rive docs; check the runtime you ship
  const cv=box.querySelector('canvas'); cv.hidden=false;
  new Rive({src:'hero.riv',canvas:cv,autoplay:true,onLoad:()=>box.querySelector('img').remove()});
},{threshold:.3}).observe(box);
```
- Observed: Calendly ships `.riv` with `.webp` posters; Vovy a Rive bundle (SOURCE/forensics). The poster must carry the finished meaning of the demo; in the hero it is the first frame of the real stage, never a flat slab (MOTION-011).
- The wrapper reserves `aspect-ratio`, so the swap has CLS 0. Remove the poster only after the first frame (`onLoad`).
- `<video>`: `muted playsinline preload="none" poster`; observer at `threshold:.3` calls `v.play().catch(()=>{})` and `v.pause()`. Bevel logs `AbortError: play() request was interrupted by a new load request`: always catch.
- Rive docs fetched give `new Rive({src,canvas,autoplay})` and `cleanup()`; pausing off-screen (`pause()`) and the `onLoad` option name were NOT CHECKED in the docs fetched. Call `cleanup()` when the section unmounts.
- Performance: the runtime is a lazy chunk; Lottie JSON and `.riv` weigh against PERF-001/004 budgets.

### 10. View Transitions (enhancement only)
No MOTION rule covers them (the proposed rule was dropped: no corpus evidence). Support was NOT CHECKED in this build (the MDN page fetched returned no browser data): UNRESOLVED, check caniuse before leaning on it.
```js
function swap(update){
  if(!document.startViewTransition||matchMedia('(prefers-reduced-motion: reduce)').matches) return update();
  document.startViewTransition(update);
}
```
```css
@media (prefers-reduced-motion:no-preference){
  @view-transition{navigation:auto}                         /* cross-document, multi-page sites */
  ::view-transition-old(root),::view-transition-new(root){animation-duration:.2s}}
```
- Fallback is the instant state change: content and navigation work without the API. Keep the cross-fade 150-250 ms; never let it delay input or hold a hero entrance.
- CSS `animation-timeline: view()` follows the same rule: inside `@supports (animation-timeline:view())`, with recipe 1 as the fallback. 0 of 6 corpus sites use it.

## Other patterns, in one line each
| Pattern | Technique | Rule |
|---|---|---|
| Tabs | stack panels in one grid cell, crossfade 150-250 ms, indicator by `translate`/`scale`, arrow keys | INTERACT-004 |
| Accordion | `<details>`; `grid-template-rows:0fr to 1fr` or `::details-content` with `@supports`; 150-250 ms | INTERACT-005 |
| Sticky nav | IntersectionObserver sentinel toggles `data-scrolled`; 150-250 ms; blur at most 20 px | INTERACT-007 |
| Carousel | `scroll-snap-type:x mandatory`, edge peek, labelled buttons, no autoplay | INTERACT-008 |

## Failure modes
| Failure | Fix |
|---|---|
| Content blank without JS | base style is visible; hide only under `[data-motion]` (recipe 1) |
| H1 flashes then animates | `from`-only keyframe with `both` (recipe 2) |
| Clipped descenders in a masked word | `padding-bottom:.22em;margin-bottom:-.22em` on `.w` |
| Marquee jumps at loop end | gap on items plus equal end padding; `-50%` on a doubled track |
| Pinned story with no way past | skip link, `data-lenis-prevent` on inner scrollers, static stack on mobile |
| Lenis left on under reduced motion | create it only inside the `matchMedia` branch; clean up on revert |
| Canvas swap shifts layout | reserve `aspect-ratio` on the wrapper |
| `play()` AbortError | `.catch(()=>{})` and observer-driven play/pause |

## Checks
- `--no-js` capture shows every recipe's content (QA-001, QA-004, MOTION-001).
- `--reduced-motion` capture: first motion frame equals the last, marquee static, no pin, no word rise (MOTION-012).
- Grep: no `transition: all`, no `scale(0)`, no base-style `opacity:0` on reveal selectors, at most 5 `will-change` (MOTION-013).
- Console: 0 `play()` errors in `report.md` (MOTION-011).
- Procedure and limits of frame evidence: verification.md.
