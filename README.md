# Tuvalu: law history in git

The law of Tuvalu as a git history: one file per section, one commit per version on the day it took effect, and the law that made each version as the commit's author. `git blame` names the law behind every line; `git log` lists every version of a section; picking a date gives the text in force that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is Tuvalu's national law, which global-law reads at `tv/national/acts/`.

**What is in it now:** 145 laws in 150 dated versions, 1976 to 2023: the Constitution (2008 Revised Edition, then the Constitution of Tuvalu Act 2023), 86 chapters of the Revised Edition of the Laws (the Penal Code and the Public Holidays Act in their 2008 and 2022 editions among them), 38 Acts and 20 pieces of subsidiary legislation as made. The layout is in [`STRUCTURE.md`](STRUCTURE.md); 27 texts held back (no reliable date, page scans, duplicates) are listed in [`data/held.json`](data/held.json).

**Where the text comes from.** The copyright notice of Tuvalu Legislation Online, the official site, says: "A user may download, store in cache, display, print and copy the material in unaltered form only. A user may not transmit, distribute or commercialise the material without the permission of the Government of Tuvalu." No text is taken from it. The texts here are secondary copies of the official PDFs held by FAOLEX, WIPO Lex and the Internet Archive, each commit marked `Source-status: secondary copy (...)`; [`REPRODUCE.md`](REPRODUCE.md) says how they were dated and split.

**What is missing:** most chapters of the Revised Edition, including the Criminal Procedure Code and the Evidence Act, which neither secondary source holds, and the amendments made between the 2008 and 2022 editions. They need the official site.

The laws are in English, as Tuvalu publishes them.

## Sources

| Source | Kind | Past versions | Notes |
| --- | --- | --- | --- |
| [Tuvalu Legislation Online](https://www.tuvalu-legislation.tv) (Government of Tuvalu) | Official legislation site: the Revised Editions of 2008 and 2022 and later acts | yes, a version history per act and regulation | Not used: copyright is retained by the Government of Tuvalu, and the material may not be redistributed without its permission |
| [FAOLEX](https://faolex.fao.org/) (FAO) | Secondary copies: Revised Edition chapters, Acts, regulations and the Constitution of Tuvalu Act 2023 | 2008 and 2022 editions of some chapters | Used; non-commercial use with credit to FAO |
| [WIPO Lex](https://www.wipo.int/wipolex/) (WIPO) | Secondary copies: the Constitution and Penal Code (2008 Revised Edition), intellectual property, trade and company laws | some | Used; free |
| [Internet Archive](https://archive.org/) | Secondary copies: third-party uploads of the Public Holidays Act (2008 and 2022 Revised Editions) and its 2018 amendment | 2008 and 2022 editions | Used; the uploads state no licence of their own |

## Licence

See [`LICENSE`](LICENSE): the terms of each source, and why the official site is not used. Lexifina's own contributions (the arrangement of the history, the commit messages, the documentation and the tables) are CC0 1.0.

No AI wrote legal text. The sources register was compiled by Claude Code running Claude Opus 5.5, with research sub-agents on the same model; the build scripts were written by Claude Code, and no AI model runs when these files are built (see [`REPRODUCE.md`](REPRODUCE.md)).

## How it is checked

- [vulnerabilities/](vulnerabilities/): possible drafting mistakes in this law, found by global-law's detectors and checked by hand. Not run yet.

## Visualisations

- [visualisations/](visualisations/): charts drawn from this repository. Not drawn yet.

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published
