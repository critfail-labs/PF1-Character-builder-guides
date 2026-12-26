/* ---------- familiars: where one comes from, which animal it is, its numbers and what it gives its master ----------
   Rules: Core Rulebook, Wizard, Familiars; Familiar Folio; Improved Familiar. The animals' own numbers are D.familiars
   (familiars.py): the printed creature. familiarCalc() changes what a familiar changes: hit points, attack bonus, saves,
   skill ranks, natural armor, Intelligence.
   Which animal it is stays where the class already asks for it (a wizard's arcaneBond "Familiar: Cat", a witch's or
   shaman's class choice); every other source uses C.fam.kind. C.fam = { kind, name, where, effects }:
     where: '' within arm's reach (its gift and Alertness) | 'mile' within 1 mile (its gift) | 'away' (neither).
   R.familiar is the result, or null; its card, sheet block and steps are in 75-familiar-view.js. */
const FAMILIAR = byName(D.familiars || []);
const famName = n => String(n || '').replace(/^familiar:\s*/i, '').replace(/\\?\*$/, '').trim();
const famRec = n => FAMILIAR.get(lc(famName(n))) || null;
/** The familiar a text names ("cat familiar", "Familiar (raven)"): the longest name that fits, or ''. */
const famIn = text => (famRec(text) || [...(D.familiars || [])].filter(r => new RegExp(`\\b${lc(r.n).replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/ \\\(.*$/, '')}\\b`).test(lc(text))).sort((a, b) => b.n.length - a.n.length)[0] || { n: '' }).n;

/** Archetypes that give a familiar. cls (as in the class table), at: the level it arrives, level: the level it counts as,
    only: the animals allowed (one = no choice), improved: works like Improved Familiar, opt: may be left out. */
