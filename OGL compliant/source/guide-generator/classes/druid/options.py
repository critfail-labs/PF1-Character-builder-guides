"""Druid tome: archetypes. Rows came from the Druid Complete Guide v1.1 and were checked against the archetype texts
(death druid, nature fang, halcyon druid, goliath druid, dinosaur druid, saurian shaman and others were corrected); the Replaces
column is read from builder-ref."""


def archetypes(g, ask):
    c = g.chapter('Archetypes', 'All 75 druid archetypes, rated, with what each one replaces', key='archetypes')
    c.bottom('[[Goliath Druid]] and [[Saurian Shaman]] are the strongest wild shape brawlers; [[Menhir Savant]] and [[Storm Druid]] are cheap '
             'upgrades for a caster; [[Dinosaur Druid]] is nearly free for a dinosaur rider. Many archetypes (the terrain druids, the animal '
             'shamans) trade the ribbon features plus a delayed wild shape for a theme. Read what an archetype replaces: losing wild shape or '
             'nature bond is a big price.')
    c.p(f'The Replaces column comes from the reference files. Two archetypes combine only if they don\'t replace or change the same feature. The '
        f'animal shamans gain wild shape at 6th, not 4th (official FAQ). Bonus-feat lists that name feats EitR removes are Ask Your GM #{ask["eitr"]}.',
        'small')
    E = f'ASK YOUR GM.; ask={ask["eitr"]}'
    c.rated('archetype', f'''
5 | Goliath Druid | Enlarge person on yourself, cast spontaneously from any prepared spell. Animal forms are dinosaurs and megafauna only; Large giant forms at 6th, giant form I at 12th and Huge giants at 14th. The strongest wild shape brawler. | replaces=replaces nature sense, resist nature’s lure, venom immunity, a thousand faces. Changes nature bond, wild empathy, wild shape
5 | Saurian Shaman | Saurian totem transformation from 2nd, standard-action reptile and dinosaur summons with temporary hp (5th), and wild shape at druid level +2 in reptile or dinosaur forms. | eitr=5:Its bonus-feat list names Power Attack and Improved Overrun, which EitR removes. {E}
4 | Menhir Savant | Spirit sense, ley-line place magic from 2nd (caster level and DC boosts), transport via plants (9th) and ethereal jaunt (13th). Costs only ribbon features. |
4 | Storm Druid | Spontaneous casting of domain spells; must take the Air or Weather domain or the Cloud, Storm or Wind subdomain (no companion). A second domain at 9th. |
4 | Dinosaur Druid | More dinosaur summons, a dinosaur companion, +2 Con in dinosaur forms. Other forms last only 1 minute per level. |
4 | Feyspeaker | Charisma casting with 6 + Int skills and social class skills, but half BAB and wild shape from 6th (2 levels late, never an elemental). Loses medium armor and spontaneous summons. | replaces=replaces nature sense, medium armor proficiency. Changes BAB, class skills, skill ranks, wild shape, spellcasting
4 | Halcyon Druid | A bonded mask, Diplomacy and Knowledge, spontaneous Good-domain spells and two wizard spells added every other level. Loses nature bond and wild shape. | replaces=replaces nature bond, nature sense, wild empathy, spontaneous casting, wild shape, resist nature’s lure, a thousand faces. Changes class skills
4 | Supernaturalist | Mind-affecting spells and animal spells work on plants, Psychic Sensitivity, and an animal spirit from 4th. Loses wild shape. |
3 | Nature Fang | Studied target, slayer talents and sneak attack in place of wild shape; keeps nature bond. A striker druid. |
3 | Pack Lord | Several companions that split your druid level between them. More bodies, more actions, more bookkeeping. |
3 | Death Druid | A spiritualist's phantom in place of nature bond and wild shape, extra necromancy spells, and immunity to negative energy at 9th. |
3 | Dragon Shaman | Dragon totem transformation, lizard summons and an energy bite at 8th. Wild shape works at druid level –4 except in lizard forms. |
3 | Reincarnated Druid | Automatic reincarnation when killed (5th) and protection from death effects. Wild shape at 6th, at druid level –2. |
3 | Treesinger | Elf or vine leshy. A plant companion or Plant domain; wild shape into plants only, at full druid level. |
3 | Wolf Shaman | Wolf totem transformation, standard-action canine summons, wild shape at druid level +2 in canine forms. | eitr=3:Its bonus-feat list names Improved Trip and Mobility, which EitR removes. {E}
3 | Bear Shaman | Bear totem transformation, standard-action bear summons, bonus feats from 9th. |
3 | Lion Shaman | Lion totem transformation, feline summons, wild shape at druid level +2 in feline forms. |
3 | Eagle Shaman | Eagle totem transformation, eagle and roc summons, wild shape at druid level +2 as an eagle or roc. |
3 | Serpent Shaman | Serpent totem transformation, snake summons and bonus feats. | eitr=3:Its bonus-feat list names Combat Expertise and Improved Feint, which EitR removes. {E}
3 | Ape Shaman | Ape totem transformation and primate summons. | eitr=3:Its bonus-feat list names Improved Bull Rush, which EitR removes. {E}
3 | Boar Shaman | Boar totem transformation, boar summons and bonus feats. | eitr=3:Its bonus-feat list names Improved Overrun, which EitR removes. {E}
3 | Bat Shaman | Bat totem transformation and bat summons. |
3 | Shark Shaman | Shark totem transformation, for an aquatic campaign. |
3 | Season Sage | Season's touch buffs and seasonal auras (6th) in place of wild shape; control weather at 12th. |
3 | Leshy Warden | A leaf leshy familiar, leshy summons and green empathy; fewer wild shapes a day. |
3 | Restorer | Converts prepared spells into cure spells instead of summons; reincarnate without components at 13th. A real healer druid. |
3 | World Walker | Favored terrain and a daily tree-stride teleport at 9th. A traveler. |
3 | Progenitor | Summons gain fast healing; fey forms with wild shape instead of elementals. |
3 | Kraken Caller | Worshipers of Hidden Pirate Queen only: aquatic wild shapes and water breathing. | replaces=replaces woodland stride, trackless step, resist nature’s lure, a thousand faces. Changes bonus languages, wild shape
3 | Rot Warden | Decay-themed spontaneous spells, vermin empathy and a summoned swarm at 3rd. |
3 | Urushiol | Poison secretions; venom immunity at 4th. A poisoner. |
3 | Wild Whisperer | Investigator inspiration and talents; wild shape limited to Small and Medium animals. |
3 | Swarm Monger | An urban familiar, Vermin Heart, and swarm shape at 12th. A swarm build. |
3 | Elemental Ally | Four elemental eidolons in place of nature bond and wild shape. A summoner-druid. |
3 | Feral Shifter | Hunter-style animal focus in place of nature bond; two aspects at 9th. |
3 | Fungal Pilgrim | Fungal summons or a fungal companion; plant immunities at 15th. |
3 | Defender of the True World | Anti-fey bonuses; your summons and companion gain morale bonuses against fey. |
2 | Aquatic Druid | Terrain druid for water: initiative and skill bonuses there; wild shape at 6th, at druid level –2. |
2 | Arctic Druid | Terrain druid for cold lands; sees in snowstorms (9th). |
2 | Cave Druid | Terrain druid underground; Darkness domain allowed; ooze forms. |
2 | Desert Druid | Terrain druid for deserts; vermin forms. |
2 | Jungle Druid | Terrain druid for jungles; tree shape at will (13th). |
2 | Mountain Druid | Terrain druid for mountains; statue at will (13th). |
2 | Plains Druid | Terrain druid for plains: +10 ft. speed, savanna ambush, evasion at 13th. |
2 | Swamp Druid | Terrain druid for swamps; freedom of movement at 13th. |
2 | River Druid | Terrain druid for rivers; Diplomacy bonus. |
2 | Sky Druid | Flying companion, feather fall, fly (5th) and better flying forms. |
2 | Aerie Protector | Flying companion; better flying forms. |
2 | Blight Druid | A familiar or dark domains instead of a companion; vermin empathy and a sickening miasma (5th). |
2 | Mooncaller | Better night vision, disease immunity (9th) and DR/silver (13th). |
2 | Green Faith Initiate | Green Faith ribbons (whispering wind, transport to holy sites, legend lore). |
2 | Green Scourge | Converts spells into shillelagh or flame blade; anti-aberration. |
2 | Nature Priest | A deity's domains, and planar ally spells at 9th. |
2 | Road Keeper | Road travel and protection. |
2 | Season Keeper | Seasonal spirit auras on the companion. |
2 | Skinshaper | Humanoid shapes (as alter self) instead of animal forms; swift-action shifting at 13th. An infiltrator. | replaces=replaces wild shape, a thousand faces. Changes class skills
2 | Sunrider | A horse or pony companion and desert riding. |
2 | Toxicologist | Poison spells added, +1 DC on poison spells, vermin forms. |
2 | Undine Adept | Undine only: water summons and amphibious. |
2 | Tempest Druid | Chaotic neutral only; spontaneous domain casting and electricity tricks. |
2 | Tempest Tamer | Small water elemental form from 4th. | replaces=replaces resist nature’s lure, wild shape. Changes bonus languages
2 | Drovier | Animal domain only; communal animal aspects for the party at 4th. |
2 | Devolutionist | A devolved humanoid companion and a devolution ritual. |
2 | Draconic Druid | A drake companion and a dragon-scaled form instead of normal wild shapes. |
2 | Ancient Guardian | Community, Healing, Knowledge, Protection or Repose domain; calm emotions instead of summons. |
2 | Hidden Mirror Lady Adept | Domain only (no companion); animal speech. |
2 | Feral Child | Improved Unarmed Strike, beast family, favored terrain; illiterate. | eitr=2:Its free Improved Unarmed Strike is removed by EitR. {E}
2 | Life Channeler | Nongood only: sacrifice-based plant power. |
2 | Troll Fury | Troll only. |
2 | Naga Aspirant | Nagaji only: naga shape at 6th and arcane spells. |
2 | Mantella | Grippli only: poison forms and poison immunity. |
1 | Urban Druid | City-themed: domain only, spontaneous domain spells instead of summons, wild shape delayed to 8th at druid level –4. |
1 | Survivor | One fewer spell per day at every level for traps and a surprise-round trick. |
1 | Planar Extremist | Chaotic evil, chaotic good, lawful evil or lawful good: one fewer spell a level, summon monster instead of nature's ally. | replaces=replaces nature bond, resist nature’s lure, wild shape. Changes alignment, spells, spontaneous casting
1 | Ashvawg Tamer | Exotic companions; fewer wild shapes, no venom immunity. |
''', extra='replaces')
