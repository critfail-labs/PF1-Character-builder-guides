/* ---------- what an evolution asks for ----------
   The requirements and limits written in each evolution's text (Archives of Nethys: SummonerEvolutions.aspx and
   SummonerUCEvolutions.aspx, read 2026-12-27): base form, limbs, tail, other evolutions, Charisma, subtype, how often it may be
   taken. The minimum level is in the data (r.min) and the cost in EVO (67-eidolon.js). evoProblems() names what doesn't fit; the
   card shows it beside the evolution, the open items count it, and quick building only takes evolutions without a problem. */
const EVO_FIENDS = 'Agathion,Daemon,Demon,Devil,Div,Elemental,Protean,Psychopomp', EVO_BEASTS = 'Daemon,Demon,Devil,Elemental,Protean';
/** Subtypes an unchained eidolon must have for an evolution. */
const EVO_SUBS = Object.fromEntries(Object.entries({
  [EVO_FIENDS]: 'bite,claws,pincers,sting,tail,tail slap,gore,swallow whole', [EVO_BEASTS]: 'mount,poison,trip', 'Daemon,Demon,Protean': 'tentacle,web',
  Aberrant: 'basic psychic magic,intermediate psychic magic,advanced psychic magic,superior psychic magic,tentacle mass', 'Aberrant,Daemon,Demon': 'blood frenzy',
  'Aberrant,Protean': 'alien consciousness', 'Aberrant,Elemental': 'amorphous', 'Aberrant,Daemon,Demon,Devil': 'disease',
}).flatMap(([subs, list]) => list.split(',').map(k => [k, subs.split(',')])));
EVO_SUBS.tentacle.push('Kyton'); EVO_SUBS.web.push('Kyton'); // "Kyton eidolons gain access to the tentacle and web evolutions"
const EVO_FORMS = { pounce: ['Quadruped'], rake: ['Quadruped'], trample: ['Biped', 'Quadruped'], constrict: ['Serpentine'], mount: ['Aquatic', 'Quadruped', 'Serpentine'] };
/** Another evolution that must be there first. */
const EVO_AFTER = { rend: 'claws', web: 'climb', blindsight: 'blindsense', 'swallow whole': 'grab', constrict: 'grab', trip: 'bite', 'channel resistance': 'undead appearance', lifesense: 'undead appearance', 'keen scent': 'gills', 'rider bond': 'mount',
  'minor magic': 'basic magic', 'major magic': 'minor magic', 'ultimate magic': 'major magic', 'intermediate psychic magic': 'basic psychic magic', 'advanced psychic magic': 'intermediate psychic magic', 'superior psychic magic': 'advanced psychic magic' };
const EVO_CHA = { 'basic magic': 10, 'minor magic': 11, 'major magic': 12, 'ultimate magic': 13, 'dimension door': 14, 'basic psychic magic': 10, 'intermediate psychic magic': 11, 'advanced psychic magic': 12, 'superior psychic magic': 13 };
/** Evolutions that may be bought more than once; those in the second set only with another choice each time. */
const EVO_AGAIN = new Set(['climb', 'swim', 'claws', 'hooves', 'pincers', 'slam', 'sting', 'tail', 'tail slap', 'tentacle', 'limbs', 'head', 'ability increase', 'improved natural armor']);
const EVO_OTHER = new Set(['improved damage', 'pull', 'push', 'bleed', 'resistance', 'immunity', 'skilled', 'basic magic', 'minor magic', 'major magic', 'ultimate magic', 'shared slot', 'basic psychic magic', 'intermediate psychic magic', 'advanced psychic magic', 'superior psychic magic']);
const EVO_GRABS = ['bite', 'claw', 'pincer', 'slam', 'tail slap', 'tentacle', 'tentacle mass'];
const TWIN_ONLY = new Set(['shared evolution', 'extra feat', 'shared slot']);
/** Evolutions a half-elf's wild caller can't take, and the skills left for Skilled (Advanced Race Guide). */
const WILD_CALLER_BARS = new Set('basic magic,magic attacks,unnatural aura,energy attacks,immunity,weapon training,channel resistance,head,minor magic,undead appearance,damage reduction,frightful presence,major magic,breath weapon,spell resistance,dimension door,incorporeal form,lifesense,no breath,ultimate magic'.split(','));
const WILD_CALLER_SKILLS = ['Acrobatics', 'Climb', 'Escape Artist', 'Fly', 'Intimidate', 'Perception', 'Survival', 'Swim'];

