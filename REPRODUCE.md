# How this repository was made

## The first commits (28 October to 16 November 2026)

1. The World Law Sources register (https://claude.ai/artifact/DdS9F6yqpPZtV2i7FGQhYZ, private to Lexifina) was compiled on 28 October 2026 by Claude Code running Claude Opus 5.5 (`claude-opus-5-5`), with research sub-agents on the same model. They read each source’s own pages, official descriptions, and Internet Archive copies for sites that block automated readers. Links were checked with curl.
2. The register rows were exported to `scripts/world-law/register.json` in the Lexifina repository (sha256 `d9227a6c3bb0ede0311f050e70af718ec0dfbec2248ea97e85efa8bb995caab1`).
3. `python scripts/world-law/build_countries.py <out> --push` (script blob `05900382ae230db5d92569e1581ac13a5e7d8ce6`) wrote README.md, SOURCES.md, jurisdiction.json and this file for every country, committed them as one commit dated 2026-10-28T12:00:00+00:00 by Lexifina <world-law@lexifina.com>, and pushed each to a private repository under the lexifina organisation.

That placeholder history is kept: the law history below is appended to it, not written over it.

## The law history (26 November 2026)

### Why secondary copies

Tuvalu Legislation Online (https://www.tuvalu-legislation.tv), the official site of the Office of the Attorney-General, says a user "may not transmit, distribute or commercialise the material without the permission of the Government of Tuvalu". No text is taken from it (on 26 November 2026 it also answered every request with HTTP 502). Tuvalu's Copyright Act (Cap. 40.24) has no exception for official texts. Lexifina's decision: the law texts come from two secondary copies that publish Tuvaluan laws openly and carry no permission notice of their own, the same course taken for Brunei. Every such commit says so in its `Source-status: secondary copy (...)` trailer. PacLII is not used (Cloudflare challenge).

### Sources

| Source | What was taken | Requests | Terms |
| --- | --- | --- | --- |
| FAOLEX (faolex.fao.org) | The 177 Tuvalu records listed in FAOLEX's public sitemaps (`/sitemaps/documents-1..5.xml`); the PDF of every record that is a law (policies, plans and international agreements left out) | 1 in flight, about 1 a second | Non-commercial use with credit to FAO |
| WIPO Lex (wipo.int/wipolex) | The 31 Tuvalu laws listed on the Tuvalu profile page and linked detail pages, each English PDF through the signed link the page itself gives | 1 in flight, about 1 a second | Free; WIPO content CC BY 4.0 |
| Internet Archive (archive.org) | Added 27 November 2026: the four Tuvalu law items found by the archive.org search API (Public Holidays Act, 2008 and 2022 Revised Editions; Public Holidays (Amendment) Acts 2018 and 2020), the original PDF of each (the 2020 Act is a scan without a text layer and is held) | 1 in flight, about 1 a second | Uploads state no licence; rights stay with their holders |
| Constitute (constituteproject.org) | The Constitution of Tuvalu 2023 and the 1986 Constitution as amended to 2010, as HTML from `/service/html?cons_id=...`; a cross-check only, not committed (the 2023 text is taken from FAOLEX's 2023 Revised Edition PDF; the 2010 text has no day) | 2 requests | CC BY-NC 3.0 |

### Steps

The scripts are in `scripts/tuvalu-law/secondary/` of the Lexifina repository.

1. `fetch.py` (run detached, below-normal priority, one thread per host) saves the FAOLEX records (`cache/rec/`), the WIPO Lex detail pages (`cache/wipo/`, `cache/wipo_meta.json`), the Constitute HTML (`cache/constitute/`), the Internet Archive item list (`cache/ia_items.json`, `fetch.py archive`) and every PDF (`raw/faolex/`, `raw/wipo/`, `raw/ia/`). Its log is `progress.log`.
2. `build.py` reads each PDF's own text layer with PyMuPDF (no OCR is run), drops texts that are page scans without a text layer, and dates each text:
   - a Revised Edition text (`2008 Revised Edition` or `2022 Revised Edition` printed on every page) is dated 31 December of that year, the date FAOLEX records as the consolidation date of that edition's texts (`Date-basis: consolidation`); older Revised Editions (1977, 1978, 1990) give only a year and are held;
   - a text as made is dated by the `Commencement [...]` line printed under its long title (also written `(Commencement: ...)` or `Commencement: ...`), else by a commencement section with a day or a "With effect from" day, else by the entry-into-force date FAOLEX or WIPO Lex records, else by the day it was published by exhibition (`Date-basis: publication`), else by its day of assent, from an "Assented to", "Assent Date" or "I assent ... Governor-General" line (`Date-basis: assent`); with none of these it is held;
   - a chapter renumbered between editions keeps one folder, named with the chapter number of its latest edition;
   - five United Kingdom statutes of general application that FAOLEX files under Tuvalu, and one project plan, are held as out of scope;
   - the Constitution of Tuvalu Act 2023 (2023 Revised Edition, FAOLEX) is dated 1 October 2023, the "commencement date" in Schedule 5, paragraph 1.
   It places each version by type and year (see [STRUCTURE.md](STRUCTURE.md)) and keeps one copy of a version found in two sources (the born-digital one, then the longer one). It writes `cache/versions.json`.
3. `commit.py run` writes each version into its folder, one file per section (a bare section number followed by its heading starts a section; the longest increasing run of section numbers is taken, so page numbers and the arrangement of sections fall out), and commits it on top of `main`, dated noon UTC+12:00 on its in-force day. Page furniture (running heads, `CAP.` lines, `Page N`, `2008 Revised Edition`) is dropped; nothing else in the text is changed.
4. Held texts, with the reason, are listed in `data/held.json`.

No AI model runs in these steps, and no AI wrote legal text. The scripts were written by Claude Code running Claude Opus 5.5.

### Limits

- The texts are secondary copies; for anything that matters, read the official text.
- Only the laws FAOLEX and WIPO Lex hold are here: mostly natural resources, environment, land, shipping, health, intellectual property and trade, plus the Constitution and the Penal Code. The Criminal Procedure Code, the Evidence Act and most other chapters of the Revised Edition are not in either source.
- Section splitting follows the text layer's line order; where the layer puts a section number away from its heading, that section's text stays in the section before it.
