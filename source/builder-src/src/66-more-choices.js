/* ---------- choices the class tables don't name ----------
   Options the rules let a player take in place of something the class gives (monk vows, dares, renowned deeds, battle
   standards, advanced versatile performances), at a price (bardic masterpieces), or that only an archetype's text describes
   (ranger traps, hunter's tricks, qinggong ki powers), plus the picks of the NPC classes. They are rows of CLASS_CHOICES
   (66-class-choices.js) added here; every option in place of something is optional, so nobody has to answer it.
   What a pick takes away: featureSwap() crosses out class features (replacedBy, 30-calc.js), pickSwap() removes one bonus
   feat or versatile performance from the class table (takenAt, 30-calc.js). */
const addChoices = (classes, specs) => { for (const cls of [].concat(classes)) (CLASS_CHOICES[cls] = CLASS_CHOICES[cls] || []).push(...specs); };
/** What the character picked for choice id of a class at class level k (first pick there), '' if nothing. */
const pickedAt = (cls, id, k) => (((C.choices || {})[cls] || {})[id] || {})[k] || '';
const picksOf = (cls, id) => Object.values(((C.choices || {})[cls] || {})[id] || {}).filter(Boolean);
/** As many rows as picks made plus an empty one, all at class level k: for lists a player may take any number from. */
const growing = (cls, id, k = 1) => () => Array(picksOf(cls, id).length + 1).fill(k);

/* ----- NPC classes ----- */
addChoices('Expert', [{ id: 'skill', at: 1, num: 10, from: () => D.skills.filter(s => !s.bgonly).map(s => ({ n: s.n, cs: { add: [s.n] } })), label: 'Class skill (any ten)' }]);
addChoices('Commoner', [{ id: 'weapon', at: 1, from: () => D.equipment.filter(e => e.g === 'weapons-simple' && e.cat && !/ammun|unarmed/i.test(e.cat)).map(e => ({ n: e.n, text: '', wields: e.n })), label: 'The one simple weapon you are proficient with' }]);
/** Weapons a class choice makes the character proficient with (records with "wields"), for profSources (13-proficiency.js). */
const choiceProfs = () => heldClasses().flatMap(([cls, n]) => choicesHeld(cls, n).filter(r => r.wields).map(r => profSource(`${cls}: chosen weapon`, { names: [weaponKey(r.wields)] })));

/* ----- monk vows (Ultimate Magic): ki for a promise; the ability to take them replaces still mind ----- */
const VOW_KI = { Celibacy: 5, Chains: 3, Cleanliness: 5, Fasting: 6, Peace: 5, Poverty: 1, Silence: 6, Truth: 5 }; // one ki point per so many monk levels
const vowKi = (v, n) => { const per = VOW_KI[Object.keys(VOW_KI).find(k => lc(k) === lc(v))]; return per ? Math.max(1, Math.floor(n / per)) : 0; };
/** Extra ki points from the vows of a monk class. */
const vowKiTotal = (cls, n) => [...new Set(picksOf(cls, 'vow').map(lc))].reduce((s, v) => s + vowKi(v, n), 0);
const VOW_FX = { chains: 'attack -1; ac -1; speed -10' };
for (const cls of ['Monk', 'Monk (Unchained)']) addChoices(cls, [{ id: 'vow', at: growing(cls, 'vow'), optional: true, hide: s => !!archetypeLoses('still mind') && !pickedAt(cls, 'vow', s.key), from: () => (COPT.get('monk-vows') || []).map(r => Object.assign({}, r, { fx: VOW_FX[lc(r.n)] })), label: 'Vow (optional, in place of still mind)',
  info: (R, n, v) => v && vowKi(v, n) ? `<b>+${vowKi(v, n)} ki</b>${n < (cls === 'Monk' ? 4 : 3) ? ' once you have a ki pool' : ''}. All your vows together: +${vowKiTotal(cls, n)} ki. Breaking a vow empties the ki pool until you atone.` : '' }]);

