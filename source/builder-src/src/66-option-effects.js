/* ---------- what picked class options change ----------
   One row per option (talent, discovery, hex, revelation, order, curse...) that changes the character besides its text.
   The rows are merged into the option records when the page loads, so everything that reads a record (numbers, feats, class
   skills, proficiencies) follows the pick by itself. To add an option or fix one: one row here, then tests/other-classes.js.
   OPTION_RULES[group][option name] = {
     fx    effects ("skill:Stealth enhancement +4", 20-effects.js), or (class level, class, id of the pick, class level of the pick) => effects. Always on.
     on    [{ when, fx }]: effects only while something is running. when: 'rage', 'mutagen', 'stance', 'challenge', 'terrain'...
           They never change the plain numbers; optionStates() lists them.
     vs    what overcomes the damage reduction in fx          own   its bonuses add to others of the same type
     feat  a feat name, an ALLOW key ('combat', 'teamwork', 'metamagic', 'creation', 'style'), true (any feat), ONE_OF(names, label),
           or a list of [class level, one of those] for feats that come later
     free  true: the feat's prerequisites are waived (a feat given by name never needs them)
     cs    class skills: { add, drop }                        prof  proficiencies: { martial, armor: [...], names: [...] }
     swap  [[ability, skills]]: the ability used for those skills (names joined by ', '; 'Knowledge' = all of them)
     stands [[skill, skills]]: that skill's total bonus may be used for the others
     abil  [[ability, targets, class level]]: an ability modifier added on top (targets as in 33-archetype-bonuses.js)
     dex   the ability used in place of Dexterity: { a, for: ['ac', 'ref', 'cmd'] } }
   Options read out of another record's text (revelations, spirit hexes) are listed under the pseudo-groups 'revelations' and
   'spirit-hexes' (optionsInText, 66-choice-lists.js). */
const ONE_OF = (names, txt) => ({ names: names.split(', '), txt: txt || names.split(', ').join(' or ') });
const maneuverFeat = step => ONE_OF(MANEUVER_KINDS.map(m => `${step} ${m}`).join(', '), `${step} feat of the maneuver you chose`);
const MOUNTED_FEATS = ONE_OF('Mounted Combat, Ride-By Attack, Skill Focus (Ride), Spirited Charge, Trample, Unseat', 'Mounted Combat, Ride-By Attack, Skill Focus (Ride), Spirited Charge, Trample or Unseat');
const WEAPON_FEAT = n => ONE_OF(n, `${n} with the weapon you chose`);
// the race's walking speed ("a swim speed equal to your base land speed")
const raceLand = () => builtLand() || (raceSpeeds().land || {}).ft || (RACE.get(lc(C.race.std)) || {}).speed || 30;
const skillsBy = (ab, but) => D.skills.filter(s => s.a === ab && s.n !== but).map(s => s.n);
const skillFx = (names, bonus) => names.map(n => `skill:${n} ${bonus}`).join('; ');
const from = (lvl, fx, before = '') => n => n >= lvl ? fx : before;
/** What an option adds at higher levels, written behind its first effects: plusAt(n, [5, 'immune:fatigue =1'], ...). */
const plusAt = (n, ...steps) => steps.filter(([at]) => n >= at).map(([, fx]) => `; ${fx}`).join('');
/** A spirit's greater (8th), true (16th) and manifestation (20th) abilities; a wandering spirit gives the first two at 12th and 20th, never the last.
    By the class level k that gives the wandering spirit: an unsworn shaman's come at 2nd and 6th. */
const WANDERING_AT = { 4: { 8: 12, 16: 20 }, 2: { 8: 10, 16: 18 }, 6: { 8: 14, 16: 20 } };
const spiritLevel = (lvl, id, k) => id === 'wspirit' ? (WANDERING_AT[k] || WANDERING_AT[4])[lvl] || 99 : lvl;
const spiritFrom = (lvl, fx) => (n, cls, id, k) => n >= spiritLevel(lvl, id, k) ? typeof fx === 'function' ? fx(n) : fx : '';
/** Several of them in one row: [[level, effects], ...]. */
const spiritFx = (...rows) => (n, cls, id, k) => rows.map(([lvl, fx]) => spiritFrom(lvl, fx)(n, cls, id, k)).filter(Boolean).join('; ');
const ONLY_WHEN = (when, fx) => ({ when, fx }); // one entry of "on"
/** A medium's spirit bonus; Spirit Focus adds 1 for the legend it names. */
const spiritBonus = (n, legend) => legend && replacedBy('spirit bonus') ? 0 : 1 + Math.floor(n / 4) + (legend && featParamFor('Spirit Focus', legend) ? 1 : 0);
const BARB_RAGE = (fx) => ({ on: [{ when: 'rage', fx }] });
/** How many held options have such a name, for "+1 for each other chaos totem rage power she has". */
const heldLike = re => new Set(classOptionsHeld().filter(o => re.test(o.r.n)).map(o => o.r.n)).size;
/** Rage powers that work the same for the barbarian and the unchained barbarian (skalds and some archetypes take them too). */
const RAGE_POWERS_ALIKE = {
  'Abyssal Blood, Greater': BARB_RAGE('resist:acid =5; resist:cold =5; resist:fire =5'), 'Celestial Blood': BARB_RAGE('resist:acid =5; resist:cold =5'), 'Elemental Blood': BARB_RAGE('resist:your element =10'),
  'Draconic Blood': BARB_RAGE('resist:your energy type =5; AC natural +1 stacks'), 'Infernal Blood': BARB_RAGE('resist:fire =5; saves +2 vs poison'), 'Infernal Blood, Greater': BARB_RAGE('saves +4 vs enchantment and fear'), 'Undead Blood, Greater': BARB_RAGE('resist:cold =10; resist:nonlethal damage =10'),
  'Ancestor Totem, Lesser': BARB_RAGE('skill:All insight +2 when using the skill chosen on entering the rage'),
  'Armor Ripper': BARB_RAGE('cmb +2 when sundering with a natural attack'), 'Autumn Rage': BARB_RAGE('cmb +2 when repositioning or tripping; attack +2 when confirming critical hits'),
  'Beast Totem': BARB_RAGE(n => `AC natural +${1 + Math.floor(n / 4)}`),
  'Celestial Totem, Greater': BARB_RAGE(n => `saves +2 vs spells and effects of evil creatures; sr =${11 + n} vs evil spells`),
  'Chaos Totem': BARB_RAGE('skill:Escape Artist +4'), 'Chaos Totem, Lesser': BARB_RAGE(() => { const v = heldLike(/chaos totem/i); return `AC deflection +${v} vs lawful creatures; saves resistance +${v} vs confusion, insanity, polymorph and lawful effects`; }),
  'Chaos Totem, Greater': BARB_RAGE(n => `dr =${Math.floor(n / 2)} vs lawful`),
  'Daemon Totem, Lesser': BARB_RAGE(() => `saves +${1 + heldLike(/daemon totem/i)} vs acid damage, death effects, disease and poison`),
  'Disruptive': { feat: 'Disruptive' }, 'Spellbreaker': { feat: 'Spellbreaker' },
  'Dragon Totem': BARB_RAGE(() => { const v = heldLike(/dragon totem/i); return `skill:Perception +${v}; saves morale +${v} vs fear, paralysis and sleep`; }), 'Dragon Totem Resilience': BARB_RAGE(n => `resist:your dragon's energy =${2 * Math.max(0, Math.floor((n - 4) / 3)) + 2 * heldLike(/dragon totem/i)}`),
  'Sun Totem, Lesser': BARB_RAGE('resist:fire =5; fort +2 vs extreme heat'), 'Sun Totem': BARB_RAGE('resist:fire =10'), 'Sun Totem, Greater': BARB_RAGE('resist:fire =20'),
  'Elemental Totem, Lesser': BARB_RAGE(n => `saves +${Math.min(6, 1 + Math.floor(n / 4))} vs spells of the chosen element`),
  'Fierce Fortitude': { fx: 'saves +4 vs disease and poison' }, 'Fearless Rage': BARB_RAGE('immune:shaken =1; immune:frightened =1'), 'Internal Fortitude': BARB_RAGE('immune:sickened =1; immune:nauseated =1'), 'Unrestrained Rage': BARB_RAGE('immune:paralysis =1'),
  'Ghost Rager': BARB_RAGE(n => `AC morale +${n >= 8 ? 2 + Math.floor(n / 4) : 3} when attacked with a touch attack (never above the full AC)`),
  'Hive Totem': BARB_RAGE(n => `cmd +${Math.min(5, Math.floor(n / 4))} vs bull rush, drag and trip`), 'Hive Totem Resilience': BARB_RAGE(n => (v => `cmb +${v} when grappling; cmd +${v} vs grapple`)(Math.min(5, Math.floor(n / 4)))),
  'Low-Light Vision': BARB_RAGE('sense:low-light vision =0'), 'Night Vision': BARB_RAGE('sense:darkvision =60'), 'Moon Totem, Lesser': BARB_RAGE('sense:darkvision +30'), 'Scent': BARB_RAGE('sense:scent =0'), 'Water Totem, Greater': BARB_RAGE('sense:tremorsense (underwater) =30'),
  'Moon Totem': BARB_RAGE(n => `skill:Perception +${halfLevel(n)} when pinpointing an unseen creature`), 'Primal Scent': BARB_RAGE(n => `skill:Survival +${halfLevel(n)} when tracking by scent; skill:Perception +${halfLevel(n)} when pinpointing a creature you can't see`),
  'Psychopomp Totem, Lesser': BARB_RAGE(() => { const v = heldLike(/psychopomp totem/i); return `AC deflection +${v} vs undead; saves +${v} vs death effects, disease and poison`; }), 'Psychopomp Totem, Greater': BARB_RAGE('sense:blindsight (undead) =30'),
  'Savage Hurl': { fx: n => { const st = R && R.mod ? R.mod.Str : 0; return `attack:ranged +${1 + (n >= 4 && st >= 4) + (n >= 8 && st >= 6) + (n >= 12 && st >= 8)} when throwing a weapon`; } },
  'Spire Totem': BARB_RAGE(n => `damage +${halfLevel(n)} when dealing nonlethal damage`), 'Spire Totem, Lesser': BARB_RAGE('attack morale +1 vs a creature that attacked your ally in the last round'), 'Spire Totem, Greater': BARB_RAGE('will morale +2'),
  'Superstition': BARB_RAGE(n => `saves morale +${2 + Math.floor(n / 4)} vs spells, supernatural and spell-like abilities`), 'Witch Hunter': BARB_RAGE(n => `damage +${1 + Math.floor(n / 4)} vs creatures with spells or spell-like abilities`),
  'World Serpent Totem': BARB_RAGE(() => `AC insight +${heldLike(/world serpent/i)} vs outsiders and aberrations`), 'World Serpent Spirit': BARB_RAGE(() => `saves resistance +${heldLike(/world serpent/i)} vs aligned effects and those of outsiders and aberrations`),
};
/** Those the unchained barbarian's list doesn't have. */
const CORE_RAGE_ONLY = new Set(['Armor Ripper', 'Celestial Totem, Greater', 'Spellbreaker', 'Elemental Totem, Lesser', 'Fierce Fortitude', 'Water Totem, Greater']);
const STANCE = fx => ({ on: [{ when: 'stance', fx }] });
/** Armor an oracle conjures for an hour per level: +4, and 2 more from 7th on every four levels; some give DR from 13th. more: what else, by the bonus. */
const REV_ARMOR = (name, vs, more = () => '') => ({ on: [{ when: lc(name), fx: n => { const v = 4 + (n >= 7 ? 2 * (1 + Math.floor((n - 7) / 4)) : 0); return `AC armor +${v}${vs && n >= 13 ? `; dr =5 vs ${vs}` : ''}${more(v)}`; } }] });
const REV_ARMOR_DR = { 'Ascetic Armor': 'unarmed strikes or natural attacks', 'Armor of Bones': 'bludgeoning', 'Coat of Many Stars': 'slashing', 'Demonhide': 'cold iron', 'Ice Armor': 'piercing', 'Wood Armor': 'slashing' };
const REV_SKIN = e => ({ fx: n => n >= 17 ? `immune:${e} =1` : `resist:${e} =${n >= 11 ? 20 : n >= 5 ? 10 : 5}` });
const REV_WINGS = (when, ft, more = () => '') => ({ on: [{ when, fx: n => `speed:fly =${ft(n)}${more(n)}` }] });
const REV_BRAVE = when => ({ on: [{ when, fx: n => (v => `attack morale +${v}; damage morale +${v}; will morale +${v} vs fear`)(n >= 14 ? 3 : n >= 7 ? 2 : 1) }] });
const SPRY = { a: 'Cha', for: ['ac', 'ref'] }; // Sidestep Secret, Prophetic Armor

