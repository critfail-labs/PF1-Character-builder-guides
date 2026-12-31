/* ---------- familiars: where one comes from, which animal it is, its numbers and what it gives its master ----------
   Rules: Core Rulebook, Wizard, Familiars; Familiar Folio; Improved Familiar. The animals' own numbers are D.familiars
   (familiars.py): the printed creature. What a familiar changes on it: 75-familiar-numbers.js; what feats, archetypes and
   races of the master add: 75-familiar-gifts.js.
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
    only: the animals allowed (one = no choice), improved: works like Improved Familiar (true, or from which level), opt: may be left out. */
const FAM_ARCH = {
  Cruorchymist: { cls: 'Alchemist', only: ['Homunculus'], improved: true }, Homunculist: { cls: 'Alchemist' }, Horticulturist: { cls: 'Alchemist', at: 4 }, Tinkerer: { cls: 'Alchemist', only: n => n >= 6 ? ['Clockwork familiar'] : ['Clockwork Spy'], improved: 6, early: true },
  'Unlettered Arcanist': { cls: 'Arcanist' }, Duettist: { cls: 'Bard' }, 'Sea Singer': { cls: 'Bard', at: 2, only: ['Monkey', 'Parrot'] },
  'Hidden Hell Prince Advocate': { cls: 'Cleric', only: n => n >= 8 ? ['Viper', 'Imp (Devil)'] : ['Viper'], improved: 8 }, 'Demonic Apostle': { cls: 'Cleric', only: n => n >= 7 ? ['Quasit (Demon)'] : null, improved: 7 }, 'Fiendish Vessel': { cls: 'Cleric', at: 3, level: () => C.level, only: ['Imp (Devil)', 'Quasit (Demon)', 'Cacodaemon daemon'], improved: true },
  'Blight Druid': { cls: 'Druid', opt: true }, 'Leshy Warden': { cls: 'Druid', only: ['Leaf leshy'] }, 'Swarm Monger': { cls: 'Druid', only: ['Cat', 'Centipede, house', 'Rat', 'Raven', 'Spider, scarlet'] },
  'Eldritch Guardian': { cls: 'Fighter' }, Buccaneer: { cls: 'Gunslinger', at: 5, level: n => Math.floor(n / 2), lacks: ['Deliver touch spells', 'Share spells'] }, 'Bonded Investigator': { cls: 'Investigator', at: 2, improved: 7 },
  Beastblade: { cls: 'Magus', at: 3 }, 'Nature-Bonded Magus': { cls: 'Magus', at: 3, only: ['Creeper ivy', 'Dweomer cap', 'Flowering lattice', 'Petrifern', 'Ravenous tumbleweed', 'Razor fern', 'Suture vine'] },
  'Kami Medium': { cls: 'Medium', at: 3, only: n => n >= 5 ? ['Shikigami kami'] : null, improved: 5 }, 'Outer Channeler': { cls: 'Medium', at: 3, improved: 7 },
  Eyebiter: { cls: 'Mesmerist', only: ['Eyeball familiar'] },
  'Chosen One': { cls: 'Paladin', improved: 7 }, Carnivalist: { cls: 'Rogue' }, 'Tattooed Sorcerer': { cls: 'Sorcerer' }, 'Soul Warden': { cls: 'Spiritualist', only: n => n >= 4 ? ['Nosoi (Psychopomp)'] : ['Raven'], improved: true },
  Cabalist: { cls: 'Vigilante' }, 'Magical Child': { cls: 'Vigilante', improved: 3 }, Warlock: { cls: 'Vigilante' },
};
/** Class choices that give one: class -> [choice id, name of the pick, more about it (as in FAM_ARCH)]. tumor: part of the body (TUMOR_NOTE), never an improved familiar. */
const FAM_PICK = { Alchemist: ['disc', /^tumor familiar/i, { tumor: true }], Arcanist: ['exploit', /^familiar\b/i, {}], Magus: ['arcana', /^familiar\b/i, {}],
  Ninja: ['trick', /^spiritual companion/i, { only: ['Caligraphy Wyrm', 'Pipefox', 'Shikigami kami', 'Spirit oni'], improved: true }] };
/** Prestige classes that give one, all like Improved Familiar; their levels stack with the other class's. */
const FAM_PRESTIGE = { Diabolist: ['Imp (Devil)'], Souldrinker: ['Cacodaemon daemon'], Proctor: ['Arbiter inevitable', 'Nosoi (Psychopomp)', 'Paracletus aeon', 'Voidworm protean'] };
/** Wizard archetypes whose arcane bond must be a familiar. */
const FAM_BOND = ['Familiar Adept', 'Clocksmith', 'First World Caller', 'Pact Wizard (FF)', 'Spirit Binder', 'Spirit Whisperer', 'Worldseeker', 'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder'];
/** Archetypes that change a familiar the class gives anyway. gift: how much of the master's bonus is left; only, improved (as above);
    plain: never an improved familiar; early: its animals needn't wait for the caster level Improved Familiar asks for. */