const FAM_ARCH = {
  Cruorchymist: { cls: 'Alchemist', only: ['Homunculus'], improved: true }, Homunculist: { cls: 'Alchemist' }, Horticulturist: { cls: 'Alchemist', at: 4 }, Tinkerer: { cls: 'Alchemist' },
  'Unlettered Arcanist': { cls: 'Arcanist' }, Duettist: { cls: 'Bard' }, 'Sea Singer': { cls: 'Bard', at: 2, only: ['Monkey', 'Parrot'] },
  'Hidden Hell Prince Advocate': { cls: 'Cleric', only: ['Viper'] }, 'Demonic Apostle': { cls: 'Cleric', only: n => n >= 7 ? ['Quasit (Demon)'] : null, improved: true }, 'Fiendish Vessel': { cls: 'Cleric', at: 3, level: () => C.level, only: ['Imp (Devil)', 'Quasit (Demon)', 'Cacodaemon daemon'], improved: true },
  'Blight Druid': { cls: 'Druid', opt: true }, 'Leshy Warden': { cls: 'Druid', only: ['Leaf leshy'] }, 'Swarm Monger': { cls: 'Druid', only: ['Cat', 'Centipede, house', 'Rat', 'Raven', 'Spider, scarlet'] },
  'Eldritch Guardian': { cls: 'Fighter' }, Buccaneer: { cls: 'Gunslinger', at: 5, level: n => Math.floor(n / 2), lacks: ['Deliver touch spells', 'Share spells'] }, 'Bonded Investigator': { cls: 'Investigator', at: 2 },
  Beastblade: { cls: 'Magus', at: 3 }, 'Nature-Bonded Magus': { cls: 'Magus', at: 3, only: ['Creeper ivy', 'Dweomer cap', 'Flowering lattice', 'Petrifern', 'Ravenous tumbleweed', 'Razor fern', 'Suture vine'] },
  'Kami Medium': { cls: 'Medium', at: 3, only: n => n >= 5 ? ['Shikigami kami'] : null, improved: true }, 'Outer Channeler': { cls: 'Medium', at: 3, improved: true },
  'Chosen One': { cls: 'Paladin' }, Carnivalist: { cls: 'Rogue' }, 'Tattooed Sorcerer': { cls: 'Sorcerer' }, 'Soul Warden': { cls: 'Spiritualist', only: n => n >= 4 ? ['Nosoi (Psychopomp)'] : ['Raven'], improved: true },
  Cabalist: { cls: 'Vigilante' }, 'Magical Child': { cls: 'Vigilante', improved: true }, Warlock: { cls: 'Vigilante' },
};
/** Class choices that give one: class -> [choice id, name of the pick]. */
const FAM_PICK = { Alchemist: ['disc', /^tumor familiar/i], Arcanist: ['exploit', /^familiar\b/i], Magus: ['arcana', /^familiar\b/i] };
/** Prestige classes that give one, all like Improved Familiar; their levels stack with the other class's. */
const FAM_PRESTIGE = { Diabolist: ['Imp (Devil)'], Souldrinker: ['Cacodaemon daemon'], Proctor: ['Arbiter inevitable', 'Nosoi (Psychopomp)', 'Paracletus aeon', 'Voidworm protean'] };
/** Wizard archetypes whose arcane bond must be a familiar. */
const FAM_BOND = ['Familiar Adept', 'Clocksmith', 'First World Caller', 'Pact Wizard (FF)', 'Spirit Binder', 'Spirit Whisperer', 'Worldseeker', 'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder'];
/** Archetypes that change a familiar the class gives anyway. gift: how much of the master's bonus is left; only (as above). */
const FAM_CHANGE = {
  Clocksmith: { gift: v => Math.max(1, Math.floor(v / 2)), note: 'A construct: it gives you half the usual bonus.' }, 'Gingerbread Witch': { gift: () => 0, note: 'Made of gingerbread, a construct: it gives you no bonus of its own.' }, 'Venom Siphoner': { alert: false },
  'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder': { cls: 'Wizard', only: n => n >= 7 ? ['Imp (Devil)'] : null, improved: true }, 'Demon-Sworn': { cls: 'Witch', only: n => n >= 6 ? ['Quasit (Demon)'] : null, improved: true }, 'Pact Witch': { cls: 'Witch', improved: true }, Worldseeker: { cls: 'Wizard', improved: true },
  Putrefactor: { cls: 'Witch', only: ['Centipede, house', 'Rat', 'Spider, scarlet', 'Toad'] }, 'Familiar Adept': { note: 'It is a school familiar and stores your spells, like a witch\'s.' }, 'Coral Witch': { note: 'It is a vermin (aquatic) and can breathe air and water.' },
};
const famChanges = () => C.archetypes.filter(a => FAM_CHANGE[a]).map(a => FAM_CHANGE[a]);
const famOnly = (x, n) => (typeof x.only === 'function' ? x.only(n) : x.only) || null;

