"""Witch tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/classes.json, text/class-options.json,
# text/archetypes.json, text/feats.json, text/rules.json, text/spells.json).
FAQS = [
    ('Patron spells and prestige classes', 'A prestige class that adds "+1 level of spellcasting" does not add patron spells: they are a witch class '
     'feature. You keep the patron spells your familiar has from your actual witch level.', ['Patron Spells']),
    ('Once a day per target is per witch', 'A hex that can affect a creature only once every 24 hours limits that witch only. Another witch can still '
     'use her own hex of the same name on it.', ['Hex', 'Healing']),
    ('Cackle once a round, out loud', 'You can cackle only once a round, even with a spare move action. You must really cackle, as loud as a verbal '
     'component: in a silence effect you can\'t, and a target inside silence is unaffected.', ['Cackle']),
    ('Cauldron at 1st level', 'A witch who takes cauldron at 1st can use the Brew Potion feat it grants, despite the feat\'s caster level 3rd '
     'prerequisite.', ['Cauldron']),
    ('Disguise duration', 'The disguise hex lasts a number of hours a day equal to your witch level.', ['Disguise']),
    ('Evil eye on one target', 'You can stack evil eye on one target as long as each use applies a different penalty (AC, ability checks, attacks, '
     'saves or skill checks). Repeating the same penalty only resets its duration.', ['Evil Eye']),
    ('Flight is self only', 'Every part of the flight hex affects only the witch, though she can carry creatures or objects within the spells\' '
     'weight limits.', ['Flight']),
    ('Fortune works every round', 'A creature under the fortune hex gets its reroll once each round until the hex ends; then it can\'t be targeted '
     'by that hex for 24 hours.', ['Fortune']),
    ('Healing hex and undead', 'The healing hex works like the cure spell, so it damages undead, with the same once-a-day limit per creature.',
     ['Healing']),
    ('Ice tomb', 'Range 60 feet, like most major hexes. It affects creatures only; a cold-immune creature takes no damage and isn\'t trapped; a '
     'successful save halves the damage and avoids the ice; the ice lasts 1 minute per witch level in temperate conditions.', ['Ice Tomb']),
    ('Scar', 'Scar needs a melee touch attack, persists through shape changes, and the GM may adjust social skills for visible scars.', ['Scar']),
    ('White-haired witch attacks', 'The white-haired witch still adds Strength to her hair attack roll (Int replaces Str for damage). Hairless races '
     'can take the archetype; the hair grows supernaturally.', ['White-Haired Witch']),
    ('Spell Mastery', 'As written a witch can\'t take Spell Mastery (it needs 1st-level wizard), but official calls it a reasonable house rule to let a '
     'witch apply it to her familiar.', []),
    ('Temporary Int and hex DCs', 'Temporary ability score increases, such as a headband of vast intelligence, raise the DCs of supernatural '
     'abilities based on that score, including a witch\'s hexes.', ['Headband of Vast Intelligence']),
    ('Insanity and Light patron spells', 'The Insanity patron\'s 6th-level spell is distracting cacophony, and the Light patron\'s 18th-level spell '
     'is fiery body (both corrected in the patron texts this tome prints).', ['Insanity', 'Light']),
]

TRAPS = [
    ['Standing at 60 feet', 'Most hexes reach only 30 ft. (major hexes 60 ft.). Plan your position: a familiar can deliver touch hexes, but you '
     'must still be in range for the rest.'],
    ['Leaving the familiar exposed', 'Your familiar holds every spell you know. A fireball that kills it costs you your spell list until you '
     'replace it and relearn spells. Keep it in a [[Familiar satchel]] and keep scrolls.'],
    ['Slumber on mind-immune foes', 'Slumber, charm and most enchantment fail against undead, constructs, oozes and vermin. Evil eye is mind-affecting '
     'too, so it fails as well. Misfortune (a Will save, not mind-affecting) still works.'],
    ['Cackling twice', 'Once a round only (official FAQ), and never inside silence.'],
    ['Split Hex at 10th', 'It needs witch level 10th, and feats come at odd levels: take it at 11th. Split Major Hex needs caster level 18th: 19th.'],
    ['Spell Hex before 10th', 'It needs the major hex class feature, so 10th at the earliest.'],
    ['Patron spells from a prestige class', 'They follow witch level only (official FAQ). Only the Winter Witch says otherwise.'],
    ['Haste and invisibility on the list', 'They aren\'t witch spells. Take an Agility, Time, Trickery or Deception patron, or use scrolls with Use '
     'Magic Device.'],
    ['Extra Hex for a major hex', 'Extra Hex gives a hex, not a major or grand hex: the major hexes come from your own hex picks from 10th.'],
    ['Taking Weapon Finesse for a white-haired witch', 'Official\'s FAQ says Strength still sets the hair\'s attack bonus. Weapon Finesse can let Dex '
     'replace it, but Int never does.'],
]

GAMBIT = [
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['The best witch favored class bonus (R0002)', 'With any race\'s bonus allowed, the gnome\'s or aphorite\'s 1/6 of a new hex is the strongest '
     'long-term pick, and the human\'s extra familiar spell the most flexible (see [[ch:abilities]]).'],
    ['Unchained is used (R0004, adopted)', 'The witch has no Unchained version. It changes nothing for a single-classed witch.'],
    ['Spontaneous progression option (R0005, adopted)', 'A prepared caster may use sorcerer spell progression instead. For a witch that is close to '
     'the [[Ley Line Guardian]] without losing the familiar or hexes. Agree how spells known and patron spells work first. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'Matters only with the spontaneous progression option or a Ley Line Guardian, whose spells '
     'known are scarce: one more control spell at each level.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a '
     'special belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A potion of cure light wounds in the belt is '
     'a good default for a d6 caster.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['World spells (R0034)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one). HOUSE RULE: read the full text in '
     'the Gambit rules, and ask the GM whether any other world spell is on the witch list.'],
    ['Caster tools (#caster-tools)', 'Gambit-only implements such as Puppet hands (cast touch spells through 15 to 30 ft. arms). Whether a caster '
     'tool can deliver a touch hex is not stated: ASK YOUR GM.'],
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) has no witch errata: its Appendix III covers only Core '
              'Rulebook classes. The witch\'s own feats (Accursed Hex, Extra Hex, Split Hex, metamagic and item creation feats, Improved '
              'Familiar) are unchanged. What changes is the small melee corner: Hex Strike needs Improved Unarmed Strike, and the White-Haired '
              'Witch path uses Weapon Focus and could use Weapon Finesse.')

EITR_ROWS = [
    ['Improved Unarmed Strike', 'Removed; Unarmed Combatant replaces it in the swap table.', 'Hex Strike names it as a prerequisite: agree that '
     'Unarmed Combatant qualifies (Ask Your GM).', 'App. I; App. III'],
    ['Weapon Finesse', 'Removed; finesse weapons, unarmed strikes and natural attacks can use Dex to hit with no feat.', 'A White-Haired Witch could '
     'use Dex to hit with her hair if the GM treats it as a natural attack (Ask Your GM).', 'App. IV'],
    ['Improved Grapple', 'Merged into Unarmed Combatant.', 'The White-Haired Witch grapples with her hair\'s own ability and needs neither.',
     'Table 2-1'],
    ['Weapon Focus', 'Covers a whole fighter weapon group; still needs BAB +1.', 'Weapon Focus (hair) on the White-Haired Witch path.', 'Table 1-1'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Rarely taken by a witch.', 'Table 2-2'],
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1 (its damage never applies to touch attacks).', 'A White-Haired Witch gains '
     'Risky Strike for free.', 'App. II'],
    ['Improved Familiar, metamagic, item creation, Toughness, Improved Initiative', 'Unchanged.', 'No change for the witch\'s core feats.',
     'Table 1-1'],
]
