# Fighter tome v2.0 plan (working notes, not shipped)

No old fighter guide exists: content is new, from the reference files only. Community ratings: Marshmallow (colour:
Purple amazing, Blue pretty good, Green mediocre, Red worthless) and Nightbringer (N. Jolly colours: Pink best, Blue very
good, Green good, Orange examine, Red never). data/community-marshmallow.json (1010), data/community-nightbringer.json (85).
Other community fighter guides (Rogue Eidolon: core-only text, two-hands, bladestorm TWF, Hidden Dueling School, iron caster) are not rated.

Staged rules: classes/fighter-class.md, fighter-archetypes.md (67 archetypes), fighter-adv-weapon-training.md (23),
fighter-adv-armor-training.md (12), fighter-weapons.md (17 groups), prestige.md.

Facts (fighter-class.md): d10, full BAB, good Fort; 2 + Int skills; class skills Climb, Craft, Handle Animal, Intimidate,
K(dungeoneering), K(engineering), Profession, Ride, Survival, Swim. Bonus combat feat at 1st and every even level; retrain
one bonus feat at 4th, 8th, 12th ... (FAQ: only fighter bonus feats, not armor proficiencies). Bravery +1 at 2nd, +1 per 4.
Armor training 1 at 3rd (+1 per 4: 7, 11, 15; normal speed in medium, heavy from 7th). Weapon training at 5th, new group at
9, 13, 17 (+1 to all earlier). Armor mastery DR 5/- at 19th. Weapon mastery at 20th. Capstones: Old Dog New Tricks, Perfect
Body Flawless Mind, The Boss, Veteran of Endless War (+2 armor and weapon training), With This Sword, Won't Stay Dead.
Advanced Weapon Training feat: fighter 5, weapon training; once per 5 fighter levels. Advanced Armor Training feat: fighter
3; once per 3 fighter levels. The handbook rule that trades training steps for advanced options is NOT in the reference
files: ASK YOUR GM.
No Unchained fighter in builder-ref.

Package layout (copy druid/rogue): guide.py, front.py (how_to_use, glance, abilities, class_features), training.py (weapon
groups, advanced weapon training, advanced armor training), options.py (archetypes), feat_data.py + feats.py (styles, plans),
more.py (multiclass, prestige, gear), paths.py (12 Build Paths), back.py (FAQS, TRAPS, GAMBIT, EITR). No sample builds
unless written and checked (gear totals).
Gambit: EitR (R0001), 25-point buy (R0006), Unchained (R0004), spontaneous option n/a.
