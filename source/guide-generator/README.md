# Class guide generator (guidegen)

One shared generator for every MathFinder 1e class guide ("tome"). A class is a content package;
the generator checks it against builder-ref, renders the PDF and writes the builder .json.

## Build a guide

    python3 -I build_guide.py wizard --ref "<path to builder-ref>" --out "<output folder>"

Needs Python 3 and reportlab. Fonts (Lora, Source Sans 3) are in fonts/ (or set GUIDEGEN_FONTS).
The build stops with a list of problems if any rated name, spell level or [[link]] fails to match builder-ref.
It writes `<file_stem> v<version>.pdf`, the matching `.json`, and `build-report.json`.

## Layout

- `guidegen/dsl.py`      content format: Guide, chapters, blocks, and the row format `rating | Name | note | key=value; ...`
- `guidegen/ref.py`      read-only access to builder-ref (names, citations, AoN links); book names that builder-ref stores as Markdown links are cleaned to plain titles
- `guidegen/resolve.py`  checks every entry and link before anything is rendered
- `guidegen/checks.py`   rules checks against builder-ref: point buy, feat levels, Build Path prerequisites and caster levels (see below)
- `guidegen/pdf.py`      the renderer (reportlab); repeats passes until page numbers settle
- `guidegen/export.py`   the builder .json (same shape as v1/v1.1, plus build_paths)
- `guidegen/style.py`    fonts, colours, paragraph styles; cover art is picked from `pdf.MOTIFS` (`book`, `sword`, `leaf` for nature classes)
- `guidegen/chapters.py` shared chapters every guide uses (how to use, sources, traps, FAQs, EitR, Ask your GM, back matter)
- `guidegen/community.py` fills in community ratings (fan-guide opinions, small grey text) from `community_sources`
- `classes/<class>/`     one package per class; `guide.py` defines `build(ref)`
- `classes/common/`      rows shared by several guides (mythic feat groups, mythic EitR rows, the Gambit weapon talents row
  `gambit_rows.weapon_talents()` for every weapon-using class) and `deities.py` (which deities grant which domain or
  subdomain, parsed from the cleric domain texts: `deities_of`, `granting_all`, `domains_of`); import instead of copying
  - `companion_rows.py`: `COMPANION_ARCHETYPES` for every companion class, and `COMPANIONS_FULL` / `OTHER_COMPANIONS` (the
    rated and named druid companion list) for a master at full druid level (druid, hunter). A ranger's companion runs three
    levels behind, so `ranger/bond.py` keeps its own rows.
