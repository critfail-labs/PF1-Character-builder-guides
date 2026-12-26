/* ---------- eidolon and phantom: the numbers ----------
   The stat block of a summoner's eidolon and a spiritualist's phantom, from the class level, the base form (and subtype)
   or the emotional focus, the evolutions, the feats, and the gear marked for the companion.
   Tables: Archives of Nethys, Eidolon and Phantom base statistics (read 2026-12-22). The same columns serve both, but the
   phantom's bonus goes to Dexterity and Charisma and arrives one level later at 8th.
   What the player sets is C.pet[class] = { name, size, incs: { 5, 10, 15 }, free: { level: ability }, skills: [names], effects, element, plant }.
   R.pets[class] is the result; the cards that show it are in 75-pet-view.js, evolution costs and feats in 67-eidolon.js. */
const PET_TABLE = {
  good: hd => 2 + Math.floor(hd / 2), bad: hd => Math.floor(hd / 3), // Hit Dice give the attack bonus and saves of an outsider
  armor: [0, 2, 2, 2, 4, 4, 6, 6, 6, 8, 8, 10, 10, 10, 12, 12, 14, 14, 14, 16],
  eidolon: [0, 1, 1, 1, 2, 2, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 7, 8], phantom: [0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 7, 7, 8],
};
const PET_INCREASES = [5, 10, 15];
/** Natural attacks an evolution gives: [how many, damage of a Medium eidolon, secondary?]. */
const PET_ATTACKS = { bite: [1, '1d6'], claws: [2, '1d4'], gore: [1, '1d6'], hooves: [2, '1d4', true], pincers: [2, '1d6', true], slam: [1, '1d8'], sting: [1, '1d4'],
  'tail slap': [1, '1d6', true], tentacle: [1, '1d4', true], 'tentacle mass': [1, '1d8'], 'wing buffet': [2, '1d4', true] };
const PET_DICE = { '1d4': { Small: '1d3', Large: '1d6', Huge: '1d8' }, '1d6': { Small: '1d4', Large: '1d8', Huge: '2d6' }, '1d8': { Small: '1d6', Large: '2d6', Huge: '2d8' } };
const petDice = (die, size) => (PET_DICE[die] || {})[size] || die;
/** Ability scores and natural armor by size, on top of a Medium base form. An unchained eidolon grows half as much. */
const PET_SIZE = { Small: { Str: -4, Dex: 2, Con: -2 }, Large: { Str: 8, Dex: -2, Con: 4, nat: 2 }, Huge: { Str: 16, Dex: -4, Con: 8, nat: 5 } };
const PET_SIZE_UC = Object.assign({}, PET_SIZE, { Large: { Str: 4, Dex: -2, Con: 2, nat: 2 }, Huge: { Str: 8, Dex: -4, Con: 4, nat: 5 } });
/** Evolutions a subtype gives later on that change a number: { subtype: { summoner level: ['evolution|choice'] } }. An ability
    increase without a choice is the summoner's pick (C.pet[class].free). Everything else a subtype gives is shown as text. */
const PET_SUBTYPE = {
  Aeon: { 8: ['flight|magic'] }, Angel: { 8: ['flight|wings'] }, Archon: { 1: ['skilled|Intimidate|15'], 8: ['ability increase'] }, Astral: { 8: ['flight|magic'] },
  Azata: { 8: ['flight|wings'], 16: ['ability increase'] }, Deepwater: { 1: ['swim'] }, Demon: { 12: ['ability increase'] }, Devil: { 1: ['skilled|Bluff'], 8: ['skilled|Diplomacy'] },
  Kyton: { 1: ['skilled|Heal'] }, Protean: { 1: ['grab|bite'], 12: ['flight|magic'] }, Psychopomp: { 16: ['ability increase'] }, Radiant: { 8: ['flight|wings'] },
  Fey: { 1: ['low-light vision', 'skilled'], 12: ['flight|wings'] }, Storykin: { 8: ['ability increase'], 20: ['ability increase'] }, Twinned: { 1: ['skilled|Disguise'], 16: ['ability increase'] }, Void: { 8: ['flight|wings'] },
};
const PET_FREE = new Set(['ability increase', 'skilled']); // without "|choice": the summoner chooses
const PET_ELEMENT = { Air: ['flight|magic'], Earth: ['burrow'], Fire: ['speed|20'], Water: ['swim', 'swim'] }; // elemental eidolon, 8th level
/** What a phantom's emotional focus changes besides its two skills and good saves (read from its text). */
const PET_FOCUS = {
  Anger: { abil: { Str: 2, Dex: -2 }, grows: 'Str', feat: 'Power Attack', slamUp: true }, Dedication: { feat: 'Iron Will' }, Desperation: { feat: 'Combat Reflexes' }, Fear: { feat: 'Stealthy' },
  Greed: { crit: true }, Hatred: { feat: 'Weapon Finesse' }, Jealousy: { feat: 'Deceitful' }, Lust: { abil: { Con: 2, Dex: -2 }, grows: 'Con' }, Remorse: { feat: 'Antagonize' }, Suffering: { feat: 'Endurance' },
  Whimsey: { feat: 'Improved Dirty Trick' }, Zeal: { crit: true },
};
/** Archetypes that change the eidolon or phantom. gone: there is none to calculate. level: the class level it counts as.
    sub: the only subtype; ownSub: no one else may take it. align: the summoner's alignments. evos: { class level: evolutions } as in PET_SUBTYPE.
    hp: bonus hit points by size. parts: ability bonuses at a level. text: [what to change, into what] in the subtype's text.
    of, as: the archetype gives class "of" the eidolon of class "as". form: the only base form. unarmed: no natural attacks. */
