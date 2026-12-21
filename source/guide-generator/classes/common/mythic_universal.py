"""Universal path abilities, shared by every mythic guide.

NOTES holds one neutral rules summary per ability (from the reference files). A guide rates them for its own path with
rows(ratings, ask_realms, notes=...): ratings maps every ability name to 1-5, and notes may replace or extend a summary
for that path (a leading '+' appends). Tiers come from mythic_tiers, so rows never carry lvl by hand.
"""
from . import mythic_tiers

# name: (summary, req)   req is shown under the name; 'realm' marks a place- or source-bound ability (gets the realms Ask Your GM).
NOTES = {
    'Extra Mythic Power': ('+2 uses of mythic power a day. Up to three times.', 'up to three times'),
    'Extra Mythic Feat': ('One more mythic feat. Up to half your tier times.', 'up to half your tier'),
    'Legendary Item': ('One non-consumable item becomes legendary and bonded to you: legendary surge, legendary power and up to 3 legendary abilities '
                       '(no more than your tier). Again at tier 3 (6 abilities, minor artifact) and tier 6 (10, major artifact).', 'up to three times'),
    'Mythic Spellcasting': ('Learn mythic versions of spells you can cast: tier spells, plus one each new tier. Up to three times (tier more each time).', 'up to three times'),
    'Enhanced Ability': ('+2 to one ability score, permanently. Up to six times, a different score each time.', 'up to six times'),
    'Pure Destiny': ('Immune to non-mythic curses and compulsions.', ''),
    'Unchanging': ('Immune to non-mythic polymorph and petrification.', ''),
    'Fearless': ('Immune to fear from non-mythic sources.', ''),
    'Pure Body': ('Immune to non-mythic diseases and poisons.', ''),
    'Pure Senses': ('Immune to non-mythic blindness and deafness.', ''),
    'Sleepless': ('No need to sleep, immune to sleep effects, and you can regain rest-based abilities (spells included) with 1 hour of meditation a day.', ''),
    'Mythic Presence': ('1 use: a 30-ft. frightful presence for a minute. Non-mythic foes that fail a Will save (DC 10 + tier + Cha) are panicked for a minute, '
                        'and shaken if they succeed.', ''),
    'Mythic Sight': ('Blindsense 30 ft. Take it again to see through non-mythic illusions as with true seeing.', 'twice'),
    'Farwalker': ('Plane shift once a day (caster level double your tier); taken twice, three times a day.', 'twice'),
    'Tongues': ('Speak and understand any language, as the spell.', ''),
    'Pierce the Darkness': ('Darkvision 60 ft., or +60 ft. if you have it.', ''),
    'Mythic Sustenance': ('No need to eat, drink or breathe; immune to inhaled poisons.', ''),
    'Longevity': ('You no longer die of old age, and aging penalties to physical scores go away.', ''),
    'Mythic Craft': ('Double progress on Craft checks, masterwork for its cost alone, and + tier on checks to make magic items.', ''),
    'Commune with Power': ('Once a day, a 1-hour ritual that acts as commune with the source of your power.', ''),
    'Ultimate Versatility': ('Once a day, change one class feature choice for tier minutes (the book swaps an arcane bond item for a familiar); half uses if limited.', ''),
    'Beyond Morality': ('No alignment: join any class whatever its alignment rule, and alignment-based effects treat you as the most favorable alignment. '
                        'Breaking a class code can still cost class features (GM).', ''),
    'Divine Source': ('Grant divine spells and two domains to followers, and cast one domain spell of each level up to your tier a day as a spell-like ability.', ''),
    'Display of Strength': ('Free action, 1 use: +20 on one Str check or Str-based skill check, or on Str for carrying capacity for tier hours.', ''),
    'Display of Dexterity': ('Free action, 1 use: +20 on one Dex check or Dex-based skill check.', ''),
    'Display of Constitution': ('Free action, 1 use: +20 on one Con check, or on Con against heat, cold, fatigue and exhaustion for tier hours.', ''),
    'Display of Intelligence': ('Free action, 1 use: +20 on one Int check or Int-based skill check.', ''),
    'Display of Wisdom': ('Free action, 1 use: +20 on one Wis check or Wis-based skill check.', ''),
    'Display of Charisma': ('Free action, 1 use: +20 on one Cha check or Cha-based skill check.', ''),
    'Interplanar Prestige': ('Half tier on Diplomacy and Intimidate with aligned outsiders and on Leadership for an outsider cohort; from 7th level, 2 uses to cast '
                             'lesser planar ally (more at higher level and tier).', 'Cohorts and Companions'),
    'Binding Ritual': ('Spellcasters add binding, dimensional anchor, the magic circles and the planar bindings to their spells known; anyone can spend 1 use for a '
                       'magic circle in a calling diagram.', 'Cohorts and Companions'),
    'Returning Flasks': ('A thrown splash weapon that misses returns to you; 1 use picks the square a miss lands in.', 'Alchemy Manual'),
    'Splash Back': ('Splash damage hits creatures giving the target soft cover; 1 use on a splash weapon critical for a direct hit on a second creature.', 'Alchemy Manual'),
    'Mythic Burn': ('Spend mythic power to reduce burn one for one, or take 1 burn in place of a use. Needs the burn class feature.', 'kineticist'),
    'Borrow Mythic Power': ('Move action: your channeled spirit gains 1 influence and gives 2 uses for that spirit\'s path abilities.', 'medium'),
    'Mythic Contact': ('Outside contact can call a far more powerful contact (legend lore answers) for 1 use, at a high price.', 'outside contact'),
    'Occult Mastery': ('+ tier on occult skill unlocks and tier more uses a day; 1 use to use one you lack.', 'Occult Adventures rules'),
    'Phantom Possession': ('Full round, 1 use: your phantom controls your body while you project your spirit, incorporeal with fly 60 ft.', 'spiritualist'),
    'Seal of the Star Tower': ('Standard action, 1 use: a melee touch that stops spells, spell-like and supernatural abilities for a round.', 'realm:Star Tower'),
    'Voice of the Spire': ('1 use: act in a surprise round you would miss; 2 uses for a full set of actions in it.', 'realm:Mordant Spire'),
    'Spellscarred': ('Spell resistance 11 + level + tier against one spell, costing 1 use only if it stops the spell.', 'realm:Mana Well'),
    'Defy Death': ('Immediate action, 1 use: +5 on one save against energy drain, death effects or permanent negative levels; more if taken again.', 'realm:Cenotaph'),
    'Hidden Name 434 Physiology': ('A permanent alchemist mutation discovery (chameleon, preserve organs, tumor familiar or vestigial arm). Retakes cost mythic power.', 'realm:Doorway to the Red Star'),
    'Touched by the Depths': ('Hold breath; 1 use for a swim speed, water breathing and underwater tremorsense.', 'realm:Mordant Spire'),
    'Dampen Magic': ('Swift action, 1 use: halve the remaining duration of a spell on you.', 'realm:Mana Well'),
    'Telepathic Mindlink': ('1 use: sending or telepathic bond; twice, a permanent bond.', 'realm:Doorway to the Red Star'),
    'Waters of Contemplation': ('Turn a potion into a cognatogen for yourself.', 'realm:Doorway to the Red Star'),
    'Mortal Herald': ('Cast domain spells of your deity as spell-like abilities for 1 use; commune at 6th tier.', 'realm:a Herald trial (Mythic Origins)'),
    'As Foretold': ('Full round, 2 uses: roll your surge die + 10 and use it for a later d20 roll within 10 minutes.', 'realm:a cyclops myth-speaker'),
    'Seat of Power': ('Divine Source tied to one holy site.', 'realm:a cyclops myth-speaker'),
}


def rows(ratings, ask_realms, notes=None):
    """Rows text for the universal chapter. ratings: every universal ability -> rating."""
    notes = notes or {}
    missing = sorted(set(NOTES) - set(ratings))
    extra = sorted(set(ratings) - set(NOTES))
    if missing or extra:
        raise KeyError(f'universal ratings: missing {missing}, unknown {extra}')
    out = []
    for name in NOTES:
        note, req = NOTES[name]
        if name in notes:
            n = notes[name]
            note = note + ' ' + n[1:].strip() if n.startswith('+') else n
        opts = []
        if req.startswith('realm:'):
            opts += [f'req=needs {req[6:]}', f'ask={ask_realms}']
        elif req:
            opts.append(f'req={req}')
        out.append(f'{ratings[name]} | {name} | {note} | ' + '; '.join(opts))
    return mythic_tiers.ability_rows('Universal', '\n'.join(out))


assert set(NOTES) == set(mythic_tiers.names('Universal')), sorted(set(NOTES) ^ set(mythic_tiers.names('Universal')))
