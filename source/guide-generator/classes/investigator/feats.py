"""Investigator tome: feats by role, and feat plans 1 to 20.

Prerequisites and benefits were checked against each feat's text in builder-ref (featb.py). EitR notes come from The Elephant in the
Room feat list (data/eitr.json and text/eitr.json). Investigator BAB: +1 at 2nd, +3 at 4th, +4 at 6th, +6 at 8th, +8 at 11th, +9 at
12th, +11 at 15th, +13 at 18th. Rows without lvl= get the earliest level from the build checks.
"""

PLAN_COLUMNS = ['Rapier duelist (human)', 'Two short swords', 'Skill expert']
PLANS = [
    ('1', 'Weapon Finesse · Improved Initiative (human)', 'Two-Weapon Fighting', 'Skill Focus (Perception) · Weapon Finesse (human)'),
    ('3', 'Weapon Focus (rapier)', 'Weapon Finesse', 'Extra Inspiration'),
    ('5', 'Fencing Grace', 'Double Slice', 'Signature Skill (Perception)'),
    ('7', 'Dodge', 'Weapon Focus (short sword)', 'Improved Initiative'),
    ('9', 'Extra Inspiration', 'Improved Two-Weapon Fighting', 'Extra Investigator Talent'),
    ('11', 'Improved Critical (rapier)', 'Improved Critical (short sword)', 'Iron Will'),
    ('13', 'Critical Focus', 'Critical Focus', 'Extra Inspiration'),
    ('15', 'Bleeding Critical', 'Two-Weapon Rend', 'Toughness'),
    ('17', 'Iron Will', 'Bleeding Critical', 'Lightning Reflexes'),
    ('19', 'Lightning Reflexes', 'Iron Will', 'Great Fortitude'),
]


