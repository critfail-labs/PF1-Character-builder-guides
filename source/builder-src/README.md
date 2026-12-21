# MF1 Character Builder v0.21 (44 classes): source

One offline HTML page that builds MathFinder 1st Edition characters, with ratings and build paths from the project's class, prestige and mythic guides. This folder makes that page. Three files go with this one:

- **CHANGELOG.md**: what each version added, newest first (file names, data fields, save-format changes).
- **RELEASE.md**: the release checklist (tests, PC copy, archive, Give to Friends, zip, GitHub edition).
- `tests/`: the release checks (see Tests below).

## What the builder covers

All 44 base classes the guides cover (the 40 class guides, counting the Unchained versions as their own classes). Classes with a class module (Bard, Brawler, Cleric, Druid, Fighter, Ranger, Rogue, Unchained Rogue, Sorcerer, Warpriest, Wizard) get their special choices and numbers; every other class uses the general class rules plus the class choices card (`66-class-choices.js`). The 119 prestige class guides add their classes as level options and their build paths as quick starts. Gestalt and Mythic are switches on the Start tab.

Around the build itself: saved characters in a folder the player picks, a character sheet with a breakdown behind every number, Level up, Quick build, Play mode, Compare, a one-page summary, search over everything, frustration notes, homebrew packs and theme files read from a folder, a Story tab with art and token, and exports to Roll20 (through the Roll20 Helper add-on) and to Forge / Foundry VTT.

### Labels (every one stays visible in the page and on the sheet)

- **ELEPHANT IN THE ROOM / THIRD-PARTY**: The Elephant in the Room feat-tax rules. Off by default (Start tab switch). While on, feats use EitR's own versions and prerequisites, removed feats are satisfied by the feat that took them over, and Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse come free. What depends on it: the feat list and browser, feat prerequisites and slots, the guides' EitR rating overlay (`eitr` in guide JSON), and the build paths that were written with it. Data: builder-ref `eitr.json` → `D.eitr` (build_data.py).
- **HOUSE RULE**: Gambit house rules (Start tab switch). Includes the trait rule R0008, feat buying, soul kinds and the Gambit item packs, and the rule warnings in `41-gambit-check.js`.
- **HOMEBREW**: anything from a homebrew pack.
- **VARIANT RULE** (gestalt) and **ASK YOUR GM** (open rulings, alternate racial traits, unchained archetypes, optional rules).
- **Plain mode** (Start tab, campaign settings) hides every guide rating, build path, pre-made build and piece of advice, for players who want the rules only.

## Build

The page is built from:

- `template.html`: page shell, CSS (one block of CSS variables per built-in theme) and the boot script.
- `data.json`: rules data from builder-ref plus the newest version of every guide JSON. Made by `build_data.py`. About 18 MB; **not kept** in project files or on the PC, so rebuild or recover it (below).
- `vendor/*.js`: third-party code, unchanged except for a wrapper (tiny-inflate 1.0.3, MIT). Joined first.
- `src/*.js`: the app, joined in file-name order by `assemble.py` (which also adds `"use strict"`). Only `.js` files are joined; don't leave stray copies such as `x.js.bak2.js` in `src/`.
- `homebrew.json`: the built-in homebrew packs (`{ packs: [...] }`), a block of its own.
- `pack_lib.py`: packing shared by `assemble.py` and `splice.py`.

Two ways to make a new page (from this folder; use `python3 -I`):

1. **Full build** when the rules data, a guide or `build_data.py` changed:

       python3 -I build_data.py <builder-ref folder> data.json <class guide folder> <prestige guide folder>
       python3 -I assemble.py "MathFinder 1e Character Builder v0.21 (44 classes).html"     # --plain: unpacked page for debugging

   `build_data.py` takes, in each subfolder of each guide folder, the file with the highest ` vX.Y.json` version, so the guide folders must hold one subfolder per guide (rebuild symlinked folders if the guides sit flat, as in `Guide Data/`). Mini guides that aren't class guides (for example the Warpriest Racial Traits guide in `class-guides/output/`) must be left out of the folder you pass. The guide PDFs on the PC must be the same versions the data was built from, or the "guide p.N" links land on the wrong page.

