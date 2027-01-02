# MathFinder copy: what to review

**v0.63 (2027-01-02).** Same rules data and OGL lines. New: the feat stones. Their pictures are own 3D renders. The fonts Cinzel, Alegreya Sans and Alegreya SC are under the SIL Open Font License 1.1; its text is in `FONTS-OFL.txt`, in the page itself and beside the font files. The table of feat kinds (`src/71-feat-stones-data.js`) has the replaced names.

**v0.62 (2027-01-01).** Same rules data and license lines; new code for spell slots and size, names replaced and checked like the rest.

**v0.61 (2027-01-01).** Same rules data and license lines. New: the ranking of all feats (own work, `src/26-feat-ranks-data.js`). 51 feats stand in it under their replaced names, and the two feats that are not Open Game Content are left out.

**v0.60 (2027-01-01).** Same rules data and license lines; three guides corrected, four prestige classes with more of their requirements, under the replaced names.

**v0.59 (2026-12-31).** Same rules data and license lines. New texts (323 gestalt builds and their guides, 143 renewed guides) are own work; names replaced and checked like the others.

**v0.58 (2026-12-29).** Same rules texts and license lines; 489 archetype powers are split out of the archetypes' own texts, as many as in the original edition, under the replaced names.

**v0.57 (2026-12-28).** Same rules data and license lines. The new tables by hand (named magic items, prestige class requirements) have the replaced names of the item and class records, and leave out three items whose only source is not Open Game Content (`REMOVED-NOT-OGC.txt`).

**v0.55 and v0.56.1 (2026-12-28).** Two pages from one source, normal and light, with the same texts. New texts: guides for the 12 builds of one Gambit character (own work). Same rules data and license lines as v0.53. The page files are ISO 8859-15: don't save them again as UTF-8. Searching by a printed name works from fingerprints; the names themselves are not in the source. In `tests/sin-magic.js` the check "a feat by the name in the book" fails here on purpose, because the test holds this edition's name.

**v0.53 (2026-12-27).** New texts: the companion guides (own work; links go to the open rules texts) and two more Gambit house-rule items. Of the rules data only the familiars changed. No new sources, so Section 15 is the same.

**v0.49 to v0.52 (2026-12-26 and 27).** Code and homebrew only; same rules data, names and license lines as v0.48.1.

**v0.48.1 (2026-12-26).** Made with `make_public.py`: the rules data is built with the original names, then names are replaced in the data and the source with the same rules. New: 352 more names replaced (`name-replacements.csv`), Section 15 lines for the Legendary Samurai and Rogue Glory, and the Legendary Samurai guide. The same 92 entries are left out, so tests that look for them (Jungle Lord, Sword-Devil, Warlord, radium weapons and the like) fail here on purpose. The other guides' PDFs are unchanged since v0.21. What follows describes the first copy (v0.12).

Updated 2026-12-17: now on GitHub in the `OGL compliant` folder (draft). The original Pathfinder-named files were removed from the repo's current files.

This folder is a **temporary OGL 1.0a copy** of the character builder (v0.12), its reference data and all 170 guides. Nothing on GitHub or the PC has been changed. The originals in project files are untouched.

## What's here
- `MathFinder Character Builder/`: the ready-to-share package (builder HTML, Class/Prestige/Mythic/General Guides with Guide Data, `OGL.txt`, `README.md`). Same layout as the PC folder.
- `source/`: scrubbed builder source (`builder-src`, no data.json), guide generator (`guides-src`), reference data (`builder-ref`), masters (`new-masters`).
- `tools/`: the scripts that made this copy (`run_all.sh` runs everything), the name map (`pi-map.json`, hand-picked names in `curated.py`), Section 15 sources and `license/`.
- `docs/name-replacements.csv`: every original name and its stand-in (1,470). `docs/names-kept-to-check.txt`: 1,011 capitalised names left alone because they look like ordinary English. `docs/REMOVED-NOT-OGC.txt`: 92 entries removed.

## What changed
- Pathfinder → MathFinder, PF1 → MF1 (internal save IDs kept, so old saves still open).
- Setting names (gods, places, peoples, organisations, characters) → cheeky stand-ins such as "Hidden Coin God", "MathFinder World", "Hidden Devil Empire"; the rest get "Hidden Name N".
- "Paizo" → "official"/"the publisher" except in legal text.
- Official FAQ text replaced by a note pointing to the Archives of Nethys link (FAQ text isn't Open Game Content).
- 92 entries whose only source is a blog post, comic, condition card, web enhancement or the Society organized-play guide removed; 4 guide mentions of them dropped.
- Added: unofficial notice bar and License button in the builder; OGL text, Open Game Content declaration and Section 15 in `OGL.txt` and appended to every guide PDF (9 pages); guide footer now says "Unofficial · OGL 1.0a" instead of "For personal use".

## Checks run
- Builder tests: 0 errors, 477 of 656 build paths clean, only the known Brannoc CMB difference (same as original). Loads in under 1 s.
- All 170 guides build with 0 failures.

## Still open before publishing
1. Section 15 is complete for every book used. Three lines (Guide to Darkmoon Vale, AP #64, Realm of the Fellnight Queen) were built from the books' credits and are marked FROM CREDITS.
2. **Elephant in the Room**: check the license page of your PDF; its Section 15 line is marked "TO CHECK".
3. "MathFinder" name: kept unless Paizo asks for a change (owner, 2026-12-17).
4. Archives of Nethys links still use the original names (kept so links work).
5. Skim `names-kept-to-check.txt` for any setting names that slipped through.
6. Community fan-guide ratings remain (credited as opinions, not rules text).
7. The 4-page prestige guides become 13 pages with the license pages.

## Rebuild
`bash tools/run_all.sh` (needs the original sources copied into `src/` as the script expects).