const PET_ARCH = {
  'Ancestral Inheritor': { of: 'Legendary Samurai', as: 'Summoner', form: 'Biped', unarmed: true, note: 'Spiritual guardian: an eidolon as for a summoner of your level. Always a biped, without claws, and it cannot take an evolution that gives a natural attack. It is proficient with the weapons you are.' },
  Ectoplasmatist: { gone: true }, 'Phantom Blade': { gone: true }, Exciter: { gone: true }, 'Soul Warden': { gone: true }, 'Totem Spiritualist': { gone: true },
  'Master Summoner': { level: n => Math.max(1, Math.floor(n / 2)), note: 'Lesser eidolon: it counts as an eidolon of half the summoner level.' },
  'Construct Caller': { sub: 'Inevitable', noCon: true, hp: { Small: 10, Medium: 20, Large: 30, Huge: 40 }, pool: n => n < 3 ? 0 : 1 + Math.floor((n - 3) / 4), text: [/DR 5\/chaotic/, 'DR 5/adamantine'], note: 'A construct eidolon: no Constitution, bonus hit points by size, any alignment.' },
  'Devil Binder': { sub: 'Devil', align: ['LE', 'LN'], bab: hd => Math.floor(hd / 2), maxAttacks: 3, parts: n => n >= 4 ? [{ a: 'Cha', src: 'Infernal binding', v: 2 * Math.floor(n / 4) }] : [], note: 'Infernal binding: half its Hit Dice as attack bonus. It smites chaos from 6th level instead of having devotion.', noDevotion: true },
  'Devil Impostor': { evos: { 4: ['skilled|Bluff', 'resistance|fire'] }, note: 'It always looks like a devil. From 4th level it may also take evolutions of the devil subtype; if it already resists fire, it is immune instead.' },
  'Fey Caller': { sub: 'Fey', ownSub: true, cls: ['Acrobatics', 'Diplomacy', 'Disguise', 'Escape Artist', 'Knowledge (nature)', 'Perform', 'Sleight of Hand', 'Use Magic Device'], note: 'It also counts as a fey.' },
  'Soulbound Summoner': { pool: n => [3, 5, 7, 9].filter(l => l <= n).length + 2 * [11, 15, 17, 19].filter(l => l <= n).length, note: 'It has your alignment. From 7th level it may take evolutions without meeting their subtype requirement.' },
  'First Worlder': { die: 6, bab: hd => Math.floor(hd / 2), good: ['ref', 'will'], cls: ['Acrobatics', 'Bluff', 'Climb', 'Craft', 'Diplomacy', 'Disguise', 'Escape Artist', 'Fly', 'Knowledge (geography)', 'Knowledge (nature)', 'Perception', 'Perform', 'Sense Motive', 'Sleight of Hand', 'Stealth', 'Swim', 'Use Magic Device'], note: 'A fey eidolon: d6 Hit Dice, half its Hit Dice as attack bonus, low-light vision instead of darkvision.' },
  'Morphic Savant': { pool: () => -1, ranks: -1, note: 'It has three base forms, each with its own evolutions; this shows the one chosen above.' },
  'Unwavering Conduit': { pool: () => -1, note: 'Its evolutions stay as first chosen. Resistance bonus on saves against conjuration, enchantment and transmutation.' },
  Pyroclast: { pool: () => -1, note: 'Fire resistance 10 (20 from 5th, immune from 10th) and vulnerability to cold.' },
  'Wild Caller (ARG)': { pool: n => Math.floor(n / 4) },
  'Shaitan Binder': { bipedPick: true, note: "It doesn't gain share spells." },
  Synthesist: { bare: true, note: 'Fused eidolon: you use its Strength, Dexterity, Constitution, attack bonus, armor and evolutions, its hit points are temporary hit points, and it has no skills or feats of its own.' },
  Broodmaster: { note: 'You summon two or more Small eidolons. All share the attack bonus and base saves; the Hit Dice, skill ranks, feats, armor bonus, ability bonus, evolution points and natural attacks shown here are the totals you divide between them.' },
  'Geist Channeler': { focus: { n: 'Emotionless', feat: 'Iron Will', skills: ['Knowledge (arcana)', 'Knowledge (religion)'], good: ['ref', 'will'] }, abil: { Str: null, Wis: 12 }, slams: 1, slam: n => n >= 20 ? '2d10' : n >= 15 ? '2d8' : n >= 10 ? '2d6' : n >= 5 ? '1d10' : '1d8', only: 'incorporeal', note: 'It manifests only as an incorporeal phantom.' },
  'Shadow Caller': { pet: 'phantom', focus: { n: 'Shade', feat: 'Lightning Reflexes', skills: ['Intimidate', 'Stealth'], good: ['ref', 'will'] } },
  'Grim Apostle': { foci: { Death: { feat: 'Fleet', skills: ['Knowledge (history)', 'Stealth'], good: ['fort', 'will'] }, Famine: { feat: 'Weapon Finesse', feat2: 'Power Attack', skills: ['Perception', 'Sense Motive'], good: ['ref', 'will'], slamUp: true, bite: true }, Pestilence: { feat: 'Great Fortitude', skills: ['Acrobatics', 'Heal'], good: ['fort', 'will'] }, War: { abil: { Str: 2, Dex: -2 }, grows: 'Str', crit: true, skills: ['Intimidate', 'Survival'], good: ['fort', 'ref'] } } },
  Involutionist: { focus: { n: 'Spirit phantom', skills: [], good: ['fort', 'ref'] }, note: 'Its two free skills come from the shaman spirit you chose (Adventurer\'s Guide table).' },
  Necrologist: { undead: true, note: 'An undead phantom: no Constitution, d8 Hit Dice with its Charisma modifier. Its slam damage misses the increases at 5th and 13th level.' },
  'Hag-Haunted': { abil: { Str: 14, Int: 9 } },
  'Ward Spiritualist': { die: 8, bab: hd => Math.floor(hd * 0.75), only: 'ectoplasmic', note: 'A kami phantom: d8 Hit Dice, attack bonus three-quarters of its Hit Dice, ectoplasmic form only.' },
  Quintessentialist: { note: 'An exemplar uses your own ability scores: type the difference under Other effects.' },
};
/** The entries above for the archetypes chosen that concern this class's eidolon or phantom. */
const petArchs = cls => C.archetypes.filter(a => PET_ARCH[a] && (!PET_ARCH[a].of || PET_ARCH[a].of === cls) && (!PET_ARCH[a].pet || PET_ARCH[a].pet === PETS[petLike(cls)])).map(a => PET_ARCH[a]);
/** The archetype that leaves the class without an eidolon or phantom of the usual kind, or ''. */
const petGone = cls => C.archetypes.find(a => (PET_ARCH[a] || {}).gone) || (C.archetypes.some(a => PET_ARCH[a]) ? '' : replacedBy(PETS[petLike(cls)]) || '');
const petLevel = (cls, n) => drakeOf(cls) ? drakeOf(cls).level(Math.min(n, 20)) : petArchs(cls).reduce((l, a) => a.level ? a.level(l) : l, Math.min(n, 20));
const petSet = cls => (C.pet || {})[cls] || {};

