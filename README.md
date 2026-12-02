# Drift Colors

**An illustrated colouring journal for slow evenings.** Twelve quiet places, one small snail traveller, and a short story left on every page.

**[Open it in your browser: riddhisc.github.io/Drift-Colors](https://riddhisc.github.io/Drift-Colors/)**

It is a single HTML file with no build step, no dependencies and no account. Everything is drawn in code, and your progress is saved in your own browser.

![The contents page](screenshots/readme/01-contents.png)

---

## What it feels like

Drift Colors is built to be calm, not competitive. There is no timer, no score to chase and no wrong colour. You tap a shape, it fills softly, and the page slowly comes to life. If you want company, turn on the calm music. If you want a nudge, ask for colour ideas. If you simply want to carry on, tap the next shape.

![Colouring a page](screenshots/readme/02-colouring.png)

---

## Features

### Twelve illustrated pages
Each page is a small scene with its own place and a short story you can read as you go. Lumi the snail and a cat keep you company.

![All twelve pages](screenshots/readme/07-all-twelve-pages.png)

| No. | Page | Place |
|---|---|---|
| 1 | The Corner Café | Rue des Tilleuls |
| 2 | After Closing | The bookshop on Ferry Lane |
| 3 | The Night Train | Carriage 7, somewhere north |
| 4 | The Glasshouse | Behind the old observatory |
| 5 | Apartment 4B | The first evening |
| 6 | The Saturday Market | Under the plane trees |
| 7 | The Harbour Postcard | Where she spent one summer |
| 8 | The Lantern Alley | A street that isn't on the map |
| 9 | The Rooftop Observatory | Above the chemist's |
| 10 | Side B | The record shop by the canal |
| 11 | The Winter Tram | Last stop before the river |
| 12 | The Clockmaker's Table | Where the hours are mended |

Ten pages are Easy, one is Medium and one is Hard. Large shapes are single taps, and rows of tiny things (books, tiles, bottles) are grouped, so a page never turns into a chore.

### Calm pages, by design
Page 2, *After Closing*, was redrawn as a quiet window nook: one arched window, a sleeping cat, a lamp, a cup of tea and a plant. It replaced a crowded bookshop of tiny boxes. The idea runs through the whole journal: fewer, bigger, friendlier shapes.

![After Closing, before and after colouring](screenshots/readme/08-after-closing.png)

### Calm music
Press **Calm music** (or **U**) for a slow chord pad with a few soft bells. It is generated live in your browser, so there are no audio files to download. A slider sets the volume. It is off until you switch it on, and if you left it on last time it resumes quietly on your first tap, because browsers do not allow sound before then. It rests when you switch tabs.

### Colour ideas
Pick a colour and three that sit well beside it appear under the palette. Press **Suggest colours** (**G**) for a ready-made combination for the page you are on, with the matching swatches ringed. Press it again for the next idea (*Quiet harmony*, *Gentle contrast*, *Soft trio*), and a fourth time to switch it off.

![Colour ideas ringed in the palette](screenshots/readme/03-colour-ideas.png)

### Palettes that open as you move ahead
Colouring unlocks richer colours.

| Palette | How it opens |
|---|---|
| First light | Always open (the colours chosen for each page) |
| Studio | Colour 25% of the page |
| Evening | Colour 50% of the page |
| ✦ Gilded | Finish 2 pages (champagne, gold leaf, rose gold, copper) |
| ✦ Jewel | Finish 5 pages (emerald, sapphire, amethyst, ruby) |
| ✦ Aurora | Finish 9 pages (mint glow, sky glow, violet glow, orchid) |

Locked palettes tell you exactly what is needed, and you are told the moment one opens. Colour half of a page to open the next one.

![The Gilded premium palette](screenshots/readme/04-premium-palettes.png)

### Finishing a page
When the last spot is coloured, petals drift down over your finished picture, and a short note is saved to your collection. A dialog then offers **Next page**, **Read the story** or **Keep it**. Once a page is complete, *Next spot* and *Show what's left* rest, since there is nothing left to find. Undo a spot and they wake up again.

![Finished page celebration](screenshots/readme/05-celebration.png)

### Help when you want it
- **Show what's left** (L) softly highlights the shapes you have not coloured yet.
- **Next spot** (N) scrolls to the nearest uncoloured spot and pulses it.
- **Auto-finish** appears at 80% and colours the rest for you. You can still undo it.
- **Zoom and pan** go up to 6 times, so small details are easy to tap.
- **Undo, redo and clear page** are always there.
- **Eraser** takes a colour back off.

### Keep what you make
Progress saves automatically in your browser. **Save** stores it now, and **Download** exports your picture as a PNG. Your **Collection** keeps a note for each finished page, and every page earns up to three stars (at 50%, 80% and 100% coloured).

### Works on a phone
Touch is a first-class way to play. Taps tolerate a little hand drift, and the palette and tools reflow for small screens.

<p align="center"><img src="screenshots/readme/06-phone.png" alt="Drift Colors on a phone" width="320"></p>

---

## Keyboard shortcuts

| Key | Action | Key | Action |
|---|---|---|---|
| **B** | Paint | **N** | Next spot |
| **M** | Move (pan) | **L** | Show what's left |
| **E** | Eraser | **T** | Read the story |
| **P** | Change palette | **U** | Calm music on/off |
| **G** | Suggest colours | **C** | Collection |
| **Ctrl/⌘ Z** | Undo | **H** or **?** | Help |
| **Ctrl/⌘ Y** or **Ctrl/⌘ Shift Z** | Redo | **Esc** | Back to contents |
| **Ctrl/⌘ S** | Save | **+ / − / 0** | Zoom in / out / reset |
| **Ctrl/⌘ Shift S** | Download PNG | **Delete** | Clear the page |

---

## Run it yourself

No install is needed.

1. Download or clone the repo.
2. Open `index.html` in any modern browser.

To host it, turn on **GitHub Pages** (Settings → Pages → Deploy from branch → `main` → `/ (root)`), and the site goes live at `https://<your-name>.github.io/Drift-Colors/`.

Progress is stored in your browser's local storage under this site's address. Clearing site data resets it.

---

## Project layout

```
index.html      the whole game: pages, painting, palettes, music
README.md       this file
screenshots/    before/after for every page, plus screenshots/readme/ for this README
tests/          Playwright scripts (see below)
tools/          patch scripts used to produce v3 from v2
audit/          region and tap counts per page, before and after
archive/        the original v2 file
```

### Tests
The tests drive a real browser with Playwright.

| Script | Covers |
|---|---|
| `tests/e2e.js` | painting, undo and redo, save, reload, download, tap counts |
| `tests/calm.js` | taps that drift, stable swatches, colour ideas, premium palettes, calm music |
| `tests/finish.js` | finishing a page: buttons rest, celebration, next page, undo and redo |
| `tests/audit.js` | region and tap counts for every page |
| `tests/shots.js` | page screenshots |

```
npm install playwright
node tests/calm.js index.html
node tests/finish.js index.html
```

---

## For page authors

Pages are drawn in code as SVG shapes inside `scene({...}, () => { ... })` blocks in `index.html`.

- Rows and clusters of small things are **one region**: `fm([...])`.
- Decoration is a stroke (`k(...)`) or an ink dot (`ink(...)`), so it is never a tap target.
- Run `driftAudit()` in the browser console to see tap counts for every page.
- If you redraw a page, bump its number in the `REV` map so old saves for that page are dropped.
- A page's own colours live in the `ART` table: `a` is First light and `b` is Evening.

---

## Built with

Plain HTML, CSS and JavaScript, with the Web Audio API for the music and SVG for every illustration. Tested with Playwright.
