# MF1 Character Builder v0.63 (50 classes): source

One offline HTML page that builds MathFinder 1st Edition characters, with ratings and build paths from the project's class, prestige and mythic guides. This folder makes that page. Three files go with this one:

- **CHANGELOG.md**: what each version added, newest first (file names, data fields, save-format changes).
- **RELEASE.md**: the release checklist (tests, PC copy, archive, Give to Friends, zip; GitHub only when the owner asks).
- `tests/`: the release checks (see Tests below).

## What the builder covers

45 base classes, all covered by the 41 class guides, and the 5 NPC classes (the Unchained versions count as their own classes; the Legendary Samurai is third-party). Classes with a class module (Bard, Brawler, Cleric, Druid, Fighter, Ranger, Rogue, Unchained Rogue, Sorcerer, Warpriest, Wizard) get their special choices and numbers; every other class uses the general class rules plus the class choices card (`66-class-choices.js`). The 119 prestige class guides add their classes as level options and their build paths as quick starts. Gestalt and Mythic are on the Start tab under Variant and optional rules.

Around the build itself: saved characters in a folder the player picks, a character sheet with a breakdown behind every number, Level up, Quick build, Play mode, Compare, a one-page summary, search over everything, frustration notes, homebrew packs and theme files read from a folder, a Story tab with art and token, and exports to Roll20 (through the Roll20 Helper add-on) and to Forge / Foundry VTT.

### Labels (every one stays visible in the page and on the sheet)

- **ELEPHANT IN THE ROOM / THIRD-PARTY**: The Elephant in the Room feat-tax rules. Off by default (Start tab, House rules and other publishers). While on, feats use EitR's own versions and prerequisites, removed feats are satisfied by the feat that took them over, and Power Attack, Deadly Aim, Combat Expertise and Weapon Finesse come free. What depends on it: the feat list and browser, feat prerequisites and slots, the guides' EitR rating overlay (`eitr` in guide JSON), and the build paths that were written with it. Data: builder-ref `eitr.json` → `D.eitr` (build_data.py).
- **HOUSE RULE**: Gambit house rules (Start tab switch). Includes the trait rule R0008, feat buying, soul kinds and the Gambit item packs, and the rule warnings in `41-gambit-check.js`.
- **HOMEBREW**: anything from a homebrew pack.
- **VARIANT RULE** (gestalt) and **ASK YOUR GM** (open rulings, alternate racial traits, unchained archetypes, optional rules).
- **Plain mode** (Start tab, campaign settings) hides every guide rating, build path, pre-made build and piece of advice, for players who want the rules only.

## Build

The page is built from:

- `template.html`: page shell, CSS (one block of CSS variables per built-in theme) and the boot script.
- `data.json`: rules data from builder-ref plus the newest version of every guide JSON. Made by `build_data.py`. About 18 MB; **not kept** in project files or on the PC, so rebuild or recover it (below).
- `third-party/*.json`: classes and archetypes of other publishers with their options and feats, read by `third_party.py` (the format is at its top) while `build_data.py` runs. Everything in them is labelled THIRD-PARTY and credited with its Section 15 line. A class with rules of its own gets a module in `src/`, like `61-legendary-samurai.js`.
- `src/*.js`: the app, joined in file-name order by `assemble.py` (which also adds `"use strict"`). Only `.js` files are joined; don't leave stray copies such as `x.js.bak2.js` in `src/`.
- `gambit-characters.json`: the character profiles of the Gambit table (58-character-profiles.js), packed into the same block as the homebrew. Change it with `tools/character_profile.py`. A character's `plan` in it (builds that fill in what is open: 58-character-plans.js) is edited by hand. Without the file the page has no character menu, so leave it out of an edition that shouldn't have them.
- `character-guides/`: the guide of each build in a character's `plan`: one text a build (named after its id), `_common.txt` for what all share, `numbers.json` for the measured numbers. After a change, or after changing a build's feats: `python3 -I tools/character_guides.py`, then splice.
- `homebrew.json`: the built-in homebrew packs (`{ packs: [...] }`), a block of its own.
- `pack_lib.py`: packing, and joining and shrinking the app code; `page_data.py`: which rules data is packed how, and getting it back out of a page. Both are shared by `assemble.py` and `splice.py`. `Page(html).text(id)` reads any block of a built page, old pages too.
- `phrase_book.py`: picks a phrase book, what many small blocks have in common. `pack_texts.js` (Node): packs the blocks with the page's own text model (`src/00-unpack.js`) and unpacks each again to check it. `split_app.js` (Node): cuts the app code into a few scripts, and stops when two top-level names are alike.
- **Node.js with esbuild 0.28.2**, which takes comments and spare characters out of the app code: `npx --yes esbuild@0.28.2` fetches it, or set `ESBUILD` to its path. `--plain` works without esbuild.
- **zopfli** (`pip install zopfli`): packs what the start needs 5% smaller. Without it the build works and the page is 0.1 MB bigger.
- The page file is written in **ISO 8859-15**, not UTF-8 (see below). A tool that reads a built page uses `pack_lib.open_page(path)` and `Page(...)`, which know every older page too. The source files are UTF-8 as ever. A web server that sends the page as UTF-8 does no harm: the page then reads itself again (template.html); a tool that reads it as UTF-8 and writes it again breaks it.

Two ways to make a new page (from this folder; use `python3 -I`):

1. **Full build** when the rules data, a guide or `build_data.py` changed:

       python3 -I build_data.py <builder-ref folder> data.json <class guide folder> <prestige guide folder>
       python3 -I assemble.py "MathFinder 1e Character Builder v0.63 (50 classes).html"     # --plain: unpacked page for debugging

   `build_data.py` takes, in each subfolder of each guide folder, the file with the highest ` vX.Y.json` version, so the guide folders must hold one subfolder per guide (rebuild symlinked folders if the guides sit flat, as in `Guide Data/`). Mini guides that aren't class guides (for example the Warpriest Racial Traits guide in `class-guides/output/`) must be left out of the folder you pass. The guide PDFs on the PC must be the same versions the data was built from, or the "guide p.N" links land on the wrong page.

2. **Code-only build** when only `src/`, `template.html`, `gambit-characters.json` or `homebrew.json` changed:

       python3 -I splice.py "<previous page>.html" . "<new page>.html"

   It reads the rules data out of the old page (any page from v0.19 on) and builds the new one the same way as `assemble.py`.

**Two editions, one source.** `--light` with either script makes the edition for slow computers, " light" in its title: everything the same for the player, 18 MB instead of 8, and less than half the work and less memory for the computer. Make both for every version. `splice.py` takes a page of either edition as the old page. Code asks `LIGHT` (00-core.js) only to say which edition it is; nothing else may depend on it.

Check after either build: splicing the source into its own page must give a byte-identical file, and the page should be about 8 MB. The version is `BUILDER_VERSION` in `src/00-core.js` plus the two strings in `template.html` (the `<title>` and the header `<h1>`); change all three together.

### How the page stays calm

- A setting is one line: `settingRow()` (a box to tick, name, label, one short sentence); more settings under one line: `settingFold()`. Both in 65-ui-kit.js, look in template.html ("settings lines").
- The Start tab is drop-downs by kind (70-views.js): `campaignCard()` holds House rules and other publishers, Variant and optional rules, What the lists show and Technology level; under the character stand Ready-made builds and Guide, whose lists are `section()`. A shut line names what is on or what is inside. A new setting or list goes into the group it belongs to, never loose on the tab.
- What a player leaves open is open again on the next visit (`data-keep`, `PREFS.folds`, `keepFold()` in 68-steps.js). The first time only the class buttons are. Code that puts the cursor somewhere calls `reveal(el)` first, so the folds around it open.
- Tests that click on the Start tab open its drop-downs first: `await require('./open-folds.js')(page)`.
- Explanations longer than a line stand behind "?". In a card with a heading just write `<p class="hint">`: `foldHints()` folds the long ones after each drawing. A message about this character (what is wrong, what is kept) is not a hint: give it another class, or it is hidden too.
- Labels keep their words and are tinted on the builder's screens (`#view .pill`); notes (`.issue`) have a coloured edge, not a coloured box.

### How the page stays fast

