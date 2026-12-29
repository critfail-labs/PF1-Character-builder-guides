/* ---------- what the master gives an animal companion or mount ----------
   A paladin's mount becomes celestial, a hunter's companion has an animal focus, a saurian champion's mount grows:
   class features, archetypes, feats and favored class bonuses of the character that change the animal's own numbers.
   masterGives(P, eff, hd) works them out; companionCalc (75-druid-view.js) adds them up and the Companion tab shows them.
   MASTER_RULES, one row each:
     cls, arch  the class whose levels count (as "n"), and the archetype that has the feature. A row without an
                archetype needs a class that gives a companion now; not: archetypes that don't have the feature.
     feat       a feat of the character instead ("n" is the character level)
     at         the class level it starts; add: true for a class that gives no companion levels itself
     give(G, n, c)  what it does, with the helpers below. c = { P, eff, hd, param (what the feat names) }
   A new class feature, archetype or feat = one row, then tests/companion-master.js. */
class MasterGifts {
  constructor(size) { Object.assign(this, { size, src: '', at: 1, fx: [], nat: [], abil: [], hp: [], lines: [], feats: [], minAbil: {}, setAbil: {}, save: {}, lost: {}, speeds: [], dice: 0, tricks: 0, ranks: 0, body: 'Con', halfHp: false }); }
  /** Bonuses in the effect language of 20-effects.js. */
  effect(text) { if (text) this.fx.push(...parseEffects(text, this.src)); return this; }
  natural(v) { if (v) this.nat.push({ src: this.src, v }); return this; }
  ability(changes) { for (const [a, v] of Object.entries(changes)) this.abil.push({ a, src: this.src, v }); return this; }
  atLeast(a, v) { this.minAbil[a] = { v, src: this.src }; return this; }
  hitPoints(v) { if (v) this.hp.push({ src: this.src, v }); return this; }
  feat(...names) { for (const n of names) this.feats.push([n, this.src]); return this; }
  loses(feature) { this.lost[feature] = this.src; return this; }
  text(t, at = this.at) { if (t) this.lines.push([this.src, at, t]); return this; }
  /** Every speed (land only: the first) by so many feet, not below 5. */
  speed(ft, landOnly) { if (ft) this.speeds.push(s => s.replace(landOnly ? /^\d+/ : /\d+(?= ?ft|$)/g, m => Math.max(5, +m + ft))); return this; }
  grow(size = SIZE_ORDER[Math.min(SIZE_ORDER.length - 1, SIZE_ORDER.indexOf(this.size) + 1)]) { this.size = size; return this; }
  /** The celestial, fiendish, entropic or resolute template. cr: what stands for its challenge rating. */
  template(name, hd, cr) {
    const [energies, against, foes] = PLANAR_TEMPLATES[name], resist = hd >= 11 ? 15 : hd >= 5 ? 10 : 5, dr = hd >= 11 ? 10 : hd >= 5 ? 5 : 0;
    this.planar = name; return this.text(`${name} template: darkvision 60 ft.; resist ${energies} ${resist}${dr ? `; DR ${dr}/${against}` : ''}; spell resistance ${cr ? cr + 5 : 'its challenge rating + 5'}; smite ${foes} once per day (+Cha on attacks, +${hd} damage)`);
  }
}
const PLANAR_TEMPLATES = { Celestial: ['acid, cold, electricity', 'evil', 'evil'], Fiendish: ['cold, fire', 'good', 'good'], Entropic: ['acid, fire', 'lawful', 'law'], Resolute: ['acid, cold, fire', 'chaotic', 'chaos'] };
/** The templates that fit an alignment, and the one in use: the player's pick (C.comp.template) when it fits, else the first. */
const planarFor = align => [/G/.test(align) && 'Celestial', /E/.test(align) && 'Fiendish', /^C/.test(align) && 'Entropic', /^L/.test(align) && 'Resolute'].filter(Boolean);
const planarPick = list => list.includes(C.comp.template) ? C.comp.template : list[0];
const goodOrEvil = () => { const own = `${C.align || ''}${(deityRec() || {}).align || ''}`; return /G/.test(own) ? ['Celestial'] : /E/.test(own) ? ['Fiendish'] : ['Celestial', 'Fiendish']; };
const commanderTemplates = () => { const d = deityRec(); return d ? planarFor(d.align || '') : Object.keys(PLANAR_TEMPLATES); };