/* ----- base form ----- */
const PET_PLANT = ['Cactus', 'Conifer', 'Fungus', 'Leaf', 'Seaweed'];
const petSubtype = cls => cls === 'Summoner (Unchained)' ? optionNamed('eidolon-unchained-subtypes', pickedFor(cls, 'sub')[0]) : null;
const petWantsPlant = cls => C.archetypes.some(a => a === 'Leshy Caller' || a === 'Wild Caller (HotW)') || (petSubtype(cls) || {}).n === 'Plant';
/** "limbs [legs, 2], swim (2), reach [bite]" -> [{ k: 'limbs', c: 'legs' } twice, ...]. */
function petEvoList(text) {
  return String(text || '').split(/,\s*(?![^([]*[)\]])/).flatMap(part => {
    const name = lc(part).replace(/[([].*$/, '').trim(), bits = [...part.matchAll(/[([]([^)\]]*)[)\]]/g)].flatMap(m => m[1].split(/,\s*/)), times = +bits.find(b => /^\d+$/.test(b)) || 1;
    return name ? Array.from({ length: times }, () => ({ k: name, c: bits.find(b => !/^\d+$/.test(b)) || '' })) : [];
  });
}
/** The statistics a base form starts with. The plant forms are printed only in the Leshy Caller's text. */
function petForm(cls) {
  const uc = cls === 'Summoner (Unchained)', sub = petSubtype(cls); let n, text;
  if (petWantsPlant(cls)) { n = PET_PLANT.includes(petSet(cls).plant) ? petSet(cls).plant : 'Leaf'; text = (new RegExp(`\\n${n} \\([^)]*\\):([^\\n]+)`).exec((ARCH.get('leshy caller') || {}).text || '') || ['', ''])[1]; }
  else { const rec = optionNamed(uc ? 'eidolon-unchained-base-forms' : 'eidolon-base-forms', petArchs(cls).map(a => a.form).find(Boolean) || pickedFor(cls, 'form')[0]); if (!rec) return null; n = rec.n.replace(/ \(Unchained\)$/, ''); text = (/Starting Statistics:([^\n]+)/.exec(rec.text) || ['', ''])[1]; }
  const field = re => (re.exec(text) || ['', ''])[1].trim(), saves = field(/Saves:? ([^;]+)/), speed = field(/Speed:? ([^;]+)/).replace(/(\d+)f\b/, '$1');
  // an unchained form's free evolutions depend on the subtype: "Base Form: Biped (claws, limbs [arms], limbs [legs]) or serpentine (...)"
  const own = uc && sub ? (new RegExp(`\\b${n}(?:al)? \\(((?:[^()]|\\([^)]*\\))*)\\)`, 'i').exec((/Base Forms?:?\s*([^\n]+)/i.exec(sub.text) || ['', ''])[1]) || ['', ''])[1] : '';
  return { n, abil: Object.fromEntries([...text.matchAll(/(Str|Dex|Con|Int|Wis|Cha) (\d+)/g)].map(m => [m[1], +m[2]])), nat: +field(/\+(\d+) natural/) || 2, small: /Small\/Medium/.test(text),
    good: ['Fort', 'Ref', 'Will'].filter(s => new RegExp(`${s} \\(good\\)`).test(saves)).map(lc), speed: +/\d+/.exec(speed)[0], moves: Object.fromEntries([...speed.matchAll(/(climb|swim|fly) (\d+)/g)].map(m => [m[1], +m[2]])),
    evos: petEvoList(own || field(/Free Evolutions:? ([^;\n.]+)/) || lc(field(/Attack:? ([^;]+)/)).replace(/\d+ /g, '').replace(/tentacles/, 'tentacle mass').replace(/\([^)]*\)/g, '')) };
}
/** What the subtype has given by summoner level n: [[level, text]]. */
function petSubtypeLines(sub, n) {
  if (!sub) return []; const t = String(sub.text || ''), body = t.slice(t.search(/Base Evolutions?:/)).replace(/^Base Evolutions?:\s*/, '').replace(/ (At \d+th level, )/g, '\n$1');
  return body.split(/\n+/).filter(Boolean).map(p => [+(/^(?:Starting )?[Aa]t (\d+)/.exec(p) || [0, 1])[1], p]).filter(([l]) => l <= n);
}
/** Points a subtype, archetype or favored class bonus adds to the evolution pool (evoPool, 67-eidolon.js). */
const petPoolBonus = (cls, n) => petSubtypeLines(petSubtype(cls), n).filter(([, t]) => /adds? 1 point to (?:their|its) evolution pool/.test(t) && !/lose this ability/.test(t)).length + petArchs(cls).reduce((s, a) => s + (a.pool ? a.pool(n) : 0), 0) + fcbForCreature(/\b(eidolon|evolution pool)\b/, cls).pool +
  (/^Summoner/.test(petLike(cls)) ? chosenFeats().filter(f => /^Extra Evolution\b/i.test(f.n)).length : 0);

