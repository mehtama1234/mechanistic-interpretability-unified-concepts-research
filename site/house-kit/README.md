# House kit (vendored)

The Sense to Silicon house style, copied from the `house-kit/` folder of the signal-desk-ui repository (version in `VERSION`, MIT licence in `LICENSE`).

- `fonts.css`, `tokens.css`, `components.css`, `components.js`, `premium.css`, `premium.js`, `drawkit/`: the kit, unchanged.
- `fonts/`: Source Serif 4, Inter Tight and JetBrains Mono, self-hosted under the SIL Open Font License (licences beside them).
- `site.css`: this site's thin layer (two font faces, layout only; every colour and size is a kit token).

The figures on `index.html`, `whitepaper.html` and `deck.html` are drawn by `site/figures/build_figures.py`:
run `python3 site/figures/build_figures.py` after changing a figure or its source numbers.