/* ----- bardic masterpieces (Ultimate Magic and later books) and skald sagas: paid with a spell known or a feat ----- */
const PIECE_GROUPS = { Bard: ['bard-masterpieces'], Skald: ['bard-masterpieces', 'skald-sagas'] };
const PIECES = {};
/** The masterpieces a class may learn, with their prerequisite and price read from the text: { kinds, ranks, costLevel, byFeat (may be paid with a feat) }. */
function masterpieces(cls) {
  return PIECES[cls] || (PIECES[cls] = PIECE_GROUPS[cls].flatMap(g => COPT.get(g) || []).map(r => {
    const text = String(r.text || ''), pre = (/Prerequisites?: ?([^\n]+)/.exec(text) || [])[1] || r.pre || '', cost = (/Cost: ?([^\n]+)/.exec(text) || [])[1] || '';
    const kinds = [...new Set([...pre.matchAll(/P(?:er|re)form \(([^)]+)\)/g)].flatMap(m => m[1].split(/,\s*(?:or\s+)?|\s+or\s+/)).map(k => lc(k).replace(/ instruments?$/, '').replace(/^strings$/, 'string').replace(/^wing$/, 'wind').trim()).filter(Boolean))];
    const perform = pre.slice(Math.max(0, pre.search(/P(?:er|re)form/)));
    return Object.assign({}, r, { kinds, ranks: +(/(\d+) ranks/.exec(perform) || [0, 0])[1], costLevel: +(/(\d)(?:st|nd|rd|th)-level/.exec(cost) || [0, 0])[1], byFeat: /feat/i.test(cost) });
  }));
}
const performName = kind => Object.values(PERFORM_TYPES).find(p => lc(p).includes('(' + kind)) || `Perform (${kind})`;
const masterpieceNamed = (cls, n) => masterpieces(cls).find(r => coptKey(r.n) === coptKey(n));
const pieceRanks = r => Math.max(0, ...r.kinds.map(k => ranksIn(performName(k))));
const piecePaid = (cls, key) => (((C.choices || {})[cls] || {}).piecePay || {})[key] || 'spell';
/** Every masterpiece of a class: [{ rec, key, pay }]; pay: 'spell', 'versatile' or the key of the feat slot spent. */
const piecesOf = cls => PIECE_GROUPS[cls] ? Object.entries(((C.choices || {})[cls] || {}).piece || {}).map(([key, n]) => ({ rec: n && masterpieceNamed(cls, n), key, pay: piecePaid(cls, key) })).filter(p => p.rec) : [];
/** Spells known given up for masterpieces, as a list of spell levels (read by casterCalc, 30-calc.js). */
const pieceSpells = cls => piecesOf(cls).filter(p => p.pay === 'spell' && p.rec.costLevel).map(p => p.rec.costLevel);
/** The masterpiece bought with a feat slot, or undefined (read by featSlots, 30-calc.js). */
const pieceInSlot = key => heldClasses().flatMap(([cls]) => piecesOf(cls)).find(p => p.pay === key);
const pieceFeat = p => `Bardic Masterpiece: ${p.rec.n.replace(/\s*\([^)]*\)$/, '')}`;
function pieceInfo(R, n, v, s) {
  const r = v && masterpieceNamed(s.cls, v); if (!r) return v ? '' : 'Learned with a spell known or a feat. The list shows every masterpiece; you need the Perform ranks it asks for.';
  const have = pieceRanks(r), pay = piecePaid(s.cls, s.key), advanced = levelsWithPick(s.cls, 'advanced', /^Masterpiece/i).length;
  const open = featSlots().filter(f => f.bonus == null && !f.allow && (!f.fixed || f.piece === s.key) && !C.feats[f.key]);
  const opts = [...(r.costLevel ? [['spell', `a ${nth(r.costLevel)}-level spell known`]] : []), ...(r.byFeat ? open.map(f => [f.key, `feat: ${lc(f.why)}`]) : []), ...(advanced ? [['versatile', 'advanced versatile performance']] : [])];
  const short = r.ranks > have ? `<span class="warn">needs ${r.ranks} ranks in ${esc(r.kinds.map(performName).join(' or '))} (you have ${have})</span> ` : '';
  const noSpell = pay === 'spell' && r.costLevel && !((R.casterCalc || []).some(K => K.known && K.known[r.costLevel])) ? `<span class="warn">you don't know ${nth(r.costLevel)}-level spells yet</span> ` : '';
  return `${short}${noSpell}Paid with ${sel(`choices.${s.cls}.piecePay.${s.key}`, opts, 'style="max-width:260px"')}. Will save DC ${10 + Math.floor(n / 2) + (R.mod.Cha || 0)}.`;
}
for (const cls of Object.keys(PIECE_GROUPS)) addChoices(cls, [{ id: 'piece', at: growing(cls, 'piece'), optional: true, from: () => masterpieces(cls), label: `Bardic masterpiece${cls === 'Skald' ? ' or saga' : ''} (optional)`, info: pieceInfo }]);