2. **Code-only build** when only `src/`, `template.html` or `homebrew.json` changed:

       python3 -I splice.py "<previous page>.html" . "<new page>.html"

   It swaps in the new app code, template head and end, and built-in packs, and keeps the old page's packed data, byte for byte. It refuses pages older than v0.19 (different packing); for those, recover `data.json` first (`tools/recover_data_json_v018.py`, in project files `character-builder/v0.18-slim/`) and use `assemble.py`.

Check after either build: splicing the source into its own page must give a byte-identical file, and the page should be about 7.5 MB. The version is `BUILDER_VERSION` in `src/00-core.js` plus the two strings in `template.html` (the `<title>` and the header `<h1>`); change all three together.

### How the page stays fast

- Packed text is stored as **b7**: compressed bytes written 7 bits per character (`pack_lib.py`, decoder `unpackText()` in template.html), about 14% smaller than base64. The three values a `<script>` block can't hold raw (NUL, CR, `<`) become one two-byte character that also carries the next 7 bits.
- Core rules data, the built-in homebrew packs and the app code are gzip + b7 in `<script id="data">`, `<script id="homebrew">` and `<script id="app">`. A boot script at the end of template.html unpacks all three with DecompressionStream, then starts the app.
- Guide details (ratings, builds, build paths) are packed several guides to a block of about 256 KB (raw DEFLATE + b7, `<script id="pack-N">`, a JSON array). Only a small index (name, builds list, build path list) loads at start; `fullGuide(g)` unpacks its block (`g.z`, place `g.zi`) the first time that guide is opened.
- Long text fields (archetype text by class, class text, class options, item text, racial trait and trait text) are packed the same way, small groups sharing a block. `installLazy()` puts getters on them, so they unpack on first read. `unpackBlock()` keeps each unpacked block, so blocks shared by several guides or groups unpack once.
- splice.py only works on pages with this packing (v0.19 on); for an older page, recover data.json from it and run assemble.py.
- Long option lists go into `#lists` once (`datalist()`), not into each view.

### What build_data reads

`build_data.py` finds the guides itself: in each subfolder of each guide folder it takes the file with the highest ` vX.Y.json` version. The guide's kind comes from its classes in builder-ref: base class guides link into `Class Guides/`, prestige guides into `Prestige Guides/`, mythic guides into `Mythic Guides/` (folder names match Character Builder on the PC). For each class it reads, from the rules data:

- casting: ability from the class text, spell list (Unchained names map to the base list), spontaneous if the table has "spells known", caster level offset from the first spells-per-day level. A class it cannot read gets a warning, not a failure;
- weapon and armor proficiency (`prof`: simple, martial, named weapons, armor and shields), from the class's "Weapon and Armor Proficiency" paragraph;
- levels that count as another class for feat prerequisites (`counts_as`: Brawler martial training, Hunter nature training, Magus fighter training, Samurai, Eldritch Knight...), with the feature an archetype can replace;
- prestige classes: which levels add a level of existing casting;
- extra table columns (Brawler unarmed damage, Warpriest sacred weapon damage) and their Small/Large tables;
- class option lists (rogue talents, schools, bloodlines, blessings, domains, combat styles, weapon groups...).

The guide JSON is the source of every rating. Guide links open `<guide folder>/<guide file>.pdf` next to the page, so the PDFs in Character Builder must be the same versions the data was built from. Ratings keep `rating`, `note`, `page`, `min_level` and the Elephant in the Room (`eitr`) overlay.

## Where things are kept in the browser

Character saves are files in the player's characters folder; nothing about a character is kept only in the browser except the last open character. Per browser: folder handles in IndexedDB (`dir` characters folder, `archDir` Roll20 backup folder, `hbDir` homebrew folder) and settings in localStorage under `pf1-builder-*` (themes, theme CSS, homebrew cache, pack-maker draft, frustration notes) and `PREFS` (theme, Roll20 sheet, Playing as, plain mode). Ids stay lower-case `pf1` in every edition, including the MathFinder one, so saves and settings carry over.

## Source files

