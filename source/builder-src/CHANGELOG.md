# Character builder: what each version added

Newest first. Developer notes written when each version was made: file names, data fields and save-format changes. For how to build, test and release the current version, see README.md and RELEASE.md.

## v0.63 (feat slots as rune stones)
REV 64, no migration step, no new save field; same rules data as v0.58. Roll20 Helper 0.6.22 (only the page in it changed).

- **The Feats tab shows every slot as a stone** (`71-feat-stones.js`): the colour is the feat's stars, the rune its kind, the name stands below. A click on an empty slot lists the feats that fit, best first; a click on a filled one shows what the feat does and everything that can be changed. Feats move by dragging or with the Move button.
- "Plain list" at the foot of the tab is the old look (`PREFS.gemFeats` false, kept per browser). The older feat tests use it.
- Only the purple stones are in the page, the browser paints the other colours when they are first shown (`71-stone-paint.js`). Pictures and fonts are put to use the first time the tab opens, never for the start.
- After a change in `stone-art/` run `python3 -I stone-art/build_css.py`, which writes them into template.html. Test `feat-stones.js <page> a|b|c`.

## v0.62 (spell slots, size rules, plain Roll20 sheet)
REV 63, no migration step. New save fields, each written only when used: `ownSlots` (domain and spirit slots), `fullArmor` on an item, `used['sp2#0']` for a spent slot (an older count becomes marks on the first slots). Same rules data as v0.58. Roll20 Helper 0.6.21.

### Prepared spells, slot by slot
- **Prepared casters fill their slots one by one**, move spells between them, add metamagic, and tick off the spell they cast; a Pearl of Power shows what it can bring back (`69-spell-slots.js`, explained at its top; test `spell-slots.js`).
- A save DC goes by the spell's own level, not its slot's, unless it is heightened. This changes numbers on sheets and exports with metamagic.

### Size counts everywhere
- **`31-size.js` has every size rule**: half the armor bonus for Tiny and smaller creatures (a tick on the item restores it), cost and weight of gear, weapon dice from the official chart, weapons made for another size, space and reach, Climb and Swim with Dexterity, polymorph on small and large bodies. Test `size.js`.
- Old characters of Tiny size open with a lower AC.

### Gambit skinshaper
- **The form is always on** from druid level 4: `formNow()` (37-wild-shape.js) gives the form being worked out, otherwise the one that is always on (`skinAlways()`). Read that, not `FORM`. "Out of skinshaping" on the Play screen leaves it, at the table only.

### The Roll20 sheet reads like one written by hand
- Short sources, no advice, no builder talk; the rule for new texts is at the top of `83-sources.js` and `plain-sheet.js` checks it. The automatic summary and tactics stay in the builder.
- A linked sheet takes the new wording once when a newer builder opens it (`lkOpen()`); text typed on Roll20 stays. Helper test `old-words.js`.

### Buffs
- The buff search knows Blend, Blend with Surroundings and Chameleon Stride.

## v0.61 (every feat ranked, racial trait choices)
REV 62, no migration step, one new save field (`daySpell`, '' = none); same rules data as v0.58. Roll20 Helper 0.6.20.

### Build lists
- **A class sees only the gestalt builds it is part of.** The list went by `classRoot()`, which is for the rule "one version of a class per character", so samurai and cavalier, ninja and rogue, antipaladin and paladin shared one. It goes by `classItself()` (12-classes.js) now; only chained and unchained still share a list.
- **The graph button stands beside "Guide"**, in the last cell of the row, in all three lists of tested builds: under the name it broke up the text on a phone. The gestalt list has a heading row, so it stacks on a phone like the other two (`stackTables()`).

### Every feat has stars
- **The ranking of the Ultimate Feat Guide v2.0** (all 3,445 feats, 162 mythic ones, 10 of The Elephant in the Room) is in the page: `26-feat-ranks.js`, data `26-feat-ranks-data.js` written by `tools/feat_ranks.py`.
  `rating('feat', n)` takes a class guide's stars first, then the ranking's stars for the character's classes, then the overall ones. `guideRating()` is the old function, for the companions' feat lists and whatever must stay with the guides.
- Among feats with equal stars the better place in the ranking goes first (`listScore()`, 25-ratings.js); they went by name before. What Quick build fills in goes by the guides' stars alone, so the tested builds are the same as in v0.60. The search of the Feats tab also finds keywords ("trip", "extra attack").
- Mythic feats show their stars and are listed best first. Plain mode shows none of this.
- Test `feat-ranks.js`.

### Racial traits with a choice
- Camouflage's terrain and about 25 more: `19-race-trait-choices.js`, a row for each trait. Energy Resistance, Improved Resistance and Elemental Immunity of the race builder count in the numbers.

### Fallow's Occult Focus
- **The spell of the day on the Spells tab**: with the boon and the racial trait, pick any 1st or 2nd level spell of any class list, cast it once for free and with the character's own spell slots (`69-occult-focus.js`, test `occult-focus.js`).
  A spell's level is the average of the full casters' lists; the other lists count only when no full caster has it.

### Gambit skinshaper
- She can keep her own size, which is the default (`houseSizes()`, 37-skinshaper.js). Damage dice by class of a Tiny character are a step below Small (`TINY_DICE`); they counted as Medium.

### The Roll20 cover never shows a blank character
- A cover that was opened before its sheet was linked stayed on the blank bard the page starts with after the link was made in the builder's own tab. It now opens the linked character at once: the `linkEvent` message counts for an unlinked cover too, and picks the sheet again (`lkPickOwn()`, 89-roll20-link.js).
- No character shows inside Roll20 until the linked one is open: `body.unlinked` hides every screen and `#embedNone` (89-roll20-views.js) says why, with a button to read the sheet. "Link to Roll20" there reads its own sheet instead of failing.
- An old "Link it" question could replace a link made in the meantime with a character read from the sheet alone. The helper now refuses (`linkNew`, code `linked`), and the page opens the character that is linked.
- `lkPick()` has turns: when a sheet is picked again while it is being read, only the last one goes on.
- Helper test `linked-since.js`.

## v0.60 (calmer Start tab, strongest builds first, shared features)
REV 61, no migration step, no new save field; same rules data as v0.58.

### Strongest builds first

- **Every list of tested builds runs from the highest score down** (`strongestFirst()`, 53-build-ranks.js): play styles, a class's builds, gestalt builds. The gestalt list put all "strong" ones before all "fun" ones and the builds of both your classes on top, so a 68 could stand under a 49; those of your two classes are only marked now.
- **The score stands beside the name** in the class and gestalt lists and in Quick build's list of plans (`scoreText()`). It is the one over levels 5 to 20; the graph button shows each level.
- Plans of the guides that were never tested have no score: they follow, best rated first.