- **The file.** Compressed bytes are written as text in 245 characters, 7.9 bits each (**t245**; `pack_lib.py`, decoder `unpackText()` in template.html). In ISO 8859-15 each of them is one byte in the file and in memory; in UTF-8 half of them would take two. Everything else in the page is plain ASCII: `plain_ascii()` writes data and code with `\u2019`, `ascii_page()` does the same for the template. Text the builder saves, shares or exports is ordinary Unicode.
- **What the start needs** is DEFLATE: rules data, built-in homebrew and app code in `<script id="data">`, `"homebrew"` and `"app"`, unpacked by `inflate()` in template.html. The app is a few scripts instead of one (`split_app.js`: all functions first, then the rest in file order), because a browser reads those quicker. Tables of the rules data stand by columns (`to_columns` in page_data.py, `fromColumns` in 00-blocks.js).
- **Everything else** is in blocks (`<script id="pack-N">`) packed with PPM, a text model: a quarter smaller than LZMA. `src/00-unpack.js` is the model, `src/00-blocks.js` everything around it. Blocks of like texts start from a phrase book (`book-feats`, `book-gear`...), and all know the common words (`words`). Long texts (`LAZY` in page_data.py) have getters: code just reads `rec.text`. Reading the texts of a whole list opens many blocks, so a list shows them with `lateBrief()`. The large tables of the app (`DATA_MODULES` in pack_lib.py) and rules tables few characters need (`WAITING` in page_data.py) are blocks too, opened when the code first names them (`packedConsts()`).
- **The start doesn't wait for the blocks.** What the open character needs of them is kept in the browser after each change (`keepTexts()`, localStorage `pf1-builder-texts`; `noting(f)` marks what the next start will read too), so the app runs as soon as data and code have been read, while the browser still reads the rest. A first visit can do the same, because the sample character's texts stand in the data (`START` in page_data.py). A click before the page has been read waits for it. When a text is missing after all, the start throws `TOO_EARLY` and template.html starts once more after the whole page. `tests/start.js` checks all of this; code that reads packed texts at the start for a character must run inside `noting()`.
- **The books are read beforehand** while nothing else happens (`readAhead()`), those a new character needs first. What the books leave behind takes about 45 MB of memory; smaller books take less and make the file bigger (512 KB each: 12 MB less memory, 70 KB more file). Use `hasBlock(n)`, not the script element, to ask whether the page has a block: it goes once it is unpacked.
- **The light edition** has data, homebrew and app code unpacked in the page, and its blocks in DEFLATE: no text model, no phrase books, nothing to read beforehand (`quick()` in 00-blocks.js knows such a block by its type). The blocks have the same numbers and contents, so what one edition keeps in the browser serves the other too. `tests/editions.js` compares the two.
- **Inside Roll20** the start doesn't wait for the whole page either; `lkPick()` waits (`pageRead()`) when a text is missing.
- **The page pattern** (`--bg-img`) is on a layer of its own (`body::before`). As a fixed background it was drawn again at every step of scrolling.
- **One answer per question:** `inFrame(f)` and `framed(key, make)` in `00-core.js` keep answers such as "how many fighter levels" for one calculation or one drawing. `tests/frames.js` checks every kept answer against a fresh one; run it after changing anything that runs inside `calc()` or a view.
- The sheet writes only the pages that read differently (`drawSheet`), and stays in the page while it is closed. Inside Roll20 the sheet covers everything, so the tab behind it is drawn when the sheet is closed (`VIEW_OWED`).
- The first time, the builds on the Start tab are looked up after everything else is on the screen (`countStyles`).
- Long lists are written when the pointer or the keyboard reaches them: `lateSel()` for a class on each of 20 levels, `datalist()` for the search boxes (a test that reads one calls `fillList(id)` first).
- Long option lists go into `#lists` once (`datalist()`), not into each view.

### What build_data reads

`build_data.py` finds the guides itself: in each subfolder of each guide folder it takes the file with the highest ` vX.Y.json` version. The guide's kind comes from its classes in builder-ref: base class guides link into `Class Guides/`, prestige guides into `Prestige Guides/`, mythic guides into `Mythic Guides/` (folder names match Character Builder on the PC). For each class it reads, from the rules data:

