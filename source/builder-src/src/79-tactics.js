/* ---------- 30-second summary and tactics, written from the character ----------
   The first two boxes of sheet page 4 (78-sheet.js). C.summary and C.tactics hold only what the player wrote; while one is
   empty, the text is made from the character each time the sheet is drawn, so it follows every change.
   Inside Roll20 and in the exports only the player's own text shows. In Plain mode (rules only, no advice) nothing is written
   automatically. Advice lines per class, feat and spell: 79-tactics-data.js.

   tacticsOf(R) -> { summary, parts: [{ when, title, lines }] }. Steps: how the character attacks (fightStyle), which chosen
   spells do what (spellUses), class, feat and pick lines (playLines), what to look out for (weakSpots), and the followed
   guide build path in the guide's own words. */
const TAC_PARTS = [['role', 'Your job'], ['pre', 'Before a fight'], ['open', 'First round'], ['round', 'Every round after'], ['keep', 'Keep in reserve'], ['watch', 'Watch out for'], ['after', 'Outside of fights'], ['plan', 'The plan you follow']];
const TAC_MAX = { pre: 5, open: 5, round: 8, keep: 6, watch: 4 }; // lines a part may have, so the page stays readable
const listed = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
const sneakText = R => `${R.sneak.total}d6`;
const spellPlain = n => String(n).replace(/^(.+), (Lesser|Greater|Mass|Communal|Improved)$/i, '$2 $1'); // "Restoration, Lesser"
const pickHeld = name => choicePicks().some(p => lc(p.n) === name);
const familiarBond = () => /familiar/i.test(String(C.arcaneBond || '')); // the wizard's bond is a familiar, not an item