/* ----- advanced versatile performance (Blood of the Beast): from 6th level, in place of a further versatile performance ----- */
const levelsWithPick = (cls, id, re) => Object.entries(((C.choices || {})[cls] || {})[id] || {}).filter(([, v]) => v && re.test(v)).map(([k]) => parseInt(k, 10));
const VP_LEVELS = { Bard: [6, 10, 14, 18], Skald: [7, 12, 17] };
const EXPANDED_SKILLS = ['Bluff', 'Diplomacy', 'Disguise', 'Escape Artist', 'Handle Animal', 'Intimidate', 'Sense Motive', 'Use Magic Device'];
const performsPicked = (cls, k) => [...new Set([...(cls === 'Bard' ? Object.entries(C.vp || {}).filter(([l, v]) => v && +l < k && !versatileSwapped('Bard', +l)).map(([, v]) => v) : pickedFor(cls, 'vp', k - 1))])];
const PERFORM_WEAPONS = { act: 'Close, Double', comedy: 'Flails, Thrown', dance: 'Monk, Spears', keyboard: 'Hammers, Siege Engines', oratory: 'Blades, Heavy|Blades, Light', percussion: 'Close, Hammers', sing: 'Close, Natural', string: 'Axes, Bows' };
const performWeapons = s => { const groups = new Set(performsPicked(s.cls, s.k).flatMap(p => { const kind = Object.keys(PERFORM_WEAPONS).find(k => lc(p).includes('(' + k)); return kind ? PERFORM_WEAPONS[kind].split(/\||, (?!Heavy|Light)/).map(lc) : []; }));
  return D.equipment.filter(e => /^weapons-(simple|martial|exotic|firearm)$/.test(e.g || '') && e.cat && groupsOf(e.n).some(g => groups.has(lc(g)))).map(e => ({ n: e.n, text: '', wields: e.n })); };
const advancedIs = re => s => !re.test(pickedAt(s.cls, 'advanced', s.k));
/** True when an advanced versatile performance was taken in place of the Perform skill of class level k. */
const versatileSwapped = (cls, k) => !!pickedAt(cls, 'advanced', k) && (VP_LEVELS[cls] || []).includes(k);
for (const cls of Object.keys(VP_LEVELS)) addChoices(cls, [
  { id: 'advanced', at: VP_LEVELS[cls], repl: 'versatile performance', optional: true, grp: 'bard-adv-versatile-performances', label: 'Advanced versatile performance (optional, in place of a Perform skill)' },
  { id: 'advancedWeapon', at: VP_LEVELS[cls], hide: advancedIs(/^Martial/i), under: { id: 'advanced' }, from: performWeapons, label: 'Martial performance: weapon', info: () => 'You are proficient with it. If you already were, take Weapon Focus with it as a bonus feat instead (add it on the Feats tab).' },
  { id: 'advancedSkill', at: VP_LEVELS[cls], hide: advancedIs(/^Expanded/i), under: { id: 'advanced' }, from: s => performsPicked(s.cls, s.k).flatMap(p => EXPANDED_SKILLS.filter(x => !vpSkills(p).includes(x)).map(x => ({ n: `${p}: ${x}`, text: '' }))), label: 'Expanded versatility: Perform skill and the skill it covers' }]);
/** Skills that expanded versatility adds to one Perform skill. */
const expandedVersatility = perf => Object.keys(VP_LEVELS).flatMap(cls => picksOf(cls, 'advancedSkill').filter(v => v.startsWith(perf + ': ')).map(v => v.slice(perf.length + 2)));

/* ----- gunslinger and swashbuckler: dares in place of a bonus feat, renowned deeds in place of deeds, true grit ----- */
const DARE_LEVELS = [4, 8, 12, 16, 20];
for (const cls of ['Gunslinger', 'Swashbuckler']) addChoices(cls, [{ id: 'dare', at: DARE_LEVELS, optional: true, hide: s => !rowFeatures(cls, s.k, true).some(f => /^bonus feat$/i.test(f)) || !!archetypeTakes(cls, 'bonus feat', s.k) || noBaseBonusFeats(cls), grp: 'gunslinger-dares', label: 'Dare (optional, in place of the bonus feat)', info: () => `Active while you have no ${cls === 'Gunslinger' ? 'grit' : 'panache'} left.` }]);
addChoices('Gunslinger', [{ id: 'trueGrit', at: 20, num: 2, repl: 'true grit', from: () => (COPT.get('gunslinger-deeds') || []), label: 'True grit: deed', info: () => 'Costs no grit while you have at least 1 grit point.' }]);
// [renowned deed, class level, deeds it replaces, how many more of that level it replaces]
const RENOWNED = { Gunslinger: [['Thundering Shot', 1, ["gunslinger's dodge"]], ['Gruesome Parry', 7, ['dead shot']], ['Lethal Patience', 15, ["slinger's luck"]]],
  Swashbuckler: [['Vengeful Heart', 1, ['derring-do']], ['Hilt Hammer', 3, []], ['Dodging Dance', 7, ["swashbuckler's grace"]], ['Vengeful Soul', 11, ['subtle blade', 'cheat death']]] };
