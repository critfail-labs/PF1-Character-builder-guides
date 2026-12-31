/* ---------- class choices: one card per class held, under the class levels table ----------
   A class's table names the levels where it picks something: "ninja trick", "rage power", "hex", "gun training"...
   CLASS_CHOICES says, for each class, which table feature is a pick and what it picks from. Every class the character
   holds gets one row per pick at the class level that grants it, so a multiclass character fills in each class's
   choices. This applies to every class, with or without a class module: hookAll (12-classes.js) adds the card, the
   to-do items, the checks and the skill substitutions from here after each module's own hooks. A module keeps the
   choices it calculates with (cleric domains, wizard school...); the picks listed here are the rest.
   Spec: { id, label, arch (only with this archetype),
           re (matched against each feature in the table row) | at (a class level, a list of them, or class level => list, for picks the table doesn't name; a level listed twice gives two picks),
           num (picks per level, default 1, or (table feature) => number: a grand discovery comes with two normal ones), once (only the first level that matches), count (re captures a running total, e.g. "Implements 3"),
           what it picks from, one of: grp (a D.class_opts group from builder-ref class-options, text unpacked on first
             read) · names (a fixed list, typed with a search list) · opts ([[value, label]]: a drop-down) ·
             from (slot => records [{ n, text?, min? }], e.g. animal companions, firearms, an oracle's revelations) · none of
             them: free text,
           fit ((record, slot) => bool: narrows the list for one pick, e.g. infusions of the kineticist's own elements;
             levels too low for an option's "min" are always left out), hide (slot => true: nothing to choose, no row),
           plan ((part, slot) => name: how Quick build finds this pick in a guide's plan when the name alone isn't enough),
           field (store in this top-level character field instead of C.choices, e.g. 'channel', 'deity'; one pick),
           given (class level => names of the same kind the class gives by itself, for options that require one),
           optional (not counted as a to-do), repl (the class feature an archetype may replace; the pick is hidden then),
           info(R, n, value, slot) (HTML for the "What it does" column, e.g. channel dice), vp (a versatile performance pick),
           sheet: false (the sheet shows it elsewhere), counted (the class module counts the uses of what it holds), under (the choice this one belongs to; it is shown indented below it: 66-nested-choices.js),
           lv (class level => the level an option's "min" is held against, for levels that stack with another class),
           eff (class level => the level the option's numbers count from), instead (66-options-archetype2.js),
           comp ('companion' | 'mount', or (value) => one of them: this pick gives an animal companion that uses the class
             level as its effective druid level, so the Companion tab shows its stat block; companionLevel below) }.
   Picks are stored in C.choices[class][id][class level] (a second pick at the same level: "<level>_2"). */
const CHANNEL_OPTS = [['positive', 'Positive: heals the living, harms undead'], ['negative', 'Negative: harms the living, heals undead']];
// An antipaladin's cruelties by the class level that opens them (the class text)
const CRUELTIES = [[3, 'Fatigued, Shaken, Sickened'], [6, 'Dazed, Diseased, Staggered'], [9, 'Cursed, Exhausted, Frightened, Nauseated, Poisoned'], [12, 'Blinded, Deafened, Paralyzed, Stunned']]
  .flatMap(([min, names]) => names.split(', ').map(n => ({ n, min, text: '' })));
// class levels where an archetype keeps gun training; one that is not named here and replaces it keeps none
const GUN_TRAINING = { 'Buccaneer': [13], 'Mysterious Stranger': [9, 13, 17], 'Gulch Gunner': [5] };
const gunTrainingAt = k => { const kept = Object.keys(GUN_TRAINING).filter(hasArch); return kept.length ? kept.every(a => GUN_TRAINING[a].includes(k)) : !replacedBy('gun training'); };
let firearmList = null; // the equipment never changes
const FIREARMS = () => firearmList || (firearmList = D.equipment.filter(e => W_IS.firearm(e) && /-Handed$/.test(e.cat)));
const CROSSBOWS = () => D.equipment.filter(e => W_IS.crossbow(e) && e.cat === 'Ranged');
const ZEN_BOWS = ['Composite longbow', 'Composite shortbow', 'Longbow', 'Shortbow'];
const ALL_WEAPONS = () => [...new Set(D.equipment.filter(e => /^weapons-/.test(e.g || '')).map(e => e.n))].sort();
const COMPANIONS = () => companionList(); // the animals the archetypes allow (36-archetype-bonds.js)
// A paladin's divine bond: the two core bonds, then the other bonds in the reference files (Agathion, Angelic, Archon)
const PALADIN_BONDS = () => [
  { n: 'Weapon', text: 'As a standard action, call a celestial spirit into your weapon for 1 minute per paladin level: +1 enhancement at 5th level (+1 more every three levels after) to spend on enhancement or weapon special abilities. Once per day at 5th level, one more time per day every four levels after.' },
  { n: 'Mount', text: 'An unusually intelligent, strong and loyal steed (usually a heavy horse, or a pony for a Small paladin) that serves as an animal companion using your paladin level as your effective druid level. From 11th level it can be called as a celestial creature for 1 minute per level.' },
  ...(COPT.get('paladin-divine-bonds') || [])];
// The taboos of the spirit picked on the Medium's spirit row (its "Taboos: Choose one: a; b; c" sentence)
const MEDIUM_TABOOS = () => {
  const sp = (((C.choices || {}).Medium || {}).spirit || {})['1']; const rec = sp && (COPT.get('medium-spirits') || []).find(r => coptKey(r.n) === coptKey(sp));
  const m = rec && /Taboos?:\s*(?:Choose one:\s*)?([^\n]+)/i.exec(rec.text || ''); if (!m) return [];
  return m[1].split(/;\s*/).map(t => t.trim().replace(/\.$/, '')).filter(Boolean).map(t => ({ n: t.charAt(0).toUpperCase() + t.slice(1), text: t }));
};
const DEITY = req => ({ id: 'deity', at: 1, field: 'deity', label: req ? 'Deity' : 'Deity (optional)', optional: !req, sheet: false, names: D.deities.map(d => d.n), info: () => deityText() }); // 66-deities.js
const VCHAN = at => ({ id: 'vchan', at, grp: 'cleric-variant-channeling', optional: true, repl: 'channel energy', label: 'Variant channeling (optional rule)',
  info: () => '<span class="pill p-house">ASK YOUR GM</span> Optional rule (Ultimate Magic): your channel adds a themed effect from your deity\'s portfolio, and heals or harms only half as much.' });
