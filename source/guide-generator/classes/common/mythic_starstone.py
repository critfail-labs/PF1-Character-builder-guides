"""Hidden Ascension Stone hierophant abilities (Mythic Realms): Divine Patron (tier 1) and each deity's modified 3rd-tier hierophant ability.
Shared by the Mythic Player's Guide and the Hierophant tome. Tier groups: data/mythic-tiers.json notes Divine Patron tier 1, every other entry tier 3."""

STARSTONE = '''
4 | Divine Patron | Creatures who serve your deity treat you one step friendlier, and your divine spells on them (or yourself) are at +2 caster level. Unlocks your deity\'s modified 3rd-tier ability. | req=Hidden Ascension Stone ascension, an accepting deity
3 | Hidden Coin God (Divine Metamastery) | Spend 1 more use to raise Divine Metamastery\'s slot-increase limit by 1. Bonus path ability: Assured Skill (marshal). | req=Hidden Coin God
2 | Hidden Hell Prince (Alignment Insight) | Recognize outsiders within one alignment step even when disguised. Bonus: Eldritch Breach (archmage). | req=Hidden Hell Prince
2 | Hidden Revenge Goddess (Domain Immunity) | A turned spell can go to the caster or any creature within 15 ft. Bonus: Treacherous Critical (trickster). | req=Hidden Revenge Goddess
3 | Hidden Ale God (Domain Immunity) | When a spell you are immune to targets you, 1 use to turn it or heal 1d6 per spell level. Bonus: Assured Drinker (trickster). | req=Hidden Ale God
4 | Hidden Star Goddess (Divine Potency) | Each day roll 1d4 for a bonus slot of that level (2d4 if taken again at 6th tier). Bonus: Impossible Speed (champion). | req=Hidden Star Goddess
3 | Hidden Hunt God (Blessed Companion) | Your companion may also take Ability Focus, Improved Natural Armor, Improved Natural Attack or Multiattack as a bonus feat. Bonus: Limitless Range (champion). | req=Hidden Hunt God
3 | Hidden Battle God (Hurling Vengeance) | Greatswords you wield gain keen (or x3 if already keen). Bonus: Blowback (champion). | req=Hidden Battle God
2 | Hidden Storm God (Animal Friend) | Animal Friend also works on plants and vermin. Bonus: Raise Animal (guardian). | req=Hidden Storm God
3 | Hidden Valor Goddess (Enduring Blessing) | Extend the effect or cast it on a second adjacent creature (three if taken twice). Bonus: Crusader (champion). | req=Hidden Valor Goddess
3 | Hidden Perfection God (Divine Metamastery) | Counts as taking Divine Metamastery one more time. Bonus: Adamantine Mind (guardian). | req=Hidden Perfection God
2 | Hidden Monster Mother (Blessed Companion) | Coup de grace your own companion to regain 1d3 uses of mythic power. Bonus: Menacing Presence (marshal). | req=Hidden Monster Mother
3 | Hidden Magic God (Arcane Knowledge) | Take Arcane Knowledge at 3rd tier (sorcerer/wizard spells only), once before 6th. Bonus: Energy Conversion (archmage). | req=Hidden Magic God
3 | Hidden Secrets God (Hurling Vengeance) | Works with daggers and short swords, and 1 use casts poison on a creature you damage at range. Bonus: Shadow Stealth (trickster). | req=Hidden Secrets God
3 | Hidden Fate Goddess (Domain Immunity) | A third domain from any deity, and immunity to its harmful effects. Bonus: Flash of Omniscience (archmage). | req=Hidden Fate Goddess
3 | Hidden World-Eater (Hurling Vengeance) | Greataxes gain vicious (+1d6 more if already vicious). Bonus: Flash of Rage (champion). | req=Hidden World-Eater
3 | Hidden Sun Goddess (Life Current) | Counts as taking Life Current one more time. Bonus: Sacrificial Shield (guardian). | req=Hidden Sun Goddess
3 | Hidden Beauty Goddess (Enduring Blessing) | One spell of 1 minute per level can last 24 hours. Bonus: Inspiring Surge (marshal). | req=Hidden Beauty Goddess
3 | Hidden Forge God (Hurling Vengeance) | After a warhammer critical, an immediate extra attack on another foe within 10 ft. Bonus: Immovable (guardian). | req=Hidden Forge God
3 | Hidden Undeath Goddess (Abundant Healing) | Negative-energy damage from a spell or class ability can be split onto adjacent foes (at least 10 damage to each before the next). Bonus: Control the Mindless (trickster). | req=Hidden Undeath Goddess
2 | Hidden Pain God (Hand of Mercy) | Spend channel energy to inflict any condition Hand of Mercy removes. Bonus: Painful Gambit (marshal). | req=Hidden Pain God
'''


def rows(text=None):
    """The rows with their tier group added (Divine Patron tier 1, deity versions tier 3)."""
    lines = (text or STARSTONE).strip().splitlines()
    return '\n'.join(l.rstrip() + f'; lvl={1 if "| Divine Patron |" in l else 3}' for l in lines)
