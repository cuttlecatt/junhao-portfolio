# Handover notes for coding agents (Codex, GPT, Claude …)

Interactive portfolio for Junhao Liang (UCL Bartlett BARC0197). Static site: **`index.html` is the whole app** (inline CSS + JS, ~250 KB) plus assets in folders. No build step, no framework, no package.json.

The owner talks in Chinese and refers to pages by numbers ("film5", "game3", "VR6"). The table in §3 maps those names to code. Read §5 (pitfalls) before editing anything — most past bugs came from those rules.

## 1. Run, test, deploy

```bash
python3 -m http.server 8000        # then open http://localhost:8000  (file:// will NOT work: WebGL textures + glTF need http)
```
- Deploy: GitHub Pages from the repo root (there is a `.nojekyll`). All paths are relative, so any sub-path works.
- External dependencies: three.js r147 from `https://cdn.jsdelivr.net/npm/three@0.147.0/` (used by `game1/cal3d.js` and `vr/juan3d.js`) and Google Fonts (Roboto Condensed, EB Garamond, Gochi Hand). If the site must work offline or in China, vendor three.js into the repo and repoint both scripts.
- Testing that worked well: Playwright (Chromium, `--use-gl=swiftshader`), set `localStorage` keys (§4) and reload to jump straight to a sub-page, screenshot, and check `pageerror`. Also check that elements of other pages are not visible (see §5.2).
- `_dev/page.py` is the Python generator that originally produced `index.html` (an f-string, so `{{ }}` everywhere). **It is reference only** — it reads absolute paths from the previous environment and won't run here. **Edit `index.html` directly**; it is now the source of truth.
- `_dev/parse.py` is a dependency-free PSD layer extractor (numpy + Pillow): `python3 _dev/parse.py "FILM 3.psd" outdir` → `outdir/layers.json` (name, left, top, w, h, opacity, blend, clip, visibility, group depth) and `Lxx.png` per layer. The owner designs every page as a 1920×1080 PSD; positions in the PSD are the art-board coordinates used in the HTML.

## 2. Architecture

- Home page = `#fit > #art` (the calendar with links). The portfolio sections use hashes with matching `pg-` IDs. Film, Game and VR use their stickers for the peel transition (`peel.js`). The homepage boarding pass opens `#new-project1`, a blue-grid page with the standard menu. Its canvas animation (`new-project1/animals.js`) scatters the three supplied animal stickers, with head-and-body collisions and viewport bounces. It runs only while the page is visible. The visible section has class `on`.
- Each section has an `.art2` board: **1920 × 1080 art pixels**, centred and scaled by `fit()` (`transform: translate(-50%,-50%) scale(s)`). Game sections use a slightly smaller scale `--sg` so the XP taskbar fits under the board. CSS vars set by `fit()`: `--s`, `--sg`, `--mx`, `--my` (how far the board falls short of the window edge, in art px — used by full-bleed things like the film folders).
- Everything on a board is an absolutely positioned element with class `ly` and `left/top/width/height` in art px.
- **Sub-pages inside a section** are not separate DOM trees: every element of a sub-page carries that sub-page's class, and a wheel-driven "slider" moves them horizontally by writing `style.translate` and toggles `style.visibility` ('' or 'hidden'). Arrays named `PAGES` list the classes in order:
  - film: calendar sheet first (index 0), then `PAGES=['.fb','.f2','.f3','.f5n','.f5m','.f5l','.f4']`
  - game: `PAGES=[.cal3d, .gp2, .gp3, .gp4]`
- VR is different: VR1–VR3 are a wheel-driven value (`jl:vr`), then VR4–VR7 are a click/scroll **state machine** with `ORDER=['idle','full','tray','vr5','vr6','vr7','vr7b','vr7c','vr7d','vr7e','vr7f']`, stored in `jl:vr4s`; on reload the states are replayed fast (`FAST`) to land where the user was.
- Shared overlays: lightbox `#lb` — call `window.__lbOpen(el, el.getBoundingClientRect())`; `el` needs `data-full`, `data-fw`, `data-fh` (and optional `data-vid` for a video).
- Each feature is a self-contained IIFE in the big `<script>`; they are commented with headers such as `// game 2: the notepad…`, `// film 5: the bookcase…`. Search for those.

## 3. Page map (owner's name → code)