const cavalierMount = G => G.feat('Light Armor Proficiency').loses('share spells').text('Always combat trained'), fallSteps = (n, at, by) => n < at ? 0 : 1 + Math.floor((n - at) / by);
const ANCIENT_MOUNTS = /\b(Elephant|Pteranodon|Rhinoceros|Stegosaurus|Triceratops)\b/;
const MASTER_RULES = [
  { cls: 'Cavalier', not: ['Beast Rider', 'Ghost Rider', 'Castellan', 'Huntmaster'], give: cavalierMount }, { cls: 'Samurai', give: cavalierMount },
  { cls: 'Cavalier', arch: 'Beast Rider', give(G, n, { eff }) { G.feat('Endurance').loses('share spells').text('Always combat trained'); if (n >= 7 && eff >= 7 && isMed() && G.size === 'Medium') { G.grow('Large').ability({ Str: 2, Dex: -2, Con: 2 }); G.dice++; } } },
  { cls: 'Cavalier', arch: 'Castellan', at: 4, give: G => G.loses('share spells') },
  { cls: 'Cavalier', arch: 'Emissary', at: 5, give: G => G.feat('Mobility') }, { cls: 'Cavalier', arch: 'Emissary', at: 14, give: G => G.text('Speed +10 ft. when you charge mounted') },
  { cls: 'Cavalier', arch: 'Fell Rider', give: G => G.ability({ Str: 2, Dex: -2 }) }, { cls: 'Cavalier', arch: 'Fell Rider', at: 3, give: G => G.text('+2 damage with hooves and trample') },
  { cls: 'Cavalier', arch: "First Mother's Fang", give(G) { G.grow('Large'); G.speeds.push(s => s.replace(/^\d+/, 40)); G.text('Counts as a quadruped for its carrying capacity'); } },
  { cls: 'Cavalier', arch: 'Hooded Knight', give: (G, n) => G.speed(n >= 17 ? 20 : n >= 9 ? 10 : 0, true).text('Feytouched template while you ride it (without change shape)') },
  { cls: 'Cavalier', arch: 'Hidden Desert Satrapy Horselord', give: (G, n) => G.speed(5 + 5 * Math.floor(n / 5), true) }, { cls: 'Cavalier', arch: 'Hidden Desert Satrapy Horselord', at: 3, give: G => G.text('Shares your favored terrain (desert)') },
  { cls: 'Cavalier', arch: 'Saurian Champion', give: G => G.text('+8 Strength for its carrying capacity') }, { cls: 'Cavalier', arch: 'Saurian Champion', at: 5, give: (G, n) => G.text(`Devotion (${n >= 14 ? '+6' : '+4'}) also against emotion and fear effects${n >= 14 ? ', and half of it on its other saves' : ''}; immune to unnatural aura`) },
  { cls: 'Cavalier', arch: 'Saurian Champion', at: 10, give(G, n) { const up = Math.min(4, Math.floor((n - 10) / 2)); G.grow().ability({ Str: 2 + 2 * up, Dex: -2, Con: 2 + 2 * (n >= 14) + 2 * (n >= 18) }).natural(up); G.dice++; G.text(`Titanic mount: reach ${n >= 15 ? 15 : 10} ft.`); } },
  { cls: 'Cavalier', arch: 'Verdivant', at: 3, give: G => G.text('Woodland stride') },
  { cls: 'Paladin', at: 5, give: G => G.atLeast('Int', 6) }, { cls: 'Paladin', arch: 'Empyreal Knight', at: 8, give: (G, n, { hd }) => G.template('Celestial', hd) },
  { cls: 'Paladin', at: 11, not: ['Empyreal Knight'], give: (G, n, { hd }) => G.template('Celestial', hd) }, { cls: 'Paladin', at: 15, give: (G, n) => G.text(`Spell resistance ${n + 11}`) },
  { cls: 'Antipaladin', arch: 'Seal-Breaker', at: 5, give(G) { G.body = 'Cha'; G.save = { fort: 'bad', ref: 'bad', will: 'good' }; G.atLeast('Int', 6).text('Undead: no Constitution score; its Constitution (and what would raise it) is its Charisma'); } },
  { cls: 'Barbarian', arch: 'Mad Dog', give(G, n) { if (tableState('Rage')) G.effect(levelsIn('Barbarian (Unchained)') ? unchainedRage(n).replace(/:melee/g, '').replace(/; hp .*$/, `; hp +${(n >= 20 ? 4 : n >= 11 ? 3 : 2) * G.hd}`) : `Str morale +${RAGE_UP(n)}; Con morale +${RAGE_UP(n)}; will morale +${RAGE_UP(n) / 2}; ac rage -2`); G.text('Rages with you (switch Rage on, Play screen)'); } },
  { cls: 'Barbarian', arch: 'Mounted Fury', at: 5, give(G) { if (tableState('Rage')) G.effect('Str morale +2'); G.text('+2 morale to Strength while you rage mounted'); } },
  { cls: 'Bloodrager', arch: 'Bloodrider', at: 5, give: G => G.speed(10, true) }, { cls: 'Bloodrager', arch: 'Bloodrider', at: 5, give(G) { if (tableState('Rage')) G.effect('Str morale +2'); G.text('+2 morale to Strength while you bloodrage'); } },
  { cls: 'Bloodrager', arch: 'Bloodrider', at: 9, give: G => G.text('While you bloodrage on it: the resistances and immunities of your bloodline powers; shares your personal spells') },
  { cls: 'Alchemist', arch: 'Construct Rider', give(G) { G.body = ''; G.hitPoints(CONSTRUCT_HP[G.size] || 0).text('Construct: no Constitution score, construct immunities except to mind-affecting effects'); } },
  { cls: 'Druid', arch: 'Fungal Pilgrim', at: 4, give(G, n) { G.natural(2).speed(-10).text('Fungal creature: plant traits, immune to disease, darkvision 60 ft.'); if (n >= 10) G.text('Poisonous blood', 10); if (n >= 14) G.text('Poison spore cloud', 14); if (n >= 20) G.text('Create spawn (under your control for 48 hours)', 20); } },
  { cls: 'Druid', arch: 'Mantella', at: 6, give: G => G.text('Immune to poison') },
  { cls: 'Hunter', at: 3, lost: 'hunter tactics', give: G => G.text(sharedTeamwork()) }, { cls: 'Hunter', at: 5, lost: 'woodland stride', give: G => G.text('Woodland stride') },
  { cls: 'Hunter', at: 7, lost: 'bonus tricks', give(G, n) { G.tricks += fallSteps(n, 7, 6); } }, { cls: 'Hunter', at: 4, lost: 'improved empathic link', give: G => G.text('Empathic link; you can see through its eyes') }, { cls: 'Hunter', at: 11, lost: 'speak with master', give: G => G.text('Speaks with you') },
  { cls: 'Hunter', arch: 'Courtly Hunter', at: 3, give: G => G.text('Has your class skills, and may use your ranks in place of its own') },
  { cls: 'Hunter', arch: 'Divine Hunter', at: 3, give: (G, n, { hd }) => G.template(planarPick(goodOrEvil()), hd, hd) },
  { cls: 'Hunter', arch: 'Flood Flourisher', at: 5, give(G) { G.speeds.push(s => /swim/.test(s) ? s : `${s}, swim ${Math.min(30, parseInt(s, 10) || 30)} ft.`); } },
  { cls: 'Hunter', arch: 'Primal Companion Hunter', give: (G, n) => G.text(`Primal transformation (${n} minutes a day): ${n >= 15 ? 6 : n >= 8 ? 4 : 2} evolution points${n >= 8 ? `, and primal surge once a day: ${n >= 20 ? 'two evolutions' : 'an evolution'} of up to 4 points` : ''}`) },
  { cls: 'Hunter', arch: 'Totem-Bonded', at: 7, give(G, n, { P, eff }) { if (n >= 7 && eff >= 7 && G.size === 'Medium' && /^Bear/.test(P.n)) { G.grow('Large').natural(1).ability({ Str: 4, Dex: -2, Con: 2 }); G.dice++; } if (n >= 8) G.text(`With shared strength: ${n >= 15 ? '+2 on saves and +4' : '+1 on saves and +2'} on skills it has ranks in`, 8); } },
  { cls: 'Hunter', arch: 'Treestrider', at: 2, give(G, n) { G.speeds.push(s => s.replace(/(climb )(\d+)/, (_, a, b) => a + (+b + (n >= 8 ? 20 : 10)))); } },
  { cls: 'Hunter', arch: 'Uprooter Scout', at: 6, give: (G, n) => G.text(`+${n >= 16 ? 6 : n >= 11 ? 4 : 2} on initiative, Perception, Stealth and Survival in the Abyss and lands it taints`) },
  { cls: 'Hunter', arch: 'Urban Hunter', give: (G, n) => G.text(n >= 2 ? `+${Math.floor(n / 2)} insight on Sense Motive within 30 feet of you` : '') },
  { cls: 'Inquisitor', arch: 'Sacred Huntsmaster', at: 3, give: G => G.text(sharedTeamwork()) }, { cls: 'Inquisitor', arch: 'Sacred Huntsmaster', at: 8, give: G => G.text('Empathic link; you can see through its eyes') },
  { cls: 'Legendary Samurai', arch: 'Steed Lord', at: 3, give: (G, n) => G.effect(`attack morale +${Math.min(5, 1 + fallSteps(n, 5, 4))}`).text('Noble steed: a morale bonus on its attacks (counted)') }, { cls: 'Legendary Samurai', arch: 'Steed Lord', at: 7, give: (G, n) => G.text(`Measured gait: ignores difficult terrain ${n >= 10 ? '' : 'on a charge '}while you ride it`) }, { cls: 'Legendary Samurai', arch: 'Steed Lord', at: 15, give: G => G.text("Rider's bond: Diehard and Deathless Initiate, for both of you, while it is above 0 hit points and you are within 60 feet") }, { cls: 'Legendary Samurai', arch: 'Steed Lord', at: 11, give: G => G.text('DR 5/— while you ride it') }, { cls: 'Legendary Samurai', arch: 'Steed Lord', at: 19, give(G) { if (tableState('Mounted')) G.dice++; G.text('Natural attacks as one size larger while you ride it'); } },
  { cls: 'Ranger', at: 4, give: G => G.text(replacedBy('favored enemy') ? '' : 'Shares your favored enemy and favored terrain bonuses') },
  { cls: 'Ranger', arch: 'Falconer', give(G, n) { if (n < 4) { G.halfHp = true; G.text('Half the normal hit points until 4th level'); } } },
  { cls: 'Ranger', arch: 'Raven Master', at: 4, give(G, n) { G.atLeast('Int', 3).text('Speaks one language you know'); if (n >= 7) G.text('Natural attacks count as magic and silver', 7); if (n >= 8) G.text('Turns into a figurine once a day', 8); } },
  { cls: 'Ranger', arch: 'Realm Wanderer', at: 4, give: (G, n, { hd }) => G.template('Fiendish', hd).effect(`attack -${Math.max(1, Math.floor(n / 5))}`) },
  { cls: 'Vigilante', arch: 'Mounted Fury', give: cavalierMount }, { cls: 'Warpriest', arch: 'Divine Commander', give: cavalierMount },
  { cls: 'Warpriest', arch: 'Divine Commander', at: 6, give(G, n, { hd }) { const t = planarPick(commanderTemplates()); if (t) G.template(t, hd); else G.text(`Spell resistance ${n + 5}; resistance 10 to two energy types of your choice`); } },
  // prestige classes
  { cls: 'Asavir', give: G => G.feat('Light Armor Proficiency').text('Always combat trained') }, { cls: 'Asavir', at: 2, give: (G, n) => G.text(`Shaitan's blessing: +${n >= 9 ? 4 : 2} racial on saves against mind-affecting and fear effects`) },
  { cls: 'Asavir', at: 4, give: (G, n) => G.speed(n >= 8 ? 20 : 10, true).text("Djinni's blessing: its speed (counted); barding doesn't slow it; carries a second rider") }, { cls: 'Asavir', at: 6, give: G => G.effect('ref racial +2').text("Marid's blessing: +2 racial on Reflex saves (counted); no concentration checks for its movement when you cast on it").text('Trample at your command (hoof damage + 1½ Strength)') },
  { cls: 'Asavir', at: 8, give: G => G.text("Efreeti's blessing: fire resistance 5; hooves deal 1d6 fire more") }, { cls: 'Asavir', at: 10, give: G => G.effect('saves luck +1').text("Janni's blessing: +1 luck on saves (counted); once a day it rolls an attack, save or skill check twice and takes the better") },
  { cls: 'Mammoth Rider', give(G, n) { const up = Math.floor((n - 1) / 2); if (SIZE_ORDER.indexOf(G.size) < SIZE_ORDER.indexOf('Huge')) G.grow('Huge'); G.ability({ Str: 2 + 2 * up, Dex: -2, Con: 2 + 2 * (n >= 5) + 2 * (n >= 9) }).natural(up); G.dice++; G.text(`Gigantic steed: reach ${n >= 7 ? 15 : 10} ft.`); } },
  { cls: 'Mammoth Rider', at: 5, give: G => G.text('+4 morale against charm, compulsion and fear effects') },
  { cls: 'Nature Warden', give: G => G.text('Empathic link') }, { cls: 'Nature Warden', at: 4, give: (G, n) => G.text(`DR ${n}/silver${n >= 8 ? ` or ${n}/cold iron` : ''}; its natural attacks count as ${n >= 8 ? 'that metal' : 'silver'}`) }, { cls: 'Nature Warden', at: 10, give: G => G.text('Devotion +8') },
  { cls: 'Hidden Sun Goddess Anchorite', add: true, give(G, n) { const fx = `competence +${n >= 9 ? 3 : n >= 5 ? 2 : 1}`; G.effect(tableState('Solar invocation') ? `attack ${fx}; damage ${fx}` : '').text('Has your solar invocation bonus on attack and damage rolls'); } },
  // feats
  { feat: 'Celestial Servant', give(G, n, { hd }) { if (G.planar !== 'Celestial') G.template('Celestial', hd); } },
  { feat: 'Corpse Companion', give(G) { G.body = 'Cha'; G.setAbil.Cha = { v: 12, src: G.src }; G.text('Undead: no Constitution score, Charisma 12'); } },
  { feat: 'Devotion against the Unnatural', give: G => G.text('+2 morale on saves against spells and abilities of aberrations, outsiders and undead; immune to unnatural aura') },
  { feat: 'Disruptive Companion', give: G => G.text('Enemies within its reach: concentration DC +2, and no taking 10') },
  { feat: 'Evolved Companion', give: (G, n, { param }) => G.text(`Evolution (1 point): ${param || 'your choice'}`) },
  { feat: 'Totem Beast', give(G, n, { hd, param }) { const k = Object.keys(ANIMAL_FOCI['']).find(x => lc(x) === lc(param)); if (k) giveFocus(G, k, focusFx(ANIMAL_FOCI[''][k], hd)); else if (pickSays('Totem Beast', param)) G.text(`${param}: ${pickSays('Totem Beast', param)}`); else G.text('One animal aspect as a hunter of its Hit Dice (choose it on the Feats tab)'); } },
];
/** Hunter tactics: the character's teamwork feats, which the companion has as well. */
function sharedTeamwork() {
  const own = [...new Set(chosenFeats().map(f => f.n))].filter(n => { const f = findFeat(n); return f && (f.ft || []).includes('Teamwork'); });
  return `Hunter tactics: has your teamwork feats${own.length ? ` (${own.join(', ')})` : ''}`;
}