const ALIGNED_PICK = (p, re = /^aligned class$/i) => ({ id: 'aligned', re, once: true, from: () => alignedOptions(p), optional: true, label: 'Aligned class',
  info: (R, n) => alignedClass(p) ? `${esc(alignedClass(p))} features at level ${levelsIn(alignedClass(p))} (${ALIGNED[p](n)} from this class). Left blank, the class with the most levels counts.` : '' });
// "Only an avenger vigilante can select this talent": by the specialization picked (any, until one is); with an archetype in its place (zealot,
// warlock) neither, but for the two whose text says which talents stay open
const VIGILANTE_AS = [['Mounted Fury', 'Avenger'], ['Hidden Halfling Railroad Harvester', 'Stalker']];
const vigilanteMay = r => {
  const m = /\bOnly an? (avenger|stalker) vigilante/i.exec(r.text || ''); if (!m) return true;
  const as = VIGILANTE_AS.find(([arch]) => hasArch(arch)), sp = as ? as[1] : replacedBy('vigilante specialization') ? 'neither' : pickedFor('Vigilante', 'spec')[0]; return !sp || lc(sp) === lc(m[1]);
};
const ZEN_BOW = { id: 'bow', arch: 'Zen Archer', at: 2, names: ZEN_BOWS, label: 'Way of the bow: bow type', info: () => 'Weapon Focus with this bow, and Weapon Specialization from 6th level.' };
/** Archetypes with other levels for the shifter's aspects: [archetype, levels kept]. */
const OWN_ASPECTS = [['Weretouched', [1]], ['Feyform Shifter', []]]; // the only one it gains; the fey aspect comes first
/** A slayer takes Ranger Combat Style a second time from 6th level on, a third time from 10th on. */
const styleAgainAt = (r, s) => optionName(r.n) !== 'Ranger Combat Style' || s.k >= [2, 6, 10][Math.min(2, pickLevels('Slayer', 'talent', 'Ranger Combat Style').filter(k => k < s.k).length)];
const CLASS_CHOICES = {
  'Alchemist': [{ id: 'disc', re: /^(grand )?discovery$/i, num: f => /^grand/i.test(f) ? 3 : 1, fit: (r, s) => s.k < 20 || (s.key === '20') === (r.min === 20), grp: 'alchemist-discoveries', also: 'alchemist-annointings', label: 'Discovery' }],
  'Antipaladin': [DEITY(false), { id: 'cruelty', re: /^cruelty$/i, from: () => CRUELTIES, label: 'Cruelty' }, { id: 'boon', re: /^fiendish boon$/i, label: 'Fiendish boon', names: ['Fiendish servant', 'Weapon bond'] }],
  'Arcanist': [{ id: 'exploit', re: /^arcanist exploit$/i, grp: 'arcanist-exploits', label: 'Arcanist exploit' }],
  'Barbarian': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-rage-powers', label: 'Rage power' }],
  'Barbarian (Unchained)': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-unchained-rage-powers', label: 'Rage power' }],
  'Bloodrager': [{ id: 'bloodline', re: /^bloodline$/i, once: true, grp: 'bloodrager-bloodlines', label: 'Bloodline' }, ...RAGER_CHOICES, mutationChoice('Bloodrager')], // 39-bloodrager-bloodlines.js
  'Cavalier': [{ id: 'order', re: /^order$/i, once: true, grp: 'cavalier-orders', label: 'Order' }, { id: 'mount', re: /^mount$/i, once: true, hide: () => bondRules('Cavalier').some(r => r.at), repl: 'mount', from: COMPANIONS, field: 'comp.kind', comp: 'mount', label: 'Mount (horse, pony, camel... as the class allows)' }],
  'Cleric': [VCHAN(1)],
  ...PRESTIGE_CHOICES, // 35-prestige-choices.js
  'Evangelist': [...PRESTIGE_CHOICES.Evangelist, ALIGNED_PICK('Evangelist')], 'Hidden Name 195 Warden': [ALIGNED_PICK('Hidden Name 195 Warden')], 'Mortal Usher': [ALIGNED_PICK('Mortal Usher', /^mortal talents$/i)],
  'Gunslinger': [{ id: 'gun', re: /^gunsmith$/i, once: true, repl: 'gunsmith', hide: () => hasArch('Firebrand'), names: ['Blunderbuss', 'Musket', 'Pistol'], label: 'Starting firearm (gunsmith)' },
    { id: 'gun', arch: 'Firebrand', at: 1, names: ['Dragon pistol'], label: 'Starting firearm (gunsmith)' },
    { id: 'gt1', at: 1, hide: () => !gunsmithTraded(), from: FIREARMS, label: 'Gun training, 1st level (guns everywhere)', info: () => 'In place of gunsmith (Ultimate Combat pg. 135): Dex modifier on damage with this firearm type, counted on the Attacks table.' },
    { id: 'gt', re: /^gun training\b/i, hide: s => !gunTrainingAt(s.k), from: FIREARMS, label: 'Gun training: firearm type', info: () => 'Dex modifier on damage with this firearm type (counted on the Attacks table); misfire value rises by 2 instead of 4.' },
    { id: 'xbow', arch: 'Bolt Ace', at: [5, 9, 13, 17], from: CROSSBOWS, label: 'Crossbow training: crossbow type', info: () => 'Dex modifier on damage and +1 to the critical multiplier with this type (counted on the Attacks table).' },
    { id: 'tech', arch: 'Techslinger', at: [5, 9, 13, 17], label: 'Technic training: advanced firearm type', info: () => 'Dex modifier on damage with this type (counted on the Attacks table for an attack of the same name, such as Laser pistol). Harmful glitches of its timeworn versions don\'t happen.' }],
  'Fighter': [{ id: 'trench', arch: 'Trench Fighter', at: [3, 7, 11, 15], from: FIREARMS, label: 'Trench warfare: firearm type', info: () => 'Dex modifier on damage with this firearm type (counted on the Attacks table). +2 more AC behind partial, normal or improved cover.' },
    ...['Weapon Master', 'Steelbound Fighter'].map(arch => ({ id: 'own', arch, at: 1, names: ALL_WEAPONS(), label: 'Chosen weapon', info: () => 'The one weapon type this archetype is built on; its bonus is counted on the Attacks table.' })),
    { id: 'snipe', arch: 'Cavern Sniper', at: 5, names: ['Bows', 'Crossbows'], label: 'Sniper training: weapon group', info: () => 'Its bonus is counted on the Attacks table.' }],
  'Hunter': [{ id: 'comp', re: /^animal companion$/i, once: true, repl: 'animal companion', from: COMPANIONS, field: 'comp.kind', comp: 'companion', label: 'Animal companion' }],
  'Inquisitor': [DEITY(true), { id: 'domain', re: /^domain$/i, once: true, from: inquisitorDomains, plan: planDomain, label: 'Domain or inquisition' }],
  'Investigator': [{ id: 'talent', re: /^investigator talent$/i, grp: 'investigator-talents', label: 'Investigator talent' }],
  // elements, blasts and wild talents: 34-kineticist.js
  'Kineticist': [{ id: 'element', re: /^elemental focus$/i, once: true, grp: 'kineticist-elements', fit: isElement, plan: planElement, label: 'Elemental focus' },
    { id: 'blast', re: /^elemental focus$/i, once: true, from: blastChoices, hide: s => blastChoices(s).length < 2, plan: planBlast, under: { id: 'element' }, label: 'Simple blast' },
    { id: 'expanded', re: /^expanded element$/i, grp: 'kineticist-elements', fit: (r, s) => isElement(r) && expandedFits(r, s), why: () => 'only the primary element can be chosen at both 7th and 15th level', plan: planElement, label: 'Expanded element' },
    { id: 'blast2', re: /^expanded element$/i, from: blastChoices, hide: s => blastChoices(s).length < 2, plan: planBlast, under: { id: 'expanded' }, label: 'Simple blast (expanded element)' },
    { id: 'infusion', re: /^infusion$/i, grp: 'kineticist-talents', fit: talentFits('infusion'), lv: (k, s) => kineticLevel('Kineticist', k, s), label: 'Infusion' },
    { id: 'utility', re: /^utility wild talent$/i, grp: 'kineticist-talents', fit: talentFits('utility'), lv: (k, s) => kineticLevel('Kineticist', k, s), label: 'Utility wild talent' },
    { id: 'utility', re: /^expanded element$/i, hide: s => !elementAgain(s.k), grp: 'kineticist-talents', fit: (r, s) => r.el.includes(elementAgain(s.k)) && anyTalentFits(r, s), under: { id: 'expanded' }, label: 'Element talent (utility or infusion, for an element chosen again)' }],
  'Esoteric Knight': [...(PRESTIGE_CHOICES['Esoteric Knight'] || []), ...KNIGHT_TALENTS],
  'Legendary Samurai': LS_CHOICES, // 61-legendary-samurai.js
  'Magus': [{ id: 'arcana', re: /^magus arcana$/i, grp: 'magus-arcana', label: 'Magus arcana' },
    { id: 'mwt', arch: 'Myrmidarch', at: [6, 12, 18], names: Object.keys(WGROUPS).sort(), label: 'Weapon training: weapon group', info: () => 'As a fighter: +1 on attack and damage with the group, +1 more with each later group. Counted on the Attacks table.' }],
  'Mesmerist': [{ id: 'trick', re: /^mesmerist trick$/i, grp: 'mesmerist-tricks', label: 'Mesmerist trick' }, { id: 'stare', re: /^bold stare$/i, grp: 'mesmerist-stares', label: 'Bold stare' }],
  'Monk': [ZEN_BOW], 'Monk (Unchained)': [ZEN_BOW, { id: 'ki', re: /^ki power$/i, grp: 'monk-unchained-ki-powers', label: 'Ki power' }, { id: 'style', re: /^style strikes?( \(1\/round\))?$/i, grp: 'monk-unchained-style-strikes', label: 'Style strike' }],
  'Ninja': [{ id: 'trick', re: /^ninja trick$/i, grp: 'ninja-tricks', label: 'Ninja trick' }],
  'Occultist': [{ id: 'impl', re: /^implements (\d+)$/i, count: true, grp: 'occultist-implements', hide: noImplement, fit: (r, s) => panoplyFits(r, s) && firstSchoolFits(r, s), plan: planSchool, label: 'Implement school' },
    { id: 'focus', re: /^focus powers?$/i, repl: 'focus powers', from: focusPowers, label: 'Focus power (from your implement schools)' }],
  'Oracle': [{ id: 'mystery', re: /^mystery$/i, once: true, grp: 'oracle-mysteries', label: 'Mystery' }, { id: 'curse', re: /^oracle.s curse$/i, once: true, grp: 'oracle-curses', label: 'Curse' },
    { id: 'rev', comp: v => ({ 'Bonded Mount': 'mount', 'Primal Companion': 'companion' })[v], re: /^revelation$/i, from: revelations, label: 'Revelation (from your mystery)' }],
  'Medium': [{ id: 'mind', arch: 'Hidden Name 90 Spirit Channeler', at: 1, opts: [['Cha', 'Charisma'], ['Wis', 'Wisdom']], label: 'Mind and soul: ability for your medium class', info: (R, n, v) => `Your medium spells and class abilities use ${v === 'Wis' ? 'Wisdom' : 'Charisma'}${v ? '' : ' until you choose'}. The choice is permanent.` },
    { id: 'spirit', at: 1, grp: 'medium-spirits', optional: true, plan: planLegend, label: 'Spirit you usually channel (optional: you pick one each day)' },
    { id: 'taboo', at: 1, optional: true, under: { id: 'spirit' }, from: MEDIUM_TABOOS, label: 'Taboo you accept (optional, from that spirit)',
      info: () => (C.choices?.Medium?.spirit?.['1'] ? '' : 'Pick the spirit first: its taboos are listed then.') }],
  'Paladin': [DEITY(false), { id: 'mercy', re: /^mercy$/i, grp: 'paladin-mercies', label: 'Mercy' }, { id: 'bond', re: /^divine bond$/i, once: true, hide: () => !!replacedBy('divine bond'), from: () => PALADIN_BONDS().filter(r => !bondOnly('Paladin').length || bondOnly('Paladin').includes(r.n)), comp: v => /^mount$/i.test(v) && 'mount', label: 'Divine bond' }],
  'Psychic': [{ id: 'disc', re: /^psychic discipline$/i, once: true, grp: 'psychic-disciplines', label: 'Psychic discipline' }, { id: 'amp', re: /^phrenic amplification$/i, grp: 'psychic-phrenic-amplifications', also: 'psychic-psi-tech', label: 'Phrenic amplification' }],
  'Samurai': [{ id: 'order', re: /^order$/i, once: true, grp: 'cavalier-orders', label: 'Order' }, { id: 'mount', re: /^mount$/i, once: true, repl: 'mount', from: COMPANIONS, field: 'comp.kind', comp: 'mount', label: 'Mount (horse or pony, as the class allows)' }],
  'Shaman': [{ id: 'spirit', re: /^spirit$/i, once: true, grp: 'shaman-spirits', label: 'Spirit' }, { id: 'animal', re: /^spirit animal$/i, once: true, repl: 'spirit animal', hide: () => !!replacedBy('familiar'), grp: 'familiar-wizard-familiars', label: 'Spirit animal (familiar)' },
    { id: 'hex', re: /^hex$/i, hide: () => hasArch('Unsworn Shaman'), from: shamanHexes, label: 'Hex' },
    { id: 'hex', arch: 'Unsworn Shaman', at: [1, 4, 8, 12, 16, 20], from: minorSpiritHexes, label: 'Minor spirit hex (shaman or witch, chosen anew each day)' },
    { id: 'wspirit', at: () => spiritLevels(), optional: true, repl: 'wandering spirit', from: () => (COPT.get('shaman-spirits') || []).filter(r => coptKey(r.n) !== coptKey(pickedFor('Shaman', 'spirit')[0] || '')), label: 'Wandering spirit (optional: you pick one each day)' },
    { id: 'whex', at: [6, 14], optional: true, repl: 'wandering hex', from: wanderingHexes, label: 'Wandering hex (optional: from either spirit, each day)' }],
  'Shifter': [{ id: 'aspect', re: /^(shifter|second|third|fourth) aspect$/i, grp: 'shifter-aspects', label: 'Aspect', hide: s => { const own = OWN_ASPECTS.find(([arch]) => hasArch(arch)); return !!own && !own[1].includes(s.k); } },
    { id: 'aspect', arch: 'Feyform Shifter', at: [9, 14, 20], grp: 'shifter-aspects', label: 'Animal aspect' }],
  'Skald': [{ id: 'rage', re: /^rage power$/i, grp: 'barbarian-rage-powers', label: 'Rage power' },
    { id: 'vp', re: /^versatile performance$/i, repl: 'versatile performance', vp: true, opts: ['oratory', 'percussion', 'sing', 'string', 'wind'].map(k => PERFORM_TYPES[k]).map(p => [p, p]), label: 'Versatile performance',
      info: (R, n, v) => v ? `Uses your ${esc(v)} bonus for ${esc(vpSkills(v).join(', '))} when higher.` : '' }],
  'Sorcerer': SORCERER_CHOICES, 'Wizard': WIZARD_CHOICES, // 35-bloodlines.js
  'Slayer': [{ id: 'talent', re: /^slayer talent$/i, grp: 'slayer-talents', label: 'Slayer talent', fit: styleAgainAt }],
  'Spiritualist': [{ id: 'phantom', re: /^phantom$/i, once: true, grp: 'phantom-focus', label: 'Phantom emotional focus' }],
  'Summoner': [{ id: 'form', re: /^eidolon$/i, once: true, grp: 'eidolon-base-forms', label: 'Eidolon base form' }],
  'Summoner (Unchained)': [{ id: 'sub', re: /^eidolon$/i, once: true, grp: 'eidolon-unchained-subtypes', fit: eidolonSubtypeFits, why: rec => eidolonAlignFits(rec) ? '' : 'its alignment is more than one step from yours', label: 'Eidolon subtype' }, { id: 'form', re: /^eidolon$/i, once: true, grp: 'eidolon-unchained-base-forms', fit: eidolonFormFits, label: 'Eidolon base form' }],
  'Vigilante': [{ id: 'spec', re: /^vigilante specialization$/i, once: true, names: ['Avenger', 'Stalker'], label: 'Specialization' },
    { id: 'social', re: /^social talent$/i, grp: 'vigilante-talents', fit: r => r.social, label: 'Social talent' }, { id: 'vig', re: /^vigilante talent$/i, grp: 'vigilante-talents', fit: r => !r.social && vigilanteMay(r), label: 'Vigilante talent' }],
  'Warpriest': [{ id: 'channel', re: /^channel energy$/i, once: true, field: 'channel', repl: 'channel energy', opts: CHANNEL_OPTS, label: 'Channel energy',
      info: (R, n) => { const w = R.warpriest; return w && w.chan ? `${w.fdice}d6 in a 30-ft burst, Will DC ${w.dc} for half. Costs 2 fervor (${w.chan}/day). Good or good-deity warpriests channel positive, evil ones negative; neutral ones pick (and match cure or inflict casting).` : ''; } },
    VCHAN(4)],
  'Witch': [{ id: 'patron', at: 1, from: witchPatrons, repl: 'patron', label: 'Patron' }, { id: 'item', arch: 'Bonded Witch', at: 1, from: () => BONDED_ITEMS, label: 'Bonded item', info: (R, n, v) => bondedSpellsText(v, n) }, { id: 'familiar', re: /^witch.s familiar$/i, once: true, repl: "witch's familiar", grp: 'familiar-wizard-familiars', label: 'Familiar' },
    { id: 'hex', re: /^hex$/i, grp: 'witch-hexes', also: 'alchemist-annointings', fit: witchHexFits, label: 'Hex' }]
};
// the companion or mount an archetype gives a class that has none, or gives earlier (BOND_RULES, 36-archetype-bonds.js)
for (const r of BOND_RULES) if (r.at) for (const cls of CLASSES_OF(r.cls)) (CLASS_CHOICES[cls] = CLASS_CHOICES[cls] || []).push({ id: r.kind || 'comp', arch: r.arch, at: r.at, optional: !!r.optional, from: COMPANIONS, field: 'comp.kind', comp: r.kind || 'companion',
  label: r.kind ? 'Mount' : 'Animal companion', info: () => `${r.what ? esc(cap(r.what)) + '. ' : ''}Its numbers are on the Companion tab.` });
