"""Bloatmage: content. Rules from classes/prestige.md (builder-ref text, City of Strangers)."""

NAME, PACKAGE, VERSION, MOTIF = 'Bloatmage', 'prestige_bloatmage', '1.1', 'book'
TAGLINE = 'a short guide to the Bloatmage prestige class, the arcanist who stores magic in surplus blood, in MathFinder 1st Edition'
TOPICS = 'Entry · Routes · Features · Feeders · Sample build · EitR'
VERDICT = 4

LEAD = ('The Bloatmage keeps full arcane casting at all ten levels and adds a blood pool: points that let you cast a spell without spending its slot. '
        'Bloating adds more points, at the risk of sickness or a deadly rage, and the body that results is slow, heavy and easy to bleed. '
        'It is one of the strongest pure-caster prestige classes, if you accept the speed and the gamble. '
        'Its entry feat, Bloatmage Initiate, is [3.5e-era, reprinted]: first printed for 3.5 and reprinted in City of Strangers.')

GLANCE = [
    ('Role', 'Arcane artillery: more spells per day than any wizard of the same level.'),
    ('Best way in', 'Wizard 5 (enter at 6th): 3rd-level spells at 5th; a human takes Spell Focus and Bloatmage Initiate at 1st. A witch 5 enters at 6th too.'),
    ('Strengths', 'No lost caster levels; blood points recast spells (up to 10 spell levels a day at 10th, more with bloat); +1 caster level in one school from the entry feat; natural armor.'),
    ('Weaknesses', 'Permanent medium load (max Dex +3, -3 armor check, about 20 ft speed), 10 ft less at 7th; bleed costs blood points; overbloating risks a rage that ends with you dying.'),
]
BOTTOM = ('A strong pick for a wizard, witch or sorcerer who wants raw spell count. Enter at 6th as a wizard 5, spend [[Blood Pool]] points on your best '
          'spells, and use [[Bloat]] only when the pool is low, so you never pass your class level. Plan around the slow speed with fly and teleport.')

HOW = {
    'Feats': 'Bloatmage Initiate [3.5e-era, reprinted] and Spell Focus (any school), which it needs: two feats, both useful to a caster.',
    'Spells': 'Cast 3rd-level arcane spells: wizard or witch 5th, sorcerer or arcanist 6th, magus or bard 7th.',
}
ENTRY = dict(feats=['Bloatmage Initiate', 'Spell Focus'], spell={'arcane': 3})

ROUTES = [
    dict(name='Wizard 5', how='3rd-level spells at 5th; a human takes both feats at 1st. The standard route.', sequence=[['Wizard', 5]]),
    dict(name='Witch 5', how='3rd-level spells at 5th; hexes stall, but the patron spells keep coming.', sequence=[['Witch', 5]]),
    dict(name='Sorcerer 6', how='3rd-level spells at 6th; a spontaneous caster keeps the slot when paying blood points.', sequence=[['Sorcerer', 6]]),
    dict(name='Magus 7', how='3rd-level spells at 7th; Bloatmage Initiate\'s Dex cap and armor check penalty hurt a gish.', sequence=[['Magus', 7]]),
]

FEATURES_INTRO = ('No new weapon or armor proficiencies. Spells per day: +1 level of an arcane spellcasting class at every level, so no caster levels '
                  'are lost. The entry feat is part of the package: +1 caster level in one school with Spell Focus, but a permanent medium load '
                  '(max Dex +3, armor check penalty -3, speed usually 20 ft for a Medium creature).')
FEATURES = '''
5 | Blood Pool | At 1st, blood points equal to your class level, regained when you rest. Spend points equal to a spell\'s level to cast it without using its slot (a prepared spell stays prepared). More points than your level makes you sickened; more than twice your level starts a 1d6-round rage that ends at -1 hp and dying. | db=Blood Pool
4 | Bloat | A free action to gain extra blood points: once a day (1d4) at 1st, twice at 4th, three times at 8th; the dice grow with it. Best used when the pool is nearly empty. | db=Bloat
4 | Absorb Bloodline | At 10th, once a day, drink a pint of blood (1 Con damage) from a sorcerer or affiliated creature to use that bloodline\'s powers for 1 hour, at your arcane caster level. With Brew Potion, store it as a draught. | db=Absorb Bloodline
2 | Corpulence | +1 natural armor at 3rd, +2 at 7th, but 7th also costs 10 ft of speed: "This penalty stacks with the penalty from the Bloatmage Initiate feat." Never below 5 ft; magical flight is unaffected. | db=Corpulence
1 | Hemophilia | Heal DCs to stop your bleeding are 5 higher, and each bleeding wound costs a blood point. | db=Hemophilia
'''

