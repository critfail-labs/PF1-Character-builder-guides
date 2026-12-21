"""Mythic Player's Guide: how path abilities work, every universal path ability, godling and Hidden Ascension Stone hierophant abilities."""
from classes.common import mythic_tiers, mythic_universal, mythic_starstone

# General ratings, for a typical mythic hero of any path. Path tomes re-rate these for their path.
UNIVERSAL = {
    'Extra Mythic Power': 4, 'Extra Mythic Feat': 3, 'Legendary Item': 4, 'Mythic Spellcasting': 3, 'Enhanced Ability': 3,
    'Pure Destiny': 4, 'Unchanging': 3, 'Fearless': 3, 'Pure Body': 2, 'Pure Senses': 2, 'Sleepless': 3, 'Mythic Presence': 3,
    'Mythic Sight': 3, 'Farwalker': 2, 'Tongues': 2, 'Pierce the Darkness': 2, 'Mythic Sustenance': 2, 'Longevity': 1, 'Mythic Craft': 2,
    'Commune with Power': 2, 'Ultimate Versatility': 2, 'Beyond Morality': 2, 'Divine Source': 2,
    'Display of Strength': 2, 'Display of Dexterity': 2, 'Display of Constitution': 2, 'Display of Intelligence': 1, 'Display of Wisdom': 1,
    'Display of Charisma': 2, 'Interplanar Prestige': 2, 'Binding Ritual': 2, 'Returning Flasks': 2, 'Splash Back': 2, 'Mythic Burn': 4,
    'Borrow Mythic Power': 2, 'Mythic Contact': 1, 'Occult Mastery': 1, 'Phantom Possession': 1, 'Seal of the Star Tower': 3,
    'Voice of the Spire': 3, 'Spellscarred': 3, 'Defy Death': 2, 'Hidden Name 434 Physiology': 2, 'Touched by the Depths': 2, 'Dampen Magic': 1,
    'Telepathic Mindlink': 1, 'Waters of Contemplation': 1, 'Mortal Herald': 2, 'As Foretold': 3, 'Seat of Power': 1,
}
NOTES = {
    'Extra Mythic Power': '+ The single most useful universal pick for any path that spends power every round.',
    'Legendary Item': '+ Best on the item you use every round: a weapon, armor or a caster\'s staff.',
    'Mythic Spellcasting': '+ Rated for casters: a staple for archmages and hierophants.',
    'Enhanced Ability': '+ Your attack or casting score: a permanent +1 to hit, damage or DCs.',
    'Pure Destiny': '+ No more dominated allies: the defence every non-caster wants.',
    'Mythic Burn': '+ Rated for kineticists, for whom it is a top pick.',
}


def path_abilities(g, ask):
    c = g.chapter('Path Abilities and the Universal List', 'How path abilities work, and all 50 universal abilities rated', key='abilities')
    c.bullets([
        'You gain **one path ability every tier**, from your path\'s list or the universal list. Once chosen it never changes.',
        'Each ability has a **tier group**: 1st, 3rd or 6th. You can take a 3rd-tier ability only at tier 3 or later, a 6th-tier ability at tier 6 or later. '
        f'Every ability in this guide shows its group as **Tier** under the name. {mythic_tiers.SOURCE_NOTE}',
        'Unless an ability says otherwise you can take it only once. Some need a class feature (bloodline, hexes, ki, rage, a companion) or a minimum tier.',
        'Many path abilities spend mythic power. Count them against surge, amazing initiative and your tier-1 ability.',
        'A few abilities sit on several path lists (Armor Master, Ever Ready, Enhance Magic Items, Mirror Dodge and others): the path tomes rate each where it appears.',
    ])
    c.h('Universal path abilities')
    c.p(f'Open to every mythic hero in place of a path ability. Rated here for a typical hero; each path tome re-rates them for its path. Abilities marked '
        f'"needs" depend on a place or source in your campaign (Ask Your GM #{ask["realms"]}).', 'small')
    c.rated('universal', mythic_universal.rows(UNIVERSAL, ask['realms'], NOTES), extra='req', sort=True)
    c.bottom('For almost anyone: [[Extra Mythic Power]] once or twice, [[Pure Destiny]] at tier 3, and [[Legendary Item]] on your main item. Casters add '
             '[[Mythic Spellcasting]]. Everything else depends on your campaign.')


