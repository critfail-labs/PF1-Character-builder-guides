"""Ninja tome: every ninja archetype, rated. Summaries were written from each archetype's full text in builder-ref
(text/archetypes.json); replaces= is written by hand, because two stored lists leave items out (Mask of the Living God
also replaces poison use; Petal Ninja also replaces light steps)."""


def archetypes(g, ref, ask):
    n = len(ref.archetypes('ninja'))
    c = g.chapter('Archetypes', f'All {n} ninja archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('Most ninjas play without an archetype: the class is complete as it is. The [[Gunpowder Bombardier]] is the strong one, an area '
             'blaster with stunning bombs for the uncanny dodge line. The [[Hunting Serpent]] trades three tricks for a sure sneak attack on one '
             'marked foe a round. The others are for a theme or a race.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. The reference files hold {n} ninja archetypes. They hold '
        f'no rule that lets a ninja take a rogue archetype, so this tome treats rogue archetypes as unavailable (Ask Your GM #{ask["rogue_arch"]}).',
        'small')
    c.rated('archetype', f'''
4 | Gunpowder Bombardier | 1 ki (2nd): a gunpowder bomb thrown 20 ft. at a grid point, 1d6 bludgeoning in a 10-ft. burst (20 ft. for 1 more ki), +1d6 at 5th and every 2 levels (9d6 at 19th), Reflex half (Dex-based DC). 1 more ki adds dazzled, deafened, entangled or shaken (4th), then nauseated or stunned (8th), for half your level in rounds. Delayed bombs at 8th. | replaces=ninja trick at 2nd, uncanny dodge, improved uncanny dodge. Changes ki pool
3 | Hunting Serpent | Death mark (4th): once a day (more at 8th, 12th, 16th), a swift action marks a foe you sneak attacked; +1 attack and damage against it, rising. Certain demise (10th): your first attack each round against the marked foe gets sneak attack damage no matter what (no other sneak attack effects). Survival as a class skill. | replaces=no trace, uncanny dodge, improved uncanny dodge, ninja tricks at 10th, 12th and 16th. Changes class skills (Survival for Knowledge (nobility))
3 | Petal Ninja | Ghoran only. Blossom shower (2nd, 1 ki): set aside sneak attack dice for a 15-ft. cloud that conceals, then dazzles, sickens, fascinates, staggers or nauseates (DC 10 + twice the dice + Cha). Gaseous form for 1 ki (4th), and change light levels (6th). | replaces=ninja trick at 2nd, no trace, uncanny dodge, improved uncanny dodge, light steps. Changes class skills (Heal for Appraise); ask={ask["races"]}
2 | Mask of the Living God | A masked enforcer: bolas, saps and whips; a mundane identity as many guises at 1st; expurgate (2nd, 1 ki on damage) imposes fumbletongue, and strikes the target mute at 6th; +1/2 level morale bonus on Intimidate and Sense Motive (3rd). Abilities work only with the mask on, and you lose the ki extra attack. | replaces=poison use, no trace. Changes weapon and armor proficiency, ki pool (no extra attack)
2 | Frozen Shadow | A tracker: +1/2 level on Survival to follow tracks and Perception to see through disguises (4th), full speed while tracking (8th), bonuses against illusions. 1 ki for endure elements, but no running-start jumps. | replaces=uncanny dodge, improved uncanny dodge. Changes class skills (Survival for Diplomacy), ki pool
''', extra='replaces')
    c.h('Combining archetypes')
    c.p('No two of the five combine. Every pair but one shares a replaced feature (uncanny dodge, no trace, the 2nd-level trick or the class '
        'skills), and the one pair that doesn\'t, the frozen shadow and the mask of the Living God, both alter the ki pool.', 'small')
    c.callout('note', 'Rogue archetypes and rogue-only options',
              'The Eldritch Scoundrel rogue archetype can take ninja tricks in place of rogue talents (treating rogue level as ninja level), and '
              'rogues reach ninja tricks through the ninja trick and master tricks talents: that road runs from rogue to ninja, not back. Those '
              'options are rated in the Rogue tome.')