### The Start tab in drop-downs
- **Campaign settings** are four drop-downs by kind: House rules and other publishers, Variant and optional rules (Gestalt and Mythic are here now, beside the optional official rules), What the lists show, Technology level. Options are boxes to tick (`TICK`; the switch look is gone). A shut line names what is on.
- **Character**: wealth stands with name, level and alignment, the second class of a gestalt too (`secondClass()`). The class buttons stand by kind of book (`CLASS_GROUPS`).
- **Ready-made builds** (a profile's builds, gestalt, class, play style) and **Guide** (the class guide, build focus, the Elephant in the Room) are two cards of drop-downs, made with `section()`.
- The step card names the open steps as links; the overview and the advice are in a fold.
- What is open is remembered in this browser (`PREFS.folds`), a new field of the preferences, not of a character. `reveal()` opens the folds around what a link or "/" goes to.
- Tests: `clean-look.js` has the drop-downs; helper `open-folds.js`.

### Features two classes share, prestige classes, later feats

- **Gestalt, a feature both sides have** now counts once, at the faster side's rate, for every class feature: `sharedFx()` (30-calc.js) beside `fasterSide()`. Track, trapfinding, trap sense,
  danger sense, well-versed, bardic knowledge and poison resistance were added up. Effects carry `cls` and `feat`; a class module's own `effects()` gives `feat` itself. Shared uses per day: `sharePools()` (82-resources.js).
- **Ki** of several classes is one pool: their levels together (gestalt: the faster side), with one ability modifier. Monk and ninja, Student of Perfection and the like had two pools.
- **Monk vows** add their ki to the pool. The number stood beside the vow only.
- **Shifter's defensive instinct** doesn't stack with the monk's AC bonus, as its text says (`notMonk` in CLASS_AC).
- **Prestige requirements** that the data had lost: Hidden Arcane Lord of Hidden Wizard Nation, Hidden Tarot Reader, MathFinder Field Agent, Mystery Cultist (`more` in ENTRY_ROWS).
- **Quick build below 20th level** puts the plan's own feats into the slots of levels to come (`laterPlanFeats()`), bonus and teamwork feats too, and names the weapon of Weapon Focus and its kin there (`nameWeapons()`).
- Guides corrected: The Heron and the Bear, The Answer Is Upstairs, Nine Steps of Smoke.
- New test `shared-features.js`.

## v0.59 (gestalt builds)
REV 60, no migration step, no new save field; same rules data as v0.58.

### Gestalt builds

- **Suggested gestalt builds** (53-gestalt.js, data in 53-gestalt-data.js, written by tools/gestalt_builds.py): full characters of two classes to 20th level, on a card of the Start tab that is there only while Gestalt is on. Stored once, listed under both classes. 323 builds (169 strong, 154 fun) out of 454 candidates, each simulated at 5, 8, 12, 16 and 20.
- **Build guides**: one for each of the 323, shared by both classes, and 143 of the 813 one-class guides renewed (73 with corrected sentences). build-guides.json has 1,148 records.
- **Feats of later levels that need skill ranks** (Discordant Voice, Spell Perfection, Trick Riding) stay in a plan built at a low level. They were left out because the
  ranks were counted at today's level; while `atFullLevel()` looks ahead (`PLAN_FROM`), a skill at its maximum is taken to stay there. One-class plans had the same fault.
- **Starting gold** of a 1st-level gestalt character is that of the richer of its two classes (`purseClass()`).
- **Quick build makes both sides**: `bp.classes2` in `fromBuildPath()`; archetypes, class choices, alignment, deity and skills look at `plannedClasses()`, the classes of both sides. One-class plans leave the Gestalt switch as it was.
- **Gear of two classes**: armor that lets every casting side cast (`castingArmor()`), a shield only when both can (`castsWithShield()`), the kit of the plan's own side (`kit`).
- **Sneak attack** of both gestalt sides was added up. The rule lets a feature both classes have go at the rate of the faster one, so the better side counts (`fasterSide()`, 30-calc.js); feats and items still add.
- The same for companion, familiar and monk levels, Nimble, and levels that count as fighter levels (`sharedSum()`): a druid beside a ranger had a companion of twice its level. Levels on one side still stack.
- **Archetypes** take away the features of their own class only (`replacedBy(feature, cls)`, and `ofClass()` around a class's own rules): a Zen Archer's "replaces bonus feats" also took the fighter's.
- Quick build buys the second weapon of a ranger with the two-weapon style, and no agile weapon that Dexterity can't swing.
- Fixed: Quick build stopped with an error for a cleric who fights unarmed (`quickDeity()`).
- A Steelblood casts in heavy armor with gestalt too; Snakebite Striker, Nature Fang, Greensting Slayer and Zealot add their sneak attack to the other side's, as their texts say; a shaman's Witch Hex isn't filled with a hex the shaman has.
- **Order of the Star**: half the cavalier levels count for the dice and DC of channel energy and lay on hands. **Gravewalker** keeps the patron and replaces only the five spells its text names. A **spellslinger** is asked for four opposition schools. An **eldritch scion** with another bloodline beside it gets a warning.
- **Dexterity to a bullet's damage** counts once, however many features give it (`classWeaponMods()`): gun training and Crack Shot added it twice.
- **Archetypes of the barbarian** change the unchained barbarian's numbers too (39-borrowed-features.js); a savage technologist's rage raises Dexterity for both. The rage of the other archetypes stays the unchained one.
- **Quick build** gives an eidolon or phantom the character's teamwork feats it qualifies for, up to half of its feats (`quickPetTeamwork()`); no keen rapier for an Inspired Blade, whose training already widens the critical range; no Focused Burn without bombs.
- **Dervish Dance** makes the scimitar a piercing weapon for class features as well (`piercingFinesse()`): precise strike, swashbuckler weapon training. A gestalt **kensai** wears a haramaki, the armor without spell failure.
- A **psychokineticist** adds Wisdom to blasts, and Wisdom is also the limit of burn; a **dark elementalist** adds Intelligence, holds 3 points of burn at most and gets no ability bonuses from elemental overflow. No Greater Link for a synthesist.
- Quick build: a prerequisite added for a feat that finds no slot is taken out again (`planRepair()`): The Shadow Stalker has Combat Reflexes at every level.
- New test `gestalt-builds.js`.

## v0.58 (class and archetype faults, archetype powers on their own, plans read whole, Legacy builds removed)
REV 59, no migration step; same rules data as v0.57. New class picks are saved like all others (`C.choices`).

### Class and archetype faults
New class picks are saved like all others (`C.choices`): `Magus.mastered`, `Barbarian.pit`, `Kineticist.metakinetic`, `Psychic.remade`, `Sacred Sentinel.renewed`.

- **Daily uses**: Shadow Call ("levels attained beyond 4th" is read right, 81-uses-text.js); **Wild Link** of the Green Faith Acolyte gives wild shape more uses and a higher level, and wild shape itself to one without it (`wildLink()`, 37-wild-shape.js); **Renewed Bonds** of the Sacred Sentinel count for smite evil, challenge or blessings and the divine bond (new 35-prestige-levels.js: a prestige class whose levels count for a feature of another class is one row there). Who has two such classes picks one.
- **Crossblooded** sorcerers have only the powers they chose; those of the second bloodline were counted from the choice again (`counted` on a pick).
- **Armor class**: Eldritch Armor (Esoteric Knight), Quarterstaff Defense (Staff Magus, with the staff first on the Attacks table), Shield-Hand (Strong-Side Boxer: always on, off with an off-hand or two-handed attack; it was a Play switch). Where the weapon in hand decides, the other case is a situational line.
- **Attack rows** (`WEAPON_BONUS`, 33-class-attacks.js, has `atk`, `grow` and `when` now): Lethal Grace, Fist of the Avenger, Savage Hurl, Butterfly's Kiss, Deadly Rhythm. Savage Hurl took its Strength from the calculation before, so a character just opened could show another one's.
- **Choices** that could not be made: Maneuver Mastery (a pick inside the arcana), Pit Fighter (both barbarians), Metakinetic Master, Remade Self (Fly, Haste and Heroism count). The suggested builds that have them name what they take (`PLAN_PICKS`).
- **Mounts**: a Steed Lord's noble steed grows, with measured gait and rider's bond; the Asavir's blessings have their names, and the janni's roll-twice is there.
- New test `class-faults.js`.

### Archetype powers on their own
The rules data gets it on every build, code-only builds too.

- **489 powers of 181 archetypes** that stood only inside a longer text (deeds, bardic performances, raging songs, oath powers, revelations an oracle must take, black blade and phantom blade powers...) are features of their own, each with its level and text: class table, sheet, level-up panel, search, tactics and every export. New `archetype_powers.py`, run by `page_data.settle()`; it adds to `abil` and `gives` and keeps the new names in `split`.
- Not split: lists the player picks from, effects of one single power, and what a homunculus or phantom has (on its own card). The tables in that file say which.
- Where an entry only said "gains the following deeds", the class's own feature keeps its line and text.
- **Daily uses** of 33 of these powers are counted now (Loyal Oath, Fade from Memory, Unravel...). Rows in `ARCH_POOL` (82-resources.js) where the text can't be read right.
- Gone from the list of features: the columns of the Mirror Witch's table, the heading "Black Blade Ability Descriptions", and all four animals of a Wildsoul at once (the one picked still stands there).
- New test `archetype-powers.js`.

### Plans read whole
The guides were right; `fromBuildPath()` (50-templates.js) dropped pieces of their plans.

- **Level lines**: "Weapon Focus (sawtooth sabre) (bonus) from fighter", "Stunning Fist and Dodge (bonus)" and lines that start "Monk (Unchained) 2:" lost their feats (`pathFeats()`). 34 of 669 plans come out closer to their guide, 26 more feats as written, none fewer.
- **Race**: a plan with a prestige class that writes "(human)" at a feat and offers a human is built as one, else that feat has no slot (the ninja and rogue shadowdancers).
- **Skill ranks for a prestige class** follow the reviewed requirements ("5 ranks in all in Linguistics or Knowledge") and train the skills the plan's level lines name (`entrySkillPicks()`, 92-quick-skills.js).
- Every prestige plan qualifies for its class now; `PLAN_OFF` in `tests/guide-plans.js` is empty, and the test checks four plans feat by feat.

### Legacy builds removed
- **The 514 "Legacy" builds and their button are gone** from the class lists and the play styles, and the search no longer finds them. Removed: 53-legacy.js, 53-legacy-data.js, tools/legacy_builds.js, `legacy-builds.js`, `--legacy` of tools/check_plans.js, the `note` of a listed build.
- **Characters made from one stay whole**: their plan is a guide's build path or a row in 53-workshop-data.js, and those stay. After a new cut of the lists, leave the rows of builds that drop out where they are and add their names to `tests/off-list-builds.json`.
- 231 of the 514 are still suggested on another list. "Every class, every plan" on the Start tab shows every build path of the guides, as before.
- New test `off-list-builds.js`.

## v0.57 (a calmer look, named sigils, faults a review found)
REV 58, no migration step, no new save field; same rules data as v0.56.1.

### A calmer look
- **Campaign settings** are two columns of switches with one short sentence each; the explanation is behind "?". Optional official rules and Technology level open in place. New `settingRow()`, `settingFold()`, `helpBtn()`, `helpText()` in 65-ui-kit.js; what is open is remembered while the page is (`HELP_OPEN`, instead of `TECH_UI`). Gestalt and Mythic use the same lines.
- **Long hints fold** behind a "?" beside the card's heading (`foldHints()`), on every tab.
- **The step card** is shorter: what the guide rates stands side by side, "Clear this tab" is a quiet button in it, the overview on the Start tab is a grid.
- **Skills** in two columns on a wide screen, without the columns no class fills; **spell levels** side by side; a **ruling** has its boxes beside it; **extra powers** open on a click; "How traits work" is folded; the builds of a character profile are neutral boxes, shut while the open character isn't theirs.
- **Header**: the theme menu and the frustration note are in "More", so nothing lies under the Sheet button any more.
- Labels are tinted in the theme's colours, notes have a coloured edge instead of a coloured box. The paper sheet is as it was.
- New test `clean-look.js`.

### Named magic armor and weapons as sigils (Gambit)
- **Celestial Armor, Flame Tongue and 600 others are sigils** (new 56-sigils-named.js) that go onto any masterwork armor, shield or weapon. All they do goes along as a change against the plain item they are made on: Celestial Armor turns full plate into medium armor with +6 max Dex, Spine Flail adds 5 ft. of reach to any weapon. The row is then called "+3 full plate (Celestial Armor sigil)", taken off "Celestial Armor sigil"; back on its own base it is "Celestial Armor" again. Everything is read from the name, so older characters are as they were.
- Armor changes are worked out from the item's record. Weapon changes are a table by hand, `NAMED_WEAPON`; what the 400 or so items are made on that the rules data doesn't say is `NAMED_BASE`. New named items need a line there.
- `weaponOf()` gives the changed weapon, so finesse, damage dice, range and the exports follow. Reach, range and what works only at times are lines beside the attack.
- Only the plus and abilities of a named sigil can go up; more abilities can be added. Artifacts, ammunition and items without a price take or are none.
- Fixed: shield sigils taken off were worth 0 gp; an item of cold iron, silver or darkwood lost its "masterwork" with its sigils and took none after that (`armsQuote()` leaves the word out only for materials that are always masterwork). Lamellar (steel) and other armor with brackets in its name now gives its AC.

### Faults a review found
- **Prestige classes** say what is missing: every requirement is a check with an answer (new 35-prestige-entry.js: base attack, feats, ranks, casting, languages, alignment...). The class stays selected; the Class tab lists what is missing under the level, the steps and Rulings name it. Quick build takes care of what the class of its plan asks for: patron, alignment, languages (with a rank in Linguistics where no other place is open), and a feat that stood before "5 ranks in ..." in a plan is no longer lost (`fromBuildPath`).
- **Quick build** starts every plan with an attack: a gunslinger, and archetypes with Gunsmith, get their free battered gun with the kit (`startingGun()`, 67-kits.js); others a weapon they can pay for. The Gear step says when there is no attack on the sheet.
- **Two tabs** of the builder no longer write over each other (new 86-two-tabs.js).
- **Armor and shields without proficiency**: the check penalty is on attack rolls and combat maneuvers (`R.acpAttack`). Foundry takes it off by itself, so its file leaves it out (`fvUntrained()`); the file also knows armor proficiency from feats now.
- **Ranged weapons** set to "two hands" add Strength once, not 1.5 times.
- **Point buy** over the budget is a mistake in Rulings and in the Abilities step (`pointBuyNow()`). Six scores in brackets in a plan are read as the ones bought.
- **Spells of another class**, or in a row too low for them, are marked (new 69-spells-off-list.js).
- **Skill ranks** are whole numbers from 0 up, in old saves too (`wholeRanks()`).
- **Tests**: `run.js`, `roll20.js`, `homebrew.js`, `homebrew-maker.js`, `feat-eitr.js`, `feat-extras.js`, `feat-moves.js` and `tab-clear.js` only printed what they found; now they check it and exit 1. New: `guide-plans.js`, `prestige-entry.js`, `rule-warnings.js`, `two-tabs.js`.

## v0.56.1 (sin magic, campaign traits, names as printed)
REV 57, no migration step; same rules data as v0.55. Two versions were made from v0.55 under the number v0.56; this one joins them. The part below was made for a Rise of the Hidden Sin-Wizards campaign.

### Sin magic
- **Hidden Sin Empire Specialist works now** (new 62-sin-magic.js; it was text only): two extra spell slots of the sin's school per spell level instead of one, both for the same spell, and the two opposition schools come with the sin. Their spells can't be prepared, and the spell list says why. With the feat New Hidden Sin Empire Magic one of the two can be chosen.
- `oppSchools()` answers which schools are opposed; nothing reads `C.opp` for it any more. A character saved with other opposition schools keeps them in the save and gets a line on the Rulings tab.
- Quick fill prepares the pair of school spells. "Hidden Sin Empire specialization" is understood as a prerequisite.

### Traits
- **Student of Faith, Sacred Conduit, Eager Performer and Outlander (Lore Seeker, Missionary)** count (new 73-trait-spells.js): channel DC, and caster level or DC of the three spells chosen on the Traits tab. Also in Roll20 and Foundry exports. The picks are `C.traits[i].spell`, `spell2`, `spell3`; all optional.
- **Improved Channel** raised no DC until now; it adds its 2.

### Names
- An option whose name this builder changed is found by its printed name too, in search and in every picker (`rulesName()`, 19-renamed.js). It is still shown under the builder's name.
- New test `sin-magic.js`.

## v0.56 (sigils, the sheet on a phone)
REV 56, no migration step, no new save field; same rules data as v0.53.

### Sigils of the Gambit
- **Only with the Gambit rules on** (new 56-sigils.js). Cloak of Resistance and the belts and headbands that raise ability scores are sigils: they lie on top of what is worn in their slot, one per slot. The gear rows are the same as before; `isSigil()` reads it from the name, so older characters need no change. `wornSlot()` calls their place "sigil belt", so quick fill, plans and quick build leave the item under them alone. In the equipment slots `slotTakes()` says what still fits.
- **Weapons, armor and shields**: the editing menu of the inventory has a Sigils line: plus, abilities, move to another weapon, swap, take off. Sigils taken off are a row named "Weapon sigils (+1 keen)", read back from its name. What was paid moves along (`how` becomes "custom" where the two rows were paid for differently). Only masterwork takes them; magic weapons and armor with a name of their own take none.
- Prices are those of the normal magic items.
- Sigils taken off a shield have their price, and an item of cold iron, silver and the like stays masterwork without them.

### The character sheet on a phone
- **One column at a readable size** when the sheet is under 600 px wide, instead of the paper page made small, which ran off the right edge at 360 px (`@container sheet` in template.html). Wide screens and print are as before.
- **The hint bar has an X** (`toggleSheetBar()` in 78-sheet.js, `PREFS.noSheetBar`): it stays away until brought back from the end of the sheet, where Print is then too. On a phone the bar scrolls away with the page.
- Under 1200 px "Close sheet" is a strip under the sheet and no longer lies over it.
- New test `sheet-phone.js`.

### Tiny Shadeborne
- Shadeborne qualify for the Tiny size in the race builder, at its usual 4 RP (house rule). A type in `GAMBIT_RACES` lists such sizes in `sizes` (22-gambit-races.js); the size row on the Race tab reads it.

### Soul kinds
- Bring The Market never swaps an item for itself.

### Feats tab on a phone
No migration step; `PREFS.eitrFree` is optional.
- **One line per feat under 800 px** (new 71-feat-list.js): slot, name, whether it is allowed. A tap opens it: what the feat does, then move, clear, prices and the rest. Wide screens keep the table (`featTable()` in 70-views.js).
- **The free Elephant in the Room feats are hidden**, on every screen, behind one line with Show/Hide. They count as before.
- "Read it all" beside a feat in the list while typing, on touch screens, so a feat can be read before it is taken.

### Feats with a choice inside
- **A drop-down with the text of every choice** (new 34-feat-choices.js, `FEAT_CHOICES`): Totem Beast and about 130 other feats that only described their choice before (animal focuses, blessings, ranger traps, totem spirits, planes...). It opens by itself when such a feat is taken, and can be searched; the choice is written into the feat's name ("Totem Beast (Bull)"), as the older choices (`FEAT_PICKS`) are. The rules panel lists all choices too.
- Only choices that change numbers (`FEAT_PICKS`) are asked for on the step card. A feat whose list is empty for a character (Master Craftsman without a Craft skill) has a box to type in.
- Totem Beast and Victory Through Unity show the text of an aspect that has no number rows (Mouse, Wolf).
- New test `feat-list.js`.

## v0.55 (equipment slots, a light edition for slow computers)
REV 55, no migration step, no new save field; same rules data as v0.53. Every version now has two pages from one source, the normal and the light one.

### Equipment slots
- **"Worn and held" has a figure with the 16 slots of the body** (new 70-gear-slots.js). Pointing at a slot, or a tap, shows what is in it; from there it is taken off, put on again, or filled from a list of what fits. Two items in one slot are marked; the numbers still count both. The items' slots are written in some 30 ways in the rules data; `placesOf()` reads them, and `wornSlot()` (quick fill, plans) uses it too.
- **The Gambit tool slots are in the same picture**: `toolSlotCard()` is `toolSlotControls()` now, shown in the box of a tool slot.
- **"What your magic items change"** (new 70-gear-changes.js): every number without and with them, and what each item does alone. Magic weapons and armor count against the plain ones.
- `fxSummary()` writes "AC" and "Fortitude" instead of the short names, and the condition of a bonus.
- New test `gear-slots.js`.

### Light edition
- **An edition for slow computers** from the same source: `assemble.py`/`splice.py --light`. Same rules, screens, saves and codes; `LIGHT` in 00-core.js, `quick()` in 00-blocks.js, `Blocks(light)` in pack_lib.py. The version line, the title and frustration notes say "light".
- Both editions: the page pattern is on a layer of its own (scrolling draws a tenth of what it did, the same picture), and inside Roll20 the start no longer waits for the whole page.
- New test `editions.js`.

## v0.54 (guides for a character's builds, tool slots, smaller and quicker)
REV 54, no migration step; same rules data as v0.53.

### Feats that can be taken more than once
- A playtester was warned about feats that may be repeated. What a feat's text says about it is read in one place now (new 34-feat-repeats.js, `featAgain()`): also "twice", "up to three times", "a second time", and lines in the benefit instead of under "Special" (30 feats more). An Elephant in the Room version that leaves the line out (Extra Rogue Talent, Elemental Spell) follows the original feat.
- **The feat lists offer such a feat again**: "you have it, can be taken again" under a feat box, "Take again" in the ranked list, also when a copy names a choice (Weapon Focus). A feat with a limit is flagged once it is passed. A copy a race or class gives doesn't block another one.
- No save field, no migration. New test `feat-repeats.js`.

### Tool slots of the Gambit
No migration step; `C.toolSlots` is optional.
- **One caster tool slot, one belt tool slot** (new 56-homebrew-slots.js), as a card on the Gear tab and a line on the sheet. Of several caster tools the one in the slot works; the others are carried and their powers, attacks and spells wait (`hbInUse()`). A Chemist Belt, combat pouch or specialty belt makes two belt slots for one kind of item.
- Pack items have a `slot` ("caster tool", "belt tool") and a belt has `belt`. A belt tool without a slot is on the Rulings tab.
- **Puppet hands and Rendering Diagnosis cost 0 gp, and the price can be changed on the Gear tab** (`price_open` in the pack, kept in `C.homebrew[id].price`). It comes off the gold (`hbBought()`); an emptied box is the pack's price again.
- New test `tool-slots.js`.

### One box for one ability
- A racial trait with the same text as an extra power with uses per day is counted once, as the power (`powerSays()`, 82-resources.js). Fallow's meditation (racial trait and boon) had two boxes; the owner ruled it is once a day.

### Guides for a character's builds
- **Each of Fallow's 12 builds has a guide**, "Guide" beside it in the card "Fill in Fallow's blanks", levels 7 to 20. Texts and numbers in character-guides/, made into ordinary records of build-guides.json (key `Fallow|build name`) by the new tools/character_guides.py. No save field, no migration.
- **Four plans changed** (gambit-characters.json): Cat's Workshop (Extend Spell first, Reach Spell instead of Improved Share Spells, extended buffs prepared, Spell Perfection on Animal Growth), Architect (Improved Initiative first, Spell Focus in Conjuration last), Nobody There (Signature Skill instead of Shadow's Shroud), Tiny Rider (Improved Initiative instead of Mounted Combat, Spellcraft ranks for Improved Share Spells). The Storm prepares its dazing fire before Sirocco. A plan can prepare "(extended)" spells.
- New test `character-guides.js`.

### The open character is not lost on a busy computer
- Chrome can hand the page an empty localStorage although everything is kept; the sample character was then saved over the player's. New 00-storage.js (`STORAGE`, `putLocal()` moved there, `storageCheck()`): an empty storage is only believed when the builder's database doesn't know the browser either. New test `storage.js`.

### Smaller, quicker, safer
Splice from the v0.53 page or a newer one.

- **The file is 8.0 MB instead of 13.2.** Texts are packed with a text model (PPM; new src/00-unpack.js, pack_texts.js) with phrase books per kind of text and a list of common words; compressed bytes are written in 245 one-byte characters (t245), so the page file is ISO 8859-15 now instead of UTF-8; what the start needs is DEFLATE, squeezed with zopfli; tables of the rules data stand by columns.
- **It opens in 40% less time.** The app runs before the whole file has been read and unpacks no block for it: what the character needs is kept in the browser (localStorage `pf1-builder-texts`, new src/00-blocks.js). The app code is a few scripts instead of one (new split_app.js). See "How the page stays fast" in README.md.
- Tools read a built page with `pack_lib.Page(pack_lib.open_page(path))`; `pack_lib.unpack()` is gone. `D.lazy` has only block numbers, `unpackBlock(n)` takes no size.
- The weight printed in an item's text is a field of its own (`tw`, `settle()` in page_data.py).
- **A step that fails is undone** (new 86-safe-steps.js): `render()` goes back to the last character that was drawn, tells the player and adds a frustration note. Code that must know calls `renderNow()`: opening a kept character, and characters from a linked Roll20 sheet.
- Leadership: a half point typed under "Other (GM)" no longer stops the Companion tab.
- Copying a short code no longer fails when its window is closed first.
- About 25 leftovers removed: unused variables and parameters, `B` (00-core.js), `FAM_REACH`.
- New tests `start.js`, `safe-steps.js` and `monkey.js` (random clicks and entries on odd characters).

## v0.53 (companions with ready builds, inventory, sharing a character)
REV 53, no migration step: every new save field is optional, and older builders drop what they don't know. The rules data differs from v0.52 in the familiars only.

### Animal companions
- **18 guides with 42 ready builds for animal companions and mounts** (companion-guides/*.txt): ten for druids, then ranger, hunter, paladin, cavalier and samurai (two), cleric, barbarian and brawler, sorcerer. The Companion tab has one box, "Ready builds". Classes that may take any animal also see the druid builds.
- **The guide format takes several builds, classes, roles and kinds of creature** (`GUIDE_KINDS`, tools/companion_guides.py). A new kind is a row in its own file.
- **All 214 animals checked against their text** (new 75-companion-animals.js): about 60 lost special qualities, speed or attacks at their growth step, or never got bonus feats; second attack at 9th is listed; T. rex bites with double Strength; hooves of a trained horse are primary; typing errors in the rules text are read.
- **Feats of an animal are checked** (new 75-companion-feats.js): list for animals, base attack bonus, ability scores. Mindless vermin have none until Intelligence is raised.
- **The Animal drop-down is grouped**: first what the class's list names (ranger, cavalier, samurai, paladin), then animals to ask for, vermin, plants, monstrous.
- Fallow's Warcat guide: Toughness is its 1st feat and Weapon Focus its 2nd, because the first can't ask for a base attack bonus.
- Save format unchanged. New test `companion-builds.js`.

### Eidolons
- **Five guides with 13 ready builds for eidolons** (companion-guides/eidolon-*.txt; `GUIDE_KINDS.eidolon` in the new 75-eidolon-guides.js): cats that pounce, weapon users, a grappler, skill helpers, and the original summoner. "Ready builds" is on the eidolon card, also before a base form is chosen; one press sets subtype, form, evolutions of the level, feats and skills. Evolutions are chosen anew at every level.
- **Evolutions are checked** (new 67-eidolon-rules.js): base form, limbs, tail, other evolutions, Charisma, subtype, how often, most attacks. What doesn't fit is named beside the evolution and in the open items. Quick building only takes what fits.
- **Everything a subtype gives counts** (`PET_SUBTYPE`, `SUBTYPE_DEFENSE` in the new 75-eidolon-powers.js): damage reduction, resistances, immunities, spell resistance, healing, senses, later evolutions, choices such as the genie's gift. The card, the sheet, Roll20 and Foundry show defenses, senses and powers with their save DCs.
- **An eidolon can hold a weapon**: name, enhancement, proficiency, two hands, second and third attack; natural attacks beside it are secondary.
- Aspect and Greater Aspect take points out of the pool (`C.pet[cls].aspect`). Small base forms pay 2 points for Medium.
- Archetypes: Synthesist has its own fused numbers, and Construct Caller, Devil Binder, Devil Impostor, First Worlder, Morphic Savant, Unwavering Conduit, Pyroclast, Shaitan Binder, Twinned Summoner, Wild Caller, Naturalist and Soulbound Summoner follow their text.
- A guide's number table slides sideways on a phone instead of printing its columns over each other (template.html).
- Save format: new optional fields in `C.pet[cls]` (weapon, aspect, free with ids such as "8b"); no REV step. New test `eidolons.js`.

### Phantoms
- **Everything particular to phantoms is in one file** (75-phantom.js): the 15 emotional focuses (`PHANTOM_FOCUS`), the archetypes (`PHANTOM_ARCH`, added to `PET_ARCH`), the situations of a fight (`FIGHT`) and what the phantom gives its master. The rows that lay in 38-class-fx.js, 38-other-class-fx.js, 39-hybrid-occult.js and 75-pet-calc.js moved there.
- **"In a fight" on the card**: attacks, damage, AC and hit points with Power Attack and each power of the focus that changes them, alone and together, and the save DC of its powers.
- Put right: archetypes that change the phantom (Death Druid, Plague Eater, Grim Apostle, Geist Channeler, Shadow Caller, Haunted, Hag-Haunted, Involutionist, Priest of the Fallen...), Emotional Conduit's spells, Phantom Ally, extra feats of the Tengu's favored class bonus, warnings for a Large phantom or a focus the archetype doesn't allow.
- "Deals damage as if one size larger" doesn't add up with Improved Natural Attack or another effect of its kind (`asIf` on an attack row), only with real growth. Two growths don't add up either.
- `DIE_UP` goes on after 4d8 and 6d6 (6d8, 8d6, 8d8). Before, bigger dice stopped growing there, for animal companions as well.
- **25 ready builds in seven guides** (`companion-guides/phantoms-*.txt`), with or without The Elephant in the Room. The simulator and the text templates are in the project files, `v0.54-work/phantoms/`.
- New test `phantoms.js`.

### Familiars
- **Numbers of a familiar follow the rules throughout** (75-familiar-numbers.js, taken out of 75-familiar-calc.js): the better of its own and the master's saves and skill ranks, Strength for damage, natural armor and Intelligence by master level, spell resistance, size and reach, what Familiar Bond without its second feat leaves out.
- **Everything that changes a familiar is one row** in 75-familiar-gifts.js: classes, archetypes, feats (Familiar Folio feats and Mauler's Endurance too), favored class bonuses, alternate racial traits. New sources of a familiar in 75-familiar-calc.js.
- Archetypes: battle form of the mauler, evolutions of the figment, studied skills of the sage; one that trades away an ability the familiar never had is refused (`famArchBar`), and the publisher's answer on Improved Familiar counts.
- Creature data (familiars.py): cut-off lines repaired, spell-like abilities, languages, poison, fast healing, elementals by element, planar templates, Clockwork Spy, Eyeball, Wasp, Leaf Leshy; the impundulu serves with an imp's statistics. **A page made by splice keeps the old creature data: run `tools/refresh_familiars.py` on data.json once.**
- **Seven guides with 29 ready builds** (`companion-guides/familiar-*`, 75-familiar-guides.js): battle pet, bodyguard, courier, wand hand, scholar, scout, quiet passenger. The box is there before an animal is chosen.
- Tests: `familiar.js` extended, new `familiar-guides.js`. New save fields in `C.fam` only; older builders drop them.

### The rarer companions
- **Seven guides with 26 ready builds**: drake, homunculus, corpse companion, shadow, fiendish servant, Monstrous Companion and cohort (companion-guides/*.txt; rows of `GUIDE_KINDS` in 76-creatures-in-guides.js and 77-cohort-kinds.js, each with its own `picksText`). A cohort's build is a class build by name: "Use this build" fills the maker.
- **Creatures the builder knew only as text have numbers now** (75-servants.js, tables in 75-servants-data.js from tools/servants.py): the corpse companion (Undead Lord, Undead Master, Alchemical Zombie) from any body of the six Bestiaries, the shadowdancer's shadow, the antipaladin's fiendish servant, and creatures as cohorts. 75-promethean.js: the homunculus of a promethean alchemist, on the table eidolon and phantom share.
- **Cohorts by every rule that gives one** (77-cohort-kinds.js): Squire, Vile Leadership, Monstrous Companion, archetypes, each with its own limits; `C.lead.by` when there are several.
- Genie-Touched Companion and Companion Figurine change the animal companion (75-companion-steeds.js).
- `petBlock` takes `own`, `hd`, `bab`, `base`, weapon attacks and other ways to attack; `PET_LOOK` gives a kind of creature its words in the shared card; `petGuides` puts ready builds into that card for every kind with a row in `GUIDE_KINDS`; `abilityFocus` adds +2 to a creature's breath or poison.
- Save format: new optional fields in `C.pet[class]` (body, variant, unholy, creature, classSkills), `C.pet.Cohort`, `C.lead.by`. No REV step. New test `rare-companions.js`.

### All of it together
- Comparing with a ready build works on a copy of the character (`calcWith`). Before, an eidolon looked at while its summoner was at a lower level lost the feats of the later levels.
- New test `creatures-party.js`.

### Suggestions on touch screens
- On a phone, every box with a list of suggestions (items, weapons, spells, archetypes, skills, talents, evolutions...) used the browser's own list, which opened above or below the box, over the page or the keyboard, and which a page can't place or style. On touch screens (`pointer: coarse`) the new `src/71-suggest.js` shows the list itself: solid, full width, from the box down to the keyboard. With too little room the page first moves the box to the top. Matches: all typed words, in any order; names that start with the text first.
- The feat box's list stands in the same place on touch screens. With a mouse nothing changes.
- Views need nothing for it: they write `list="..."` and a `<datalist>` as before. New test `tests/suggest.js`. Save format unchanged.

### Homebrew items in groups
Code and homebrew.json only. No REV step, no new field in a save.
- **Homebrew tab:** items and gear to buy are one card, in groups (new `56-homebrew-groups.js`): weapons, grenades bombs and traps, worn items, pocket and belt tools, healing and drugs, tools and devices. What the character owns stands on top. Groups fold; on a phone they start closed. The search opens the groups it finds something in. Folder and pack files are in a fold.
- New field `group` on pack entries of type `item` and `gear`: a key of `HB_GROUPS` or any words for a group of its own. Without it the group comes from the attacks and the slot, so older packs need no change. The pack maker has a box for it.
- **Gear tab:** the homebrew card uses the same groups; an item shows its summary and choices, and its text once instead of twice.
- Ticking an item no longer moves the page or loses the keyboard focus (`hbPick`).
- Fixed: homebrew gear with an amount in its name ("Smoke Pin ×2") counts as owned.
- The three oldest Gambit items have a summary.

### What is in the infuser, on Roll20 too
Code only, same rules data; saves need no step.
- **Homebrew gear a character owns stays known without its campaign switch** (`hbGearKept()`, 56-homebrew-gear.js). A sheet read from Roll20 doesn't say that the table plays the Gambit, so the Aromatic Pocket Infuser on it was an unknown item: no box for the potion, no three uses a day, no Spell-Like row.
- **The Spell-Like row names what is in it**: "Aromatic Pocket Infuser (Haste)", with the first lines of that spell in its text. Another potion renames the row and keeps the used count (`lkDiff()`).
- **The potion survives Roll20**: it stands in the notes of the gear row ("Potion inside: Haste") and is read back from there, or from brackets behind the item's name (`holdsWhat()`).
- The box for it is on the Homebrew tab too, once the item is ticked. Linking opens the "only in the builder" list when something with limited uses is in it.

### Two caster tools
Data in `homebrew.json` (new pack `gambit-caster-tools`); saves need no step.
- **Puppet hands and Rendering Diagnosis** (Gambit R0053, R0054), text verbatim, with their 4th, 8th and 12th-level powers and the choice at 12th.
- **Powers of an item stand with the abilities**: a feature with a `summary` is on the sheet, in Roll20 and in Foundry from its level on (`hbItemPowers()`, 55-homebrew.js). A summary may hold formulas; `score` is the casting score itself. Homebrew names among the abilities on the sheet open the text.
- **An item's power can put spells on the list** (`spells` on a feature, `hbItemSpells()`): Rendering Diagnosis adds the spells that inflict bleed from 8th level.
- New test `caster-tools.js`.

### Companion guides
Same rules data, same save format.
- **Companion guides** (75-companion-guides.js): a tested build and a guide for one animal, seen by everyone or only while a character of the Gambit menu is picked. First one: Fallow's Warcat. Texts and number tables in `companion-guides/`, made into `companion-guides.json` by `tools/companion_guides.py`, packed beside the build guides; `bgIndex().comp` holds what the card needs.
- The card on the Companion tab says what to cast at the druid level, compares the animal with the guide's build (`calcWith()`), and puts the build on with one click; Undo takes it back.
- A guide can bring a number table of its own (`table`, `bgOwnTable()` in 53-build-guides.js) and can do without a race.
- Fixed: with The Elephant in the Room on, Weapon Focus counts for all natural attacks of a companion (a weapon group), not only the first.

### Abilities to use
Code only, same rules data, same save format.
- **One block "Abilities to use" on page 1 of the sheet**, under Attacks (82-abilities-view.js). It takes the place of "Extra powers" and "Hero points" on page 1 and "Spell-like abilities and uses per day" on page 3. Groups: every day, from your gear, any time, hero points. Each row: name, origin and action, boxes with how many are left, what it does; a long text opens in place.
- Class features and picks that are counted there are not listed a second time below. That list ("Class features & always on") says what each one does and opens it; what an archetype replaced is one line at its end.
- Play has the same rows, shorter, in place of "Per-day uses" and "Extra powers"; inside Roll20 two tight lines each.
- On paper the extra powers and soul kind uses print in full. `sheetPowers`, `playPowers`, `powSwitches` and `sheetHero` are gone (`powSwitchBtn`, `sheetSoul`).
- New test: sheet-uses.js.

### Sharing a character in a chat
Code only: same data, same save format, same character files.
- **Share** (More menu, after Save, on the phone in the header): the character file, or a **short code** that fits in a Discord message (2,000 characters). A level 7 character of 19,000 characters becomes 780. One that is still too long, because of long notes or a backstory, becomes two or more messages. The picture is not in a code.
- **Open > Paste a character** takes a short code, with or without the rest of the message, or the text of a character file. A short code can also be pasted anywhere on the page, or opened as a .txt file.
- New files 85-share.js, 85-share-code.js, 85-share-data.js, tests/share.js. `importText(text, name)` is the part of `importFile` after reading. `hbUnused(item)` is the state of a homebrew item nobody touched.
- Phone app: "Send to Discord" opens Discord with the character file attached; without Discord, the phone's share menu. `PhoneApp.sendTo` and `PhoneApp.paste` are new. The app still has no internet permission.

### Builds that fill in one character's blanks
- **A profile of the Gambit table can bring builds of its own** (58-character-plans.js, card in 74-character-plans-view.js on the Start tab, only while that character is picked). Fallow has 12. One press fills what is open up to the present level: feats (also bought ones, and a slot that says "Undecided"), trait, skill ranks, languages, prepared spells, skinshaping, companion. Gear stays; the plan's homebrew tools are switched on once.
- `C.profile.fill` records what was put in, so another build, or the same one after a level-up, replaces it, and what the player changed since stays. Older builders drop the field and nothing else. No REV step.
- The builds are `plan` in `gambit-characters.json`. Metamagic spells are written "Entangle (quickened)" and only prepared with the feat (`PLAN_META`).
- New test `character-plans.js` (every build at every level from 7 to 20).

### Item tiers and wand charges
- **Every item sold in tiers has a Tier drop-down on its gear row** (00-item-tiers.js, 68-item-tiers-view.js): over 400 items, from metamagic rods and Pearls of Power to Ioun stones and tents. Choosing one changes name, price, effect and description, also in an open panel. The amount ("×2"), a remark in the name and effects typed by hand stay. Replaces the Grade menu.
- An item picked without a tier starts at its cheapest one (`startTier`). Rows of older characters stay as they are; one without a tier in its name is told by its price, or the menu says "choose".
- New effects: Swordlord's Cloak, Protean Cloak, Headband of Aerial Agility, Ironbound Ring (Master), Infernal Cord (Greater), each Necklace of Beast's Might.
- **Wands have a number of charges** (36-gear-charges.js): 1 to 50 in the item maker, and the price follows (`made.charges`). "Charges left" on the gear row (`g.charges`, as before for the Electric Soul) doesn't change what was paid, only what the wand sells for; the sheet, Roll20 and Foundry show it. Staves have it too, out of 10.

### Inventory on the Gear tab
- **The gear table is an inventory now** (70-gear-list.js): one line per item with amount (minus and plus), weight and price, sorted into Worn and held, Not worn, Magic items, Consumables, Mundane gear, Worn by your companion, Mounts and vehicles (`gearGroup`). A click on a line opens its editing menu, with a quantity box and a "worn or held" switch (`g.off`, so far only set by Roll20). Removed items can be brought back with Undo.
- The weight carried and the load it makes stand above the list. Speed and skills are not lowered for it.
- The amount stays in the name ("Javelin ×5") and `market` is the price of all of them; `setGearQty` is the only place that changes it, `renameGear` the one that puts another item in a row. The name box shows the name without the amount. `weaponOf`, `gearOptions` and `gearEffectGuess` read names with an amount. Save format unchanged.
- **The page stays put when a tab is drawn again** (65-keep-place.js, `holdPlace` in `paint`): the control just used stays where it was on the screen, on every tab.
- Fixed: choosing the kind of item in the item maker threw the page to the top and changed the Build/Play setting: both used `data-mode`. The Build/Play buttons have `data-playmode` now.
- New test `inventory.js`.

## v0.52 (smaller and faster)
Same rules data, same rules, same save format (REV stays 51). Everything drawn, saved and exported was compared with v0.51 on a sample of characters of every class and guide: no difference.
- **The file is 12.8 MB instead of 15.1.** Packed texts use LZMA (`src/00-unlzma.js`) and an ASCII text encoding (`t125`), the app code is shrunk by esbuild, and the large build tables are packed (`packedConsts`). `vendor/` is gone. The build now needs Node.js and esbuild (README, Build).
- **Opens in about two thirds of the time.** Unpacking starts while the rest of the page is still being read, less is read from long texts at the start (`settle` in the new `page_data.py`), and the builds on the Start tab are looked up once the screen is there.
- **Each click answers sooner.** `inFrame` and `framed` (`00-core.js`) keep answers for one calculation; the sheet writes only the pages that changed and stays in the page while closed; long lists and the first lines of item texts come a moment later (`lateSel`, `datalist`, `lateBrief`).
- **Inside Roll20** the builder no longer makes a sample character before it reads the sheet, and doesn't draw the tab behind the open sheet. Helper 0.6.9: only the builder in it is new.
- **The builder starts before Chrome has added the Roll20 helper to the page**, so `whenR20Helper()` (88-roll20-send.js) waits for it before a kept character's link is picked up again. New test `roll20-late-helper.js`.
- The copy inside Roll20 has a class and its guide from the start (`openKept()`), although nothing is drawn yet: reading a druid's sheet needs them. New test `roll20-embed-start.js`.
- `splice.py` reads the rules data out of any page from v0.19 on and packs it anew. New test `frames.js`. Four leftovers removed.

## v0.51 (languages, skinshaper and the Gambit table)
Code and homebrew data only, same rules data. REV 51, without a step for older saves. New fields in a save: `languages` (names), `skin` ({ abil, size, base, pick }), `profile` ({ id, got }), `souls` ({ paths, jars, slots }), and `holds` in a gear row.

### Greater shade and Gambit racial traits
- New file 22-gambit-races.js: races and racial traits of the Gambit house rules, one table each (`GAMBIT_RACES`, `GAMBIT_TRAITS`). First ones: the greater shade, and the racial trait Occult Focus (6 RP) for any race. Offered only with Gambit on (`bookFits()` asks `gambitFits()`); a character that has one keeps it.
- The greater shade's creature type and traits can be bought in the race builder too, marked "greater shades only"; on another race the Rulings tab asks for the GM.
- `RACE_PICKS` (19-race-picks.js) knows a second set of picks in one trait (`also`), skills that can never be class skills (`never`, `barSkill()` in 18-class-skills.js) and skills only the GM can allow (`ask`).
- A race can leave its ability bonuses to a trait with picks (`abil: 'picks'`), and a creature type can have effects (`fx`).

### Character menu (campaign profiles)
- **Character menu** under the Gambit switch (74-character-profiles-view.js): a character of the table brings its own ritual powers, boons, items and picks (58-character-profiles.js). They are in `gambit-characters.json`, packed with the homebrew (`homebrew()` in pack_lib.py) and changed with `tools/character_profile.py`.
- **Saved characters follow:** `profileSync()` runs at every render and gives what the profile has and the character didn't get yet. What the player took off stays off, an older builder takes nothing away, and "removed" takes something back everywhere. A new build for the same character keeps the profile; a sheet read from Roll20 doesn't get it.
- **Spell-Like list:** extra powers without uses per day or cost, passive ones too, are listed there on the sheet and on Roll20 (`powerFreeRows()`).
- **Changing class** no longer deletes the extra powers (`switchClass()`).
- The sheet keeps the line breaks of an extra power's text.

### Gambit gear (Aromatic Pocket Infuser)
- **New homebrew type "gear"** (`56-homebrew-gear.js`): things a character buys. They join the item list while the character can use them, so the Gear tab finds them by name, the price counts against the gold, "three times per day" gives boxes to tick, and the sheet, Roll20 and Foundry get them like any item. Ticking one on the Homebrew tab puts it in the gear. The pack maker has the type too (price and slot).
- **Something put into an item** (`holds`): picked under the item on the Gear tab, kept in the gear row (`g.holds`), named beside the daily uses with what a use gives.
- **Built-in pack "Gambit: gear to buy"** with the Aromatic Pocket Infuser (6,000 gp, swift belt slot, 3/day, holds a potion), text verbatim. A pack of its own, so an older pack file in somebody's homebrew folder can't hide it.
- The item list and the search box follow the homebrew in use.

### Ritual paths and soul jars
- **Ritual paths and soul jars** on the SoulKind tab and in Play with the Gambit switch on (57-soul-rituals.js, 74-soul-rituals-view.js): the starting soul, up to two paths of ten rituals, what the next one costs, 1 to 5 jars of four souls, and whether the stored souls are enough. Two lines on the character sheet.
- The price is the number of the ritual + 2, each path counted on its own (`RITUALS_SHARED` counts them together). Souls are not taken out by themselves when a ritual is done.
- They stay with a class change and a new build of a profile's character; "Clear this tab" on SoulKind clears them.

### Skinshaper
- Skinshaper druids have their skinshaping (every version so far left it out): 52 Small and Medium humanoid shapes on the Companion & wild shape tab, with alter self, the ability bonuses, the monk's unarmed damage and what each shape gives at 8th, 12th and 16th level (37-skinshaper.js, 75-skinshaper-view.js).
- Gambit house rule: no race to turn into. She improves her own body: untyped ability bonuses, tick boxes for alter self's abilities, and any one ability at a time from each of the three lists. Without Gambit it stays by the book.

### Languages
- New card "Languages" on the Skills tab: how many languages the character gets, from where, and a search box to pick them. Until now the builder had no place for languages at all.
- 19-languages.js counts them: the race's own text and its alternate traits, the Intelligence bonus (without items; an item's extra ones have a line of their own), ranks in Linguistics (two each for tengus, wayfarers and the like), classes and archetypes (tables CLASS_LANGUAGES and ARCH_LANGUAGES), rogue talents, the tongues curse, feats and traits (read from their text).
- Picks are dealt out over the places the rules give, so an elf with one Intelligence bonus and one rank may take Infernal (by the rank) but not two languages off the elf list.
- 57 languages of the rulebooks' open content, Sign Language with them. Sign Language is not a rulebook language: it counts as one language, with an ASK YOUR GM note. Names of nations of the publisher's world are not in the list; a race's or trait's text brings its own, and any name can be typed.
- "Choose the rest for me", Quick build and "Fill the rest for me" take widely spoken languages the character may learn.
- On the sheet, the one-page summary, both Roll20 files, the live link (both ways) and the Foundry file (by Foundry's own keys).

### Found while joining them
- The Foundry export stopped for every skinshaper: the shape was sent as a creature of its own. Stat blocks of the character's own body are marked `form` now (`creatureBlocks()`, 85-vtt-extras.js).
- The greater shade is no humanoid shape for a skinshaper without the house rules.
- New tests: gambit-races, character-profiles, homebrew-gear, soul-rituals, skinshaper, languages, and gambit-party (all of them at once: numbers worked out a second time from the rules, and random characters through every tab, saving, levels 1 to 20 and the exports).

## v0.50 (headband skills)
Code only, same rules data. REV 50, without a step for older saves.
- The skills a headband of vast intelligence gives are picked under the item on the Gear tab, and on the Skills tab as before: the same picks in both places (36-gear-skills.js).
- One box for every +2 of Intelligence, instead of always three. Picks beyond that are kept but not counted, and the page says so.
- The Gear step reminds you of skills that are still open. Quick build fills them with skills that have no ranks yet.
- Mental prowess without Intelligence gives no skills. Headbands of ponderous recollection and sealed thoughts give theirs. Items that name their skills (Hidden Name 215 Crown, Carved King's Band and others) give those by themselves.
- New test: headband-skills.js.

## v0.49.1 (plant bonds)
Code only, same rules data and REV as v0.49.
- Treesinger druids have their plant bond back: the domain with its powers and spell slots, or the plant companion. v0.49 noted that the archetype replaces nature bond, but its row in BOND_RULES didn't say that plant bond works the same way (`keeps`).
- Plant Master hunters get their plant companion (missing in every version so far).
- The to-do list asks treesingers, leshy wardens and pack lords for their domain or companion.
- tests/archetypes.js: every archetype with a bond rule must really have the companion or domain the rule describes.

## v0.49 (stress test with unusual characters)
Code only, same rules data as v0.48. REV 49, without a step for older saves.
- **Adamantine Breastplate** (in every version since at least v0.47): the item stopped every calculation. `armorTypeOf()` looked up the base of a named armor with itself, and this armor is its own base. The base now goes to `armorTypeNamed()`, which reads the armor table only. `safe-start.js` puts on every item.
- **Archetypes** (`archReplaces()`, `archConflicts()`, `claimName()` in 30-calc.js; 13-archetype-fixes.js): seven alchemist archetypes no longer keep bombs, Cult Master and Spirit Walker touch treatment, Treesinger nature bond; Eldritch Scion, Hidden Gothic Kingdom Duelist, Visionary and 15 oracle archetypes no longer look as if they lost something they keep. Two archetypes that take the same entry of the class table are always a definite conflict (229 pairs were missed, 869 only "may overlap").
- **Feats that share a name** (`FIRST_BOOK`, 00-core.js): nine names stood for two to four feats and only one could be reached. The others carry their book or race: "Inner Light (Ultimate Wilderness)". The plain name is still the usual one, for guides and saves.
- **"One Knowledge skill"** (`skillPickOptions()`, 73-traits.js): the list was empty for 7 racial traits and 8 character traits.
- **Empty class lists** say that an earlier pick or another alignment fills them.
- **Warnings** (40-open-items.js): a class together with its alternate or unchained version (`versionClashes()`), and an alignment a base class or its archetype doesn't allow (`ARCH_ALIGN`, `alignmentClashes()`, 92-quick-picks.js). Quick build's alignment knows the archetypes too.
- **Later levels keep the version** (`ensureLevels()`): a guide's Unchained Rogue raised above 12th level got plain Rogue levels.
- **Hit points**: at least 1 per level, whatever the Constitution penalty.
- **Roll20**: reading a sheet back counted age, tomes and mythic increases twice (`r20ScoreBase()`); the hard light shield sent a broken Dexterity limit.
- New test `weird.js` with `weird-maker.js`: the faults above, hand-worked numbers, and random characters, each opened again in a new page.

## v0.48.1 (the page opened empty)
Same rules data and REV 48.
- **Fault**: with a composite bow on the kept character, v0.48 stopped at start-up and left an empty page. `featWeaponMods()` read the Strength modifier from the global `R`, the result of the calculation before, and at start-up there is none. It now gets the modifiers of the calculation it is part of. **Rule**: code that runs inside `calc()` never reads the global `R`. `archetypeSneak()` had the same weakness.
- **Safe start** (`86-safe-start.js`, `readSaved()`, `SAVING`): a kept character that can't be opened is set aside (`pf1-builder-held`), the sample opens, and a window offers to save it as a file or try again. Before, one that could not be read was written over without a word. If nothing opens at all, template.html shows the error in place of an empty page.
- New test `safe-start.js`: each character is calculated with `R` empty, as at start-up, and again, and both results must be the same.

## v0.48 (a guide for every build, live Roll20 link, race points, Street Magician)
Data REBUILT (the text of every feat, the Street Magician); splice later versions from this page. REV 48. New tests `build-faults.js`, `third-party.js`, `custom-powers.js`, `loaded-files.js`, `feat-box.js`, `race-points.js`, `background-skills.js`, `buffs.js`, `buffs-roll20.js`.

### A guide for every build
- `build-guides.json` holds all 813 guides, checked against the characters Quick build makes at 5, 8, 12, 16 and 20. Legacy builds have none.

### Extra powers: what a ritual, the GM or the story gives
- **Form** (`74-custom-powers-view.js`): "Extra powers" on the SoulKind and Homebrew tabs. Name, text, uses per day (plus an ability modifier or the level), hero point cost, bonuses picked from lists, always on or only while switched on. Each one can be changed and removed later.
- **Data and rules** (`57-custom-powers.js`): `C.powers`, a list, saved with the character. A save without it gets an empty one; no new `rev` needed.
- **Shown** on page 1 of the sheet, in Hit points & conditions, the one-page summary, the buff search (switched ones), Roll20 (abilities, and Spell-Like with the counter or the cost) and Foundry. They go through the same lists as everything else: `hbAbilityRows()`, `resourcesOf()`, `soulUses()`, `homebrewEffects()`.
- **Powers file** (`pf1-powers/1`): one or several characters, with their powers and the homebrew they use (soul kind, boons, items). A player loads it or drops it on the page and picks a character. A power with the same id is replaced, all others stay.

### Files from other people
- **Formulas of homebrew packs** (`hbRead()`, `55-homebrew.js`) are read and worked out, no longer turned into code. A quote after a backslash could get code past the old check.
- **Saves** (`tidySaved()`, `10-model.js`): a text where a number belongs gives way to the default, and a picture has to be a picture. Field names, the picture and hero point buttons are escaped where they are drawn.
- **Page**: `script-src-attr 'none'` in template.html, so an `onerror="..."` that got into the page still can't run. Don't use `onclick="..."` attributes.

### Third-party material: a campaign setting, and the Street Magician
- **Switch** (`17-third-party.js`): `C.thirdParty`, off by default, kept by new characters and presets like the other campaign settings. While it is off, classes, archetypes, feats and special materials of other publishers are in no list, class button, play style or search result. Lists ask `techFits()`, which asks `bookFits()`; class lists ask `classOffered()`. The Elephant in the Room keeps its own switch.
- **What a character uses stays** (`thirdPartyUsed()`), with the rest of the same book. A save from before v0.48 that uses some gets the switch turned on (REV 48). The Rulings tab credits each book in use (`thirdPartyIssues()`, in place of the Legendary Samurai's own entry).
- **Street Magician** (rogue archetype, Rogue Glory, Drop Dead Studios; both rogues): `third-party/rogue-glory.json`, rules in `66-street-magician.js`: rogue magic with uses, caster level and DC of each spell, magic pool, six talents of its own and the choices they ask for. A third-party book may now bring archetypes without a class (`third_party.py`).
- An archetype's own version of a rogue talent goes before the common one (`talentRec()`). The rogue talent Familiar gives a familiar (rogue level - 4).
- Not modelled: Improved Magic and Ambush Spell are text; the guile pool of the Glory Rogue isn't in the builder, so the magic pool is always shown.

### Feat slots
New `71-feat-box.js` and test `feat-box.js`; replaces the browser's own suggestion lists (`featList`, `featSlotList`).
- **Click a feat to read it**: clicking or tabbing to a filled feat box shows the feat in the rules panel. On windows of 800 px and less the panel would cover the box, so there the "rule" link still opens it.
- **List while typing**: feats whose name fits, with stars, whether you qualify and a line of text; the marked one shows in the panel. An empty box lists the best feats the slot can take. A slot limited to certain feats lists only those; typing also finds the ones you don't qualify for yet, marked ✗.
- **Every feat has its rules text** (2,757 had only a link to Archives of Nethys): `build_data.py` keeps all of it, `assemble.py` packs it in blocks that unpack on first use (`feats` in `LAZY`, by `tg`). The page grows by 0.7 MB and opens as fast as before. Data REBUILT: splice from a page made with it. Because the text is there, uses per day, exports and "can be taken more than once" are now right for these feats too.
- `slotByKey(key)` finds the slot of a row (`data-fbox`).

### Race points on a standard race
New test `race-points.js`.
- **Race tab**: "Enable race points" with the number to spend, on every standard race. The race builder opens below with the race's own traits priced: take them away, put them back, add race builder traits, or pick other racial qualities. "Back to the normal ..." switches it off and keeps the changes for next time.
- **Data** `C.race.points` (`19-race-points.js`): only what was changed. `C.race.mode` stays `standard`, so feats, favored class bonuses, race traits and archetypes still see the race. Unchanged, no number on the character differs. A save without it needs nothing.
- **Prices** (`19-race-points-data.js`): `RACE_RP`, the 35 races with a breakdown printed in the Advanced Race Guide (the test adds each up to the printed total); `RACE_RP_MATCHED`, the 41 without one: a price only where the race builder sells the same trait, else "no listed price" and a box for the GM's. Alternate traits keep the points of what they replace.
- **One way to read a built race**: `builtTraits()`, `raceQ('size')`, `raceSizeName()`, `builtLand()` work for custom races and for race points. Use them instead of `C.race.traits` or `C.race.size`; `stdReplaced()` has the traits taken away.

### Soul kinds, hero points and items with uses per day
- **SoulKind tab** (`74-soul-view.js`): only for choosing and reading. Hero points are spent on the character sheet and in Hit points & conditions (Play), with the same buttons (`heroUseRow()`, `heroAnyone()`, `soulTools()`). What a soul kind asks to choose is in `SOUL_PICKS` and stays on the tab.
- **Spell-Like list**: `soulLikes()` (`57-soul-kinds.js`) lists the soul kind's abilities, at will or with their hero point cost, on page 3 of the sheet and under Spells, Spell-Like on Roll20 (`r20SoulRow()`). They have no count of their own: the hero points are the count.
- **Items** (new `82-item-uses.js`): every power a magic item has so many times a day is read from its rules text and is a row of `resourcesOf()`, so the sheet, Play, the one-page summary, Roll20 and Foundry show it. Wands, scrolls, potions and staves stay out (charges). Hero points can't Recall an item's use.
- **Rolls made in Roll20** (`r.sent`, set before `heroOnRoll()`): the result isn't known here, so Luck of Heroes, Probability and the messages say what to look for and never act on a die nobody saw. +4 and Reroll also work for a roll made with real dice.
- Tests: `soul-kinds.js` spends on the sheet and on Play; `resources.js` has the items.

### Background skills: one box for ranks
New test `background-skills.js`.
- **Skills tab**: the second box ("Bg ranks") is gone. A skill's ranks are typed in one place, and ranks in a background skill are paid from the background ranks first, from the normal ones after that (`rankUse()`, `ranksLeftText()`, `30-calc.js`). The step list, the level-up panel and the sheet count both kinds.
- **Save format**: `C.skills` holds all ranks. Ranks an older save has in `C.bgRanks` move there as soon as the rule is on (`foldBgRanks()`, `38-optional-rules.js`, called by `ensureLevels()`); while it is off they stay put and don't count, as before. `bgRanks` stays in the model, empty. No new `rev` needed.
- **Quick build and "fill in"** (`92-quick-skills.js`) spend the background ranks too, so a built character has more skills than before with the rule on, never fewer.
- **Roll20**: `skills_ranks_total` is the sum of both kinds.

### Builds that keep to the rules at every level
- **Quick build's skills** (`92-quick-skills.js`): the ranks a prestige class or a planned feat asks for come first (`featRanks()`), and a rank bought at one level is still there at the next. "Perform (any)" in a requirement is met by any kind of Perform (`ANY_PERFORM`, `30-calc.js`).
- **Quick build's feats** (`92-quick-fill.js`): a feat no longer changes with the character's level. `takeEarlier()` takes a feat of the plan in the earlier slot its picks name; `settleNarrowSlots()` gives bonus slots with a short list their feats first, always with all 20 levels in sight.
- **Plans** (`54-plan-picks-data.js`, PLAN_FIXES in `53-class-builds-data.js`, `53-workshop-data.js`): about 120 builds got corrected feats, spells, talents or ranks. The list is in `v0.48-work/build-faults/changed-builds.md`.
- **Skills a build lives on** (`92-quick-skills.js`): after the skills a plan names under `sk` come those its feats and tricks of all 20 levels roll (`ROLLED_SKILLS`: Ride, Stealth, Bluff, Intimidate); `sk` keeps the order it is written in.
- **Last faults of the guide writers** (about 50 builds, `v0.48-work/last-faults/`): a slayer's Ranger Combat Style again only from 6th and 10th (`styleAgainAt`), one domain for a Divine Scourge, a Stargazer's hexes at 1st and 9th, spells and slots of Jinyiwei and Eldritch Font, light armor for a Blood Conduit, a medium Champion's own weapon, Firebrand's dragon pistol, a warpriest's holy book for weapon feats.
- **Quick picks** (`92-quick-picks.js`): a storm druid's second domain, a sylvan sorcerer's wildblooded bloodline, no familiar for an unlettered arcanist, no masterpiece before its ranks.
- **Repeated feats**: 18 builds that took a feat twice without being allowed to (`v0.48-work/feat-twice/`).

- **Bows** (`67-kits.js` `ratedBow`, `kitBowName`; `92-quick-fill.js`): an upgraded composite bow keeps its Strength rating, and an archer with a Strength penalty buys a plain bow (a composite one costs 2 on attacks, `34-feat-rules.js`).
- **Masterpieces** no longer open bonus feats (`66-more-choices.js`, `byFeat`); the Genie Binder's mastery raises caster level (`35-prestige-picks.js`).

### Sheet: numbers
- **Uses a day** (`82-resources.js`, `81-uses-text.js`): Mad Dog's rage, inspiring command, tactician with battle herald levels, Mastermind, Storyteller, Chosen One, Arcane Bomber, "plus one additional time per day at Nth level" in texts; the feats that add uses (Extended Bane, Expanded Phrenic Pool, Extra Arcane Pool, Practiced Tactician...).
- **Archetype bonuses** (`33-archetype-bonuses.js`, `38-class-fx.js`, `39-borrowed-features.js`): battle herald levels stack with a bard's inspire courage, a possessed shaman's shared skills, no armor check penalty for a cavalier on the mount, the Enigma's sneak attack, a Knight of the Sepulcher at 20.
- **Casting** (`14-casting-archetypes.js`): `slotsOf` and `more` in CASTING rows; Ley Line Guardian, Scarred Witch Doctor, Sleuth (no extracts), a medium's caster spirits.
- **Skills** (`30-calc.js`, `18-class-skills.js`): `extraRanks()`, class skills from jack-of-all-trades. Two untyped bonuses from the same ability count once (`stackKey`). The Luckstone counts on initiative (`36-gear-rows.js`).
- **Overwhelming Soul** and force blasts (`34-kineticist.js`); evangelist's channel dice, Exalted of the Society (`64-divine-arcane.js`); three discoveries at alchemist 20 (`num` as a function in `66-class-choices.js`).

### Start tab: the picked class filters the play styles
- `52-play-styles.js`: with a class picked, only the styles that have a build with that class show (multiclass builds count), with the number of those builds. Clicking the class again, or "Show every class", unpicks it (`PREFS.styleCls`) and changes nothing on the character. Search box over styles, build names, classes, archetypes and descriptions (`styleFits()`); a search that only finds legacy builds shows their styles.

### Gear kits
- `67-kits.js`, `92-plan-weapon.js`: the headband of 8th level stays at 12th; composite bows are bought with a Strength rating; Boro Bead, Pearl of Power or Runestone by how the class casts; no *keen* beside Improved Critical, no *agile* where Dexterity already counts. `noCreature()`: no items for a phantom the archetype gave up; `sameJob()` (`54-plan-picks.js`): when a planned item is the creature's.

### Sheet: companions, schools, links
- **Eidolons** (`75-pet-calc.js`): each Extra Evolution feat adds its point; a protean eidolon has its subtype's own grab (on the bite).
- **Focused arcane schools** (`34-granted-powers.js`): a power without a level of its own comes when the one it replaces would have (In Accordance with the Prophecy: 8th).
- **Build guides** (`53-guide-links.js`): "Hit Dice" no longer links to dice as an item.

### Live link with a Roll20 sheet
New files `88-roll20-read.js` (sheet -> character) and `89-roll20-link.js` (the link); needs the Roll20 Helper v0.6, which carries a copy of the finished page as `builder.html`. Tests: helper tests `live.js`, `port.js`, `file.js`, `cover.js`, `sheetchat.js`.
- **Link to Roll20** (header): reads the whole sheet first, saves a backup, then writes only differences. Rows and values the builder doesn't know are never touched. The rules are at the top of `89-roll20-link.js`.
- `C.r20` = `{ id, name, rev, at }` on a linked character. The state of a link is kept by the helper in the browser, never on the sheet.
- `template.html`: when the helper shows the page over a sheet (`MF1_EMBED`), `localStorage` is a stand-in filled by the helper.
- The export's `class` text names every class, not only the first three.
- **Rolling from the sheet inside Roll20** (`89-sheet-chat.js`, new; helper test `sheetchat.js`): only in the copy laid over a Roll20 sheet (`EMBEDDED`). `sheetChat(el)` marks every number and entry after `drawSheet`; the messages use the fields of the official sheet's roll template, the helper adds the sheet's own roll settings. A linked sheet opens as the character sheet.
- **Ways around inside Roll20** (`89-roll20-views.js`, new): a strip at the top of every screen of the copy inside Roll20 (Character sheet, Builder, Hit points & conditions). It replaces the Build/Play switch and the floating Sheet button there; `uncoverTabs()` takes the sheet away when a tab is asked for.
- **Hit points & conditions fits a Roll20 window**: small, in one to three columns (`.plcol`, 94-play.js) and without the builder's header; the link's button moved into the strip (`body.embedded` rules in template.html). The Play screen elsewhere looks as before.
- **Levels are kept**: a file made for Roll20 carries the builder's own character beside the values (`pf1_build`); the helper keeps it in the browser, never on the sheet, and linking uses it. Sheets already on Roll20 are read by the level in each entry's "Source:" line.
- **Coins don't weigh on an exported sheet** (`encumbrance_coins_flag` 0): unspent gold overloaded weak characters and lowered 12 numbers. For older sheets the Link window says which box to untick.
- **Buffs on the real sheet** (`89-roll20-layer.js`, new; helper test `layer.js`): what is on lies over the character's own values on the linked sheet. The helper lifts it off before it hands the sheet to the builder (`lifted`, link.js), so the link still only compares the character's own values. What was underneath is in the link's state (`L`), in the extension's storage. Ending a buff, a link or loading a file takes the layer off.
- `hp_base` follows the current hit points, or Roll20 heals a wounded character at its next recalculation.

### Buffs and debuffs
- **Buff search** (`94-buffs.js`; key B): a Buffs card at the top of the character sheet and on the Play screen. Type to find a spell, class ability of an ally, table situation, harmful effect or condition; Enter adds it; click to end it. `38-buffs-data.js` is the list (one row each: name, group, effect text, note, extras), `38-buffs.js` reads it. Anything not on the list can be typed as an effect ("+2 morale to hit").
- **At the table**: `tableCalc(R)` includes buffs, stacked by bonus type with what the character has. `atTable(f)` runs a view with those numbers. Exports, saves and comparisons with a guide keep the character's own numbers.
- **Hit points**: `C.play.hp` is kept against the character's own maximum; `hpNow(T)` and `hpMax(T)` are what shows. `playState()` now always returns the same object.
- **Roll20** (`86-roll20-buffs.js`): `r20BuffLayer(values)` gives the fields and rows of the sheet's own Buffs section that differ while buffs are on. It only works them out; the live link writes them and puts the old values back.
- Save: `C.play.buffs` and `C.play.quick`, both optional; older saves open as before.
- Tests: `buffs.js`, `buffs-roll20.js`.

## v0.47 (new lists of tested builds with rank graphs)
Data as v0.46: splice.py is enough. Save `rev` is 47 (hero points, see below).

### Lists of tested builds
- **Legacy builds** (`53-legacy.js`, `53-legacy-data.js`, new; test `legacy-builds.js`): builds that were on a list in an earlier version, and all other plans of a class guide, stand behind a "Show legacy builds" button at the end of the class list and the play style list. `classPlans(cls, list)` and `styleBuilds(id, legacy)` read both kinds. After a new cut run `tools/legacy_builds.js`; `tools/check_plans.js --legacy` checks them. The Start tab's card has the id `classBuilds`.
- **Lists** (`52-play-style-data.js`, `53-class-builds-data.js`): every candidate was made and ranked again at levels 5, 8, 12, 16 and 20 together, after a check against the virtual table's fights (`v0.47-work/lists/NOTE.md`). The class lists now also draw on our own play style builds.
- **Ranks for each level**: `PLAY_STYLE_BUILDS` rows are `[from, name, score, ranks, more]`, `CLASS_BUILDS` rows have `score` and `ranks`; `RANK_LEVELS` (`52-play-styles.js`) says for which levels. `styleBuilds()` and `classPlans()` hand them on.
- Spy and infiltrator lists Rodger and The Ninth Face (asked for by name: `asked_for` in the simulator's leave_out.json keeps them there).
- **Picks to 20th level** for the builds that are new on a list (`54-plan-picks-data.js`).
- **Rank graph** (`53-build-ranks.js`, new; test `build-ranks.js`): a graph button on every listed build shows or hides a line graph of its `ranks`. Drawn in place, no `render()`; not saved with the character.

### Choices that belong to another choice
Layout only; what is saved doesn't change. New file `66-nested-choices.js`, new test `nested-choices.js`.
- **A pick that comes from another pick stands indented right below it** (slayer talent "Ranger Combat Style" and its style, a kineticist's element and its blast, a medium's spirit and its taboo...), on the class choices card, the sheet, the level-up panel and in the order of the exports. The row of such a pick in `CLASS_CHOICES` says where it belongs with `under`; `SUB_PICKS` rows get it by themselves. A new choice that depends on another one needs `under` too.
- A choice made on another card (a sorcerer's bloodline, a wizard's school) is named behind the rows it opens: "Dragon type (from Draconic Bloodline)".
- A talent taken again shows the one-time pick it goes by: "Ranger combat style: Archery (chosen at level 2)".
- `choicePicks()` rows have `depth`.

### Pop-up windows and the guide page
Code and layout only. New file `69-popups.js`, new test `popups.js`.
- **One way to open and close pop-ups** (`69-popups.js`): welcome panel, search, compare, one-page summary and build guides. A click on the dimmed part beside one closes it, Esc closes the top one, the focus goes back. Selecting text and letting go beside it doesn't close it. The five files no longer have code of their own for this.
- **Guide page** (`template.html`): its title box and level bar no longer take the look of the page's top bar and tabs; those rules now say `body>header` and `body>nav`. The page behind is covered to the window's edge, the guide is as wide as its text, its buttons stay in reach while scrolling.

### Roll20 exports
- **Community sheet sheet** (`86-roll20-community.js`): "Artistry" and "Lore" get a kind in brackets, a pack's second same animal a number. Without them that sheet's importer stopped part-way.
- `87-roll20-ui.js`: the steps say what to do when an old v0.1 helper is still installed. When the page can't see the helper it says so and what to switch on, by browser (`r20NoHelper`). `roll20.js` has a case for each fault.
- **No backup** (`88-roll20-send.js`): the backup before a direct send can be turned off in the send window (`PREFS.r20NoBackup`). On by default.
- **Official sheet** (`86-roll20-official.js`, `86-roll20-common.js`): attacks name the ability for the attack roll and for damage; racial traits show their race points; racial traits, character traits, each class by level, feats and spells stand in order (row ids count up, `_reporder_repeating_<section>`); everything with uses per day is also a row under Spells, Spell-Like (`r20LimitedRow`) with the sheet's own counter. `r20Features` entries have `kind` in place of `general`.

### Gold by level
- **Gold by level** (Gear & wealth tab, beside the budget): hover, Tab to it or tap for the recommended gold at every level, with the character's own level marked. Breakdown key `wbl` in `76-breakdowns.js`, from `usualWealth()`. New test: `gold-chart.js`.

### Soul kinds and hero points
Code only (homebrew.json and data.json unchanged). Save `rev` is 47: `used.hero` (boxes ticked) becomes `hero.pts` (points held). New field in a save: `hero`; `gear[].charges`; `homebrew['soul-orthodoxy'].ability` and `.sub`; `play.stable`. New test: `soul-kinds.js`.
- **Hero points** (`57-hero-points.js`): tracker on page 1 of the sheet, the Play screen, the SoulKind tab and the one-page summary, with the Hero points option or the Gambit house rules. A new character has 1 point, holds 3 at most, gains 1 a level (Hero's Fortune, Blood of Heroes, Luck of Heroes and the Heroic racial trait count); "New day" no longer refills them. Every use has a button: +8 on the next d20 roll, +4 on the last, reroll (also in the roll log), recall, cheat death... Roll20 and Foundry get the points held.
- **SoulKind tab** (`74-soul-view.js`): shown with the Gambit house rules. Soul kinds left the Homebrew tab and the "Special abilities" list; the sheet has a section for the one held.
- **The thirteen soul kinds** (`57-soul-kinds.js`): `SOUL_USES` (hero point uses), `SOUL_FX`, `SOUL_ROLL`, `SOUL_TOOLS`, by entry id. A part named "Hero point: X" in any pack's soul kind gets a button by itself.
- **Orthodoxy Soul** (`57-soul-orthodoxy.js`): a 1st-level class ability at character level (`SOUL_CHOICES`, `SOUL_BARRED`, `SOUL_ASK`, `SOUL_ABILITY`): numbers, Play switches, uses a day, granted feats, sheet and exports, under the class name `SOUL_CLASS`.
- **Play**: a full attack is rolled first attack first; an attack option can multiply the finished damage (`times`, `rowTimes`).

### Rodger, the Disguise build, and what he showed missing
Our own plan "Rodger" (`53-workshop-data.js`, picks in `54-plan-picks-data.js`) for Spy and infiltrator, and "The Ninth Face", a sharper version with nine classes. No change to saves except the pick `choices.Medium.boon`. New test: `disguise.js`.
- **Point buy of a plan**: a WORKSHOP row may carry `buy` (`53-workshop.js`), for a plan whose scores Quick build would not guess.
- **Conditional and flat bonuses**: No Name (`34-feat-sometimes.js`), Low Templar's flag of convenience (`35-prestige.js`, `38-other-class-fx.js`), a medium's Trickster seance boon as a pick (`66-option-effects.js`, SUB_PICKS; `says` names the source of its bonus), disguise, healer's and climber's kits and the alchemist's lab (`GEAR_FX`, `50-templates.js`).
- **Fate's Favored** raises every luck bonus by 1 (`raiseLuck`, `21-trait-rows.js`).
- **Requirements** (`35-prereq-checks.js`): grit and panache count as each other; "no levels in a class that has X" looks at the class table.
- **Archetypes of different classes** are never reported as a conflict (`archConflicts`, `30-calc.js`).

## v0.46 (Quick build makes the plans as written)
Code only, except new entries in `54-plan-picks-data.js`. New fields in a save: `comp.pack`, `comp.levels` (packs of companions). New files: `75-companion-pack.js`, `92-quick-animals.js`. New test: `quick-plans.js`.
- **Gear a plan names** (`92-plan-weapon.js`): shields (light, heavy, tower, buckler; from the weapon, gear or pitch text, else from shield feats), a second enchanted gun or side blade, a weapon that changes by level ("until 5th, then ..."), gauntlets, no weapon for natural attackers (amulet of mighty fists and a Strength belt instead), bracers for bare-handed monks of two classes, full plate for a plan that takes the feat, the headband the plan names, else that of the score it raises, no armor for a synthesist. Metal cartridges for advanced guns (`67-kits.js`).
- **Kit cache** (`67-kits.js`, `planKit`): the key holds everything a plan changes. Before, a build could get armor meant for the build made before it.
- **Named gear** (`54-plan-picks.js`, `clearPlaceFor`): a phantom or eidolon shares its master's item slots, so a named amulet takes the place of the pet's; it goes to the pet when it is the same kind.
- **Animals** (`92-quick-animals.js`, `75-companion-pack.js`): planned companions and mounts, and packs that share the druid level, each with its own numbers on the Companion tab, the sheet and in the exports.
- **Class powers**: Esoteric Knight's infusions and utility talents (`34-kineticist.js`), focus powers and schools of Psychometrist, Battle Host, Sha'ir, Secret Broker and Necroccultist (`66-choice-lists.js`, `66-options-archetype2.js`), a medium's usual spirit from the plan and Spirit Focus; archetypes that trade the spirit bonus have none (`66-option-effects.js`); Energy Font counts as channel energy, Armor Focus as armor training (`35-prereq-checks.js`); a brawler's flurry has rows for close and monk weapons (`63-martial.js`).
- **Picks** (`92-quick-picks.js`, `92-quick-fill.js`): eidolon evolutions a plan names that open at a level or size, Skill Focus and Improved Critical with the skill or weapon carried, trait skills in brackets.

### Occult class rules
From `v0.45-work/class-builds/group-5/builder-bugs-v046.md`, faults 7 to 23. Code only. New test: `occult-rules.js`.
- **Kineticist** (`34-kineticist.js`): a talent an archetype gives counts for requirements; Kinetic Chirurgeon takes no infusions and Elemental Ascetic no Expanded Defense (`KIN_BARRED`); the pick for an element chosen again has its own slot; Extra Wild Talent takes a talent four levels lower; the element of 7th can only come again at 15th if it is the primary one. `kinHas` moved here from `92-quick-picks.js`.
- **Occultist** (`14-casting-archetypes.js`): spells known follow the implement schools (`KNOWN_RULES`, `spellSchools`), panoplies teach none, and a school with no room left is not offered (`schoolOpen`).
- **Psychic**: Amnesiac's spells known; major amplifications from 11th, not from Extra Amplification.
- **Shaman** (`66-class-choices.js`, `66-choice-lists.js`): Extra Hex stays with the character's own spirit; Unsworn Shaman's minor spirit hexes, several wandering spirits and spirit magic from 2nd level.
- **Mesmerist**: Vox spells; masterful tricks from 12th. **Veiled Illusionist**: its veil illusions, on the list of the class it advances (`by` rows in `ARCH_SPELLS`).
- **Archetypes** (`archReplaces`): a feature an archetype alters under a longer name is not counted as replaced (Vox, Tome Eater, Unsworn Shaman, Soul Warden).
- **Quick build**: no armor for the Elemental Ascetic, an esoteric diadem for void and wood kineticists, occultist spells only from known schools.
- **Plans name their picks to 20th level** (`54-plan-picks.js`, data in `54-plan-picks-data.js`, written by `tools/plan_picks.py`; `tools/check_plans.js` shows what a plan leaves open): 829 plans, 81 shared spell lists.
- **Domains**: inquisitors, Divine Hunters and others who take a domain at a low level were offered 119 of 216; now all (`optionLevel` in `66-class-choices.js`).
- **Unsanctioned Knowledge** gives its four spells as picks on the Class tab (`14-archetype-spells.js`).
- Rogue talents of two classes: none twice. A plan's changes to its kit never reach another plan's kit (`kitDone`). Weapon Specialization needs the focus on that weapon. "Skill Focus (Knowledge [arcana])" in a plan keeps its skill.
- `tools/fix_workshop.js` replaces plans of our own by corrected versions.

### Faults found by the plans to 20th level
- **Weapons** (`92-plan-weapon.js`, `92-quick-picks.js`): bare hands and claws are recognised without a Weapon entry; an inquisitor's, cleric's or warpriest's god favors the plan's own weapon when only a god can teach it; a warpriest's focus weapon is the one its entry names.
- **Class picks**: hexes for Divine Scourge and Hexenhammer, a Preacher's extra determination, the rogue talent of a nature fang's or sanctified slayer's Rogue Talent (`addSubPick`), Point-Blank Master for archery rangers from 6th level (`STYLE_LATER`). A dual-cursed oracle's two more revelations had two rows: one now (rev 46 moves the old picks), in class level order (`byClassLevel`). Extra Revelation and the like take the pick in their brackets first, when the entry does not name it (`extraNamed`).
- **Bare hands** (`33-class-attacks.js`, `UNARMED_AS_MONK`): Iron-Ring Striker, Esoteric, Brawling Blademaster, Brute and Hidden Perfection God Paladin deal a monk's unarmed damage; a plan's fist rows follow the amulet of mighty fists worn.
- **Archetypes**: Courtly Hunter and Sixth Wing Bulwark lose the feats their texts trade away. A silver champion's drake gets the mount power for free once it is big enough.
- **Spells** (`30-calc.js`, `14-archetype-spells.js`): Expanded Arcana raises the limit of spells known (`expandedArcana`) and Quick build picks the spell; hunters know every summon nature's ally for free.
- **Skills**: Versatile Comedy lets Perform (comedy) stand in for Bluff and Intimidate (`stands` in `OPTION_RULES`).
- **Gear**: characters healed by negative energy get inflict wands and potions (`healedByNegative`).

## v0.45 (tested builds and guides for them, rules fixes)
Save `rev` is 45: spells saved as "Summon Monster 5 (Summon Monster V)" become "Summon Monster V"; numbers changed too. Data REBUILT (levels of a few class options), splice later versions from this page. The builds and the build guides come from `v0.45-work/` in the project files (simulator, lists, texts); data files here are written by its tools, not by hand. More build guides follow in v0.46: only `build-guides.json` changes.

### Play styles and class builds, strong and fun
In numbers: 31 styles with 770 rows, class lists for all 41 normal classes with 399 builds, and 106 builds with their own guide. The others follow once the builds have been played in the table simulator. Builds the builder doesn't make as planned yet are on no list (`leave-out.json`, `leave_out.json` in the project files).
New files: `53-workshop.js`, `53-workshop-data.js`, `53-class-builds.js`, `53-class-builds-data.js` (the suggested builds of each class; `PLAN_FIXES` corrects guide plans), `53-build-guides.js`, `53-guide-links.js`, `build-guides.json` (a guide of two or three pages for a build, printed by `buildGuidePrint`). Tests: `play-styles.js`, `class-builds.js`, `build-guides.js`.
- **Play styles** (`52-play-styles.js`): 31 styles (new: Spy and infiltrator). Each list is half strong builds (the top quarter of those tried) and half fun ones (unusual, from the rest, with a line on what makes them fun). Rows are `[from, name, score, more]`, `more` = `{ fun, w, sharp, race }`. The support styles are scored by how much better a party of four does because of the build, the talkers and spies by their skills.
- **Workshop** (`53-workshop.js`): `WORKSHOP` holds plans that are in no guide, written short; `workshopPlan()` turns one into a guide's build path, so Quick build, the ratings and the steps treat it like any other. `C.template.path` is then `workshop:<name>`. `tunedPlan()` makes a copy of a guide's plan with another weapon or sharper scores. The guides stay as written.
- **Reading a plan** (`50-templates.js`, `92-quick-picks.js`, `92-quick-fill.js`, `92-plan-weapon.js`): class features written in lower case aren't read as feats; the first mention of a score wins; default increases go to the highest score; archetypes from Class and Specialization entries; talents that can be taken again; short names (Owl, Bat); picks in the plan's order; a second round of picks after the feats (Extra Hex and the like); alignment before the picks; light armor for Dexterity plans, none of metal for druids and shifters; a feat without a slot goes to the next slot it fits or is reported.
- **Companions** get their feats and ability increases from Quick build (`quickCompanion`).
- **Speed**: druid domain rules and held feats are read once per build (`36-archetype-bonds.js`, `68-steps.js`); a druid with a domain builds in under a second instead of ten.
- **Rapid Shot** (`38-table-effects.js`) adds no shot to an off-hand row.

### Attack rows and checks
From the play style check (`v0.45-work/checks/simulator-findings-1.md`). Code only. New test: `attack-rows.js`.
- **Attack options** (`38-table-effects.js`): Manyshot and Dragon Style / Dragon Ferocity are switches on the Play screen and lines on the sheet; Power Attack and the like work on a flurry. An option or state can also give `plus` (extra dice) and `note` (a line for the row); `STATE_ROW` (`38-class-fx.js`) has them for bane (2d6, 4d6 from 12th) and precise strike (only light and one-handed piercing weapons; says what a critical hit doesn't multiply).
- **Fast bombs**: a bomb for each attack; Rapid Shot and Point-Blank Shot count for bombs (`thrown`), Deadly Aim doesn't.
- **Furious** weapons count while a rage is on. **Weapon size**: weapons grow with demonic bulk and titanic rage, and a Large character's weapons have Large dice (`weaponDice`, was the Small dice).
- **Mithral** no longer hides that you aren't proficient with the armor (`armorTypeOf(g, asMade)`); elven chain stays light in all ways.
- **Gambit check**: the Elephant in the Room's own versions of feats aren't called banned third-party content.

### Archetypes, requirements and picks
From the checkers of the class builds (`v0.45-work/class-builds/`, `v0.45-work/checks/`). Code only. New test: `class-exceptions.js`.
- **Requirements met another way** (new `35-prereq-exceptions.js`, asked by `checkFeat` and `classReq`): tables for abilities (Brawler's Cunning, swashbuckler finesse, Dual Expertise...), feats a class counts as having, class levels and attack bonus that count as others (Skirnir, Kensai, legendary champion, a shifter's druid level) and options that waive a feat's requirements. "Character level 7th" was read as caster level; core and unchained monk levels both count; Weapon Focus and Improved Critical say when you aren't proficient; a feature an archetype gives later (sky druid's wild shape) isn't held before.
- **"Extra Hex" and twelve feats like it** add their pick (`EXTRA_PICKS`, `extraPickSlots`, key `3_x1`); rogue talents have `rogueTalentSlots`. `featsStored(name)` (was the Legendary Samurai's own) reads feats without building the slots.
- **Archetypes**: urban rages carry everything that counts while raging (`sharedRage`), Hidden Slaver Tribes Demon Dancer's totems (`GIVEN_OPTIONS`), Greensting Slayer, Eldritch Scion, Eldritch Scoundrel (`ARCH_SNEAK`), Mutation Warrior's mutagen (`BREWERS`), Arcane Bomber's bombs, Id Rager's psychic magic, witches without a patron, Hoaxer's major hexes, Battle Scion's prowess, aspects of Weretouched and Feyform Shifter (`OWN_ASPECTS`), wizards without a school (`schoolGone`, `schoolPowersGone`), Mysterious Avenger's whip.
- **Flurry of blows** has a row for each monk weapon (thrown weapons for a Far Strike Monk); shuriken are found under their own name.
- **Class levels in an option's own text** ("must be at least 8th level to select this lore") are read for prestige classes; Hidden Viking Guard dedications and True Mutagen have theirs. A crossblooded rager can't pick one bloodline twice.
- **Sneak attack from an archetype** counts for feat requirements (`archetypeSneak`); Cult Leader has its dice; Chosen One has no divine bond; Knight of the Sepulcher loses one smite good, not all; Disenchanter's bonus feats grow at 6th and 12th; Reformation inquisition uses Wisdom.
- **Smaller ones**: the starred bonus feats of a bloodrager's bloodline count his levels as fighter levels (`markedByBloodline`); a skald's versatile performance has the five kinds its text names; the six grand discoveries need alchemist level 20.
- **From the VTT's issue list**: a mindchemist has no mutagen (CB93); mutagens of a Mutation Warrior and a Mutagenic Mauler and cognatogens have a row under uses per day (CB94, `BREW_DOSE`); an unchained rogue's Major Magic is once a day for every two levels (CB95); True Mutagen picked too early says so.
- **Speed**: options are looked up in an index (`optFind`), a bloodline's text is read once (`readBloodline`), the firearms are listed once: crossblooded sorcerers and trench fighters build in about a second instead of two and a half.
- **Eidolon subtypes** are those within one alignment step of the summoner. **An amulet of mighty fists** marked for a companion, eidolon, phantom or familiar counts (`companionGearFx`).

### Spells, abilities and lists you can open; phones
From the owner's own checks on the phone. Code only. New tests: `spell-names.js`, `ability-folds.js`, `narrow-screen.js`.
- **One lookup for spell names** (`spellParts`, `spellNamed`, `normSpellName` in `00-core.js`, `spellLink` in `70-views.js`): the whole name is tried first, brackets count as a tag ("(quickened)") only after that. 29 spells with brackets in their own name (all Summon Monster and Summon Nature's Ally, Burning Arc (Hidden Sultanate)...) showed "not found" on the Spells tab and lost their data on the sheet, in tactics and in the exports. The summoning spells now have their plain name.
- **Spells in domain and bloodline texts** (`textSpell`, `64-divine-arcane.js`): footnote stars, book initials, notes in brackets and misprints no longer hide the spell (about 45); domains that only change another one take its spells.
- **Class & levels tab**: abilities stand there by name with their short facts, and open their whole text in place (`abilityFold`, `65-ui-kit.js`), also the chosen traits; class features in the level table open their rules (`featureLink`). Nothing on the tab is cut off with "…" any more.
- **Feat slots that take only certain feats** have a search list of their own: what the slot may take at its level (`fillSlotList`).
- **Elephant in the Room** labels: only feats it changes or adds carry its name; feats it reprints unchanged were marked THIRD-PARTY.
- **Phones** (`stackTables` in `70-views.js`, `max-width:600px` in the template): every table with a heading row stands as one block per row with its headings; class `slide` keeps a table whole.
- **A plan's spells** are found in any word order ("greater invisibility") and come first in Quick build.

## v0.44 (play styles, tested builds, archetypes that lost too much)
Save `rev` is 44 (no conversion; numbers changed). Data as v0.43, but splice later versions from this page. New tests: `play-styles.js`, `occult-picks.js`. `tools/unname_source.py` leaves the file names of guide PDFs alone.
- **Archetypes and stepped features** (`30-calc.js`): an archetype that takes one step of a growing feature ("trap sense +3") takes only that step (`archReplaces(an, f, step)`, `stepHeld`); danger sense goes with trap sense for unchained classes; "spirit magic" no longer strikes out "spirit". Sixteen archetypes gave up a feature too few, four a pick too many (`13-archetype-fixes.js`).
- **Occult options**: psychic disciplines and amplifications, all 16 shaman spirits at each step, arcanist exploits (`66-option-effects.js`).
- **Play style** card on the Start tab (`52-play-styles.js`, data in `52-play-style-data.js`): 30 styles instead of classes; each lists the builds of every class in the top quarter at that style's own simulated test (305 entries, 252 different builds of 624 tried). "Build it" is Quick build with that plan (`qbBuildPlan`). The data is written by `style_sim.py` and `mkstyles.py` (project files, `character-builder/v0.44-work/arcane-snipers/sim/`), not by hand. Hidden in Plain mode.
- **A race made for the plan** (`52-plan-race.js`): the play style builds come with a custom race of exactly 25 race points around the plan's best score, one recipe each for fighting, magic, tanks, stealth and skills; also in Quick build's list of races. A plan that needs its race keeps it.
- **Ready-made builds** (`51-ready-builds.js`, `51-ready-data.js`): Quiet Contract (slayer), Longcast (magus), Gunmage (wizard), Two-Book Marksman (cleric), Skyghost (unchained rogue), at every level; on the Start tab, in Quick build's plans and under Play style. They turn on the Gambit house rules and the Elephant in the Room, and say so.
- **Gambit gestalt** (owner's rule): with both switches on, every level gives its favored class bonus, prestige levels too (`everyLevelFavored`, `favoredClasses`). Gestalt is no longer flagged as against the Gambit rules.
- **Quick build buys the plan's weapon** (`92-plan-weapon.js`): 159 build paths named a weapon their class's kits don't have and got another one (the paladin with a pistol plan got a greatsword).
- **Speed**: the animals an archetype allows are worked out with one level count, not one for each animal: a mounted barbarian builds in 0.6 seconds instead of 8. `weaponOf` no longer loops on a name with unmatched brackets.
- Tests: new `play-styles.js`; `favored-class.js` has the gestalt rule. No save-format or data change.

## v0.43 (the check, second pass)
What the v0.42 check had left as text only. Every suite passes; `run.js`: 0 errors, 546 of 669 paths clean, as v0.42. Save `rev` is 43 (conversion: items, traits and racial traits that still hold an older version's reading are read again; what the player typed stays). Data REBUILT, splice later versions from this page. New tests: `natural-attacks.js`, `shifter-forms.js`, `companion-master.js`, `hybrid-occult.js`, `bloodrager-bloodlines.js`.
- **Natural attacks** from races, feats, bloodlines, rage powers, discoveries, hexes and archetypes are on the Attacks table (`33-natural-attacks.js`, one table per source). Dragon disciple levels count for the draconic bloodline.
- **Shapes** of the rare shifter archetypes (`37-wild-shape.js`); states that change size change CMB and CMD the right way (`growFx`).
- **Companions, mounts and familiars** get what their master's features give them (`75-companion-master.js`). 130 class and race pairs had no favored class bonus to pick.
- **Core and base classes**: 42 archetypes no longer keep picks they trade away, about 90 missing archetype picks (`66-options-archetype2.js`), features borrowed from another class (`39-borrowed-features.js`), oracle curses by level, about 45 rage powers and 50 revelations (`66-option-effects.js`).
- **Hybrid, occult and vigilante archetypes**: the missing smaller bonuses of about 70 (`39-hybrid-occult.js`), the powers of all 24 bloodrager bloodlines (`39-bloodrager-bloodlines.js`), about 20 kineticist talents. Enlightened Bloodrager and Prowler at World's End could not pick a bloodline. The effects reader dropped conditions that don't start with "vs" or "when" (about 20 archetypes lost skill bonuses).
- **Feats and items**: 496 feats with a bonus that counts only sometimes list it under "Only sometimes" (`34-feat-sometimes.js`); about 100 artifacts, cursed items, implants and tattoos (`36-gear-special.js`).
- **Traits and races**: about 210 traits and 45 racial traits (`21-trait-rows.js`), senses (`19-race-senses.js`), alternate traits with their own ability modifiers.
- **Gods without names, everywhere** (owner's rule): 456 names are replaced in all rules data, option names, guide texts and the source. `paizo-extra/god-names.json` holds the names and stand-ins, `unnamed.py` replaces them in the data (last step of `build_data.py`), `tools/unname_source.py` in the source: **run it after every change that brings a name in**. `assemble.py` stops when one is left. Older saves are converted by fingerprint (`19-renamed.js`); what the player typed stays. The guide PDFs are not changed.
- **Gods**: 447 entries with obediences and boons (`paizo-extra/deities.json`, `66-obedience.js`).
- **Technology Guide** gear, 263 items with cybertech rules (`67-cybertech.js`, `36-gear-technology.js`), at the "high" technology level only.
- **More options**: five archetypes only the unchained summoner has, anointings, psi-tech amplifications.
- **Speed**: `charLevelOf()` counts levels once.

## v0.42 (the whole builder checked)
Asked for by the owner: make sure every system works, every character creation option is in, and find what is missing or changes nothing. Six areas were checked against the rules text. Save `rev` is 42 (conversion: traits, alternate racial traits and magic items whose effect is still what an older version read are read again; what the player typed stays). Data REBUILT, splice later versions from this page. `run.js`: 0 errors, 546 of 669 paths clean (v0.41: 543; more prerequisites are decided now, so a path can also lose its clean mark). New tests: `quick-fill.js` (178), `core-classes.js` (5,346), `other-classes.js` (2,260), `other-class-states.js` (3,650), `missing-options.js` (1,173), `feats-races-gear.js` (141), `resources.js` (113), `exports.js` (1,394).
- **Class powers count**: domain, bloodline and school powers that are always on (`34-granted-powers.js`, `35-bloodlines.js`), class immunities, damage reduction and talents (`38-class-fx.js`), about 170 class options that were text only (`66-option-effects.js`), prestige class feats and picks (`35-prestige-feats.js`, `35-prestige-picks.js`), options only an archetype has (`66-options-archetype.js`, `33-archetype-feats.js`, `13-archetype-fixes.js`), what a class's bonus feats may be (`35-class-bonus-feats.js`). Focused arcane schools can be chosen.
- **Archetypes of the core, base and alternate classes**, each compared with its text: about 450 rows of defenses, senses, speeds, skills and Play switches (`39-archetype-*.js`), bonus feats some 75 archetypes give (`33-archetype-feats2.js`), the training twelve fighter archetypes should keep, combat styles of ranger archetypes.
- **New options**: familiar archetypes, drake companions, paladin oaths, bardic masterpieces, monk vows, dares and deeds, traps, second curses, Hidden Order Knight orders, the five NPC classes, the gods of the core pantheon (`66-deities.js`), about 900 items (artifacts, cursed items, vehicles, mounts, food).
- **Gods without names** (owner's rule): every place where a god is chosen lists it by alignment, domains and favored weapon, never by its name. Quick build picks one that grants the chosen domains (`quickDeity`). The "Faithful" combat styles go by their first feats, the mythic abilities and domain variants filed under a god by alignment and weapon or by domain, and the lists of associated gods are gone from the domain texts. A name typed by hand stays. Official names of feats, spells, items, traits and prestige classes, and rules text, still contain such names. A save that holds a renamed style, variant or mythic ability shows the old text; pick it again.
- **Optional official rules** (`38-optional-rules.js`, `66-variant-multiclass.js`), off by default: variant multiclassing, fractional bonuses, automatic bonus progression, background skills, hero points, stamina, wound thresholds, wounds and vigor. Age, height and weight.
- **Feats, traits, races, gear**: about 120 more feat bonuses and drop-downs for feats with a choice (`34-feat-rules.js`), traits read better and traits with a choice of benefits (`21-read-bonuses.js`, `73-trait-options.js`), about 380 magic items (`36-gear-rows.js`), items with a choice (`36-gear-options.js`), items that raise a class feature (`36-gear-levels.js`), armor and weapon abilities (`36-armor-abilities.js`, `34-weapon-abilities.js`). Prerequisites such as race, deity, class features and spells are decided instead of "check" (`35-prereq-checks.js`).
- **Play mode**: conditions, attack options and class states (rage, smite, studied target, mutagen...) change the numbers while ticked and never touch the character (`38-table-effects.js`, `38-other-class-fx.js`).
- **Per-day uses**: one list (`82-resources.js`, `81-uses-text.js`) feeds the sheet, Play, the one-page summary and the exports. The class-module hook `trackers(R, box)` is gone; `resources(R, n)` returns rows.
- **Exports**: uses, companions, familiars, eidolons, wild shape, defenses, situational bonuses, proficiencies, weapon ranges and class picks reach Roll20 and Foundry (`85-vtt-extras.js`, `98-foundry-creatures.js`, `66-module-picks.js`).
- **Quick build** (`92-quick-fill.js`) finishes the character: repairs plan feats that aren't legal here, fills open feats, traits, spells and skill ranks, spends the gold left after the kit, buys ability scores for a class without a guide. It starts in the class that was picked when a plan for it exists. It takes a kit whose weapon the character can use (`qbKitChoice`), and a god that favors it. "Fill the rest for me" on the step cards does the same for one tab.
- **Level up** panel handles gestalt, prestige classes and features an archetype changes, and no longer re-opens after it was closed.
- **Hit points**: a method drop-down (average, rolled, maximum); typed rolls used to change nothing. `R.hp.main` is the number every view and export uses.
- **Fixed on the way**: switching class wiped mythic, skill abilities and leadership; the companion's skills and tricks were never shown; a casting score too low for a spell level is a CHECK.
- **Speed**: `coptKey`, `tkey`, `companionList` and `namedOptions` are worked out once; `tests/quick-fill.js` fails when a calculation takes over 45 ms.
- **For the VTT**: it must stop adding keen, agile, adaptive, impact, close weapon mastery, gunslinger initiative and always-on domain or bloodline bonuses itself, or they count twice.
- **Not covered**: Wildborn's feat instead of a rage power, Sword-Devil's second style, Consigliere's teamwork feats, archetype natural attacks as attack rows, legendary gifts, consolidated and grouped skills, scaling items, Spheres of Power; gods outside the core pantheon can be typed, nothing is checked for them.

## v0.41 (Legendary Samurai guide)
Asked for by the owner: "Please write the guide." The Legendary Samurai has a class guide (v1.0, 218 ratings, 13 build paths), so its ratings, build paths and Quick build work like any other class's. Tests: `tests/legendary-samurai.js` (595) now builds all 13 paths by Quick build and checks archetypes, techniques, open picks and legality.
- **Build paths can name alternate class features**: `fromBuildPath()` reads an "Alternate feature(s)" entry like the Archetype entry, and the colon in a name such as "Alternate feature: Weapon Training" no longer ends the list.
- **Techniques at their own level**: `lsPlannedTechnique()` (the `plan` hook of the `tech` choice, `61-legendary-samurai.js`) takes the technique that level's line of the followed path names.
- **Gear kits**: the class's kits are matched to the guide's paths (`p`); new kits Nodachi reaver and Bare hands. Quick build used to buy armor for the unarmored path.
- Data REBUILT with the new guide file, so splice later versions from this page. No rules numbers changed: save `rev` stays 40.

## v0.40 (legendary samurai)
Asked for by the owner: "Add legendary samurai to the character builder." The Legendary Samurai of Legendary Games (2018, third-party, Open Game License), next to the official samurai. New `third_party.py`, `third-party/legendary-samurai.json`, `61-legendary-samurai.js`. Test: new `tests/legendary-samurai.js` (529).
- **What is in it**: the class, 22 iaijutsu techniques, 14 kiai arts, 10 archetypes, 6 feats, the six favored class bonuses open to any race, and the book's 16 alternate class features as archetypes named "Alternate feature: ...". Its text is on the class, technique, archetype and feat windows. No class guide yet, so no ratings or build paths.
- **Third-party classes in general**: a class from another publisher is one JSON file in `third-party/` (format: top of `third_party.py`), plus a module when it has rules of its own. `D.third_party` holds the credits (Section 15).
- **Engine, usable by any class**: `at` of a class choice may be a function and list a level twice; `given` names options the class has by itself; `exact` archetypes (typed in, not read from text) and `stacks` (archetypes the text lets combine); `CLASS_FITS` (weapons a class names by kind); `UNARMED_AS_MONK`; `PET_ARCH.of/as` (an archetype that copies another class's eidolon, `petLike()`); favored class bonuses for every race (`fcb` of a class record, key `race:<class>:Any race`); casting rows whose ability is a function, and a spell-less class that casts like a ranger keeps the ranger's caster level.
- **Gambit**: rule R0002 (no third-party content) now names third-party classes as well.
- **Reading of the rules**: the class table puts warrior's grace at 2, 6, 12, 18 and 20, the rules text at 2, 6, 10, 14 and 18. The builder follows the text and says so under ASK YOUR GM.
- **Not covered**: Samurai Spherelord and Combat Training need Spheres of Power and Spheres of Might (text only). Five allowed social talents (Friend of a Friend, Gauge Talent, Gist of It, Keep 'Em Talking, Show Off) can be picked, but their text isn't in the reference files. Bonuses that depend on the moment (challenge, sheathe block, banner, spirit weapon strike) are shown, not added in.
- Data REBUILT (`build_data.py`), so splice later versions from this page. **Save `rev` is 40**, no conversion.

## v0.39 (summary and tactics from the choices)
Asked for by the owner: the 30-second summary and tactics on the sheet stayed the sample bard's text whatever was built. New modules `79-tactics.js` and `79-tactics-data.js`. Tests: new `tests/tactics.js` (31).
- **Automatic text** on sheet page 4: role, before a fight, first round, every round after, what to keep in reserve, what to watch out for, skills, and the followed guide build path in the guide's words. Made from classes, archetypes, feats, chosen spells (with DCs), class picks, attacks, companion, saves, AC and hit points each time the sheet is drawn, offline, in under 1 ms.
- **The player's own text wins.** `C.summary` and `C.tactics` now hold only what the player wrote; empty means automatic. "Write my own" starts from the automatic text, "Back to the automatic text" returns to it (Undo replace brings the text back).
- **Cause of the old behavior**: sample builds and build paths stored the guide's text in those two fields, and `switchClass()` kept it. They no longer do. **Save `rev` is 39** with a conversion that drops a text that matches a guide's word for word (`isGuideText`); anything else counts as the player's.
- **Plain mode** writes nothing automatically. The Roll20 and Foundry exports carry the text and say when the builder wrote it.
- **Known**: the advice is general. An archetype that changes a feature without replacing it keeps the feature's usual line; archetype, prestige and picked abilities are listed by name and action, not explained. Homebrew and mythic abilities are not in the text.
- Code only, spliced from the v0.38 page.

## v0.38 (proficiencies on the sheet)
Asked for by the owner: the sheet didn't say what a character is proficient with, firearms under the Gambit house rules included. New module `77-proficiency-view.js`. Tests: new `tests/proficiencies.js` (43).
- **Proficiencies** is a section of its own on page 1 of the sheet, under the attacks: weapons, armor, shields. Only what goes beyond "all simple (and martial) weapons" is named one by one. Hover or Tab to an entry to see who gives it. The one-page summary has the same as one line.
- **Gambit house rules**: everyone is proficient with all firearms (the owner's reading of R0002), marked HOUSE RULE. v0.37 made guns simple weapons, which left wizards, druids, monks and others without "all simple weapons" at -4.
- **Technology level**: with commonplace guns or guns everywhere, "firearms" is listed for those whose simple or martial proficiency covers them.
- `profSources()` (13-proficiency.js) lists who gives what; `profHeld()` adds it up for the attack rows, the feat checks and the sheet, so they can't disagree. A new source of proficiency goes there.
- **Fixed on the way**: magus armor at 7th and 13th level and skyseeker heavy armor were never counted; proficiency from traits (Hidden Plateau Clans Tattoo, Hidden Frontier Tattoo, Hidden Dead God Sword Training) and the rogue talent Firearm Training counts; a built race's Swordtrained and the weapons typed for Weapon Familiarity count.
- **Not covered**: Heirloom Weapon and Regional Recluse (the builder doesn't ask which benefit was taken) and the Hidden Viking Guard's Clothed in Civilization. A deity's favored weapon is shown as "the favored weapon of ..." because the data has no list of them.
- Code only, spliced from the v0.37 page. **Save `rev` is 38**, no conversion.

## v0.37 (technology level)
Asked for by the owner: pick the campaign's level of technology, as a whole and for each kind of thing, in its own section of the campaign settings. New modules `17-technology.js` and `17-technology-data.js`. Test: new `tests/technology.js`.
- **The section**: folded under Campaign settings on the Start tab, with a one-line summary. One button sets the whole campaign (No limit, Stone Age, Bronze Age, Medieval, MathFinder World, Age of gunpowder, Early 1900s, Science fantasy; these mixes are the builder's own shorthand, not rules), then each line can be changed: guns, modern weapons, explosives, siege weapons, clockwork, science fiction, metalworking. Like the other campaign settings it is kept by New blank, presets, Quick build and a class change.
- **Default is no limit**, so older characters open unchanged. Saved in `C.tech` (`{}`, only the lines that are set). Save `rev` is 37 (35 and older before it) without a conversion: with a gun level set, proficiency, prices and a gunslinger's gun training differ from older versions.
- **What it does**: gear, feats, traits, spells, archetypes, class options, races, kits, guide advice and Quick build leave out what the campaign doesn't have; the search marks it. "Rare" keeps it in the lists with a mark. Nothing is taken off a character: what doesn't fit is a CHECK on the Rulings tab, what is rare is ASK YOUR GM.
- **Gun levels** follow "Firearms in Your Campaign" (Ultimate Combat pg. 135): commonplace guns are martial weapons and early guns and their ammunition cost 25%; guns everywhere are simple weapons at 10%, and gunslingers get gun training at 1st level instead of gunsmith. Prices on the gear list follow the setting unless they were typed in by hand. With the Gambit house rules on, their firearms rule sets price and proficiency; the gun level still decides which guns exist.
- **Magic guns** too: "+1 reliable pistol", typed or made in the item maker, is read by `readArms`, so its base price, its special abilities and its plus follow the setting.
- **Metals** follow the primitive materials (Ultimate Equipment pg. 52-53).
- **To add an item, feat or option that needs technology**: put its name in `TECH_DATA`. The test fails when a name there doesn't exist.
- Not covered: homebrew firearms are always offered; a familiar's and an animal companion's lists are not filtered.

## v0.36 (what a weapon or armor does)
Asked for by the owner: a click on "+1 reliable pistol" in a gear kit showed "Pistol" and "Full text isn't bundled". New module `68-item-text.js`. Tests: new `tests/item-text.js` (47).
- **Weapons, armor and shields** are described in full wherever an item link is clicked (gear kits, gear list, item maker, sample builds, names typed by hand): numbers with the plus and the material worked in, what the plus does, each special ability's rule text (and the ability it builds on: flaming burst shows flaming too), the material, the base item. `readArms()` reads the name; a word it doesn't know is named as such.
- **"What it does"** is on every gear row the builder can say something about, rows from the item maker included. Potions, scrolls and wands show their spell; "Belt of physical might +2 (Dex, Con)" and "lesser rod of extend metamagic" are found. The "?" mark is left for names nothing is known about. The reference price of a magic weapon is that of the whole item, not of the plain one.
- **Equipment text** (weapons, armor, gear, poisons, special materials: 2,190 entries) is packed into the page, by group and unpacked on first use (`LAZY`). The page grows by 0.5 MB. `KIT_TEXT` (kit contents, copied by hand) is gone. The Foundry export gets the text as well.
- **Fixed on the way**: ability names shared by armor and weapons (Ghost Touch, Defiant, Advancing, Spell Storing, Glamered, Impervious, Benevolent) always gave the armor's price and text. `qItem(name, mode)` takes the right one: a ghost touch weapon is +1, not +3. The Spiritualist kit "Ghost hunter" therefore has a +1 ghost touch mace at level 8 and a +3 one at level 12. A saved character that already has that kit keeps its old mace; the kit card counts it as left out.
- **Known**: about 80 abilities whose slot the source gives as "none" (Agile, Answering, Vampiric...) have a description and a price but are still not offered in the item maker's list, because they need rules for which weapon or armor they fit (`abilitiesOf`).
- **data.json rebuilt** (equipment `text`). **Save `rev` stays 35**; splice later versions from this page.

## v0.35 (favored class: right default, racial bonuses by one click)
Asked for by the owner: a gunslinger's favored class said Bard, and the list of racial favored class bonuses could only be read, not picked. New module `34-favored-class.js` (the favored class code moved there from 30-calc.js and 72-race-view.js). Tests: new `tests/favored-class.js`.
- **Cause**: the sample bard the builder opens with stored "Bard" as its favored class, and `switchClass()` kept it. The new class then got no favored class bonus on any level.
- **Fix**: `C.favored` is `''` for "the main class"; sample builds no longer store their own main class there, and `switchClass()` clears it when it names the old or the new main class. Another class picked on purpose stays.
- **Class tab**: a favored class without levels is pointed out, with a button that goes back to the main class.
- **Save `rev` is 35**, with a conversion: a leftover "Bard" on a character without Bard levels goes back to the main class, so its hit points or skill ranks go up by the bonus it missed. Any other favored class without levels is kept and pointed out.
- **Racial options**: a Use button on each (the character's own races; every race with Gambit, with a filter). It fills every level of the class, levels still to come too; a second click puts +1 hp back. The level table and the level up panel offer the same options for single levels. Saved in `C.fcb[level]` as `race:<class>:<race>` (`#2` for a race's second option); `hp`, `skill` and `other` are unchanged. Older versions don't know these picks and give no bonus for them.
- **On the sheet and in the Roll20 and Foundry exports** with the total so far ("6 × 1/4 = 1"). The typed "other" bonus is there too; it was on neither before.
- **In the numbers** when the text always applies: whole skills, concentration, performance rounds, brawler speed, spells known (the limit goes up). Everything that depends on a situation, a class pool (grit, ki...) or a part of a feat or talent is text with its total. Changing the main class takes the old class's options off; another race's option without Gambit is a CHECK.
- Unchained classes use the original class's options; half-elves and half-orcs also have those of their parent races.
- **Known**: the reference files lack some options of the Advanced Player's Guide (human bard, oracle, sorcerer...); type those in.
- Code only, spliced from the v0.34 page. Tests: `favored-class.js` 50; every other suite passes, run.js 0 errors and 530 of 656 paths clean (same as v0.34); 12 more characters in the three export suites.
- **Known, older than this version**: with Gambit on, the Roll20 community sheet file has Artistry and Lore without a kind, which its importer expects.

## v0.34 (campaign settings first)
Asked for by the owner: the rules switches sat under the long preset list. Tests: new `tests/campaign.js` (15).
- **Campaign settings** (Gambit house rules, The Elephant in the Room, 3.5e material, Plain mode, standard, wealth) are the first card on the Start tab, full width, above the steps (`campaignCard()` in 70-views.js, placed by `render()`).
- **The settings stay on** when a character is started or a preset is loaded. Before, New, New blank, the welcome panel and Load set them back to their defaults. All blank starts now go through `newCharacter()` (50-templates.js); Load uses `keepHouseRules`.
- **Load** with The Elephant in the Room on fits the sample build's feats to it (`eitrRefit`), as Quick start already did.
- Code only, spliced from the v0.33 page. **Save `rev` stays 33**; no rules number changed.
- **Known**: the hint under the class buttons says New blank starts at the chosen level, but it starts at level 12 (older than this version).

## v0.33 (archetypes change the character)
Asked for after a Goliath Druid showed none of its archetype's changes outside the text. Tests: new `tests/archetypes.js` (1,510 checks). New modules `14-archetype-spells.js`, `33-archetype-bonuses.js`, `36-archetype-bonds.js`. Every archetype in the builder was read for the kinds of change below; each change is a row in a table, not code for one archetype.
- **Goliath Druid**: *enlarge person* on the druid list (herself only, and cast in place of any prepared spell); wild shape into dinosaurs and megafauna only, Large giants from 6th level (alter self with +4 Str, -2 Dex, +1 natural armor), giant form I at 12th, giant form II and Huge giants at 14th, no elementals or plants; dinosaur or megafauna companions only; six domains.
- **Wild shape** of the other archetypes that limit, delay or widen it (`WILD_ARCH`, 37-wild-shape.js); `D.forms` now holds 581 forms.
- **Companions, mounts, bonds, domains** (`BOND_RULES`, `DOMAIN_RULES`): the lists show only what the archetype allows, with the level it counts. A pick from an older save that is no longer allowed is kept and marked CHECK.
- **Spells** (`ARCH_SPELLS`): added, taken away, moved to another level, known for free, or picked by the player on the Class tab. **Spellcasting** (`CASTING`: `none`, `table`, `zero`, `max`): archetypes that give it up (Skirmisher, Temple Champion...) or gain it (Eldritch Scoundrel, Warlock, Child of Hidden Moon Goddess and Hidden Wizard God...). `SPONTANEOUS`: what druid and cleric archetypes cast in place of a prepared spell.
- **Numbers** (`ARCH_FRAME`, `ARCH_BONUS`, `ARCH_ABIL`, `ARCH_SWAP`): hit die, skill ranks, base attack, saves, skill, save, initiative and AC bonuses that are always on. `classHd`, `classSkp`, `classBase` replace direct reads of a class's `hd`, `skp` and table.
- **Bonus feats** (`ARCH_GIVES`): about 80 archetypes whose text the reader in 30-calc.js didn't catch.
- **Fixed on the way**: subdomains now include the spells of their domain; the Ironskin Monk's natural armor was missing; "How to decide" no longer names a companion, domain or blessing the archetype forbids (`adviceBarred`); "functions as the alter self spell" is no longer read as something an archetype modifies.
- **Not modelled, text only**: bonuses that hold only in a terrain, in a rage, against certain foes or while a point is spent; creatures added to summoning lists; wild shape of the Fungal Pilgrim, Season Keeper, Elementalist, Fiendflesh, Oozemorph, Rageshaper and Swarm Shifter; extra spirits of the Name-Keeper and True Silvered Throne; the Mongrel Mage's daily bloodline; the Sworn of the Eldest's extra slot. The Sha'ir offers all wizard spells, because elemental schools aren't in the data.
- **data.json rebuilt. Save `rev` is 33**; no conversion. Numbers of a saved character with an archetype can change when it is opened.

## v0.32 (familiars)
CB89 of the table project's issues list. Tests: new `tests/familiar.js` (175). New modules `75-familiar-calc.js`, `75-familiar-view.js`; new reader `familiars.py` (`D.familiars`: 185 animals and improved familiars with their printed numbers and the master's bonus).
- **Familiars**: the animal, a name and where it is, a stat block on the Class tab and the sheet (`R.familiar`), and what it gives its master (cat +3 Stealth, rat +2 Fortitude, Alertness within arm's reach...) in the character's numbers. A bonus that depends on the situation (hawk: sight in bright light) is told in the text only. The animal stays where the class already asked for it (`arcaneBond`, a witch's or shaman's choice); every other source uses `C.fam.kind`.
- **Where one comes from** (`familiarSources()`): wizard, witch, shaman, arcane and serpentine bloodline, the magus, arcanist and alchemist picks, 26 archetypes (`FAM_ARCH`), three prestige classes, Familiar Bond. Levels stack. Improved familiars are checked for the feat, caster level and alignment.
- **Quick build** picks the animal the plan names, else the best one; wizard archetypes that must have a familiar no longer get an amulet.
- **"Doesn't gain" in archetypes**: `lost()` and `picks_lost()` read "doesn't gain Scribe Scroll at 1st level" and "doesn't gain mercies at 6th, 12th, and 18th levels" too. The familiar adept no longer has Scribe Scroll or bonus feats at 5th and 10th level, and names one more opposition school; the clocksmith, spirit binder and others that replace Scribe Scroll no longer have it. The same reading corrected 10 more archetypes (silver champion, corpse hunter, summit sentinel, tidal hunter...).
- **Not modelled**: familiar archetypes (school familiar, emissary...), the eyebiter's eyeball, templates of celestial or fiendish familiars (named in a note), a familiar's numbers in the Roll20 and Foundry exports. Its master's bonus is in them.
- **data.json rebuilt. Save `rev` is 32**; no conversion, new field `fam` { kind, name, where, effects }. A character saved with a familiar gets its bonus when opened.

## v0.31 (opposed spells, picks an archetype takes away)
CB87 of the table project's issues list, and a fault found while checking its CB88 (default mercies, which was the table's own). Tests: `tests/rules-audit.js`. New module `69-spell-alignment.js`.
- **Spells opposed to the alignment (CB87)**: clerics, druids, hunters, inquisitors and warpriests (and the Zealot) can't cast a spell with an alignment descriptor opposed to their own alignment or their deity's. `spellBarred(spell, class)` says why, or ''. Such spells are left out of the suggestions, stand last in the guide's ratings without an Add button, are marked on the spell list and make a CHECK item. The Infiltrator may cast them; the Appeaser no good or evil ones. Deity alignments are known for the twenty core deities.
- **Picks an archetype takes away**: "replaces the mercies gained at 3rd, 9th and 15th levels" took no pick away, and "replaces mercy" left all six. `picks_lost()` in `archetype_features.py` reads it from the text (`less`: { pick: 0 for all, or the class levels }) for mercies, discoveries, rage powers, hexes, talents, bonus feats, favored enemies and the like. `takenAt()` and `rowFeatures()` leave those picks out everywhere. The other way round, one replaced bonus feat, style feat or favored enemy no longer takes all of them away.
- A witch no longer has a second hex row at 10th and 18th level: "major hex" and "grand hex" are kinds of hex, not extra picks.
- On a phone the guide's spell ratings put the note under the spell, so the Add button is in view.
- **data.json rebuilt. Save `rev` is 31**; no conversion. A pick an older save holds at a level its archetype takes away is kept in the file but no longer counts.

## v0.30 (the known gaps)
What earlier versions listed as "known" or "not modelled". Tests: `tests/rules-audit.js` (208), new `tests/pets.js` (254) and `tests/wild-shape.js` (251). New modules `13-prof-archetypes.js`, `19-race-picks.js`, `35-prestige-choices.js`, `37-wild-shape.js`, `75-pet-calc.js`, `75-pet-view.js`, `75-wild-shape-view.js`; new reader `forms.py`.
- **Eidolon and phantom** have a full stat block on the Class tab and the sheet (`R.pets`): base form or emotional focus, subtype, evolutions, size, ability increases, feats, skills, gear marked for them, and the archetypes that change them.
- **Wild shape**: the druid's, the shifter's (all 30 aspects) and a few archetypes'. `inForm(form)` runs `calc()` once more with the form's size, ability scores, natural armor, speeds and attacks, so gear, feats and class features count as always; `calc()` itself never does. The card opens on the strongest of the forms the guide rates best (`C.wildForm` keeps a pick). Armor and shield bonuses drop out unless the item is wild. `wildShapeCalc()` gives the virtual table `{ form, R }`. Shaman archetypes now have the right uses a day.
- **Zen Archer**: flurry with the bow, Wisdom to attack from 3rd level, the bonus feats. **Dexterity to damage** for the Bolt Ace (with its higher critical multiplier), Techslinger and Trench Fighter.
- **Hidden Name 90 Spirit Channeler** picks the casting ability; the **Wyrm Witch** and **Bonded Witch** get their bonus spells.
- **Proficiency**: about 120 archetypes lose or swap weapon and armor proficiencies (`ARCH_PROF`). Armor worn without proficiency is an open item.
- **Prestige picks** that always count are added (`PRESTIGE_CHOICES`: Loremaster secrets, Horizon Walker, Divine Scion, Field Agent and nine more); a bonus with a condition is told in the text only.
- **Racial traits where you pick the skill** (`RACE_PICKS`, 21 traits) have a drop-down and count; Quick build picks for you. The race builder's Skill Training was printed on the end of Skill Bonus in the source and never offered; it is its own trait now.
- **The Elephant in the Room**: `eitrRefit()` also repairs prerequisites. v0.29 named five plans that kept a feat they didn't qualify for; a check of all 592 plans found 55, and none is left. Fourteen plans get a feat added or dropped for it (`out.added`, `out.dropped`). Gorgon's Fist, Medusa's Wrath and Leadership read their house-rule versions (curly apostrophes).
- **Size**: Stealth and Fly take the size modifier for every size, also those the race builder doesn't have (`sizeEffectsFor`).
- **Not modelled**: wild shape of the Elementalist and Dragonblood shifter, Draconic Druid and Naga Aspirant, ooze and giant forms, a shifter's minor forms (the card says so). Eidolon, phantom, animal companion and wild shape numbers are not in the Roll20 and Foundry exports.
- **data.json rebuilt. Save `rev` is 30**; no conversion, new fields `race.picks`, `pet`, `wildForm`.

## v0.29 (The Elephant in the Room: a plan's feats)
Tests: `tests/rules-audit.js` (182). New module `71-feat-refit.js`.
- **Guide plans follow the house rules**: with The Elephant in the Room on, Quick build and Quick start lay the plan out as written, then `eitrRefit()` turns removed feats into the ones that took them over, frees slots spent on free, merged or class-given feats, and moves the plan's next legal feats up into them. Slots the plan itself leaves open stay open. The Feats tab has "Adjust my feats" for characters made before.
- **A new plan keeps the house rules that are on** (`keepHouseRules`); Quick build has a tick for The Elephant in the Room (`QB.eitr`, null = as the character on screen).
- **A feat the class already gives is flagged** (`featGivenBy`, from `grants_feats`), Unarmed Combatant for a brawler or monk included.
- `hasFeature` reads table entries with a note in brackets, "Brawler's flurry (Two-Weapon Fighting)".
- Known: five plans (two Stunning Master, Medusa Stunner, Staff Magus, Vigilante Brute) build on a merged feat whose new prerequisites they don't meet; the Feats tab flags it.
- Code-only build (splice.py from v0.28). No save format change, save `rev` stays 28.

## v0.28 (racial speeds, constructs, Quick build, Elephant in the Room feats)
CB74 to CB84 of the table project's issues list, and six findings about The Elephant in the Room. Tests: `tests/rules-audit.js` (171), `tests/kits.js` (37). New modules `19-race-body.js`, `36-archetype-features.js`; new readers for build_data.py `race_moves.py`, `archetype_features.py`.
- **Speeds of a race (CB74)**: swim, climb, burrow and fly speeds of every standard race, with maneuverability; an alternate trait's speed takes the place of the standard one, land speed included. With such a speed +8 racial on Swim or Climb, for custom races too. A race that flies has Fly as a class skill and the bonus or penalty for its maneuverability. Racial traits give their class skills; traits where the player picks the skill stay notes. The Foundry export leaves out what Foundry adds by itself (`FV_MOVE_SKILL`).
- **No Constitution (CB75)**: wyrwoods and custom constructs count as Constitution 10 and get bonus hit points for their size; custom undead use Charisma for hit points and Fortitude. `R.abil.Con.none` names the type, the sheet shows a dash, the exports carry 10. The alternate trait Living Machine gives a wyrwood its Constitution back.
- **Quick build (CB76 to CB81)**: ranks go to the skills a class feature runs on first (Craft (alchemy), Perform for versatile performance); buys the gear kit that fits the plan (`QB.kit`, `kitBuy`); fits a phone; asks for a name; starting gold by class at 1st level (`usualWealth`), which also follows a change of class or level until the budget is typed over. New fighter kit "Spear and shield": the shield wall plan holds a longsword with its shield until phalanx fighting at 3rd level.
- **Gear kits**: the first plus or minus after "Add to gear" no longer moves the list.
- **The Elephant in the Room**: its versions of the skill feats give their bonus; Greater Two-Weapon Fighting gives the second and third off-hand attack; Agile Combatant puts Dexterity into CMB; Weapon Focus, Weapon Specialization, their greater versions, Improved Critical and the unchained rogue's finesse training count for a weapon group (a named weapon stands for its group; the Feats tab asks which); Unarmed Combatant deals 1d6, and a monk or brawler has it. The unchained rogue gets Deft Maneuvers.
- **Archetypes (CB82, CB83)**: about 150 archetypes kept a feature their text takes away, because the list of replaced features missed "alters X and replaces Y" and "does not gain X" and cut names short ("bond" for hunter's bond). `lost()` in `archetype_features.py` reads the text and corrects the list (`repl`). An archetype's own features (`gives`: name and class level) are listed by level on the sheet, in the search and in every export, each with its own text; one that changes a class feature shares its line. The Archaeologist and the Busker have luck or stunt rounds (4 + Charisma modifier) instead of performance rounds. Beast Masters and Horse Lords keep an animal companion, at full ranger level from 12th. Two archetypes that replace different steps of one feature (poison resistance +2 and +4) no longer count as overlapping: the Chirurgeon and the Wasteland Blightbreaker are a legal pair.
- **Ranger (CB84)**: the feature list names the favored enemies and terrains with their bonuses, and the hunter's bond (`featureNote` in a class module).
- "Variant Aasimar/Tiefling Abilities" no longer adds the whole table; type the ability that applies.
- **data.json rebuilt. Save `rev` is 28**: fills blank effects of alternate traits, blanks the variant ability tables. RELEASE.md: GitHub only when the owner asks.

## v0.27 (amounts in gear kits)
- **Minus, amount and plus on every item of a gear kit** (`67-kits.js`, "amounts"). The kit's price and weight follow; an item at 0 stays listed but is left out by Add to gear. Before a kit is added the chosen amounts are kept per character for the session (`KT.amounts`); once it is on the gear list the gear rows are the only record, and plus and minus change them (and the weapon's attack row) at once. Taking a kit off keeps its amounts; "Reset amounts" brings back the usual ones.
- `domSync(el, html)` (`65-ui-kit.js`) updates part of the page in place, so focus, the phone keyboard and a press in progress are not interrupted.
- The off-hand weapon of a kit is marked `hand: 'off'` on its gear row (optional; older saves are matched by order). No save format change, save `rev` stays 26; code-only build (splice.py from v0.26). Test: `tests/kits.js`.

## v0.26 (a rules check of the whole builder)
CB39 to CB73 of the table project's issues list (CB71 to CB73 were mostly right since v0.25). Test: new `tests/rules-audit.js`. New modules: `14-casting-archetypes.js`, `18-class-skills.js`, `34-feat-bonuses.js`, `35-prestige.js`, `75-companion-attacks.js`; new readers for build_data.py: `flat_bonuses.py`, `class_skills.py`, `bonus_spells.py`.
- **Races (CB40, CB41, CB65, CB68, CB69)**: plain racial bonuses count without typing them in; "Skilled" gives ranks only where its text says so; missing ability modifiers and slow speeds; Dexterity for CMB when Tiny or smaller; Multitalented has a second favored class (`favored2`, else the next base class taken; `isFavored`).
- **Feats (CB42, CB56, CB67, CB70)**: skill feats, Agile Maneuvers, Defensive Combat Training, Two-Weapon Defense and more; Tactician and Throw Anything slots; Multiattack.
- **Gear (CB44, CB45, CB46)**: mithral and darkwood check penalties, named armor, magic items with a plain bonus, Gloves of Dueling. Bonuses with a condition stay notes.
- **Class features (CB39, CB43, CB47 to CB50)**: deeds by name and level; monk unarmed strike and flurry rows (the brawler shares them); shifter Defensive Instinct; inquisitor, skald, mesmerist and occultist bonuses; gun training.
- **Class skills and bonus spells (CB51, CB54, CB55)**: from choices, archetypes and prestige classes (`cs`, `sp`, `cskills` in the data).
- **Spellcasting (CB52, CB53, CB58, CB60, CB61)**: diminished spellcasting, changed casting abilities, Hidden Mantis Order Assassin and Prophet of Hidden Prophet of Wealth spells, psychic casters are no longer arcane, up to three casting classes (`spells3`, `prepared3`, `extraKnown3`).
- **Prestige classes (CB57, CB59)**: always-on bonuses, Dragon Disciple ability scores, aligned classes. **Tomes (CB66)** give skill ranks and count for feats.
- **Companions (CB62, CB63, CB64)**: every attack line is read; secondary attacks by the animal's text, else by kind; attacks an advancement does not repeat are kept; Improved Natural Armor, Weapon Focus, Improved Natural Attack and Multiattack; deflection and dodge in CMD. Rows have `kind`, `secondary`, `ranged` and `note`.
- **Quick build (CB71, CB72)**: neutral characters of an evil or good deity channel its energy; mounts must be a size larger than the rider, and the Companion tab says when one is too small.
- **Not modelled**: the Zen Archer's bow flurry, the Hidden Name 90 Spirit Channeler's choice of ability, Dexterity to damage of the Trench Fighter, Techslinger and Bolt Ace, prestige bonuses that need a choice or a condition, bonus spells of the Bonded and Wyrm Witch.
- **data.json rebuilt. Save `rev` is 26**: fills blank effects of gear and alternate traits, repairs mithral and darkwood penalties, and moves spells between prepared and known for archetypes that change it.

## v0.25 (class numbers, option lists and what Quick build picks)
CB20 and CB22 to CB38 of the table project's issues list. Tests: `tests/table-issues.js` (numbers), new `tests/class-picks.js` (choices).
- **Bombs (CB20)**: alchemist and Master Chymist levels add up; a Bomb row on the Attacks table (`alchemistBombs`).
- **Damage reduction (CB22) and investigator trapfinding (CB23)**: `CLASS_EFFECTS` in `32-class-bonuses.js`; also the barbarian's and bloodrager's own damage reduction.
- **Spells known (CB24, CB25)**: `known_table` in build_data.py. The bloodrager's table starts at spell level 1. The occultist casts from spells known (one per implement school and level, knacks included); older saves are moved from prepared to known by a migration.
- **Companion hooves (CB26)**: "2 hooves* (1d6)" is read; secondary attacks take -5 (-2 with Multiattack) and half Strength.
- **Pet feats and evolutions (CB27)**: new saved field `petFeats` ({ class: [names] }) with a card on the Class tab; Quick build spends the evolution pool.
- **Levels of options (CB28)**: `min` is read from the sentence that asks for a level (`asks_level`), not the first level a text mentions; lists the rules split by level (major and grand hexes, advanced talents, greater exploits, mercies) are in `LATE`. Vigilante social talents are marked `social`.
- **Not in the builder (CB29)**: Quick build adds no gear, so the bard's shield and bow came from the table's own gear.
- **Lists from another choice (CB30, CB32)**: `66-choice-lists.js`. **Kineticist (CB33)**: `34-kineticist.js`. **Headings (CB36)** are left out of the option lists.
- **Quick picks (CB28, CB30 to CB35)**: `92-quick-picks.js`, used by Quick build and by "Fill the open choices for me" on the Class tab: plan, then stars, then a short list of usual picks. Favored enemies, Handle Animal for classes with an animal, and an alignment the class allows. An evil cleric channels negative energy.
- **Worn or in the pack (CB37)**: `36-gear-kinds.js`; the Gear tab has a section for each, saves carry `worn` per gear row (written on export, ignored when read), Foundry gets `equipped` from it. Spellbooks and armor no longer stand under Weapons.
- **Metal armor (CB38)**: shifters get the druid's warning. The builder's own shifter and druid kits have none.
- Phone: class choices show one pick per block with its text underneath. "How to decide" headings are in plain words.
- **data.json rebuilt**: `options`, `class_opts`, the bloodrager's and the occultist's `known`. **Save `rev` is 25.**

## v0.24 (three more problems the table simulations found)
CB17 to CB19 of the table project's issues list. Test: `tests/table-issues.js`.
- **Caster level (CB17)**: `cl_off` (class level - 3) is read from the class text in build_data.py, not guessed from when spells start. Paladin, antipaladin and ranger have the line; the bloodrager and the medium don't, so theirs is the full class level. A class has no caster level before its first spells. **data.json rebuilt**; only those two `cl_off` changed.
- **Swashbuckler Weapon Training (CB18)**: table `WEAPON_BONUS` in the new `33-class-attacks.js`: +1 attack and damage from 5th, one more every 4 levels, and Improved Critical, with light and one-handed piercing melee weapons. Also Slashing Grace weapons, the dervish's scimitar and the hidden name 94's falcata; the Inspired Blade, Flying Blade and Mysterious Avenger versions; the Hidden Name 153 Corsair's monk weapons.
- **Shifter claws (CB19)**: rows on the Attacks table (`shifterClaws`): two claws with size, damage and critical by level, and shifter's fury from 6th. Counts Weapon Finesse, Weapon Focus, Improved Critical and Improved Natural Attack (claw) and an amulet of mighty fists. Slams for the Leafshifter and Rageshaper; none for archetypes that replace the claws. Wild shape forms are not calculated.
- Improved Critical now also works on class attack rows (brawler unarmed strike).
- **Save `rev` is 24**, no step needed. Save format unchanged.

## v0.23 (more problems the table simulations found)
CB11 to CB16 of the table project's issues list. Test: `tests/table-issues.js`.
- **Charisma on saves (CB11)**: `CLASS_SAVES` in `32-class-bonuses.js` (was `32-class-ac.js`): Divine Grace, Unholy Resilience and the mesmerist's Towering Ego (Will only), from class level 2, unless an archetype replaces them.
- **Maneuver Training (CB12)**: `maneuverTraining(bs)`: monk level instead of its base attack bonus for CMB from monk level 3. Not the unchained monk, and not archetypes that replace it.
- **Shield check penalty (CB13)**: was already right in v0.22 (armor and shield add up); now has a test.
- **Double Slice (CB14)**: full Strength bonus on off-hand damage.
- **Weapon proficiency (CB15)**: new module `13-proficiency.js`. Single weapons are read from the rules text of classes, archetypes and racial traits (`profFromText`, cached), and weapon proficiency feats count. Before, the investigator, monk, samurai and spiritualist lists were empty, and firearms, monk weapons, the brawler's close weapons, weapon familiarity and proficiency feats were ignored, so those attacks showed "not proficient (-4)". When it can't be told (a deity's favored weapon, custom-race training) there is no penalty and no warning. Weapons an archetype takes away are not handled. Replaces `PROFS` / `profOk` in `00-core.js`; `prof.list` from build_data.py is no longer read.
- **Prestige classes that name the class they advance (CB16)**: Winter Witch, Technomancer, Master Chymist and Inheritor's Crusader added no spellcasting, because their tables say "+1 level of witch class", "of alchemist" and so on. `adv_entry` in build_data.py reads those too; a named class is stored as `class:witch` or `class:cleric|paladin` in `adv`, and only that class advances. **data.json must be rebuilt** (not spliced) for this version; nothing else in it changed.
- **Which casting class a prestige level goes to** (`addPrestige`, `advTargets` in 12-classes.js): the first one it fits. Before, only the character's first casting class could gain, so Cleric 3 / Wizard 3 / an arcane prestige class gained nothing. Mystic Theurge ("both") now advances its arcane and its divine class.
- **Tests**: `run.js --part=i/n` splits the long run, so four copies side by side take under 3 minutes.
- **Scaled Fist**: Charisma, not Wisdom, to AC and CMD.
- **Save `rev` is 23** though no save needs a step, so other tools can tell which rules the numbers include. Save format unchanged (`pf1-builder/1`).

## v0.22 (problems the table simulations found)
Ten problems logged by the table project's simulations (CB1 to CB10 in its issues list), all present in v0.21. Test: `tests/table-issues.js`.
- **Armor slows speed (CB1), fast movement speeds it up (CB2)**: `31-speed.js`, called by calc(). `landSpeed(R, E)` adds the speed effects and then applies the medium/heavy armor slowdown (`armorSpeed`: 30 to 20, 20 to 15), unless the race is never slowed (dwarf), or a class feature lifts it (`FULL_SPEED`: armor training and the archetypes that change it). `FAST_MOVE` holds each class's fast movement with the armor it works in, and what archetypes do to it. `armorWorn()` (12-classes.js) now reads the armor behind magic and special-material names ("+2 spiked full plate", mithral, Celestial Armor). A carried load does not slow the character; the sheet doesn't track it.
- **Class features carry their rules text (CB3)**: `84-feature-text.js`, `featureText(cls, name)` finds a class-table feature's text in the class's rules. Roll20 exports use it. `sheetFeatures` no longer splits a feature at a comma inside brackets.
- **Weapon feats without a weapon (CB4)**: "Weapon Focus" with no weapon named counts for the main weapon (first attack row), and the Feats tab, the steps and Rulings ask which one, with a button per weapon the character has (`weaponFeatBox`, `featWeapon`).
- **Phones and narrow windows (CB5)**: under 1200 px the header wraps and scrolls away, the tabs are one sideways strip (`keepTabInView`), and Sheet sits in the bottom right corner; under 600 px wide tables slide on their own. No tab is wider than the window from 360 px up.
- **Class order of build paths (CB6)**: `pathClassOrder` reads shortened class names ("Crusader 1") and class names later in a line, and fills the levels between from the class levels given. No path starts with a prestige class; about 50 multiclass and prestige paths now follow their written order. Build paths clean: 522 of 656 (was 518).
- **The same feat twice (CB7)**: counts once unless its text says the effects stack, and is flagged on Feats and Rulings (`countedFeats`, `repeatedFeats`).
- **Class features that raise AC (CB8)**: `32-class-ac.js` (`32-class-bonuses.js` since v0.23), table `CLASS_AC`: monk Wisdom and level bonus to AC and CMD (also Sacred Fist, Elemental Ascetic, Warlord, Jungle Lord, Sword-Devil), gunslinger and swashbuckler nimble, canny defense (Duelist, Kensai, Hidden Name 103 Dancer), Hidden Perfection God Paladin, Water Dancer, Stalwart Defender, Student of Perfection. Only the brawler's had been counted. Lost in armor or with a shield as each feature says; the same ability bonus counts once.
- **Shield Focus and Greater Shield Focus (CB9)**: +1 each to the shield in use, nothing without one. Shields written with the word "shield" ("+1 heavy steel shield") now get their AC; before, only the table's own names ("Heavy steel") did. A shield's check penalty and spell failure add to the armor's.
- **Not armor (CB10)**: "Holy symbol, wooden" was read as wooden armor (+3 AC, check penalty, spell failure). `armorEffect` now looks names up in `ARMOR_RECS` and leaves other known items and words after a comma alone.
- **Older saves**: `REV` 22 clears the armor numbers saved on wooden holy symbols and fills in shields saved without AC.
- **Foundry**: speed is reconciled like the other totals, and full speed in armor uses MF1's own flags.
- **Gear kits** (`67-kits.js`, data in `67-kits-data.js`): a card on the Gear tab with ready-made lists. *For your class*: 3 to 5 themes for each of the 44 classes, each at levels 1, 4, 8 and 12, with stars against the other themes of that class and a line on what it is for; the build path being followed comes first. *Travel and supplies*: 14 kits, a month of travel among them, with what you carry and what is packed on the animal. *Standard magic items* at levels 4, 8, 12 and 16. Prices, weights and effects are looked up, not stored. Class kits fit the class's average starting gold or the wealth-by-level table (`WBL`).
- A kit's items are ordinary gear rows with `kit` (which kit), `on: 'mount'` (packed on an animal) and the item maker's `made`; its weapons add attack rows with `kit`. A class kit replaces the class kit before it; items already owned are skipped and a better grade is kept. Plain mode shows only the supply lists, without stars or advice.
- **Sizes and quantities** (`00-core.js`): `findItem` also finds one size or grade of an item with several prices ("Tent (small)", `variantItem`); `gearWeight(row)` multiplies by "×N" in the name and is used by all three exports. Test: `tests/kits.js`.
- No save format change (`pf1-builder/1`): the new row fields are optional.

## v0.21 (where each exported thing came from)
- **Source labels on every export** (`83-sources.js`): Roll20 (Community sheet and Roll20 official sheet) and Forge / Foundry put a first line `Source: ...` in the description of each feat, class feature, class choice, archetype, racial trait, trait, spell, piece of gear, homebrew pick and mythic pick. Asked for so a GM who doesn't trust the tool can check each line against the books. Wording, one function per kind: `featSource` ("Level 7 · Cavalier level 6: bonus feat", "Level 1 · General feat (every odd level)", "Level 1 · Racial trait: Bonus Feat (Human)", "Level 5 · Bought with gold (Gambit HOUSE RULE: buying feats)", "HOMEBREW pack: ...", "Elephant in the Room (THIRD-PARTY rule): free feat ..."), `classFeatureSource`, `choiceSource`, `archetypeSource`, `raceTraitSource`, `traitSource`, `spellSource` (class, spell level, caster level, domain or bloodline spell), `gearSource` (bought / crafted / found, gp paid), `homebrewSource`, `mythicSource`. Gestalt: a class only on the second side adds "(gestalt, second class)".
- Feat slots carry `cls` (set in featSlots for class hooks) and archetype slots `arch`, `cls`, `clsLvl`, so the label can name the class and class level. `slot.why` (shown in the builder) is unchanged.
- **Mythic picks now reach Roll20**: `exportFeats()` adds mythic feats (type misc on the official sheet) and `r20Features({ mythic: true })` adds path abilities and the general mythic features. Foundry already had them; its mythic items now carry Source lines too.
- **Guide builds**: a feat the guide lists without a slot label at a level with a class bonus slot (wizard 5 and 10, fighter even levels...) now fills that class slot instead of becoming a hand-added bonus feat (`50-templates.js`). Build paths clean unchanged (518 of 656).
- **Gambit Shotgun Hammer**: the loaded shotgun adds 1d8, as the Gambit house rules PDF gives it (was 1d10), in the built-in pack (`homebrew.json`) and `homebrew-folder/Gambit - homebrew items.json` (owner's ruling, 2026-12-21).
- No save format change; code-only build (splice.py from v0.20). Test: `tests/sources.js` (51 characters); `tests/roll20.js` counts `exportFeats()`.

## v0.20 (companion archetypes, Leadership cohort)
- **Companion archetypes** (`75-companion-archetypes.js`): all 21 from builder-ref (`D.comp_archetypes`, made by build_data.py from archetypes with cls "companion"). Picked on the Companion tab (`C.comp.arch`, a list; blank saves get `[]` through FILLED), best rated first; ratings from the class guide, else the Druid guide (all five companion guides rate all 21). `COMP_ARCH_RULES` holds what each changes: effects (Ambusher +2 init at 6th), advancement swaps (Feytouched: no size advancement, +2 Str/Dex/Con; Precocious: +2 Int, +4 Wis/Cha instead of the ability changes, tricks doubled), Int 2 for Unexpected Intellectual, Aberrant's lost +2 natural armor at 9th, Racer +10 ft., bonus feats (Daredevil Mobility, Totem Guide Eldritch Claws), lines for senses, resistances, DR and breath weapons, extra feat lists, requirements (Feytouched Small or smaller, Tracker scent, Unexpected Intellectual vermin) and ASK YOUR GM notes for choices. Replaced table features (share spells, evasion, devotion, Multiattack, improved evasion) show as replaced; two archetypes that replace the same feature are flagged.
- **Druid companions fixed**: the Druid module had no `companionLevel` hook, so a druid's animal companion never got its stat block (since v0.8). `CLASS_RULES.Druid.companionLevel` added (60-class-rules.js).
- **Elephant in the Room** note on the companion (the guide's "Animal companion" EitR note) while EitR is on, labelled.
- **Leadership cohort** (`77-cohort.js`): Leadership score (leader level + Cha modifier + reputation, companion −2, different alignment −1, cohorts killed −2 each, other), cohort level from `D.leadership` (build_data.py reads the Leadership feat table) capped at leader level − 2, followers. Leader = this character, typed numbers (`C.lead.manual`), or on a cohort the linked leader (`C.cohort` {leader, file, level, cha, comp, lead, at}; "Update from <file>" reads the leader's save). "Make the cohort" saves the leader, runs Quick build at the chosen level and class, keeps the leader's campaign settings (COHORT_KEEP), not its story, and sets gear to heroic NPC gear (Core Table 14-9, `NPC_GEAR_HEROIC`) or character wealth. Companion tab shows for Leadership too ("Cohort", "Companion & cohort"); More > Leadership cohort; sheet line on page 3; breakdown key `lead`.
- Needs data.json rebuilt (new `comp_archetypes`, `leadership`); with the v0.19 inputs the old build_data.py still reproduces v0.19 byte for byte. Test: `tests/companion-cohort.js`.

## v0.19 (all the suggested improvements; one release)
- **Version** is `BUILDER_VERSION` in `src/00-core.js` (saves, frustration notes) plus the strings in template.html. Start-up code moved to `src/zz-boot.js` so every module is defined before the first render. Shared `downloadFile(file, text, type)` in 00-core replaces six copies.
- **Frustration notes** (`91-frustrations.js`): header button / F key; notes keep tab, character, classes, version, date (localStorage `pf1-builder-frustrations`). "Export my notes" writes a readable .txt with the JSON after `FRUS_MARK` (schema `pf1-frustrations/1`); dropping or opening those files shows "Players' notes" grouped by player (`-in` key).
- **Prerequisite misreads fixed** (12-classes, 50-templates, 66-class-choices, build_data.py `grants_feats`, archetype `counts_as`): build paths with false feat flags 179 → 138 (the rest are mostly guide errors; project files notes/prereq-misreads/v0.19/).
- **Level up** (`92-level-up.js`, L), **Quick build** (`93-quick-build.js`, Q; WBL table), **Build/Play mode** with HP, rolls, dice roller, conditions, trackers (`94-play.js`, P; C.play, C.used), **Compare** (`95-compare.js`, C), **one-page table summary** (`96-one-page.js`, O; prints via body.print-one), **Search everything** (`97-search.js`, Ctrl+K; also More menu and ? shortcuts).
- **Gambit house-rule warnings** (`41-gambit-check.js`, in openItems when C.gambit).
- **Mythic** (`99-mythic.js`): C.mythic {on, tier, path, path2, abilities, feats, abil}; R.mythic {tier, path, hp, power, surge, init, feats, abilities, features}; mythic HP, ability increases and Amazing Initiative go into the totals; D.mythic_paths/abilities/feats/spells from build_data.py.
- **Export to VTT** menu: Roll20 (as before) and **Forge / Foundry VTT** (`98-foundry.js`, from its own thread: Foundry MF1 11.x actor file with gestalt, mythic and homebrew; `tests/foundry.js`, 117 characters).
- **Homebrew pack maker** (`74-homebrew-maker.js`): form at the bottom of the Homebrew tab; draft in localStorage `pf1-builder-hb-draft`; Try it now (hbTakePack), Save pack file (into the homebrew folder with write permission, else download), Edit a pack file. Test `tests/homebrew-maker.js`.
- **Gambit: new items** built-in pack (29 items from R0059-R0089, verbatim; weapons have attack rows): `homebrew-folder/tools/new_items.py`.
- **Companions**: Hunter, Cavalier and Samurai mounts/companions and a paladin's divine bond mount get the Companion tab stat block (class choice spec `comp`, field `comp.kind`; `choiceComp`).
- **Eidolon evolutions** (`67-eidolon.js`): pool and max attacks by level, costs from AoN, C.evo[class]; **Medium** spirit and taboo rows.
- **Plain mode** (Start tab, Campaign settings; PREFS.plain): rating() and topRated() return nothing, no build paths, pre-made builds, Quick build plans or "How to decide" advice.
- Rules fixes: Fly skill size modifier; an amulet of natural armor (gear "natural") stacks with racial natural armor (`stackKey` in 30-calc).
- Size trims merged (b7 packing, `pack_lib.py`): build with assemble.py; the new splice.py refuses older pages.

## v0.19 (themes: more built-ins, theme files, theme maker)
- **Four more built-in themes**: Forest, Dungeon, Infernal, Frost (CSS blocks in template.html beside the first five; `THEMES` in `src/80-theme.js` lists them with a dark flag).
- **Theme files** (schema `pf1-theme/1`, format at the top of `80-theme.js`): `{schema, id, name, by, base, dark?, colors: {page, card, text, accent, ...}}`. Colour keys are the names in `THEME_VARS` (or the CSS variable, e.g. `--bg`); anything left out comes from the `base` built-in theme. Values are checked by `thSafeVal` (no `url()`, `;`, `{}`, `<>`, `\`, `@`, `!`), so a theme can't load anything or break out of its rule; refused keys are listed when the file is added.
- **Ways in**: drop the file on the page (`importFile` → `thTakeFile`), "Load theme file…" in the theme panel, or keep it in the **homebrew folder** (`hbReadFolder` passes every .json to `thFromFolder`; folder themes are replaced on each read, so taking a file out removes its theme). Kept in localStorage `pf1-builder-themes` (`files`, `folder`).
- **Applying**: a custom theme sets `<html data-theme="<base>" data-custom="c:<id>">`; `<style id="themeCustom">` holds one `[data-theme][data-custom="c:<id>"]` rule per custom theme (beats the base's rule; the panel's swatches wear their theme the same way). The CSS is cached in localStorage `pf1-builder-theme-css` so the boot script in template.html applies a custom theme before the page draws. `PREFS.theme` is a built-in key or `c:<id>`.
- **Theme panel** (header menu → "More themes, make your own…", in the side panel): every theme with a swatch, click to use; per theme "copy" (new theme from it) and "save file" (built-ins are written out in full as a starting point); own themes "edit" and "remove"; Load theme file. T cycles built-ins then your themes.
- **Theme maker** (`src/81-theme-maker.js`): the page is the live preview (an unsaved `c:__draft` theme shown with `setTheme(k, false)`, not remembered). Quick start: three colours (page, cards, accent) → "Fill in the rest" (`thDerive`, which pushes text colours until they read: `thReadable`). Main colours with a colour picker and a CSS box each, five fold-outs for the rest, heading font list, dark switch. Readability check (`TH_PAIRS`, WCAG contrast). "Save theme" / "Save and make a theme file". Cancel, or closing the side panel, goes back to the saved theme.
- Example theme files and a plain-language guide: project files `character-builder/v0.19-themes/homebrew-folder/themes/` (Blood Moon, Feywild, HOW TO MAKE A THEME.txt).
- No save format change (themes are per browser, not per character). Test: `node source/tests/themes.js <page> [screenshot dir]` (35 checks; exits 1 on a failure).

## v0.18 (Homebrew tab and homebrew packs)
- **Homebrew tab** (before Rulings; `src/74-homebrew-view.js`): pick homebrew from loaded packs. Each entry's type says where it goes (`HB_TYPES`, `HB_DEST` in `src/56-homebrew-packs.js`): soul kind (pick one) and boons, spells, other abilities go to the sheet's Special abilities (and the Roll20 features list) with their effects applied; items to the Gear tab card and the Attacks table (the v0.14 item engine, `55-homebrew.js`); feats become a granted feat row (`hbFeatSlots`, also usable in any slot: they join `D.feats`/`FEAT` with a HOMEBREW pill, effect from `hbFeatFx` in `featEffect`); traits are added to `C.traits` (they join `D.traits`/`TRAIT`). Search box and type buttons filter without re-rendering. Step list: "Pick a soul kind", limits.
- **Homebrew packs**: JSON files, schema `pf1-homebrew/1` (format at the top of `56-homebrew-packs.js`; plain-language guide in project files `character-builder/v0.18/homebrew-folder/HOW TO MAKE A HOMEBREW PACK.txt`). Sources in load order: built in (`homebrew.json`, now `{ packs: [...] }`), "Add a pack file" (localStorage), the **homebrew folder** (Chrome/Edge folder link in IndexedDB key `hbDir`, read mode, beside `dir` and `archDir`; every .json in it and its subfolders; read at start-up, on coming back to the tab, and with "read again"). A later pack with the same pack id replaces an earlier one, so a folder copy of a built-in pack overrides it. The last folder read is kept in localStorage (`pf1-builder-homebrew`) so homebrew is there at once on the next start; Chrome's re-allow prompt comes with the first click on the page. Character saves, guides and other JSON in the folder are skipped; broken packs are listed under "Pack problems".
- **Playing as** (`PREFS.hbAs`, this browser): entries or packs with `character` show only when playing as that character; default is the open character's name; "Everyone" shows all.
- **Built-in packs**: "Gambit: homebrew items" (Midnight Gun, Light Cult Hammer, Shotgun Hammer, unchanged; `type: "item"` added) and **"Gambit: soul kinds"**: the 13 soul kinds of Gambit house rules R0040-R0052, text verbatim, with summary, ability and hero point uses as parts; Wild soul applies speed +10 and shows its jump distances; Orthodoxy asks which class ability. Both need the Gambit house rules switch. Regenerate with `make_packs.py` (project files `character-builder/v0.18/homebrew-folder/tools/`).
- `splice.py` now also swaps in `homebrew.json`. Save format: picks stay in `C.homebrew[id]` (`on`, `ask`); no migration. Calc calls `hbSync()` first (installs what the character played can use).
- Test: `node source/tests/homebrew-packs.js <page> [screenshot dir]` (33 checks; exits 1 on a failure).

## v0.18 (Story tab: backstory, character art, token)
- **Story tab** (last tab, after Rulings; `src/74-story.js`): backstory textarea (type/paste) + "Upload a file" (.docx read in the browser, .txt/.md, .rtf, .html; .pdf/.doc ask for .docx or .txt). Character art: file button, drop on the tab, or Ctrl+V; resized to 1024 px (WebP, else JPEG/PNG), under ~400 KB, kept in the character as a data URL.
- **Token**: circle cut from the art (drag or arrow keys, zoom, border width and colour); "Make token" writes "<name> token.png" (512 px) into the characters folder when linked, else downloads.
- **Sheet**: small token by the name on page 1; page 5 "Portrait & backstory" when the Story tab has something; footer "page N of <count>". **Roll20**: the official file's bio is the backstory, then notes; `character.pf1_art` carries portrait and token for the helper; community file puts the backstory first.
- Quick starts and guide builds keep the backstory and picture (`keepStory`), switching class keeps them, Clear this tab on Story clears them. Save format: `backstory`, `art`, `artW`, `artH`, `token` in `blank()`; older saves open with an empty story. Test: `tests/story.js` (33 checks).

## v0.18 (send to Roll20, with backups)
- **The Roll20 button sends straight to a sheet** when the MF1 Roll20 Helper v0.2 is installed (with "Allow access to file URLs" on) and a Roll20 game is open in another tab (`src/88-roll20-send.js`). It lists the characters the player can edit in every open game (same name as the builder character first; filter box with Enter when there are more than 6), warns that the picked sheet is replaced (in red when its name differs from the character's), then **Back up and replace** or **Back up only**. Without the helper, or for the Community sheet, the button makes the file as before ("Just make the Roll20 file instead" link too).
- **A backup comes first, every time**: the helper returns the sheet's current data, the builder writes it as "<sheet name> Archived <HHMM> <DD MON YYYY>.json" (24-hour local time, e.g. "Vessa Archived 0635 21 DEC 2026.json"; never over an older file, adds " (2)"), and loads only after that file is written. The new sheet is built on that backup (`r20OfficialDoc(R, backup)`) so macros, buffs and extras stay (checkbox, on by default).
- **Archive folder picked once, remembered** (IndexedDB key `archDir`, beside the characters folder `dir`): one click makes "Archived" inside the characters folder, or pick any folder. Without folder support it downloads.
- Messages: page `postMessage({pf1h:'req'})` -> helper's `bridge-builder.js` -> `bg.js` -> `bridge-roll20.js` -> `helper.js` commands list / backup / load. The page carries `<meta name="pf1-builder">` so the bridge knows it's the builder.
- Test: project files `roll20-helper/v0.2/tests/send.js <helper folder> <page>` (18 checks: extension loaded in Chrome, mock Roll20 game).

## v0.17 (Traits tab and skill abilities)
- **Traits tab** (after Feats; `src/73-traits.js`). Replaces the small Traits card that sat at the bottom of the Feats tab. Three cards: **How traits work** (2 traits from different categories, race/region/religion requirements, campaign traits, trait bonuses don't stack, drawbacks, Additional Traits; the allowance with where each part comes from), **Your traits** (full rule text, what the builder applies, a skill drop-down for "choose one skill" traits, problems: second trait of a category, race trait for another race, deity, repeat, campaign trait), and **Choose a trait** (search over names, categories, requirements, guide notes and rules text; category buttons incl. Drawbacks; guide order with BUILD badges; ↑ ↓ Enter like the feat browser). Step list: "Pick N traits" and "Trait rules met".
- **Gambit house rules**: R0008 (adopted) "2 traits, a third if you take a drawback" is shown and the drawback counts without the ASK YOUR GM label; without Gambit a drawback is labelled ASK YOUR GM (optional Ultimate Campaign rule). The Gambit PDF has no other trait rule.
- **What traits do to skills is applied**: class skills they grant (`cs`), the picked skill's class skill and trait bonus (`pick`, `pickCs`, `pickBonus`), and whole-skill ability swaps (`swap`, hand list `TRAIT_SWAPS` in build_data.py: Wisdom in the Flesh, Clever Wordplay, Voices of Solid Things, Bruising Intellect, Cunning Liar (better of Int/Wis), Empathic Diplomat, Planar Savant, Pragmatic Activator, Precise Treatment). Situational swaps (Student of Philosophy, The Flexing Arm, Disciplined Body...) are left for the player. `traitClassSkills()` feeds `classSkillList()`, `traitAutoEffects()` the effect list, `traitAbilSwap()` the skills loop.
- **Skills tab ability column is a drop-down** (`C.skillAbil`, by skill; blank = default). The default shows a trait's swap, e.g. "Wis (Wisdom in the Flesh)"; a pick overrides it for any other rule. Armor check penalty now follows the skill, not the ability used (a Wis Stealth still takes it).
- **Trait text is in the page** for all 1,978 traits (before: only guide-rated ones): build_data.py keeps every text plus `req` (the Requirement(s) line) and the skill fields above, read from the text by `trait_skills()` (plain wordings only); assemble.py packs the text per category (LAZY). Page +0.4 MB. data.json must be rebuilt (not spliced) for this version.
- `deriveEffect` also reads skill lists ("+1 trait bonus on Bluff, Knowledge (local), and Sense Motive checks") and a skill whose sentence goes on ("...on Stealth checks and Stealth is a class skill"); "or" lists and conditions are left alone.
- "Clear this tab" has its own Traits entry; the Skills entry also clears `skillAbil`. Save format: one new field (`skillAbil`) and an optional `skill` on each trait; older saves open unchanged.
- Test: `node source/tests/traits.js <page>` (25 checks, exits 1 on a failure).

## v0.17 (racial traits that grant feats)
- **Every racial trait that grants a feat now puts it on the Feats tab** (`RACE_FEATS` in `src/16-race-feats.js`). Granted feats
  show as fixed rows and count for prerequisites and numbers: race builder Quick Reactions (Improved Initiative), Nimble Attacks
  (Weapon Finesse), Fleet-Footed (Run), Hidden Underworld Stalker (Nimble Moves, with Dex 13+), Grabbing Appendages (Improved Grapple);
  standard races' Trox Grabbing Appendages and alternate traits such as Unstoppable (Toughness), Siege Survivor/Wanderer/Shaman's
  Apprentice (Endurance), Fey-Quickened (Run), Psychic Sensitivity/Starchild/Occult Scion, Superior Shapeshifter (Fox Shape).
- Traits that let you pick get a limited slot: Focused Study (Skill Focus at 1st, 8th, 16th), Half-Elf Adaptability and Elf
  Human-Raised (Skill Focus), Static Bonus Feat (a feat with no prerequisites), Primitive Feat, Psychic Attunement, Ancestral
  Arms, Overwhelming Magic / Illustrious Urbanite (Spell Focus), Adoptive Parentage. Half-Orc Human-Raised gives the skilled ranks.
- A feat typed into a slot when a trait already grants it is flagged "Already granted by ...". Sample builds and build paths
  that listed the granted feat use the granted slot instead of a second copy.
- tests/race-feats.js also checks every racial trait text that says "bonus feat" is in RACE_FEATS or RACE_FEATS_NONE.

## v0.17 (Feats tab)
- **Drag a feat by its name**: press on a filled feat box and move to drag it onto another slot (the ⠿ handle still works). A press without moving edits the box as before; a box being edited is left alone so text can be selected. Dragging uses pointer events (`71-feat-moves.js`: a ghost label follows the pointer, the slot under it is highlighted, the page scrolls near the top and bottom edges, Escape cancels), replacing the v0.14 HTML5 drag and drop, which can't start from a text box.
- **Clear stays put**: "clear" no longer jumps to the feat browser, so several slots can be cleared in a row (the browser still targets the last cleared slot).
- **Clear this tab**: a button above each tab (not Start) puts just that tab's choices back to a blank character's and keeps the rest, for a wrong start on one part without starting over. "Undo replace" in the top bar brings it back. What each tab clears is listed in `TAB_CLEAR` (`src/71-tab-clear.js`); campaign settings, the point-buy budget, the wealth budget and the misc bonuses list (shared by Skills and Gear) stay. Test: `tests/tab-clear.js`.
- Rebuilt with splice.py from the v0.16 page. No save format change.

## v0.16 (Roll20, official sheet)
- The Roll20 button now defaults to Roll20's own **Roll20 official sheet** sheet, which has no import box. It writes "<name> (Roll20).json", a VTT Enhancement Suite (VTTES) format character file. VTTES itself no longer starts on Roll20's Jumpgate engine, so v0.16 comes with its own small Chrome/Edge extension, the **MF1 Roll20 Helper** (folder `Roll20 Helper` next to the builder, loaded unpacked in developer mode; source in project files `roll20-helper/`). In the game it adds a "MF1 Helper" button: per character you can edit, **Back up** (saves a VTTES file) and **Load builder file** (saves a backup, then replaces the sheet's attributes and abilities; keeps picture, token, permissions). The panel remembers the sheet (`PREFS.r20sheet`); "my game uses Community sheet instead" switches to the v0.15 paste-in text.
- The file is VTTES schema 3 (`{schema_version:3,type:'character',character:{name,avatar,bio,attribs:[{name,current,max,id}],abilities}}`). The add-on creates attributes without running the sheet's workers, so the file carries the sheet's inputs **and** its totals; `version` is the sheet's (1.303) and `l1mancer_status` is "completed", so opening it doesn't reset the character or start the level-1 wizard. The sheet's RECALC button recalculates from the inputs to the same numbers.
- Loading replaces the whole sheet. If the player first makes a **Back up** in the helper and gives that file to the builder (button in the panel, or drop it on the page), the new file keeps the macros, buffs and every attribute the builder doesn't write, and replaces only the builder's fields and sections.
- Code split: `src/86-roll20-common.js` (shared helpers), `86-roll20-community.js` (`r20CommunityDoc`), `86-roll20-official.js` (`r20OfficialDoc`; its top comment lists how the sheet is filled), `87-roll20-ui.js` (button, panel, file writing, base export).
- `tests/roll20.js` also checks the official file for all 112 characters: VTTES shape, unique names and ids, valid select values, row attribute names, and that the sheet's own formulas (abilities, saves, AC/touch/flat-footed, CMB/CMD, initiative, every skill, concentration) give the builder's numbers. Rebuilt with splice.py from the v0.14 page as before.

## v0.15 (Roll20)
- **Roll20 button** in the header (and "Make the Roll20 file too" on the Saved note): writes "<name> (Roll20).txt" into the characters folder when it's linked (else downloads it), copies the same text, and shows the steps. In Roll20, on a **Community sheet** character sheet, paste it into Settings > **HeroLab Character Import** and click outside the box. That import runs inside the sheet, so free Roll20 accounts work (no Pro, no API scripts).
- The text is Hero Lab's XML export as JSON (`{document:{public:{character:{...}}}}`), the format that box reads (HLImport.js in Roll20/roll20-character-sheets, "Community sheet/dev/src"). Code: now `src/86-roll20-community.js` (`r20CommunityDoc(R)`) and `87-roll20-ui.js`; the comment at its top lists the importer's quirks the export works around. Nothing about the character or the save format changes.
- What the sheet's import does with it: abilities, HP, AC parts, saves, BAB, CMB/CMD, initiative, speed, every skill, feats, traits, class features and choices, racial traits, archetypes, spells with spells per day, DCs and concentration, gear with weights and prices, armor, gold, carrying capacity. Weapons go to the inventory with their dice (one click on "Create Atk" each); HP, saves and BAB sit on the sheet's first class row.
- Rebuilt with `python3 -I splice.py <v0.14 page> <source dir> <new page>`: it swaps in the new app code and template head and keeps the old page's packed data, so data.json didn't need rebuilding (checked: splicing the v0.14 source into the v0.14 page gives a byte-identical file).
- Test: `node source/tests/roll20.js <page>` builds the Roll20 text for every class at levels 1 and 12, every sample build, and multiclass and gestalt pairs (112 characters), and checks it against what the importer reads and against the builder's numbers.

## v0.14 (class choices)
- **Every class shows its class choices card** under the class levels table, classes with a module too: the card is a layer `hookAll` adds for every class held (`CHOICE_HOOKS` in `66-class-choices.js`: card, to-dos, checks, skill substitutions), after the module's own hooks. A module keeps the choices it calculates with; the card lists the rest.
- **Added picks** (from an audit of all 44 class tables): Warpriest channel energy positive/negative with dice, DC and uses (also on the Warpriest card and the sheet); optional variant channeling for Cleric and Warpriest (ASK YOUR GM); Gunslinger starting firearm and gun training firearm types; Cavalier and Samurai mount; Hunter animal companion; Witch familiar (and the unique patrons in the patron list); Shaman spirit animal; Unchained Summoner eidolon base form (beside the subtype); Skald versatile performance (substitutes skills like the bard's); Occultist focus powers; deity for Inquisitor (and, optional, Paladin and Antipaladin). Wizard arcane bond now suggests bonded objects and familiars.
- **Feats a feature grants by name** get feat slots: Gunslinger gunsmith (Gunsmithing), Hunter precise companion (Precise Shot or Outflank, no prerequisites) (`CLASS_FEAT_PICKS` in `12-classes.js`).
- New spec fields in `CLASS_CHOICES`: `opts` (drop-down), `names` (fixed list), `from` (a list function: companions, firearms), `field` (a shared character field such as `channel` or `deity`), `optional`, `repl` (hidden when an archetype replaces the feature), `info`, `vp`. No save format change: picks go in `C.choices` as before, `channel` and `deity` were already fields.

## v0.14 (homebrew items)
- Two more Gambit homebrew items (shown only with Gambit house rules on): **Light Cult Hammer: Terra Sanguinis caster tool** and **Shotgun Hammer** (both on an Earth Breaker base). Text entered verbatim; open questions on the Rulings tab.
- Homebrew code is now generic (src/55-homebrew.js): items can have styles, level choices (with "both_at"), a tracker such as charge, attacks that work as a standard weapon ("base"), effects and readouts. Conditions and numbers in homebrew.json are small formulas (lvl, cl, mod, charge, max, style_<id>, <choice>_<option>); see the comment at the top of 55-homebrew.js.
- src/30-calc.js: attack rows accept `base` (standard weapon it works as), `mods` (extra attack/damage parts), `prof: true` and `plus` (extra dice). Four small lines.
- Test: `node source/tests/homebrew.js <page>` prints every homebrew item's rows at several levels and choices.

## v0.14 (Feats tab)
- **Move feats between slots**: drag a feat by its ⠿ handle onto another slot and the two swap; an empty slot just takes it. Alt+↑ / Alt+↓ in a feat box swaps with the slot above or below. Granted feats (archetype bonus feats) don't move. Prerequisites are re-checked at the new level at once.
- **Clear a slot**: the "clear" button beside a feat empties the slot and points the feat browser at it, with the cursor in its search box.
- **Custom feats**: a name that isn't in the reference files is marked CUSTOM, with a box for what it does (`C.featDesc`, by name); clicking its name shows that description. Its effect on the numbers goes in the effect column like any feat.
- **Bonus feat slots say where they came from** ("from" box, `b.why`).
- **Buying feats (Gambit house rule)**: with the Gambit rules on, "Buy a feat" adds a BOUGHT bonus slot at the next price. Prices come from an editable list (`C.featPrices`, blank = `FEAT_PRICES_DEFAULT` 2,000, 4,000, 8,000, 16,000) and keep growing by the list's last step after it. Bought feats count against wealth (`R.wealth.feats`, `spent`, `left`). Code: `src/71-feat-custom.js`.
- **The Elephant in the Room on (THIRD-PARTY) changes the feat tree**: feats use EitR's own versions and prerequisites (`D.eitr`, added by `build_data.py` from builder-ref eitr.json; `findFeat` returns them while EitR is on), the feat list and browser offer EitR's new feats and leave out removed ones (`featPool`). Power Attack, Deadly Aim and Combat Expertise (free combat options at BAB +1) and Weapon Finesse show as granted rows and count for prerequisites; a removed feat named as a prerequisite counts when you have the feat that took it over (Mobility -> Dodge, Improved Trip -> Deft Maneuvers). A free or removed feat put in a slot is flagged. Code: `src/71-feat-eitr.js`. What depends on it: only characters with EitR switched on under Campaign settings; with it off nothing changes.
- Code: `src/71-feat-moves.js` (`slotFeat`/`setSlotFeat` read and write a slot whether its feat is in `C.feats` or `C.bonusFeats`; `swapFeatSlots`, `clearFeatSlot`; drag events use their own data type so the page-wide file drop ignores them). No save format change: v0.13 saves open unchanged.

## v0.13 (race builder)
- **Every racial trait is listed.** Traits above the race's power level are greyed out with a "Needs advanced/monstrous" button that raises it, so a search always finds them (`rbtBrowser`).
- **Repeatable traits** (Fast, Advanced <ability>, Improved Natural Armor, Energy Resistance, Flight, Skill Bonus...) can be taken again with "+1 more". Each pick's RP follows its Special line: rising cost, a fixed cost for extra picks, or a cap (`RB_REPEAT`, `rbPickCost` in `15-race-rules.js`; `raceTraitCost` in `30-calc.js`).
- **Movement traits change the numbers**: Fast and Quadruped add to base speed (untyped, so picks stack); Climb, Swim, Burrow, Flight and Powerful Swimmer give climb/swim/burrow/fly speeds, with fly maneuverability from the number of Flight picks (`deriveEffect`, `moveSpeeds`, sheet speed box).
- **Spell-Like Ability, Lesser/Greater/At-Will** are in the list (builder-ref skips traits whose cost is "Variable"; `build_data.py` adds them from the rule text). Each pick names a spell; its level (lowest on any class list, editable) sets the RP.
- **Half-Construct and Half-Undead** special subtypes are a Type option with their RP (`RB.subs`).
- **Older saves fill in new settings**: `fromSaved()` (10-model.js) builds a loaded character on a blank one and fills the fixed-field records in `FILLED` (race, comp, pointBuy) field by field, so a field added inside one gets its default. Use it for every load path.

## v0.12
- **Themes**: Tavern (default), Night, Arcane, Parchment and Classic (v0.19 adds Forest, Dungeon, Infernal, Frost and custom theme files), picked in the header or cycled with T (`80-theme.js`; every colour is a CSS variable per theme in template.html; backgrounds are gradients, so the page stays offline). The character sheet keeps its paper look in every theme.
- **Welcome panel** in place of the opening bar: Enter keeps going, N starts a new character, O opens a saved one.
- **Item maker**: weapon special abilities are filtered to what fits the base weapon (`WEAPON_FIT`, from each ability's "can only be placed on" line), every price band is listed with band buttons, and abilities sold in grades (Fortification, Spell Resistance) list each grade with its price (`qualityEntries`).
- **Homebrew** items can require a campaign setting (`"requires": "gambit"`): the Midnight Gun shows only with the Gambit house rules on.

## v0.11
- **Saved characters**: Save writes each character as its own JSON file. In Chrome and Edge the page links to one characters folder (File System Access API; the folder handle is kept in IndexedDB) and Open lists every character in it; other browsers download the file and use a file picker. A friend's file opens with Open > Open a file or by dropping it on the page. Ctrl+S saves, Ctrl+O opens (`85-saves.js`).
- **Opening the page** with a character from last time shows a bar: Keep going, Start blank or Open a saved character. The last character stays loaded under it.
- **Item maker** on the Gear tab (`67-item-maker.js`): weapons, armor and shields (base item, masterwork, enhancement, special abilities from the item data, special materials from CRB p.154) and potions, scrolls and wands (class list, spell, caster level; potions flag spells they can't hold). Made items keep their recipe (`g.made`), reopen in the maker, and crafting pays the base item, masterwork, material and costly components in full.
- **Gear**: the list is split into Weapons, Armor and shields, and Other items; graded items get a grade menu with every grade.
- **Race builder**: racial traits in one collapsible section per category, with one search box over all of them.
- **Archetypes**: one section per class the character has, each with its own search.
- **Miscellaneous bonuses** (Skills and Gear tabs, `69-misc-bonuses.js`): name, amount, what it applies to, bonus type and description. Breakdowns show "Misc: name" with the description; gear rows link to Archives of Nethys and feat and trait rows open their rule (`bdSrcHtml`).

## v0.10
- **Every class gets its choices**, multiclass included: classes without a module pick ninja tricks, ki powers, rage powers, hexes, disciplines, talents, orders, mysteries and so on at the class level that grants them (`66-class-choices.js`, lists from builder-ref class-options in `D.class_opts`). Teamwork feats get feat slots.
- **Multiclass casters**: each casting class keeps its own spells (two at most; prestige levels add to the first).
- **Archetypes**: unchained classes use the original class's archetypes (ASK YOUR GM item); the 17 archetype names shared by two classes resolve to the character's class (`ARCH.get`).
- **Gear**: items sold in grades are listed by grade with their price and effect (Belt of Mighty Constitution +4); each item shows what it does (text packed per group) and its sell value (half of market).
- **Race**: standard races list their alternate racial traits (ASK YOUR GM); taking one swaps out the traits it replaces (`stdReplaced`) and applies its effect.

## v0.9

The **character sheet** is a recreation of the Vessa Thrennic level-12 sheet layout (four pages), opened and closed with the **Sheet** toggle in the top-right corner (or the S key). It replaces the Sheet tab and the v0.8 live sheet. It fills in live as choices are made, and every number shows its breakdown (each bonus, its type and its source) on hover or keyboard focus; click pins it in the side panel. Print sheet prints the four pages.

## v0.8

**Gestalt** (two classes at every level), a **live sheet** beside every tab, and **star ratings in list order** that follow the character's build path.

## Test results from early versions

Results for v0.8: page loads in about 0.3 s with no errors; every class renders every tab at levels 1, 4, 12 and 20, and as gestalt with Wizard, Fighter, Cleric and Unchained Rogue at 1, 12 and 20; the full sample builds give the same results as v0.7 (HP guides that keep the half point are counted as matches, as the Sheet explains); 476 of 656 build paths load with no feat flagged (the same as v0.7). Switching tabs takes 2 to 15 ms.

Results for v0.7: page loads in about 0.25 to 0.3 s with no errors; every class renders every tab at levels 1, 4, 12 and 20; all 18 full sample builds match their guides except Brannoc at 20th level, CMB 31 vs the guide's 30 (the pale green ioun stone's competence bonus counts on CMB by RAW); 475 of 656 build paths load with no feat flagged. Most of the rest are the guide's own order (Weapon Specialization before enough fighter levels, Power Attack before BAB +1), an archetype that replaces the feature the path relies on, or eidolon and companion feats listed in the path as the character's own.

