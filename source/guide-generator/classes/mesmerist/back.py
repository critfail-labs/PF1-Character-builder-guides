"""Mesmerist tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every FAQ summary below comes from the FAQ text attached to the entry in the reference files (text/rules.json,
# text/archetypes.json, text/spells.json, text/feats.json). Traps quote the rules text they name.
FAQS = [
    ('Shaken stops emotion components', 'The shaken condition from Intimidate and similar effects counts as a fear effect for blocking spells with '
     'emotion components. A demoralized mesmerist can\'t cast most of his spells and loses towering ego until it ends: carry [[Remove Fear]] or '
     'a trick that suppresses fear.', ['Logical Spell']),
    ('Emotive block is not an emotion effect', 'The spell should not have the emotion descriptor, so it doesn\'t block all spellcasting of its target.',
     ['Emotive Block']),
    ('Mental block stops active abilities', '"Activated" covers feats and extraordinary, supernatural and spell-like abilities, but not passive ones.',
     ['Mental Block']),
    ('Quicken a spontaneous metamagic spell', 'A spell whose casting time became a full round because a spontaneous caster added metamagic can still be '
     'quickened, and so can a 1-round spell.', ['Quicken Spell']),
    ('Greater Feint helps the whole party', 'A target you feint with Greater Feint loses its Dex bonus against all melee attacks by anyone until the start '
     'of your next turn. Feints affect only melee attacks unless the ability says ranged (Ranged Feint does).', ['Greater Feint']),
    ('Charm person and orders', 'A charmed creature treats you as a friend and helps when your interests align; the opposed Charisma check is only for '
     'things it would not normally do for a friend.', ['Charm Person']),
    ('Mirror image and magic missile', 'Magic missile needs no attack roll, so it ignores the images. With a miss chance and mirror image, roll the miss '
     'chance only when the attack would hit you, not an image.', ['Mirror Image']),
    ('The eyebiter\'s eyeball familiar', 'Its Wisdom and Charisma are both 10.', ['Eyebiter']),
    ('Terrible remorse on a success', 'A target that saves is frozen with sorrow for 1 round (no actions, –2 AC) and the spell ends.',
     ['Terrible Remorse']),
]

TRAPS = [
    ['The stare is a gaze, so blindfolds stop it', 'It is not a gaze attack and can\'t be avoided like one. You can stare while blinded with a DC 20 '
     'concentration check ([[Mental Stare]] removes it).'],
    ['Stares stack with the witch\'s evil eye or a second mesmerist', 'They don\'t: multiple mesmerists\' stares and evil eye penalties don\'t stack. '
     'Painful stare damage from several mesmerists does.'],
    ['Painful stare works every hit', 'Once a round (more with [[Manifold Stare]]), on the stare target only, and it is precision damage, not '
     'multiplied on a critical hit.'],
    ['You can keep several tricks in one ally', 'A creature carries only one of your tricks at a time (the [[Chart Caster]] and the Vexing Trickster\'s '
     'modified tricks are the exceptions). Manifold tricks raises how many creatures you can protect, not how many per creature.'],
    ['Implanting a new trick is free', 'Implanting one when you are at your limit dismisses another, and both cost a daily use.'],
    ['Mind-affecting spells work on anything', 'Undead, constructs, oozes, vermin and many outsiders are immune or resistant. Keep [[Glitterdust]], '
     '[[Grease]] and illusions such as [[Shadow Conjuration]], or take [[Psychic Inception]].'],
    ['Silence shuts you down', 'Psychic spells have no verbal components; fear and emotion effects are what stop you (the Vox is the exception).'],
    ['Towering ego always works', 'It turns off while you are under any effect that stops emotion components, which is exactly when you need it.'],
    ['Metamagic is free for a spontaneous caster', 'It lengthens the casting time (Core Rulebook pg. 113). [[Quicken Spell]] is the exception.'],
    ['A pearl of power refills a slot', 'A pearl recalls prepared spells. A spontaneous caster needs a [[Runestone of Power]].'],
    ['Consummate liar waives every feint prerequisite', 'It waives Combat Expertise and Int 13 for Improved Feint, Greater Feint and feats that need them. '
     'Greater Feint still needs BAB +6 (mesmerist 8th).'],
]

GAMBIT = [
    ['Psychic casters at the Gambit (R0001 and the reference files)', 'HOUSE RULE: EitR (R0001) changes no spell or psychic rule. It only rewrites '
     'feats, so a casting mesmerist is unchanged and a feint fighter gains a feat (see the EitR chapter).'],
    ['The best mesmerist favored class bonus (R0002)', 'With any race\'s bonus allowed, +1/3 trick a day (gnome, halfling, kitsune, gathlain) is the '
     'strongest for a support mesmerist; the human\'s +1/3 towering ego (up to +2) for a solo enchanter; the half-orc\'s +1/2 painful stare for a fighter.'],
    ['Extra spell known per level (R0002, adopted)', 'HOUSE RULE: "you gain an extra spell known per level." A mesmerist knows few spells, so this is a '
     'big gain: take one more control spell or a defence. The rule doesn\'t say whether it means per class level or per spell level: agree with the GM.'],
    ['Firearms are simple weapons (R0002, adopted)', 'HOUSE RULE: firearms count as simple weapons at a tenth of the cost, so a mesmerist is proficient. '
     'A pistol targets touch AC at short range and painful stare adds its dice to your own hits: a ranged option for the feint and weapon paths.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The mesmerist has no Unchained version; the Unchained rogue is the dip for a feint fighter (see [[ch:multiclass]]).'],
    ['Spontaneous progression option (R0005, adopted)', 'The mesmerist is already a spontaneous caster with its own table, so the option changes nothing. '
     'ASK YOUR GM if your table reads it otherwise.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special belt '
     'holds one nonmagical tool, explosive or potion usable as a swift action. Your swift action is usually the stare, so use the belt only on the round '
     'the stare is already up.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells for psychic casters (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the '
     'full text in the Gambit rules; other world spells name class lists that don\'t include the mesmerist.'],
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) changes feats only, so spells, stares, tricks and most '
              'archetypes are untouched. It matters for the feint and weapon paths: Improved Feint, Combat Expertise and Weapon Finesse are removed, '
              'and Deft Maneuvers (Dex 13) feints as a move action. Consummate liar and the Vexing Daredevil name the removed feats, so agree the swap '
              'with your GM.')

EITR_ROWS = [
    ['Improved Feint, Combat Expertise', 'Removed. Deft Maneuvers (Dex 13) gives feint as a move action plus trip and disarm bonuses; Greater Feint '
     'needs Deft Maneuvers and BAB +6.', 'Consummate liar\'s waiver has nothing to waive: take Deft Maneuvers (Dex 13). The Vexing Daredevil\'s Improved '
     'Feint becomes Deft Maneuvers. ASK YOUR GM.', 'App. I; Table 2-1'],
    ['Weapon Finesse', 'Removed; finesse weapons always use Dex on attacks.', 'The rapier, whip and sword cane fighter saves a feat.', 'App. IV'],
    ['Weapon Focus', 'Covers a whole fighter weapon group.', 'One feat covers rapier and sword cane together.', 'App. I'],
    ['Point-Blank Shot and Precise Shot', 'Precise Shot loses its prerequisite; Point-Blank Shot needs Precise Shot.', 'A hand crossbow mesmerist takes '
     'Precise Shot first.', 'Ch. 1 feat table'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Cheaper defence for a melee mesmerist.', 'Table 2-2'],
    ['Light Armor Proficiency', 'Free for every class except monks, sorcerers and wizards.', 'No change: mesmerists are already proficient.', 'Ch. 1'],
    ['Metamagic, Spell Focus, stare and trick feats', 'Unchanged.', 'No change for casters and support paths.', 'Table 1-1'],
]