const renownedRow = (cls, k) => { const v = pickedAt(cls, 'renowned', k); return v && RENOWNED[cls].find(r => r[1] === k && coptKey(r[0]) === coptKey(v)); };
const deedsAt = (cls, k) => rowFeatures(cls, k, true).filter(f => (COPT.get(lc(cls) + '-deeds') || []).some(r => coptKey(r.n) === lc(f)));
for (const cls of Object.keys(RENOWNED)) addChoices(cls, [
  { id: 'renowned', at: RENOWNED[cls].map(r => r[1]), optional: true, from: s => (COPT.get(lc(cls) + '-deeds') || []).filter(o => RENOWNED[cls].some(r => r[1] === s.k && coptKey(r[0]) === coptKey(o.n))), fit: (r, s) => coptKey(r.n) !== 'vengeful soul' || /vengeful heart/i.test(pickedAt(cls, 'renowned', 1)), label: 'Renowned deed (optional, in place of two deeds)' },
  { id: 'renownedFor', at: RENOWNED[cls].map(r => r[1]), hide: s => !renownedRow(cls, s.k), under: { id: 'renowned' }, from: s => { const row = renownedRow(cls, s.k); return row ? deedsAt(cls, s.k).filter(n => !row[2].includes(lc(n))).map(n => ({ n: cap(n), text: '' })) : []; }, label: 'The other deed it replaces' }]);

/* ----- capstones that ask for a pick: metakinetic master, remade self ----- */
const METAKINESIS = [['Empower', 1], ['Maximize', 2], ['Quicken', 3], ['Twice', 4]].map(([n, burn]) => ({ n, text: `This metakinesis costs ${burn - 1} burn in place of ${burn}.` }));
addChoices('Kineticist', [{ id: 'metakinetic', at: 19, repl: 'metakinetic master', from: () => METAKINESIS, label: 'Metakinetic master: metakinesis' }]);
const REMADE = { 'Arcane Sight': '', 'Fly': () => `speed:fly =${['medium', 'heavy'].includes(armorWorn()) ? 40 : 60}; skill:Fly +${halfLevel(levelsIn('Psychic'))}`, 'Haste': 'attack +1; ac dodge +1; ref dodge +1; speed enhancement +30', 'Heroism': 'attack morale +2; saves morale +2; skills morale +2', 'Nondetection': '', 'Tongues': '' };
addChoices('Psychic', [{ id: 'remade', at: 20, repl: 'remade self', from: () => Object.entries(REMADE).map(([n, fx]) => ({ n, fx, text: `Always on you. ${fx ? 'Counted in your numbers. ' : ''}${(spellNamed(n) || {}).text || ''}` })), label: 'Remade self: constant spell' }]);

/* ----- cavalier and samurai: a battle standard in place of the banner (Chronicle of Legends) ----- */
for (const cls of ['Cavalier', 'Samurai']) addChoices(cls, [{ id: 'standard', at: () => hasArch('Standard Bearer') ? 1 : 5, optional: true, hide: () => !hasArch('Standard Bearer') && !!archetypeLoses('banner'), grp: 'cavalier-banners', label: 'Battle standard (optional, in place of banner and greater banner)' }]);

/* ----- hunters: the ward aspect of a warden's ward the hunter is attuned to ----- */
addChoices('Hunter', [{ id: 'ward', at: 1, optional: true, repl: 'animal focus', grp: 'hunter-ward-aspects', label: 'Ward aspect you are attuned to (optional)', info: (R, n) => `Used on yourself in place of an animal focus within ${n} mile${n === 1 ? '' : 's'} of the ward; attuning takes 30 minutes beside it.` }]);