/** Pairs of limbs of a kind: arms, legs or both. */
const evoLimbs = (evos, kind) => evos.filter(e => e.k === 'limbs' && (!kind || (/leg/.test(e.c) ? 'legs' : 'arms') === kind)).length;
/** Whether one more evolution (a row for C.evo) would fit beside those bought. */
function evoFits(cls, n, form, row) {
  const rows = evoRows(cls), l = petLevel(cls, n); if (!form.n) return true; rows.push(row);
  try { return !evoProblems({ cls, n: l, form, evos: petEvos(cls, l, form), sub: petSubtype(cls) }).rows[rows.length - 1]; } finally { rows.pop(); }
}
/** What is wrong with the evolutions bought: { rows: { place in C.evo[class]: [texts] }, all: [texts about the whole eidolon] }.
    n: the effective level, evos: petEvos(), cha: the eidolon's Charisma (left out: not checked). */
function evoProblems({ cls, n, form, evos, cha, sub, defense = [] }) {
  const uc = petLike(cls) === 'Summoner (Unchained)', out = { rows: {}, all: [] }, seen = {}, has = k => evos.some(e => e.k === k), times = k => evos.filter(e => e.k === k).length, bought = evos.filter(e => e.bought);
  const freed = hasArch('Soulbound Summoner') && n >= 7, subs = [sub && sub.n, hasArch('Devil Impostor') && n >= 4 && 'Devil'].filter(Boolean), twin = hasArch('Twinned Summoner'), barred = hasArch('Wild Caller (ARG)');
  const own = k => evos.filter(e => e.k === k && !/instead of claws/.test(e.c)).length, massGrab = evos.some(e => e.k === 'grab' && e.c === 'tentacle mass');
  // each pair of arms carries one pair of claws or pincers or a slam; one pair of legs may carry claws or hooves
  const arms = evoLimbs(evos, 'arms'), pairs = arms + Math.min(1, evoLimbs(evos, 'legs')), onArms = own('pincers') + own('slam'), onAny = own('claws') + own('hooves');
  for (const e of bought) {
    const bad = [], k = e.k, say = t => bad.push(t), rec = (seen[k] = seen[k] || []);
    if (e.min > n) say(`needs summoner level ${e.min}`);
    if (EVO_FORMS[k] && !EVO_FORMS[k].includes(form.n) && !(k === 'constrict' && massGrab) && !(uc && k === 'mount' && form.n === 'Aquatic')) say(`only for a ${EVO_FORMS[k].join(', ').replace(/, (\w+)$/, ' or $1').toLowerCase()} base form`);
    if (uc && EVO_SUBS[k] && !freed && !EVO_SUBS[k].some(s => subs.includes(s))) say(`the subtype must be ${EVO_SUBS[k].join(', ').replace(/, (\w+)$/, ' or $1')}`);
    if (EVO_AFTER[k] && !has(EVO_AFTER[k]) && !(k === 'web' && form.moves.climb)) say(`needs the ${EVO_AFTER[k]} evolution`);
    if (k === 'keen scent' && !has('scent')) say('needs the scent evolution');
    if (EVO_CHA[k] && cha != null && cha < EVO_CHA[k]) say(`the eidolon needs Charisma ${EVO_CHA[k]}`);
    if (TWIN_ONLY.has(k) && !twin && !(sub && sub.n === 'Twinned')) say('only for a twinned eidolon');
    if (k === 'claws' && pairs < onAny + onArms) say('needs a pair of limbs for each pair of claws');
    if (k === 'hooves' && !e.c && pairs < onAny + onArms) say('needs a pair of limbs of its own');
    if ((k === 'pincers' || k === 'slam') && !/instead/.test(e.c) && (arms < onArms || pairs < onAny + onArms)) say('needs a pair of arms of its own (or choose "instead of claws")');
    if (/instead of claws/.test(e.c) && !form.evos.some(x => x.k === 'claws')) say('this base form has no claws to give up');
    if ((k === 'sting' || k === 'tail slap') && times(k) > times('tail')) say(`needs a tail for each ${k}`);
    if (k === 'wing buffet' && !evos.some(x => x.k === 'flight' && !/magic/.test(x.c))) say('needs flight with wings');
    if (k === 'swallow whole' && !evos.some(x => x.k === 'grab' && x.c === 'bite')) say('needs grab on the bite');
    if (EVO_ASK[k] === EVO_ONE_ATTACK || k === 'poison') { if (!e.c) say('choose the attack'); else if (!evos.some(x => attackKind(x.k) === attackKind(e.c) && PET_ATTACKS[x.k])) say(`it has no ${attackKind(e.c)} attack`); }
    if (k === 'grab' && e.c && !EVO_GRABS.includes(attackKind(e.c))) say('works with a bite, claws, pincers, slam, tail slap or tentacle');
    if (k === 'large' && petSet(cls).size === 'Small') say('it must be Medium first');
    if (k === 'large' && e.c === 'Huge' && n < 13) say('Huge needs summoner level 13');
    if (k === 'damage reduction' && uc && !petSubtypeDefense(sub, n).some(d => d[0] === 'dr')) say('the subtype must give damage reduction already');
    if (k === 'damage reduction' && !uc && /10/.test(e.c) && n < 12) say('DR 10 needs summoner level 12');
    if (k === 'damage reduction' && !uc && e.c && C.alignment && !hasArch('First Worlder')) { const o = { good: 'E', evil: 'G', lawful: 'C', chaotic: 'L' }[/\/(\w+)/.exec(e.c)[1]]; if (!C.alignment.includes(o)) say('it must be beaten by the opposite of its own alignment'); }
    if (k === 'celestial appearance' && C.alignment && !/G/.test(C.alignment)) say('for good summoners');
    if (k === 'fiendish appearance' && C.alignment && !/E/.test(C.alignment)) say('for evil summoners');
    if (k === 'alignment smite' && (/E/.test(C.alignment || '') || C.alignment === 'N')) say('not for evil or neutral summoners');
    if (barred && WILD_CALLER_BARS.has(k)) say('a wild caller can\'t choose it');
    if (barred && k === 'skilled' && e.c && !WILD_CALLER_SKILLS.includes(e.c)) say(`a wild caller's eidolon may choose ${WILD_CALLER_SKILLS.join(', ')}`);
    if (k === 'ability increase') { const most = 1 + Math.floor(n / 6); if (e.c && rec.filter(x => x === e.c).length >= most) say(`${e.c} at most ${most === 1 ? 'once' : most + ' times'} at this level`); }
    else if (k === 'improved natural armor') { const most = 1 + Math.floor(n / 5); if (rec.length + form.evos.filter(x => x.k === k).length >= most) say(`at most ${most === 1 ? 'once' : most + ' times'} at this level`); }
    else if (EVO_OTHER.has(k) ? rec.includes(e.c) : !EVO_AGAIN.has(k) && rec.length) say(EVO_OTHER.has(k) ? 'again only with another choice' : 'can be taken only once');
    rec.push(e.c); if (bad.length) out.rows[e.i] = bad;
  }
  if (hasArch('Storm Caller') && !defense.some(t => /^(resist|immune).*electricity/.test(t))) out.all.push('A storm caller\'s eidolon needs resistance or immunity to electricity, or it is nauseated.');
  if (bought.some(e => e.k === 'pull') && !evos.some(e => e.k === 'reach') && !(evos.some(e => e.k === 'large') && (form.n === 'Biped' || evos.some(e => e.c === 'Huge')))) out.all.push('Pull needs a reach of 10 feet or more.');
  return out;
}