/** Everything that gives this character a familiar: [{ cls, lv, why, path (where the animal is chosen), kind, bond, only, opt, improved, lacks, weak }]. */
function familiarSources() {
  const out = [], own = () => famName((C.fam || {}).kind), held = heldClasses();
  for (const [cls, n] of held) {
    const add = s => out.push(Object.assign({ cls, lv: n, path: 'fam.kind', kind: own() }, s));
    if (cls === 'Wizard') { const must = C.archetypes.some(a => FAM_BOND.includes(a)); if (!hasArch('Undead Master') && (/familiar/i.test(C.arcaneBond || '') || famRec(C.arcaneBond) || must)) add({ why: 'Arcane bond', path: 'arcaneBond', kind: famIn(C.arcaneBond || ''), bond: true }); }
    const s = cls === 'Witch' || cls === 'Shaman' ? choiceSlots(cls, n).find(x => x.sp.id === (cls === 'Witch' ? 'familiar' : 'animal')) : null; if (s) add({ why: s.sp.label.replace(/\s*\(.*\)$/, ''), path: s.path, kind: famName(choiceVal(s)) });
    if (FAM_PRESTIGE[cls]) add({ why: cls, only: FAM_PRESTIGE[cls], improved: true });
    const p = FAM_PICK[cls]; if (p && pickedFor(cls, p[0], n).some(v => p[1].test(v))) add({ why: `${cls} choice` });
    if (cls === 'Sorcerer' && bloodPowers(n, null).some(p => p.n === 'Arcane Bond') && !hasArch('Tattooed Sorcerer')) add({ why: 'Arcane bond (bloodline)', opt: true });
    if (cls === 'Bloodrager' || (cls === 'Sorcerer' && !/^Arcane/i.test(C.bloodline || ''))) { const b = cls === 'Sorcerer' ? C.bloodline || '' : pickedFor(cls, 'bloodline', n)[0] || ''; if (BLOODLINE_FAM[(/^(\w+)/.exec(b) || [])[1]]) add({ why: 'Bloodline familiar, in place of the 1st-level bloodline power', opt: true, bloodlineFam: true }); } // 75-familiar-archetypes.js
    if (archKey(cls) === 'rogue' && talentsHeld(n).includes('familiar')) add({ why: 'Rogue talent', lv: Math.max(1, n - 4) });
    if (cls === 'Adept' && n >= 2) add({ why: 'Summon familiar', opt: true });
    if (cls === 'Sorcerer' && bloodPowers(n, null).some(p => p.n === 'Serpentfriend')) add({ why: 'Serpentfriend (bloodline)', lv: n - 2, only: ['Viper'] });
    for (const a of C.archetypes) { const f = FAM_ARCH[a]; if (!f || (f.cls !== cls && f.cls !== cls.replace(/ \(Unchained\)$/, '')) || n < (f.at || 1) || (cls === 'Magus' && out.some(o => o.cls === cls))) continue;
      add({ why: a, lv: f.level ? f.level(n) : n, only: famOnly(f, n), opt: f.opt, improved: f.improved, lacks: f.lacks }); }
  }
  out.push(...vmcFamiliar()); // 66-variant-multiclass.js
  const weak = !hasFeat('Improved Familiar Bond');
  if (!out.length && hasFeat('Familiar Bond')) out.push({ cls: C.cls, lv: C.level, why: 'Familiar Bond feat', path: 'fam.kind', kind: own(), weak, lacks: weak ? ['Deliver touch spells', 'Scry on familiar', 'Share spells', 'Speak with animals of its kind', 'Spell resistance'] : [] });
  return out;
}
/** Whether it is only an option nobody took yet (a blight druid's, an arcane bloodline's). */
const familiarOffer = src => src.length > 0 && src.every(s => s.opt && !s.kind);
/** Sources that count: an offer the player didn't take doesn't add its levels when another class gives the familiar (all share C.fam.kind). */
const familiarTaken = src => { const sure = src.filter(s => !s.bloodlineFam); return sure.length ? sure : src; };
/** Prestige levels that stack with the class that gives the familiar. */
const FAM_STACKS = ['Winter Witch', 'Sacred Sentinel'];
/** Boon Companion: four levels more, at most the character level. With an animal companion too, the feat is counted for that. */
const familiarLevel = own => familiarBoon(own + FAM_STACKS.reduce((t, c) => t + (levelsIn(c) >= 2 || c === 'Winter Witch' ? levelsIn(c) : 0), 0));
const familiarBoon = lv => hasFeat('Boon Companion') && !(bondLevels() && (C.comp || {}).kind) ? Math.max(lv, Math.min(C.level, lv + 4)) : lv;
/** The one familiar of the character, or null: { sources, cls, lv (all levels that give one), path, bond, kind, rec, only, improved, ... }. */
function familiarOf() {
  const src = familiarTaken(familiarSources()); if (!src.length || familiarOffer(src)) return null;
  const change = famChanges().find(x => x.cls && src.some(s => s.cls === x.cls) && famOnly(x, levelsIn(x.cls))), limited = src.filter(s => s.only).pop(), only = change ? famOnly(change, levelsIn(change.cls)) : limited ? limited.only : null;
  const main = src.find(s => s.kind) || src[0], picked = main.kind, kind = only && only.length === 1 ? only[0] : picked;
  return { sources: src, cls: src[0].cls, lv: Math.min(20, familiarLevel(Math.max(1, src.reduce((t, s) => t + s.lv, 0)))), path: main.path, bond: main.bond, kind, rec: famRec(kind), only, fixed: !!(only && only.length === 1),
    improved: src.some(s => s.improved) || famChanges().some(x => x.improved) || hasFeat('Improved Familiar'), lacks: src.length === 1 ? src[0].lacks || [] : [], weak: src.length === 1 && !!src[0].weak };
}

