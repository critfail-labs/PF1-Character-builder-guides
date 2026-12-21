"""Ranger tome: all 62 ranger archetypes, rated. Summaries were written from each archetype's text in builder-ref; the Replaces column is
read from builder-ref unless a row gives replaces= (where the stored list is garbled or empty)."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 62 ranger archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('The strong trades: [[Skirmisher]] (hunter\'s tricks for spells), [[Trapper]] (traps for spells), [[Beast Master]] (any druid '
             'companion, or several), [[Infiltrator]] (favored-enemy abilities for favored terrain), [[Horse Lord]] (a mount at full level from 12th), '
             '[[Shapeshifter]] (animal aspects for favored terrain) and [[Divine Tracker]] (warpriest blessings for hunter\'s bond). Many '
             'archetypes are regional and trade the ranger\'s ribbons for a theme.')
    c.p(f'Two archetypes combine only if they don\'t replace or change the same feature. Archetypes from regional books and Adventure Paths '
        f'are Ask Your GM #{ask["regional"]}. Archetypes that give up spells (Skirmisher, Trapper, Hidden Name 170 Archer) '
        f' also lose spell trigger and spell completion items unless the text says otherwise.', 'small')
    R = f'ask={ask["regional"]}'
    c.rated('archetype', f'''
5 | Skirmisher | Hunter\'s tricks in place of spells: one at 5th and every odd level after, 1/2 level + Wis uses a day, mostly free or swift actions that add a trip, a penalty or a reroll to your attacks. No spells, and its text bars spell trigger and spell completion items: wands and scrolls need Use Magic Device. See [[ch:traps-and-tricks]]. |
4 | Beast Master | Any druid companion, not just the ranger list, or several that split your effective druid level. +2 wild empathy and Handle Animal with them. New class skills; loses the 6th-level style feat and camouflage. |
4 | Trapper | Trapfinding and Disable Device on magic traps; ranger traps in place of spells (snare and one more at 5th, one more every odd level, 1/2 level + Wis a day), and launch trap at 10th. See [[ch:traps-and-tricks]]. |
4 | Infiltrator | Adaptation: abilities and feats copied from your favored enemy types (darkvision, natural armor, Lunge, racial traits) for 10 minutes a day per level. Costs only favored terrain (and camouflage and hide in plain sight work only while adapted). |
4 | Horse Lord | Must take mounted combat. A mount (camel or horse; pony, wolf, boar or dog if Small) at ranger level –3 with +2 Handle Animal and Ride; at full ranger level from 12th; shared hit points from 17th. |
4 | Shapeshifter | Must take natural weapon. Shifter\'s blessing at 3rd: a swift-action animal aspect for level + Wis rounds (bear +4 Str, cat, dragon +2 natural armor, eagle +10 Perception, jackal, otter and more). More forms and uses at 8th, 13th and 18th; two at once at 12th. |
4 | Divine Tracker | Your deity\'s favored weapon (or Improved Unarmed Strike), and two warpriest minor blessings at 4th (major blessings at 13th) at your ranger level. Loses wild empathy and hunter\'s bond. |
3 | Hooded Champion | Must take archery. Swashbuckler panache from bow criticals and kills, dead aim (a ranged touch attack for a point), +2 initiative while you have panache, and more deeds. Loses the 1st favored enemy, evasion and improved evasion. |
3 | Guide | Ranger\'s focus: +2 attack and damage against one foe at a time (rising every 5 levels, more uses every 3) in place of favored enemy. Terrain bond helps the party in your terrain; ranger\'s luck at 9th; inspired moment at 11th. Loses evasion, quarry and the companion. |
3 | Wild Hunter | Animal focus (as the hunter) for a minute a day per level in place of every favored enemy; shares it with your companion or allies from 7th. |
3 | Toxophilite | Must take archery or crossbow. Intercept arrow: ready a shot to knock an attack away from you or an ally (3rd), more often at 11th and 19th. +1 to hit small targets, full damage to objects. Loses quarry. |
3 | Stormwalker | Must take archery. Shock (later shocking burst) on your weapon as a standard action, 3 + Wis times a day. Flash step at 11th: a full-round 60-ft. teleport with one shot. Control weather at 16th. Loses quarry and improved evasion. |
3 | Flamewarden | Flaming (later flaming burst) on your weapon 3 + Wis times a day. Prepare druid spells with the fire descriptor. Breath of life once a day at 9th. Loses the companion, evasion and master hunter. |
3 | Spirit Ranger | Augury once a day in your favored terrain, and one ranger spell a day cast without preparing it, more from 8th. Divination at 12th. Loses hunter\'s bond and camouflage. |
3 | Battle Scout | Bond to companions only; advantageous terrain gives allies initiative and skill bonuses after you study an area; superior tactics at 15th. Loses later favored enemies. |
3 | Freebooter | Freebooter\'s bane: a move action for +1 attack and damage (rising every 5 levels) for you and allies against one target, in place of favored enemy. Freebooter\'s bond for teamwork. | {R}
3 | Urban Ranger | Favored communities instead of favored terrain, trapfinding at 3rd, push through crowds at 7th, Stealth as Disguise at 12th. Disable Device and Knowledge (local) as class skills. |
3 | Corpse Hunter | Undead as the only favored enemy (+2 every 5 levels, up to +10), extra undead-hunting spells, and disrupt control at 5th. For an undead campaign. |
3 | Drake Warden | A drake companion at ranger level –3 instead of an animal, with fewer drake powers and size increases. |
3 | Bow Nomad | Kasatha (or four or more arms). Wield two bows and fire both with Two-Weapon Fighting; trick shots and Agile Maneuvers. | {R}
3 | Hidden Name 170 Archer | Must take archery. Bullseye Shot at 1st, half your best favored enemy bonus on all ranged attacks at 4th, Weapon Focus (longsword) at 8th, Pinpoint Targeting at 11th. No spells. | replaces=track, wild empathy, spells, swift tracker, quarry, improved quarry (quarry comes at 19th instead); {R}
3 | Sable Company Marine | A hippogriff mount through Monstrous Mount as a style feat (at ranger level –1), and Monstrous Mount Mastery at 6th. In place of hunter\'s bond. | replaces=hunter\'s bond (if you take the hippogriff); {R}
3 | Wild Stalker | Uncanny dodge at 2nd, rage at ranger level –3 from 4th, rage powers at 5th and every 5 levels, and rage powers or skill bonuses in place of later style feats. Loses favored enemy, every style feat and the companion. | replaces=favored enemy, combat style feats, hunter\'s bond
2 | Warden | A favored terrain at 1st and more at 3rd and every 5 levels; take 10 or 20 on Survival in your terrains; terrain bond for allies; roll twice on movement skills there. Loses favored enemy, every style feat and the companion. | replaces=favored enemy, combat style feats, hunter\'s bond, master hunter
2 | Dragon Hunter | Dragons as the only favored enemy (+2 every 5 levels), Dragoncrafting at 5th, +4 Will against dragons\' mind-affecting effects at 10th. | replaces=track, later favored enemies; {R}
2 | Hidden Blight Wood Demonslayer | Outsider (evil) as the first favored enemy and every increase, plus half that bonus on some saves; demon lore at 3rd; fiendish quarry at 11th. | replaces=favored enemy, endurance; {R}
2 | Yokai Hunter | Favored yokai (+2 attack and damage against chosen types, no skill bonus) and yokai sense and resistance. | {R}
2 | Hidden Forest Rebels Irregular | Light armor only; one favored enemy (+2 every 5 levels); forest ghost: +1/2 level on Perception and Stealth. | replaces=armor proficiency, favored enemy, favored terrain (one terrain only), wild empathy; {R}
2 | Dusk Stalker | Shadow bond: Acrobatics and shadow tricks in dim light; see in darkness at 12th. Favored terrain is weaker off the Shadow Plane. |
2 | Elemental Envoy | Must take the elemental style. Favored terrain bonuses on all four elemental planes. | replaces=none (alters combat style and favored terrain)
2 | Planar Scout | Planar terrains and a planar bond at 4th instead of a companion. For a planar campaign. |
2 | Realm Wanderer | A fiendish companion and +1/2 level on Diplomacy and Bluff. | {R}
2 | Raven Master | A raven companion with Int 3 that speaks one of your languages, spying tricks, and social class skills. | {R}
2 | Witchguard | Bodyguard at 3rd and In Harm\'s Way at 7th, defend charge (dodge AC and concentration for an adjacent caster), and the first four spells of a witch patron added to your list. | replaces=none (alters class skills); {R}
2 | Poison Darter | Debilitating venom (Dex damage) 1/2 level + Wis times a day, poison use, and rogue talents in place of style feats. | {R}
2 | Galvanic Saboteur | Constructs as the first favored enemy, reprogram mindless constructs, lucky dodge, and technological traps. For a technology campaign. | {R}
2 | Dungeon Rover | Vermin affinity instead of wild empathy, +2 to spot underground hazards, more companion options (slug, centipede, goblin dog, scorpion, poisonous snakes), and full speed underground. |
2 | Deep Walker | Underground favored terrain that rises faster (+3 every 5 levels), rock hopper, and camouflage and hide in plain sight underground. |
2 | Wave Warden | Aquatic prowess bonus feats (Dodge, Mobility, net and trident feats, two-weapon feats) in place of style feats; water as favored terrain; watery summons at 8th. | replaces=track, combat style feats, favored terrain, woodland stride, swift tracker; {R}
2 | Tidal Hunter | Water breathing, scent, water as the only favored terrain, a swim speed at 7th, tidal surge at 16th. |
2 | Hidden Eye of Storms Diver | Extra water spells, holding your breath, aquatic favored terrain, a swim speed at 7th, scent underwater. | {R}
2 | Summit Sentinel | Toughness and a defensive stance (natural armor and CMD) in place of style feats; mountains as the only terrain; rockslide at 8th. |
2 | Wild Shadow | Unfettered step in any difficult terrain, harrying attack at 11th. Weaker in cities. |
2 | Wild Soul | Nemesis: +2 rising against arcane casters, alchemists and gunslingers; you refuse their magic and technology. |
2 | Toxic Herbalist | Healing poultices once a day (more later), poison tricks and grim harvest. Loses the companion and quarry. |
2 | Wilderness Medic | Heal and Profession (herbalism) bonuses, stabilize at will, bond to companions only. | {R}
2 | Fortune-Finder | Vanara. Climb and Swim bonuses, and adaptable study: a smaller bonus against any foe. Loses quarry and the companion. | {R}
2 | Lantern Lighter | Drow hunting: low-light vision, +4 against poison, one favored terrain whose bonus keeps rising. Loses later favored terrains, camouflage and hide in plain sight. | {R}
2 | Guildbreaker | Favored organization instead of a creature type, and city tracking. Social class skills. |
2 | Dandy | Favored nations (courtiers of one country) and rumor empathy. A court intrigue ranger. |
3 | Sentinel | Never flat-footed before you act (4th), and always acting in the surprise round (7th); spotting disguised foes and intruders. Loses the companion and the 6th-level style feat. |
2 | Falconer | A bird companion at 1st with half hit points, special tricks, and a swoop attack. Loses the 6th-level style feat. |
1 | Code Runner | Memorizing messages and resisting interrogation. Loses hunter\'s bond. |
1 | Transporter | Smuggling: harder to track and plotted routes. Bond to companions only. |
1 | Wilderness Explorer | Talk to remote peoples with simple concepts, and hazard sense. Loses hunter\'s bond and quarry. | replaces=wild empathy, hunter\'s bond, swift tracker, quarry, improved quarry
1 | Groom | Hiding the party\'s mounts, speak with horses, and finding services in town. |
1 | Hidden Underworld Sailor | Underground boating: uncanny dodge while swimming or aboard, blindsense near water. | {R}
1 | Cinderwalker | Volcanic terrain, fire resistance rising to immunity. Loses hunter\'s bond. | {R}
1 | Blightwarden | Blighted creatures as the first favored enemy. Very campaign-specific. | {R}
''', extra='replaces', sort=True)