const OPTION_RULES = {
  'alchemist-discoveries': {
    // grand discoveries: only from the 20th-level class feature
    'Awakened Intellect': { min: 20 }, 'Eternal Youth': { min: 20 }, 'Fast Healing': { min: 20 }, "Philosopher's Stone": { min: 20 }, 'Poison Touch': { min: 20 }, 'True Mutagen': { min: 20 },
    'Chameleon': { fx: n => `skill:Stealth enhancement +${n >= 10 ? 8 : 4}` },
    'Pheromones': { fx: skillFx(['Bluff', 'Diplomacy', 'Intimidate'], 'competence +3') },
    'Webbed Extremities': { fx: 'skill:Swim alchemical +4' },
    'Promethean Disciple': { feat: 'Craft Construct' }, 'Mummification': { fx: 'immune:cold =1; immune:nonlethal damage =1; immune:paralysis =1; immune:sleep =1' },
    'Feral mutagen': { on: [{ when: 'mutagen', fx: 'skill:Intimidate competence +2' }] },
    'Rag Doll Mutagen': { on: [{ when: 'mutagen', fx: n => `skill:Escape Artist +${n}` }] },
    'Collective Memory': { on: [{ when: 'mutagen', fx: n => `skill:Knowledge +${halfLevel(n)}` }] },
    'Fey Mutagen': { vs: 'cold iron', on: [{ when: 'mutagen', fx: 'Dex alchemical +2; Cha alchemical +2; Str -2; dr =2' }] },
  },
  'arcanist-exploits': {
    'Armored Mask': { on: [ONLY_WHEN('armored mask', 'ac armor +4'), ONLY_WHEN('armored mask: shield of faith', n => `ac deflection +${Math.min(5, 2 + Math.floor(n / 6))}`)] }, 'Energy Shield': { on: [ONLY_WHEN('energy shield', n => `resist:one energy =${Math.min(30, 10 + 5 * Math.floor(n / 5))}`)] },
    'First-World Illusion Catcher': { fx: 'saves +2 vs illusions' }, 'Hidden Shadow Nation Shadow Veil': { on: [ONLY_WHEN('shadow veil', 'skill:Stealth +5')] }, 'Weather Sage': { fx: n => `fort +${halfLevel(n)} vs severe weather (after your forecast)` },
    'Resist Primal Magic': { fx: n => `skill:Spellcraft +${halfLevel(n)} when avoiding a primal magic event` }, // Wooden Flesh: 39-hybrid-occult.js
    'Metamagic Knowledge': { feat: 'metamagic' }, 'Greater Metamagic Knowledge': { feat: 'metamagic' }, 'Item Crafting': { feat: 'creation' } },
  'barbarian-rage-powers': {
    ...RAGE_POWERS_ALIKE,
    'Guarded Stance': { on: [{ when: 'guarded stance', fx: n => `AC dodge +${1 + Math.floor(n / 6)} vs melee attacks` }] }, 'Rolling Dodge': { on: [{ when: 'rolling dodge', fx: n => `AC dodge +${1 + Math.floor(n / 6)} vs ranged attacks` }] },
    'Raging Climber': BARB_RAGE(n => `skill:Climb enhancement +${n}`), 'Raging Swimmer': BARB_RAGE(n => `skill:Swim enhancement +${n}`), 'Raging Flyer': BARB_RAGE(n => `skill:Fly enhancement +${n}`),
    'Swift Foot': BARB_RAGE('speed enhancement +5'), 'Increased Damage Reduction': Object.assign(BARB_RAGE('dr +1'), { own: true }),
    'Bestial Climber': BARB_RAGE(() => `speed:climb =${raceLand()}`), 'Bestial Swimmer': BARB_RAGE(() => `speed:swim =${raceLand()}`),
    'Reckless Abandon': BARB_RAGE(n => `attack +${1 + Math.floor(n / 4)}; AC -${1 + Math.floor(n / 4)}`),
  },
  'barbarian-unchained-rage-powers': {
    ...Object.fromEntries(Object.entries(RAGE_POWERS_ALIKE).filter(([n]) => !CORE_RAGE_ONLY.has(n))),
    // these work outside a rage too
    'Superstition': { fx: n => `saves competence +${2 + Math.floor(n / 4)} vs spells and spell-like abilities` }, 'Witch Hunter': { fx: n => `damage +${1 + Math.floor(n / 4)} vs creatures with spells or spell-like abilities` }, 'Raging Leaper': { fx: 'skill:Acrobatics +8 when jumping' },
    'Fearless Rage': { fx: 'immune:shaken =1; immune:frightened =1' }, 'Internal Fortitude': { fx: 'immune:sickened =1; immune:nauseated =1' }, 'Scent': { fx: 'sense:scent =0' }, 'Low-Light Vision': { fx: 'sense:low-light vision =0' }, 'Night Vision': { fx: 'sense:darkvision =60' },
    'Energy Resistance': { fx: n => `resist:your energy type =${halfLevel(n)}` }, 'Protect Vitals': STANCE('AC dodge +4 when an attacker confirms a critical hit'),
    'Raging Climber': BARB_RAGE(() => `speed:climb =${5 * Math.floor((raceLand() + 10) / 10)}; skill:Climb enhancement +8`), 'Raging Swimmer': BARB_RAGE(() => `speed:swim =${5 * Math.floor((raceLand() + 10) / 10)}; skill:Swim enhancement +8`),
    'Raging Flyer': BARB_RAGE(n => `skill:Fly enhancement +${n}`), 'Swift Foot': Object.assign(BARB_RAGE('speed enhancement +10'), { own: true }), 'Increased Damage Reduction': Object.assign(BARB_RAGE('dr +2'), { own: true }),
    'Accurate Stance': STANCE(n => `attack competence +${1 + Math.floor(n / 4)}`), 'Powerful Stance': STANCE(n => `damage +${1 + Math.floor(n / 4)}`), 'Guarded Stance': STANCE(n => `AC dodge +${1 + Math.floor(n / 4)}`),
    'Reckless Stance': STANCE(n => `attack +${1 + Math.floor(n / 4)}; AC -${1 + Math.floor(n / 4)}`), 'Strength Stance': STANCE(n => `cmb competence +${1 + Math.floor(n / 4)}; cmd competence +${1 + Math.floor(n / 4)}`),
  },
  'cavalier-orders': {
    'Order of the Beast (ISC)': { feat: [[2, 'Improved Sunder']] }, 'Order of the Blossom': { fx: n => `skill:Bluff +${Math.max(1, halfLevel(n))} when feinting${n >= 2 ? `; sneak +${n >= 8 ? 2 + Math.floor((n - 8) / 6) : 1}` : ''}` }, 'Order of the Cockatrice': { feat: [[2, 'Dazzling Display']] }, 'Order of the Eastern Star': { feat: 'Psychic Sensitivity' },
    'Order of the Hammer': { feat: [[8, 'Chokehold']] }, 'Order of the Land': { feat: [[2, 'Catch Off-Guard']] }, 'Order of the Paw': { feat: [[8, MOUNTED_FEATS]] }, 'Order of the Sword': { feat: [[8, MOUNTED_FEATS]] },
    'Order of the Penitent': { feat: [[8, 'Improved Disarm']], abil: [['Str', 'Escape Artist', 1]] }, 'Order of the Saddle': { feat: [[2, 'Mounted Combat']] }, 'Order of the Scales': { feat: [[2, 'Step Up']] },
    'Order of the Shield': { feat: [[8, 'Stand Still']] }, 'Order of the Songbird': { fx: n => `skill:Craft +${halfLevel(n)}; skill:Profession (gardener) +${halfLevel(n)}` },
    'Order of the Waves': { feat: [[15, 'Pressure Adept']], fx: n => n >= 2 ? `speed:swim =${raceLand()}` : '' }, 'Order of the Whip': { feat: [[2, 'Whip Mastery']], prof: { names: ['whip'] } }, 'Order of Vengeance': { feat: [[8, 'Critical Focus']] },
  },
  'inquisitor-inquisitions': {
    'Black Powder Inquisition': { feat: [[1, 'Exotic Weapon Proficiency (firearms)'], [1, 'Gunsmithing']], prof: { firearms: true } },
    'Conversion Inquisition': { swap: [['Wis', 'Bluff, Diplomacy, Intimidate']] }, 'Reformation Inquisition': { swap: [['Wis', 'Diplomacy, Intimidate, Perform (oratory)']] }, 'Heresy Inquisition': { swap: [['Wis', 'Bluff, Intimidate']] },
    'Crime Inquisition': { feat: [[8, 'Improved Steal'], [8, 'Greater Steal'], [8, 'Quick Steal']] }, 'Persistence Inquisition': { feat: 'Step Up' }, 'Spellkiller Inquisition': { feat: 'Disruptive' },
    'Redemption Inquisition': { fx: skillFx(['Diplomacy', 'Perception', 'Sense Motive'], '+2') }, 'Sedition Inquisition': { feat: [[8, 'Leadership']] }, 'Torture Inquisition': { fx: 'skill:Intimidate +2' }, 'Valor Inquisition': { fx: from(8, 'immune:fear =1') }, 'Possession Inquisition': { fx: 'saves competence +2 vs charm and compulsion' },
    'Recovery Inquisition': { fx: n => `skill:Perception +${halfLevel(n)} when looking or listening for your focus` }, 'Tactics Inquisition': { abil: [['Wis', 'init', 8]] },
  },
  'investigator-talents': { 'Just a Face in the Crowd': { fx: n => ['Disguise', 'Perception'].map(k => `skill:${k} +${halfLevel(n)} when in a crowd of 10 or more`).join('; ') }, 'Unbalancing Trick': { feat: 'Improved Trip' } },
  'kineticist-talents': {
    'Many Throw': { bl: 'telekinetic' }, 'Vampiric Infusion': { bl: 'negative, void' }, 'Sky Walk': { pre: "air cushion or air's leap, wings of air" }, // slips in the reference data
    'Skilled Kineticist': { fx: n => skillFx(kinSkills(), `+${halfLevel(n)}`) },
    'Skilled Kineticist, Greater': { cs: { add: ['Knowledge (planes)'] } }, // and one more skill: SUB_PICKS
    "Air's Leap": { fx: n => `skill:Acrobatics +${n} when jumping` }, 'Basic Aerokinesis': { fx: 'saves +2 vs very hot conditions, breath weapons, vapors and gases (while the breeze is on you)' },
    'Earth Walk': { fx: n => kinFooting(n, 'on earth or stone') }, 'Roots': { fx: n => kinFooting(n, 'on soft ground') },
    'Earth Climb': { fx: () => `speed:climb =${raceLand()} on earth and stone` }, 'Brachiation': { fx: () => `speed:climb =${raceLand()} in forests` }, 'Earth Glide': { fx: () => `speed:burrow =${raceLand()}` }, 'Wings of Air': { fx: 'speed:fly =60' },
    'Curse Breaker': { fx: 'saves +4 vs curses and hexes' }, 'Herbal Antivenom': { fx: 'saves alchemical +5 vs poison' }, 'Icewalker': { fx: 'immune:seasickness =1' }, 'Aerial Adaptation': { fx: 'immune:altitude sickness =1' },
    'Eyes of the Void': { fx: () => `sense:darkvision ${seesDark() ? '+30' : '=60'}` }, 'Eyes of the Void, Greater': { fx: 'sense:see in darkness =0' }, 'Greensight': { fx: 'sense:greensight =60' }, 'Tremorsense': { fx: 'sense:tremorsense (move action, touching earth) =30' },
    'Watersense': { fx: 'sense:tremorsense (in the same water) =30' }, 'Windsight': { fx: 'sense:sees through mist and fog =0' }, 'Firesight': { fx: 'sense:sees through fire and smoke =0' },
  },
  'magus-arcana': { 'Arcane Scent': { on: [{ when: 'arcane scent (1 pool point)', fx: 'sense:scent (spellcasters) =0' }] }, 'Arcane Dealer': { feat: 'Deadly Dealer' }, 'Disruptive': { feat: 'Disruptive' }, 'Spellbreaker': { feat: 'Spellbreaker' } },
  // the spirit the medium usually channels: its spirit bonus, seance boon and lesser power, shown as if it is channeled
  'medium-spirits': {
    'Archmage': { fx: n => `concentration +${spiritBonus(n, 'Archmage')}; ${skillFx(skillsBy('Int'), '+' + spiritBonus(n, 'Archmage'))}` },
    'Champion': { fx: n => `attack +${spiritBonus(n, 'Champion')}; damage +${spiritBonus(n, 'Champion') + (replacedBy('spirit bonus') ? 0 : 2)}; fort +${spiritBonus(n, 'Champion')}; ${skillFx(skillsBy('Str'), '+' + spiritBonus(n, 'Champion'))}`, prof: { martial: true } },
    'Guardian': { fx: n => `AC +${spiritBonus(n, 'Guardian')}; fort +${spiritBonus(n, 'Guardian')}; ref +${spiritBonus(n, 'Guardian')}; cmd +1`, prof: { armor: ['heavy armor', 'shield', 'tower shield'] } },
    'Hierophant': { fx: n => `will +${spiritBonus(n, 'Hierophant')}; ${skillFx(skillsBy('Wis'), '+' + spiritBonus(n, 'Hierophant'))}` },
    'Marshal': { fx: n => skillFx(skillsBy('Cha'), '+' + spiritBonus(n, 'Marshal')) },
    'Trickster': { fx: n => `ref +${spiritBonus(n, 'Trickster')}; skills +${spiritBonus(n, 'Trickster')}` },
  },
  'psychic-psi-tech': { 'Kinetic Enhancement': { abil: [['Int', 'cmb, cmd', 1]] } }, // Mind Over Augmentation: implantLimit, 67-cybertech.js
  'ninja-tricks': {
    'Darkvision': { on: [{ when: 'darkvision trick (1 ki)', fx: 'sense:darkvision =60' }] }, 'Herbal Compound': { on: [{ when: 'herbal compound (1 ki)', fx: 'AC -2; ref -2; will alchemical +4' }] },
    'Blood Debt': { feat: "In Harm's Way" }, 'Combat Trick': { feat: 'combat' }, 'Deflect Arrows': { feat: 'Deflect Arrows' }, 'Snatch Arrows': { feat: 'Snatch Arrows' }, 'Feat': { feat: true }, 'Kami Warden': { feat: [[1, 'Bodyguard'], [1, "In Harm's Way"]] },
    'Style Master': { feat: 'style' }, 'Unarmed Combat Training': { feat: 'Improved Unarmed Strike' }, 'Weapon Training': { feat: WEAPON_FEAT('Weapon Focus') }, 'Wall Climber': { fx: 'speed:climb =20' },
  },
  'oracle-curses': {
    'Lame': { fx: n => `speed -${raceLand() >= 30 ? 10 : 5}${plusAt(n, [5, 'immune:fatigue =1'], [15, 'immune:exhaustion =1'])}` },
    'Deaf': { fx: n => (n >= 10 ? 'sense:scent =0' : n >= 5 ? 'init -2' : 'init -4') + plusAt(n, [5, 'skill:Perception competence +3'], [15, 'sense:tremorsense =30']) },
    'Clouded Vision': { fx: n => `sense:darkvision =${n >= 5 ? 60 : 30}${plusAt(n, [10, 'sense:blindsense =30'], [15, 'sense:blindsight =15'])}` },
    'Shadowbound': { fx: n => 'sense:darkvision =30' + plusAt(n, [5, 'sense:darkvision +30']) },
    'Demonic': { fx: n => skillFx(['Bluff', 'Intimidate'], '+2') + plusAt(n, [1, 'skill:Diplomacy -4 vs good and lawful creatures'], [5, 'saves +4 vs fear'], [10, 'immune:poison =1']) },
    'Hellbound': { fx: n => skillFx(['Bluff', 'Intimidate'], '+2') + plusAt(n, [1, 'skill:Diplomacy -4 vs good and chaotic creatures'], [5, 'saves +4 vs charm'], [10, 'immune:fire =1']) },
    'Hive': { own: true, fx: n => skillFx(['Bluff', 'Diplomacy', 'Handle Animal', 'Ride'], '-4') + (n >= 10 ? '; AC natural +1' : '') + (n >= 15 ? '; resist:acid =20' : '') },
    'Infested': { fx: n => `${skillFx(['Diplomacy', 'Handle Animal'], '-4')}; fort +${n >= 7 ? 4 : 2} vs poison of insects, scorpions and spiders, and the distraction of their swarms` },
    'Covetous': { fx: from(5, skillFx(['Appraise', 'Use Magic Device'], 'insight +4')) },
    'Powerless Prophecy': { fx: from(5, 'init insight +4') }, 'Pranked': { fx: 'init -4' }, 'Possessed': { fx: 'concentration -2' },
    'Shattered Psyche': { fx: n => `concentration -2; ${skillFx([...skillsBy('Int'), ...skillsBy('Wis')], '-2')}${plusAt(n, [1, 'saves competence +4 vs mind-affecting'], [5, 'immune:charm =1'], [10, 'immune:compulsion =1'], [15, 'immune:mind-affecting =1'])}` },
    'Wasting': { fx: n => skillFx(skillsBy('Cha', 'Intimidate'), '-4') + plusAt(n, [1, 'saves competence +4 vs disease'], [5, 'immune:sickened =1'], [10, 'immune:disease =1'], [15, 'immune:nauseated =1']) },
    'Blackened': { fx: n => `attack -${n >= 10 ? 2 : 4}` }, 'Deep One': { own: true, fx: n => `speed -5; speed:swim =${raceLand() - 5}${n >= 5 ? '; AC natural +1' : ''}` },
    'Lycanthropy': { vs: 'silver', fx: from(15, 'dr =5') }, 'Vampirism': { vs: 'magic', fx: from(15, 'dr =5') }, 'Lich': { fx: from(15, 'immune:death effects =1') },
    'Aboleth': { fx: 'saves -2 vs mind-affecting' }, 'Cold-Blooded': { fx: 'saves -4 vs cold' }, 'Acursed': { fx: n => 'saves +4 vs curses' + plusAt(n, [15, 'immune:curses (except your own) =1']) },
    'God-Meddled': { fx: n => n >= 5 ? `saves competence +${n >= 15 ? 4 : 2} vs divine spells${plusAt(n, [10, 'immune:confusion =1'])}` : '' },
    'Ghoul': { fx: from(10, 'immune:paralysis =1; immune:disease =1') }, 'Reclusive': { fx: n => plusAt(n, [10, 'immune:charm =1'], [15, `sr =${10 + n}`]).slice(2) },
    'Plagued': { fx: n => 'saves -1 vs disease and infestation; immune:sickened =1' + plusAt(n, [15, 'immune:disease =1'], [15, 'immune:infestation =1']) },
    'Promethean': { fx: n => n >= 5 ? `saves +${n >= 10 ? 6 : 2} vs ability damage, drain and penalties` : '' },
  },
  'psychic-phrenic-amplifications': {
    'Defensive Prognostication': { on: [ONLY_WHEN('defensive prognostication: 1 point', 'ac insight +2'), ONLY_WHEN('defensive prognostication: 2 points', 'ac insight +4')] }, 'Intense Focus': { on: [ONLY_WHEN('intense focus: 1 point', 'concentration +2'), ONLY_WHEN('intense focus: 2 points', 'concentration +4')] },
    "Mind's Eye": { fx: 'attack insight +4 when casting a ranged attack spell with 2 phrenic points' },
  },
  'monk-unchained-ki-powers': { 'Formless Mastery': { fx: n => `ac dodge +4 vs foes in a style stance (1 ki); attack circumstance +4 vs foes in a style stance (1 ki); damage +${n} vs foes in a style stance (1 ki)` } },
  'psychic-disciplines': {
    'Faith': { fx: n => n >= 5 ? `saves resistance +${1 + Math.floor(n / 5)}` : '' }, 'Bleaching': { fx: from(5, 'saves +4 vs charm, emotion and fear effects') },
    'Abomination': { fx: n => n >= 13 ? `sr =${8 + n}` : '', on: [ONLY_WHEN('dark half', n => `will morale +2; immune:fear =1${n >= 5 ? '; dr =5 vs bludgeoning, cold iron or magic (roll)' : ''}${n >= 13 ? `; sr =${16 + n}` : ''}`)] },
    'Ferocity': { fx: n => `sense:scent =0${n >= 11 ? '; sense:blindsense =30' : ''}`, on: [ONLY_WHEN('ferocity (0 hit points or fewer)', n => n >= 5 ? 'Str morale +4; Dex morale +4; fort morale +2' : '')] },
    'Hag-Called': { fx: 'skills insight +2 when casting ritual magic with two or more secondary casters' }, 'Pageantry': { fx: 'skills +2 when performing an occult ritual' }, 'Psychedelia': { fx: 'saves +4 vs drug addiction', on: ['Int|Str', 'Wis|Dex', 'Cha|Con'].map(x => x.split('|')).map(([up, down]) => ONLY_WHEN(`psychedelic cognatogen: ${up}`, `${up} alchemical +4; ${down} -2; ac natural +2`)) },
    'Hidden Name 90': { on: ['Str', 'Dex', 'Con'].map(a => ONLY_WHEN(`metamorphosis: ${a}`, n => `${a} enhancement +${1 + Math.floor(n / 5)}`)) }, 'Self-Perfection': { fx: from(13, 'immune:disease =1; immune:poison =1') }, // its bonus to AC: CLASS_AC
    'Shadow': { fx: n => `${n >= 5 ? 'ac deflection +2 when you have concealment from the attack (twice that if it is total)' : ''}${n >= 13 ? `; skill:Stealth +${halfLevel(n)}` : ''}` }, 'Tranquility': { fx: from(13, 'immune:fear =1; immune:confused =1'), on: [ONLY_WHEN('mental placidity (one save)', 'will +2')] }, 'Rapport': { feat: [[5, 'teamwork'], [13, 'teamwork']] }, 'Rebirth': { fx: n => `skill:Knowledge +${halfLevel(n)}` },
    'Superiority': { feat: [[5, 'Reach Spell']], on: [ONLY_WHEN('self-assurance (one roll)', n => `attack morale +${halfLevel(n)}; saves morale +${halfLevel(n)}; skills morale +${halfLevel(n)}`)] }, 'Symbiosis': { fx: 'skill:Knowledge (nature) insight +2' }, 'Warp': { feat: [[5, 'Deflect Arrows']], fx: 'skill:Spellcraft insight +2 when identifying calling, summoning, teleportation and shadow effects' }, // Haunted and Sorrow: 39-hybrid-occult.js
  },
  'revelations': {
    ...Object.fromEntries(['Spirit Shield', 'Ascetic Armor', 'Armor of Bones', 'Elemental Aegis', 'Coat of Many Stars', 'Ectoplasmic Armor', 'Demonhide', 'Ice Armor', 'Air Barrier', 'Wood Armor'].map(k => [k, REV_ARMOR(k, REV_ARMOR_DR[k])])),
    'Cloak of Darkness': REV_ARMOR('Cloak of Darkness', '', v => `; skill:Stealth circumstance +${v - 2}`), "Hidden Forge God's Boon": { on: [{ when: "hidden forge god's boon", fx: n => `AC deflection +${4 + (n >= 7) + (n >= 11) + (n >= 15)}` }] },
    'Molten Skin': REV_SKIN('fire'), 'Acid Skin': REV_SKIN('acid'), 'Icy Skin': REV_SKIN('cold'), 'Spark Skin': REV_SKIN('electricity'),
    'Draconic Resistance': { own: true, fx: n => `resist:your energy type =${n >= 15 ? 20 : n >= 9 ? 10 : 5}; AC natural +${n >= 15 ? 4 : n >= 9 ? 2 : 1}` }, 'Defy Elements': { fx: 'resist:your energy type =5' },
    'Elemental Resistance': { fx: n => ['acid', 'cold', 'electricity', 'fire'].map(e => `resist:${e} =${n >= 17 ? 20 : n >= 11 ? 10 : n >= 7 ? 5 : 2}`).join('; ') },
    'Eldritch Resistance': { fx: n => ['acid', 'cold', 'electricity', 'fire', 'sonic'].map(e => `resist:${e} =${n >= 17 ? 20 : n >= 11 ? 10 : n >= 5 ? 5 : 2}`).join('; ') },
    'Near Death': { fx: n => `saves insight +${n >= 11 ? 4 : 2} vs disease, mind-affecting effects and poison${n >= 7 ? ', death effects, sleep and stunning' : ''}` }, 'Sure Soul': { fx: n => `saves insight +${n >= 11 ? 4 : 2} vs possession and domination${n >= 7 ? ', death effects and mind-affecting effects' : ''}` },
    'Mystic Null': { fx: n => `saves insight +${n >= 11 ? 4 : 2} vs spells and spell-like${n >= 7 ? ' and supernatural' : ''} abilities` }, 'Primal Mastery': { fx: 'saves +2 vs primal magic events and rods of wonder' }, 'Armored Mind': { fx: n => `will +${n >= 11 ? 4 : 2} vs mind-affecting effects in Hidden Order Knight plate or a signifer mask` },
    'Pierce the Veil': { fx: n => 'sense:darkvision =60' + plusAt(n, [11, 'sense:see in darkness =0']) }, 'Pierce the Shadows': { fx: n => 'sense:darkvision +60' + plusAt(n, [11, 'sense:see in darkness =0']) }, 'Eye of the Moon': { fx: 'sense:darkvision =60' }, 'Lifesense': { fx: 'sense:blindsight (living creatures) =30' },
    'Dragon Senses': { fx: n => 'sense:darkvision =60' + plusAt(n, [5, 'sense:low-light vision =0'], [11, 'sense:blindsense =30'], [15, 'sense:scent =0']) }, 'Mantle of Moonlight': { fx: 'immune:lycanthropy =1' },
    'Dread Resilience': { fx: n => { const v = 1 + Math.floor((n - 9) / 4) - inherentBonus('Con'); return n >= 9 && v > 0 ? `Con inherent +${v}` : ''; } }, 'Face in the Crowd': { fx: 'skill:Stealth +4' },
    'Juju Senses': { fx: n => (v => `skill:Perception +${v} vs spirit creatures; skill:Sense Motive +${v} vs spirit creatures`)(n >= 10 ? 4 : 2) }, 'Feywise': { fx: 'skill:Perception +2 vs fey; skill:Sense Motive +2 vs fey; skill:Survival +2 vs fey; saves +4 vs the abilities of fey' },
    'Serpent in the Sun': { fx: n => (n >= 10 ? 'immune:disease =1; saves +2 vs poison' : n >= 5 ? 'immune:nonmagical disease =1' : 'saves +2 vs disease') + plusAt(n, [15, 'immune:poison =1'], [15, 'immune:fatigue =1']) }, 'Child of Winter': { fx: 'init insight +2 when it is winter; ref insight +2 when it is winter' },
    'Fluid Travel': { on: [{ when: 'fluid travel', fx: from(7, 'speed:swim =60') }] }, 'Flowing Step': { on: [{ when: 'flowing step', fx: 'speed +10' }] }, 'Rock Throwing': { fx: 'attack:ranged racial +1 when throwing rocks' },
    'Wings of Darkness': REV_WINGS('wings of darkness', () => 60), 'Wings of the Dragon': REV_WINGS('dragon wings', () => 60), 'Wings of Fire': REV_WINGS('wings of fire', () => 60), 'Wings of Air': REV_WINGS('wings of air', n => n >= 10 ? 90 : 60),
    'Wings of Terror': REV_WINGS('wings of terror', n => n >= 10 ? 90 : 60, n => `; skill:Intimidate +${n >= 10 ? 8 : 4}`),
    'Blood of Heroes': REV_BRAVE('blood of heroes'), "Hidden Valor Goddess's Boon": REV_BRAVE("hidden valor goddess's boon"), 'Battlecry': { on: [{ when: 'battlecry', fx: n => ['attack', 'skills', 'saves'].map(t => `${t} morale +${n >= 10 ? 2 : 1}`).join('; ') }] },
    'Spirit of the Warrior': { on: [{ when: 'spirit of the warrior', fx: 'Str enhancement +4; Dex enhancement +4; Con enhancement +4; AC natural +4' }] },
    'Iron Skin': { on: [{ when: 'iron skin', fx: 'dr =10 vs adamantine' }] }, 'Scaled Toughness': { on: [{ when: 'scaled toughness', fx: 'dr =10 vs magic; immune:paralysis =1; immune:sleep =1' }] },
    'Fleet': { on: [], fast: { ft: n => n >= 7 ? 20 + 10 * Math.floor((n - 7) / 6) : 10, armor: 'none', type: 'enhancement' } },
    'Cinder Dance': { fx: 'speed +10', feat: [[5, 'Nimble Moves'], [10, 'Acrobatic Steps']] }, 'Dance of the Blades': { fx: 'speed +10' },
    'Iron Constitution': { fx: n => `fort +${1 + (n >= 7) + (n >= 14)}` }, 'Healing Hands': { fx: 'skill:Heal +4' },
    'Mental Acuity': { fx: n => { const v = 1 + Math.floor((n - 7) / 3) - inherentBonus('Int'); return n >= 7 && v > 0 ? `Int inherent +${v}` : ''; } },
    'Sidestep Secret': { dex: SPRY }, 'Prophetic Armor': { dex: SPRY }, "Nature's Whispers": { dex: { a: 'Cha', for: ['ac', 'cmd'] } },
    'Lore Keeper': { swap: [['Cha', 'Knowledge']] }, 'Versatile Comedy': { stands: [['Perform (comedy)', 'Bluff, Intimidate']] }, 'Whispered Glimpses': { swap: [['Cha', 'Perception, Sense Motive']] },
    'Skill at Arms': { prof: { martial: true, armor: ['heavy armor'] } }, 'Unstoppable Overrun': { feat: [[5, 'Improved Overrun'], [10, 'Greater Overrun']] },
    'Martial Disciple': { feat: 'Improved Unarmed Strike' }, 'Maneuver Mastery': { free: true, feat: [[7, maneuverFeat('Improved')], [11, maneuverFeat('Greater')]] }, 'Resiliency': { feat: [[7, 'Diehard']] },
    'Weapon Mastery': { free: true, feat: [[1, WEAPON_FEAT('Weapon Focus')], [8, WEAPON_FEAT('Improved Critical')], [12, WEAPON_FEAT('Greater Weapon Focus')]] }, 'Undead Servitude': { feat: 'Command Undead' },
    'Dance of Whirling Water': { feat: [[11, 'Whirlwind Attack']] }, 'Elemental Channeling': { free: true, feat: [1, 5, 10, 15].map(l => [l, ONE_OF('Elemental Channel')]) }, 'Might of the Hidden Five-Claw Order': { feat: 'Deific Obedience' },
    'Hidden Magic': { feat: 'Conceal Spell' }, 'Spectral Spells': { feat: 'Ectoplasmic Spell' }, "Death's Embrace": { feat: 'Improved Grapple' }, 'Stealth Mastery': { feat: [[1, 'Skill Focus (Stealth)'], [8, 'Signature Skill (Stealth)']] },
    'Starlight Agility': { feat: [[1, 'Dodge'], [8, 'Wind Stance'], [15, 'Lightning Stance']] }, 'Stone Stability': { feat: [[5, 'Improved Trip'], [10, 'Greater Trip']] }, 'Perfect Aid': { feat: 'Bodyguard' },
    'Teamwork Mastery': { feat: 'teamwork' }, 'Fluid Nature': { feat: [[5, 'Dodge']] }, 'Misdirection Mastery': { feat: [[3, 'Misdirection Tactics'], [10, 'Misdirection Redirection'], [15, 'Misdirection Attack']] },
  },
  'shaman-hexes': { 'Fetish': { feat: 'Craft Wondrous Item' }, 'Intimidating Display': { feat: 'Dazzling Display' }, 'Secret': { feat: 'metamagic' } },
  // spirit ability at 1st level, greater at 8th, true at 16th, manifestation at 20th
  'shaman-spirits': { // Battle Spirit: 39-hybrid-occult.js
    'Ancestors Spirit': { fx: spiritFrom(20, 'sense:blindsense =60'), abil: [['Cha', 'will', 20]] }, 'Bones Spirit': { fx: spiritFrom(8, n => `dr =${3 + Math.floor((n - 8) / 4)} vs magic`) },
    'Dark Tapestry Spirit': { fx: spiritFrom(20, () => `dr =5 vs —; ${immunes('acid, critical hits, sneak attacks')}`) }, 'Flame Spirit': { fx: spiritFx([8, 'resist:fire =10'], [20, 'resist:fire =30']) }, 'Frost Spirit': { fx: spiritFx([8, 'resist:cold =10'], [20, 'immune:cold =1']) },
    'Heavens Spirit': { fx: spiritFx([8, () => `sense:darkvision ${seesDark() ? '+30' : '=60'}; sense:see in supernatural darkness =0`], [20, 'immune:fear =1']), abil: [['Wis', 'saves', 20]] },
    'Life Spirit': { fx: spiritFx([8, 'skill:Heal +4'], [20, () => immunes('bleed, death effects, negative energy, exhausted, fatigued, nauseated, sickened')]) },
    'Lore Spirit': { fx: spiritFrom(16, skillFx(['Knowledge', 'Linguistics', 'Spellcraft'], 'competence +10')), on: [ONLY_WHEN('monstrous insight (one creature)', 'attack insight +2; ac insight +2')] },
    'Mammoth Spirit': { fx: (n, cls, id, k) => { const at = spiritLevel(8, id, k); return n < at ? '' : `Str enhancement +${2 + 2 * Math.floor((n - at) / 6)}`; } }, 'Slums Spirit': { fx: spiritFrom(20, () => `${immunes('disease, poison')}; ac insight +4 in urban places; ref insight +4 in urban places`) },
    'Stone Spirit': { fx: spiritFx([8, n => `dr =${2 + Math.floor((n - 8) / 4)} vs adamantine`], [20, 'resist:acid =30']) }, 'Tribe Spirit': { feat: 'teamwork', abil: [['Cha', 'saves', 20]], fx: spiritFrom(20, 'immune:compulsion =1') },
    'Waves Spirit': { fx: spiritFx([8, () => `speed:swim =${raceLand()}`], [20, 'resist:cold =30']) }, 'Wind Spirit': { fx: spiritFx([8, 'resist:electricity =10'], [20, 'resist:electricity =30']) },
    'Wood Spirit': { own: true, fx: spiritFrom(20, () => `ac natural +4; ${immunes('paralysis, poison, polymorph, sleep, stunned')}`) },
  },
  'spirit-hexes': {
    'Wisdom of the Ages': { swap: [['Wis', skillsBy('Int').join(', ')]] }, 'Benefit of Wisdom': { swap: [['Wis', skillsBy('Int').join(', ')]] }, 'Battle Master': { free: true, feat: [[8, WEAPON_FEAT('Weapon Specialization')], [16, WEAPON_FEAT('Greater Weapon Focus')]] },
    'Cinder Dance': { fx: 'speed +10', feat: [[5, 'Nimble Moves'], [10, 'Acrobatic Steps']] }, 'Stone Stability': { feat: [[5, 'Improved Trip'], [10, 'Greater Trip']] }, 'Thunder Foot': { feat: [[7, 'Improved Overrun'], [11, 'Greater Overrun']] }, 'Wilds-Attuned': { feat: 'Animal Affinity', fx: 'skill:Knowledge (nature) insight +4 when in a cold climate' },
  },
  'slayer-talents': {
    'Sure Footing': { fx: 'skill:Acrobatics +5 when crossing narrow, loose or uneven ground' }, 'Toxin Training': { fx: 'saves +4 vs poisons that damage the chosen ability' }, 'Eternal Opposition': { fx: 'AC insight +2 vs a studied dragon, fey, outsider or undead; saves insight +2 vs a studied dragon, fey, outsider or undead' },
    'Foil Scrutiny': { fx: skillFx(['Bluff', 'Disguise'], '+2') }, 'Sticks and Stones': { feat: 'Catch Off-Guard' }, 'Unbalancing Trick': { feat: 'Improved Trip' },
    'Trapfinding': { fx: n => `skill:Disable Device +${halfLevel(n)}`, cs: { add: ['Disable Device'] } }, 'Armored Marauder': { prof: { armor: ['heavy armor'] } }, // Armored Swiftness: FULL_SPEED
  },
  'vigilante-talents': {
    "Shadow's Sight": { fx: 'sense:low-light vision =0; sense:darkvision =60' }, "Owl's Sight": { fx: 'sense:low-light vision =0; skill:Sleight of Hand competence +2 when it is night; skill:Stealth competence +2 when it is night' }, 'One with the Wild': { fx: ['Stealth', 'Survival', 'Perception'].map(s => `skill:${s} competence +4 when in your chosen terrain`).join('; ') },
    'Renown': { fx: 'skill:Intimidate circumstance +4 when in your vigilante identity' }, 'Gator Wrangle': { fx: 'cmd +8 vs grapples with the grab ability' }, "Take 'Em Alive": { fx: n => (v => `attack +${v} when dealing only nonlethal damage; damage +${v} when dealing only nonlethal damage`)(n >= 5 ? Math.min(5, 2 + Math.floor((n - 5) / 3)) : 1) },
    'Always Prepared': { feat: 'Brilliant Planner' }, 'Combat Expertise': { feat: 'Combat Expertise' }, 'Combat Skill': { feat: 'combat', qual: n => ({ fighter: Math.floor(n / 2) }) }, 'Fantastic Stride': { feat: 'Spring Attack' },
    'Favored Maneuver': { free: true, feat: maneuverFeat('Improved') }, 'Fist of the Avenger': { feat: 'Improved Unarmed Strike' }, 'Heavy Training': { feat: 'Armor Proficiency, Heavy' }, 'Lethal Grace': { feat: 'Weapon Finesse' }, 'Mockery': { feat: 'Antagonize' },
    'Intrigue Feats': { feat: ONE_OF('Blustering Bluff, But a Scratch, Call Truce, Confabulist, Criminal Reputation, Cutting Humiliation, Esoteric Linguistics, Intoxicating Flattery, Ironclad Logic, Nerve-Racking Negotiator, Orator, Persuasive Bribery, Play to the Crowd, Quick Favor, Rhetorical Flourish, Sense Assumptions, Sense Relationships, Street Smarts', 'feat of the Intrigue Feats list') },
    'Shield of Blades': { feat: 'Power Attack' }, 'Shield of Fury': { feat: 'Improved Shield Bash' }, 'Signature Weapon': { free: true, feat: [[1, WEAPON_FEAT('Weapon Focus')], [8, WEAPON_FEAT('Weapon Specialization')]] },
    'Strike the Unseen': { feat: [[1, 'Blind-Fight'], [10, 'Improved Blind-Fight'], [16, 'Greater Blind-Fight']] }, 'Sweeping Strike': { feat: [[1, 'Cleave'], [6, 'Great Cleave']] }, 'Team Player': { feat: 'Swift Aid' }, 'Unexpected Strike': { feat: 'Quick Draw' },
    'Unkillable': { feat: 'Diehard' }, "Vigilante's Reflexes": { feat: 'Combat Reflexes' }, 'Vital Punishment': { feat: 'Vital Strike' }, 'Weapon Familiarity': { feat: [[8, WEAPON_FEAT('Weapon Focus')]] }, 'Whip of Vengeance': { feat: [[1, 'Whip Mastery'], [6, 'Improved Whip Mastery']] },
    'Ancestral Enlightenment': { fx: () => skillFx(skillsBy('Int').filter(s => /^Knowledge/.test(s) && ranksIn(s) > 0), '+4') }, 'Songbird': { cs: { add: ['Handle Animal'] } },
    "Shadow's Speed": { fx: n => `speed +${n >= 10 ? 20 : 10}` }, "Monkey's Paws": { fx: () => `speed:climb =${raceLand()}; skill:Escape Artist competence +4` }, 'Rooftop Infiltrator': { fx: () => `speed:climb =${5 * Math.floor(raceLand() / 10)}` },
    'Leap and Bound': { abil: [['Str', 'Acrobatics', 1]] },
  },
  'witch-hexes': { 'Cauldron': { feat: 'Brew Potion', fx: 'skill:Craft (alchemy) insight +4' }, 'Flight': { fx: 'skill:Swim racial +4' }, 'Iceplant': { fx: 'AC natural +2' } },
};
// the two skills a kineticist's primary element adds to the class skills (Skilled Kineticist)
/** Elemental overflow on CMD against being moved or tripped and on balance; it needs that much burn. */
const kinFooting = (n, where) => n < 3 ? '' : `cmd +${Math.floor(n / 3)} vs being moved or tripped ${where}, with that much burn; skill:Acrobatics +${Math.floor(n / 3)} when balancing ${where}, with that much burn`;
const kinSkills = () => { const e = kinElements()[0], r = e && (COPT.get('kineticist-elements') || []).find(x => lc(x.n) === e.el), m = r && /Class Skills: [^.]*? adds ([^.]+?) to (?:her|his|their) list/.exec(r.text || ''); return m ? m[1].split(' and ') : []; };