/* ----- evolutions in effect ----- */
/** Every evolution the eidolon has: { k: name in small letters, c: the choice, more: points typed above the listed cost, src }. */
function petEvos(cls, n, form) {
  const sub = petSubtype(cls), S = petSet(cls), out = form.evos.filter(e => !PET_ATTACKS[e.k] || !petArchs(cls).some(a => a.unarmed)).map(e => ({ k: e.k, c: e.c, base: true, src: 'Base form' }));
  const later = sub ? { ...(PET_SUBTYPE[sub.n] || {}), ...(sub.n === 'Elemental' ? { 8: PET_ELEMENT[S.element] || [] } : {}) } : {};
  for (const [l, list] of Object.entries(later)) if (+l <= n) for (const x of list) { const [k, c, until] = x.split('|'); if (!until || n <= +until) out.push({ k, c: c || (PET_FREE.has(k) ? (S.free || {})[l] : '') || '', open: PET_FREE.has(k) && !c && !(S.free || {})[l], src: `${sub.n} subtype, level ${l}` }); }
  for (const a of petArchs(cls)) for (const [l, list] of Object.entries(a.evos || {})) if (+l <= n) for (const x of list) { const [k, c] = x.split('|'); out.push({ k, c, src: `Archetype, level ${l}` }); }
  for (const r of evoRows(cls)) if (r.n) { const auto = evoAutoCost(cls, r); out.push({ k: evoKey(r.n), c: evoChoice(r), more: r.cost !== '' && r.cost != null && auto != null ? Math.max(0, +r.cost - auto) : 0, bought: true, src: 'Evolution' }); }
  return out;
}
/** What the subtype gives with a choice left to the summoner: [[level, 'ability increase' or 'skilled']]. */
const petFreeChoices = (cls, n) => Object.entries(PET_SUBTYPE[(petSubtype(cls) || {}).n] || {}).filter(([l]) => +l <= n).flatMap(([l, x]) => x.filter(e => PET_FREE.has(e)).map(e => [+l, e]));

/** A naturalist's animal focus on the eidolon: { n: hunter level, slots, picks }, from 4th level at two levels lower. */
function petFocus(cls) {
  const n = levelsIn(cls); if (!hasArch('Naturalist') || archKey(cls) !== 'summoner' || n < 4) return null; const slots = n >= 10 ? 2 : 1;
  return { n: n - 2, slots, picks: [...new Set(Object.values(petSet(cls).foci || {}))].filter(k => ANIMAL_FOCI[''][k]).slice(0, slots) };
}