const FAM_CHANGE = {
  Clocksmith: { gift: v => Math.max(1, Math.floor(v / 2)), note: 'A construct: it gives you half the usual bonus.' }, 'Gingerbread Witch': { plain: true, gift: () => 0, note: 'Made of gingerbread, a construct: it gives you no bonus of its own.' }, 'Venom Siphoner': { alert: false },
  'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder': { cls: 'Wizard', only: n => n >= 7 ? ['Imp (Devil)'] : null, improved: 7 }, 'Demon-Sworn': { cls: 'Witch', only: n => n >= 6 ? ['Quasit (Demon)'] : null, improved: 6 }, 'Pact Witch': { cls: 'Witch', improved: 6, early: true }, Worldseeker: { cls: 'Wizard', improved: 5, early: true }, 'Pact Wizard (FF)': { cls: 'Wizard', improved: 7 },
  'Winter Witch': { cls: 'Witch', only: () => hasFeat('Improved Familiar') ? null : ['Arctic fox', 'Bat', 'Cat', 'Ermine', 'Fox', 'Hawk', 'Owl', 'Rat', 'Raven', 'Snowy Owl', 'Weasel'], not: r => /\bfire\b/.test(r.type) && 'has the fire subtype' },
  Tinkerer: { gift: () => 0, note: 'A clockwork: it gives you no bonus of its own.' }, 'First World Caller': { gift: () => 0, note: 'A fey familiar: no bonus of its own for you, half the natural armor, and the fey-touched template.' },
  Putrefactor: { cls: 'Witch', only: ['Centipede, house', 'Rat', 'Spider, scarlet', 'Toad'] }, 'Familiar Adept': { note: 'It is a school familiar and stores your spells, like a witch\'s.' }, 'Coral Witch': { plain: true, note: 'It is a vermin (aquatic) and can breathe air and water.' },
};
const famChanges = () => C.archetypes.filter(a => FAM_CHANGE[a]).map(a => FAM_CHANGE[a]);
/** Whether a familiar of this rule (FAM_ARCH, FAM_CHANGE, a source) may be an improved one at class level n. */
const famImproved = (x, n) => x.improved === true || x.improved <= n;
const famOnly = (x, n) => (typeof x.only === 'function' ? x.only(n) : x.only) || null;

/** Feats that give one, at the character's level: [feat, the animals, what it is from 5th level when something else gives a familiar as well]. */
const FAM_FEATS = [['Personal Chronicler', ['Raven', 'Thrush'], 'Nosoi (Psychopomp)'], ['Wasp Familiar', ['Wasp'], 'Imp (Devil)']];
/** Everything that gives this character a familiar: [{ cls, lv, why, path (where the animal is chosen), kind, bond, only, opt, improved, lacks, weak, tumor, early }].
    whole: its level is the character's own and isn't added to the others'. voice: a voice in the mind, a body only for a while. */