/* ----- what the master gains ----- */
/** The bonus the kind gives, changed by archetypes: an effect text, '' when it only counts in some situations. */
function familiarGift(F) {
  const m = F && F.rec && !F.weak && famArchCalc(F).self !== true && /^(.*\+)(\d+)$/.exec(F.rec.fx || ''); if (!m) return '';
  const v = famChanges().reduce((t, x) => x.gift ? x.gift(t) : t, +m[2]); return v ? m[1] + v : '';
}
const familiarNear = () => (C.fam || {}).where || '';
const familiarAlert = F => !!F && !familiarNear() && !famChanges().some(x => x.alert === false) && !famArchCalc(F).took[FA_AL];
/** The familiar's part in the character's numbers (allEffects, 30-calc.js). */
function familiarEffects() {
  const F = familiarOf(); if (!F || !F.rec || familiarNear() === 'away') return [];
  return [...parseEffects(familiarGift(F), `Familiar: ${lc(F.rec.n)}`), ...(familiarAlert(F) && !hasFeat('Alertness') ? parseEffects(featEffect('Alertness', ranksIn), "Familiar within arm's reach: Alertness") : [])];
}

/* ----- its own numbers ----- */
const FAM_CLASS_SKILLS = ['Acrobatics', 'Climb', 'Fly', 'Perception', 'Stealth', 'Swim'];
/** What a familiar can do by the master's level: [level, text, except for improved familiars?]. */
const FAM_SPECIAL = [[1, 'Improved evasion'], [1, 'Share spells'], [1, 'Empathic link (1 mile)'], [3, 'Deliver touch spells'], [5, 'Speak with master'], [7, 'Speak with animals of its kind', true], [11, 'Spell resistance'], [13, 'Scry on familiar']];
const FAM_SKILL_SIZE = { Stealth: { Fine: 16, Diminutive: 12, Tiny: 8, Small: 4 }, Fly: { Fine: 8, Diminutive: 6, Tiny: 4, Small: 2 } };
function familiarCalc(R) {
  const F = familiarOf(); if (!F) return null; const r = F.rec, S = C.fam || {}; if (!r) return Object.assign(F, { none: true });
  const X = famArchCalc(F); R_MOD = R.mod; // 75-familiar-archetypes.js
  const M = Object.fromEntries(ABIL.map((a, i) => [a, r.abil[i] == null ? 0 : mod(r.abil[i])])), step = Math.ceil(F.lv / 2), adj = X.list.reduce((v, x) => x.rule.armor ? x.rule.armor(F.lv, v, x.v) : v, step), int = Math.max(5 + step, r.abil[3] || 0), E = parseEffects(S.effects, 'Other');
  for (const x of X.list) if (x.rule.fx) E.push(...parseEffects(x.rule.fx(F.lv, x.v, F), `Archetype: ${x.n}`));
  if (X.self === true && r.fx) E.push(...parseEffects(r.fx, 'Its own bonus, kept for itself')); if (X.self) E.push(...parseEffects('skill:Perception +2; skill:Sense Motive +2', 'Alertness'));
  if ((!R.comp || R.comp.none) && !Object.keys(R.pets || {}).length) E.push(...companionGearFx());
  const printed = Object.fromEntries(ABIL.map((a, i) => [a, r.abil[i]])), setBy = Object.assign({}, ...X.list.map(x => x.rule.abil ? Object.fromEntries(Object.entries(x.rule.abil(F.lv, printed, 5 + step)).map(([a, v]) => [a, [v, x.n]])) : {}));
  const own = r.abil.map((v, i) => setBy[ABIL[i]] ? setBy[ABIL[i]][0] : i === 3 ? int : v), abil = Object.fromEntries(ABIL.map((a, i) => [a, own[i] == null ? { total: null, parts: [] } : stat([{ src: setBy[a] ? `Archetype: ${setBy[a][1]}` : a === 'Int' ? `Familiar of a ${ordinalOf(F.lv)}-level master` : r.st || r.n, v: own[i] }], t => t === a, E)]));
  const now = a => abil[a].total == null ? 0 : mod(abil[a].total), d = a => now(a) - M[a], IntM = now('Int'); // what gear or other effects changed
  const half = Math.floor(R.hp.main / 2), hpBy = X.list.find(x => x.rule.hp && x.rule.hp(R, half, F.lv) !== half), hpBase = hpBy ? hpBy.rule.hp(R, half, F.lv) : half;
  const hp = stat([{ src: hpBy ? `Archetype: ${hpBy.n}` : `Half of your ${R.hp.main} hit points, rounded down`, v: hpBase }], t => t === 'hp', E);
  const acFx = E.filter(e => e.t === 'ac' && e.v != null).map(e => ({ src: e.src, type: e.type, v: e.v })); stack(acFx); const on = acFx.filter(p => p.on), sum = ps => ps.reduce((t, p) => t + p.v, 0);
  const ac = { total: r.ac[0] + adj + d('Dex') + sum(on), parts: [{ src: `${r.st || r.n}, as printed`, v: r.ac[0], type: 'base', on: true }, { src: `Natural armor (master level ${F.lv})`, v: adj, type: 'natural', on: true }, ...(d('Dex') ? [{ src: 'Dex change', v: d('Dex'), type: 'dex', on: true }] : []), ...acFx],
    touch: r.ac[1] + d('Dex') + sum(on.filter(p => !['armor', 'natural', 'shield'].includes(p.type))), ff: r.ac[2] + adj + (M.Dex < 0 ? d('Dex') : 0) + sum(on.filter(p => p.type !== 'dodge')) };
  const save = Object.fromEntries([['fort', 'Con'], ['ref', 'Dex'], ['will', 'Wis']].map(([k, a], i) => { const mine = R.baseSave[k] > r.base[i], other = r.saves[i] - r.base[i];
    return [k, stat([{ src: mine ? 'Your base save' : 'Its own base save', v: mine ? R.baseSave[k] : r.base[i] }, { src: `${a} and feats`, v: other + d(a) }], t => t === k || t === 'saves', E)]; }));
  // attacks: your base attack bonus and the better of Str and Dex, in place of what the printed bonus was made with; damage as printed
  const finesse = /weapon finesse/i.test(r.feats), used = finesse ? Math.max(M.Dex, M.Str) : M.Str, better = Math.max(now('Str'), now('Dex')), hit = sum(E.filter(e => e.t === 'attack' && e.v != null));
  const attacks = r.atk.map(([n, v, dmg]) => ({ n, atk: v - r.bab + R.bab - used + better + hit, dmg: dmg.replace(/^\(|\)$/g, ''), note: '' }));
  const ranks = s => X.took[FA_RANKS] ? sageRanks(X, F, s) : ranksIn(s);
  const names = [...new Set([...Object.keys(r.sk), ...allSkillNames().filter(s => (famIsClassSkill(X, s) && ranks(s)) || (X.took[FA_RANKS] && (/^Knowledge/.test(s) || ranks(s)))), ...E.filter(e => /^skill:/.test(e.t) && /^Archetype|^Its own|^Alertness/.test(e.src) && !/^skill:(Knowledge|Perform)$/.test(e.t)).map(e => e.t.slice(6)), ...FAM_CLASS_SKILLS.filter(s => ranksIn(s) && (s !== 'Fly' || /\bfly\b/.test(r.sp))), ...allSkillNames().filter(s => ranksIn(s) && /^(Sense Motive|Knowledge|Spellcraft|Survival|Use Magic Device|Bluff|Diplomacy|Intimidate|Linguistics|Appraise|Heal|Escape Artist|Sleight of Hand)/.test(s))])];
  const skills = names.map(s => { const a = (D.skills.find(x => lc(x.n) === lc(s)) || D.skills.find(x => lc(x.n) === lc(s.replace(/ \(.*$/, ''))) || {}).a || 'Int', [v, had] = r.sk[s] || [M[a] + ((FAM_SKILL_SIZE[s] || {})[r.size] || 0), 0], mine = Math.min(C.level, ranks(s)), best = Math.max(mine, had), cs = best && ((FAM_CLASS_SKILLS.includes(s) && !had) || (famIsClassSkill(X, s) && !FAM_CLASS_SKILLS.includes(s))) ? 3 : 0;
    const shift = a === 'Int' ? IntM - M.Int : d(a), st = stat([{ src: r.sk[s] ? `${r.st || r.n}, as printed` : a, v: v }, ...(best > had ? [{ src: X.took[FA_RANKS] ? `Its own ranks (${mine}) in place of ${had}` : `Your ranks (${mine}) in place of its ${had}`, v: best - had }] : []), ...(cs ? [{ src: 'Class skill', v: 3 }] : []), ...(shift ? [{ src: `${a} change`, v: shift }] : [])], t => lc(t) === 'skill:' + lc(s) || (/^skill:(knowledge|perform)$/i.test(t) && lc(s).startsWith(lc(t).slice(6))), E);
    return { n: s, total: st.total, parts: st.parts }; });
  const special = FAM_SPECIAL.filter(([l, t, plain]) => l <= F.lv && !(plain && r.min) && !F.lacks.includes(t) && !X.lacks.some(f => t.startsWith(f))).map(([, t]) => t === 'Spell resistance' ? `Spell resistance ${F.lv + 5}` : t);
  const total = a => abil[a].total;
  special.push(...X.list.flatMap(x => x.rule.lines ? x.rule.lines(F.lv, x.v, F, now, total).filter(([l]) => l <= F.lv).map(([, t]) => t) : []));
  const speed = X.list.reduce((s, x) => x.rule.speed ? x.rule.speed(s, x.v, F.lv) : s, r.sp), feats = [r.feats, ...X.feats, ...(X.self && !/alertness/i.test(r.feats) ? ['Alertness'] : [])].filter(Boolean).join(', ');
  return Object.assign(F, { X, name: S.name || '', size: r.size, hd: Math.max(C.level, r.hd), abil, M: Object.fromEntries(ABIL.map(a => [a, now(a)])), hp, ac, save, attacks, skills, special, bab: R.bab, speed, feats, init: stat([{ src: `${r.st || r.n}, as printed`, v: r.init + d('Dex') }], t => t === 'init', E),
    cmb: r.cmb - r.bab + R.bab, cmd: r.cmd - r.bab + R.bab, type: r.min ? r.type : /^(animal|vermin)$/.test(r.type) ? 'magical beast' : r.type, gift: F.weak || X.self === true || famChanges().some(x => x.gift && !x.gift(2)) ? '' : r.gift || '', giftFx: familiarGift(F), alert: familiarAlert(F), notes: [r.note && `${r.st}: ${r.note}`, ...famChanges().map(x => x.note)].filter(Boolean) });
}
/** Ranks of a sage's own: two per master level, full in up to two skills it studies (C.fam.archPick.Sage), Knowledge (arcana) and (planes) until chosen. */
function sageRanks(X, F, s) {
  const x = X.list.find(y => y.n === 'Sage'), names = ((x && x.v) || 'Knowledge (arcana), Knowledge (planes)').split(/,\s*(?![^(]*\))/).map(n => lc(n.trim())).filter(Boolean).slice(0, 2);
  return names.includes(lc(s)) ? F.lv : 0;
}
/** What stands against this animal: '' when nothing does. */
function familiarProblem(F) {
  if (!F || !F.rec || F.fixed) return ''; const r = F.rec; if (F.only) return F.only.includes(r.n) ? '' : `choose one of: ${F.only.join(', ')}`;
  if (!r.min) return ''; if (!F.improved) return `${r.n} is an improved familiar: it needs the Improved Familiar feat`;
  const own = C.alignment || '', al = /^(lawful|neutral|chaotic|true) (good|neutral|evil)$|^neutral$/i.exec(r.align || ''), x = al && lc(r.align).replace('true neutral', 'neutral'), code = x && (x === 'neutral' ? 'NN' : x.split(' ').map(w => w[0].toUpperCase()).join('')), mine = own === 'N' ? 'NN' : own;
  if (F.lv < r.min && !F.only) return `${r.n} needs an arcane spellcaster of ${ordinalOf(r.min)} level`;
  if (code && mine.length === 2 && ['LNC', 'GNE'].some((axis, i) => Math.abs(axis.indexOf(code[i]) - axis.indexOf(mine[i])) > 1)) return `${r.n} is ${lc(r.align)}: your alignment must be within one step of it`;
  return '';
}
