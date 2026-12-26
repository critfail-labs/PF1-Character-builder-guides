"""Legendary Samurai tome: Official FAQs, traps, Gambit house rules, The Elephant in the Room (rows).

The class has no FAQ of its own (it isn't an official class). The FAQs here are from the feat texts in the reference files.
"""
from classes.common.gambit_rows import weapon_talents

FAQS = [
    ('Vital Strike with Spring Attack or a charge', 'No. Vital Strike works only with an attack action, and Spring Attack and a charge are not '
     'attack actions. The iaijutsu strike is an attack action by its own text, so Vital Strike does apply to it. The same answer rules out '
     'an iaijutsu strike on a charge.', ['Vital Strike', 'Iaijutsu strike']),
]

TRAPS = [
    ['Strike with techniques on a full attack', 'An iaijutsu strike is an attack action: one swing. A full attack, a charge and Spring Attack '
     'can\'t carry one. The exceptions are spelled out: Flowing River Cut, Opportune Slash, Split Shot and the Spirit Charge kiai art.'],
    ['Hold the blade in two hands and still use the sheath', 'Sheathe block needs a free hand, and so does [[Slashing Grace]]. '
     '[[Furious Focus]] needs both hands on the weapon.'],
    ['Save spirit for later', 'The pool empties a minute after the fight and stops at your Charisma modifier. Unspent spirit is wasted.'],
    ['Decide on the save reroll after seeing the die', 'Resolute must be declared before you roll.'],
    ['Challenge as an archer', 'Challenge adds damage to melee attacks only. A Yumi Sniper should trade it for Studied Target.'],
    ['Use a wakizashi for the strike', 'It is a light weapon. The strike needs a one-handed slashing weapon.'],
    ['Take Weapon Specialization', 'This class doesn\'t count as fighter levels. You get it only through Weapon Training or Bonus Feats.'],
    ['Play a Master Striker without Improved Unarmed Strike', 'The archetype gives a monk\'s damage but not the feat, so without it your punches '
     'provoke attacks of opportunity.'],
    ['Stack Ranged Cut and Tornado Cut', 'One technique a strike, or one slash plus one cut from 10th. Never two cuts.'],
    ['Buy official samurai items', 'Resolve here has no daily uses to raise, and there is no order or weapon expertise.'],
]

GAMBIT = [
    ['Favored class bonuses (R0002)', 'This class\'s bonuses are already open to every race. See [[ch:abilities]].'],
    ['25-point buy (R0006, adopted)', 'The Build Paths here use 25 points, so they work as written.'],
    ['Firearms are simple weapons (R0002)', 'You are proficient with simple weapons, so a [[Gunblade Duelist]]\'s backup gun costs little.'],
    ['Environmental actions and the special belt (R0007, adopted)', 'HOUSE RULE: using something in the environment is a swift action, and '
     'so is taking an item from a special belt. Challenge is a swift action too, so plan which comes first.'],
    ['Two starting traits (R0008, adopted)', 'Two traits, or three with a drawback. See the trait ratings in [[ch:abilities]].'],
    ['EitR, hero points and background skills (R0001, adopted)', 'EitR is in use, so read every teal EitR line in this tome as the rule. '
     'Background skills help with Craft, Perform, Profession and Knowledge (history, nobility).'],
    weapon_talents('A legendary samurai has full BAB, so weapon talents grow as fast for it as for a fighter.'),
]

EITR_INTRO = ('This is a second, separate third-party book: the Legendary Samurai doesn\'t need it. EitR was written for official classes and has no '
              'entry for this one. Spirit, techniques, kiai arts and the Vital Strike line work exactly as before. What changes is the feats '
              'around them, and three features that hand out or lean on a removed feat. Every Build Path that takes Power Attack or Deadly Aim '
              'gains a feat: spend it on [[Extra Iaijutsu Technique]].')

EITR_ROWS = [
    ['Power Attack, Deadly Aim, Combat Expertise', 'Removed. Risky Strike and Defensive Stance are free options for anyone with BAB +1.',
     'You gain a feat. Furious Focus, Cornugon Smash, Hurtful, Dreadful Carnage, Death or Glory and Staggering Blow still name Power Attack: '
     'agree that Risky Strike counts. ASK YOUR GM.', 'App. I, II'],
    ['Weapon Focus, Weapon Specialization, Improved Critical', 'Apply to a fighter weapon group, not one weapon.', 'One feat covers the katana '
     'and the nodachi. Weapon Training\'s free Weapon Focus and Weapon Specialization cover the group too.', 'Table 1-1'],
    ['Weapon Finesse', 'Removed. Anyone may use Dex to hit with light and agile weapons.', 'A katana is neither, so Samurai\'s Finesse still '
     'matters: agree that it still lets you use Dex with every weapon it lists. Slashing Grace names the removed feat. ASK YOUR GM.', 'pg. 35'],
    ['Improved Unarmed Strike', 'Replaced by Unarmed Combatant (Dex 13).', 'The Master Striker takes Unarmed Combatant at 1st, so start with '
     'Dex 13.', 'App. I'],
    ['Improved maneuver feats', 'Merged into Deft Maneuvers (Dex 13) and Powerful Maneuvers (Str 13).', 'Utility Slash and Forceful Slash never '
     'provoke, so you still don\'t need them. The Ronin\'s free Improved Dirty Trick becomes Deft Maneuvers if your GM agrees. ASK YOUR GM.', 'App. I'],
    ['Point-Blank Shot', 'Now needs Precise Shot, which has no prerequisite.', 'Helps the Yumi Sniper, which has Precise Shot free, and the '
     'Gunblade Duelist, who swaps the order of the two feats.', 'Table 1-1'],
    ['Mobility', 'Removed; Dodge includes it. Spring Attack needs Dex 13, Dodge and BAB +4.', 'Little change: Spring Attack can\'t carry an iaijutsu '
     'strike.', 'App. I, II'],
    ['Savage Charge (new)', 'Vital Strike on a charge or a Spring Attack. Str 15, Spring Attack, Vital Strike and BAB +8.', 'A charge '
     'option for the Skirmisher with Dex 13, without a technique on it.', 'Table 2-2'],
]