/* ----- ranger traps, hunter's tricks and ki powers that an archetype lets the character learn ----- */
const TRAPS = () => (COPT.get('ranger-traps') || []).filter(r => !/^snare trap/i.test(r.n));
/** [class, archetype, class levels, uses per day, DC, what else it knows, true when a trap takes the place of another pick] */
const TRAP_LEARNERS = [
  ['Ranger', 'Trapper', [5, ...everyLevel(7, 2, 19)], 'level'], ['Druid', 'Survivor', everyLevel(4, 2, 20), 'level'], ['Hunter', 'Patient Ambusher', everyLevel(3, 3, 18), 'level'],
  ['Gunslinger', 'Commando', [5, 9, 13, 17], 'wis', true], ['Magus', 'Spell Trapper', growing('Magus', 'trap', 4), 'slot', true]];
for (const [cls, arch, at, uses, other] of TRAP_LEARNERS) addChoices(cls, [{ id: 'trap', arch, at, optional: !!other, from: TRAPS, label: `Ranger trap${other ? ` (optional, in place of ${cls === 'Magus' ? 'a magus arcana' : 'gun training'})` : ''}`,
  info: (R, n) => uses === 'slot' ? `Costs a spell slot; DC ${10 + Math.floor(n / 3) + (R.mod.Int || 0)}. You also know the snare trap.` : `${uses === 'wis' ? Math.max(1, R.mod.Wis) : Math.max(0, Math.floor(n / 2) + R.mod.Wis)}/day in all, DC ${10 + Math.floor(n / 2) + R.mod.Wis - (uses === 'wis' ? 2 : 0)}${uses === 'wis' ? '. Extraordinary traps only' : ' (extraordinary traps 2 less). You also know the snare trap'}.` }]);
const HUNTER_TRICKS = (() => { let l; return () => l || (l = String((ARCH.get('skirmisher|ranger') || D.archetypes.find(a => a.n === 'Skirmisher' && a.cls === 'ranger') || {}).text || '').split(/list of hunter tricks[^\n]*\n+/)[1].split(/\n+/).map(p => /^(.+?) \((Ex|Su|Sp)\): (.+)$/.exec(p)).filter(Boolean).map(m => ({ n: m[1], text: m[3] }))); })();
addChoices('Ranger', [{ id: 'trick', arch: 'Skirmisher', at: [5, ...everyLevel(7, 2, 19)], from: HUNTER_TRICKS, label: "Hunter's trick", info: (R, n) => `${Math.max(0, Math.floor(n / 2) + R.mod.Wis)} uses/day for all your tricks.` }]);
/** Qinggong ki powers: [{ n, min, text }] from the lists by level in the archetype's text. */
const QINGGONG = (() => { let l; return () => { if (l) return l; l = []; let min = 0;
  for (const p of String((ARCH.get('qinggong monk') || {}).text || '').split('\n')) { const h = /^(\d+)\w\w-level Ki Powers/i.exec(p); if (h) { min = +h[1]; continue; }
    const m = min && /^(.+?) †? ?\(([^)]*\bki points?)\)/.exec(p); if (!m) continue; const n = m[1].replace(/ †$/, ''), f = findFeat(n), sp = spellNamed(n);
    l.push({ n: cap(n), min, text: `(${m[2]}) ${/monk ability/.test(m[2]) ? 'The monk class ability.' : (f || sp || {}).text || ''}` }); }
  return l; }; })();
// [class level, monk ability a ki power may take the place of]
const QINGGONG_SWAPS = [[4, 'slow fall'], [5, 'high jump'], [7, 'wholeness of body'], [11, 'diamond body'], [12, 'abundant step'], [13, 'diamond soul'], [15, 'quivering palm'], [17, 'timeless body'], [17, 'tongue of the sun and moon'], [19, 'empty body'], [20, 'perfect self']];
const qinggongId = f => 'qi' + f.split(' ').map(cap).join('');
addChoices('Monk', QINGGONG_SWAPS.map(([at, f]) => ({ id: qinggongId(f), arch: 'Qinggong Monk', at, optional: true, hide: () => !!archetypeLoses(f), from: QINGGONG, label: `Ki power (optional, in place of ${f})` })));