/* ----- weapons ----- */
/** Average of "2d6 +18 +1d6": dice and flat numbers. */
function avgDamage(s) { let t = 0; for (const m of String(s || '').replace(/[–−]/g, '-').matchAll(/([-+]?)\s*(?:(\d+)d(\d+)|(\d+))/g)) { const v = m[2] ? m[2] * (+m[3] + 1) / 2 : +m[4]; t += m[1] === '-' ? -v : v; } return Math.max(0, t); }
const STYLES = { // kind: [role in the summary, what to do about it]
  two: ['a two-handed melee fighter', 'Get next to the biggest threat and stay there. One hard hit after another is your job.'],
  twf: ['a melee fighter with two weapons', 'Get next to a foe and stay there. Your damage comes from many attacks in a full attack.'],
  shield: ['a front-line fighter with weapon and shield', 'Stand between the enemy and your softer allies. You can take the attacks they cannot.'],
  one: ['a melee fighter', 'Fight at the front and look for a flank.'],
  unarmed: ['an unarmed fighter', 'Close in fast and use your full set of attacks. Go around the front line to casters and archers if you can.'],
  natural: ['a melee fighter with natural attacks', 'Get next to a foe and use every natural attack. A charge gets you there.'],
  mounted: ['a mounted charger', 'Keep room to charge. Hit, ride past, turn, and charge again.'],
  bow: ['an archer', 'Stay at range with a clear line and shoot a full attack every round. Moving costs you most of your damage.'],
  gun: ['a gunfighter', 'Stay close enough for your first range increment but out of reach of melee.'],
  thrown: ['a fighter with thrown weapons', 'Stay within range of your throws and keep something solid between you and the enemy.'],
  bomb: ['a bomber', 'Stay about 20 feet back and throw at groups or at the best-armored foe.'],
  blast: ['a ranged blaster', 'Keep your distance and blast every round. It costs nothing unless you add to it.'],
};
function tacKind(a) {
  const name = lc(a.label), w = a.w || {}, g = w.g || '', hand = (a.a || {}).hand;
  if (/bomb/.test(name)) return 'bomb'; if (/blast/.test(name)) return 'blast';
  if (/firearm/.test(g)) return 'gun'; if (/^ranged$/i.test(w.cat || '') || /\b(bow|longbow|shortbow|crossbow)\b/.test(name)) return w.cat && /dart|javelin|shuriken|sling|bola|net/i.test(w.n) ? 'thrown' : 'bow';
  if (/^nat/.test(hand || '') || (a.a || {}).natural) return 'natural'; if (/unarmed|flurry|gauntlet/.test(name)) return 'unarmed';
  if (hand === 'main' || hand === 'off') return 'twf'; if (hand === 'two' || /two-handed/i.test(w.cat || '')) return 'two';
  return 'one';
}
const RANGED_KINDS = ['bow', 'gun', 'thrown', 'bomb', 'blast'];
// Expected damage of one full attack against a usual foe of the character's level: only used to compare the character's own attacks
function attackWorth(a, L) {
  const touch = ['gun', 'bomb', 'blast'].includes(tacKind(a)), ac = touch ? 12 : 13 + 1.2 * L, dmg = avgDamage(a.dmg);
  return a.its.reduce((t, v) => t + dmg * (v === 'auto' ? 1 : Math.max(0.05, Math.min(0.95, (21 + v - ac) / 20))), 0);
}
const FEAT_STYLE = [['mounted', /^(spirited charge|ride-by attack|trample|unseat)/i], ['bow', /^(rapid shot|manyshot|deadly aim|precise shot|clustered shots|crossbow mastery)/i], ['twf', /two-weapon fighting|^double slice|^two-weapon/i], ['shield', /shield (focus|specialization|slam|master)|^improved shield bash|^missile shield/i], ['unarmed', /unarmed strike|^(dragon|tiger|crane|snake|pummeling|jabbing|mantis|panther) style/i], ['natural', /natural attack|^multiattack|weapon focus \((claw|bite)/i], ['two', /^(power attack|furious focus|cleave|vital strike|pushing assault)/i]];
const CLASS_KIND = { Kineticist: 'blast', Gunslinger: 'gun', Alchemist: 'bomb', Monk: 'unarmed', 'Monk (Unchained)': 'unarmed', Brawler: 'unarmed', Shifter: 'natural' };
/** { kind, best: attack row, worth: its expected damage in a round, off: the off hand's row, ranged: best ranged row, melee: best melee row, feats: weapon feats held } */
function fightStyle(R) {
  const rows = (R.attacks || []).filter(a => a.label && (a.its || []).length).map(a => ({ a, kind: tacKind(a), v: attackWorth(a, R.L) })).sort((x, y) => y.v - x.v);
  const feats = chosenFeats().map(f => f.n), hits = FEAT_STYLE.map(([k, re]) => [k, feats.filter(n => re.test(n)).length]).filter(x => x[1]).sort((x, y) => y[1] - x[1]);
  const weaponFeats = feats.filter(n => FEAT_STYLE.some(([, re]) => re.test(n)) || /^(greater )?weapon (focus|specialization)|^improved critical/i.test(n)).length;
  let kind = rows.length ? rows[0].kind : hits.length ? hits[0][0] : '';
  const own = Object.keys(CLASS_KIND).find(c => levelsIn(c)); // no weapon picked yet: what the class fights with
  if (!rows.length && own && (!kind || kind === 'bow')) kind = CLASS_KIND[own];
  if (!kind && (hdAt(1) >= 10 || !(R.casterCalc || []).some(K => K.maxSpell > 0))) kind = 'one';
  if (['one', 'two'].includes(kind) && (hits.find(h => h[0] === 'mounted') || [0, 0])[1] >= 2) kind = 'mounted';
  else if (kind === 'one' && R.E.some(e => e.t === 'ac' && e.type === 'shield' && /^Gear: /.test(e.src))) kind = 'shield';
  const of = ranged => (rows.find(r => RANGED_KINDS.includes(r.kind) === ranged) || {}).a || null;
  return { kind, best: rows.length ? rows[0].a : null, worth: rows.length ? rows[0].v : 0, ranged: of(true), melee: of(false), off: rows.length && kind === 'twf' ? (rows.find(r => (r.a.a || {}).hand === 'off' && r !== rows[0]) || {}).a : null, feats: weaponFeats };
}
const mainText = st => attackText(st.best) + (st.off ? `, and in the off hand ${attackText(st.off)}` : '');
const attackText = a => `${a.label.replace(/ \((off|main) hand\)$/i, '')} ${a.its.map(v => v === 'auto' ? 'hits automatically' : sgn(v)).join('/')}, ${String(a.dmg).replace(/ \+/g, '+')} damage`;

/* ----- spells ----- */
/** What a chosen spell is for, or '' when it has no use in a fight. */
function spellUse(name, sp) {
  const own = SPELL_PLAY[lc(spellPlain(name))]; if (own) return own[0];
  if (/^summon (monster|nature)/i.test(name)) return 'summon'; if (/^(mass )?cure |^heal\b/i.test(spellPlain(name))) return 'heal';
  const tags = (rating('spell', name) || {}).tags || [], has = (...t) => t.some(x => tags.includes(x)), dur = lc(sp.dur), save = lc(sp.save);
  const harmless = !save || /^none|harmless/.test(save), long = /hour|10 min|day/.test(dur);
  if (has('heal')) return 'heal'; if (has('sum')) return 'summon';
  if (!harmless) return has('blast', 'dmg', 'evo', 'ray') || /half/.test(save) ? 'damage' : has('ctrl', 'ench', 'fear', 'curse') || /negates|partial/.test(save) ? (/^(personal|touch)/.test(lc(sp.rng)) && !has('ctrl', 'curse') ? '' : has('ctrl', 'ench', 'fear', 'curse') ? 'control' : '') : '';
  if (has('blast', 'dmg', 'ray')) return 'damage'; if (has('ctrl', 'curse')) return 'control';
  if (has('buff', 'def', 'melee', 'party', 'war', 'gish', 'shape', 'form')) return long ? 'long' : 'buff';
  return '';
}
/** The chosen spells by use, best first: { long: [{ n, lv, K, why, dc }], buff: ... }. A mix of spell level, the guide's stars and whether it is one of the well-known fight winners. */
function spellUses(R) {
  const out = {}; for (const u of ['long', 'buff', 'control', 'damage', 'heal', 'summon', 'escape', 'keep']) out[u] = [];
  const seen = new Set();
  for (const K of R.casterCalc || []) for (const [s, names] of Object.entries(bookWithBonus(K))) { const lv = +s; if (!lv || lv > K.maxSpell) continue;
    for (const full of names || []) { if (!full) continue; const { sp, base: n } = spellParts(full), k = lc(n); if (!sp || seen.has(k)) continue; seen.add(k);
      const use = spellUse(n, sp); if (!use) continue;
      const save = /^(fort|ref|will)/i.exec(sp.save || ''), dc = save && !/harmless/i.test(sp.save) ? `${{ f: 'Fortitude', r: 'Reflex', w: 'Will' }[lc(save[1])[0]]} DC ${K.dcBase + lv + spellDcMore(K, sp)}` : '';
      const own = SPELL_PLAY[lc(spellPlain(n))], r = rating('spell', n); out[use].push({ n: spellPlain(n), lv, K, dc, why: (own && own[1]) || '', score: lv + (own ? 2 : 0) + (r && !r.removed ? rnum(r) : 0) }); } }
  for (const l of Object.values(out)) l.sort((x, y) => y.score - x.score || x.n.localeCompare(y.n)); return out;
}
const spellNames = (list, max, detail = true) => listed(list.slice(0, max).map(x => { const d = detail ? [x.dc, x.why].filter(Boolean).join('; ') : ''; return x.n + (d ? ` (${d})` : ''); }));
const topSpellLevel = K => Math.max(0, ...(K.SB.spd[20] || []).map((v, i) => v == null ? 0 : i + K.SB.spd_from)); // 9: a full caster
const CASTER_ROLES = { control: ['a controller', 'Decide the fight early: take enemies out of it or split them up, and let the others clean up.'], damage: ['a spell blaster', 'Hit groups with area spells before your allies are in the way, and pick the save your target is bad at.'], support: ['a support caster', 'Make everyone else better in the first round, then help where it is needed.'], heal: ['a healer', 'Keep people standing, but between fights. In a fight, heal only someone about to drop.'], any: ['a spellcaster', 'Stay behind the front line and use your spells where they change the fight.'], summon: ['a summoner', 'Put creatures between you and the enemy in the first round. Summoning takes a full round, so stay protected.'] };
// The caster's role: what most of the chosen spells do (higher levels count more), or the followed path's tags without spells
function casterRole(uses, guess) {
  const sum = l => l.reduce((t, x) => t + x.lv, 0), pts = { control: sum(uses.control), damage: sum(uses.damage), support: sum(uses.buff) + sum(uses.long) * 0.4, heal: sum(uses.heal) * 0.8, summon: sum(uses.summon) * 1.5 };
  const [k, v] = Object.entries(pts).sort((x, y) => y[1] - x[1])[0]; if (v) return k; if (!guess) return '';
  const fp = focusPath(), tags = fp ? (fp.bp.tags || []).map(lc).join(' ') : '';
  return /control|ctrl|debuff|ench|illusion/.test(tags) ? 'control' : /blast/.test(tags) ? 'damage' : /heal/.test(tags) ? 'heal' : /summon/.test(tags) ? 'summon' : /support|buff/.test(tags) ? 'support' : '';
}

/* ----- class features, feats and picks ----- */
function playLines(R, st) {
  const out = []; // [when, text, feat it is about]
  const pools = resourcesOf(R), daily = r => !r ? '' : r.unit === 'times' || r.unit === 'doses' ? perDay(r.v) : resourceCount(r) + (r.unit === 'points' ? '' : ' a day');
  for (const [cls, n] of featureClasses()) { const M = modsFor(cls, R.mod), U = f => daily(pools.find(r => r.f === featKey(f) && (!r.cls || archKey(r.cls) === archKey(cls))));
    for (const x of CLASS_PLAY[cls] || []) if (n >= x.at && !(x.f && replacedBy(x.f))) { const t = typeof x.t === 'function' ? x.t(n, R, M, U) : x.t; if (t) out.push([x.when, t]); } }
  const seen = new Set();
  for (const f of chosenFeats()) { const k = f.n.replace(/\s*\(.*\)$/, ''), e = FEAT_PLAY[k] || FEAT_PLAY[k.replace("'", '’')]; if (!e || seen.has(k)) continue; seen.add(k); const t = typeof e[1] === 'function' ? e[1](R, st) : e[1]; if (t) out.push([e[0], t, k]); }
  return out;
}
const ACTIONS = ['swift', 'free', 'move', 'standard', 'full-round'];
/** The action a rules text asks for: "as a swift action" -> 'swift'; '' when it names none. */
function actionIn(text) { const m = /\bas an? (?:\w+ )?(immediate|swift|free|move|standard|full-round) action/i.exec(String(text || '').slice(0, 1500)); return m ? lc(m[1]) : ''; }
/** What the player picked that is used as an action (talents, hexes, rage powers, archetype and prestige features): { round, keep }, a line each or ''. */
function actionMenu(R) {
  const by = {}, add = (n, text) => { const a = actionIn(text); if (!a || /^deeds?$/i.test(n)) return; const l = by[a] = by[a] || []; if (!l.some(x => lc(x) === lc(n))) l.push(n); };
  for (const p of choicePicks()) if (p.rec && p.rec.text && !p.held && !/bloodline|mystery|curse|order$|patron|spirit$|discipline$|element/i.test(p.label)) add(p.n, p.rec.text);
  for (const f of archFeatures()) add(f.n, archFeatureText(f.arch, f.n));
  for (const f of sheetFeatures()) if (!f.rep && !f.arch && !CLASS_PLAY[f.cls]) { const n = f.n.replace(/\s*[+(]?\d.*$/, '').replace(/\s*\([^)]*$/, ''); if (n) add(cap(n), featureText(f.cls, f.n)); }
  const say = kinds => kinds.filter(k => by[k]).map(k => `${by[k].slice(0, 5).join(', ')} (${k} action)`).join('; ');
  const round = say(ACTIONS), keep = say(['immediate']);
  return { round: round && `Your other picks: ${round}.`, keep: keep && `When it is not your turn: ${keep}.` };
}

/* ----- weak spots ----- */
function weakSpots(R, st, uses) {
  const L = R.L, out = [], hp = R.hp.main, front = st.kind && !RANGED_KINDS.includes(st.kind);
  const saves = [['Fortitude', R.save.fort.total, 'poison, disease and effects that kill outright'], ['Reflex', R.save.ref.total, 'fireballs, breath weapons and traps'], ['Will', R.save.will.total, 'charms, fear and mind control']].sort((a, b) => a[1] - b[1]);
  const low = saves[0], poor = low[1] < 2 + L * 0.6, bare = !C.gear.length;
  if (bare) out.push({ t: 'No gear picked yet. With weapons and armor (Gear tab) this text gets more exact.' });
  out.push({ short: poor && `${low[0]} saves (${sgn(low[1])})`, t: `${low[0]} is your ${poor ? 'weak' : 'lowest'} save (${sgn(low[1])}): ${low[2]}.` });
  if (hp < 6.5 * L + 4) out.push({ short: `only ${hp} hit points`, t: `${hp} hit points is not much at level ${L}. ${front ? 'Let someone tougher go first.' : 'Keep someone in front of you.'}` });
  if (!bare && R.ac.total < (front ? 11 : 7) + L) out.push({ short: `low AC (${R.ac.total})`, t: `AC ${R.ac.total} is low for level ${L}, so ${front ? 'enemies hit you often. Finish fights fast.' : 'stay out of reach of melee.'}` });
  const spells = uses.damage.length + uses.control.length > 0;
  if (!bare && front && !st.ranged && !spells) out.push({ t: 'You have nothing to do at range. Carry a bow, a crossbow or something to throw.' });
  if (!bare && front && L >= 7 && !R.moves.some(m => m.mode === 'fly') && !spells && ![...uses.long, ...uses.buff].some(x => /fly|flight|air walk/i.test(x.n)) && !C.gear.some(g => /\bfly|winged|flying|carpet|air walk/i.test(g.item || ''))) out.push({ t: 'You cannot reach flying enemies in melee. Ask a caster for Fly, or buy a way up.' });
  return out;
}

/* ----- putting it together ----- */
function tacticsOf(R) {
  const st = fightStyle(R), uses = spellUses(R), casters = (R.casterCalc || []).filter(K => K.maxSpell > 0);
  const top = Math.max(0, ...casters.map(topSpellLevel)), role = casters.length ? casterRole(uses, top === 9 || !st.best) : '';
  const mainlyCasts = casters.length > 0 && (top === 9 ? st.feats < 3 : !st.kind || (top >= 6 && st.best && st.worth < R.L)), style = STYLES[st.kind], cast = CASTER_ROLES[role || (mainlyCasts ? 'any' : '')];
  const jobs = (mainlyCasts ? [cast] : [style, top >= 6 && role && cast]).filter(Boolean), pet = fightsWith(R);
  const parts = {}; for (const [k] of TAC_PARTS) parts[k] = []; const add = (k, t) => { if (t) parts[k].push(t); };
  // your job
  if (jobs[0]) add('role', jobs[0][1]); if (jobs[1]) add('role', 'As a caster, ' + jobs[1][1].charAt(0).toLowerCase() + jobs[1][1].slice(1));
  if (pet && st.kind !== 'mounted') add('role', `${cap(pet.n)} fights with you. Flank with it, and send it in first when the enemy's strength is unknown.`);
  // class, feats, spells
  const lines = playLines(R, st), from = (w, feats) => lines.filter(l => l[0] === w && (feats == null || !!l[2] === feats)).map(l => l[1]);
  if (uses.long.length) add('pre', `Cast early, these last: ${spellNames(uses.long, 4)}.`);
  from('pre').forEach(t => add('pre', t)); from('open', false).forEach(t => add('open', t));
  if (uses.buff.length) add('open', `Good first spells: ${spellNames(uses.buff, 3)}.`);
  if (uses.control.length) add(mainlyCasts ? 'open' : 'round', `To take enemies out of the fight: ${spellNames(uses.control, 3)}.`);
  if (uses.summon.length) add('open', `Summon help: ${spellNames(uses.summon, 1, false)}.`);
  from('open', true).forEach(t => add('open', t));
  if (st.best && !mainlyCasts) add('round', `Main attack: ${mainText(st)}.`);
  if (uses.damage.length) add('round', `To deal damage: ${spellNames(uses.damage, 3)}.`);
  from('round').forEach(t => add('round', t));
  if (st.best && mainlyCasts) add('round', `When spells aren't worth it: ${mainText(st)}.`);
  const other = st.best && [st.ranged, st.melee].find(a => a && a !== st.best && RANGED_KINDS.includes(tacKind(a)) !== RANGED_KINDS.includes(tacKind(st.best)));
  if (other && !mainlyCasts) add('round', `${RANGED_KINDS.includes(tacKind(other)) ? 'At range' : 'Up close'}: ${attackText(other)}.`);
  const menu = actionMenu(R); add('round', menu.round);
  from('keep').forEach(t => add('keep', t));
  if (uses.heal.length) add('keep', `Healing: ${spellNames(uses.heal, 3)}.`);
  if (uses.keep.length) add('keep', `For the right moment: ${spellNames(uses.keep, 3)}.`);
  if (uses.escape.length) add('keep', `To get away: ${spellNames(uses.escape, 3, false)}.`);
  add('keep', menu.keep);
  // weak spots, skills, the followed plan
  const weak = weakSpots(R, st, uses); weak.forEach(w => add('watch', w.t));
  const skills = Object.entries(R.skill).filter(([, s]) => s.r > 0).map(([n, s]) => [n, Math.max(s.total, (R.vpSub[n] || { v: -99 }).v)]).sort((a, b) => b[1] - a[1]).slice(0, 4);
  if (skills.length) add('after', `You are the one to ask for ${listed(skills.map(([n, v]) => `${n} (${sgn(v)})`))}.`);
  const fp = focusPath(); if (fp && fp.bp.round && (fp.g.classes || []).some(c => levelsIn(c))) add('plan', `${fp.bp.name} (${fp.g.title.replace(/ \(MF1\)$/, '')} p.${fp.bp.page}): ${fp.bp.round}`);
  for (const [k, n] of Object.entries(TAC_MAX)) parts[k].length = Math.min(parts[k].length, n);
  // summary: who, how, with what, how tough, biggest threat
  const race = C.race.mode !== 'custom' ? C.race.std : C.race.name === 'Custom race' ? '' : C.race.name, arch = C.archetypes.length ? ` (${C.archetypes.join(', ')})` : '';
  const hp = R.hp.main, best = mainlyCasts ? [...uses.control.slice(0, 2), ...uses.damage.slice(0, 1), ...uses.buff.slice(0, 1), ...uses.summon.slice(0, 1)].sort((a, b) => (role === 'control' ? 0 : b.score - a.score)).slice(0, 3) : [];
  const job = jobs.length ? ` You are ${jobs[0][0]}${jobs[1] ? ' who is also ' + jobs[1][0] : ''}${pet ? ` with ${pet.a}` : ''}.` : pet ? ` You fight alongside ${pet.a}.` : '';
  const how = st.best && !mainlyCasts ? ` Main attack: ${mainText(st)}.` : best.length ? ` Best spells: ${listed(best.map(x => x.n))}.` : '';
  // the opening move: a full caster's best spell, else a class ability, else a spell
  const first = from('open', false)[0], spell = [...(role === 'control' ? uses.control : []), ...uses.buff, ...uses.control, ...uses.summon, ...uses.damage][0];
  const move = mainlyCasts && spell && (top === 9 || !first) ? `cast ${spell.n}.` : first ? first.split(/(?<=[.!?]) /)[0].replace(/^[A-Z](?=[a-z])/, c => c.toLowerCase()) : spell ? `cast ${spell.n}.` : '';
  const worry = weak.filter(w => w.short).slice(0, 2).map(w => w.short);
  const summary = `${[race, classSummary()].filter(Boolean).join(' ')}${arch}.${job}${move ? ' Opening move: ' + move : ''}${how} AC ${R.ac.total}, ${hp} hit points. ${worry.length ? `Biggest worry: ${listed(worry)}.` : 'No real weak spot.'}`;
  return { summary, parts: TAC_PARTS.map(([k, title]) => ({ when: k, title, lines: parts[k] })).filter(p => p.lines.length) };
}
/** The companion, eidolon, phantom or mount that fights along: { n: 'your eidolon', a: 'an eidolon' }, or null. */
function fightsWith(R) {
  const p = Object.values(R.pets || {}).find(x => x && x.pet); if (p) return { n: 'your ' + p.pet, a: (/^[aeiou]/.test(p.pet) ? 'an ' : 'a ') + p.pet };
  if (!R.comp || !(C.comp && C.comp.kind)) return null; const kind = lc(C.comp.kind.replace(/\s*\(.*$/, '').replace(/^([^,]+), (.+)$/, '$2 $1'));
  return { n: C.comp.name || `your ${kind}`, a: `${/^[aeiou]/.test(kind) ? 'an' : 'a'} ${kind}` + ' companion' };
}
const tacticsPlain = v => v.parts.map(p => `${p.title}: ${p.lines.join(' ')}`).join('\n');
/** The summary and tactics to show: the player's own text, else the automatic one ('' in Plain mode). */
const summaryText = R => String(C.summary || '').trim() || (plainMode() ? '' : tacticsOf(R).summary);
const tacticsText = R => String(C.tactics || '').trim() || (plainMode() ? '' : tacticsPlain(tacticsOf(R)));
/** Both for an export, only where the player wrote them: the automatic text is a help in the builder and stays there. */
const tacticsExport = () => [['summary', 'Summary'], ['tactics', 'Tactics']].map(([k, title]) => [title, String(C[k] || '').trim()]).filter(x => x[1]).map(([title, t]) => `${title}: ${t}`);

/* ----- sheet page 4 ----- */
const TAC_BOX = { summary: ['Summary', 'Role, opening move, typical round, biggest threat...'], tactics: ['Tactics', 'Before combat, priorities, retreat...'] };
function sheetTactics(R) {
  const auto = plainMode() || EMBEDDED ? null : tacticsOf(R); // over a Roll20 sheet there is no automatic text
  if (EMBEDDED && !C.summary && !C.tactics) return '';
  const box = k => { const [title, hint] = TAC_BOX[k], own = String(C[k] || '').trim() || !auto || (TAC_OPEN.c === C && TAC_OPEN.k === k);
    if (own) return `<div class="tac"><label>${title}<textarea data-p="${k}" placeholder="${hint}">${esc(C[k])}</textarea></label>${auto ? `<button class="btn noprint" data-act="tacAuto" data-k="${k}">Back to the automatic text</button>` : ''}</div>`;
    const body = k === 'summary' ? `<p>${esc(auto.summary)}</p>` : `<div class="tacp">${auto.parts.map(p => `<h4>${esc(p.title)}</h4><ul>${p.lines.map(t => `<li>${esc(t)}</li>`).join('')}</ul>`).join('')}</div>`;
    return `<div class="tac auto"><div class="tach">${title}<button class="btn noprint" data-act="tacOwn" data-k="${k}">Write my own</button></div>${body}</div>`; };
  return shead(auto ? '30-second summary & tactics' : 'Summary & tactics') + `<div class="stac">${box('summary')}${box('tactics')}</div>${auto && (!C.summary || !C.tactics) ? '<p class="snote noprint">Written from your choices, and it changes with them. Your own text always stays as you wrote it.</p>' : ''}`;
}
let TAC_OPEN = {}; // the box the player is writing in, though it may be empty
/** "Write my own" starts from the automatic text; "Back to the automatic text" drops the player's (Undo brings it back). */
function tacticsAct(act, k) {
  if (act === 'tacAuto') { confirmReplace(); C[k] = ''; TAC_OPEN = {}; return; }
  C[k] = k === 'summary' ? summaryText(R) : tacticsText(R); TAC_OPEN = { c: C, k };
  setTimeout(() => { const t = document.querySelector(`#sheet textarea[data-p="${k}"]`); if (t) t.focus(); }, 0);
}
/* Saves from before v0.39: the guide's text for a sample build or build path was stored as if the player had written it,
   and stayed when the class changed. Such a text is recognized and dropped; anything else is the player's. */
let GUIDE_TEXTS = null;
function isGuideText(text) {
  const t = String(text || '').trim(); if (!t) return false;
  if (!GUIDE_TEXTS) { GUIDE_TEXTS = new Set(); const add = x => { if (x) GUIDE_TEXTS.add(String(x).trim()); };
    for (const g0 of D.guide_list) { const g = fullGuide(g0); for (const b of g.build_paths || []) { add(b.pitch); add(b.round); } for (const [k, v] of Object.entries(g.ratings || {})) if (k.startsWith('role:')) add(v.note); } }
  return GUIDE_TEXTS.has(t);
}
