# Alin

**Shannon's ionic radii, checked against measured bond lengths.**

Open it at **https://superbladesman.github.io/Alin/**

Alin compares Shannon's 1976 effective ionic radii, the bond valence model and Gagné's measured bond lengths, ion by ion, and says where each one holds up. Short version: the radii Shannon marked as most reliable still match measured bond lengths to within 0.3%. Most of the error people see comes from adding 1.40 Å for oxygen, when the measurements imply about 1.37.

The page has five tabs:

- **Look up.** A periodic table explorer. Pick an element and an anion to see what is known about each of its ions: measured mean bond lengths, Shannon's radii with his flags, the bond length a regular polyhedron would have by bond valence, and every published bond valence parameter set for the pair, with the one Eir uses marked. Each ion panel recommends a bond length and a radius at the coordination you choose, and says why, or why no single value will do.
- **Find a dopant.** Pick a host ion and a coordination number, set how close in size, and rule out what you can't use: carcinogens, mutagens, reproductive toxicants and acutely toxic ions (CLP Annex VI, IARC, RoHS), radioactive elements, critical raw materials (UK 2024, EU 2024), and elements above a price, a supply concentration or below a crustal abundance. Each candidate shows its cost, supply and flags, and compares against the host in one click.
- **Calculators** that say what they used: perovskite tolerance factors, pyrochlore against defect fluorite, spinel a and u, P2 against O3 for layered sodium oxides, expected bond length, mixed sites and doping series, a bond valence sum for one site, and molar mass, theoretical capacity and element cost for a formula. Each shows the radii, flags and parameters behind its answer, and offers only ions that work at each site. Where Shannon lists no CN XII radius for an A-site cation, the tolerance factors use the nearest one he does, as Bartel and co-workers did, and say so.
- **Findings.** An audit of the reference data, including four copies of Shannon's table that software commonly imports and the errors it found and fixed in [Eir](https://github.com/SuperBladesman/Eir), with three short tours: why Co³⁺ in oxides measures low spin, why Se⁴⁺ has no single radius, and how little the oxygen radius moves a tolerance factor.
- **How it works.** The rules behind each recommended value, the method and sources, and the data downloads.

Alin is a companion to Eir, which checks whole crystal structures. Alin is for one ion or one site at a time.

**Without JavaScript.** The page above needs JavaScript. Every bond length and radius its ion panels recommend is also in [plain tables](https://superbladesman.github.io/Alin/values.html), one per anion plus one for radii, and in [`data/recommended.csv`](data/recommended.csv), and [`llms.txt`](https://superbladesman.github.io/Alin/llms.txt) describes the site for language models and other tools that read pages as text.

## How it is built

`index.html` is one self-contained page: the data are embedded, and the only other files it loads are the fonts in `fonts/` and the visit counter in `js/`. There are no cookies. Each visit is counted by [GoatCounter](https://www.goatcounter.com), which receives the page, its title, the referring page and the screen width, and keeps no personal data. The counter script is a copy of GoatCounter's `count.js`, served from this repository.

- `template.html` is the page, with `__DATA__` and `__FLAGS__` where the data go.
- `data/alin-data.json` holds the data: radii, measured means, bond valence parameters and the audit figures.
- `python build.py` puts them together as `index.html`, with the headline figures and the guide's numbers written into its HTML, and writes the plain tables (`values.html`, `values-O.html` to `values-Te.html`, `values-radii.html`), `data/recommended.csv` and `llms.txt` (`tools/plain.py`).
- `tools/flags.py` builds `data/alin-flags.json` and `data/flags.csv` (hazard, cost, supply and radioactivity flags) from the cited extracts in `data/sources/`; `tools/flag_sources.py` records every choice behind them, and `tools/extract_sources.py` remakes the extracts from the USGS Mineral Commodity Summaries 2026 data release, ECHA's Annex VI table (ATP23) and the mendeleev package.
- `tools/recommend.py` holds the page's "Which value should I use?" rules in Python; `python tools/check_parity.py` (Playwright and Chrome) checks it against the page for every ion, anion and coordination number.

## Sources

Every number on the page is traced to its source, listed at the foot of the page. The main ones:

- R. D. Shannon, *Acta Cryst.* A**32** (1976) 751–767.
- O. C. Gagné and F. C. Hawthorne, *Acta Cryst.* B**71** (2015) 562–578, and Gagné and Hawthorne's bond length surveys (2016 to 2020); O. C. Gagné, *Chem. Sci.* **12** (2021) 4599–4622.
- F. C. Hawthorne and O. C. Gagné, *Acta Cryst.* B**80** (2024) 326–339.
- I. D. Brown, bvparm2020.cif (IUCr), redistributed under its notice: see [NOTICE.md](NOTICE.md), which also records the changes made here.
- H. Chen and S. Adams, *IUCrJ* **4** (2017) 614–625.

## Licence

The code is MIT licensed (see [LICENSE](LICENSE)). The data and fonts come from the sources in [NOTICE.md](NOTICE.md), under their own terms.

Nik Reeves-McLaren, University of Sheffield.