/* ----- anointings outside the alchemist's list (Arcane Anthology) ----- */
addChoices('Cleric', [{ id: 'anoint', at: 8, optional: true, grp: 'alchemist-annointings', hide: () => !domainsOf('Cleric').some(d => /^artifice\b/i.test(d.n)), label: "Anointing (optional, in place of the Artifice domain's 8th-level power)" }]);
addChoices('Wizard', [{ id: 'anoint', at: [5, 10, 15, 20], optional: true, grp: 'alchemist-annointings', hide: () => !/^transmutation\b/i.test(pickedFor('Wizard', 'school')[0] || C.school || ''), label: 'Anointing (optional: leave the wizard bonus feat of this level blank)' }]);

/* ----- the class a sacred sentinel's renewed bonds add to (35-prestige-levels.js) ----- */
addChoices('Sacred Sentinel', [{ id: 'renewed', at: 2, optional: true, hide: () => renewable().length < 2, from: () => renewable().map(n => ({ n, text: `Half your sacred sentinel levels add to this class for its ${{ Cavalier: 'challenge', Paladin: 'smite evil', Warpriest: 'blessings per day' }[n]}.` })), label: 'Renewed bonds: class (the one with most levels, if left open)' }]);

/* ----- the curse a soulbound summoner has ----- */
addChoices('Summoner (Unchained)', [{ id: 'curse', arch: 'Soulbound Summoner', at: 1, grp: 'oracle-curses', label: 'Pactbond curse' }]);

/* ----- oracles with two curses ----- */
addChoices('Oracle', [{ id: 'curse2', arch: 'Dual-Cursed Oracle', at: 1, grp: 'oracle-curses', label: 'Second curse (never improves)', info: () => 'This curse keeps its 1st-level form as you gain levels; the other one improves as usual.' }]);

/* ----- Hidden Order Knights: order and disciplines ----- */
const HELL_ORDER = () => pickedFor('Hidden Order Knight', 'order')[0] || '';
const disciplineOf = r => (/order of the \w+/i.exec(r.n) || [''])[0];
// first discipline: the order's own (or "any order" where it has none); second: "any order"; third: any but another order's pentamic faith
const HELL_FITS = (r, s) => { const own = lc(disciplineOf(r)), mine = lc(HELL_ORDER()), open = /any order/i.test(r.n); return s.k === 3 ? (own ? own === mine : !DISCIPLINE_ORDERS().has(mine)) : s.k === 6 ? open : !/^Pentamic/.test(r.n) || own === mine; };
const DISCIPLINE_ORDERS = () => new Set((COPT.get('prestige-hellknight-disciplines') || []).map(r => lc(disciplineOf(r))).filter(Boolean));
addChoices('Hidden Order Knight', [{ id: 'order', at: 1, grp: 'prestige-hellknight-orders', label: 'Order' },
  { id: 'discipline', at: [3, 6, 9], grp: 'prestige-hellknight-disciplines', fit: HELL_FITS, label: 'Discipline', info: (R, n) => { const c = [3, 6, 9].filter(l => l <= n).length; return `${c}/day each, save DC ${10 + n + R.mod.Cha}.`; } }]);

/* What these picks take away (see the top of the file). */
FEATURE_SWAPS.push(f => {
  if (f === 'still mind') return ['Monk', 'Monk (Unchained)'].some(c => picksOf(c, 'vow').length) ? 'Monk vows' : null;
  if (f === 'banner' || f === 'greater banner') return [...picksOf('Cavalier', 'standard'), ...picksOf('Samurai', 'standard')][0] || null;
  for (const cls in RENOWNED) if ((C.choices || {})[cls]) for (const [, k, gone] of RENOWNED[cls]) { const row = renownedRow(cls, k); if (row && [...gone, pickedAt(cls, 'renownedFor', k)].some(g => g && normFeature(g) === f)) return pickedAt(cls, 'renowned', k); }
  if (hasArch('Qinggong Monk')) for (const [at, x] of QINGGONG_SWAPS) if (f.startsWith(x)) { const v = pickedAt('Monk', qinggongId(x), at); if (v) return `Qinggong ki power: ${v}`; }
  return null;
});
PICK_SWAPS.push((cls, text, k) => {
  const t = lc(text);
  if (t === 'bonus feat' && /^(Gunslinger|Swashbuckler)$/.test(cls)) return pickedAt(cls, 'dare', k) || null;
  if (t === 'versatile performance' && versatileSwapped(cls, k)) return pickedAt(cls, 'advanced', k);
  if (/^gun training/.test(t) && cls === 'Gunslinger' && hasArch('Commando')) return pickedAt(cls, 'trap', k) || null;
  return null;
});