ALLOW.metamagic = { txt: 'metamagic feat', ok: f => (f.ft || []).includes('Metamagic') };
ALLOW.creation = { txt: 'item creation feat', ok: f => (f.ft || []).includes('Item Creation') };
ALLOW.style = { txt: 'style feat', ok: f => (f.ft || []).includes('Style') };

// put the rows on their records, once
const OPTION_KEYS = Object.fromEntries(Object.entries(OPTION_RULES).map(([grp, rows]) => [grp, new Map(Object.entries(rows).map(([n, r]) => [coptKey(n), r]))]));
const ruleKey = n => coptKey(n.replace(/\s*\(Unchained\)/, '').replace(/’/g, "'"));
const withOptionRule = (grp, rec) => { const r = OPTION_KEYS[grp].get(ruleKey(rec.n)); if (!r) return; const cs = r.cs && rec.cs ? { ...rec.cs, add: [...new Set([...(rec.cs.add || []), ...r.cs.add])] } : r.cs || rec.cs; Object.assign(rec, r, cs && { cs }); };
for (const grp of Object.keys(OPTION_RULES)) for (const rec of COPT.get(grp) || []) withOptionRule(grp, rec);
/** Options whose text only names their kind: masterful tricks come with mesmerist level 12, major amplifications with psychic level 11. */
const IS_MAJOR = /\bThis is a major amplification\b/;
for (const [grp, kind, min] of [['mesmerist-tricks', /\bThis is a masterful trick\b/, 12], ['psychic-phrenic-amplifications', IS_MAJOR, 11]]) for (const rec of COPT.get(grp) || []) if (!rec.min && kind.test(rec.text || '')) rec.min = min;
TEXT_OPTION_RULES.push((heading, rec) => { const grp = { Revelations: 'revelations', Hexes: 'spirit-hexes' }[heading]; if (grp) withOptionRule(grp, rec); });