for (const s of ARCH_SPELL_CHOICES) for (const cls of CLASSES_OF(s.cls)) (CLASS_CHOICES[cls] = CLASS_CHOICES[cls] || []).push(s); // domains, patrons and spells of archetypes (14-archetype-spells.js)
const COPT = (() => { const m = new Map(); for (const r of D.class_opts || []) { if (!m.has(r.grp)) m.set(r.grp, []); m.get(r.grp).push(r); } return m; })();
const COPT_KEYS = new Map(); // read many times per redraw: worked out once per name
const coptKey = n => { let k = COPT_KEYS.get(n); if (k == null) COPT_KEYS.set(n, k = lc(n).replace(/\\\*$/, '').replace(/\s*\((ex|su|sp)\)/g, '').trim()); return k; };
// the records a spec picks from ([] for free text), and those of them one pick may take (level, element, kind...)
// sp.more: options the character's archetypes add (66-options-archetype.js)
const choiceRecs = (sp, s) => { const x = sp.more && sp.more(s && s.k); return !x ? classRecs(sp, s) : x.only ? x.recs : [...classRecs(sp, s), ...x.recs]; };
const classRecs = (sp, s) => sp.from ? sp.from(s) : sp.names ? sp.names.map(n => ({ n })) : sp.opts ? sp.opts.map(([n]) => ({ n })) : sp.grp ? [...(COPT.get(sp.grp) || []), ...(sp.also ? COPT.get(sp.also) || [] : [])] : []; // also: a second list whose options may be taken in place of the first's
const minLevel = s => s.sp.lv ? s.sp.lv(s.k, s) : s.k; // the level an option's "min" is held against
/** A domain can be taken at once: the level in its record is that of its second power. */
const optionLevel = r => /-domains$/.test(r.grp || '') ? 1 : r.min || 1;
const choiceOptions = s => choiceRecs(s.sp, s).filter(r => optionLevel(r) <= minLevel(s) && techFits(r) && (!s.sp.fit || s.sp.fit(r, s)));
const choiceRec = (sp, n, s) => { if (!n) return null; const k = coptKey(n); return choiceRecs(sp, s).find(r => coptKey(r.n) === k) || null; };
// the class option group a record's rules text opens from ('' = it has no window of its own)
const hasList = sp => !!(sp.grp || sp.names || sp.from || sp.opts);
// every pick a class has up to class level n: [{ sp, cls, k (class level), key (storage key), path }]
/** Feats that give one more pick of a class choice: [feat, choice id, classes that may have it (the first one held gets the pick), what differs from the class's own pick (or class => that)]. */
const EXTRA_PICKS = [
  ['Extra Hex', 'hex', ['Witch', 'Shaman', 'Bard', 'Wizard'], cls => cls === 'Shaman' ? { label: 'Extra hex (from your own spirit)', from: ownSpiritHexes, more: null } : null], ['Extra Discovery', 'disc', ['Alchemist', 'Fighter', 'Brawler']], ['Extra Revelation', 'rev', ['Oracle', 'Inquisitor']],
  ['Extra Arcanist Exploit', 'exploit', ['Arcanist', 'Wizard']], ['Extra Arcana', 'arcana', ['Magus']], ['Extra Rage Power', 'rage', ['Barbarian', 'Barbarian (Unchained)', 'Skald', 'Ranger', 'Spiritualist', 'Summoner']],
  ['Extra Slayer Talent', 'talent', ['Slayer']], ['Extra Investigator Talent', 'talent', ['Investigator']], ['Extra Mercy', 'mercy', ['Paladin']], ['Extra Amplification', 'amp', ['Psychic', 'Investigator'], { fit: r => !IS_MAJOR.test(r.text || ''), why: () => 'the feat gives no major amplification' }],
  ['Extra Focus Power', 'focus', ['Occultist', 'Vigilante', 'Inquisitor']], ['Extra Ninja Trick', 'trick', ['Ninja']], ['Extra Wild Talent', 'utility', ['Kineticist'], { label: 'Wild talent (utility or infusion)', fit: extraTalentFits }],
];
/** The picks those feats add to a class's slots: at the class level the character has where the feat stands. */
function extraPickSlots(cls, n, slots) {
  return EXTRA_PICKS.flatMap(([feat, id, classes, own]) => {
    if (classes.find(c => levelsIn(c) && (CLASS_CHOICES[c] || []).some(sp => sp.id === id && (!sp.arch || hasArch(sp.arch)))) !== cls) return [];
    const like = slots.find(s => s.sp.id === id); if (!like) return [];
    return featsStored(feat).map((f, i) => { const k = Math.max(like.k, levelsIn(cls, f.lvl)), key = `${k}_x${i + 1}`; const differs = typeof own === 'function' ? own(cls) : own; return { sp: differs ? Object.assign({}, like.sp, differs) : like.sp, cls, k, lvl: f.lvl, key, path: `choices.${cls}.${id}.${key}`, feat, stored: f.n }; }).filter(s => s.k <= n);
  });
}
function choiceSlots(cls, n) {
  const out = [];
  for (const sp of CLASS_CHOICES[cls] || []) {
    if ((sp.repl && replacedBy(sp.repl)) || (sp.arch && !hasArch(sp.arch))) continue;
    const add = (k, i) => { const key = i ? `${k}_${i + 1}` : String(k); const s = { sp, cls, k, key, path: sp.field || `choices.${cls}.${sp.id}.${key}` }; if (!sp.hide || !sp.hide(s)) out.push(s); };
    if (sp.at) { const seen = {}; for (const k of [].concat(typeof sp.at === 'function' ? sp.at(n) : sp.at)) if (n >= k && !(sp.repl && takenAt(cls, sp.repl, k))) for (let i = 0; i < (sp.num || 1); i++) { seen[k] = (seen[k] || 0) + 1; add(k, seen[k] - 1); } continue; }
    let prev = 0, done = false;
    for (let k = 1; k <= n && !done; k++) for (const f of rowFeatures(cls, k, true)) {
      const m = sp.re.exec(f); if (!m) continue;
      const cnt = sp.count ? Math.max(0, +m[1] - prev) : (typeof sp.num === 'function' ? sp.num(f) : sp.num) || 1; if (sp.count) prev = +m[1];
      if (!takenAt(cls, f, k)) for (let i = 0; i < cnt; i++) add(k, i);
      if (sp.once || sp.field) { done = true; break; }
    }
  }
  return [...byClassLevel(out), ...extraPickSlots(cls, n, out)];
}
/** Picks of one kind that come from two rows (a dual-cursed oracle's revelations) in the order they are taken; every other row stays where it is. */
function byClassLevel(slots) {
  const kinds = new Map(); for (const s of slots) { const k = kinds.get(s.sp.id); if (k) k.push(s); else kinds.set(s.sp.id, [s]); }
  for (const l of kinds.values()) if (l.some((s, i) => i && s.k < l[i - 1].k)) l.sort((a, b) => a.k - b.k); else l.length = 0;
  return slots.map(s => kinds.get(s.sp.id).length ? kinds.get(s.sp.id).shift() : s);
}
/* A build path names its one-time picks from a fixed list in its text ("Avenger specialization", "Order of the Lion"):
   fill those in when the path loads (fromBuildPath), so numbers that depend on them (avenger BAB) are right at once. */
