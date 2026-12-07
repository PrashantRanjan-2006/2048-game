# 2048

A browser-playable version of the classic 2048 puzzle. The original Python/Pygame implementation remains in `2048-In-Python-main/2048-In-Python-main`.

## Play locally

Open `index.html` in a browser, or serve the repository root with any static file server:

```bash
python -m http.server 8000
```

Then visit <http://localhost:8000>.

Use the arrow keys or WASD to move tiles. On touchscreens, swipe in the direction you want to move. The game also supports undo and saves your best score in the browser.

## Deploy to Vercel

Import this GitHub repository in Vercel and use the repository root as the project root. This is a static site and does not need a build command or output directory configuration; Vercel serves `index.html` directly.