/** Every pick a character holds, with its record: [{ cls, n (class level), k (level of the pick), key, id, r }]. */
/** Options an archetype gives by itself, without a pick: [class, archetype, class level, list, name]. */
const GIVEN_OPTIONS = [['Skald', 'Hidden Slaver Tribes Demon Dancer', 6, 'barbarian-rage-powers', 'Fiend Totem'], ['Skald', 'Hidden Slaver Tribes Demon Dancer', 9, 'barbarian-rage-powers', 'Fiend Totem, Greater'],
  ...[['Aquakinetcist', 2, 'Waterdancer'], ['Aquakinetcist', 2, 'Cold Adaptation'], ['Aquakinetcist', 6, 'Watersense'], ['Blood Kineticist', 8, 'Foe Throw'], ['Elemental Annihilator', 3, 'Extended Range'], ['Elemental Annihilator', 9, 'Extreme Range'],
    ['Elemental Ascetic', 1, 'Kinetic Fist'], ['Kinetic Knight', 1, 'Kinetic Blade'], ['Kinetic Knight', 3, 'Blade Rush'], ['Kinetic Knight', 5, 'Kinetic Whip'], ['Kinetic Knight', 9, 'Blade Whirlwind'], ['Kinetic Knight', 11, 'Whip Hurricane'],
    ['Leshykineticist', 6, 'Green Tongue'], ['Leshykineticist', 10, 'Green Tongue, Greater'], ['Kinetic Chirurgeon', 1, () => (kinElements(1)[0] || {}).el === 'wood' ? 'Wood Healer' : 'Kinetic Healer']].map(([arch, k, n]) => ['Kineticist', arch, k, 'kineticist-talents', n])];
