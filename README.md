# Drift Colors

A calm, single-file colouring journal: twelve illustrated pages drawn in code, with Lumi the snail and a cat for company. No build step and no dependencies. Open `index.html` in a browser, or serve it with GitHub Pages.

## Features
- 12 pages: 10 Easy, 1 Medium, 1 Hard
- Zoom, pan, undo/redo, save, PNG download, a story for each page
- Palettes: First light, Studio (25%), Evening (50%); Auto-finish at 80%
- Premium palettes open as pages are finished: Gilded (2 pages), Jewel (5), Aurora (9)
- Colour ideas: three colours that pair well with the one in hand, and a Suggest colours button (G) with ready-made combinations
- Calm music (U): a slow pad and soft bells generated in the browser, with a volume slider; off until you switch it on
- Taps are judged where the press began and tolerate hand drift, so one tap is enough
- Show what's left (L) and Next spot (N); small shapes are forgiving to tap

## Project layout
- `index.html` - the whole game
- `tests/` - Playwright scripts (`e2e.js` painting, undo, save, reload, download, tap counts; `calm.js` drifting taps, colour ideas, premium palettes, music)
- `tools/` - patch scripts used to produce this version from v2
- `audit/` - region and tap counts per page, before and after
- `screenshots/` - before/after for every page
- `archive/` - the original v2 file

## For page authors
Rows and clusters of small things are one region (`fm([...])`); decoration is a stroke (`k`) or ink dot. Run `driftAudit()` in the browser console to see tap counts. If you redraw a page, bump its number in the `REV` map so old saves for that page are dropped.
