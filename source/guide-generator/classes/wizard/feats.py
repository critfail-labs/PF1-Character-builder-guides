"""Wizard tome: feats by role and feat plans 1 to 20."""


def feats(g, ask):
    c = g.chapter('Feats', 'By role: metamagic, spellcasting, crafting, defence, rays, melee and summoning', key='feats')
    c.bottom('Every wizard wants [[Improved Initiative]], [[Craft Wondrous Item]], [[Quicken Spell]] and [[Persistent Spell]] or [[Extend Spell]]. '
             'Spell Focus in your main school comes next. The melee, ray and summoning feats below are for those Build Paths only.')
    c.rated('feat', '''
5 | Quicken Spell | Cast as a swift action: two spells a round. Quickened [[Glitterdust]] or [[Web]] alongside your standard action. | community=Professor Q 4/4
5 | Persistent Spell | Foes must save twice. The best way to make save-or-suck stick. +2 levels. |
4 | Extend Spell | Double duration for +1 level; cheaper still with a lesser metamagic rod. |
4 | Dazing Spell | Any damaging spell also dazes on a failed save. Brutal on blasts; +3 levels. |
3 | Selective Spell | Exclude a number of targets equal to your Int modifier from an instantaneous area spell such as [[Fireball]]. Lasting areas are not covered (official FAQ). Needs Spellcraft 10 ranks. | lvl=10
3 | Heighten Spell | Cast a spell at a higher level for a higher DC and to beat level-based defences. |
3 | Silent Spell | Cast while silenced, bound or hiding. The sniper wants it: a silent spell gives one less clue to where you are. |
3 | Still Spell | Cast while grappled or in armor without spell failure. The weapon gish's armor fix. |
3 | Empower Spell | +50% to variable numbers for +2 levels. |
3 | Toppling Spell | Force spells knock the target prone. Pairs with [[Magic Missile]]. |
3 | Intensified Spell | Raises a damage dice cap by 5 levels ([[Fireball]] past 10d6). +1 level. |
3 | Reach Spell | Touch spells at range, and ranges step up (close to medium, medium to long). The sniper's way to fire close-range rays from far away. |
3 | Elemental Spell | Change an energy spell's damage type (or half and half). Gets past resistances. | eitr=4:Costs no spell level under EitR: take it on every blaster.
2 | Maximize Spell | Maximum damage for +3 levels. Usually worse than Empower on a slot basis. |
2 | Rime Spell | Cold spells also entangle. |
2 | Sickening Spell | Damaging spells sicken. |
2 | Bouncing Spell | A single-target spell that fails can bounce to another foe. |
2 | Echoing Spell | Cast a spell twice from one slot. +3 levels. |
2 | Thanatopic Spell | Death and negative-level effects get through death ward and undead protections. For the necromancer. |
2 | Ectoplasmic Spell | Spells affect incorporeal and ethereal creatures fully. A haunted-campaign pick. |
2 | Disruptive Spell | Targets struggle to cast for a round after your spell hits. |
2 | Lingering Spell | Instantaneous area spells linger one more round. |
2 | Focused Spell | One target of a multi-target spell takes +2 on its save DC. |
2 | Fearsome Spell | Damaging spells also frighten (Intimidate check). |
1 | Enlarge Spell | Double range. Rarely needed; [[Reach Spell]] is the better range feat. |
1 | Widen Spell | Double area for +3 levels. |
''', title='Metamagic feats')
    c.rated('feat', '''
5 | Improved Initiative | +4 initiative: acting first is the controller's whole game. | community=Iluzry 5/5
4 | Spell Focus | +1 DC for one school. Pick your main control school; also a prerequisite for [[Augment Summoning]] and [[Spell Specialization]]. |
4 | Augment Summoning | +4 Str and Con on everything you summon. The summoner's core feat. |
3 | Greater Spell Focus | +1 more DC in the same school. |
3 | Spell Penetration | +2 on caster level checks against spell resistance. Your own conjuration (creation) spells skip SR anyway. |
3 | Hidden Frontier Tattoo | +1 caster level with one school you have Spell Focus in. |
3 | Spell Specialization | +2 caster level with one spell; can switch the spell as you level. The ray sniper's [[Scorching Ray]], the shapechanger's polymorph spell. | lvl=5
3 | Superior Summoning | Summon one extra creature when you summon more than one. | lvl=3
3 | Spell Perfection | Double the numeric bonus of one feat on one spell, and apply one metamagic to it for free. Needs Spellcraft 15 and three metamagic feats. | lvl=15
2 | Greater Spell Specialization | Spontaneously cast your specialized spell by losing a prepared spell of its level or higher. | lvl=9
2 | Combat Casting | +4 to cast defensively. The controller should not be in melee often; the shapechanger and weapon gish should take it. |
2 | Greater Spell Penetration | +2 more against SR. |
2 | Improved Familiar | A stronger familiar such as an imp or faerie dragon. | lvl=7
2 | Spell Mastery | Prepare chosen spells without your book. Insurance against a stolen spellbook. |
2 | Elemental Focus | +1 DC for one energy type. | eitr=2:Same feat under EitR, now in the Core tree.
2 | Greater Elemental Focus | +1 more DC for that energy type. |
2 | Undead Master | Control more undead with animate dead and command undead. The necromancer path's feat. | lvl=5
1 | Eschew Materials | Skip cheap components. A spell component pouch does the same. |
1 | Expanded Arcana | Adds spells known: for spontaneous casters, not wizards. |
1 | Magical Aptitude | +2 Spellcraft and Use Magic Device. A skill feat. |
''', title='Spellcasting feats')
    c.rated('feat', '''
5 | Craft Wondrous Item | Half price on headbands, belts, cloaks and pearls of power: the most valuable feat a wizard takes. | lvl=3
3 | Scribe Scroll | Free at 1st. Scrolls of rarely needed spells. |
3 | Craft Wand | Cheap wands of utility spells, usable by the whole party with UMD. | lvl=5
3 | Craft Rod | Metamagic rods at half price. | lvl=9
3 | Forge Ring | Rings of protection and invisibility at half price. | lvl=7
3 | Craft Magic Arms and Armor | Gear for your allies, and the weapon gish's and Spellslinger's own weapon. | lvl=5
2 | Craft Staff | Staves use your caster level and DCs. | lvl=11
2 | Craft Construct | Golems and clockwork servants. Expensive; the Clocksmith gets it free. | lvl=5
1 | Brew Potion | Potions are a weak use of a wizard's spells. | lvl=3
''', title='Item creation feats')
    c.rated('feat', '''
4 | Toughness | +3 hp, +1 per HD beyond 3. A real defence for the d6 wizard who must stand near melee. |
2 | Iron Will | +2 Will. |
2 | Great Fortitude | +2 Fortitude, your weakest save. |
2 | Lightning Reflexes | +2 Reflex. |
2 | Dodge | +1 dodge AC. Only for the melee paths. | eitr=2:Merged with Mobility into one feat under EitR.
2 | Skill Focus | +3 on one skill (+6 at 10 ranks). Stealth for the sniper, Spellcraft for the crafter. |
1 | Alertness | Your familiar already gives you this. |
''', title='Defence and general feats')
    c.rated('feat', '''
3 | Point-Blank Shot | +1 ray attack and damage within 30 ft. Rays count as weapons (official FAQ). Prerequisite for [[Precise Shot]]. | eitr=3:Under EitR it needs Precise Shot first.
3 | Precise Shot | No –4 for firing rays into melee. | lvl=3; eitr=4:No prerequisite under EitR: take it first.
3 | Weapon Focus | +1 on attack rolls with one weapon, or with rays (Weapon Focus (ray) is legal). The ray sniper and the weapon gish both want it. | lvl=2
1 | Improved Precise Shot | Ignores cover and concealment short of total, rays included, but needs BAB +11: a single-classed wizard never reaches it. An Eldritch Knight or fighter dip can. |
2 | Exotic Weapon Proficiency | Firearms for a non-Spellslinger who wants to try the sniper path. The Spellslinger gets it free. |
2 | Rapid Reload | Reload a firearm faster. For a Spellslinger who also shoots bullets. |
2 | Far Shot | Halves range-increment penalties for weapon shots. Rays have no range increments, so this helps only bullets. |
''', title='Ray and ranged feats (sniper paths)')
    c.rated('feat', f'''
3 | Power Attack | Trade attack for damage with natural attacks and two-handed weapons. Only for the shapechanger and weapon gish, and late. | eitr=X:Removed under EitR: everyone gets the free Risky Strike option at BAB +1.
3 | Arcane Strike | Swift action: +1 damage (more at higher caster levels) and your weapons count as magic. Works with natural attacks. |
3 | Improved Natural Attack | One natural attack deals damage as one size larger. Needs a natural weapon and BAB +4. | lvl=8; ask={ask["natural"]}
3 | Eldritch Claws | Your natural attacks count as magic and silver. Needs Str 15, natural weapons and BAB +6. | lvl=12; ask={ask["natural"]}
2 | Multiattack | Secondary natural attacks at –2 instead of –5. Needs three natural attacks. | ask={ask["natural"]}
2 | Martial Weapon Proficiency | One martial weapon. The weapon gish's first feat unless race or archetype covers it. | eitr=2:Removed under EitR: Weapon Proficiency picks a whole fighter weapon group.
2 | Arcane Armor Training | Swift action: –10% arcane spell failure in armor. Needs Light Armor Proficiency first. | lvl=3; eitr=2:Wizards still do not get Light Armor Proficiency free under EitR.
2 | Combat Reflexes | More attacks of opportunity with reach from large forms. |
2 | Lunge | +5 ft. reach for –2 AC. Shapechangers with reach make the most of it. | lvl=12
2 | Force Dash | Spend a [[Magic Missile]] to charge faster and without the usual penalty. Needs BAB +4. | lvl=8
1 | Weapon Finesse | Dex to attack with light weapons. A Dex gish at most. | eitr=X:Removed under EitR: finesse weapons always allow Dex to attack.
1 | Arcane Armor Mastery | Another –20% spell failure; needs Medium Armor Proficiency. Four feats for armor you could replace with [[Mage Armor]]. | lvl=7
''', title='Melee and polymorph feats (shapechanger and gish paths)')
    c.callout('ask', 'Natural weapons from spells (Ask your GM)',
              'Eldritch Claws, Improved Natural Attack and Multiattack need natural weapons. A polymorph spell grants them only while it lasts, and the reference files '
              'have no official FAQ on qualifying for feats with temporary forms. Many tables allow it for a character who spends most fights in a form; confirm first.')
    c.h('Feat plans, 1st to 20th level')
    c.p('Three general plans. Each Build Path in [[ch:build-paths]] has its own level table as well. Feats at odd levels; wizard bonus feats at 5th, 10th, 15th and 20th '
        '(marked "bonus"). A human or a 25 RP custom race adds one more feat at 1st.', 'small')
    plans = [
        ('1', 'Spell Focus (conjuration) · Improved Initiative (race) · Extend Spell (race) · Scribe Scroll (class)',
         'Improved Initiative · Scribe Scroll (class)', 'Spell Focus (evocation) · Scribe Scroll (class)'),
        ('3', 'Craft Wondrous Item', 'Craft Wondrous Item', 'Craft Wondrous Item'),
        ('5', 'Augment Summoning · Persistent Spell (bonus)', 'Spell Focus (conjuration) · Extend Spell (bonus)', 'Point-Blank Shot · Empower Spell (bonus)'),
        ('7', 'Greater Spell Focus (conjuration)', 'Persistent Spell', 'Precise Shot'),
        ('9', 'Quicken Spell', 'Quicken Spell', 'Intensified Spell'),
        ('10', 'Forge Ring (bonus)', 'Dazing Spell (bonus)', 'Quicken Spell (bonus)'),
        ('11', 'Spell Penetration', 'Spell Penetration', 'Selective Spell'),
        ('13', 'Greater Spell Penetration', 'Craft Rod', 'Dazing Spell'),
        ('15', 'Spell Perfection · Craft Rod (bonus)', 'Opposition Research (bonus)', 'Spell Perfection · Maximize Spell (bonus)'),
        ('17', 'Dazing Spell', 'Greater Spell Penetration', 'Spell Penetration'),
        ('19', 'Toughness', 'Toughness', 'Greater Spell Penetration'),
        ('20', 'Maximize Spell (bonus)', 'Heighten Spell (bonus)', 'Elemental Spell (bonus)'),
    ]
    c.plans(['Conjurer controller (sample build)', 'Diviner generalist', 'Evoker blaster'],
            [(l, [a, b, cc]) for l, a, b, cc in plans],
            note='Swap any bonus feat for an arcane discovery if your GM allows it (Ask your GM #3). Under EitR, the evoker takes Precise Shot before Point-Blank Shot and Elemental Spell costs no level.')
    g.feat_plans = {'page': None, 'columns': ['Conjurer controller (sample build)', 'Diviner generalist', 'Evoker blaster'],
                    'rows': [{'lvl': l, 'plans': [a, b, cc]} for l, a, b, cc in plans]}