- Prestige guides: `classes/common/prestige.py` builds a short guide from each `prestige_<name>/spec.py` (its docstring lists the
  spec fields). Optional `SPELLCASTING` replaces the At a Glance spellcasting line when a class advances casting without a spells
  column (the Evangelist's aligned class).
- Mythic guides: `classes/common/mythic_path_tome.py` builds a whole path tome from a `spec.py` (see `classes/mythic_guardian/spec.py`);
  `mythic_rules.py` holds the shared rules chapters and Ask Your GM items, `mythic_tiers.py` the tier groups from `data/mythic-tiers.json`
  (rows get `lvl=` automatically, and Build Paths are checked so no ability comes before its tier, and every mythic feat's base feat,
  earlier mythic feat and minimum tier are in the plan: `check_feat_prereqs`), `mythic_universal.py` the 50 universal
  abilities, and `mythic_starstone.py` the Hidden Ascension Stone deity abilities. The Player's Guide copies each tome's first `default` Build Path and
  relinks it, so a change in a tome reaches the guide on the next build.
- `data/`, `tools/`      extra lookup data and helper scripts used to draft content (for example `tools_mythic_feats.py`)
- `tools/tools_community.py` turns a community guide in the reference library into a small json
  (`slash`, `stars` or `colour` format); save it as `classes/<class>/data/community-<author>.json`.
  It strips stray `[` brackets from names. `community.py` also tries "Name kind" (so a json row "Air domain"
  or "Sylph race" matches the rated entry Air or Sylph).
- `tools/tools_minlvl.py` and `tools/tools_pointbuy.py` were the hand checks for feat levels and arrays. The build now
  does both (`guidegen/checks.py`), so they are only needed for drafting.

## Guide settings (in guide.py)

- `package` must match the folder name given to build_guide.py, or the build stops.
- `plural` for nouns the generator can't pluralize (for example "mythic heroes").
- `lvl_label` renames the level column (mythic guides use "Tier").
- `LOOKUP` may be a callable, so a guide can search several kinds (class options, mythic abilities, feats).
- `BuildPath(classes=[[name, levels], ...])` fills the builder summary for multiclass or mythic paths.
- `BuildPath(sequence=[[class, levels], ...])` is required for a multiclass path: the class levels in the order taken,
  e.g. `[['Fighter', 1], ['Wizard', 5], ['Eldritch Knight', 10], ['Wizard', 4]]`. The checks use it for BAB, caster level
  and spell levels at each character level.
- `BuildPath(granted=[...])` feats the path gets free (archetype or race); `lost=[...]` class feats from
  `Guide.granted_feats` that its archetype replaces (warpriest Cult Leader and Sacred Fist lose Weapon Focus);
  `waived=[...]` feats whose prerequisites its archetype changes (weapon master: Advanced Weapon Training at 4th).
- `Guide(point_buy=25)` the buy every Build Path's scores must cost. `granted_feats=[...]` feats every member of the class
  has (brawler: Improved Unarmed Strike; warpriest: Weapon Focus). `bonus_feat_bab='level'` when the class's bonus combat
  feats use class level as BAB and fighter level (warpriest); mark those picks `(B)` in the level table.
  `feat_ability_floor={'Int': 13}` when a class meets an ability prerequisite of combat feats anyway (brawler's cunning).
- `chapter.rated(..., sort=True)` orders rows by rating, highest first (stable).
- `chapter.rated(..., columns='compact')` prints a dense table in small type for long lists (the racial traits mini guide).
- Row option `show=Label` prints a shorter label in the rated table while the entry name (and .json key) stays unique, e.g.
  entry "Darkvision (Ifrit)" shown as "Darkvision" under the Ifrit heading.
- `chapters.ratings_and_labels(..., faq=False)` leaves out the OFFICIAL FAQ label for a guide with no FAQs chapter.
- `chapter.rated(..., extra='key')` shows that row option under the entry name (archetypes: `replaces`; blessings: `deities`).
- `community_sources=[(label, json path)]` and `community_note` (one sentence, starting "Grey community ratings are from ...").
  A hand-written `community=` on a row wins over the json. Leave both empty when there is no community guide.
- `LOOKUP` maps extra kinds to builder-ref, e.g. `'blessing': ('option', 'warpriest-blessings')`, `'feature': ('class', None)`.
  The link resolver only knows spell, feat, item and trait names, so link a rated option by its rated name
  (`[[War]]`, not `[[War Blessing]]`, which is a feat).
- Link an entry whose db name has a suffix with `[[kind:Exact db name|Shown name]]`, e.g. hunter `[[trap:Snare Trap (Ex or Su)|Snare Trap]]` with `'trap': ('option', 'ranger-traps')`.
- A callable `LOOKUP` entry `(ref, name) -> Hit` can try several groups in order (rogue `find_talent`: Unchained
  talents first, then Core, each as "Name (Unchained)" then "Name"; druid `find_domain`: druid domains, then cleric).
- Give rows that would collide with another kind their own kind: druid companion archetypes are
  `'companion-archetype': ('archetype', 'companion')` and the companion's feats `'cfeat': ('feat', None)`, so they
  never look up `arch_cls` or duplicate the druid's own feat rows.
- The summon spells are in builder-ref under long names: rate them as "Summon Monster I" with
  `db=Summon Monster 1 (Summon Monster I)` (and the same for Summon Nature's Ally), so they link and don't repeat in the
  "also on the list" names. Use `ref=no` only for a name that really is missing, and say so in the chapter.
- Build Paths: leave `eitr=''` when EitR changes nothing (the page prints "No change" by itself). Any text there lists the
  path as changed in the EitR chapter.
- Spontaneous casters: metamagic lengthens casting time (Core Rulebook pg. 113; quoted in the arcanist text). Pearls of power
  recall prepared spells only; a runestone of power is the spontaneous version. Check archetype rows for wizard-only items.
- Print counts (archetypes, domains, variants) from the data, e.g. `len(ref.archetypes('cleric'))`, or check them against
  the json section counts before delivery; don't trust a count from a draft.
- `sample_choices=[(build key, label)]` adds rows to each sample build (warpriest: deity, blessings, focus weapon).
  Values may be strings, lists or nested dicts; `fmt_choice` formats them. Final scores come from `final_scores`
  or `final_abilities`.
- `chapter.samples(builds_json, tactics, subtitle=None)` takes one json path or a list of them; the tactics list must
  have one entry per build, or the build stops.
- `has_samples=False` for a tome with no Sample Builds chapter (fighter): the shared Standard assumptions and Gambit
  table then leave out their sample-build lines. Its own `hp` Ask Your GM item must not mention samples either.
- A row whose note links a name the resolver can't find (rage powers in a path, for example) stops the build: write
  those names as plain text.

## Markup in content

- `**bold**`, `*italic*`
- `[[Name]]` or `[[Name|label]]` links to a rated entry, else to its Archives of Nethys page
- `[[ch:key]]` -> "chapter N" (linked); `[[bp:Build Path name]]` -> "Build Path N" (linked)
- `{{rating:5}}` -> coloured "5 · Essential"; `{{label:eitr|faq|house|ask}}` -> the coloured label
- Never put `;` inside an option value: it splits the options. An option without `=` stops the build.
- Rows are raw text: write apostrophes as a plain `'`. A `\\'` inside an f-string prints a literal backslash, so the
  build now stops on any backslash in a row (Cleric v1.0 shipped 40 of them; fixed in v1.1).
- Prose that names the class package uses `dsl.PACKAGE_TOKEN`; the renderer fills it in after `build_guide.py` sets
  `Guide.package` (the Sources line read `classes\\` in guides built before this fix; every guide reissued in December 2026 has it).
- Row keys: `lvl=`, `db=` (exact builder-ref name), `eitr=N:note` or `eitr=X:note`, `ask=n`, `community=`, `ref=no`,
  `bonus=` (the `lvl=` is when a class bonus feat grants it, e.g. a combat style; prerequisite checks skip the row)
- `src=Book` replaces the source line of a row whose `db=` record belongs to another book. Use it for Chronicle of Legends
  capstones looked up on their class (`db=Paladin; src=Chronicle of Legends`); otherwise they show the class's book.

## Rules checks (guidegen/checks.py)

Run on every build, after the names resolve. Any failure stops the build with an ERROR line.

- **Point buy.** Each ability table with Str..Cha columns and "(N-point buy)" in its name must cost N. Each Build Path
  `Scores` line must cost `Guide.point_buy` unless it names another buy ("20-point"). Write a racial change as
  `Str 18 (16 + 2)` or `Cha 11 (13 – 2)`, or give the base array as `(8, 14, 14, 10, 18, 10 + 2)`; a plain number is the
  score before racial modifiers. The Build Paths chapter prints this convention above the path index.
- **Feat rows.** For a feat row, the earliest level a single-classed character meets its BAB, fighter level, caster level,
  skill ranks and prerequisite feats is worked out from builder-ref. A `lvl=` below it is an error; a missing `lvl=` is
  filled in (so the builder json never says 1 for a feat that needs 3); a `lvl=` on a feat the class can never take is an error.
  A prerequisite naming the guide's own class level ("kineticist level 6th", "gunslinger level 11th") counts too.
  Fighter levels: fighter, brawler, eldritch knight, esoteric knight (martial esoterica) and swashbuckler levels count (`FIGHTER_FOR_FEATS`).
  Samurai levels count from 3rd only for Weapon Specialization and the Greater weapon feats (weapon expertise, `FIGHTER_FOR_WEAPON`).
- **Build Path level tables.** Every feat named on a level line must have its prerequisites by then: BAB, fighter level,
  caster level, skill ranks, abilities (the Scores line plus one increase per 4 levels) and earlier feats on the path.
  A class-level prerequisite ("gunslinger 11") is checked against the path's levels in that class.
  Skipped: picks marked `(bonus ...)`, `(free ...)`, `(archetype ...)`, "bonus feat", "style" and flurry picks. A part
  marked `(T)`, `(hex)`, `(deed)`, `(talent)`, `(trick)`, `(power)` or `(feature)` names a class option, not a feat or
  spell, so neither check reads it ("Tongues (hex)", "Friend to Animals (feature)").
  A feat inside parentheses counts too ("Combat Reflexes (human: Weapon Focus)").
  Samurai weapon expertise: name the pick on a level line, "weapon expertise (katana)"; from then on samurai levels count as
  fighter levels for feats naming that weapon ("Weapon Specialization (katana)"). An archetype feature listed in
  `FIGHTER_BY_FEATURE` ("merciful combatant", the ironbound sword) makes them count for every feat from its level line.
- **Spells.** A spell from the guide's list named on a single-class level line must be castable at that level. "Nth-level
  arcane spells" and "caster level N" claims in multiclass and 20th-level text must match the class sequence
  (prestige advancement is read from the "+1 level" column of each prestige class table, and goes to an arcane class, else
  a divine one, else a psychic one).
- Name matching skips a name followed by another capitalised word ("Snare Trap" is not the spell Snare), so write
  class features in lower case or in full.

## Classes from other publishers

`builder-ref` holds only the official rules. For a class from another publisher, `build(ref)` starts with
`product = thirdparty.add(ref, '<name>')`, which merges `data/third-party/<name>.json` into the reference data in memory, and passes
`third_party=product` to `Guide`. The shared chapters then say what is third-party and Sources prints the copyright notice. The JSON is a
copy of the builder's `source/third-party/<name>.json` (the master): copy it here again when it changes. Example: `legendary_samurai`.

## Rendering checks

- Tight chapters: a chapter whose last page holds under a quarter page is laid out again with gaps halved, now inside
  KeepTogether groups too; the Ask Your GM list also drops its item titles to a compact heading when tight.
- Spell names: "Lesser X" / "Greater X" / "Mass X" on a level line are read as the reference's "X, Lesser" and so on.
- A Build Path is one block: if it won't fit the rest of the page it starts on the next, so its header, build table and level
  table stay together (paths are less dense than before; expect a few more pages). Ask Your GM items keep their title with their text.
- Generated titles use `chapters.article()` ("for an antipaladin", "for a cavalier").
- A titled table (`rated(..., title=)` or a table block with a title) keeps its title with the header and the first two body
  rows, however tall they are (`CondBreakForTable` in pdf.py, rows=3). That matches the rows `keep_ends` holds together at a
  table's top; with fewer, a title could still sit alone at a page foot.

- OFFICIAL FAQ tags: a class record's FAQ flag covers the whole class, so a class feature that lives in that record is
  tagged only if the FAQ chapter names it (`pdf.has_faq`).
- A chapter subtitle that is too long shrinks to fit the banner (down to 7.5 pt); past that the build prints a WARNING.
- The cover tagline shrinks from 13 pt (down to 9 pt) to keep a 36 pt margin each side (`draw_cover`).
- Sample build headings keep `room=2.2` so the name, class line and stat block never split across a page foot.
- Option lists: `talents.mark_lists` (rogue) tags each talent Core / Unchained / both from builder-ref, and sets
  `lvl=10` on advanced talents; reuse the pattern for any class with two versions.
- Page breaks (pdf.py): a table of 4+ body rows keeps its header with the first rows and its last 2 to 3 rows together
  (`keep_ends`). A short closing note right after a chapter's last table rides in that table as an unruled row
  (`add_foot`), so it can't spill alone. A Build Path's level table and everything after it stay on one page. A banner on
  a chapter that doesn't start a page has a `CondPageBreak`. Paragraphs never leave one line alone (no widows or orphans).
- Spill pass: `render()` records where each chapter ends (`ChapterEnd`). If a chapter's last page is under 26% full, the
  chapter is laid out again "tight" (smaller table padding, half the gaps). A few text-only spills can remain; check them by eye.
- The class table header follows `spd_from` in builder-ref ("0/1st/2nd" for wizards and clerics, "1st/2nd/3rd" for the
  bard, ranger, paladin and sorcerer).
- The Index lists entry, kind, rating and page, two entries per row. The reference file and lines for each entry are in the JSON only.
- Before delivery: run `check_pdf.py` (links, leaks) and look at every page.
- Deity lists, blessing powers and similar facts are parsed from the option text (see `classes/warpriest/blessings.py`
  `_split`); builder-ref has no deity records, so nothing about deities may come from memory.

## Rules the content follows

Rules text comes from the reference files, never from memory; anything not found is left out or marked unverified.
No RPGBOT text or ratings. Every guide has a labelled Elephant in the Room (THIRD-PARTY) chapter listing what depends on it.
Gambit rules are labelled HOUSE RULE. Older guide versions are archived, never overwritten.