- casting: ability from the class text, spell list (Unchained names map to the base list), spontaneous if the table has "spells known", caster level offset from the first spells-per-day level. A class it cannot read gets a warning, not a failure;
- weapon and armor proficiency (`prof`: simple, martial, named weapons, armor and shields), from the class's "Weapon and Armor Proficiency" paragraph;
- levels that count as another class for feat prerequisites (`counts_as`: Brawler martial training, Hunter nature training, Magus fighter training, Samurai, Eldritch Knight...), with the feature an archetype can replace;
- prestige classes: which levels add a level of existing casting;
- extra table columns (Brawler unarmed damage, Warpriest sacred weapon damage) and their Small/Large tables;
- class option lists (rogue talents, schools, bloodlines, blessings, domains, combat styles, weapon groups...).
- official options missing from the rules data, in `paizo-extra/` (gods, technology, archetypes; made by the importers in `tools/`, which the build doesn't need);
- god names and their stand-ins: `paizo-extra/god-names.json`, `unnamed.py` (last step). Run `python3 -I tools/unname_source.py` after any change that brings a name into `src/`;
- option lists of their own: `paladin_oaths.py`, `variant_multiclass.py`, `drakes.py`, `deities.py`;
- powers inside a longer archetype entry (the deeds under "Deeds", the powers of an oath): `archetype_powers.py`. It runs from `page_data.settle()`, so a code-only build is enough after a change; what is a choice, an effect or a level the text doesn't give stands in its tables;
- plain bonuses in racial traits, skill feats and magic items (`flat_bonuses.py`), class skills of classes, archetypes and choices (`class_skills.py`), speeds and class skills of racial traits (`race_moves.py`), what an archetype takes away and gives, picks at single levels included (`archetype_features.py`), bonus spells of mysteries, bloodlines, patrons, disciplines and spirits (`bonus_spells.py`), wild shape forms and familiars from the creature list (`forms.py`, `familiars.py`). Each has its list of reviewed exceptions at the top.

The guide JSON is the source of every rating. Guide links open `<guide folder>/<guide file>.pdf` next to the page, so the PDFs in Character Builder must be the same versions the data was built from. Ratings keep `rating`, `note`, `page`, `min_level` and the Elephant in the Room (`eitr`) overlay.

## Where things are kept in the browser

Character saves are files in the player's characters folder; nothing about a character is kept only in the browser except the last open character. Per browser: folder handles in IndexedDB (`dir` characters folder, `archDir` Roll20 backup folder, `hbDir` homebrew folder) and settings in localStorage under `pf1-builder-*` (themes, theme CSS, homebrew cache, pack-maker draft, frustration notes) and `PREFS` (theme, Roll20 sheet, Playing as, plain mode). Ids stay lower-case `pf1` in every edition, including the MathFinder one, so saves and settings carry over.

## Source files

| File | What it holds |
|---|---|
| 00-unpack.js | the text model (PPM) that packed blocks are written with: `textModel()`, `textReader(bytes)`, `wordReader(words)`; pack_texts.js uses the same file, so both sides stay alike |
| 00-blocks.js | the packed blocks: `unpackBlock`, `hasBlock`, `installLazy`, `fromColumns`, `packedConsts`, reading beforehand (`readAhead`), texts kept for the next start (`keepTexts`, `noting`), `whenRead` |
| 00-storage.js | the browser's storage: `putLocal`, and an empty storage that is a mistake of the browser (`STORAGE`, `storageCheck`) |
| 00-core.js | helpers, `withCaster` (show a second caster's spells through the same views), `fullGuide`, guide links (`guidePdf`, `gLink`), data indexes, guide ratings (`useClass`, `addRatings`: with gestalt the second guide's ratings are merged, higher wins; `RLIST`; `sq`: the rating stars), Elephant in the Room overlay (`RAT_E`, `EITR`) |
| 00-item-tiers.js | items sold in tiers (Pearl of Power, metamagic rods, "X (Greater)"): `tiersOf(record)` reads them from the price line or from entries that differ in one tier word, `variantItem` gives the record of one tier, `startTier` the one a new row begins with; `TIER_JOIN` joins entries whose names don't show it |
| 10-model.js | the character object (`blank`, `blankFor`), save and load |
| 12-classes.js | gestalt sides (`gestaltOn`, `SIDES`, `clsAt(l, side)`, `classesAt`, `sideClasses`, `hdAt`, `skpAt`), multiclass levels, casting classes and caster levels (`casterInfos`, one per gestalt side; `casterInfo` is the first), `genericRules` for classes with no module (with `CLASS_FEAT_PICKS`), class hooks across held classes (`hookAll`), shared parsing helpers (`namesIn`, `choiceText`, `powersIn`, weapon groups), proficiencies (`profList`, `profFeatHeld`, `proficientWith`), prestige requirement check |
| 13-archetype-fixes.js | what an archetype takes away where its text is worded so that `build_data.py` misses it |
| 13-prof-archetypes.js | weapon and armor proficiencies archetypes take away or swap (`ARCH_PROF`), armor worn without proficiency (`armorProfIssues`) |
| 13-proficiency.js | weapon and armor proficiency from classes, archetypes, races, traits, feats and house rules: who gives what (`profSources`), added up (`profHeld`), asked about one weapon (`weaponProf`) or the armor (`armorHeld`) |
| 14-archetype-spells.js | spells archetypes add, take away, swap or let the player pick (`ARCH_SPELLS`, a reviewed table; a row with `by` belongs to a prestige class and adds to the class it advances, `advancedCaster`), what they cast spontaneously (`SPONTANEOUS`), and the class-choice rows for those picks |
| 14-casting-archetypes.js | archetypes and bloodlines that change spellcasting (`CASTING`: casting ability, slots, spells known, list; `castingOf(cls)`), classes whose spells known follow their own rule (`KNOWN_RULES`: an occultist's by implement school), diminished spellcasting, archetypes that lose or gain a whole casting table |
| 15-race-rules.js | race builder rules read from the ARG text |
| 16-race-feats.js | feats granted by racial traits (`RACE_FEATS`, `RACE_FEATS_NONE`): fixed rows and limited slots |
| 17-technology-data.js | which feats, traits, spells, archetypes, items and options need which technology (`TECH_DATA`), by name |
| 17-technology.js | the campaign's technology level: kinds, levels and presets, what fits (`techFits`, `techState`), gun prices and proficiency (`priceOf`, `profOf`), Rulings items (`techIssues`) and the section on the Start tab (`techCard`) |
| 18-class-skills.js | class skills: the class's list, what archetypes and class choices add, drop or replace (`classSkillsOf`, `inClassSkills`) |
| 19-race-body.js | what a race's body gives: swim, climb, burrow and fly speeds with the skills they help, racial class skills, races without Constitution (`raceSpeeds`, `moveSkillEffects`, `noConstitution`) |
| 19-race-points.js, 19-race-points-data.js | a standard race opened up in race points (`C.race.points`, `builtTraits()`, `raceQ()`); what each race's traits cost (`RACE_RP`, `RACE_RP_MATCHED`) |
| 22-gambit-races.js | races and racial traits of the Gambit house rules (`GAMBIT_RACES`, `GAMBIT_TRAITS`): add one, or change a race point price, here |
| 19-race-picks.js | racial traits where the player picks the skill (`RACE_PICKS`, `C.race.picks`) |
| `19-race-trait-choices.js` | racial traits with a choice that is no skill: terrain, foe, energy, venom (`names`, `word`...) |
| 19-race-senses.js | what the race sees, alternate traits included |
| 19-renamed.js | saves with an old option or god name are converted by fingerprint |
| 20-effects.js | the effect mini-language (`target type +N`) and effects derived from rules text |
| 21-read-bonuses.js | reads plain bonuses out of trait and racial trait text (`readBonuses`) |
| 21-trait-rows.js | traits and racial traits whose text needs a row of its own |
| 25-ratings.js | build focus (`focusPath`, `focusInfo`: names a guide build path mentions, `ROLE_TAGS`: path roles to spell role tags) and the one list order every list uses (`rankInfo`, `rankCmp`, `fitTag`, `starLabel`, `rankKey`) |
| 30-calc.js | every derived number, with breakdowns; feat slots (incl. archetype bonus feats) and feat prerequisite check (`checkFeat`, `classReq` with `counts_as`) |
| 31-speed.js | land speed (`raceSpeeds` gives an alternate trait's): armor slowdown, fast movement, and what lifts either (`FAST_MOVE`, `FULL_SPEED`, `landSpeed`) |
| 31-size.js | everything that follows from size: what makes a character grow, the dice chart, armor made for Tiny creatures (half bonus), cost and weight of gear by size, weapons of the wrong size, space and reach, ability changes of polymorph spells |
| 32-class-bonuses.js | AC, saves, CMB, damage reduction and trapfinding from class features (`CLASS_AC`, `CLASS_SAVES`, `CLASS_EFFECTS`, `maneuverTraining`) and Shield Focus |
| 33-archetype-bonuses.js | an archetype's hit die, skill ranks, base attack and saves (`ARCH_FRAME`), its always-on bonuses (`ARCH_BONUS`), ability scores it uses in place of or on top of the usual one (`ARCH_ABIL`, `ARCH_SWAP`), bonus feats its text doesn't name in the usual words (`ARCH_GIVES`). Must load after 32-class-bonuses.js |
| 33-archetype-feats.js | bonus feats an archetype gives as a choice (`ARCH_FEAT_PICKS`) |
| 33-archetype-feats2.js | more bonus feats archetypes give (rows for `ARCH_FEAT_PICKS`) |
| 33-class-attacks.js | class features on the Attacks table: swashbuckler weapon training and its archetype versions (`WEAPON_BONUS`), shifter claws, alchemist and Master Chymist bombs, kinetic blast rows, amulet of mighty fists |
| 33-natural-attacks.js | natural attacks by source, and their rows on the Attacks table |
| 34-favored-class.js | the favored class, its hp and skill bonuses, and the races' options (`fcbOptions`, `fcbPicks`, `fcbEffect`): Use button, sheet and export rows |
| 34-feat-bonuses.js | feat bonuses that need finished ability scores or the weapons in hand (`featBonuses`) |
| 34-feat-choices.js | feats whose benefit is one of several (Totem Beast, War Blessing, Heavenly Radiance...): one row per feat in `FEAT_CHOICES`, where the names and texts of the choices come from (`pickSays`), and the drop-down that shows and searches them |
| 34-feat-rules.js | what feats do to the numbers (`FEAT_FX_BY_NAME`), feats with a choice (`FEAT_PICKS`), class skills from feats |
| 34-feat-sometimes.js | feat bonuses that count only sometimes |
| 34-granted-powers.js | domain, bloodline and school powers that are always on (`POWER_FX`, `optionPowers`, `defenseList`) |
| 34-kineticist.js | elements, simple and composite blasts, which wild talents a pick may take (`kinElements`, `knownBlasts`, `talentFits`), what the character has already (`kinHas`), what an archetype bars (`KIN_BARRED`), elements chosen again (`elementAgain`) |
| 34-weapon-abilities.js | keen, agile, impact, flaming and the like on the Attacks table |
| 35-bloodlines.js | a sorcerer's bloodlines with crossblooded and archetypes (`bloodlines`, `bloodPowers`, `bloodSpells`) |
| 35-class-bonus-feats.js | which feats a class's bonus feats may be |
| 35-prereq-checks.js | prerequisites that are not numbers: race, deity, class features, spells, sentences |
| 35-prestige-entry.js | what each prestige class asks for before its first level, as checks (`ENTRY_ROWS`, in the short wording explained at its top; `ENTRY_WORDS` reads it) and what the character is missing (`prestigeEntries`). It never stops anybody from taking the class: the Class tab, the steps and Rulings say what is missing |
| 35-prestige-choices.js | prestige class picks that change the numbers (`PRESTIGE_CHOICES`): secrets, domains, terrain mastery, field training... |
| 35-prestige-feats.js | bonus feats of prestige classes (`PRESTIGE_FEATS`) |
| 35-prestige-levels.js | prestige class levels that count for a feature of another class (`LEVELS_COUNT`: Renewed Bonds); `featureLevel(cls, feature)` is the level to ask for |
| 35-prestige-picks.js | prestige class picks read from the class text (`TEXT_PICKS`) |
| 35-prestige.js | what prestige classes add: plain bonuses (`PRESTIGE_EFFECTS`), ability scores (`ABILITY_BOOSTS`), aligned classes (`ALIGNED`: Evangelist...) |
| 36-archetype-bonds.js | companions, mounts, bonds and domains an archetype limits, changes or gives up (`BOND_RULES`, `DOMAIN_RULES`), and which class levels count for them |
| 36-archetype-features.js | the features an archetype gives, by class level, and the text of each (`archFeatures`, `archFeatureText`); cuts the text the way `entries()` in archetype_features.py does, so change both together |
| 36-armor-abilities.js | armor and shield abilities that change a number |
| 36-gear-kinds.js | weapon, armor, worn or in the pack (`gearKind`, `gearWorn`; also in saves), metal armor for druids and shifters |
| 36-gear-charges.js | charges of wands and staves: bought (`made.charges`, in the name and the price) and left (`g.charges`); `chargesLeft` and `chargesMax` are the only readers |
| 36-gear-levels.js | magic items that make a class feature stronger (`GEAR_LEVELS`, `GEAR_USES`) |
| 36-gear-skills.js | the skills a headband of vast intelligence and similar items give (`SKILL_ITEMS`, `FIXED_SKILLS`), their boxes on the Gear and Skills tabs, the reminder |
| 36-gear-options.js | magic items with a choice (the drop-down on a gear row) |
| 36-gear-rows.js | what magic items do where the reader misses it (`GEAR_ROWS`) |
| 36-gear-special.js | artifacts, cursed items, implants, tattoos |
| 36-gear-technology.js | effects of Technology Guide items |
| 37-wild-shape.js | wild shape rules: who has it and which forms (`wildSource`, `wildForms`), the whole character in a form (`inForm`), the best form (`wildChoice`), `wildShapeCalc()` for the virtual table |
| 37-skinshaper.js, 75-skinshaper-view.js | skinshaper druid: humanoid shapes read from the races' traits, ability bonuses, the 8th, 12th and 16th-level lists, and the Gambit house rule for them (`skinHouse`) |
| 38-class-fx.js | class and archetype features as rows (`CLASS_FX`): always on, or a state such as rage (`classStates`) |
| 38-optional-rules.js | optional official rules (`C.opt`), age, height and weight |
| 38-other-class-fx.js | more `CLASS_FX` rows: hybrid, occult, unchained and prestige classes |
| 38-table-effects.js | conditions, attack options and class states on the Play screen (`tableCalc`) |
| 39-archetype-fx.js, -more, -rest | what core, base and alternate class archetypes do to defenses, senses, speeds, skills and Play switches (`CLASS_FX_MORE`; loads after 38-other-class-fx.js) |
| 39-borrowed-features.js | features an archetype borrows from another class |
| 39-bloodrager-bloodlines.js | what bloodrager bloodline powers change while raging |
| 39-hybrid-occult.js | smaller bonuses of hybrid, occult and vigilante archetypes |
| 40-open-items.js | Rulings tab items |
| 41-gambit-check.js | Gambit house-rule warnings: choices that break an adopted rule show as CHECK items naming the rule |
| 50-templates.js | loading guide sample builds (`fromGuideBuild`), quick start from guide build paths, including prestige guides' paths (`fromBuildPath`, `pathFeats`, `fillWeaponChoice`), gear effect guesses, class switching |
| 51-ready-builds.js, 51-ready-data.js | ready-made builds that are in no guide: the loader and the data |
| 52-plan-race.js | a race of 25 race points made for a plan (`givePlanRace`, `PLAN_RACES`); a plan that needs its own race keeps it |
| 52-play-styles.js, 52-play-style-data.js | the Start tab's Play style card; the data is written by the play style simulator |
| 53-workshop.js, 53-workshop-data.js | plans that are in no guide (written short, tested like the others) and tuned copies of guide plans |
| 53-gestalt.js, 53-gestalt-data.js | the suggested gestalt builds: plans of two classes (`GESTALT_PLANS`, `GESTALT_LIST`; the fields are explained at the top), their card on the Start tab, and what two casting classes can wear (`castingArmor`). The data is written by tools/gestalt_builds.py |
| 56-homebrew-slots.js | caster tool slot and belt tool slot of the Gambit, belts with two slots |
| 56-sigils-named.js | named magic armor, shields and weapons (Celestial Armor, Flame Tongue) as sigils on other items: what each is made on (`NAMED_BASE`), what it changes on armor (`armorChange()`, worked out) and on a weapon (`NAMED_WEAPON`, by hand: range, reach, damage type...) |
| 56-sigils.js | sigils of the Gambit: resistance cloak, stat belts and headbands on top of other items; sigils on weapons, armor and shields that can be added, moved and taken off. Which items are sigils: `SIGIL_ITEMS` |
| 56-homebrew-gear.js | homebrew things to buy (type `gear`): price, slot, what is put into them |
| 55-homebrew.js | homebrew items |
| 56-homebrew-groups.js | the headings homebrew items stand under (`HB_GROUPS`, `hbGroup`, `hbGrouped`), on the Homebrew tab and the Gear tab |
| 56-homebrew-packs.js | homebrew pack format (`pf1-homebrew/1`, described at the top), loading order, the homebrew folder, `HB_TYPES`/`HB_DEST` |
| 57-custom-powers.js | extra powers a player adds (`C.powers`): what one can hold, its effects, uses, cost, switch, powers files (`pf1-powers/1`) |
| 57-hero-points.js | hero points: what is held (`C.hero`), gaining, `HERO_USES`, effects that run for a while, bonuses waiting for the next d20 |
| 57-soul-kinds.js | what each soul kind does: `SOUL_USES`, `SOUL_FX`, `SOUL_ROLL`, `SOUL_TOOLS`; item charges, jumps, selling with a Commerce Soul |
| 57-soul-orthodoxy.js | the Orthodoxy Soul's 1st-level class ability at character level |
| 57-soul-rituals.js | ritual paths and soul jars (`C.souls`): prices, major rituals, what the stored souls cover, cleaning a save |
| 58-character-profiles.js | character profiles of the Gambit table (`C.profile`): what a profile gives, keeping a saved character up to date (`profileSync`) |
| 60-class-rules.js | `CLASS_RULES` hook list (top comment), Bard and Druid |
| 17-third-party.js | the third-party switch of the campaign settings: what it hides, what stays, the credits on the Rulings tab |
| 66-street-magician.js | the third-party Street Magician (rogue archetype): its choices, daily uses and talents |
| 61-legendary-samurai.js | the third-party Legendary Samurai: its own rules and choices |
| 62-rogue-arcane.js | Rogue and Unchained Rogue, Wizard, Arcane Trickster |
| 62-sin-magic.js | Hidden Sin Empire magic: the seven sins and their schools, two extra slots, the fixed opposition schools and their Rulings checks; `oppSchools()` is what the rest of the code asks |
| 63-martial.js | Fighter (weapon and armor training, advanced training), Brawler (martial flexibility, maneuver training, unarmed strike and flurry), Ranger (combat style, favored enemies and terrains, hunter's bond) |
| 64-divine-arcane.js | Cleric (domains, channel energy), Warpriest (blessings, sacred weapon and armor, fervor), Sorcerer (bloodlines, wildblooded) |
| 65-keep-place.js | the control just used stays where it is on the screen when the tab is drawn again (`holdPlace`, called by `paint`) |
| 65-ui-kit.js | type-to-search picker with live preview, shared picker configs (`PICK`), `datalist()`: long option lists kept outside the view and rebuilt only when their contents change |
| 66-choice-lists.js | option lists read from another choice's text: revelations of the mystery, focus powers of the implement schools, spirit hexes (`optionsInText`), inquisitor domains, eidolon forms |
| 66-class-choices.js | class choices for every class held (`CLASS_CHOICES`: table feature, what it picks from), Class tab card, to-dos, checks and versatile performance substitutions (`vpApply`), added to every class by `hookAll` (`CHOICE_HOOKS`) |
| 66-deities.js | the 20 core deities: suggestions, favored weapon, checks |
| 66-module-picks.js | picks made in a class's own card, for the sheet, search and exports |
| 66-more-choices.js | choices the class tables don't name (vows, dares, masterpieces, traps...) |
| 66-nested-choices.js | which choice belongs to which (`under`), and the order that puts it right below it |
| 66-obedience.js | obediences and boons of the gods |
| 66-option-effects.js | what picked class options change (`OPTION_RULES`) |
| 66-options-archetype.js | options only an archetype has (`ARCH_OPTIONS`) |
| 66-options-archetype2.js | more picks only an archetype has |
| 66-variant-multiclass.js | variant multiclassing (`C.vmc`) |
| 67-cybertech.js | implantation limit and slots |
| 67-eidolon-rules.js | what each evolution asks for (form, limbs, subtype, limits): `evoProblems()` |
| 67-eidolon.js | summoner eidolon evolutions (pool, max attacks, costs), eidolon and phantom feats (`C.petFeats`), medium spirit and taboo rows |
| 67-item-maker.js | item maker on the Gear tab: magic weapons, armor and shields (`armsQuote`, `MATERIALS`) and potions, scrolls and wands (`consumableQuote`, `potionProblems`, `minCasterLevel`) |
| 67-kits-data.js | gear kits: themes per class (`CLASS_KITS`: stars, blurb, items), styles per level, travel kits, standard magic items. A new kit is one entry here; the item codes are explained at the top |
| 67-kits.js | gear kits card on the Gear tab: turns themes into priced, weighed lists, adds, swaps and removes them (`kitItem`, `classKits`, `kitAdd`); amounts per item (`kitNow`, `kitSetAmount`); rows added by a kit carry `kit` |
| 68-item-text.js | the description of a weapon, armor or shield behind every item link: `readArms` reads "+1 reliable pistol" into base item, plus, material and abilities, `armsHtml` writes it up, `itemHtml` is what a click shows |
| 68-item-tiers-view.js | the Tier drop-down on a gear row (`gearTierSelect`, `setGearTier`), what one tier does (`tierNote` reads it from the item's text, `TIER_NOTES` has the ones the text leaves out), the tier list in the panel (`tierBox`) |
| 68-steps.js | guided steps: per-tab to-do lists (`STEP_TODO`, class hook `todo`), "How to decide" advice (`STEP_ADVICE`: the followed build path's plan, then the guide's top-rated options with Use buttons), the step card, tab badges and the Start overview |
| 69-misc-bonuses.js | miscellaneous bonuses card and the effect each row adds (`bonusEffect`) |
| 69-popups.js | pop-up windows (welcome, search, compare, one-page summary, build guides): `popupHtml` makes and opens one, `popupClose` closes it; a click beside it and Esc close it |
| 69-spell-alignment.js | spells a divine caster can't cast because of its alignment or its deity's (`spellBarred`) |
| 69-occult-focus.js | the Gambit spell of the day (Occult Focus trait with its boon): which spells fit and at which level (`fairSpellLevel`), its card on the Spells tab |
| 69-metamagic.js | metamagic: the table of feats with the slot levels they cost, reading and writing it in a spell's brackets, what makes it cheaper, when a feat does nothing for a spell |
| 69-spell-slots.js | prepared spells slot by slot: what each slot holds, spent marks (`C.used`), moving, casting, losing one for another spell, rods, pearls of power |
| 70-slots-view.js | the slots on the Spells tab, the sheet and in Play, and everything clicked or dragged there |
| 69-spells-off-list.js | spells typed on a list that the class can't have there (`offListSpells`), marked on the Spells tab, in the steps and in Rulings |
| 70-gear-slots.js | the equipment slots beside "Worn and held": the figure (`WORN_SLOTS`, `slotPicture`), what is where (`slotFill`; `placesOf` reads the spellings of the rules files, `gearPlaces` a row), the box with taking off, putting on and adding, and the Gambit tool slots |
| 70-gear-figure.js | the figure of the equipment slots, as SVG |
| 70-gear-changes.js | "What your magic items change": the character without its magic items, worked out on a copy (`gearWhatIf`), all together and item by item |
| 70-gear-list.js | the inventory on the Gear tab: groups (`GEAR_GROUPS`, `gearGroup`), a line and its editing menu (`gearLine`, `gearEditor`), amounts (`setGearQty`), another item in a row (`renameGear`), weight carried |
| 70-views.js | tabs: Start (campaign settings first, `campaignCard`; class buttons, guide builds and build paths with a filter, prestige paths that start from the class, other guides, Elephant in the Room card), Abilities, Class, Skills, Feats, Spells, Gear, Rulings; `statBox` for class modules' sheet boxes |
| 71-feat-custom.js | custom feats (`C.featDesc`), where a bonus slot came from, bought feats (Gambit) |
| 71-feat-eitr.js | feats under The Elephant in the Room (THIRD-PARTY; `D.eitr`, `findFeat`, free combat options, weapon groups `weaponFeatFits`, `offHandAttacks`) |
| 71-feat-list.js | the feats as lines on a narrow screen (under 800 px): tap to open, description, the controls of one feat; the switch for the free Elephant in the Room feats (`PREFS.eitrFree`) |
| 71-feat-box.js | the feat box of a slot: the list of matching feats while typing (`featOptions`), what the feat does in the rules panel |
| 71-suggest.js | touch screens: the builder's own list of suggestions for every `<input list="...">` in place of the browser's (`SUG`), and where an open list stands: solid, between the box and the keyboard (`dropUnder`, `DROP`; the feat box uses it too) |
| 71-feat-moves.js | drag a feat by its name or handle, Alt+↑/↓, clear a slot |
| 71-feat-stones.js | the feat slots as rune stones (`gemFeats`): colour = stars, rune = kind of feat; `PREFS.gemFeats` false = the plain list. `71-feat-stones-data.js`: the kind of each feat, written by `tools/feat_kinds.py` |
| 71-stone-paint.js | paints the colours of the stones from the purple pictures in the page (`71-stone-tints-data.js`). Pictures, fonts and CSS: `stone-art/`, put into template.html by `python3 -I stone-art/build_css.py` |
| 71-feat-refit.js | fits a guide's feat plan to The Elephant in the Room (`eitrRefit`), used by Quick build, Quick start and the Feats tab |
| 71-tab-clear.js | "Clear this tab", a quiet button in the step card (`TAB_CLEAR`: which fields each tab owns) |
| 72-race-view.js | Race tab |
| 73-trait-options.js | traits with a choice of benefits (`C.traits[i].opt`) |
| 73-traits.js | Traits tab: trait rules, chosen traits, trait browser, skill effects |
| 73-trait-spells.js | traits that raise a save DC or a caster level of chosen spells or of channel energy (`TRAIT_SPELLS`, `TRAIT_CHANNEL`), and Improved Channel |
| 74-homebrew-maker.js | homebrew pack maker form (draft in localStorage, Try it now, Save pack file, Edit a pack file) |
| 74-homebrew-view.js | Homebrew tab and "Playing as" |
| 74-custom-powers-view.js | extra powers: the card with the form (SoulKind and Homebrew tabs), their part of the sheet and Play, making and loading powers files |
| 74-character-profiles-view.js | the character menu under the Gambit switch, the note about what is new |
| 74-soul-view.js | SoulKind tab (choosing only), hero point card on Play and its part of the sheet (spending) |
| 74-soul-rituals-view.js | ritual paths and soul jars: the card (SoulKind tab and Play) and the lines on the sheet |
| 74-story.js | Story tab: backstory, character art, token maker |
| 75-companion-archetypes.js | companion archetypes (`D.comp_archetypes`, `C.comp.arch`; `COMP_ARCH_RULES` says what each one changes), the archetype picker, ratings with the Druid guide as fallback |
| 75-companion-attacks.js | companion attacks read from the animal's text (`attackList`), primary or secondary, companion feats on attacks (`companionAttacks`), mount size (`mountFits`) |
| 75-companion-pack.js | several animal companions that share the druid level (`C.comp.pack`, `R.pack`): numbers, card, sheet; `asPackAnimal` runs any companion code with one of them |
| 75-companion-master.js | what the master's features give a companion, mount or familiar |
| 75-drake.js | drake companions |
| 75-druid-view.js | Companion tab (druid nature bond, ranger hunter's bond, cleric animal domain), animal companion, wild shape, `companionIn` |
| 75-familiar-archetypes.js | familiar archetypes (`FAM_ARCH_RULES`) |
| 75-familiar-gifts.js | what the master's class, archetype, feats and race add to a familiar, one row per source |
| 75-familiar-guides.js | ready builds and guides for familiars: the `familiar` row of `GUIDE_KINDS` |
| 75-familiar-numbers.js | a familiar's stat block: abilities, armor class, saves, skills, attacks, battle form, evolutions |
| 75-familiar-calc.js | familiars: where one comes from (`familiarSources`), its numbers (`R.familiar`), the master's bonus (`familiarEffects`) |
| 75-familiar-view.js | the familiar's card, sheet block, steps, checks and Quick build's choice |
| 75-pet-calc.js | eidolon and phantom stat blocks (`R.pets`, `PET_TABLE`) |
| 75-pet-view.js | the eidolon and phantom cards, their steps and warnings, the ready builds (`guideCards`, for a kind with a row in `GUIDE_KINDS`) |
| 75-phantom.js | all that is particular to phantoms: `PHANTOM_FOCUS` (what a focus changes), `PHANTOM_ARCH`, `FIGHT` (situations on the card), what the phantom gives its master |
| 75-phantom-guides.js | phantoms' row of `GUIDE_KINDS`: their ready builds and guides |
| 75-pet-view.js | the eidolon and phantom cards, their steps and warnings |
| 75-eidolon-powers.js | an eidolon's defenses, senses and powers from subtype and evolutions (`SUBTYPE_DEFENSE`), the weapon it holds, a fused synthesist's numbers |
| 75-eidolon-guides.js | `GUIDE_KINDS.eidolon`: the ready eidolon builds and what their `pick:` lines mean |
| 75-wild-shape-view.js | the wild shape card (Companion or Class tab) and the block on the sheet |
| 76-breakdowns.js | every number's breakdown (`bdHtml(key)`, key list at the top), shared by the hover tip (`tipShow`) and the click-to-pin panel |
| 77-cohort.js | Leadership: score, cohort level limit and followers (`D.leadership`), modifiers (`C.lead`, or `C.cohort.lead` on a cohort), Make the cohort (saves the leader, Quick build, link in `C.cohort`), Update from the leader's save, More > Leadership cohort |
| 77-proficiency-view.js | Weapon, armor and shield proficiencies on page 1 of the sheet and on the one-page summary (`profLines()`), read from `profSources()` in 13-proficiency.js |
| 78-sheet.js | the character sheet in the Vessa layout (pages 1 to 4), the Sheet toggle (`setSheet`), drawing while open (`drawSheet`), change flashes |
| 79-tactics-data.js | the advice lines: `CLASS_PLAY` per class feature, `FEAT_PLAY` per feat, `SPELL_PLAY` what a spell is for. New advice is one entry here |
| 79-tactics.js | the 30-second summary and tactics on sheet page 4, written from the character (`tacticsOf`: `fightStyle`, `spellUses`, `playLines`, `actionMenu`, `weakSpots`); the player's own text wins (`summaryText`, `tacticsText`, `tacticsExport`) |
| 80-theme.js | themes: built-in list, theme files (pf1-theme/1), the header menu, the theme panel, the T key, kept in PREFS |
| 81-theme-maker.js | theme maker: live preview, quick start from three colours, readability check, save / theme file |
| 81-uses-text.js | uses per day read from rules text (`usesIn`) |
| 82-resources.js | everything counted during a day (`resourcesOf`, `resourceBoxes`) |
| 82-abilities-view.js | the block "Abilities to use" on page 1 of the sheet and in Play: every counted, at-will and hero-point ability once, with boxes and what it does (`sheetAbilities`, `playAbilities`); `abilitiesShown` keeps them out of the class feature list |
| 82-item-uses.js | the daily powers of magic items, read from their rules text (`itemUses`), as rows of `resourcesOf` |
| 83-sources.js | the "Source:" line every export puts on feats, class features, choices, archetypes, racial traits, traits, spells, gear, homebrew and mythic picks (`featSource`, `exportFeats`, `spellSource`, `gearSource`...); one place for the wording |
| 84-feature-text.js | the rules text of a class-table feature, for exports (`featureText`) |
| 86-safe-start.js | start-up: opens the kept character; one that can't be opened is set aside with a message, never lost |
| 86-safe-steps.js | `render()`: when a rule fails on a change, the step is undone and the player told, and a frustration note keeps the error. `renderNow()` (70-views.js) is the same without this, for code that has to know |
| 86-two-tabs.js | the builder open in two tabs: a tab doesn't write over what another one saved, it asks which character to go on with (`otherTabSaved`, asked by `save()`) |
| 85-saves.js | saved characters: characters folder, Save, Open panel, opening bar, drag and drop |
| 85-share.js | Share panel, the short code of a character for a chat message, the paste box on the Open panel |
| 85-share-code.js | packs a character's text very small, and back (`packSmall`, `unpackSmall`). Frozen |
| 85-share-data.js | what the packer knows beforehand (`SHARE_BASE`, `SHARE_PRIME`). Frozen: see the note below |
| 85-vtt-extras.js | what every VTT export adds: uses, creature blocks, ranges |
| 86-roll20-common.js | Roll20 export: shared helpers (also used by the Foundry export) |
| 86-roll20-community.js | Roll20 Community sheet sheet (Hero Lab import text, `r20CommunityDoc`) |
| 86-roll20-official.js | Roll20 "Roll20 official sheet" sheet (VTTES schema 3 file, `r20OfficialDoc`) |
| 87-roll20-ui.js | Roll20 panel, file writing, base export |
| 88-roll20-send.js | send straight to a Roll20 sheet through the Roll20 Helper, backup first |
| 89-homebrew-start.js | homebrew packs at start-up (after 85-saves.js, which owns the folder handles) |
| 90-events.js | clicks, edits, keyboard ("/" jumps to the filter, "[" and "]" go to the previous and next step, S opens and closes the sheet), import and export, start-up |
| 91-frustrations.js | frustration notes, export, "Players' notes" view |
| 92-level-up.js | Level up panel (L) |
| 92-plan-weapon.js | the weapon a build path names, and the class kit with that weapon, second weapon, shield, armor, belt and headband (`planWeapons`, `planKit`, `planShieldItem`, `planHead`) |
| 92-quick-animals.js | the companion, mount or pack a plan names, else the best rated one (`quickAnimal`, `quickPack`) |
| 92-quick-fill.js | finishes what a build plan leaves open (`planRepair`, `quickFeats`, `quickSpells`, `quickUpgrades`, `fillButton`) |
| 92-quick-picks.js | fills open class choices (`quickPicks`: plan, then stars, then `QUICK_FIRST`, only legal options), pet evolutions and feats, alignment |
| 93-quick-build.js | Quick build (Q): name, plan, skill ranks, class choices, alignment and a gear kit (`qbBuild`, `qbSpendSkills`, `qbKit`) |
| 38-buffs-data.js, 38-buffs.js | the list of buffs, debuffs and conditions; what the active ones change |
| 86-roll20-buffs.js | active buffs as fields and Buffs rows of a linked Roll20 sheet |
| 94-buffs.js | buff search and the Buffs card (B) |
| 94-play.js | Build/Play mode, trackers, dice roller (P) |
| 95-compare.js | compare two characters (C) |
| 53-build-ranks.js | the graph button of a listed build: its rank at each of `RANK_LEVELS` as a line graph (`rankBtn`, `rankBox`, `rankGraph`); the numbers come with the lists |
| 53-build-guides.js | the two or three page guide of one build ("Guide" beside it): layout, race costs, number table, print; texts from build-guides.json |
| 75-companion-guides.js | tested builds and guides for a class's creature: the box "Ready builds" (drop-down, "Use this build", what to cast now, yours beside the guide's), a guide of one Gambit character. `GUIDE_KINDS` has one row per kind of creature. Texts in companion-guides/, made into companion-guides.json by tools/companion_guides.py (text format at its top) |
| 75-companion-animals.js | reads an animal's record: attacks, special attacks and qualities, speed, bonus feats, before and after its growth step (`parseComp`, `animalSpecials`); the Animal drop-down |
| 75-companion-feats.js | which feats an animal may take and why one is not legal (`companionFeatIssues`), mindless vermin |
| 96-one-page.js | one-page table summary (O) |
| 97-search.js | search everything (Ctrl+K) |
| 98-foundry-creatures.js | companions as Foundry actors of their own |
| 98-foundry.js | Forge / Foundry VTT export (MF1 system 11.x actor file, `foundryActorDoc`, `foundryExport`) |
| 99-mythic.js | Mythic switch and Mythic tab (`C.mythic`, `R.mythic`) |
| zz-boot.js | start-up; sorts last so every module is defined before the first render |

## Gestalt (v0.8)

Gestalt is the variant rule from the d20 System Reference Document (Unearthed Arcana); it is not in an official book, so the page marks it VARIANT RULE and lists it under ASK YOUR GM. Turn it on on the Start tab (Variant and optional rules) and pick the second class beside the name.

- Model: `C.gestalt`, `C.cls2` and `C.classLevels2` (side 2, one class per level). Side 1 is `C.cls` and `C.classLevels`, as before. `gestaltOn()` is true only when a second class is chosen.
- Numbers: each side adds up its own BAB and base saves (`sideClasses`), then the better side counts for each (`baseAt` keeps both in `sides` for breakdowns). Each level uses the larger Hit Die (`hdAt`) and the higher skill points (`skpAt`). Features, class skills, proficiencies and class hooks cover both sides (`heldClasses`, `classesAt`); a class's level counts each character level once.
- Spells: one caster per side with a casting class (`casterInfos`), each with its own spells per day, caster level, DCs, domain or school slot and spells. `R.casterCalc` holds both; the first is also copied onto `R`. Side 2 keeps its spells in `spells2`, `prepared2` and `extraKnown2` (`storeKeys`). The Spells tab and the Sheet draw each caster through `withCaster`. A prestige class on a side with no caster of its own adds to the other side's caster.
- Checks (Rulings tab): the same class on both sides, two prestige classes at one level, and class-combining prestige classes.
- Loading a sample build or quick-starting a build path keeps the second side (`keepGestalt`); switching the first class keeps the second side's class choices (`CLASS_PICKS`).
- Suggested builds of two classes (53-gestalt.js) make a whole character like any other plan: `workshopPlan()` gives the path `classes2`, `fromBuildPath()` sets both sides, and `plannedClasses()` (12-classes.js) is every class of the plan, for archetypes, class choices and skills. Each build is stored once and listed under both classes, and only while the switch is on. Armor is what every casting side can wear without spell failure.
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

Give every item a `group` (keys in `56-homebrew-groups.js`), so that it stands under the right heading.

Things to buy without attacks of their own (Gambit belt tools) are type `gear`: add them to the pack `gambit-gear` in `homebrew.json`, format at the top of `56-homebrew-gear.js`.

Caster tools with powers by level are type `item`, in the pack `gambit-caster-tools`. Give a power a `summary` (one line for play) and it stands with the abilities on the sheet, in Roll20 and in Foundry.

- **For players and GMs:** a homebrew pack file, made with the pack maker at the bottom of the Homebrew tab or by hand (`HOW TO MAKE A HOMEBREW PACK.txt` in the homebrew folder; format at the top of `56-homebrew-packs.js`). Put it in the homebrew folder and the builder reads it at start-up. No new builder needed. Theme files (`pf1-theme/1`, `HOW TO MAKE A THEME.txt`) load from the same folder.
- **For one character of the Gambit table:** `python3 -I tools/character_profile.py add <name> <file>` (the file: a powers file, a homebrew pack or a power as JSON), then `splice.py`. Players get it when they open their saved character in the new page.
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
- **Short codes stay readable.** They live in people's chats, so `85-share-code.js` and `85-share-data.js` never change, not even a letter or a new default. A better one is a new format beside the old (`SHARE_FORMAT`). `tests/share.js` fails when either was touched. New fields of a save need nothing: a code holds whatever differs from `SHARE_BASE`.
- **Vendor code stays untouched.** Update it only by replacing the whole file with a newer release.
- **Speed is a feature.** Keep start-up near 0.4 s and a tab redraw under about 75 ms: pack big text lazily (`LAZY` in page_data.py), keep long option lists in `#lists` (`datalist()`), and filter lists without re-rendering the tab.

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
| `run.js` (`--quick` for fewer levels; `--part=1/4` ... `--part=4/4` side by side to split it) | load time and errors; every class blank at levels 1, 4, 12, 20, as gestalt and multiclass pairs, every tab with the sheet open; full sample builds vs the guides' numbers; every build path as written, and those with a feat that isn't allowed there once more through Quick build, where all have to be |
| `guide-plans.js` (also `--part=`) | suggested plans by Quick build at levels 1 and 3: an attack on the sheet, gold enough; plans of prestige guides at 20: they qualify for their class; how level lines are read |
| `prestige-entry.js` | requirements of all prestige classes: taking one is always possible, what is missing is said in three places |
| `rule-warnings.js` | armor and shields without proficiency on attacks, Strength on bows, point buy, spells of another class, whole skill ranks, a character without a weapon |
| `two-tabs.js` | the builder in two tabs: nothing is written over, both characters can be had back |
| `roll20.js` | both Roll20 files for 124 characters, against the importer and the official sheet's own formulas |
| `foundry.js` | the Foundry actor file for 129 characters (gestalt, mythic, homebrew, favored class bonuses included) |
| `homebrew.js`, `homebrew-packs.js`, `homebrew-maker.js` | homebrew items, packs and the homebrew folder, the pack maker |
| `custom-powers.js` | extra powers: the form, sheet, Play, buffs, hero points, exports, save and open, powers files for several players |
| `share.js` (`<page> [folder with character files]`) | short codes there and back for every class, a Gambit profile and any files given; codes that must stay readable (`share-codes.json`), damaged and partial ones; the Share panel and the paste box |
| `soul-rituals.js` | ritual paths and soul jars: prices, clicks and typing, sheet, Play, saves |
| `character-profiles.js` | character profiles: the menu, saved characters and newer builders, changes and take-backs, new builds, Spell-Like lists |
| `loaded-files.js` (`--part=1/4` ... `--part=4/4` side by side) | markup in every field of a save, a pack and a powers file shows as text, and pack formulas never run as code |
| `themes.js` | built-in themes, theme files, theme maker, readability |
| `tool-slots.js` | caster tool and belt tool slots: what fits, what works, sheet, exports, saves |
| `caster-tools.js` | Puppet hands and Rendering Diagnosis: powers by level, their numbers, where they show |
| `homebrew-gear.js` | gear to buy from a pack: price, daily uses, what is put into it, exports |
| `homebrew-groups.js` | groups of homebrew items: every built-in item has one, packs without groups, owned list, folds, search, old saves, phone width |
| `named-sigils.js` | named magic items as sigils: every one off and on again with name, price and effects unchanged; armor weight, max Dex, reach, range and damage type on other items; the add list, attacks, exports |
| `sigils.js` | sigils of the Gambit: two things in one slot, moving, swapping and taking off with the gold unchanged, attacks and AC, odd names, both ways of paying; nothing changes without the Gambit; phone width |
| `story.js` | Story tab, art, token, sheet page 5 |
| `gambit-races.js` | the greater shade and the Gambit racial traits: when offered, picks, prices, notes, exports |
| `race-points.js` | race points on every standard race: printed totals, on and off without a change, taking away and adding |
| `traits.js`, `race-feats.js` | Traits tab and trait effects; racial traits that grant feats |
| `gold-chart.js` | the gold by level chart beside the budget: hover, keyboard, tap, table values, class starting gold, automatic bonus progression, phone width |
| `inventory.js` | the inventory on phone and desktop: groups, amounts, price and weight, editing, worn or not, remove and Undo, an older save; every control on the Gear tab stays under the finger |
| `kits.js` | every gear kit at every level: priced, within wealth, body slots, proficiency; then amounts (plus, minus, typing, touch), add, swap, remove, undo, Plain mode, search, phone width |
| `item-text.js` | weapon and armor descriptions: every base item, special ability, kit item and sample build weapon has its text and is read back into the right parts; the links on the Gear tab and in the item maker; phone width |
| `item-tiers.js` | every tier of every item leads back to itself with its price and says what it does; the drop-down changes name, price, effect and description; older gear rows stay as they were; a wand's price follows its charges |
| `class-picks.js` | class choices at levels 1, 7, 12 and 20 for every class: nothing left open, nothing illegal for its level, alignment; revelations, focus powers, kineticist, favored enemies, spells known, pets |
| `rules-audit.js` | the rules checks behind CB39 to CB87, the gaps closed in v0.30 and v0.31 and the Elephant in the Room feats: racial, feat, armor and item bonuses, class features and skills, casting archetypes, prestige classes, three casters, companions, mounts |
| `sin-magic.js` | Hidden Sin Empire Specialist and the New Hidden Sin Empire Magic choice for all seven sins (slots, opposition schools, forbidden spells, Rulings), the spells and channel DCs of the Hidden Sin-Wizards campaign traits, options found under the book's own names |
| `table-issues.js` | the problems the table simulations logged: speed, feature text, weapon feats, phone width, class order, repeated feats, class AC and saves, Shield Focus, holy symbol, weapon proficiency, caster level, bombs, damage reduction, worn or in the pack, metal armor |
| `archetypes.js` | the Goliath Druid by hand (spell, wild shape, companion, domains), samples of every kind of archetype change, and every row of the archetype tables: archetype, spells, domains, companions, skills and feats exist and apply once |
| `archetype-powers.js` | powers that stand inside a longer archetype entry (deeds, performances, oath powers): each has a level and a text of its own and comes at that level; samples and daily uses by hand; lists to pick from stay choices |
| `background-skills.js` | background skills: ranks typed in one box, who pays, saves up to v0.47, rule on and off, Quick build, sheet, level-up panel, phone width |
| `familiar.js` | familiars against numbers worked out by hand, every class and archetype that gives one, improved familiars, the familiar adept, quick build |
| `phantoms.js` | every emotional focus, the phantom archetypes, the ready phantom builds at all 20 levels and their guides |
| `pets.js` | eidolon and phantom stat blocks against numbers worked out by hand, archetypes, quick build |
| `eidolons.js` | eidolon rules, defenses against the subtype texts, weapons, archetypes, every guide build at levels 1 to 20 with and without The Elephant in the Room, the guide pages at three widths |
| `wild-shape.js` | the character in animal, elemental, plant and vermin forms, uses a day, every archetype and shifter aspect, the card and the sheet |
| `skinshaper.js` | skinshaping by the book and with the Gambit rule: bonus types, one ability per list, every shape, the card, saves |
| `size.js` | every size from Fine to Colossal: armor, weapons, cost and weight, space and reach, growth, polymorph, the exports |
| `sources.js` | every exported row in all three export files starts with a readable Source line (63 characters: hand-filled Cavalier, multiclass, gestalt, mythic, Gambit homebrew, caster guide builds, every class at 12); `--show` prints the labels |
| `companion-cohort.js` | companion archetypes on the stat block (Warcat of Hidden Lightning God, requirements, clashes, advancement swaps), the picker, Leadership score and cohort limit, Make the cohort |
| `technology.js` | technology level: the section, presets, what every list leaves out, the five gun levels, gun prices, gun training in place of gunsmith, Rulings items, metals, kits and Quick build in every preset, phone width |
| `proficiencies.js` | proficiencies on the sheet and the one-page summary: classes, archetypes, races, traits, feats, Gambit and technology level guns, agreement with the attack rows for every class, phone width |
| `tactics.js` | automatic summary and tactics: every guide build path at three levels and every archetype without broken text, text follows choices, own text kept, older saves, Plain mode, exports |
| `clean-look.js` | the calm look: every campaign setting on its card once, the Start tab's drop-downs (shut at first, remembered, by keyboard), folds and "?", no long hint lost, five widths from 360 to 1920 px, the header clear of the Sheet button |
| `campaign.js` | campaign settings: first on the Start tab, kept by every way to start a character or load a preset, sample builds fitted to the Elephant in the Room, phone width |
| `favored-class.js` | the favored class follows the main class, one picked on purpose stays, older saves with a leftover Bard; racial bonuses: Use button, house rule list, single levels, totals, sheet, exports (`--show` prints the options that change a number) |
| `build-ranks.js` | rank graphs: every listed build has one with its own numbers, mouse and keyboard, contrast in every theme, on a phone |
| `feat-ranks.js` | every feat has stars: class guide first, then the ranking by class and overall; order, keywords, mythic feats, The Elephant in the Room, plain mode |
| `build-order.js` | every list of tested builds runs from the highest score down: classes, Quick build, play styles, gestalt; guides' plans by stars; computer and phone width |
| `nested-choices.js` | choices that belong to another one stand indented below it (card, sheet, level-up panel); no row lost or doubled for any archetype |
| `popups.js` | pop-up windows: a click beside each closes it, a click or text selection in it doesn't, Esc, focus; the guide's title box, level bar and cover at six window sizes |
| `build-guides.js` | build guides: every guide opens, no empty number or broken text, parts cover 1 to 20, race costs add up, keyboard and print; nothing is unpacked before a guide is opened |
| `character-guides.js` | guides of a character's builds: every build has one, its feats stand at the level the plan takes them, it opens, fits, and changes nothing |
| `companion-guides.js` | the guide made for one character's animal: who sees it, "Use this build" at all 20 levels, the comparison, the guide on small and big screens |
| `companion-builds.js` | the animal guides for every class: each ready build at every level (legal feats, raises, spells the class has by then, both with and without The Elephant in the Room), who sees which build, the guides at three widths; animals that change at their growth step, mindless vermin |
| `play-styles.js` (third argument `0/3`, `1/3`, `2/3` to split it) | the 31 play styles: every listed build exists, is strong (top quarter) or a fun pick with its reason, and builds in one click; ready-made builds at every level; the weapon a plan names |
| `quick-plans.js` | Quick build makes plans as written: shields, named gear, natural attacks, animals and packs, class picks; kits of two builds don't mix |
| `creatures-party.js` (`--count=12 --from=1 --part=1/4`) | random characters with as many creatures as fit (companion, familiar, eidolon, phantom, drake, servant, cohort), each with a ready build of its guides, through every tab, the exports, a short code, saves and levels 1 to 20 |
| `gambit-party.js` (`--count=12 --from=1 --part=1/4`) | everything of the Gambit table on one character: numbers worked out a second time from the rules, then random characters through every tab, saves, levels 1 to 20 and the exports |
| `languages.js` (`<page> 3000` for the number of made-up characters) | languages: every race against a table written by hand, made-up characters against a sum worked out apart, single rules, the card, sheet and exports |
| `start.js` | the start before the whole page has been read: nothing is unpacked for six kinds of characters, missing texts and early clicks wait, no reload loop, every packed text can be read |
| `storage.js` | an empty storage although a character is kept: nothing is written over it, and the page starts again |
| `editions.js` (`<normal page> <light page>`) | both editions side by side: every packed text, saves and short codes back and forth, one browser that opens both |
| `safe-start.js` | every class and ready-made build opens as the first character of a page (no rule may need an earlier calculation), and one that fails is kept (v0.48.1) |
| `safe-steps.js` | a rule that fails while a character is changed: the step is undone, the page goes on |
| `monkey.js` (`--count=80 --steps=400 --from=100 --part=1/4`) | random clicks, picks and entries on odd characters, everywhere: no error, no empty screen. Another `--from` gives other characters |
| `roll20-embed-start.js` | the copy inside Roll20, before anything is drawn: a sheet of every class can be read |
| `roll20-late-helper.js` | a kept character's Roll20 link is picked up also when Chrome adds the helper after the builder has started (v0.52) |
| `build-faults.js` | the faults found while writing the build guides (v0.48): prestige entry, feats and ranks that stay when the level goes up, uses a day, eidolon points |
| `disguise.js` | The Disguise build Rodger at six levels and the rules it leans on: seance boon, luck, kits, No Name, requirements, archetypes of two classes |
| `off-list-builds.js` | builds that left the lists (`off-list-builds.json` names them): a character that follows one still opens with its whole plan; no button or label for them is left |
| `class-builds.js` (third argument as `play-styles.js`) | the suggested builds of each class: found, strong and fun in balance, legal and within wealth at five levels, corrected guide plans, old saves keep a plan that is no longer suggested |
| `gestalt-builds.js` (third argument: a slice such as `0/3` of the builds, after the screenshot prefix) | the suggested gestalt builds: hidden while the switch is off, listed under both classes, made in one click, saved and opened again; each one legal and within its wealth at levels 1, 5, 8, 12, 16 and 20 |
| `shared-features.js` | features two classes share count once with gestalt (track, trapfinding, bardic knowledge...), one ki pool with the vows' points, monk and shifter AC; a plan built at 6th level keeps its later feats |
| `feat-repeats.js` | feats that can be taken more than once (34-feat-repeats.js): how often by their text, no warning on allowed copies, a warning on the others, both feat lists |
| `feat-list.js` | the Feats tab at 320 to 780 px (read, move, clear, choose, nothing wider than the screen), the free feats switch, and every feat with a choice inside: each choice has its text and can be written into the feat and read again |
| `class-exceptions.js` | feat requirements met another way, picks and features an archetype gives or takes, picks from "Extra ..." feats, rage and pool switches, flurry rows, companion's amulet |
| `attack-rows.js` | what feats and class states do to an attack row (Manyshot, Dragon Style, bane, furious, fast bombs, bigger weapons), armor proficiency in mithral, the Gambit check and Elephant in the Room feats |
| `spell-names.js` | the spell lookup, however a name is written; every spell of every list opens from the Spells tab, the sheet and Play and is whole in the exports; spells given by bloodlines, domains, mysteries, patrons and archetypes; old saves |
| `ability-folds.js` | Class & levels for every class, school, bloodline and domain: nothing cut off, every ability opens onto its text and stays open, class features link to their rules |
| `third-party.js` | the third-party switch: what it hides and shows, old saves; the Street Magician at every level for both rogues |
| `weird.js` (`--count=60 --from=100` for more and other characters, `--part=1/4` ... side by side) | unusual characters: faults found before, numbers worked out by hand, and random ones (`weird-maker.js`) through every tab and export, opened again in a new page |
| `narrow-screen.js` | every tab for seven characters at 400 pixels: nothing wider than the screen or squeezed; search lists of feat slots that take only certain feats; Elephant in the Room and third-party labels |
| `suggest.js` | touch screens: the list under every kind of search box is solid and lies between the box and the keyboard (as in the app and as in a phone's browser), picks, own text, feat boxes; with a mouse the browser's list stays |
| `quick-fill.js` | Quick build leaves nothing illegal or open for every class, the fill buttons, level-up panel, hit point methods, class switching, calculation speed |
| `buffs.js`, `buffs-roll20.js` | every buff's effects, stacking, switching off, search and keyboard, hit points; the layer for a Roll20 sheet against the sheet's own sums, every class |
| `core-classes.js`, `other-classes.js`, `other-class-states.js` | class powers, options, bonus feats and Play switches of core and base classes; of hybrid, occult, unchained, vigilante and prestige classes and every archetype |
| `class-faults.js` | abilities that were missing or miscounted when the builder's characters were played on a virtual table: uses, armor class, attack rows, mounts, choices that must survive saving |
| `missing-options.js` | familiar archetypes, oaths, vows, masterpieces, NPC classes, optional rules, variant multiclassing, drakes, deities, left-out items |
| `feats-races-gear.js` | feat, trait, racial and item bonuses, picks inside them, Play switches, prerequisites |
| `natural-attacks.js`, `shifter-forms.js`, `companion-master.js`, `hybrid-occult.js`, `bloodrager-bloodlines.js` | natural attacks by source; rare shifter shapes; what a master's features give a companion; hybrid and occult archetypes |
| `occult-rules.js` | occult class rules: kineticist talents by element, element chosen again and the Extra Wild Talent limits; occultist spells by school; psychic amplifications; shaman hexes and spirits of the Unsworn Shaman; Vox and Veiled Illusionist spells |
| `sheet-phone.js` | the sheet at 340 to 600 px (nothing cut off or out of its box), the hint bar's X, paper layout for wide screens and print |
| `sheet-uses.js` | "Abilities to use": each thing once with boxes and text for every class, ticking, New day, print, phone |
| `resources.js`, `exports.js` | uses per day against numbers worked out by hand; that they, creatures, ranges and picks reach the export files |
| `feat-moves.js`, `feat-extras.js`, `feat-eitr.js`, `tab-clear.js` | Feats tab moves, custom and bought feats, Elephant in the Room feats, Clear this tab |

The Roll20 Helper has its own tests next to it (project files `roll20-helper/<version>/tests/`, `send.js <helper folder> <page>` loads the extension in Chrome against a mock Roll20 game).

**Numbers to compare between versions** (run.js): 0 page errors; every tab renders for every class; the full sample builds match their guides except Brannoc and Nix at 20th level (the pale green ioun stone's competence bonus, listed with the reason in `GUIDE_OFF`); build paths clean as written: 607 of 669 (the rest have feats that a class choice gives, or slips of the guide); after Quick build all are. Reviewed exceptions stand in lists at the top of `run.js` and `guide-plans.js` with their reason; `run.js` fails when one of its own changes. A change in any of these numbers is either a fix to note in CHANGELOG.md or a bug.

The MathFinder (OGL) edition fails `race-feats.js` on one scrubbed trait id; that is a test-data name, not a builder fault.