/* ----- its level: prestige classes and feats of the character ----- */
/** Prestige classes that raise a companion's level (own: what the other classes give) or give one themselves. Never above the character level where max is set. */
const BOND_PRESTIGE = {
  'Asavir': { add: (n, own) => own ? n : n + 2, max: true }, 'Green Faith Acolyte': { add: (n, own) => own ? [1, 3, 5, 7, 9, 10].filter(l => l <= n).length : Math.max(1, Math.floor(n / 2)) },
  'Mammoth Rider': { add: n => n }, 'Nature Warden': { add: (n, own) => own ? n : 0 }, 'Sacred Sentinel': { add: (n, own) => own && n >= 2 ? n : 0 },
};
/** Animal Ally gives a companion or adds to one. Boon Companion: four levels more, at most the character level. */
const bondFeats = own => {
  const kind = (C.comp || {}).kind || '', out = [], add = (src, v) => { if (v > 0) out.push({ src, v }); }, now = () => own + out.reduce((t, x) => t + x.v, 0);
  for (const [cls, r] of Object.entries(BOND_PRESTIGE)) { const n = levelsIn(cls); if (n) add(cls, Math.min(r.add(n, now()), r.max ? C.level - now() : 20)); }
  if (hasFeat('Animal Ally')) add('Animal Ally', C.level - 3); if (!now()) return out;
  if (hasFeat('Beast Rider') && ANCIENT_MOUNTS.test(kind)) add('Beast Rider', Math.min(2, C.level - now()));
  if (boonHere()) add('Boon Companion', Math.min(4, C.level - now()));
  if (hasFeat('Huntmaster') && /^(Bird|Dog|Cat, Small|Horse)/.test(kind)) { const p = lc(chosenFeats().map(f => f.n).filter(n => /^Huntmaster/i.test(n)).map(featParam).find(Boolean) || ''); if (!p || lc(kind).startsWith(p.replace(/^small cat$/, 'cat, small'))) add('Huntmaster', 1); }
  return out;
};