FEEDERS = '''
5 | Wizard | Enters at 6th; blood points recast the best prepared spells, and nothing is lost.
4 | Witch | Enters at 6th; more spells for a hex caster who already stays back.
4 | Sorcerer | Enters at 7th; blood points are extra slots for few spells known. Absorb Bloodline adds a second bloodline.
3 | Arcanist | Enters at 7th; the pool stretches a small number of slots.
2 | Magus | Enters at 8th; the Dex cap and armor check penalty hurt a gish more than a blaster.
'''

PATH_ROUTE = 'Wizard 5'
PATH = dict(
    name='Blood battery', rating=4, tags=['casting', 'blasting'],
    pitch='A human evoker wizard 5 who enters at 6th, keeps every caster level, and uses blood points to cast their best spells twice.',
    online='Online at 6th (blood pool); natural armor at 8th; three bloats a day at 13th; Absorb Bloodline at 15th.',
    round='Cast your strongest prepared spell, then spend blood points to keep it prepared and cast it again next round.',
    build=[('Race', 'Human: a bonus feat and a skill rank every level.'),
           ('Scores', 'Str 8, Dex 14, Con 14, Int 19 (17 + 2), Wis 12, Cha 12.'),
           ('Classes', 'Wizard 5, Bloatmage 10, wizard 5.'),
           ('School', 'Evocation specialist; Spell Focus and Bloatmage Initiate in evocation.')],
    sequence=[['Wizard', 5], ['Bloatmage', 10], ['Wizard', 5]],
    multiclass='Wizard to 5, all ten bloatmage levels, then wizard.',
    levels=[
        (1, 'Wizard 1: Spell Focus (evocation), Bloatmage Initiate (human), Scribe Scroll (bonus). +1 caster level for evocation.'),
        (3, 'Wizard 3: Improved Initiative.'),
        (5, 'Wizard 5: Toughness, Brew Potion (bonus). 3rd-level spells.'),
        (6, 'Bloatmage 1: blood pool, bloat, hemophilia.'),
        (7, 'Bloatmage 2: Spell Penetration.'),
        (8, 'Bloatmage 3: corpulence (+1 natural armor).'),
        (9, 'Bloatmage 4: Quicken Spell. Bloat twice a day.'),
        (11, 'Bloatmage 6: Greater Spell Focus (evocation).'),
        (13, 'Bloatmage 8: Greater Spell Penetration. Bloat three times a day.'),
        (15, 'Bloatmage 10: Maximize Spell. Absorb bloodline.'),
        (17, 'Wizard 7: Empower Spell.'),
        (19, 'Wizard 9: Iron Will.'),
        (20, 'Wizard 10: Craft Wondrous Item (bonus). Caster level 20; 9th-level arcane spells.'),
    ],
    items=[('Headband of vast intelligence', 'Spell DCs and bonus spells.'),
           ('Winged boots or a carpet of flying', 'Magical flight ignores the corpulence speed loss.'),
           ('Mithral items and a bag of holding', 'The medium load is permanent, so carry nothing heavy.')],
    weak=['Speed 20 ft from 1st (the entry feat) and 10 ft from 12th without magic.',
          'Bleed attacks drain the pool.',
          'An unlucky bloat can push the pool past twice your level.'],
    eitr='',  # nothing depends on EitR: the path page says 'No change' and the EitR table leaves the path out
    ask=[1],
)

EITR_INTRO = ('EitR does not touch the Bloatmage: Spell Focus is unchanged, Bloatmage Initiate is not in its tables, and no class feature names a changed feat.')
EITR_EXTRA = []
EITR_NOT = ['Entry requirements', 'Class features', 'The sample build\'s feats']

ASK = [
    ('bloatdice', 'Bloat dice',
     'The class table says 2d4 at 4th and 3d4 at 8th; the Bloat text says 1d8 and 1d12. Agree which one you use before play.'),
    ('initiate', 'Bloatmage Initiate and later schools',
     'The feat\'s +1 caster level applies to one school you have Spell Focus in, chosen when you take it. Agree whether a second Spell Focus lets you move it.'),
]
TRAPS = [
    ['Bloat whenever you can', 'Points above your class level make you sickened; above twice your level start a rage that ends with you dying. Bloat only when the pool is low.'],
    ['Blood points are new spells', 'They only recast spells you know or have prepared, at a cost equal to the spell\'s level.'],
    ['The speed loss is only at 7th', 'Bloatmage Initiate already sets a medium load from 1st; corpulence adds another 10 ft at 7th.'],
    ['Leftover points vanish on rest', 'Rest restores the pool to your class level but does not lower a higher total; you stay sickened until you spend down.'],
]
