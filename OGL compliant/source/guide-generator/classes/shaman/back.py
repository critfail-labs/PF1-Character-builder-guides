"""Shaman tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows)."""
from classes.common.gambit_rows import weapon_talents

# Every summary below comes from the FAQ text attached to the entry in the reference files (text/feats.json, text/archetypes.json,
# text/rules.json). The witch FAQs are rulings on witch hexes; they are listed because the shaman hexes of the same name share their wording.
FAQS = [
    ('Improved familiars for a shaman', 'Use your effective wizard level (your shaman level) in place of "arcane spellcaster level". A shaman\'s '
     'spirit animal can be an improved familiar. An improved familiar loses speak with animals of its kind and can\'t change a non-animal\'s type, '
     'so it can\'t combine with a familiar option that changes either.', ['Improved Familiar']),
    ('Unsworn shaman hexes', 'An unsworn shaman gets hexes only from minor spirit (one at 1st, two at 4th and one more every 4 levels). She gains '
     'no hexes at the other hex levels.', ['Unsworn Shaman']),
    ('Once a day per target means per hexer', 'A hex that can affect a creature only once every 24 hours limits that hexer only: another character '
     'with the same hex can still use it on the target (witch FAQ).', []),
    ('Evil eye more than once', 'A target can carry several evil eye penalties if each use picks a different one (AC, attacks, saves, ability or '
     'skill checks); the same penalty again only resets the duration (witch FAQ; the shaman hex has the same wording).', ['Evil Eye']),
    ('Fortune lasts its full duration', 'The target can reroll once a round until the hex ends, then can\'t be targeted again for 24 hours (witch '
     'FAQ).', ['Fortune']),
    ('The healing hex hurts undead', 'It works as the cure spell, so it damages undead (witch FAQ).', ['Healing']),
    ('Delivering a touch while invisible', 'Your spirit animal delivering a touch spell is not you attacking, so your invisibility stays up.', []),
]

TRAPS = [
    ['Wandering spirit hexes are on your hex list', 'They aren\'t. Only your main spirit\'s hexes and the general hexes can be learned. A wandering '
     'spirit\'s hexes are open to the wandering hex alone.'],
    ['Extra Hex can take a wandering spirit\'s hex', 'It must be a hex of your main spirit (or a general hex).'],
    ['Split Hex for a shaman', 'It needs witch level 10th. A shaman can\'t take it without witch levels.'],
    ['Spirit magic is a second set of prepared spells', 'It is one spontaneous slot of each level you can cast, filled from your spirits\' lists when '
     'you cast. Metamagic lengthens its casting time.'],
    ['Heal is a 6th-level shaman spell', 'It is 7th level on the shaman list. The Life spirit casts it at 6th through spirit magic (11th level).'],
    ['Chant and cackle together', 'A shaman can\'t take both. Chant does the same job, so skip cackle.'],
    ['Witch Hex opens every witch hex', 'Not major or grand hexes, and not one with a shaman hex\'s name (charm, evil eye, fortune, healing, misfortune, tongues, ward).'],
    ['Your spirit animal is safe at home', 'You need it to prepare spells each day. If it dies you lose spellcasting until a 500 gp per level, 8-hour ritual a day later.'],
    ['Charisma doesn\'t matter', 'Spirit abilities run on 3 + Cha uses a day, and several hexes last Cha rounds. Keep Cha 12 to 14 unless you are a pure hexer.'],
    ['Arcane enlightenment uses Wis for everything', 'DCs use Wis, but you still need Int 10 + the spell\'s level to cast each wizard spell.'],
]

GAMBIT = [
    ['Spontaneous progression option (R0005, adopted)', 'A shaman may use sorcerer spell progression instead, with its boons and flaws (more slots, '
     'fewer spells known). It costs the prepared list, and spirit magic already gives you a spontaneous slot of each level, so most shamans should '
     'decline. Agree how spirit magic slots work first. ASK YOUR GM.'],
    ['Extra spell known per level (R0002, adopted)', 'Only matters if you take the spontaneous progression option.'],
    ['Shamans and firearms (R0002)', 'Shamans are proficient with simple weapons, so with firearms counted as simple, every shaman can use one. A '
     'heavy crossbow is the usual alternative.'],
    ['The best shaman favored class bonus (R0002)', 'With any race\'s bonus allowed, the human or half-orc extra cleric spell a level is the best for '
     'any race (see [[ch:abilities]]); the gnome\'s extra hexes suit a hexer.'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Unchained is used (R0004, adopted)', 'The shaman has no Unchained version. Unchained skill unlocks are options.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and a special '
     'belt holds one nonmagical tool, explosive, trap or potion you can use as a swift action. A potion of [[Cure Light Wounds]] there is the default.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See [[ch:abilities]].'],
    ['World spells (R0031 to R0037)', 'Exchange Heart (1st, all classes: pass a hero point to a willing ally or take one) is open to a shaman. The '
     'other world spells name cleric, druid, ranger or other lists; whether a shaman gets them is not stated. HOUSE RULE: read the Gambit rules and '
     'ASK YOUR GM.'],
    weapon_talents('A shaman has 3/4 BAB, so weapon talents grow slower than for a fighter; only a battle shaman will use them.'),
]

EITR_INTRO = ('The Elephant in the Room (THIRD-PARTY, used at the Gambit under R0001) changes almost nothing a caster shaman uses: hex feats, '
              'metamagic feats, Spell Focus, Augment Summoning, the channel feats and Toughness are unchanged. It matters for the battle shaman and the '
              'Mammoth rider, whose combat feats are rewritten.')

EITR_ROWS = [
    ['Hex and spirit animal feats', 'Unchanged: Extra Hex, Accursed Hex, Flexible Hex, Improved Familiar.', 'No change for any hexer path.', 'Table 1-1'],
    ['Power Attack', 'Removed; Risky Strike is a free option at BAB +1.', 'The battle shaman and Mammoth rider each gain a feat. Furious Focus still '
     'names Power Attack: agree it works with Risky Strike.', 'App. I; App. II'],
    ['Weapon Focus', 'Needs BAB +1 and covers a whole fighter weapon group.', 'One feat covers every spear or every club.', 'App. I'],
    ['Combat Expertise and Weapon Finesse', 'Removed; free options instead.', 'A Dex battle shaman saves a feat.', 'App. I; App. IV'],
    ['Dodge and Mobility', 'Merged into one feat.', 'Rarely taken by shamans.', 'App. I'],
    ['Armor Proficiency feats', 'Named Light, Medium and Heavy; shamans have Light and Medium free.', 'Heavy still costs a feat.', 'Table 1-1'],
    ['Extend Spell, Quicken Spell, Spell Focus, Augment Summoning, Selective Channeling', 'Unchanged.', 'No change for casters, summoners and healers.',
     'Table 1-1'],
]