/* ----- animal focus on the companion ----- */
/** Who may put an animal focus on the companion, and how many: a hunter, a sacred huntsmaster. A wild hunter shares his own. */
function companionFocus() {
  const by = focusSources().find(s => s.companion && s.n >= s.companion); if (!by) return null;
  return by.shares ? { by, picks: Object.keys(by.foci).filter(k => tableState(`Focus: ${k}`)), slots: 0 } : { by, slots: by.n >= by.second ? 2 : 1, picks: [...new Set(Object.values(C.comp.foci || {}))].filter(k => by.foci[k]).slice(0, by.n >= by.second ? 2 : 1) };
}
function giveFocus(G, name, fx) {
  const E = parseEffects(fx, `Animal focus: ${name}`), rest = E.filter(e => /^(skill|sense):/.test(e.t)).map(e => e.set ? `${e.t.slice(6)} ${e.set} ft.` : `${sgn(e.v)} ${e.t.slice(6)}`); G.fx.push(...E);
  G.lines.push([`Animal focus: ${name}`, 1, [...E.filter(e => !/:/.test(e.t)).map(e => `${sgn(e.v)} ${e.t === 'ac' ? 'natural armor' : e.t}`), ...rest, ...condEffects(E).map(e => e.txt)].join('; ')]);
}

