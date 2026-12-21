"""Occultist tome: Build Paths. Each path is half a page to a page: the idea, how it plays, how to build it, levels, items, weak points, EitR.

Every array costs 25 points before racial modifiers (checked by guidegen/checks.py). Archetype features were read from each archetype's
text in builder-ref; prestige class levels and requirements from each class's table and text. Focus powers and class features are
written in lower case on level lines, so the spell-level and feat checks never mistake them for a spell or feat of the same name
(shield ally, combat trick). Focus power minimum levels are from the implement school texts."""

LEVELS_NOTE = ('Spell level N arrives at occultist level 1, 4, 7, 10, 13 and 16 for N = 1 to 6. Schools come at 1st (two), 2nd, 6th, 10th, '
               '14th and 18th; focus powers at 1st (both base powers and one more), 3rd and every odd level, plus each new school\'s base power. '
               'Feats at odd levels.')

GISH = 'Str 18 (16 + 2), Dex 12, Con 14, Int 16, Wis 10, Cha 8.'
CASTER_ELF = 'Str 8, Dex 16 (14 + 2), Con 12 (14 – 2), Int 20 (18 + 2), Wis 10, Cha 10.'
CASTER_HUMAN = 'Str 8, Dex 14, Con 14, Int 20 (18 + 2), Wis 10, Cha 10.'