function familiarSources() {
  const out = [], own = () => famName((C.fam || {}).kind), held = heldClasses();
  for (const [cls, n] of held) {
    const add = s => out.push(Object.assign({ cls, lv: n, path: 'fam.kind', kind: own() }, s));
    if (cls === 'Wizard') { const must = C.archetypes.some(a => FAM_BOND.includes(a)); if (!hasArch('Undead Master') && (/familiar/i.test(C.arcaneBond || '') || famRec(C.arcaneBond) || must)) add({ why: 'Arcane bond', path: 'arcaneBond', kind: famIn(C.arcaneBond || ''), bond: true }); }
    const s = cls === 'Witch' || cls === 'Shaman' ? choiceSlots(cls, n).find(x => x.sp.id === (cls === 'Witch' ? 'familiar' : 'animal')) : null; if (s) add({ why: s.sp.label.replace(/\s*\(.*\)$/, ''), path: s.path, kind: famName(choiceVal(s)) });
    if (FAM_PRESTIGE[cls]) add({ why: cls, only: FAM_PRESTIGE[cls], improved: true });
    const p = FAM_PICK[cls]; if (p && pickedFor(cls, p[0], n).some(v => p[1].test(v))) add({ why: `${cls} choice`, ...p[2] });
    if (cls === 'Kineticist' && wildTalentsHeld('utility').some(v => /^elemental whispers/i.test(v))) add(wildTalentsHeld('utility').some(v => /^(greater elemental whispers|elemental whispers, greater)/i.test(v))
      ? { why: 'Elemental Whispers, Greater', improved: true, early: true, only: kinElements(n).slice(0, 1).flatMap(e => [`${cap(e.el)} wysp`, `Elemental, Small (${e.el})`]).filter(famRec) } : { why: 'Elemental Whispers', voice: true, lacks: [FA_SA] });
    if (cls === 'Sorcerer' && bloodPowers(n, null).some(p => p.n === 'Arcane Bond') && !hasArch('Tattooed Sorcerer')) add({ why: 'Arcane bond (bloodline)', opt: true });
    if (cls === 'Bloodrager' || (cls === 'Sorcerer' && !/^Arcane/i.test(C.bloodline || ''))) { const b = cls === 'Sorcerer' ? C.bloodline || '' : pickedFor(cls, 'bloodline', n)[0] || ''; if (BLOODLINE_FAM[(/^(\w+)/.exec(b) || [])[1]]) add({ why: 'Bloodline familiar, in place of the 1st-level bloodline power', opt: true, bloodlineFam: true }); } // 75-familiar-archetypes.js
    if (archKey(cls) === 'rogue' && talentsHeld(n).includes('familiar')) add({ why: 'Rogue talent', lv: Math.max(1, n - 4) });
    if (cls === 'Adept' && n >= 2) add({ why: 'Summon familiar', opt: true });
    if (cls === 'Sorcerer' && bloodPowers(n, null).some(p => p.n === 'Serpentfriend')) add({ why: 'Serpentfriend (bloodline)', lv: n - 2, only: ['Viper'] });
    for (const a of C.archetypes) { const f = FAM_ARCH[a]; if (!f || (f.cls !== cls && f.cls !== cls.replace(/ \(Unchained\)$/, '')) || n < (f.at || 1) || (cls === 'Magus' && out.some(o => o.cls === cls))) continue;
      add({ why: a, lv: f.level ? f.level(n) : n, only: famOnly(f, n), opt: f.opt, improved: famImproved(f, n), early: f.early, lacks: f.lacks }); }
  }
  const blood = lc(bloodlineName()).startsWith('aberrant') && ['Sorcerer', 'Bloodrager'].map(c => [c, levelsIn(c)]).find(x => x[1]);
  if (blood && hasFeat('Aberrant Tumor')) out.push({ cls: blood[0], lv: blood[1], why: 'Aberrant Tumor feat', path: 'fam.kind', kind: own(), tumor: true });
  out.push(...vmcFamiliar()); // 66-variant-multiclass.js
  for (const [feat, young, grown] of FAM_FEATS) if (hasFeat(feat)) { const old = C.level >= 5 && out.some(s => !s.opt || s.kind); out.push({ cls: C.cls, lv: C.level, whole: true, why: `${feat} feat`, path: 'fam.kind', kind: own(), only: old ? [grown] : young, improved: old, early: true }); }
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
  const main = src.find(s => s.kind) || src[0], picked = main.kind, kind = only && only.length === 1 ? only[0] : picked, tumor = src.some(s => s.tumor), changes = famChanges();
  const own = Math.max(1, sharedSum(src.filter(s => !s.whole).map(s => [s.cls, s.lv])) + (hasArch('Beast-Bonded') && levelsIn('Witch') >= 4 ? 1 : 0), ...src.filter(s => s.whole).map(s => s.lv)), caster = Math.min(20, familiarLevel(own));
  return { sources: src, cls: src[0].cls, caster, lv: Math.min(20, caster + famRaceLevels()), path: main.path, bond: main.bond, kind, rec: famRec(kind), only, fixed: !!(only && only.length === 1), tumor, voice: src.length === 1 && !!src[0].voice,
    plain: tumor || changes.some(x => x.plain), early: src.some(s => s.early) || changes.some(x => x.early), improved: !tumor && !changes.some(x => x.plain) && (src.some(s => s.improved) || changes.some(x => x.improved && famImproved(x, x.cls ? levelsIn(x.cls) : C.level)) || hasFeat('Improved Familiar')), lacks: src.length === 1 ? src[0].lacks || [] : [], weak: src.length === 1 && !!src[0].weak };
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

/** What stands against this animal: '' when nothing does. */
function familiarProblem(F) {
  if (!F || !F.rec || F.fixed) return ''; const r = F.rec; if (F.only) return F.only.includes(r.n) ? '' : `choose one of: ${F.only.join(', ')}`;
  if (r.only && !(r.only === 'Wasp Familiar' ? hasFeat(r.only) : hasArch(r.only))) return `only for ${/^[AEIOU]/.test(r.only) ? 'an' : 'a'} ${r.only}`;
  const no = famChanges().map(x => x.not && x.not(r)).find(Boolean); if (no) return `${r.n} ${no}`;
  if (!r.min) return ''; if (F.plain) return `${r.n} is an improved familiar, and ${F.tumor ? 'a tumor familiar' : 'one of this archetype'} can't be improved`; if (!F.improved) return `${r.n} is an improved familiar: it needs the Improved Familiar feat`;
  const own = C.alignment || '', al = /^(lawful|neutral|chaotic|true) (good|neutral|evil)$|^neutral$/i.exec(r.align || ''), x = al && lc(r.align).replace('true neutral', 'neutral'), code = x && (x === 'neutral' ? 'NN' : x.split(' ').map(w => w[0].toUpperCase()).join('')), mine = own === 'N' ? 'NN' : own;
  if (F.caster < r.min && !F.only && !F.early) return `${r.n} needs an arcane spellcaster of ${ordinalOf(r.min)} level`;
  if (code && mine.length === 2 && ['LNC', 'GNE'].some((axis, i) => Math.abs(axis.indexOf(code[i]) - axis.indexOf(mine[i])) > 1)) return `${r.n} is ${lc(r.align)}: your alignment must be within one step of it`;
  return '';
}