const givenOptions = (cls, n) => GIVEN_OPTIONS.filter(([c, arch, k]) => c === cls && n >= k && hasArch(arch)).map(([, , k, grp, name]) => ({ cls, n, k, key: `given_${k}`, id: 'given', r: optionNamed(grp, typeof name === 'function' ? name() : name) }));
const classOptionsHeld = () => featureClasses().flatMap(([cls, n]) => [...choiceSlots(cls, n).map(s => ({ cls, n, k: s.k, key: s.key, id: s.sp.id, r: choiceRec(s.sp, choiceVal(s), s) })), ...givenOptions(cls, n)].filter(x => x.r));
const optionSrc = o => `${o.cls}: ${lc(o.r.n).replace(/\s*\((ex|su|sp)\)/g, '')}`;
/** What picks give only in a situation: [{ when, fx, src, vs, own }], for the switches (38-situations.js) and the sheet. */
const optionStates = () => classOptionsHeld().flatMap(o => (o.r.on || []).map(s => ({ when: s.when, fx: typeof s.fx === 'function' ? s.fx(o.n) : s.fx, src: optionSrc(o), vs: o.r.vs, own: o.r.own })));
/** Proficiencies picks give (profSources, 13-proficiency.js). */
const optionProfs = () => classOptionsHeld().filter(o => o.r.prof).map(o => profSource(optionSrc(o), o.r.prof));
/** The ability a pick uses for a skill: { a, src } or null (the better one when several apply). */
function optionAbilSwap(n, M) {
  let best = null;
  for (const o of classOptionsHeld()) for (const [a, l] of o.r.swap || []) { const list = l.split(', '); if ((list.includes(n) || (list.includes('Knowledge') && n.startsWith('Knowledge')) || list.includes(skillBase(n))) && M[a] > M[(best || { a: skillAbil(n) }).a]) best = { a, src: optionSrc(o) }; }
  return best;
}
/** Skills a pick lets stand in for others: [[skill, 'the others']]. */
const optionStandIns = () => classOptionsHeld().flatMap(o => o.r.stands || []);
/** Ability modifiers picks add to saves, initiative or skills, as effects. */
const optionAbilities = M => classOptionsHeld().flatMap(o => (o.r.abil || []).filter(([a, , at]) => o.n >= at && M[a] > 0 && o.id !== 'wspirit').flatMap(([a, to]) => bonusTargets(to).map(t => ({ t, type: 'untyped', v: M[a], src: `${optionSrc(o)} (${a})` }))));
/** The ability used in place of Dexterity for 'ac', 'ref' or 'cmd', where a pick allows it and it is better: { a, src }. */
function dexInstead(what, M) {
  if (what === 'ac' && levelsIn('Student of War') >= 2 && M.Int > M.Dex && (armorWorn() || shieldGear())) return { a: 'Int', src: 'Int (mind over metal)' };
  const o = classOptionsHeld().find(x => x.r.dex && x.r.dex.for.includes(what) && M[x.r.dex.a] > M.Dex);
  return o ? { a: o.r.dex.a, src: `${o.r.dex.a} (${lc(o.r.n)})` } : { a: 'Dex', src: 'Dex' };
}
/** Speed that depends on the armor worn: an oracle's Fleet (fastMovement, 31-speed.js). */
const optionSpeed = worn => classOptionsHeld().filter(o => o.r.fast && worn <= ARMOR_RANK[o.r.fast.armor]).map(o => ({ t: 'speed', v: o.r.fast.ft(o.n), type: o.r.fast.type, src: optionSrc(o) }));
const hasOption = (cls, name) => classOptionsHeld().some(o => o.cls === cls && coptKey(o.r.n) === coptKey(name));