/* ----- favored class bonuses that go to the animal, eidolon or phantom ----- */
/** What the racial options with these words give their creature: { fx (parsed effects), natural, ranks, pool (evolution points), lines }. */
function fcbForCreature(words, cls) {
  const out = { fx: [], natural: [], ranks: 0, pool: 0, lines: [], speed: 0, feats: 0 };
  for (const p of fcbPicks()) {
    const s = fcbFirst(p.text), m = /\+?(\d+)(?:\/(\d+))?/.exec(s); if (!words.test(s) || (cls && p.cls !== cls) || !m) continue;
    const v = Math.floor(p.n * m[1] / (m[2] || 1)), src = fcbName(p), fx = t => { if (v) out.fx.push(...parseEffects(`${t} +${v}`, src)); }, dr = /\bDR (?:1\/|\/)?([a-z ]+)/.exec(s);
    if (dr) { const step = /(?:increases? by|increases) \+?1\/(\d)/.exec(p.text), most = /maximum DR (\d+)/.exec(p.text), of = Math.min(+(most || [0, 10])[1], step ? 1 + Math.floor((p.n - 1) / step[1]) : v); if (of) out.lines.push([src, 1, `DR ${of}/${dr[1].trim()}`]); }
    else if (/when adjacent|while on a plane|against|against|uses the charge/.test(s)) out.lines.push([src, 1, `${s} (${fcbTally(p)})`]);
    else if (/hit points?/.test(s)) { fx('hp'); if (/skill (?:rank|point)/.test(s) && /\band\b/.test(s)) out.ranks += v; }
    else if (/skill (?:rank|point)/.test(s)) out.ranks += v;
    else if (/base speed/.test(s)) out.speed += 5 * Math.floor(v / 5);
    else if (/natural armor/.test(s)) { if (v) out.natural.push({ src, v }); }
    else if (/luck bonus on (?:the )?saving throws/.test(s)) fx('saves luck');
    else if (/damage dealt by/.test(s)) fx('damage');
    else if (/evolution pool/.test(s)) out.pool += v;
    else if (/of a bonus feat/.test(s)) out.feats += v;
    else out.lines.push([src, 1, `${s} (${fcbTally(p)})`]);
  }
  return out;
}