| File | What it holds |
|---|---|
| 00-core.js | helpers, `withCaster` (show a second caster's spells through the same views), unpacking (`unpackBlock`, `installLazy`, `fullGuide`), guide links (`guidePdf`, `gLink`), data indexes, guide ratings (`useClass`, `addRatings`: with gestalt the second guide's ratings are merged, higher wins; `RLIST`; `sq`: the rating stars), Elephant in the Room overlay (`RAT_E`, `EITR`) |
| 10-model.js | the character object (`blank`, `blankFor`), save and load |
| 12-classes.js | gestalt sides (`gestaltOn`, `SIDES`, `clsAt(l, side)`, `classesAt`, `sideClasses`, `hdAt`, `skpAt`), multiclass levels, casting classes and caster levels (`casterInfos`, one per gestalt side; `casterInfo` is the first), `genericRules` for classes with no module (with `CLASS_FEAT_PICKS`), class hooks across held classes (`hookAll`), shared parsing helpers (`namesIn`, `choiceText`, `powersIn`, weapon groups), proficiencies (`profList`, `profFeatHeld`, `proficientWith`), prestige requirement check |
| 15-race-rules.js | race builder rules read from the ARG text |
| 16-race-feats.js | feats granted by racial traits (`RACE_FEATS`, `RACE_FEATS_NONE`): fixed rows and limited slots |
| 20-effects.js | the effect mini-language (`target type +N`) and effects derived from rules text |
| 25-ratings.js | build focus (`focusPath`, `focusInfo`: names a guide build path mentions, `ROLE_TAGS`: path roles to spell role tags) and the one list order every list uses (`rankInfo`, `rankCmp`, `fitTag`, `starLabel`, `rankKey`) |
| 30-calc.js | every derived number, with breakdowns; feat slots (incl. archetype bonus feats) and feat prerequisite check (`checkFeat`, `classReq` with `counts_as`) |
| 40-open-items.js | Rulings tab items |
| 41-gambit-check.js | Gambit house-rule warnings: choices that break an adopted rule show as CHECK items naming the rule |
| 50-templates.js | loading guide sample builds (`fromGuideBuild`), quick start from guide build paths, including prestige guides' paths (`fromBuildPath`, `pathFeats`, `fillWeaponChoice`), gear effect guesses, class switching |
| 55-homebrew.js | homebrew items |
| 56-homebrew-packs.js | homebrew pack format (`pf1-homebrew/1`, described at the top), loading order, the homebrew folder, `HB_TYPES`/`HB_DEST` |
| 60-class-rules.js | `CLASS_RULES` hook list (top comment), Bard and Druid |
| 62-rogue-arcane.js | Rogue and Unchained Rogue, Wizard, Arcane Trickster |
| 63-martial.js | Fighter (weapon and armor training, advanced training), Brawler (martial flexibility, maneuver training, unarmed strike and flurry), Ranger (combat style, favored enemies and terrains, hunter's bond) |
| 64-divine-arcane.js | Cleric (domains, channel energy), Warpriest (blessings, sacred weapon and armor, fervor), Sorcerer (bloodlines, wildblooded) |
| 65-ui-kit.js | type-to-search picker with live preview, shared picker configs (`PICK`), `datalist()`: long option lists kept outside the view and rebuilt only when their contents change |
| 66-class-choices.js | class choices for every class held (`CLASS_CHOICES`: table feature, what it picks from), Class tab card, to-dos, checks and versatile performance substitutions (`vpApply`), added to every class by `hookAll` (`CHOICE_HOOKS`) |
| 67-eidolon.js | summoner eidolon evolutions (pool, max attacks, costs), medium spirit and taboo rows |
| 67-item-maker.js | item maker on the Gear tab: magic weapons, armor and shields (`armsQuote`, `MATERIALS`) and potions, scrolls and wands (`consumableQuote`, `potionProblems`, `minCasterLevel`) |
| 68-steps.js | guided steps: per-tab to-do lists (`STEP_TODO`, class hook `todo`), "How to decide" advice (`STEP_ADVICE`: the followed build path's plan, then the guide's top-rated options with Use buttons), the step card, tab badges and the Start overview |
| 69-misc-bonuses.js | miscellaneous bonuses card and the effect each row adds (`bonusEffect`) |
| 70-views.js | tabs: Start (class buttons, guide builds and build paths with a filter, prestige paths that start from the class, other guides, Elephant in the Room card), Abilities, Class, Skills, Feats, Spells, Gear, Rulings; `statBox` for class modules' sheet boxes |
| 71-feat-custom.js | custom feats (`C.featDesc`), where a bonus slot came from, bought feats (Gambit) |
| 71-feat-eitr.js | feats under The Elephant in the Room (THIRD-PARTY; `D.eitr`, `findFeat`, free combat options) |
| 71-feat-moves.js | drag a feat by its name or handle, Alt+↑/↓, clear a slot |
| 71-tab-clear.js | "Clear this tab" (`TAB_CLEAR`: which fields each tab owns) |
| 72-race-view.js | Race tab |
| 73-traits.js | Traits tab: trait rules, chosen traits, trait browser, skill effects |
| 74-homebrew-maker.js | homebrew pack maker form (draft in localStorage, Try it now, Save pack file, Edit a pack file) |
| 74-homebrew-view.js | Homebrew tab and "Playing as" |
| 74-story.js | Story tab: backstory, character art, token maker |
| 75-companion-archetypes.js | companion archetypes (`D.comp_archetypes`, `C.comp.arch`; `COMP_ARCH_RULES` says what each one changes), the archetype picker, ratings with the Druid guide as fallback |
| 75-druid-view.js | Companion tab (druid nature bond, ranger hunter's bond, cleric animal domain), animal companion, wild shape, `companionIn` |
| 76-breakdowns.js | every number's breakdown (`bdHtml(key)`, key list at the top), shared by the hover tip (`tipShow`) and the click-to-pin panel |
| 77-cohort.js | Leadership: score, cohort level limit and followers (`D.leadership`), modifiers (`C.lead`, or `C.cohort.lead` on a cohort), Make the cohort (saves the leader, Quick build, link in `C.cohort`), Update from the leader's save, More > Leadership cohort |
| 78-sheet.js | the character sheet in the Vessa layout (pages 1 to 4), the Sheet toggle (`setSheet`), drawing while open (`drawSheet`), change flashes |
| 80-theme.js | themes: built-in list, theme files (pf1-theme/1), the header menu, the theme panel, the T key, kept in PREFS |
| 81-theme-maker.js | theme maker: live preview, quick start from three colours, readability check, save / theme file |
| 83-sources.js | the "Source:" line every export puts on feats, class features, choices, archetypes, racial traits, traits, spells, gear, homebrew and mythic picks (`featSource`, `exportFeats`, `spellSource`, `gearSource`...); one place for the wording |
| 85-saves.js | saved characters: characters folder, Save, Open panel, opening bar, drag and drop |
| 86-roll20-common.js | Roll20 export: shared helpers (also used by the Foundry export) |
| 86-roll20-community.js | Roll20 Community sheet (Hero Lab import text, `r20CommunityDoc`) |
| 86-roll20-official.js | Roll20 Roll20's official sheet (VTTES schema 3 file, `r20OfficialDoc`) |
| 87-roll20-ui.js | Roll20 panel, file writing, base export |
| 88-roll20-send.js | send straight to a Roll20 sheet through the Roll20 Helper, backup first |
| 89-homebrew-start.js | homebrew packs at start-up (after 85-saves.js, which owns the folder handles) |
| 90-events.js | clicks, edits, keyboard ("/" jumps to the filter, "[" and "]" go to the previous and next step, S opens and closes the sheet), import and export, start-up |
| 91-frustrations.js | frustration notes, export, "Players' notes" view |
| 92-level-up.js | Level up panel (L) |
| 93-quick-build.js | Quick build (Q) |
| 94-play.js | Build/Play mode, trackers, dice roller (P) |
| 95-compare.js | compare two characters (C) |
| 96-one-page.js | one-page table summary (O) |
| 97-search.js | search everything (Ctrl+K) |
| 98-foundry.js | Forge / Foundry VTT export (MF1 system 11.x actor file, `foundryActorDoc`, `foundryExport`) |
| 99-mythic.js | Mythic switch and Mythic tab (`C.mythic`, `R.mythic`) |
| zz-boot.js | start-up; sorts last so every module is defined before the first render |

## Gestalt (v0.8)

Gestalt is the variant rule from the d20 System Reference Document (Unearthed Arcana); it is not in an official book, so the page marks it VARIANT RULE and lists it under ASK YOUR GM. Turn it on on the Start tab and pick the second class.

- Model: `C.gestalt`, `C.cls2` and `C.classLevels2` (side 2, one class per level). Side 1 is `C.cls` and `C.classLevels`, as before. `gestaltOn()` is true only when a second class is chosen.
- Numbers: each side adds up its own BAB and base saves (`sideClasses`), then the better side counts for each (`baseAt` keeps both in `sides` for breakdowns). Each level uses the larger Hit Die (`hdAt`) and the higher skill points (`skpAt`). Features, class skills, proficiencies and class hooks cover both sides (`heldClasses`, `classesAt`); a class's level counts each character level once.
- Spells: one caster per side with a casting class (`casterInfos`), each with its own spells per day, caster level, DCs, domain or school slot and spells. `R.casterCalc` holds both; the first is also copied onto `R`. Side 2 keeps its spells in `spells2`, `prepared2` and `extraKnown2` (`storeKeys`). The Spells tab and the Sheet draw each caster through `withCaster`. A prestige class on a side with no caster of its own adds to the other side's caster.
- Checks (Rulings tab): the same class on both sides, two prestige classes at one level, and class-combining prestige classes.
- Loading a sample build or quick-starting a build path keeps the second side (`keepGestalt`); switching the first class keeps the second side's class choices (`CLASS_PICKS`).
- Ratings: the second class's guide is merged into the rating lookups (`addRatings`); where both rate an option the higher rating counts, and its link opens its own guide.

## Ratings and build focus (v0.8)

Every list (feat browser, feat, spell, trait and archetype pickers, guide spell ratings, How to decide advice) uses one order (`rankInfo`): options the build focus names first (marked BUILD), then the guide's 5, 4 and 3-star options, then 2 and 1-star, then unrated. Spells whose guide role tags (`tags` on spell ratings, kept by `build_data.py` since v0.8) fit the path's tags rank first among equal stars (marked role). The build focus is the build path the character was quick-started from, or one picked on the Start tab (`C.focus`). The guides rate options for the class as a whole, so the build-specific part comes from what the path names and its roles.

## Adding a class

1. Put the class guide JSON in its own subfolder of the guides output folder and rebuild `data.json`. The class appears with its ratings, sample builds, build paths and spellcasting; `genericRules` covers BAB, saves, skills, spells and the class table.
2. For class features that change numbers or need choices, add `CLASS_RULES.<Class>` in a `6x-*.js` file with only the hooks it needs (the list is at the top of `60-class-rules.js`). Hooks run for every class the character holds, with that class's level. `fromPath` reads the class's choices from a guide build path; `template` from a full sample build; `todo` lists the class's choices still open, for the guided steps.

A newer guide version needs only the data rebuild and `assemble.py`.


## Guides without a rebuild

Import JSON accepts a class guide JSON. Its sample builds appear on the Start tab and stay in that browser.

## Adding homebrew

- **For players and GMs:** a homebrew pack file, made with the pack maker at the bottom of the Homebrew tab or by hand (`HOW TO MAKE A HOMEBREW PACK.txt` in the homebrew folder; format at the top of `56-homebrew-packs.js`). Put it in the homebrew folder and the builder reads it at start-up. No new builder needed. Theme files (`pf1-theme/1`, `HOW TO MAKE A THEME.txt`) load from the same folder.
- **Built into the page:** edit `homebrew.json` (or regenerate the Gambit packs with `homebrew-folder/tools/make_packs.py` and `new_items.py`, which read the Gambit house rules PDF text), then `splice.py`. Rules text goes in verbatim. Items use the item engine in `55-homebrew.js` (styles, level choices, trackers, small formulas; see its top comment).

## Keeping it stable

These are the rules that let the builder grow version after version without breaking:

- **Data first.** Anything that can be read from the rules text or the guide JSON is read by `build_data.py` (casting, proficiencies, counts-as levels, options). Class modules hold only what cannot be read: choices and special math. A new class should never need a new module just to load.
- **Hooks, not special cases.** Class-specific code goes in `CLASS_RULES.<Class>` hooks (list in `60-class-rules.js`). Shared code never tests a class name, except Rogue / Unchained Rogue in `classReq`.
- **Warnings, not crashes.** When `build_data.py` cannot read something it prints a warning and leaves the field out; the page treats a missing field as "unknown" and shows a check item instead of failing.
- **Old saves always open.** Every load goes through `fromSaved()` (10-model.js), which builds on `blank()`, so a new field needs only a default in `blank()`. A renamed or reshaped field gets an entry in `MIGRATIONS` and a `rev` bump. Never change a save's meaning without one.
- **One feature, one file.** New features go in a new numbered `src/` file with a top comment that explains the feature and its data; shared files get only small hooks. The file number sets the load order, and `zz-boot.js` runs last.
- **Rules text is verbatim and sourced.** It comes from builder-ref, the guide JSON or the house-rules PDF, never from memory. What the builder can't decide becomes an ASK YOUR GM item on the Rulings tab with the rule text and its Archives of Nethys link.
- **No personal names** in source, comments, built-in packs or test data. Credits say Critical Fail Labs.
- **Guide JSON shape.** The builder relies on the guide fields named in `slim()` (`KEEP_RATING`, `BUILD_INDEX`, `PATH_INDEX`) plus `ratings`, `builds`, `build_paths`, `ask_your_gm`, `eitr`. Renaming one would need a builder change; adding new fields is safe.
- **Vendor code stays untouched.** Update it only by replacing the whole file with a newer release.
- **Speed is a feature.** Keep start-up near 0.4 s and a tab redraw under about 75 ms: pack big text lazily (`LAZY` in assemble.py), keep long option lists in `#lists` (`datalist()`), and filter lists without re-rendering the tab.

Changes that would put stability at risk, and should be planned rather than patched in: per-build ratings inside the guides (a guide field, so a builder change too), a visual redesign that rewrites the views at the same time as rules work, renaming guide JSON fields, and per-class hacks in shared files.

### Working in parallel

Several features are often built at the same time. What has worked:

- Each side feature is built as a **patch against the last released version**, in its own project-files folder (`character-builder/v0.NN-<feature>/`) with a `NOTE.md` (what changed, README text, test command, open issues), the changed or new files, and a `.diff`. One thread owns the version's work copy (`character-builder/v0.NN-work/`) and merges the patches into it.
- Tell the merging thread before moving or splitting the big shared files (`30-calc.js`, `70-views.js`, `60-class-rules.js`, `90-events.js`).
- New features prefer new files over edits to shared ones, so merges rarely clash.
- The merging thread runs every test on the merged page, not only the patch's own test.

## Tests

Every suite runs in headless Chrome with Playwright: `node tests/<suite>.js "<page.html>" [screenshot dir]`. Set `PW` to Playwright's folder if it isn't at the path at the top of the script; Chrome is expected at `/usr/bin/google-chrome`. `tests/probe.js <page> <script.js>` runs one script in the page and prints the result. Suites exit 1 on a failure.

| Suite | Checks |
|---|---|
| `run.js` (`--quick` for fewer levels) | load time and errors; every class blank at levels 1, 4, 12, 20, as gestalt and multiclass pairs, every tab with the sheet open; full sample builds vs the guides' numbers; every build path by quick start, with feats flagged |
| `roll20.js` | both Roll20 files for 112 characters, against the importer and the official sheet's own formulas |
| `foundry.js` | the Foundry actor file for 117 characters (gestalt, mythic, homebrew included) |
| `homebrew.js`, `homebrew-packs.js`, `homebrew-maker.js` | homebrew items, packs and the homebrew folder, the pack maker |
| `themes.js` | built-in themes, theme files, theme maker, readability |
| `story.js` | Story tab, art, token, sheet page 5 |
| `traits.js`, `race-feats.js` | Traits tab and trait effects; racial traits that grant feats |
| `sources.js` | every exported row in all three export files starts with a readable Source line (51 characters: hand-filled Cavalier, multiclass, gestalt, mythic, Gambit homebrew, caster guide builds, every class at 12); `--show` prints the labels |
| `companion-cohort.js` | companion archetypes on the stat block (Warcat of Rull, requirements, clashes, advancement swaps), the picker, Leadership score and cohort limit, Make the cohort |
| `feat-moves.js`, `feat-extras.js`, `feat-eitr.js`, `tab-clear.js` | Feats tab moves, custom and bought feats, Elephant in the Room feats, Clear this tab |

The Roll20 Helper has its own tests next to it (project files `roll20-helper/<version>/tests/`, `send.js <helper folder> <page>` loads the extension in Chrome against a mock Roll20 game).

**Numbers to compare between versions** (run.js): 0 page errors; every tab renders for every class; the full sample builds match their guides except Brannoc at 20th level (CMB 31 vs 30: the pale green ioun stone's competence bonus counts on CMB by RAW); clean build paths 518 of 656 in v0.19 (477 from v0.10 to v0.18; the v0.19 prerequisite fixes raised it). The flagged paths left are mostly the guides' own errors, listed in project files `character-builder/notes/prereq-misreads/v0.19/`. A change in any of these numbers is either a fix to note in CHANGELOG.md or a bug.

The MathFinder (OGL) edition fails `race-feats.js` on one scrubbed trait id; that is a test-data name, not a builder fault.
