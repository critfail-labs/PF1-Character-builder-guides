# MF1 Character Builder v0.12 (44 classes): source

Classes: all 44 base classes the guides cover (the 40 class guides, counting the Unchained versions as their own classes). Classes with a class module (Bard, Brawler, Cleric, Druid, Fighter, Ranger, Rogue, Unchained Rogue, Sorcerer, Warpriest, Wizard) get their special choices and numbers; every other class uses the general class rules (ratings, builds, build paths, spells, the class table, proficiencies). The 119 prestige class guides add their classes as level options and their build paths as quick starts. The mythic guides are links only: the builder has no mythic tiers yet.

New in v0.12:
- **Themes**: Tavern (default), Night, Arcane, Parchment and Classic, picked in the header or cycled with T (`80-theme.js`; every colour is a CSS variable per theme in template.html; backgrounds are gradients, so the page stays offline). The character sheet keeps its paper look in every theme.
- **Welcome panel** in place of the opening bar: Enter keeps going, N starts a new character, O opens a saved one.
- **Item maker**: weapon special abilities are filtered to what fits the base weapon (`WEAPON_FIT`, from each ability's "can only be placed on" line), every price band is listed with band buttons, and abilities sold in grades (Fortification, Spell Resistance) list each grade with its price (`qualityEntries`).
- **Homebrew** items can require a campaign setting (`"requires": "gambit"`): the Midnight Gun shows only with the Gambit house rules on.

New in v0.11:
- **Saved characters**: Save writes each character as its own JSON file. In Chrome and Edge the page links to one characters folder (File System Access API; the folder handle is kept in IndexedDB) and Open lists every character in it; other browsers download the file and use a file picker. A friend's file opens with Open > Open a file or by dropping it on the page. Ctrl+S saves, Ctrl+O opens (`85-saves.js`).
- **Opening the page** with a character from last time shows a bar: Keep going, Start blank or Open a saved character. The last character stays loaded under it.
- **Item maker** on the Gear tab (`67-item-maker.js`): weapons, armor and shields (base item, masterwork, enhancement, special abilities from the item data, special materials from CRB p.154) and potions, scrolls and wands (class list, spell, caster level; potions flag spells they can't hold). Made items keep their recipe (`g.made`), reopen in the maker, and crafting pays the base item, masterwork, material and costly components in full.
- **Gear**: the list is split into Weapons, Armor and shields, and Other items; graded items get a grade menu with every grade.
- **Race builder**: racial traits in one collapsible section per category, with one search box over all of them.
- **Archetypes**: one section per class the character has, each with its own search.
- **Miscellaneous bonuses** (Skills and Gear tabs, `69-misc-bonuses.js`): name, amount, what it applies to, bonus type and description. Breakdowns show "Misc: name" with the description; gear rows link to Archives of Nethys and feat and trait rows open their rule (`bdSrcHtml`).

New in v0.10:
- **Every class gets its choices**, multiclass included: classes without a module pick ninja tricks, ki powers, rage powers, hexes, disciplines, talents, orders, mysteries and so on at the class level that grants them (`66-class-choices.js`, lists from builder-ref class-options in `D.class_opts`). Teamwork feats get feat slots.
- **Multiclass casters**: each casting class keeps its own spells (two at most; prestige levels add to the first).
- **Archetypes**: unchained classes use the original class's archetypes (ASK YOUR GM item); the 17 archetype names shared by two classes resolve to the character's class (`ARCH.get`).
- **Gear**: items sold in grades are listed by grade with their price and effect (Belt of Mighty Constitution +4); each item shows what it does (text packed per group) and its sell value (half of market).
- **Race**: standard races list their alternate racial traits (ASK YOUR GM); taking one swaps out the traits it replaces (`stdReplaced`) and applies its effect.

New in v0.9: the **character sheet** is a recreation of the Vessa Thrennic level-12 sheet layout (four pages), opened and closed with the **Sheet** toggle in the top-right corner (or the S key). It replaces the Sheet tab and the v0.8 live sheet. It fills in live as choices are made, and every number shows its breakdown (each bonus, its type and its source) on hover or keyboard focus; click pins it in the side panel. Print sheet prints the four pages.

New in v0.8: **gestalt** (two classes at every level), a **live sheet** beside every tab, and **star ratings in list order** that follow the character's build path.

The page is one offline HTML file built from these parts:

- `template.html`: page shell and CSS.
- `data.json`: rules data from builder-ref plus the newest version of every guide JSON. Made by `build_data.py`.
- `vendor/*.js`: third-party code, unchanged except for a wrapper (tiny-inflate 1.0.3, MIT: unpacks the packed blocks). Joined first.
- `src/*.js`: the app, joined in file-name order by `assemble.py` (which also adds `"use strict"`).
- `homebrew.json`: table homebrew items, injected into the page as its own block. Each item is labelled HOMEBREW.

Build (from this folder):

    python3 -I build_data.py <builder-ref folder> data.json <guide folder> [<guide folder> ...]
    python3 -I assemble.py "MathFinder 1e Character Builder v0.12 (44 classes).html"     # add --plain for an unpacked page (debugging)

For v0.7 and v0.8 the guide folders were `class-guides/output` and `class-guides/prestige/output`.

### How the page stays fast

- Core rules data is gzip + base64 in `<script id="data">`. A boot script at the end of template.html unpacks it with DecompressionStream, then starts the app (kept in `<script id="app">`).
- Each guide's full text (ratings, builds, build paths) is packed separately (raw DEFLATE + base64, `<script id="pack-N">`). Only a small index (name, builds list, build path list) loads at start; `fullGuide(g)` unpacks the rest the first time that guide is opened.
- Long text fields (archetype text by class, class text) are packed the same way. `installLazy()` puts getters on them, so they unpack on first read.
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

## Source files

| File | What it holds |
|---|---|
| 00-core.js | helpers, `withCaster` (show a second caster's spells through the same views), unpacking (`unpackBlock`, `installLazy`, `fullGuide`), guide links (`guidePdf`, `gLink`), data indexes, guide ratings (`useClass`, `addRatings`: with gestalt the second guide's ratings are merged, higher wins; `RLIST`; `sq`: the rating stars), Elephant in the Room overlay (`RAT_E`, `EITR`) |
| 10-model.js | the character object (`blank`, `blankFor`), save and load |
| 12-classes.js | gestalt sides (`gestaltOn`, `SIDES`, `clsAt(l, side)`, `classesAt`, `sideClasses`, `hdAt`, `skpAt`), multiclass levels, casting classes and caster levels (`casterInfos`, one per gestalt side; `casterInfo` is the first), `genericRules` for classes with no module, class hooks across held classes (`hookAll`), shared parsing helpers (`namesIn`, `choiceText`, `powersIn`, weapon groups), proficiencies (`profList`, `profFeatHeld`, `proficientWith`), prestige requirement check |
| 15-race-rules.js | race builder rules read from the ARG text |
| 25-ratings.js | build focus (`focusPath`, `focusInfo`: names a guide build path mentions, `ROLE_TAGS`: path roles to spell role tags) and the one list order every list uses (`rankInfo`, `rankCmp`, `fitTag`, `starLabel`, `rankKey`) |
| 20-effects.js | the effect mini-language (`target type +N`) and effects derived from rules text |
| 30-calc.js | every derived number, with breakdowns; feat slots (incl. archetype bonus feats) and feat prerequisite check (`checkFeat`, `classReq` with `counts_as`) |
| 40-open-items.js | Rulings tab items |
| 50-templates.js | loading guide sample builds (`fromGuideBuild`), quick start from guide build paths, including prestige guides' paths (`fromBuildPath`, `pathFeats`, `fillWeaponChoice`), gear effect guesses, class switching |
| 55-homebrew.js | homebrew items |
| 60-class-rules.js | `CLASS_RULES` hook list (top comment), Bard and Druid |
| 62-rogue-arcane.js | Rogue and Unchained Rogue, Wizard, Arcane Trickster |
| 63-martial.js | Fighter (weapon and armor training, advanced training), Brawler (martial flexibility, maneuver training, unarmed strike and flurry), Ranger (combat style, favored enemies and terrains, hunter's bond) |
| 64-divine-arcane.js | Cleric (domains, channel energy), Warpriest (blessings, sacred weapon and armor, fervor), Sorcerer (bloodlines, wildblooded) |
| 66-class-choices.js | class choices for classes without a module (`CLASS_CHOICES`: table feature, option list), Class tab card, to-dos and checks |
| 65-ui-kit.js | type-to-search picker with live preview, shared picker configs (`PICK`), `datalist()`: long option lists kept outside the view and rebuilt only when their contents change |
| 67-item-maker.js | item maker on the Gear tab: magic weapons, armor and shields (`armsQuote`, `MATERIALS`) and potions, scrolls and wands (`consumableQuote`, `potionProblems`, `minCasterLevel`) |
| 69-misc-bonuses.js | miscellaneous bonuses card and the effect each row adds (`bonusEffect`) |
| 68-steps.js | guided steps: per-tab to-do lists (`STEP_TODO`, class hook `todo`), "How to decide" advice (`STEP_ADVICE`: the followed build path's plan, then the guide's top-rated options with Use buttons), the step card, tab badges and the Start overview |
| 70-views.js | tabs: Start (class buttons, guide builds and build paths with a filter, prestige paths that start from the class, other guides, Elephant in the Room card), Abilities, Class, Skills, Feats, Spells, Gear, Rulings; `statBox` for class modules' sheet boxes |
| 72-race-view.js | Race tab |
| 76-breakdowns.js | every number's breakdown (`bdHtml(key)`, key list at the top), shared by the hover tip (`tipShow`) and the click-to-pin panel |
| 78-sheet.js | the character sheet in the Vessa layout (pages 1 to 4), the Sheet toggle (`setSheet`), drawing while open (`drawSheet`), change flashes |
| 75-druid-view.js | Companion tab (druid nature bond, ranger hunter's bond, cleric animal domain), animal companion, wild shape, `companionIn` |
| 80-theme.js | themes: the header menu, the T key, kept in PREFS |
| 85-saves.js | saved characters: characters folder, Save, Open panel, opening bar, drag and drop |
| 90-events.js | clicks, edits, keyboard ("/" jumps to the filter, "[" and "]" go to the previous and next step, S opens and closes the sheet), import and export, start-up |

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

Add an object to `items` in `homebrew.json`: `id`, `n`, the verbatim `text`, and optional `features` (by level), `styles`, `attacks`, `effects` and `rulings`. Rebuild with `assemble.py`; no data rebuild is needed.

## Keeping it stable

These are the rules that let the builder grow version after version without breaking:

- **Data first.** Anything that can be read from the rules text or the guide JSON is read by `build_data.py` (casting, proficiencies, counts-as levels, options). Class modules hold only what cannot be read: choices and special math. A new class should never need a new module just to load.
- **Hooks, not special cases.** Class-specific code goes in `CLASS_RULES.<Class>` hooks (list in `60-class-rules.js`). Shared code never tests a class name, except Rogue / Unchained Rogue in `classReq`.
- **Warnings, not crashes.** When `build_data.py` cannot read something it prints a warning and leaves the field out; the page treats a missing field as "unknown" and shows a check item instead of failing.
- **Guide JSON shape.** The builder relies on the guide fields named in `slim()` (`KEEP_RATING`, `BUILD_INDEX`, `PATH_INDEX`) plus `ratings`, `builds`, `build_paths`, `ask_your_gm`, `eitr`. Renaming one of those in the guides would need a builder change; adding new fields is safe.
- **Vendor code stays untouched.** Update it only by replacing the whole file with a newer release.
- **Run the tests before every release** (below). The numbers to compare are the full-build matches and the count of clean build paths.

Changes that would put stability at risk, and should be planned rather than patched in: per-build ratings inside the guides (a guide field, so a builder change too), mythic tiers (a second progression on top of class levels), a visual redesign that rewrites the views at the same time as rules work, renaming guide JSON fields, and per-class hacks in shared files.

## Tests

`tests/run.js` runs every check below in headless Chrome: `node tests/run.js "<page.html>"` (add `--quick` for fewer levels). It needs Node with Playwright and a Chrome; the paths at the top of the script are for the build machine. `tests/probe.js <page.html> <script.js>` runs one script in the page and prints its result.

The checks for this version (headless Chrome): page load time and errors; every full sample build compared with its guide's summary numbers; every build path loaded by quick start, with its feat prerequisite problems listed; every class built blank at levels 1, 4, 12 and 20 with every tab rendered.

Results for v0.8: page loads in about 0.3 s with no errors; every class renders every tab at levels 1, 4, 12 and 20, and as gestalt with Wizard, Fighter, Cleric and Unchained Rogue at 1, 12 and 20; the full sample builds give the same results as v0.7 (HP guides that keep the half point are counted as matches, as the Sheet explains); 476 of 656 build paths load with no feat flagged (the same as v0.7). Switching tabs takes 2 to 15 ms.

Results for v0.7: page loads in about 0.25 to 0.3 s with no errors; every class renders every tab at levels 1, 4, 12 and 20; all 18 full sample builds match their guides except Brannoc at 20th level, CMB 31 vs the guide's 30 (the pale green ioun stone's competence bonus counts on CMB by RAW); 475 of 656 build paths load with no feat flagged. Most of the rest are the guide's own order (Weapon Specialization before enough fighter levels, Power Attack before BAB +1), an archetype that replaces the feature the path relies on, or eidolon and companion feats listed in the path as the character's own.