GODLING = '''
3 | Drunken Luck | Immediate action after the roll, 1 use: + double your tier to AC against one attack or on one save; you are staggered for a round. | req=Hidden Ale God
4 | Fires of Dawn | Swift action, 1 use: a warm fire shield dealing 1d8 + double tier fire to attackers (even with reach) for tier minutes. | req=Hidden Sun Goddess
3 | Hidden Storm God's Grace | Move action, 1 use: wind wall against ranged attacks (+2 caster level on air spells), or waves (20% melee miss chance, half fire damage) for tier minutes. | req=Hidden Storm God
4 | Mantle of the Inheritor | Swift action, 1 use: end one disease, fear or poison on you; standard action to end one on an ally within 30 ft. | req=Hidden Valor Goddess
4 | Prior Claim | Immediate action, 1 use: delay every mind-affecting effect on you for tier rounds, renewable each round. | req=Hidden Hell Prince
3 | Roar of Triumph | Free action on a kill, 1 use: non-mythic foes within 30 ft. are deafened and shaken (Will halves the duration). | req=Hidden Battle God
3 | Savored Sting | Free action after a melee hit, 1 use: poison dealing 1d3 Dex and 1d3 Cha a round for tier rounds (Fort negates). | req=Hidden Revenge Goddess
3 | Still the Blade | Immediate action, 1 use: one creature within 30 ft. can\'t attack another this action (Will negates); only lower-tier creatures. | req=Hidden Beauty Goddess
3 | Tempered Steel | Swift action in armor, 1 use: DR 5/adamantine until it has stopped 20 damage per tier. | req=Hidden Forge God
3 | Wanderer's Touch | Swift action, 1 use: your weapon gains throwing and returning for tier minutes; 1 more use lets one full attack of throws bounce between foes. | req=Hidden Star Goddess
2 | Way of Knowing | Standard action, 1 use: learn the direction to a creature you have met (or that it is on another plane). | req=Hidden Hunt God
3 | World Breaker | Free action after a melee critical, 1 use: difficult terrain 10 ft. per tier around the target; 2 uses for a shock wave that can collapse floors. | req=Hidden World-Eater
2 | Barbs of Ecstasy | Permanent +2 armor spikes that hurt natural attackers and grapplers (1d6+2); 1 use makes them unholy for tier rounds. | req=Hidden Pain God
3 | Birth Nightmare | Full round, 1 use and 3d6 damage to yourself: phantasmal killer (DC 10 + tier + Cha, caster level double tier) on a lower-tier creature. | req=Hidden Monster Mother
2 | Hidden Name 25' Blessing | 1 use: poison your weapon and allies\' wielded weapons at once from doses you carry. | req=Hidden Secrets God
2 | Blade of the Undying | Swift action, 1 use: an arm becomes a +1 scythe that hits as two-handed for tier rounds; 1 more use adds wounding. | req=Hidden Undeath Goddess
3 | Claim the Price | When an adjacent foe crits you, 2 uses: a lesser geas on it (lower-tier creatures with fewer HD than your level + tier). | req=any Lord of Evil
4 | Eldritch Insight | Metamagic spells use the slot level for their save DCs; 1 use swaps a prepared spell\'s metamagic for other metamagic you know. | req=Hidden Magic God
3 | Final Rest | Constant detect undead; standard action, 1 use: a touch dealing 1d10 × tier to an undead (some halve with Will). | req=Hidden Fate Goddess
3 | Shadow of the First Vault | + half tier caster level on potions, scrolls, staves and wands, and spend mythic power to add metamagic to spells cast from them. | req=Hidden Coin God
3 | Tip the Balance | Swift action, 1 use: your attacks count as any alignment for DR, and your alignment as the most favorable, for tier minutes. | req=any Lord of Equilibrium
3 | Champion of Weal | Standard action, 2 uses: a non-mythic evil creature within 30 ft. turns good for tier minutes (Will negates; not evil outsiders). | req=any empyreal lord
4 | Transcendent Self | Swift action, 1 use: +1 sacred bonus to every ability score for tier minutes; +2 for 3 uses, +3 for 5. Ki can stand in for all but 1 use. | req=Hidden Perfection God
'''




def godling(g, ask):
    c = g.chapter('Godling and Hidden Ascension Stone Abilities', 'Deity-bound path abilities for children of gods and Hidden Ascension Stone hierophants', key='godling')
    c.p('Two sets of path abilities depend on a god rather than a path. Both are campaign-dependent: take them only if your origin allows '
        f'(Ask Your GM #{ask["godling"]} and #{ask["realms"]}). Tier groups are shown under each name.', 'body')
    c.h('Godling path abilities (Mythic Origins)')
    c.p('For a hero whose ascension is godling: the child of a god. Each is tied to one deity (or a group, such as any empyreal lord). '
        'Unless an ability says otherwise, you can take **only one** godling path ability. They take a normal path ability pick.', 'small')
    c.rated('godling', mythic_tiers.ability_rows('Godling', GODLING), extra='req', sort=True)
    c.h('Hidden Ascension Stone hierophant abilities (Mythic Realms)')
    c.p('A hero who ascends with the Hidden Ascension Stone most likely becomes a hierophant and can petition a deity. If accepted, take **Divine Patron** (tier 1); '
        'then at tier 3 or higher you can take your deity\'s modified version of a 3rd-tier hierophant path ability (if you already have the base '
        'ability, it simply becomes the modified one), and the deity also grants a bonus path ability from another path. The Hierophant tome covers these in full.', 'small')
    c.rated('starstone', mythic_starstone.rows(), extra='req', sort=True)
    c.bottom('If your hero is a godling, one ability is all you get: [[Transcendent Self]] (Hidden Perfection God), [[Eldritch Insight]] (Hidden Magic God), [[Fires of Dawn]] '
             '(Hidden Sun Goddess), [[Prior Claim]] (Hidden Hell Prince) and [[Mantle of the Inheritor]] (Hidden Valor Goddess) are the strongest. A Hidden Ascension Stone hierophant takes Divine Patron '
             'at tier 1 for the caster level boost and plans the deity\'s modified ability for tier 3.')