| Owner says | Hash / index | Class / selector | What it is |
|---|---|---|---|
| film1 | `#film`, film 0 | calendar sheet (`.sheet`), octopus `#octo` | November calendar; scroll and the octopus pushes it away |
| film2 | film 1 | `.fb` | clue board with photo frames (click → lightbox) |
| film3 | film 2 | `.f2` (`.f3doc`, `.f3fold`, `.f3dim`) | three folders (FILM 3.psd); click a document to pull it out; script = 11-page deck, click left for previous or right for next; story concept = 2 blue pages |
| film4 | film 3 | `.f3` (`.house3d`, `svg.dream`, `.dreambox`) | Draggable near-overhead renders of the Schröder House in a blue wobbly frame + octopus imagining: bubbles + big "imagination frame" with five pages in research order: interiors, plan studies, sketching, zoning, and movable partitions (click upper/lower half) |
| film5 (bookcase 1) | film 4 | `.f5n` (`.f5cab`, `.f5blk`, `.f5frame`, `.f5room[data-dir=film5/room]`) | Drag 10 blocks into the bookcase to reveal the dining room. Drag the room or use its arrow keys to tilt it. |
| film5 (bookcase 2) | film 5 | `.f5m` (same classes, `data-dir=film5/bed`) | Drag five English-labelled blocks into the bookcase to reveal the bedroom. |
| film5 (bookcase 3) | film 6 | `.f5l` (same classes, `data-dir=film5/living`) | Drag five blocks into the two cabinets to reveal the living room. Clicking a panel closes the cabinet; clicking again opens it around the drawing video on the same page. The video pauses when the cabinet closes and rewinds when the puzzle resets. |
| film7 | film 7 | `.f4` (`#film-video`) | Final film "Becoming", click to play |
| game1 | `#game`, game 0 | `.cal3d` | 3D tear-off calendar by the lake (`game1/cal3d.js`) |
| game2 | game 1 | `.gp2` | left window: satellite map → click red pin → building photos (`.g2pg`, `.photos` class); right window: scrollable reference wall (`.g2ref`); notepad with 4 creature sketches, drag down to switch (`.g2anim`) |
| game3 | game 2 | `.gp3` | two windows with flow-chart videos (`.g3win`, `.g3wv`, play once); "DISPLAY" photo board scrollable (`.g3panel`) |
| game4 | game 3 | `.gp4` | XP desktop: Forest / Fungi / Waters icons (`.g4app`) open two windows each (`.g4w`, content `.g4c[data-app]`) |
| VR1–VR3 | `#vr` | `.vr…` | WebGL ball (calendar texture), rings of cats/rats/flies, story plates |
| VR4–VR7 | `#vr` state machine | see `ORDER` | tray + goblets + videos, cutlery, film strip around ball, spiral burst, platter with cards, panorama in ball |

- Film 4 and Film 5 use `film5/room3d.js` to load 5 × 7 grids of rendered angles. Film 4’s house angles are in `film3/house-views`, rendered from the same third-stage scene and compositor as the third room. All three bookcases use the shared Gochi Hand label styling. The third room renders come from `D:/cva/website/施罗德住宅 10.224blend.blend` at frame 129 in the third-stage view layer. Keep the original compositor enabled for the large bends and small jitter on the outlines. The source cabinet illustrations are `film5/c3-empty.png` and `film5/c3-full.png`, with cabinet textures aligned to the original positions.

The XP taskbar `.g4bar` sits outside `.art2` in `#pg-game` and spans all game pages.

## 4. localStorage keys (prefix `jl:`, via `window.__keep.get/set`)

`route` (last hash), `film`, `game`, `vr` (slider positions, may be fractional mid-slide), `vr4s` (VR state), `g4` (open game-4 app). `filmDrawingInCabinet` migrates older saved positions after removing the standalone drawing page, using the old `film5third` flag when available. **The owner wants every reload to land on the page/sub-step he was looking at** — keep using these when adding pages/steps.

## 5. Pitfalls (read before editing)

1. **Never animate or set CSS `translate` on `.ly` elements** — the sub-page slider owns `style.translate`. Use `transform` (and remember CSS animations on `transform` override inline `transform`).
2. **Visibility leaks:** `.pg{visibility:hidden}` hides inactive sections and sliders set `visibility:hidden` on off-screen sub-page elements. A descendant with `visibility:visible` would leak through onto other pages. **Always use `visibility:inherit`** (in CSS and JS), never `visible`.
3. When adding a sub-page: give all its elements one new class, insert it into the right `PAGES` array, and check index-based hooks in the slider render loop (`j===1` closes film-3 documents, film page entries 3–5 call the hooks for `FILM_BOOKCASES`, `j===PAGES.length-1` drives film-7). Shifting indices silently breaks these.
4. Wheel: each section listens to `wheel` on its `.pg`. Inner scrollable areas (game-3 board, game-2 reference wall) call `stopPropagation()` only while they can still scroll in that direction, then let the page move on. Drags use pointer capture and `stopPropagation` on `pointerdown`.
5. Art-px conversion for drags: divide client deltas by the current scale: `parseFloat(art2.style.transform.match(/scale\(([^)]+)\)/)[1])`.
6. Performance (the owner notices lag): every `requestAnimationFrame` loop must early-return when its section isn't `on` *and* its element is hidden; canvases cap `devicePixelRatio` at 1.5; the lake redraws ~20 fps; 3D views render only when visible (~30 fps). Videos use `preload="none"` and are played/paused by visibility checks. Keep it that way.
7. Owner's style rules: Klein blue `#002FA7`; hand-drawn, wobbly ("boiling") blue outlines; no stand-alone UI buttons (use direct manipulation, address bars, the objects themselves); no rigid grids for collages, no childish doodles, no full red walls; don't copy the reference illustrator's characters. Site copy is English.
8. Video files must be real MP4 (H.264, `-movflags +faststart`, usually no audio) — some source files from the owner were MKV renamed `.mp4`, which Safari can't play.

## 6. Open items (as of handover)

- game4 window texts for Forest/Fungi/Waters were placeholders written by the previous agent; the owner may replace them.
- game2: the right-window references and notepad sketches; three of the four creature sketches are low-res (~370 px source).
