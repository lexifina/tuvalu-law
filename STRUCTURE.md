# Structure

The law of Tuvalu, laid out by type and year. No folder holds more than 1,000 entries.

```
constitution/                           The Constitution of Tuvalu: the 1986 Constitution as printed in the
                                        2008 Revised Edition (Cap. 1.02), then the Constitution of Tuvalu 2023
revised-laws/cap-NN-NN-<slug>/          A chapter of the Revised Edition of the Laws of Tuvalu (for example
                                        cap-10-20-penal-code); subsidiary legislation printed under a chapter
                                        has its own folder, cap-NN-NN-N-<slug>
acts/<year>/<NNN>-<slug>/               An Act of Parliament as enacted: Act No. NNN of <year>
                                        (<slug>/ alone where the number is not known)
subsidiary/<year>/<NNN>-<slug>/         Subsidiary legislation as made (regulations, orders, notices,
                                        declarations): L.N. No. NNN of <year>
```

Files in each folder: `preamble.md` (title, long title, commencement line and anything before the first
section), `section-NNN.md` (one per section, `section-005a.md` for section 5A), `schedule-NN.md` (one per
schedule, in order) and `endnotes.md` (the Revised Edition's endnotes: the laws each chapter was made and
amended by). Where the text layer has no section numbering to split on, the whole text is in `text.md`.
The Constitution of Tuvalu 2023 comes from HTML, so its section files keep the section heading as a `##` line.

## Commits

One commit per version, dated noon Pacific/Funafuti (UTC+12:00) on the day the version took effect; a
version in force before 1970 is stamped 1 January 1970 with the real day in its subject and `In-force:`
trailer. Every commit carries:

- `In-force:` the day (YYYY-MM-DD) and `In-force-basis:` how it was found (the `Commencement [...]` line
  printed under the long title, a commencement section, the entry-into-force date the secondary source
  records, or the date to which a Revised Edition is consolidated);
- `Date-basis:` `in-force`, `assent` or `consolidation`;
- `Source:` the record page, `Source-status: secondary copy (<source>, <file URL>)` and `Source-sha256:`;
- `Text-source:` `PDF text layer` (born-digital), `publisher OCR` (a text layer made by the publisher over
  page scans; no OCR is run for this repository) or `Constitute Project HTML`.

The author is the law that made the version (`Penal Code`, `International Companies Act 2009 (Act No. 10 of
2009)`); Revised Edition texts are credited to `Revised Edition of the Laws of Tuvalu 2008` (or 2022) and
dated 31 December of that year, the date to which the edition is consolidated.

Texts with no text layer (page scans only), with no reliable date, or duplicated across sources are not
committed; they are listed with the reason in `data/held.json`.

## Corpus

global-law reads this repository as `tv/national/acts` (see `corpus.json`).
