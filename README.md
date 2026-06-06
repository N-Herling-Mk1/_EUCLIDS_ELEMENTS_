# Euclid · a working notebook

A no-framework static site for working through Euclid's *Elements*, one proposition
at a time: read the enunciation, write the proof with figures, keep notes, track progress.

## Layout
```
index.html              shell (links css/js, fetches content)
standalone.html         single-file offline build (generated)  ← open this with no server
css/theme.css           TRON Ares tokens + figure classes
js/app.js               router · marked + KaTeX · notes export · map
data/manifest.json      derived index (titles, types, deps, status)  ← generated
content/
  foundations.md        23 definitions, 5 postulates, 5 common notions
  book-01/I-1.md … I-48.md
figures/                themeable standalone SVG (var(--color-text-*))
build.py                regenerates manifest.json + standalone.html from content/
generate.py             one-time scaffolder (this run)
```

## Workflow
1. Edit a proposition: `content/book-01/I-NN.md` — fill `## Proof` and `## Notes`,
   bump `status:` in the frontmatter (todo / wip / review / done).
2. Add a figure: drop `figures/I-NN.svg` (use `var(--color-text-primary/secondary)`,
   never hardcoded light/dark colors) and add `figure: I-NN.svg` to the frontmatter.
3. Run `python build.py` to regenerate `data/manifest.json` and `standalone.html`.
4. Commit.

## Serving
- `index.html` uses `fetch`, so serve over http: `python -m http.server` then open localhost.
- `standalone.html` has everything inlined — open it directly (file://), no server.

Source of truth is always the `.md` files and `figures/`. The manifest and standalone
are derived; never hand-edit them.