/* ----- all together ----- */
function masterGives(P, eff, hd, size) {
  const G = new MasterGifts(size); G.hd = hd;
  const giving = new Map(); hookAll('companionLevel', (h, n, cls) => { if (h(n) > 0) giving.set(archKey(cls), true); }); for (const x of bondFeats(bondLevels())) giving.set(archKey(x.src), true);
  for (const r of MASTER_RULES) {
    let n, param = '';
    if (r.feat) { if (!hasFeat(r.feat)) continue; n = C.level; param = chosenFeats().map(f => f.n).filter(x => lc(x).startsWith(lc(r.feat))).map(featParam).find(Boolean) || ''; }
    else { n = levelsOf(r.cls); if (n < (r.at || 1) || (!r.add && !giving.has(archKey(r.cls))) || (r.arch && !hasArch(r.arch)) || (r.not || []).some(a => hasArch(a)) || (r.lost && replacedBy(r.lost))) continue; }
    G.src = r.feat ? `Feat: ${r.feat}` : r.arch || r.cls; G.at = r.at || 1; r.give(G, n, { P, eff, hd, param });
  }
  const F = companionFocus(); if (F) for (const k of F.picks) giveFocus(G, k, F.by.foci[k]);
  const fcb = fcbForCreature(/\b(companion|mount|mounted base speed)\b/); G.fx.push(...fcb.fx); G.nat.push(...fcb.natural); G.ranks += fcb.ranks; G.lines.push(...fcb.lines); G.speed(fcb.speed, true);
  G.speed(stat([], t => t === 'speed', G.fx).total, true);
  G.focus = F; G.lines.sort((a, b) => a[1] - b[1]); return G;
}
/** The template picks open to this character: a divine hunter who is neutral, a divine commander. */
const planarChoices = () => hasArch('Divine Hunter') && levelsIn('Hunter') >= 3 ? goodOrEvil() : hasArch('Divine Commander') && levelsIn('Warpriest') >= 6 ? commanderTemplates() : [];
/** The part of the Companion card about the master. */
function masterCard(c) {
  const G = c.G, F = G.focus, T = planarChoices(), by = new Map(); for (const [src, l, t] of G.lines) by.set(src, [...(by.get(src) || []), `${l > 1 ? `${l}: ` : ''}${esc(t)}`]);
  const picks = [...(F && F.slots ? Array.from({ length: F.slots }, (_, i) => `<label>${i ? 'Second animal' : 'Animal'} focus ${sel(`comp.foci.${i}`, [['', 'choose…'], ...Object.keys(F.by.foci)])}</label>`) : []), ...(T.length > 1 ? [`<label>Template ${sel('comp.template', T)}</label>`] : [])];
  return (picks.length ? `<div class="row" style="margin-top:6px">${picks.join('')}${F && F.slots ? '<span class="small mut">Always on; doesn\'t use your minutes per day.</span>' : ''}</div>` : '') + (by.size ? `<p class="small"><b>From you:</b> ${[...by].map(([src, ts]) => `<b>${esc(src)}</b> ${ts.join('; ')}`).join(' · ')}</p>` : '');
}