/* Picks that bring a pick of another list: the second pick stands under the first ("Ranger Combat Style" -> which style).
   [class, id of the first pick, its option, { id, label, from | grp, once (one answer for all of them) }] */
const ROGUE_TALENT_FEATS = { 'combat trick': { feat: 'combat' }, 'feat': { feat: true }, 'weapon training': { feat: WEAPON_FEAT('Weapon Focus') }, 'finesse rogue': { feat: 'Weapon Finesse' }, 'firearm training': { feat: 'Exotic Weapon Proficiency (firearms)' } };
const optionList = (key, more) => { let l; return () => l || (l = (D.options[key] || []).map(r => Object.assign({}, r, more && more(r)))); };
const ROGUE_TALENTS = optionList('talent:Rogue', r => ROGUE_TALENT_FEATS[tkey(r.n)]);
const isAdvanced = r => (r.min || 1) >= 10;
/** The rogue talents a slayer may take. Unwitting Ally is an advanced one for a rogue, but the slayer's list names it as a normal one. */
const SLAYER_ROGUE_TALENTS = () => ROGUE_TALENTS().filter(r => !isAdvanced(r) || /^unwitting ally/i.test(r.n)).map(r => isAdvanced(r) ? { ...r, min: 1 } : r);
/** The options of a list that the first pick's own text names ("one of the following rogue talents: ..."), and all of a book it opens. */
const NAMED_OPTIONS = new Map(); // the lists are long and asked for on every redraw: read once per option and number of records
function namedOptions(grp, option, recs) {
  const key = `${grp}|${option}|${recs.length}`; if (!NAMED_OPTIONS.has(key)) NAMED_OPTIONS.set(key, readNamedOptions(grp, option, recs)); return NAMED_OPTIONS.get(key);
}
function readNamedOptions(grp, option, recs) {
  const text = String((optionNamed(grp, option) || {}).text || ''), book = /any rogue (?:advanced )?talents? from ([A-Z][\w ]+?)\./.exec(text), named = new Set(namesIn(text, recs.map(r => tkey(r.n))));
  return recs.filter(r => named.has(tkey(r.n)) || (book && String(r.text || '').slice(0, 60).includes(book[1])));
}
const SUB_PICKS = [
  ['Kineticist', 'utility', 'Skilled Kineticist, Greater', { id: 'kskill', once: true, label: 'Greater skilled kineticist: one more skill',
    from: () => D.classes.Kineticist.cskills.filter(k => !kinSkills().includes(k)).map(k => ({ n: k, text: '', fx: n => `skill:${k} +${halfLevel(n)}` })) }],
  // the skill of the trickster's seance boon: +1 and a class skill for the day. By plan: the first skill it names
  ['Medium', 'spirit', 'Trickster', { id: 'boon', once: true, label: 'Trickster seance boon: skill', from: () => allSkillNames().map(k => ({ n: k, text: '', fx: `skill:${k} +1`, says: 'Medium: trickster seance boon', cs: { add: [k] } })), plan: part => namesIn(part('^skills'), allSkillNames())[0] || 'Stealth' }],
  ['Slayer', 'talent', 'Ranger Combat Style', { id: 'style', once: true, from: optionList('style'), label: 'Ranger combat style' }],
  ['Slayer', 'talent', 'Rogue Talent', { id: 'rtalent', from: () => namedOptions('slayer-talents', 'Rogue Talent', SLAYER_ROGUE_TALENTS()), label: 'Rogue talent' }],
  ['Slayer', 'talent', 'Rogue and Ninja Advanced Talents', { id: 'atalent', from: () => namedOptions('slayer-talents', 'Rogue and Ninja Advanced Talents', ROGUE_TALENTS()), label: 'Advanced rogue talent' }],
  ['Investigator', 'talent', 'Rogue Talent', { id: 'rtalent', from: () => namedOptions('investigator-talents', 'Rogue Talent', ROGUE_TALENTS()), label: 'Rogue talent' }],
  ['Investigator', 'talent', 'Alchemist Discovery', { id: 'disc', from: () => [...namedOptions('investigator-talents', 'Alchemist Discovery', COPT.get('alchemist-discoveries') || []), ...(COPT.get('alchemist-annointings') || [])], label: 'Alchemist discovery' }],
  ['Vigilante', 'vig', 'Rogue Talent', { id: 'rtalent', from: () => ROGUE_TALENTS().filter(r => !isAdvanced(r)), label: 'Rogue talent' }],
  ['Vigilante', 'vig', 'Elemental Armor', { id: 'elArmor', names: ['cold', 'electricity', 'fire'], label: 'Elemental armor' }],
  ['Ninja', 'trick', 'Rogue Talent', { id: 'rtalent', from: () => ROGUE_TALENTS().filter(r => !isAdvanced(r)), label: 'Rogue talent' }],
  ['Ninja', 'trick', 'Advanced Talent', { id: 'atalent', from: () => ROGUE_TALENTS().filter(isAdvanced), label: 'Advanced rogue talent' }],
  ['Arcanist', 'exploit', 'Bloodline Development', { id: 'bloodline', from: optionList('bloodline'), label: 'Bloodline (bloodline development)' }],
  ['Arcanist', 'exploit', 'School Understanding', { id: 'school', from: optionList('school'), label: 'Arcane school (school understanding)' }],
  ['Arcanist', 'exploit', 'Arcane Discovery', { id: 'discovery', from: optionList('discovery'), label: 'Arcane discovery' }],
  ['Shaman', 'hex', 'Witch Hex', { id: 'witch', from: () => (COPT.get('witch-hexes') || []).filter(r => (r.min || 1) < 10), label: 'Witch hex' }],
  ...[['Hidden Consortium Agent', 'secret', 'arogue'], ['Rose Warden', 'technique', 'rtalent'], ['Rose Warden', 'technique2', 'rtalent2']].map(([c, id, sub]) => [c, id, 'Rogue Talent', { id: sub, from: () => ROGUE_TALENTS().filter(r => !isAdvanced(r)), lv: () => 20, label: 'Rogue talent' }]),
  ['Rose Warden', 'technique2', 'Advanced Rogue Talent', { id: 'atalent', from: () => ROGUE_TALENTS().filter(isAdvanced), lv: () => 20, label: 'Advanced rogue talent' }],
  ['Hidden Consortium Agent', 'secret', 'Vigilante Agent', { id: 'social', grp: 'vigilante-social-talents', lv: k => k + levelsIn('Vigilante'), label: 'Social talent' }],
];
const pickLevels = (cls, id, option) => Object.entries(((C.choices || {})[cls] || {})[id] || {}).filter(([, v]) => v && coptKey(v) === coptKey(option)).map(([k]) => parseInt(k, 10)).sort((a, b) => a - b);
const addSubPick = ([cls, id, option, sp]) => CLASS_CHOICES[cls].push(Object.assign({}, sp, { once: undefined, under: { id, option, once: !!sp.once }, at: () => { const l = pickLevels(cls, id, option); return sp.once ? l.slice(0, 1) : l; } }));
SUB_PICKS.forEach(addSubPick);
/** The slayer's combat style feats: one per time the talent is taken, from the style's lists for that level. */
function slayerStyleFeats(n) {
  const st = optFind('style', pickedFor('Slayer', 'style')[0]);
  return pickLevels('Slayer', 'talent', 'Ranger Combat Style').filter(k => k <= n).map((k, i) => ({ key: 'slstyle' + k, lvl: charLevelOf('Slayer', k), why: `Slayer ${k}: ranger combat style`,
    allow: st ? ALLOW.list(styleTiers(st).filter(t => t[0] <= [2, 6, 10][Math.min(i, 2)]).flatMap(t => t[1]), st.n.toLowerCase() + ' style feat') : ALLOW.combat, noPrereq: 'Prerequisites waived (combat style feat)' }));
}