/* ----- calculation ----- */
/** The parts an eidolon and a phantom share: ability scores to skills. b: what is particular to this one. */
function petBlock(R, cls, n, b) {
  const S = petSet(cls), hd = petHD(n), archs = petArchs(cls), increases = b.incs || PET_INCREASES, E = [], bare = archs.some(a => a.bare);
  if (!R.comp || R.comp.none) E.push(...companionGearFx()); // with an animal companion too, its gear is the animal's
  const feats = bare ? [] : [...b.feats, ...petFeats(cls, n)], has = f => feats.some(x => lc(x).replace(/\s*\(.*\)$/, '') === f), count = f => feats.filter(x => lc(x).replace(/\s*\(.*\)$/, '') === f).length;
  const ranks = {}; for (const s of [...b.freeSkills, ...(bare ? [] : byPosition(S.skills).filter(Boolean))]) ranks[s] = hd;
  for (const f of feats) { const fx = compFeatEffect(f, hd) || featEffect(f, s => ranks[s] || 0); if (fx && !/^improved natural armor/i.test(f)) E.push(...parseEffects(fx, 'Feat: ' + f)); }
  const fcb = fcbForCreature(new RegExp(`\\b${PETS[petLike(cls)]}\\b`), cls); // 75-companion-master.js
  const F = petFocus(cls); for (const k of F ? F.picks : []) E.push(...parseEffects(focusFx(ANIMAL_FOCI[''][k], F.n), `Animal focus: ${k}`));
  E.push(...b.fx, ...fcb.fx, ...parseEffects(S.effects, 'Other'));
  const abil = {}, M = {};
  for (const a of ABIL) {
    if (b.abil[a] == null) { abil[a] = { total: null, parts: [] }; M[a] = 0; continue; }
    const ups = increases.filter(l => l <= n && (S.incs || {})[l] === a).length;
    abil[a] = stat([{ src: 'Starting', v: b.abil[a] }, ...b.parts.filter(p => p.a === a), ...(ups ? [{ src: 'Ability score increases', v: ups }] : [])], t => t === a, E); M[a] = mod(abil[a].total);
  }
  const die = archs.find(a => a.die)?.die || b.die || (b.undead ? 8 : 10), body = b.undead ? 'Cha' : 'Con', bab = archs.find(a => a.bab)?.bab(hd) ?? hd, sz = SIZES[b.size] || [0, 0];
  const nat = count('improved natural armor'), acFx = E.filter(e => e.t === 'ac' && e.v != null).map(e => ({ src: e.src, type: e.type, v: e.v })); stack(acFx);
  const armorClass = base => { const parts = [{ src: '10', v: 10 }, { src: 'Dex', v: M.Dex, type: 'dex' }, ...base(M), ...(nat ? [{ src: 'Feat: Improved Natural Armor', v: nat, type: 'natural' }] : []), ...fcb.natural.map(x => ({ ...x, type: 'natural' })), ...(sz[0] ? [{ src: 'Size', v: sz[0], type: 'size' }] : []), ...acFx], on = parts.filter(p => p.on !== false), sum = ps => ps.reduce((s, p) => s + p.v, 0);
    return { total: sum(on), parts, touch: sum(on.filter(p => !['armor', 'natural', 'shield'].includes(p.type))), ff: sum(on.filter(p => p.type !== 'dodge')) - Math.max(0, M.Dex) }; };
  const tough = has('toughness') ? Math.max(3, hd) : 0, hpFx = E.filter(e => e.t === 'hp' && e.v != null).reduce((s, e) => s + e.v, 0);
  const hp = { avg: Math.floor(hd * (die + 1) / 2) + M[body] * hd + tough + hpFx, up: hd * (die / 2 + 1) + M[body] * hd + tough + hpFx };
  const byHand = archs.reduce((s, a) => s + (a.hp ? a.hp[b.size] || 0 : 0), 0); hp.avg += byHand; hp.up += byHand; // a construct's bonus for its size
  hp.total = hp.avg; hp.parts = [{ src: `${hd} HD × ${(die + 1) / 2}, rounded down`, v: Math.floor(hd * (die + 1) / 2) }, { src: `${body} ${sgn(M[body])} × ${hd}`, v: M[body] * hd }, ...(tough ? [{ src: 'Feat: Toughness', v: tough }] : []), ...(byHand ? [{ src: `Construct, ${b.size}`, v: byHand }] : []), ...(hpFx ? [{ src: 'Other', v: hpFx }] : [])];
  const save = {}; for (const [k, a] of [['fort', body], ['ref', 'Dex'], ['will', 'Wis']]) save[k] = stat([{ src: `Base save (${b.good.includes(k) ? 'good' : 'bad'})`, v: b.good.includes(k) ? PET_TABLE.good(hd) : PET_TABLE.bad(hd) }, { src: a, v: M[a] }], t => t === k || t === 'saves', E);
  const atkFx = stat([], t => t === 'attack', E).total, dmgFx = stat([], t => t === 'damage', E).total, finesse = b.abil.Str == null || ((has('weapon finesse') || eitrOn()) && M.Dex > M.Str); // Elephant in the Room: natural attacks are finesse weapons without the feat
  const hit = b.attacks.reduce((t, a) => t + a.count, 0), one = hit === 1, multi = has('multiattack') || (b.multiattack && n >= 9 && hit >= 3), primary = b.attacks.some(a => !a.secondary);
  const forKind = (f, k) => feats.some(x => lc(x).startsWith(f) && (featParam(x) ? attackKind(featParam(x)) === attackKind(k) : k === b.attacks[0].k));
  const attacks = b.attacks.map(a => {
    const secondary = !!a.secondary && primary, str = M.Str > 0 ? Math.floor(M.Str * (one || a.heavy ? 1.5 : secondary ? 0.5 : 1)) : M.Str;
    const die = forKind('improved natural attack', a.k) ? DIE_UP[a.dice] || a.dice : a.dice, dmg = str + dmgFx + (forKind('weapon specialization', a.k) ? 2 : 0);
    return { n: a.count > 1 ? `${a.count} ${/s$/.test(a.k) ? a.k : a.k + 's'}` : a.k, kind: attackKind(a.k), secondary, note: [a.note, forKind('improved critical', a.k) && !/19/.test(a.note || '') ? '19–20' : ''].filter(Boolean).join(', '),
      atk: bab + (finesse ? M.Dex : M.Str) + sz[0] + atkFx + (forKind('weapon focus', a.k) ? 1 : 0) - (secondary ? multi ? 2 : 5 : 0), dmg: `${die}${dmg ? ' ' + sgn(dmg) : ''}` };
  });
  const perHD = bare ? 0 : Math.max(1, b.perHD + M.Int + archs.reduce((s, a) => s + (a.ranks || 0), 0)), picked = bare ? [] : byPosition(S.skills).slice(0, perHD);
  const basic = archs.find(a => a.cls)?.cls || b.classSkills, extra = picked.filter(s => s && !basic.some(c => s === c || s.startsWith(c + ' (')) && !b.freeSkills.includes(s)).slice(0, archs.some(a => a.cls) ? 0 : b.extraClassSkills);
  const isClass = s => b.freeSkills.includes(s) || extra.includes(s) || basic.some(c => s === c || s.startsWith(c + ' ('));
  const skills = [...new Set([...b.freeSkills, ...picked.filter(Boolean)])].map(s => { const a = (D.skills.find(x => x.n === s) || {}).a || 'Int', size = s === 'Stealth' ? sz[0] * 4 : 0;
    const st = stat([{ src: 'Ranks', v: hd }, { src: a, v: M[a] }, ...(isClass(s) ? [{ src: 'Class skill', v: 3 }] : []), ...(size ? [{ src: 'Size', v: size }] : [])], t => lc(t) === 'skill:' + lc(s), E); return { n: s, total: st.total, parts: st.parts }; });
  const cmbAbil = SIZE_ORDER.indexOf(b.size) <= 2 ? M.Dex : M.Str;
  return { cls, pet: PETS[petLike(cls)], n, hd, die, bab, size: b.size, abil, M, hp, save, attacks, hit, skills, perHD, ranks: perHD * hd + fcb.ranks, fcb, feats, bare, armorClass, multi, init: stat([{ src: 'Dex', v: M.Dex }], t => t === 'init', E),
    cmb: bab + cmbAbil + sz[1], cmd: 10 + bab + M.Str + M.Dex + sz[1] + acFx.filter(raisesCmd).reduce((s, p) => s + p.v, 0), notes: [...archs.map(a => a.note), ...fcb.lines.map(([src, , t]) => `${src}: ${t}`), ...condEffects(E).map(e => `${e.src}: ${e.txt}`)].filter(Boolean), incLv: increases.filter(l => l <= n) };
}
function eidolonCalc(R, cls, n0) {
  const n = petLevel(cls, n0), form = petForm(cls); if (!form) return { cls, pet: 'eidolon', none: true };
  const uc = cls === 'Summoner (Unchained)', S = petSet(cls), sub = petSubtype(cls), evos = petEvos(cls, n, form), of = k => evos.filter(e => e.k === k), bought = k => evos.filter(e => e.k === k && !e.base);
  const big = of('large')[0], size = big ? (big.c === 'Huge' ? 'Huge' : 'Large') : S.size === 'Small' || (form.small && S.size !== 'Medium') ? 'Small' : 'Medium', by = (uc ? PET_SIZE_UC : PET_SIZE)[size] || {};
  const row = n - 1, slow = sub && sub.n === 'Astral' ? Math.max(1, Math.floor(n / 2)) - 1 : row, grow = PET_TABLE.eidolon[slow], armor = PET_TABLE.armor[row];
  const parts = [...['Str', 'Dex'].filter(() => grow).map(a => ({ a, src: `Str/Dex bonus (level ${n})`, v: grow })), ...['Str', 'Dex', 'Con'].filter(a => by[a]).map(a => ({ a, src: `Size: ${size}`, v: by[a] })),
    ...petArchs(cls).flatMap(a => a.parts ? a.parts(n) : []), ...of('ability increase').filter(e => ABIL.includes(e.c)).map(e => ({ a: e.c, src: e.src === 'Evolution' ? 'Evolution: Ability Increase' : e.src, v: 2 })), ...(form.n === 'Biped' && petArchs(cls).some(a => a.bipedPick) && ABIL.includes(S.biped) ? [{ a: S.biped, src: 'Archetype: Shaitan Binder', v: 2 }] : [])];
  // attacks: each attack evolution, one row a kind; "instead of claws" takes the base form's claws away
  const swap = evos.filter(e => /instead of claws/.test(e.c)).length, kinds = new Map();
  for (const e of evos) if (PET_ATTACKS[e.k] && !(e.k === 'claws' && e.base && swap)) { const [count, dice, secondary] = PET_ATTACKS[e.k], had = kinds.get(e.k);
    if (had && e.k === 'bite') had.heavy = true; else if (had) had.count += count; else kinds.set(e.k, { k: e.k, count, dice: petDice(dice, size), secondary }); }
  const about = k => evos.filter(e => e.c && attackKind(e.c) === attackKind(k)), energy = of('energy attacks')[0], reach0 = size === 'Huge' ? (form.n === 'Biped' ? 15 : 10) : size === 'Large' && form.n === 'Biped' ? 10 : 5;
  for (const a of kinds.values()) { const x = about(a.k).map(e => e.k), reach = reach0 + 5 * x.filter(k => k === 'reach').length;
    if (x.includes('improved damage')) a.dice = DIE_UP[a.dice] || a.dice;
    a.note = [energy && `plus 1d6 ${lc(energy.c || 'energy')}`, reach > 5 && `reach ${reach} ft.`, ...['grab', 'bleed', 'poison', 'pull', 'push'].filter(k => x.includes(k)), a.k === 'bite' && of('trip').length && 'trip'].filter(Boolean).join(', '); }
  const legs = bought('limbs').filter(e => /leg/.test(e.c)).length, speed = form.speed + 10 * legs + of('speed').reduce((s, e) => s + +e.c, 0), move = [`${speed} ft.`];
  for (const m of ['climb', 'swim']) { const k = bought(m).length, ft = form.moves[m] ? form.moves[m] + 20 * k : k ? speed + 20 * (k - 1) : 0; if (ft) move.push(`${m} ${ft} ft.`); }
  if (of('burrow').length) move.push(`burrow ${Math.floor(speed / 10) * 5} ft.`);
  const fly = bought('flight')[0]; let man = '';
  if (fly || form.moves.fly) { const magic = fly && /magic/.test(fly.c); man = magic ? 'perfect' : { Large: 'average', Huge: 'poor' }[size] || 'good'; move.push(`fly ${(form.moves.fly || speed) + 20 * bought('flight').reduce((s, e) => s + (e.more || 0), 0) + (form.moves.fly && size !== 'Small' && n >= 5 ? 40 : 0)} ft. (${man})`); }
  const armored = 2 * of('improved natural armor').length + (by.nat || 0), aeon = sub && sub.n === 'Aeon' ? Math.floor(armor / 2) : 0;
  const c = petBlock(R, cls, n, { size, abil: petArchs(cls).some(a => a.noCon) ? { ...form.abil, Con: null } : form.abil, parts, good: petArchs(cls).find(a => a.good)?.good || form.good, feats: [...(n >= 9 && [...kinds.values()].reduce((t, a) => t + a.count, 0) >= 3 ? ['Multiattack'] : []), ...(of('weapon training').length ? ['Simple Weapon Proficiency'] : [])], multiattack: true, attacks: [...kinds.values()],
    freeSkills: [], perHD: 6, extraClassSkills: 4, classSkills: ['Bluff', 'Craft', 'Knowledge (planes)', 'Perception', 'Sense Motive', 'Stealth', ...(man ? ['Fly'] : [])],
    fx: [...of('skilled').filter(e => e.c).map(e => ({ t: 'skill:' + e.c, type: 'racial', v: 8, src: e.src })), ...(size === 'Large' ? [{ t: 'skill:Fly', type: 'size', v: -2, src: 'Size' }] : size === 'Huge' ? [{ t: 'skill:Fly', type: 'size', v: -4, src: 'Size' }] : size === 'Small' ? [{ t: 'skill:Fly', type: 'size', v: 2, src: 'Size' }] : []),
      ...(form.moves.climb || of('climb').length ? [{ t: 'skill:Climb', type: 'racial', v: 8, src: 'Climb speed' }] : []), ...(form.moves.swim || of('swim').length ? [{ t: 'skill:Swim', type: 'racial', v: 8, src: 'Swim speed' }] : []), ...(man === 'perfect' || man === 'good' || man === 'poor' ? [{ t: 'skill:Fly', type: 'untyped', v: { perfect: 8, good: 4, poor: -4 }[man], src: 'Maneuverability' }] : [])] });
  c.ac = c.armorClass(() => [{ src: `Base form ${form.n}`, v: form.nat, type: 'natural' }, ...(armor ? [{ src: `Armor bonus (level ${n}; armor or natural armor, as you choose)`, v: armor - aeon, type: 'natural' }] : []), ...(aeon ? [{ src: 'Aeon subtype', v: aeon, type: 'deflection' }] : []), ...(armored ? [{ src: 'Evolutions and size', v: armored, type: 'natural' }] : [])]);
  c.form = form; c.sub = sub; c.speed = move.join(', '); c.evos = evos; c.max = evoMaxAttacks(cls, n0); c.natural = c.hit + (of('rake').length ? 1 : 0); c.rake = of('rake').length ? `rake 2 claws (${petDice('1d4', size)} ${sgn(c.M.Str)}) when it grapples` : '';
  c.special = [[1, 'Darkvision 60 ft., link, share spells'], [2, 'Evasion'], petArchs(cls).some(a => a.noDevotion) ? [6, `Smite chaos ${1 + Math.max(0, Math.floor((n - 6) / 4))}/day`] : [6, 'Devotion (+4 morale on Will saves against enchantment)'], [9, c.hit >= 3 ? 'Multiattack' : 'A second attack with one natural weapon at −5'], [14, 'Improved evasion']].filter(([l]) => l <= n).map(x => x[1]);
  c.lines = petSubtypeLines(sub, n).map(([l, t]) => [l, petArchs(cls).reduce((s, a) => a.text ? s.replace(...a.text) : s, t)]);
  return c;
}
function phantomCalc(R, cls, n0) {
  const n = petLevel(cls, n0), archs = petArchs(cls), S = petSet(cls), foci = archs.find(a => a.foci)?.foci, rec = optionNamed('phantom-focus', pickedFor(cls, 'phantom')[0]);
  const F = archs.find(a => a.focus)?.focus || (foci ? Object.assign({ n: S.focus in foci ? S.focus : 'War' }, foci[S.focus] || foci.War) : rec ? Object.assign({ n: rec.n, text: rec.text }, PET_FOCUS[rec.n]) : null);
  if (!F) return { cls, pet: 'phantom', none: true };
  const text = F.text || '', sk = /ranks in ([A-Z][\w ()]*?) and (?:in )?([A-Z][\w ()]*?) equal/.exec(text), sv = /Good Saves: (\w+) and (\w+)/.exec(text), SAVES = { Fortitude: 'fort', Reflex: 'ref', Will: 'will' };
  const row = n - 1, grow = PET_TABLE.phantom[row], armor = PET_TABLE.armor[row], size = ['Small', 'Large'].includes(S.size) ? S.size : 'Medium', undead = archs.some(a => a.undead), swap = F.grows, own = archs.find(a => a.abil)?.abil || {};
  const base = Object.assign({ Str: 12, Dex: 14, Con: 13, Int: 7, Wis: 10, Cha: 13 }, own, undead && { Con: null });
  const steps = ['1d6', '1d8', '1d10', '2d6', '2d8'], step = undead ? [1, 9, 17].filter(l => n >= l).length - 1 : Math.floor(row / 4), SMALL = { '1d6': '1d4', '1d8': '1d6', '1d10': '1d8', '2d6': '1d10', '2d8': '2d6' };
  const own1 = archs.find(a => a.slam), med = own1 ? own1.slam(n) : steps[step]; let dice = size === 'Small' ? SMALL[med] || med : size === 'Large' ? DIE_UP[med] || med : med; if (F.slamUp) dice = size === 'Small' ? med : DIE_UP[dice] || dice;
  const c = petBlock(R, cls, n, { size, undead, abil: base, parts: [...ABIL.filter(a => (F.abil || {})[a]).map(a => ({ a, src: `Focus: ${F.n}`, v: F.abil[a] })), ...(grow ? [swap || 'Dex', 'Cha'].map(a => ({ a, src: `${swap || 'Dex'}/Cha bonus (level ${n})`, v: grow })) : [])],
    good: F.good || (sv ? [SAVES[sv[1]], SAVES[sv[2]]] : ['fort', 'will']), feats: [F.feat, F.feat2].filter(Boolean), attacks: [{ k: F.bite ? 'bite' : 'slam', count: archs.find(a => a.slams)?.slams || 2, dice, note: F.crit ? (n >= 11 ? '19–20/×3' : '19–20') : '' }],
    freeSkills: F.skills || (sk ? [sk[1], sk[2]] : []), perHD: 4, extraClassSkills: 1, classSkills: ['Bluff', 'Craft', 'Fly', 'Intimidate', 'Knowledge (planes)', 'Perception', 'Sense Motive', 'Stealth'], fx: [] });
  const only = archs.find(a => a.only)?.only;
  c.focus = F; c.only = only;
  c.ecto = only === 'incorporeal' ? null : c.armorClass(() => [{ src: 'Ectoplasmic form', v: 2, type: 'natural' }, ...(armor ? [{ src: `Armor bonus (level ${n})`, v: armor, type: 'natural' }] : [])]);
  c.incorp = only === 'ectoplasmic' ? null : c.armorClass(M => [{ src: 'Incorporeal form', v: 2, type: 'dodge' }, { src: 'Cha (incorporeal)', v: Math.max(0, M.Cha), type: 'deflection' }, ...(armor ? [{ src: `Armor bonus (level ${n})`, v: armor, type: 'deflection' }] : [])]);
  c.ac = c.ecto || c.incorp; c.dr = c.ecto ? n >= 20 ? 'DR 15/—' : n >= 15 ? 'DR 15/magic' : n >= 10 ? 'DR 10/magic' : n >= 5 ? 'DR 5/magic' : 'DR 5/slashing' : ''; c.speed = `${30 + c.fcb.speed} ft.` + (n >= 9 && c.incorp ? ', fly 40 ft. (incorporeal)' : '');
  c.special = [[1, 'Darkvision 60 ft., link, share spells'], [3, `Deliver touch spells (${n >= 12 ? 50 : 30} ft.)`], [4, 'Magic attacks' + (n >= 10 ? ' (and its alignment)' : '')], [6, undead || replacedBy('devotion') ? '' : 'Devotion (+4 morale on Will saves against enchantment)'], [9, c.incorp ? 'Incorporeal flight' : '']].filter(([l, t]) => t && l <= n).map(x => x[1]);
  const at = [...text.matchAll(/\n+([^\n:]{3,60}?)(?: \((?:Su|Ex|Sp)\))?: ([^\n]+)/g)].map(m => [+(/reaches (\d+)th level/.exec(m[2]) || [0, 1])[1], m[1], m[2]]).filter(([l, name]) => l <= n && !/^(Skills|Good Saves)$/.test(name));
  c.lines = at.map(([l, name, t]) => [l, `${name}: ${t}`]);
  return c;
}
const PET_CALC = { eidolon: (...a) => eidolonCalc(...a), phantom: (...a) => phantomCalc(...a), drake: (...a) => drakeCalc(...a) }; // drake: 75-drake.js
/** R.pets: the eidolon, phantom or drake of every class that has one. */
function petsCalc(R) {
  const out = {}; for (const [cls, n] of heldClasses()) if (PETS[petLike(cls)] && n >= 1 && !petGone(cls)) out[cls] = PET_CALC[PETS[petLike(cls)]](R, cls, n);
  return out;
}