def feats(g, ask):
    c = g.chapter('Feats', 'Finesse fighting first, then investigator feats, skills and ranged; feat plans to 20th', key='feats')
    c.bottom('A melee investigator wants [[Weapon Finesse]], [[Weapon Focus]] and [[Fencing Grace]] for Dexterity to damage with a rapier, then '
             '[[Improved Critical]] at 11th. Everyone wants [[Extra Inspiration]]: three more uses for one feat. You get only ten feats, so '
             'skip anything your talents or extracts already cover.')
    c.p(f'Lvl is the earliest investigator level that meets the prerequisites (ability scores aside). Feats that name a feat EitR removes are Ask '
        f'Your GM #{ask["eitr"]}.', 'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('feat', f'''
5 | Weapon Finesse | Dexterity to hit with a rapier, short sword or sap (not the sword cane, a one-handed weapon). | eitr=X:Removed. Finesse weapons use Dexterity to hit by default.
5 | Fencing Grace | Dexterity to damage with a rapier held in one hand. Dex 13, Weapon Finesse, Weapon Focus (rapier). | eitr=4:Still names Weapon Finesse, which EitR removes: agree the prerequisite falls away. {E}
4 | Weapon Focus | +1 attack with your weapon; the step to Fencing Grace. BAB +1. | eitr=4:Covers a whole weapon group.
4 | Improved Initiative | +4 initiative: drink your extract or study before the foe acts. |
4 | Improved Critical | Doubles your threat range: a rapier threatens on 15 to 20. BAB +8. |
3 | Critical Focus | +4 to confirm critical hits. BAB +9. |
3 | Bleeding Critical | 2d6 bleed on a critical hit with a piercing or slashing weapon. Critical Focus, BAB +11. |
3 | Dodge | +1 dodge AC. Dex 13. | eitr=3:Also gives Mobility\'s +4 against attacks of opportunity (+5 in all).
2 | Mobility | +4 AC against attacks of opportunity when you move. Dodge. | eitr=X:Merged into Dodge.
2 | Spring Attack | Move, attack once and keep moving. Studied combat wants full attacks. Mobility, BAB +4. |
3 | Two-Weapon Fighting | Two short swords: one more attack each round, each one with your study bonus. Dex 15. | eitr=4:Altered: lighter penalties with a finesse off-hand weapon.
3 | Double Slice | Full Strength bonus on off-hand damage. Only worth it with decent Strength; agile weapons add Dexterity to damage instead. Dex 15. |
3 | Improved Two-Weapon Fighting | A second off-hand attack. Dex 17, BAB +6. | eitr=4:Becomes Greater Two-Weapon Fighting, with a third off-hand attack at BAB +11 and Dex 15.
2 | Two-Weapon Rend | Extra damage when both weapons hit. BAB +11. |
3 | Combat Reflexes | More attacks of opportunity; a cheap way to use your study bonus more often. |
2 | Lunge | +5 ft. reach for a turn at –2 AC. BAB +6. |
2 | Combat Expertise | Only as a step to Improved Dirty Trick. Int 13. | eitr=X:Removed. Defensive Stance is free.
2 | Improved Dirty Trick | Blind or entangle the studied foe without provoking. Combat Expertise. | eitr=2:Folded into Deft Maneuvers. {E}
2 | Power Attack | For a Strength investigator with a heavy mace or morningstar. Str 13, BAB +1. | eitr=X:Removed. Risky Strike is free from BAB +1.
2 | Martial Weapon Proficiency | One martial weapon: a scimitar or longsword for a Strength build. Usually not worth a feat. |
''', title='Melee feats', sort=True)
    c.rated('feat', f'''
5 | Extra Inspiration | Three more inspiration uses a day; an investigator can take it again and again. |
4 | Extra Investigator Talent | One more talent: the best one you haven\'t taken yet. |
3 | Inspired Strike | When you damage a studied foe, one use adds an inspiration die to the damage. | lvl=4
3 | Focused Inspiration | Two skills roll d8 (d10 with amazing inspiration) on inspiration. | lvl=3
3 | Inspired Sneak Attack | One use rerolls 1s on studied strike dice. Small. | lvl=4
3 | Inspired Alchemy | Recreate an extract you drank in the last hour for inspiration equal to its level. A second haste for 3 uses. | lvl=4
''', title='Investigator feats', sort=True)
    c.rated('feat', f'''
4 | Iron Will | +2 Will. Your Will is good already; take it late. |
4 | Skill Focus | +3 on one skill (+6 at 10 ranks). Perception or Use Magic Device. |
3 | Signature Skill | Skill unlocks for one skill (MathFinder Unchained). Perception, Sense Motive or Disable Device. 5 ranks. |
3 | Toughness | +3 hit points, +1 per Hit Die beyond 3. A d8 melee character wants it. |
3 | Lightning Reflexes | +2 Reflex. |
3 | Great Fortitude | +2 Fortitude, your bad save. |
3 | Deceitful | +2 Bluff and Disguise (+4 at 10 ranks). A face or a master spy needs it. |
3 | Persuasive | +2 Diplomacy and Intimidate. |
2 | Alertness | +2 Perception and Sense Motive. Skill Focus is better on one skill. |
2 | Brew Potion | Brew potions of formulae you know. Caster level 3rd. | ask={ask["crafting"]}
2 | Leadership | A cohort and followers. Character level 7th. | ask={ask["leadership"]}
''', title='Skill and general feats', sort=True)
    c.rated('feat', f'''
3 | Point-Blank Shot | +1 attack and damage within 30 ft. For the star watcher\'s starknife or the steel hound\'s gun. | eitr=3:Needs Precise Shot first.
3 | Precise Shot | No –4 for shooting or throwing into melee. Point-Blank Shot. |
3 | Rapid Shot | One more ranged attack in a full attack, at –2. Dex 13, Point-Blank Shot. |
3 | Quick Draw | Draw a weapon as a free action: throw a starknife each attack. BAB +1. |
3 | Rapid Reload | Reload a one-handed firearm as a move action. | ask={ask["firearms"]}
3 | Amateur Gunslinger | One grit point and a 1st-level deed. The steel hound gets it free. | ask={ask["firearms"]}
3 | Extra Grit | Two more grit. Amateur Gunslinger. | ask={ask["firearms"]}
2 | Deadly Aim | –1 ranged attack for +2 damage. Dex 13, BAB +1. | eitr=X:Removed. Risky Strike covers ranged attacks.
''', title='Ranged feats', sort=True)
    c.plans(PLAN_COLUMNS, [(l, list(p)) for l, *p in PLANS],
            note='Human bonus feats are shown after a dot at 1st. Check every prerequisite against your own scores: Two-Weapon Fighting needs Dex 15, '
                 'Improved Two-Weapon Fighting Dex 17, and Fencing Grace Weapon Focus (rapier) first. Talents are in the Build Paths.')