function choicesFromPath(c, text) {
  for (const cls of new Set(plannedClasses(c))) for (const sp of CLASS_CHOICES[cls] || []) {
    if (!sp.once || !sp.names || sp.field) continue;
    const hit = sp.names.filter(n => new RegExp('\\b' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b', 'i').test(text)); if (hit.length !== 1) continue;
    const slot = withChar(c, () => choiceSlots(cls, 20)).find(x => x.sp === sp);
    if (slot) { ((c.choices = c.choices || {})[cls] = c.choices[cls] || {}); (c.choices[cls][sp.id] = c.choices[cls][sp.id] || {})[slot.key] = hit[0]; }
  }
}
const choiceVal = s => s.sp.field ? (get(s.sp.field) || '') : ((((C.choices || {})[s.cls] || {})[s.sp.id]) || {})[s.key] || '';
const choiceGrp = rec => rec && COPT.has(rec.grp) ? rec.grp : '';
/** Every pick made: { cls, k (class level), depth (1 = belongs to the pick before it), label, n, rec, grp }, and held (66-module-picks.js) for a class module's own. */
function choicePicks() {
  const out = hookAll('chosen', (f, n, cls) => f(n).map(p => Object.assign({ cls, grp: '' }, p))).flat(); for (const [cls, n] of pickClasses()) for (const { s, depth } of nestSlots(choiceSlots(cls, n))) { const v = choiceVal(s); if (v && s.sp.sheet !== false) out.push({ cls, k: s.k, depth, counted: !!s.sp.counted, label: s.sp.label.replace(/\s*\(.*\)$/, ''), n: s.sp.opts ? ((s.sp.opts.find(o => o[0] === v) || [v, v])[1].split(':')[0]) : v, rec: choiceRec(s.sp, v, s), grp: choiceGrp(choiceRec(s.sp, v, s)) }); }
  return out;
}
function choiceCard(cls, n, R) {
  const slots = choiceSlots(cls, n); if (!slots.length) return '';
  // one search list per different set of options (the picks of one level often share theirs)
  const lists = new Map(), listOf = s => { const opts = choiceOptions(s), key = opts.map(r => r.n).join('|'); if (!lists.has(key)) lists.set(key, { id: `co-${lc(cls).replace(/\W+/g, '')}-${lists.size}`, opts }); return lists.get(key).id; };
  let h = `<div class="card"><h2>${esc(cls)}: class choices</h2><table class="picks"><tr><th class="n">${esc(cls)} lvl</th><th>Choice</th><th>Pick</th><th>What it does</th></tr>`;
  for (const row of nestSlots(slots)) {
    const s = row.s, v = choiceVal(s), rec = choiceRec(s.sp, v, s), lvl = charLevelOf(cls, s.k);
    const pick = s.sp.opts ? sel(s.path, [["", "—"], ...s.sp.opts], "style=\"max-width:320px\"")
      : `<input ${hasList(s.sp) ? `list="${listOf(s)}"` : ''} data-p="${esc(s.path)}" value="${esc(v)}" style="width:220px" placeholder="${esc(hasList(s.sp) ? s.sp.label.replace(/\s*\(.*\)$/, '') + '…' : 'Type its name')}">`;
    const what = s.sp.opts ? '' : rec ? `${abilityFold(rec.n, rec.text, '', rec)}${choiceProblem(s, rec) ? ` <span class="warn">${esc(choiceProblem(s, rec))}</span>` : ''}`
      : v && (s.sp.grp || s.sp.from) && !s.sp.optional ? '<span class="warn">not found in the reference files</span>' : '';
    const info = (s.sp.info ? s.sp.info(R, n, v, s) : '') || (!v && hasList(s.sp) && !s.sp.opts && !choiceOptions(s).length ? '<span class="mut">Nothing to pick from yet: this list fills with an earlier pick or another alignment.</span>' : '');
    h += `<tr${row.depth ? ' class="subpick"' : ''}><td class="n">${s.k} <span class="small mut">(char ${lvl})</span></td><td class="small">${subLabel(row, esc(s.sp.label))}${s.feat ? ` <span class="mut">(${esc(s.feat)})</span>` : ''}</td><td>${pick}</td><td class="small">${[what, info, keepsNote(row)].filter(Boolean).join(' ')}</td></tr>`;
  }
  for (const [key, { id, opts }] of lists) datalist(id, key, () => opts.map(r => `<option value="${esc(r.n.replace(/\s*\((Ex|Su|Sp)\)/g, ''))}"></option>`).join(''));
  const open = slots.some(s => !s.sp.optional && !choiceVal(s));
  return h + `</table>${open && !plainMode() ? '<div class="row"><button class="btn" data-act="quickPicks" title="Fills every open class choice from your guide: what your build path names, then the best rated. Undo replace takes it back.">Fill the open choices for me</button></div>' : ''}
    <p class="hint">Each row is a pick your ${esc(cls)} levels give, at the class level that grants it. The list holds what that level may take. Type to search; click a name in the last column to read its rules. Rows marked optional can stay blank.</p></div>`;
}
// what is wrong with an option in this pick ('' = nothing)
const choiceProblem = (s, rec) => optionLevel(rec) > minLevel(s) ? `needs ${s.cls} level ${rec.min}` : s.sp.fit && !s.sp.fit(rec, s) ? (s.sp.why && s.sp.why(rec)) || 'not one of the options for this pick' : '';
function choiceTodo(cls, n) {
  const by = new Map(); for (const s of choiceSlots(cls, n)) { if (s.sp.optional) continue; const id = s.sp.id; if (!by.has(id)) by.set(id, { sp: s.sp, all: [], miss: [] }); const g = by.get(id); g.all.push(s); if (!choiceVal(s)) g.miss.push(s); }
  return [...by.values()].map(g => ({ tab: 'class', t: `${cls}: ${g.sp.label.replace(/\s*\(.*\)$/, '').toLowerCase()} (${g.all.length - g.miss.length} of ${g.all.length})`, done: !g.miss.length, focus: g.miss.length ? `[data-p="${CSS.escape(g.miss[0].path)}"]` : null }));
}
function choiceOpen(cls, n, O) {
  if (cls === 'Inquisitor') deityOpen(cls, pickedFor(cls, 'domain').filter(d => domainRec(d)), O); // 66-deities.js; inquisitions come from any deity
  if (cls === 'Occultist') schoolOpen(O); // 14-casting-archetypes.js
  for (const s of choiceSlots(cls, n)) {
    const v = choiceVal(s); if (!v || !(s.sp.grp || s.sp.from) || s.sp.field) continue; const rec = choiceRec(s.sp, v, s);
    if (!rec) O.push({ id: 'copt:' + s.path, label: 'CHECK', title: `${cls} ${s.sp.label.toLowerCase()} not found: ${v}`, body: 'Not in the reference files. Check the spelling or record a ruling.' });
    else if (choiceProblem(s, rec)) O.push({ id: 'coptmin:' + s.path, label: 'CHECK', bad: true, title: `${rec.n}: ${choiceProblem(s, rec)}`, body: `Picked at ${cls} level ${s.k} as ${lc(s.sp.label)}. Choose something else there${rec.min > minLevel(s) ? ', or move it to a later pick' : ''}.` });
  }
}
/* Versatile performance: each chosen Perform skill stands in for its associated skills when its total is higher.
   Shared by the bard module (C.vp) and versatile performance picks here (skald). */
function vpApply(R, perf) {
  if (perf) skillStandsIn(R, perf, [...vpSkills(perf), ...expandedVersatility(perf)]);
}
/** One skill's bonus counts for others when it is higher (R.vpSub). */
function skillStandsIn(R, perf, skills) {
  if (R.skill[perf]) for (const s of skills) { const cur = R.vpSub[s]; if (!cur || R.skill[perf].total > cur.v) R.vpSub[s] = { v: R.skill[perf].total, perf }; }
}
// 'companion' or 'mount' when the class's picks up to level n give an animal companion (Hunter, Cavalier/Samurai mount,
// a paladin's divine bond mount), else ''. Hunter, cavalier and paladin mounts use the class level as druid level.
function choiceComp(cls, n) {
  for (const s of choiceSlots(cls, n)) { const c = s.sp.comp; if (!c) continue; const k = typeof c === 'function' ? c(choiceVal(s)) : c; if (k) return k; }
  return '';
}
function choiceSkills(cls, n, R) { for (const s of choiceSlots(cls, n)) if (s.sp.vp) vpApply(R, choiceVal(s)); }
// the hooks hookAll adds for every class held (12-classes.js)
/* What picks give besides their text: class skills (cs, read by 18-class-skills.js) and bonus spells (sp, { spell level:
   name }), both read from the rules text by build_data.py. An archetype's own list (sp) takes the place of the choice's
   at the levels it names. A kineticist's expanded element gives no class skills. */
const choicesHeld = (cls, n) => choiceSlots(cls, n).filter(s => s.sp.id !== 'expanded').map(s => choiceRec(s.sp, choiceVal(s), s)).filter(Boolean);
// the class level that gives the bonus spell of spell level s; repl: the feature name an archetype replaces them by
const BONUS_SPELLS = {
  'Oracle': { from: 'mystery', at: s => 2 * s }, 'Witch': { from: 'patron', at: s => 2 * s, repl: 'patron' }, 'Psychic': { from: 'disc', label: 'Discipline', at: s => s === 1 ? 1 : 2 * s, repl: 'discipline spells' },
  'Bloodrager': { from: 'bloodline', at: s => 3 * s + 4, repl: 'bloodline spell' }, 'Magus': { from: 'bloodline', at: s => s <= 4 ? 2 * s + 5 : 99 }, // an eldritch scion's
};
const bonusSpellLabel = cls => cls === 'Sorcerer' ? 'Bloodline' : (BONUS_SPELLS[cls] || {}).label || cap((BONUS_SPELLS[cls] || { from: 'bonus' }).from);
const archetypeSpells = cls => Object.assign({}, ...C.archetypes.map(a => ARCH.get(lc(a))).filter(a => a && a.sp && archClassOf(a) === cls).map(a => a.sp));
const pickedSpells = (cls, id) => Object.assign({}, ...choiceSlots(cls, 1).concat(choiceSlots(cls, 20)).filter(s => s.sp.id === id).map(s => (choiceRec(s.sp, choiceVal(s), s) || {}).sp || {}));
function choiceSpells(cls, n) {
  const b = BONUS_SPELLS[cls]; if (!b) return {};
  const all = Object.assign(b.repl && replacedBy(b.repl) ? {} : cls === 'Bloodrager' && isCrossRager() ? ragerSpells() : pickedSpells(cls, b.from), archetypeSpells(cls));
  return Object.fromEntries(Object.entries(all).filter(([s]) => n >= b.at(+s) + famSpellDelay(cls) && !(b.repl && takenAt(cls, b.repl, b.at(+s)))));
}
/* Spirit magic (shaman): one extra slot of each spell level, for a spell of the spirit (from 4th level also the
   wandering spirit, chosen each day). */
const spiritSpells = () => { const own = archetypeSpells('Shaman'); return Object.keys(own).length ? own : pickedSpells('Shaman', 'spirit'); };
/** Class levels that give a wandering spirit: an unsworn shaman has two, in place of a spirit of her own. */
const spiritLevels = () => hasArch('Unsworn Shaman') ? [2, 6] : [4];
const wanderingSpirits = (n = levelsIn('Shaman')) => replacedBy('wandering spirit') ? [] : spiritLevels().filter(k => k <= n).map(k => [k, (((C.choices || {}).Shaman || {}).wspirit || {})[k]]).filter(x => x[1]);
/** Where the spells for a caster's extra slots come from: [[{ n }, { spell level: name }]]. */
function slotSpells(K) {
  if (!K.domainSlots || K.slotLabel === 'school') return [];
  if (K.slotLabel === 'spirit magic') { const s = (choicesHeld('Shaman', 1).find(r => r.grp === 'shaman-spirits') || {}).n; const own = [{ n: s || 'Spirit' }, spiritSpells()];
    return [...(s || !hasArch('Unsworn Shaman') ? [own] : []), ...wanderingSpirits().map(([, w]) => [{ n: `${w.replace(/ Spirit$/, '')} (wandering)` }, (optionNamed('shaman-spirits', w) || {}).sp || {}])]; }
  if (K.SB && K.SB.slotFrom) return K.SB.slotFrom;
  return domainsOf(K.ci ? K.ci.cls : '').map(d => [d, domainSpellsOf(d)]);
}
/** What picks add to the numbers (fx of their records: 66-option-effects.js, 35-prestige-choices.js) and the feats they give. */
function choiceEffects(cls, n) {
  return choiceSlots(cls, n).flatMap(s => { const r = choiceRec(s.sp, choiceVal(s), s); if (!r || !r.fx) return [];
    return parseEffects(typeof r.fx === 'function' ? r.fx(s.sp.eff ? s.sp.eff(n) : n, cls, s.sp.id, s.k) : r.fx, r.says || `${cls}: ${lc(r.n)}`).map(e => Object.assign(e, r.vs && { vs: r.vs }, r.own && { own: true })); });
}
// one feat a record gives: its name, an ALLOW key, a list of names to pick from (ONE_OF) or true (any feat)
const featOfPick = f => f === true ? {} : f.names ? { allow: ALLOW.list(f.names, f.txt) } : ALLOW[f] ? { allow: ALLOW[f] } : { fixed: f };
function choiceFeats(cls, n) {
  const out = choiceSlots(cls, n).flatMap(s => { const r = choiceRec(s.sp, choiceVal(s), s); if (!r || !r.feat) return [];
    return (Array.isArray(r.feat) ? r.feat : [[1, r.feat]]).map(([at, f], i) => { const k = Math.max(s.k, at); return k > n ? null
      : Object.assign({ key: `cc${lc(cls).replace(/\W+/g, '')}_${s.sp.id}${s.key}${i ? '_f' + (i + 1) : ''}`, lvl: charLevelOf(cls, k), why: `${cls} ${k}: ${lc(r.n)}` }, featOfPick(f), r.free && { noPrereq: 'Prerequisites waived' }, r.qual && { qual: r.qual(k) }); }).filter(Boolean); });
  return cls === 'Slayer' ? [...out, ...slayerStyleFeats(n)] : out;
}
const CHOICE_HOOKS = {
  effects: c => n => choiceEffects(c, n),
  featSlots: c => n => choiceFeats(c, n),
  bonusKnown: c => (R, n) => Object.fromEntries(Object.entries(choiceSpells(c, n)).filter(([s]) => R.spd[s] != null)),
  calc: c => R => { if (c === 'Shaman' && !replacedBy('spirit magic') && !(hasArch('Unsworn Shaman') && levelsIn(c) < 2)) { R.domainSlots = true; R.slotLabel = 'spirit magic'; } },
  classCard: c => (R, n) => choiceCard(c, n, R) + familiarCard(c, R) + petBlockCard(c, n) + evoCard(c, n) + petFeatCard(c, n) + servantCard(c) + (c !== 'Druid' && (wildSource() || {}).cls === c ? wildShapeCard(R) : ''), // 75-familiar-view.js, 75-pet-view.js, 67-eidolon.js
  todo: c => (R, n) => [...choiceTodo(c, n), ...familiarTodo(c), ...evoTodo(c, n), ...servantTodo(c)],
  open: c => (R, O, n) => { choiceOpen(c, n, O); familiarOpen(c, O); evoOpen(c, n, O); },
  resources: c => (R, n) => c === 'Witch' ? bondedResource(n) : [],
  afterSkills: c => (R, n) => choiceSkills(c, n, R),
  companionLevel: c => n => { const g = bondGiven(c, n); if (g) return compShare(g.lv(n)); return choiceComp(c, n) || (c === 'Spiritualist' && C.archetypes.includes('Totem Spiritualist')) ? n : 0; }, // a totem spiritualist's phantom animal is an animal companion
};