def build_paths(g, ask):
    c = g.chapter('Build Paths', 'Fourteen ways to play an occultist, and how to build each one', key='build-paths')
    c.p('Each path gives the race, ability scores, archetype, schools, traits, feats, focus powers and spells known, then a level table from 1st '
        'to 20th. Use it with the rated chapters: every linked name goes to its rating. Paths assume 25-point buy and official rules; scores include '
        'racial modifiers. ' + LEVELS_NOTE + ' Level tables name the spells known worth taking; fill the rest from [[ch:spells]]. Every path puts '
        'its ability increases into Intelligence unless it says otherwise. The teal EitR line says what changes if your table uses The Elephant '
        'in the Room.', 'small')
    c.auto('path_index')

    # 1 ---------------------------------------------------------------------------------------------
    c.path(name='The Relic Blade', rating=5, tags=['gish', 'melee', 'default'],
           pitch='The default occultist: a greatsword in medium armor, with your own transmutation belt giving +2 to +8 Strength all day, '
                 'legacy weapon turning a cheap blade into a flaming or keen one, and quickness hasting you on demand. Abjuration keeps you '
                 'alive and conjuration heals between fights.',
           online='1st (+2 Str and legacy weapon); strong at 5th (quickness), 6th (+4 Str) and 7th ([[Haste]], mind over gravity); +6 Str at 12th.',
           round='Before the fight: legacy weapon and [[Enlarge Person]]. Round 1: quickness on yourself (or the party fighter). Then full attacks '
                 'with Power Attack; mind barrier as a swift action when you are focused. After the fight: flesh mend.',
           build=[('Race', '[[Human]]: a bonus feat, and 1/6 of a focus power as favored class.'),
                  ('Scores', GISH),
                  ('Archetype', 'None.'),
                  ('Schools', 'Transmutation and abjuration at 1st; conjuration at 2nd; divination at 6th; illusion at 10th; enchantment at 14th; '
                              'evocation at 18th.'),
                  ('Traits', '[[Reactionary]], [[Armor Expert]].'),
                  ('Feats', '[[Toughness]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Extend Resonant Power]] '
                            '(transmutation, for the party fighter), [[Vital Strike]], [[Improved Critical]] (greatsword), [[Critical Focus]], '
                            '[[Extra Focus Power]], [[Extra Mental Focus]], [[Improved Vital Strike]].'),
                  ('Focus powers', '[[Legacy Weapon]], [[Mind Barrier]], [[Size Alteration]], [[Energy Shield]], [[Quickness]], [[Mind Over Gravity]], '
                                   '[[Flesh Mend]], [[Danger Sight]], [[Side Step]], [[Unraveling]], [[Globe of Negation]].'),
                  ('Spells known', '[[Enlarge Person]], [[Shield]], [[Glitterdust]], [[Mirror Image]], [[Haste]], [[Dispel Magic]], '
                                   '[[Dimension Door]], [[Freedom of Movement]], [[Displacement]], [[Teleport]], [[Disintegrate]], [[Heal]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); transmutation and abjuration; legacy weapon, mind barrier, size alteration; Enlarge Person, Shield'),
                   (2, 'conjuration: servitor; magic item skill'), (3, 'Power Attack; energy shield'),
                   (4, 'shift focus; Glitterdust, Resist Energy, Spider Climb'), (5, 'Furious Focus; quickness'), (6, 'divination: sudden insight; physical enhancement +4'),
                   (7, 'Extend Resonant Power; mind over gravity; Haste, Dispel Magic'), (8, 'magic circles; BAB +6'), (9, 'Vital Strike; flesh mend'),
                   (10, 'illusion: minor figment; Dimension Door, Freedom of Movement'), (11, 'Improved Critical (greatsword); danger sight'),
                   (12, 'binding circles; physical enhancement +6'), (13, 'Extra Focus Power: side step; unraveling; Teleport'),
                   (14, 'enchantment: cloud mind'), (15, 'Critical Focus; inspired assault'), (16, 'fast circles; Disintegrate, Heal'),
                   (17, 'Extra Mental Focus; globe of negation'), (18, 'evocation: energy ray; physical enhancement +8'),
                   (19, 'Improved Vital Strike; philosopher\'s touch'), (20, 'implement mastery (transmutation)')],
           items=[('[[Headband of Vast Intelligence]]', 'focus and DCs'), ('Mithral breastplate', 'medium armor, low check penalty'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Refocusing Rod]]', 'save a focus point')],
           weak=['A d8 in melee: keep mind barrier and [[Shield]] ready.', 'Legacy weapon and quickness both cost a standard action: buff before '
                 'the door opens.', 'Fear stops your spells, not your powers.'],
           eitr='Power Attack becomes Risky Strike (free): take Weapon Focus (heavy blades) at 3rd. Furious Focus: ASK YOUR GM.',
           classes=[['Occultist', 20]])

    # 2 ---------------------------------------------------------------------------------------------
    c.path(name='The Servitor Summoner', rating=5, tags=['summoner', 'caster'],
           pitch='Summon monster as a 1-point spell-like ability, over and over: a fresh servitor every fight from 1st level, Augment Summoning '
                 'on each one, and shadow beasts on top from 9th. Abjuration shields you while your creatures fight; transmutation hastes them.',
           online='1st (servitor); strong at 4th (summon monster II) and 9th (shadow beast); servitor reaches summon monster VII at 19th.',
           round='Round 1: servitor (1 point). Round 2: a second power or spell ([[Glitterdust]], quickness on the fighter); extend the servitor '
                 'with a free action and 1 point when it matters. Keep the casting focus implement topped up for round-per-level conjurations.',
           build=[('Race', '[[Elf]]: Dex and Int, and +1/2 point of mental focus as favored class.'),
                  ('Scores', CASTER_ELF),
                  ('Archetype', 'None.'),
                  ('Schools', 'Conjuration and abjuration at 1st; transmutation at 2nd; illusion at 6th; evocation at 10th; enchantment at 14th; '
                              'necromancy at 18th.'),
                  ('Traits', '[[Reactionary]], [[Gifted Adept]] ([[Mage Armor]]).'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Augment Summoning]], [[Extra Focus Power]], [[Extra Mental Focus]], '
                            '[[Improved Initiative]], [[Superior Summoning]], [[Quicken Spell]], [[Greater Spell Focus]] (conjuration), '
                            '[[Toughness]], [[Combat Casting]].'),
                  ('Focus powers', '[[Servitor]], [[Mind Barrier]], [[Planar Ward]], [[Flesh Mend]], [[Quickness]], [[Side Step]], '
                                   '[[Shadow Beast]], [[Unraveling]], [[Globe of Negation]], [[Energy Shield]].'),
                  ('Spells known', '[[Mage Armor]], [[Shield]], [[Enlarge Person]], [[Glitterdust]], [[Resist Energy]], [[Haste]], '
                                   '[[Dispel Magic]], [[Displacement]], [[Dimension Door]], [[Freedom of Movement]], [[Teleport]], '
                                   '[[Overland Flight]], [[Heal]], [[Disintegrate]].')],
           levels=[(1, 'Spell Focus (conjuration); conjuration and abjuration; servitor, mind barrier, planar ward; Mage Armor, Shield'),
                   (2, 'transmutation: legacy weapon; Enlarge Person'), (3, 'Augment Summoning; flesh mend'),
                   (4, 'servitor as summon monster II; Glitterdust, Resist Energy'), (5, 'Extra Focus Power: quickness; size alteration'),
                   (6, 'illusion: minor figment; Mirror Image'), (7, 'Extra Mental Focus; side step; servitor III; Haste, Dispel Magic'),
                   (8, 'magic circles, outside contact'), (9, 'Improved Initiative; shadow beast'),
                   (10, 'evocation: energy ray; servitor IV; Dimension Door, Freedom of Movement'), (11, 'Superior Summoning; unraveling'),
                   (12, 'binding circles'), (13, 'Quicken Spell; globe of negation; servitor V; Teleport, Overland Flight'),
                   (14, 'enchantment: cloud mind'), (15, 'Greater Spell Focus (conjuration); energy shield'), (16, 'servitor VI; Heal, Disintegrate'),
                   (17, 'Toughness; psychic fog'), (18, 'necromancy: mind fear'), (19, 'Combat Casting; mind over gravity; servitor VII'),
                   (20, 'implement mastery (conjuration)')],
           items=[('[[Headband of Vast Intelligence]]', 'more focus'), ('[[Runestone of Power]]', 'one more spell'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Handy Haversack]]', 'wands')],
           weak=['One servitor at a time, lasting 1 minute: extend it with focus in long fights.', 'Low hit points: stay behind your summons.',
                 'Whether Augment Summoning and Superior Summoning apply to servitor is a table call (an official FAQ says Augment Summoning works '
                 'on summon monster spell-like abilities).'],
           ask=[ask['summon']], classes=[['Occultist', 20]])

    # 3 ---------------------------------------------------------------------------------------------
    c.path(name='The Evoker', rating=4, tags=['blaster', 'ranged'],
           pitch='Energy rays from 1st, a 2-point fireball from 5th that grows to 12d6, and the evocation list from [[Burning Hands]] to [[Chain '
                 'Lightning]]. Intense focus adds damage to every creature hit, shape mastery keeps your allies out of the blast, and energy is '
                 'chosen each time, so resistances never stop you.',
           online='1st (energy ray); strong at 5th (energy blast) and 7th ([[Fireball]]); wall of power at 9th.',
           round='Round 1: energy blast on the biggest group (2 points), or energy ray at a single foe. Mind barrier or energy shield as a swift '
                 'action. Spells for the fights where a wall wins: [[Wall of Fire]], [[Wall of Force]].',
           build=[('Race', '[[Elf]]: Dex and Int, +1/2 point of mental focus as favored class.'),
                  ('Scores', CASTER_ELF),
                  ('Archetype', 'None.'),
                  ('Schools', 'Evocation and abjuration at 1st; transmutation at 2nd; conjuration at 6th; illusion at 10th; divination at 14th; '
                              'enchantment at 18th.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Extra Mental Focus]], [[Weapon Focus]] (ray), [[Extra Focus Power]], '
                            '[[Spell Focus]] (evocation), [[Quicken Spell]], [[Greater Spell Focus]] (evocation), [[Spell Penetration]], '
                            '[[Selective Spell]].'),
                  ('Focus powers', '[[Energy Ray]], [[Mind Barrier]], [[Shape Mastery]], [[Energy Shield]], [[Energy Blast]], [[Energy Ward]], '
                                   '[[Wall of Power]], [[Unraveling]], [[Side Step]], [[Quickness]], [[Globe of Negation]].'),
                  ('Spells known', '[[Burning Hands]], [[Shield]], [[Flaming Sphere]], [[Resist Energy]], [[Fireball]], [[Fly]], '
                                   '[[Wall of Fire]], [[Dimension Door]], [[Wall of Force]], [[Teleport]], [[Chain Lightning]], [[Disintegrate]].')],
           levels=[(1, 'Point-Blank Shot; evocation and abjuration; energy ray, mind barrier, shape mastery; Burning Hands, Shield'),
                   (2, 'transmutation: legacy weapon; Expeditious Retreat'), (3, 'Precise Shot; energy shield'),
                   (4, 'Flaming Sphere, Resist Energy, Levitate'), (5, 'Extra Mental Focus; energy blast'),
                   (6, 'conjuration: servitor; Mage Armor'), (7, 'Weapon Focus (ray); energy ward; Fireball, Fly'), (8, 'magic circles'),
                   (9, 'Extra Focus Power: quickness; wall of power'), (10, 'illusion: minor figment; Wall of Fire, Dimension Door'),
                   (11, 'Spell Focus (evocation); unraveling'), (12, 'binding circles'), (13, 'Quicken Spell; side step; Wall of Force, Teleport'),
                   (14, 'divination: sudden insight'), (15, 'Greater Spell Focus (evocation); flesh mend'), (16, 'Chain Lightning, Disintegrate'),
                   (17, 'Spell Penetration; globe of negation'), (18, 'enchantment: cloud mind'), (19, 'Selective Spell; mind over gravity'),
                   (20, 'implement mastery (evocation): energy blast at +4 DC and 14d6')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and focus'), ('[[Rod of Metamagic, Quicken|Quicken rod]]', 'a spell and a blast'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves (if your abjuration implement is lent)')],
           weak=['Energy blast provokes: cast it from range, or take a 5-foot step first.', 'Spell Focus and metamagic don\'t touch focus powers; '
                 'Point-Blank Shot only helps rays within 30 ft.'],
           eitr='Precise Shot comes first (no prerequisite), then Point-Blank Shot. Weapon Focus covers rays as you agree with your GM.',
           classes=[['Occultist', 20]])

    # 4 ---------------------------------------------------------------------------------------------
    c.path(name='The Battle Host', rating=4, tags=['tank', 'melee', 'archetype'],
           pitch='Full plate, a heavy shield and a longsword, with four bonus combat feats, a spiritual ally from 5th and +4 Str on demand from '
                 '6th. One bonded suit of armor is the implement for every school. The sturdiest occultist and a real front-liner.',
           online='1st (heavy armor and mind barrier); strong at 4th (bonus feat), 5th (spirit warrior, quickness) and 6th (heroic splendor).',
           round='Swift: heroic splendor (+4 Str) when the fight matters. Standard: quickness, then full attacks behind your shield. Immediate: '
                 'mind barrier against the big hit; Bodyguard and In Harm\'s Way to protect the caster.',
           build=[('Race', '[[Human]]: a bonus feat, and 1/6 of a focus power as favored class.'),
                  ('Scores', 'Str 17 (15 + 2), Dex 10, Con 16, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Battle Host]]: all armor and tower shields, a bonded implement for every school (one at 1st, then 2nd, 10th, '
                                '14th and 18th), bonus combat feats at 4th, 8th, 12th and 16th, spirit warrior and heroic splendor.'),
                  ('Schools', 'Abjuration at 1st; transmutation at 2nd; conjuration at 10th; divination at 14th; evocation at 18th.'),
                  ('Traits', '[[Armor Expert]], [[Reactionary]].'),
                  ('Feats', '[[Toughness]], [[Improved Initiative]], [[Shield Focus]], [[Power Attack]] (bonus), [[Combat Reflexes]], '
                            '[[Weapon Focus]] (longsword), [[Bodyguard]] (bonus), [[Step Up]], [[In Harm\'s Way]], [[Improved Critical]] '
                            '(longsword) (bonus), [[Vital Strike]], [[Extra Focus Power]], [[Critical Focus]] (bonus), [[Extra Mental Focus]], '
                            '[[Improved Vital Strike]].'),
                  ('Focus powers', '[[Mind Barrier]], [[Aegis]], [[Legacy Weapon]], [[Energy Shield]], [[Quickness]], [[Mind Over Gravity]], '
                                   '[[Planar Ward]], [[Unraveling]], [[Size Alteration]], [[Flesh Mend]], [[Globe of Negation]].'),
                  ('Spells known', '[[Shield]] is useless with a real shield: take [[Abjuring Step]], then [[Enlarge Person]], [[Resist Energy]], '
                                   '[[Haste]], [[Dispel Magic]], [[Freedom of Movement]], [[Stoneskin]], [[Spell Resistance]], [[Antimagic Field]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); abjuration (bonded full plate); mind barrier, aegis; Abjuring Step'),
                   (2, 'transmutation: legacy weapon; Enlarge Person'), (3, 'Shield Focus; energy shield'),
                   (4, 'Power Attack (bonus); Resist Energy, Spider Climb'), (5, 'Combat Reflexes; quickness; spirit warrior'),
                   (6, 'heroic splendor'), (7, 'Weapon Focus (longsword); mind over gravity; Haste, Dispel Magic'), (8, 'Bodyguard (bonus)'),
                   (9, 'Step Up; planar ward'), (10, 'conjuration: servitor; Freedom of Movement, Dimension Door'),
                   (11, 'In Harm\'s Way; unraveling'), (12, 'Improved Critical (longsword) (bonus)'), (13, 'Vital Strike; size alteration; Spell Resistance'),
                   (14, 'divination: sudden insight'), (15, 'Extra Focus Power: flesh mend; danger sight'), (16, 'Critical Focus (bonus); Antimagic Field'),
                   (17, 'Extra Mental Focus; globe of negation'), (18, 'evocation: energy ray'), (19, 'Improved Vital Strike; sudden speed'),
                   (20, 'implement mastery (abjuration)')],
           items=[('Full plate', 'your bonded implement; enchant it'), ('Heavy shield', 'Shield Focus'),
                  ('[[Headband of Vast Intelligence]]', 'focus'), ('[[Ring of Protection]]', 'AC')],
           weak=['Only five schools, so fewer spells known and focus powers than a normal occultist.', 'All focus sits in one item: if it is taken, '
                 'you lose everything until you get it back.', 'No shift focus, magic circles or outside contact.'],
           eitr='Power Attack becomes Risky Strike: take Cleave or Weapon Focus (heavy blades) with the 4th-level bonus feat. Shield Focus also gives +4 '
                'AC against ranged attacks.',
           classes=[['Occultist', 20]])

    # 5 ---------------------------------------------------------------------------------------------
    c.path(name='The Silksworn', rating=5, tags=['caster', 'arcane', 'archetype'],
           pitch='Four schools at 1st and nine by 18th, as an arcane caster who wears fine clothes in each school\'s slot. That is four to nine '
                 'spells of every level, more spells a day, a bigger focus pool (Int + Cha) and implement mastery on two schools. You give up '
                 'armor and martial weapons for the deepest spell list an occultist can have.',
           online='1st (four schools, four spells known); strong at 7th (three 3rd-level spells known); +1 spell a day of each level at 8th.',
           round='Round 1: binding pattern, [[Haste]] or [[Glitterdust]], depending on the foe. Round 2+: control or summon; servitor and mind '
                 'slumber cost 1 point each. Stay out of reach: no armor, so [[Mage Armor]] and [[Mirror Image]].',
           build=[('Race', '[[Human]]: a bonus feat, and 1/6 of a focus power as favored class.'),
                  ('Scores', 'Str 8, Dex 14, Con 12, Int 18 (16 + 2), Wis 10, Cha 16.'),
                  ('Archetype', '[[Silksworn]]: arcane spells with verbal and somatic components, four schools at 1st, nine at 18th, focus = '
                                'level + Int + Cha, garments as implements, cantrips. Loses armor, shields, martial weapons and the circles.'),
                  ('Schools', 'Conjuration, transmutation, enchantment and illusion at 1st; evocation at 2nd; abjuration at 6th; divination at 10th; '
                              'necromancy at 14th; transmutation again at 18th.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Haste]]).'),
                  ('Feats', '[[Spell Focus]] (enchantment), [[Improved Initiative]], [[Extra Mental Focus]], [[Greater Spell Focus]] (enchantment), '
                            '[[Extra Focus Power]], [[Spell Penetration]], [[Quicken Spell]], [[Persistent Spell]], [[Greater Spell Penetration]], '
                            '[[Extend Spell]], [[Toughness]].'),
                  ('Focus powers', '[[Servitor]], [[Legacy Weapon]], [[Cloud Mind]], [[Minor Figment]], [[Color Beam]], [[Mind Slumber]], '
                                   '[[Quickness]], [[Binding Pattern]], [[Shadow Beast]], [[Flesh Mend]], [[Side Step]], [[Unseen]].'),
                  ('Spells known', '[[Mage Armor]], [[Enlarge Person]], [[Sleep]], [[Vanish]], [[Glitterdust]], [[Mirror Image]], [[Haste]], '
                                   '[[Hold Person]], [[Displacement]], [[Fireball]], [[Confusion]], [[Dimension Door]], [[Dominate Person]], '
                                   '[[Teleport]], [[Wall of Force]], [[Disintegrate]], [[Heal]], [[Chain Lightning]].')],
           levels=[(1, 'Spell Focus (enchantment), Improved Initiative (human); four schools; servitor, legacy weapon, cloud mind, minor figment, color beam; Mage Armor, Enlarge Person, Sleep, Vanish'),
                   (2, 'evocation: energy ray; Burning Hands'), (3, 'Extra Mental Focus; mind slumber'),
                   (4, 'Glitterdust, Mirror Image, Spider Climb, Flaming Sphere'), (5, 'Greater Spell Focus (enchantment); quickness'),
                   (6, 'abjuration: mind barrier; Shield, Resist Energy'), (7, 'Extra Focus Power: unseen; binding pattern; Haste, Hold Person, Displacement, Fireball'),
                   (8, '+1 spell a day of each level; silksworn eloquence'), (9, 'Spell Penetration; shadow beast'),
                   (10, 'divination: sudden insight; Confusion, Dimension Door, Freedom of Movement'), (11, 'Quicken Spell; flesh mend'),
                   (12, '+1 spell a day; silksworn deception'), (13, 'Persistent Spell; side step; Dominate Person, Teleport, Wall of Force'),
                   (14, 'necromancy: mind fear'), (15, 'Greater Spell Penetration; mind over gravity'),
                   (16, '+1 spell a day; silksworn arcana (+2 DC); Disintegrate, Heal, Chain Lightning'), (17, 'Extend Spell; energy blast'),
                   (18, 'transmutation again: more transmutation spells'), (19, 'Toughness; globe of negation'),
                   (20, 'implement mastery on two schools (enchantment and conjuration)')],
           items=[('Magic garments in every slot', 'silksworn arcana and eloquence'), ('[[Headband of Vast Intelligence]]', 'DCs and focus'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Displacement (Minor)|Minor cloak of displacement]]', 'a shoulders implement')],
           weak=['No armor, simple weapons only, and arcane spell failure if you put armor on.', 'Every implement is a worn slot: losing a garment '
                 'cuts you off from a school. Carry spares.', 'Verbal components: silence stops you, unlike other occultists.'],
           ask=[ask['regional']], classes=[['Occultist', 20]])

    # 6 ---------------------------------------------------------------------------------------------
    c.path(name='The Mind Binder', rating=4, tags=['controller', 'enchanter'],
           pitch='Paralysis, sleep and confusion for 1 point each: mental discord shuts down casters from 1st, mind slumber drops a brute from 3rd, '
                 'binding pattern is hold monster on demand from 7th. Illusion adds invisibility, [[Mirror Image]] and shadow summons for the '
                 'foes your enchantments can\'t touch.',
           online='1st (cloud mind and mental discord); strong at 3rd (mind slumber) and 7th (binding pattern, [[Hold Person]]).',
           round='Round 1: binding pattern or mind slumber on the biggest threat, mental discord on the caster. Round 2: a second target, or '
                 'shadow beast when the foes are mindless. Unseen on the rogue.',
           build=[('Race', '[[Elf]]: Dex and Int, +1/2 point of mental focus as favored class.'),
                  ('Scores', CASTER_ELF),
                  ('Archetype', 'None.'),
                  ('Schools', 'Enchantment and illusion at 1st; abjuration at 2nd; transmutation at 6th; conjuration at 10th; divination at 14th; '
                              'necromancy at 18th.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Hold Person]]).'),
                  ('Feats', '[[Extra Mental Focus]], [[Spell Focus]] (enchantment), [[Greater Spell Focus]] (enchantment), [[Extra Focus Power]], '
                            '[[Improved Initiative]], [[Persistent Spell]], [[Spell Penetration]], [[Quicken Spell]], [[Toughness]], '
                            '[[Greater Spell Penetration]].'),
                  ('Focus powers', '[[Cloud Mind]], [[Minor Figment]], [[Mental Discord]], [[Mind Slumber]], [[Unseen]], [[Binding Pattern]], '
                                   '[[Shadow Beast]], [[Energy Shield]], [[Quickness]], [[Color Beam]], [[Unraveling]], [[Globe of Negation]].'),
                  ('Spells known', '[[Sleep]], [[Silent Image]], [[Shield]], [[Inflict Pain]], [[Mirror Image]], [[Hold Person]], '
                                   '[[Displacement]], [[Haste]], [[Confusion]], [[Invisibility, Greater|greater invisibility]], [[Dominate Person]], '
                                   '[[Mislead]], [[Cloak of Dreams]], [[Project Image]].')],
           levels=[(1, 'Extra Mental Focus; enchantment and illusion; cloud mind, minor figment, mental discord; Sleep, Silent Image'),
                   (2, 'abjuration: mind barrier; Shield'), (3, 'Spell Focus (enchantment); mind slumber'),
                   (4, 'Inflict Pain, Mirror Image, Resist Energy'), (5, 'Greater Spell Focus (enchantment); unseen'),
                   (6, 'transmutation: legacy weapon; Enlarge Person, Spider Climb'), (7, 'Extra Focus Power: energy shield; binding pattern; Hold Person, Displacement, Haste'),
                   (8, 'magic circles, outside contact'), (9, 'Improved Initiative; shadow beast'),
                   (10, 'conjuration: servitor; Confusion, Invisibility, Greater, Dimension Door'), (11, 'Persistent Spell; quickness'),
                   (12, 'binding circles'), (13, 'Spell Penetration; color beam; Dominate Person, Mislead'), (14, 'divination: sudden insight'),
                   (15, 'Quicken Spell; unraveling'), (16, 'fast circles; Cloak of Dreams, Project Image'), (17, 'Toughness; globe of negation'),
                   (18, 'necromancy: mind fear'), (19, 'Greater Spell Penetration; obey'), (20, 'implement mastery (enchantment): binding pattern at +4 DC')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs'), ('[[Rod of Metamagic, Persistent|Lesser persistent rod]]', 'save twice'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Cloak of Resistance]]', 'saves (abjuration comes at 2nd)')],
           weak=['Mind-affecting: useless against undead, constructs, oozes and vermin. Shadow beast, [[Haste]] and [[Glitterdust]] are your answers.',
                 'Spell Focus raises your spells\' DCs, not your focus powers\'. Int raises both.'],
           classes=[['Occultist', 20]])

    # 7 ---------------------------------------------------------------------------------------------
    c.path(name='The Necroccultist', rating=4, tags=['necromancer', 'caster', 'archetype'],
           pitch='A death-speaker who adds one wizard necromancy spell to his list every level ([[Ray of Enfeeblement]], [[Vampiric Touch]], '
                 '[[Enervation]], [[Circle of Death]]), raises undead with [[Animate Dead]], summons a ghostly horde that ignores DR, and drains '
                 'life with a ray from 8th. Conjuration and transmutation round him out.',
           online='1st (mind fear and necromantic servant); strong at 5th (ghostly horde), 7th ([[Animate Dead]]) and 8th (life drain).',
           round='Round 1: ghostly horde on the enemy line (1 point), or pain wave from 7th. Round 2: extend the horde (swift, 1 point) and cast a '
                 'wizard necromancy spell. Your necromantic servant and undead hold the line.',
           build=[('Race', '[[Human]]: a bonus feat, and 1/6 of a focus power as favored class.'),
                  ('Scores', CASTER_HUMAN),
                  ('Archetype', '[[Necroccultist]]: only necromancy at 1st, one wizard necromancy spell added every level, deadspeaker, ghostly horde, '
                                'life drain, +2 DC on necromancy at 14th in place of a school, implement mastery on necromancy.'),
                  ('Schools', 'Necromancy at 1st; conjuration at 2nd; transmutation at 6th; abjuration at 10th; +2 DC at 14th; divination at 18th.'),
                  ('Traits', '[[Reactionary]], [[Magical Lineage]] ([[Animate Dead]]).'),
                  ('Feats', '[[Spell Focus]] (necromancy), [[Improved Initiative]], [[Extra Focus Power]], [[Extra Mental Focus]], '
                            '[[Undead Master]], [[Greater Spell Focus]] (necromancy), [[Toughness]], [[Quicken Spell]], [[Spell Penetration]], '
                            '[[Greater Spell Penetration]], [[Combat Casting]].'),
                  ('Focus powers', '[[Mind Fear]], [[Necromantic Servant]], [[Servitor]], [[Spirit Shroud]], [[Flesh Mend]], [[Pain Wave]], '
                                   '[[Psychic Curse]], [[Quickness]], [[Side Step]], [[Energy Shield]], [[Unraveling]], [[Globe of Negation]].'),
                  ('Spells known', 'Occultist list: [[False Life]], [[Animate Dead]], [[Fear]], [[Death Ward]], [[Harm]]; conjuration and '
                                   'transmutation one a level. Wizard necromancy, one a level: [[Ray of Enfeeblement]], command undead, '
                                   '[[Vampiric Touch]], [[Enervation]], [[Waves of Fatigue]], [[Circle of Death]], [[Create Undead]].')],
           levels=[(1, 'Spell Focus (necromancy), Improved Initiative (human); necromancy; mind fear, necromantic servant; Cause Fear, wizard: ray of enfeeblement'),
                   (2, 'conjuration: servitor; deadspeaker; Mage Armor'), (3, 'Extra Focus Power: spirit shroud; flesh mend'),
                   (4, 'False Life, Glitterdust; wizard: command undead'), (5, 'Extra Mental Focus; ghostly horde; psychic curse'),
                   (6, 'transmutation: legacy weapon; Enlarge Person'), (7, 'Undead Master; pain wave; Animate Dead, Haste; wizard: vampiric touch'),
                   (8, 'life drain'), (9, 'Greater Spell Focus (necromancy); quickness'),
                   (10, 'abjuration: mind barrier; Fear, Dimension Door; wizard: enervation; ghostly horde twice a day'), (11, 'Toughness; side step'),
                   (12, 'more life drain'), (13, 'Quicken Spell; energy shield; Suffocation, Teleport; wizard: waves of fatigue'),
                   (14, '+2 DC on necromancy spells and powers'), (15, 'Spell Penetration; unraveling'),
                   (16, 'Harm, Heal; wizard: circle of death, create undead'), (17, 'Greater Spell Penetration; globe of negation'),
                   (18, 'divination: sudden insight'), (19, 'Combat Casting; danger sight'), (20, 'implement mastery (necromancy)')],
           items=[('[[Headband of Vast Intelligence]]', 'DCs and focus'), ('Onyx for [[Animate Dead]]', '25 gp per HD'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Runestone of Power]]', 'one more spell')],
           weak=['Ghostly horde can\'t hurt nonliving creatures: energy ray is not yours, so keep [[Glitterdust]] and [[Haste]] for undead foes.',
                 'Only one school at 1st and no 14th-level school: fewer powers to choose from.', 'Raising undead is evil at many tables.'],
           ask=[ask['evil']], classes=[['Occultist', 20]])

    # 8 ---------------------------------------------------------------------------------------------
    c.path(name='The Quartermaster', rating=4, tags=['support', 'ranged'],
           pitch='The party\'s armory. Extend Resonant Power shares your transmutation belt with the fighter, legacy weapon enchants his sword, '
                 'size alteration enlarges him, quickness hastes him, and you shoot a longbow from the back. Your implements make everyone '
                 'better, not just you.',
           online='1st (legacy weapon on an ally and size alteration); strong at 5th (quickness) and 7th (Extend Resonant Power, [[Haste]]).',
           round='Before the fight: legacy weapon on the fighter\'s blade, size alteration on the fighter. Round 1: quickness on whoever full-attacks '
                 'best. Round 2+: longbow, or [[Dispel Magic]] on a foe\'s buffs.',
           build=[('Race', '[[Human]]: a bonus feat, 1/6 of a focus power as favored class.'),
                  ('Scores', 'Str 10, Dex 16, Con 14, Int 18 (16 + 2), Wis 10, Cha 10.'),
                  ('Archetype', 'None.'),
                  ('Schools', 'Transmutation and abjuration at 1st; divination at 2nd; illusion at 6th; enchantment at 10th; conjuration at 14th; '
                              'evocation at 18th.'),
                  ('Traits', '[[Reactionary]], [[Pragmatic Activator]].'),
                  ('Feats', '[[Point-Blank Shot]], [[Precise Shot]], [[Extra Mental Focus]], [[Rapid Shot]], [[Extend Resonant Power]] '
                            '(transmutation), [[Deadly Aim]], [[Extra Focus Power]], [[Weapon Focus]] (longbow), [[Improved Critical]] '
                            '(longbow), [[Quicken Spell]], [[Toughness]].'),
                  ('Focus powers', '[[Legacy Weapon]], [[Mind Barrier]], [[Size Alteration]], [[Energy Shield]], [[Quickness]], [[Danger Sight]], '
                                   '[[Philosopher\'s Touch]], [[Unseen]], [[Inspired Assault]], [[Telekinetic Mastery]], [[Unraveling]].'),
                  ('Spells known', '[[Enlarge Person]], [[Shield]], [[Heightened Awareness]], [[Mirror Image]], [[Haste]], [[Dispel Magic]], '
                                   '[[Freedom of Movement]], [[Invisibility, Greater|greater invisibility]], [[Overland Flight]], '
                                   '[[Transformation]].')],
           levels=[(1, 'Point-Blank Shot, Precise Shot (human); transmutation and abjuration; legacy weapon, mind barrier, size alteration; Enlarge Person, Shield'),
                   (2, 'divination: sudden insight; Heightened Awareness'), (3, 'Extra Mental Focus; energy shield'),
                   (4, 'Spider Climb, Resist Energy, See Invisibility'), (5, 'Rapid Shot; quickness'),
                   (6, 'illusion: minor figment; Mirror Image; physical enhancement +4 (lend the belt)'),
                   (7, 'Extend Resonant Power (transmutation); danger sight; Haste, Dispel Magic'), (8, 'magic circles'),
                   (9, 'Deadly Aim; philosopher\'s touch'), (10, 'enchantment: cloud mind; Freedom of Movement, Invisibility, Greater'),
                   (11, 'Extra Focus Power: inspired assault; unseen'), (12, 'physical enhancement +6 for you and the fighter'),
                   (13, 'Weapon Focus (longbow); mind over gravity; Overland Flight'), (14, 'conjuration: servitor'),
                   (15, 'Improved Critical (longbow); telekinetic mastery'), (16, 'Transformation, Heal'), (17, 'Quicken Spell; unraveling'),
                   (18, 'evocation: energy ray; physical enhancement +8'), (19, 'Toughness; globe of negation'),
                   (20, 'implement mastery (transmutation)')],
           items=[('Composite longbow', 'legacy weapon makes it magic'), ('[[Headband of Vast Intelligence]]', 'focus'),
                  ('Mithral chain shirt', 'light armor for a Dex build'), ('[[Handy Haversack]]', 'wands for the party')],
           weak=['Your own damage is modest: you win by making the fighter win.', 'Extend Resonant Power halves the bonus you get from the points '
                 'invested: invest more in the shared implement.'],
           eitr='Precise Shot comes first, then Point-Blank Shot: same picks at 1st. Deadly Aim is removed (Risky Strike covers it): take Weapon Focus '
                '(bows) at 9th.', classes=[['Occultist', 20]])

    # 9 ---------------------------------------------------------------------------------------------
    c.path(name='The Unseen Blade', rating=3, tags=['gish', 'finesse', 'skirmisher'],
           pitch='A rapier duelist who turns invisible with a point of focus, hides behind distortion\'s miss chance, and sidesteps across the '
                 'battlefield. Illusion and transmutation make a slippery Dex fighter; a scout and skirmisher more than a damage dealer.',
           online='1st (legacy weapon and color beam); strong at 3rd (unseen), 5th (quickness) and 13th (side step).',
           round='Before the fight: unseen on yourself, legacy weapon. Round 1: move in invisible and attack (the foe loses its Dex bonus); spend '
                 '1 point to stay invisible after the attack. Color beam the archer.',
           build=[('Race', '[[Elf]]: Dex and Int, +1/2 point of mental focus as favored class.'),
                  ('Scores', 'Str 10, Dex 18 (16 + 2), Con 12 (14 – 2), Int 18 (16 + 2), Wis 10, Cha 10.'),
                  ('Archetype', 'None.'),
                  ('Schools', 'Illusion and transmutation at 1st; abjuration at 2nd; conjuration at 6th; divination at 10th; enchantment at 14th; '
                              'evocation at 18th.'),
                  ('Traits', '[[Reactionary]], [[Deft Dodger]].'),
                  ('Feats', '[[Weapon Finesse]], [[Weapon Focus]] (rapier), [[Fencing Grace]], [[Dodge]], [[Mobility]], [[Improved Critical]] '
                            '(rapier), [[Extra Focus Power]], [[Critical Focus]], [[Extra Mental Focus]], [[Spring Attack]].'),
                  ('Focus powers', '[[Legacy Weapon]], [[Minor Figment]], [[Color Beam]], [[Unseen]], [[Quickness]], [[Mind Over Gravity]], '
                                   '[[Shadow Beast]], [[Sudden Speed]], [[Side Step]], [[Flesh Mend]], [[Philosopher\'s Touch]].'),
                  ('Spells known', '[[Vanish]], [[Expeditious Retreat]], [[Shield]], [[Mirror Image]], [[Blur]], [[Displacement]], [[Haste]], '
                                   '[[Invisibility, Greater|greater invisibility]], [[Mislead]], [[Project Image]].')],
           levels=[(1, 'Weapon Finesse; illusion and transmutation; legacy weapon, minor figment, color beam; Vanish, Expeditious Retreat'),
                   (2, 'abjuration: mind barrier; Shield'), (3, 'Weapon Focus (rapier); unseen'), (4, 'Mirror Image, Spider Climb, Resist Energy'),
                   (5, 'Fencing Grace; quickness'), (6, 'conjuration: servitor; Mage Armor; physical enhancement +4 (Dex)'),
                   (7, 'Dodge; mind over gravity; Displacement, Haste'), (8, 'magic circles; BAB +6'), (9, 'Mobility; shadow beast'),
                   (10, 'divination: sudden insight; Invisibility, Greater, Dimension Door'), (11, 'Improved Critical (rapier); sudden speed'),
                   (12, 'physical enhancement +6'), (13, 'Extra Focus Power: danger sight; side step; Mislead, Overland Flight'),
                   (14, 'enchantment: cloud mind'), (15, 'Critical Focus; flesh mend'), (16, 'Project Image, Disintegrate'),
                   (17, 'Extra Mental Focus; philosopher\'s touch'), (18, 'evocation: energy ray; physical enhancement +8'),
                   (19, 'Spring Attack; telekinetic mastery'), (20, 'implement mastery (illusion)')],
           items=[('Rapier', 'legacy weapon keen'), ('Mithral chain shirt', 'light armor, high Dex'), ('[[Headband of Vast Intelligence]]', 'focus'),
                  ('[[Ring of Protection]]', 'AC')],
           weak=['One attack a round until 8th, and no sneak attack: invisibility helps you hit, not deal damage.', 'Light armor and a d8: stay '
                 'invisible or displaced.'],
           eitr='Weapon Finesse is removed (finesse weapons use Dex): take Dodge at 1st. Fencing Grace names Weapon Finesse: ASK YOUR GM. Dodge '
                'includes Mobility, which frees a feat at 9th.', classes=[['Occultist', 20]])

    # 10 --------------------------------------------------------------------------------------------
    c.path(name='The Sha\'ir', rating=3, tags=['caster', 'elemental', 'archetype'],
           pitch='Three living jin instead of implements, each tied to a school and an elemental school. Every wizard spell of 6th level or lower '
                 'of a jin\'s element joins your list, and your jin grow into Medium, Large, Huge, greater and elder elementals for a point or '
                 'two of focus. A fire-and-air evoker with an elemental bodyguard.',
           online='1st (fire jin, energy ray); strong at 4th (Small elemental), 7th (a permanent Small elemental) and 10th (a Large elemental for 2 points).',
           round='Round 1: augment a jin into the biggest elemental you can afford (1 full round of concentration). Round 2+: energy blast, '
                 '[[Fireball]] or a fire spell from the wizard list while the elemental fights.',
           build=[('Race', '[[Elf]]: Dex and Int, +1/2 point of mental focus as favored class.'),
                  ('Scores', CASTER_ELF),
                  ('Archetype', '[[Sha\'ir]]: jin at 1st (evocation and fire), 6th (transmutation and air) and 14th (conjuration and earth); '
                                'augment jin from 4th, manifest jin at 7th, jin spy at 8th.'),
                  ('Schools', 'Evocation (fire jin) at 1st; transmutation (air jin) at 6th; conjuration (earth jin) at 14th.'),
                  ('Traits', '[[Reactionary]], [[Focused Mind]].'),
                  ('Feats', '[[Extra Mental Focus]], [[Improved Initiative]], [[Extra Focus Power]], [[Point-Blank Shot]], [[Precise Shot]], '
                            '[[Spell Focus]] (evocation), [[Quicken Spell]], [[Toughness]], [[Greater Spell Focus]] (evocation), [[Combat Casting]].'),
                  ('Focus powers', '[[Energy Ray]], [[Shape Mastery]], [[Light Matrix]], [[Energy Blast]], [[Legacy Weapon]], [[Quickness]], '
                                   '[[Wall of Power]], [[Mind Over Gravity]], [[Energy Ward]], [[Servitor]], [[Flesh Mend]], [[Side Step]].'),
                  ('Spells known', 'Evocation: [[Burning Hands]], [[Flaming Sphere]], [[Fireball]], [[Wall of Fire]], [[Cone of Cold]], '
                                   '[[Chain Lightning]]. Transmutation from 6th: [[Haste]], [[Fly]], [[Overland Flight]], [[Disintegrate]]. Plus '
                                   'one fire, air and earth wizard spell a level, from lists your GM supplies.')],
           levels=[(1, 'Extra Mental Focus; fire jin (evocation); energy ray, shape mastery; Burning Hands'), (2, 'augment jin: better saves and hit points'),
                   (3, 'Improved Initiative; light matrix'), (4, 'augment jin: Small elemental for 1 point; Flaming Sphere'),
                   (5, 'Extra Focus Power: energy blast; radiance'), (6, 'air jin (transmutation): legacy weapon; Enlarge Person, Levitate'),
                   (7, 'Point-Blank Shot; quickness; manifest jin; Fireball, Haste'), (8, 'jin spy; Medium elemental for 2 points'),
                   (9, 'Precise Shot; wall of power'), (10, 'Large elemental for 2 points; Wall of Fire'), (11, 'Spell Focus (evocation); mind over gravity'),
                   (12, 'Huge elemental for 2 points'), (13, 'Quicken Spell; energy ward; Cone of Cold, Overland Flight'),
                   (14, 'earth jin (conjuration): servitor; greater elemental for 2 points'), (15, 'Toughness; flesh mend'),
                   (16, 'elder elemental for 3 points; Chain Lightning, Disintegrate'), (17, 'Greater Spell Focus (evocation); side step'),
                   (18, 'more focus'), (19, 'Combat Casting; telekinetic mastery'), (20, 'implement mastery (evocation, through the fire jin)')],
           items=[('[[Headband of Vast Intelligence]]', 'focus for elementals'), ('[[Ring of Protection]]', 'AC'),
                  ('[[Cloak of Resistance]]', 'saves (no abjuration)'), ('[[Runestone of Power]]', 'one more spell')],
           weak=['Only three schools: fewer focus powers to choose from and no abjuration defences.', 'A jin must be within 30 ft. to cast through '
                 'it; a slain jin cuts you off from both its schools until tomorrow.', 'The elemental school lists are not in the reference files.'],
           ask=[ask['shair']], classes=[['Occultist', 20]])

    # 11 --------------------------------------------------------------------------------------------
    c.path(name='The Planar Harmonizer', rating=4, tags=['summoner', 'caster', 'archetype'],
           pitch='The conjurer: one wizard conjuration spell added to your list every level (summon monster, [[Web]], [[Stinking Cloud]], '
                 '[[Black Tentacles]], [[Acid Fog]]), [[Plane Shift]] as a 5th-level spell, servitor on top, and +2 DC on conjuration at 14th. '
                 'Tuning forks are your implements.',
           online='1st (servitor and grease); strong at 7th ([[Stinking Cloud]]) and 10th ([[Black Tentacles]]).',
           round='Round 1: servitor or a wizard summon monster spell. Round 2: [[Web]] or [[Black Tentacles]] to pin the foes your summons fight. '
                 'Flesh mend between fights.',
           build=[('Race', '[[Human]]: a bonus feat, 1/6 of a focus power as favored class.'),
                  ('Scores', CASTER_HUMAN),
                  ('Archetype', '[[Planar Harmonizer]]: only conjuration at 1st, one wizard conjuration spell a level, plane shift, planar scholar, '
                                'harmonic shield, outside messenger at 5th, +2 DC at 14th; loses the 5th- and 7th-level focus powers.'),
                  ('Schools', 'Conjuration at 1st; transmutation at 2nd; abjuration at 6th; evocation at 10th; +2 DC at 14th; divination at 18th.'),
                  ('Traits', '[[Reactionary]], [[Gifted Adept]] ([[Mage Armor]]).'),
                  ('Feats', '[[Spell Focus]] (conjuration), [[Improved Initiative]], [[Augment Summoning]], [[Extra Mental Focus]], '
                            '[[Superior Summoning]], [[Extra Focus Power]], [[Greater Spell Focus]] (conjuration), [[Quicken Spell]], '
                            '[[Spell Penetration]], [[Toughness]], [[Combat Casting]].'),
                  ('Focus powers', '[[Servitor]], [[Mind Steed]], [[Legacy Weapon]], [[Flesh Mend]], [[Mind Barrier]], [[Side Step]], [[Quickness]], '
                                   '[[Energy Shield]], [[Psychic Fog]], [[Unraveling]], [[Globe of Negation]].'),
                  ('Spells known', 'Occultist conjuration: [[Mage Armor]], [[Glitterdust]], [[Dimension Door]], [[Teleport]], [[Heal]]. Wizard '
                                   'conjuration, one a level: [[Grease]], [[Web]], [[Stinking Cloud]], [[Black Tentacles]], [[Cloudkill]], '
                                   '[[Acid Fog]] and the summon monster spells. Transmutation: [[Enlarge Person]], [[Haste]], [[Fly]].')],
           levels=[(1, 'Spell Focus (conjuration), Improved Initiative (human); conjuration (tuning fork); servitor, mind steed; Mage Armor, wizard: grease'),
                   (2, 'transmutation: legacy weapon; planar scholar; Enlarge Person; wizard: summon monster I'), (3, 'Augment Summoning; flesh mend'),
                   (4, 'harmonic shield; Glitterdust; wizard: web'), (5, 'Extra Mental Focus; outside messenger; wizard: plane shift is on your list (castable from 13th)'),
                   (6, 'abjuration: mind barrier; Shield'), (7, 'Superior Summoning; planar adaptation for focus; Haste; wizard: stinking cloud'),
                   (8, 'wizard: summon monster III'), (9, 'Extra Focus Power: energy shield; side step'),
                   (10, 'evocation: energy ray; Dimension Door; wizard: black tentacles'), (11, 'Greater Spell Focus (conjuration); quickness'),
                   (12, 'wizard: summon monster IV'), (13, 'Quicken Spell; psychic fog; Teleport; wizard: cloudkill'),
                   (14, '+2 DC on conjuration'), (15, 'Spell Penetration; unraveling'), (16, 'Heal; wizard: acid fog'),
                   (17, 'Toughness; globe of negation'), (18, 'divination: sudden insight'), (19, 'Combat Casting; danger sight'),
                   (20, 'implement mastery (conjuration)')],
           items=[('Common tuning forks', 'your implements; carry spares'), ('[[Headband of Vast Intelligence]]', 'DCs and focus'),
                  ('[[Ring of Protection]]', 'AC'), ('[[Runestone of Power]]', 'one more spell')],
           weak=['Two fewer focus powers (5th and 7th) and one fewer school.', 'Only one school at 1st.'],
           ask=[ask['summon']], classes=[['Occultist', 20]])

    # 12 --------------------------------------------------------------------------------------------
    c.path(name='The Tome Eater', rating=3, tags=['caster', 'utility', 'archetype'],
           pitch='One bonded book is the implement for all your schools, so nothing can be lent or lost but the tome. Eat scrolls to refill '
                 'focus, counter enemy scrolls, and turn their spells back from 12th; a +1 caster level or DC boost on your best spell each day. '
                 'A scholar-caster who never runs dry.',
           online='1st (two schools in one book); strong at 4th (devour a scroll for focus) and 8th (devour as a standard action).',
           round='Round 1: quickness or servitor. Round 2+: spells boosted by the tome. After a long fight: devour a cheap scroll for focus equal '
                 'to its spell level.',
           build=[('Race', '[[Half-Elf]]: a flexible +2 and Skill Focus.'),
                  ('Scores', CASTER_HUMAN),
                  ('Archetype', '[[Tome Eater]]: a bonded tome as the implement of every school (two at 1st, then 2nd, 10th, 14th and 18th), '
                                'devour books and scrolls, word sense. Loses the 6th-level school, shift focus and the circles.'),
                  ('Schools', 'Conjuration and transmutation at 1st; abjuration at 2nd; evocation at 10th; illusion at 14th; divination at 18th.'),
                  ('Traits', '[[Reactionary]], [[Pragmatic Activator]].'),
                  ('Feats', '[[Scribe Scroll]], [[Magical Aptitude]], [[Extra Mental Focus]], [[Craft Wondrous Item]], [[Extra Focus Power]], '
                            '[[Quicken Spell]], [[Improved Initiative]], [[Spell Focus]] (conjuration), [[Toughness]], [[Greater Spell Focus]] '
                            '(conjuration).'),
                  ('Focus powers', '[[Servitor]], [[Legacy Weapon]], [[Size Alteration]], [[Mind Barrier]], [[Flesh Mend]], [[Quickness]], '
                                   '[[Side Step]], [[Energy Shield]], [[Unraveling]], [[Mind Over Gravity]], [[Energy Blast]], [[Globe of Negation]].'),
                  ('Spells known', '[[Mage Armor]], [[Enlarge Person]], [[Shield]], [[Glitterdust]], [[Haste]], [[Dispel Magic]], '
                                   '[[Dimension Door]], [[Teleport]], [[Overland Flight]], [[Heal]], [[Disintegrate]].')],
           levels=[(1, 'Scribe Scroll; conjuration and transmutation (bonded tome); servitor, legacy weapon, size alteration; Mage Armor, Enlarge Person'),
                   (2, 'abjuration: mind barrier; Shield'), (3, 'Magical Aptitude; flesh mend'),
                   (4, 'devour a scroll for focus; Glitterdust, Spider Climb, Resist Energy'), (5, 'Extra Mental Focus; quickness; word sense'),
                   (6, 'counter scroll spells; tome boost twice a day'), (7, 'Craft Wondrous Item; side step; Haste, Dispel Magic, Phantom Steed'),
                   (8, 'devour as a standard action'), (9, 'Extra Focus Power: energy shield; unraveling'),
                   (10, 'evocation: energy ray; Dimension Door, Freedom of Movement'), (11, 'Quicken Spell; mind over gravity; tome boost three times'),
                   (12, 'devour as a move action; turn scroll spells back'), (13, 'Improved Initiative; energy blast; Teleport, Overland Flight'),
                   (14, 'illusion: minor figment'), (15, 'Spell Focus (conjuration); globe of negation'), (16, 'Heal, Disintegrate'),
                   (17, 'Toughness; unseen'), (18, 'divination: sudden insight'), (19, 'Greater Spell Focus (conjuration); danger sight'),
                   (20, 'implement mastery (conjuration)')],
           items=[('Your bonded tome', 'protect it'), ('Cheap 1st- and 2nd-level scrolls', 'focus snacks'),
                  ('[[Headband of Vast Intelligence]]', 'focus'), ('[[Ring of Protection]]', 'AC')],
           weak=['One fewer school than a normal occultist.', 'Lose the tome and you lose every school until you bind a new one (24 hours).'],
           classes=[['Occultist', 20]])

    # 13 --------------------------------------------------------------------------------------------
    c.path(name='The Esoteric Knight', rating=4, tags=['gish', 'melee', 'prestige'],
           pitch='Seven occultist levels for transmutation and abjuration, then ten levels of Esoteric Knight for full BAB, five bonus combat feats '
                 'and psychic esoterica, then three more occultist levels. You end with BAB +17 and a greatsword build of feats, still casting '
                 'spells up to 5th level, with quickness and legacy weapon from your schools.',
           online='7th (entry: [[Haste]] and quickness); strong at 8th and 10th (bonus feats) and 12th (Weapon Specialization).',
           round='As the relic blade: legacy weapon before the fight, quickness in round 1, then full attacks. Eldritch weapon and battle mind '
                 'spend your low spell slots.',
           build=[('Race', '[[Human]]: a bonus feat, 1/6 of a focus power as favored class.'),
                  ('Scores', GISH),
                  ('Archetype', 'None.'),
                  ('Class', 'Occultist 7 / Esoteric Knight 10 / Occultist 3. At 20th you cast as a 15th-level occultist (spells up to 5th level), '
                            'with focus powers, schools and resonant caps of a 10th-level occultist, and BAB +17.'),
                  ('Schools', 'Transmutation and abjuration at 1st; conjuration at 2nd; divination at 6th; illusion at occultist 10th (character 20th).'),
                  ('Traits', '[[Reactionary]], [[Armor Expert]].'),
                  ('Feats', '[[Toughness]], [[Improved Initiative]], [[Power Attack]], [[Furious Focus]], [[Weapon Focus]] (greatsword), '
                            '[[Extend Resonant Power]], [[Cleave]], [[Great Cleave]], [[Improved Vital Strike]], [[Extra Focus Power]], '
                            '[[Bleeding Critical]]; martial esoterica: [[Vital Strike]], [[Improved Critical]], [[Weapon Specialization]], '
                            '[[Critical Focus]], [[Greater Weapon Focus]].'),
                  ('Focus powers', '[[Legacy Weapon]], [[Mind Barrier]], [[Size Alteration]], [[Energy Shield]], [[Quickness]], [[Mind Over Gravity]], '
                                   '[[Flesh Mend]].'),
                  ('Spells known', '[[Enlarge Person]], [[Shield]], [[Glitterdust]], [[Mirror Image]], [[Haste]], [[Dispel Magic]], '
                                   '[[Freedom of Movement]], [[Dimension Door]], [[Teleport]].')],
           levels=[(1, 'Toughness, Improved Initiative (human); transmutation and abjuration; legacy weapon, mind barrier, size alteration; Enlarge Person, Shield'),
                   (2, 'conjuration: servitor'), (3, 'Power Attack; energy shield'), (4, 'shift focus; Glitterdust, Resist Energy'),
                   (5, 'Furious Focus; quickness'), (6, 'divination: sudden insight; physical enhancement +4'),
                   (7, 'Weapon Focus (greatsword); mind over gravity; Haste, Dispel Magic; BAB +5'),
                   (8, 'Esoteric Knight 1: Vital Strike (bonus)'), (9, 'Extend Resonant Power; EK 2: eldritch armor'),
                   (10, 'EK 3: Improved Critical (greatsword) (bonus)'), (11, 'Cleave; EK 4: eldritch weapon'),
                   (12, 'EK 5: Weapon Specialization (greatsword) (bonus)'), (13, 'Great Cleave; EK 6: battle mind'),
                   (14, 'EK 7: Critical Focus (bonus)'), (15, 'Improved Vital Strike; EK 8: confounding projection'),
                   (16, 'EK 9: Greater Weapon Focus (greatsword) (bonus)'), (17, 'Extra Focus Power: flesh mend; EK 10: a fifth esoterica'),
                   (18, 'occultist 8: magic circles'), (19, 'Bleeding Critical; occultist 9: danger sight'),
                   (20, 'occultist 10: illusion; casts as a 15th-level occultist')],
           items=[('Greatsword', 'legacy weapon target'), ('Mithral breastplate', 'eldritch armor adds Int'),
                  ('[[Headband of Vast Intelligence]]', 'eldritch armor and focus'), ('[[Ring of Protection]]', 'AC')],
           weak=['Focus powers, schools and resonant caps freeze for ten levels: physical enhancement stays at +4 until character 20th.',
                 'No 6th-level spells and no implement mastery.', 'The reference text for psychic esoterica is cut off after eldritch weapon: the '
                 'fifth pick is unverified, so read the full list with your GM.'],
           eitr='Power Attack becomes Risky Strike and Weapon Focus covers heavy blades. Furious Focus: ASK YOUR GM.',
           multiclass='Occultist 7 / Esoteric Knight 10 / Occultist 3',
           sequence=[['Occultist', 7], ['Esoteric Knight', 10], ['Occultist', 3]],
           classes=[['Occultist', 10], ['Esoteric Knight', 10]])

    # 14 --------------------------------------------------------------------------------------------
    c.path(name='The Panoply Warrior', rating=3, tags=['gish', 'tank', 'archetype'],
           pitch='A panoply savant of the Trappings of the Warrior: a longsword and a heavy shield that hold your abjuration and transmutation '
                 'focus, martial skill raising your attack bonus toward your level, extra focus for the panoply every four levels, and counterstrike '
                 'and warrior\'s resilience to punish and survive.',
           online='2nd (the panoply: martial skill and combat trick); strong at 4th (+1 panoply focus) and 7th (counterstrike).',
           round='Before the fight: invest so martial skill is high; legacy weapon. Round 1: quickness. Then full attacks; counterstrike when you '
                 'are hit (immediate, 1 point), warrior\'s resilience when you would drop.',
           build=[('Race', '[[Human]]: a bonus feat, 1/6 of a focus power as favored class.'),
                  ('Scores', 'Str 17 (15 + 2), Dex 10, Con 16, Int 16, Wis 10, Cha 8.'),
                  ('Archetype', '[[Panoply Savant]] (Trappings of the Warrior): panoply focus +1 at 4th to +5 at 20th, implement specialist, '
                                'panoptic harmony (+2 caster level when you alternate the shield and weapon), panoptic call, combined powers.'),
                  ('Schools', 'Abjuration (shield) and transmutation (weapon) at 1st; Trappings of the Warrior at 2nd; conjuration at 6th; '
                              'divination at 10th; illusion at 14th; enchantment at 18th.'),
                  ('Traits', '[[Armor Expert]], [[Reactionary]].'),
                  ('Feats', '[[Toughness]], [[Combat Reflexes]], [[Power Attack]], [[Shield Focus]], [[Weapon Focus]] (longsword), '
                            '[[Step Up]], [[Improved Critical]] (longsword), [[Vital Strike]], [[Extra Focus Power]], [[Extra Mental Focus]], '
                            '[[Critical Focus]].'),
                  ('Focus powers', '[[Legacy Weapon]], [[Mind Barrier]], [[Aegis]], [[Combat Trick]], [[Energy Shield]], [[Quickness]], '
                                   '[[Counterstrike]], [[Warrior\'s Resilience]], [[Shield Ally]], [[Mind Over Gravity]], [[Unraveling]], '
                                   '[[Flesh Mend]].'),
                  ('Spells known', '[[Enlarge Person]], [[Abjuring Step]], [[Resist Energy]], [[Haste]], [[Dispel Magic]], '
                                   '[[Freedom of Movement]], [[Dimension Door]], [[Overland Flight]], [[Transformation]].')],
           levels=[(1, 'Toughness, Combat Reflexes (human); abjuration and transmutation; legacy weapon, mind barrier, aegis; Enlarge Person, Abjuring Step'),
                   (2, 'Trappings of the Warrior: martial skill, combat trick'), (3, 'Power Attack; energy shield'),
                   (4, 'panoply focus +1; Resist Energy, Spider Climb'), (5, 'Shield Focus; quickness'),
                   (6, 'conjuration: servitor; physical enhancement +4'), (7, 'Weapon Focus (longsword); counterstrike; Haste, Dispel Magic'),
                   (8, 'panoply focus +2; implement specialist; panoptic harmony'), (9, 'Step Up; warrior\'s resilience'),
                   (10, 'divination: sudden insight; Freedom of Movement, Dimension Door'), (11, 'Improved Critical (longsword); shield ally'),
                   (12, 'panoply focus +3; panoptic call'), (13, 'Vital Strike; mind over gravity; Overland Flight'),
                   (14, 'illusion: minor figment'), (15, 'Extra Focus Power: flesh mend; unraveling'),
                   (16, 'panoply focus +4; combined powers; Transformation'), (17, 'Extra Mental Focus; danger sight'),
                   (18, 'enchantment: cloud mind'), (19, 'Critical Focus; side step'), (20, 'panoply focus +5; implement mastery (transmutation)')],
           items=[('Longsword', 'the panoply weapon'), ('Heavy shield', 'the panoply shield'), ('Breastplate', 'medium armor'),
                  ('[[Headband of Vast Intelligence]]', 'focus')],
           weak=['Martial skill raises your attack bonus with the panoply weapon only, and not for feat prerequisites.', 'The general panoply rules '
                 'are not in the reference files.', 'Focus spent on powers is focus not in the panoply\'s weapon and shield.'],
           eitr='Power Attack becomes Risky Strike: take Weapon Focus (heavy blades) at 3rd. Shield Focus also gives +4 AC against ranged attacks.',
           ask=[ask['panoply']], classes=[['Occultist', 20]])
