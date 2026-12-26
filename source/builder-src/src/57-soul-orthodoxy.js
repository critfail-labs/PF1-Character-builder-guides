/* ---------- the Orthodoxy (Common) Soul's class ability ----------
   "Gain a first level ability of any class of your choice... treat your total hit dice as your effective level for that
   class, this can NOT be an ability that deals damage or gives a companion of any kind."
   The pick is C.homebrew['soul-orthodoxy'].ability = "Class: Feature" and .sub (which hex, domain...). It works as a class
   ability of a level equal to the character level, under the class name SOUL_CLASS:
     effects and Play switches   the class's own rows (CLASS_FX, 38-class-fx.js) at that level, or SOUL_ABILITY.fx
     uses a day                  the class's own rule or text (POOL_RULES and usesIn, 82-resources.js)
     feats                       SOUL_ABILITY.feat: a granted feat or a bonus feat slot
     sheet and exports           a line in sheetFeatures(), with the class's rules text
   SOUL_BARRED: abilities the rule leaves out. SOUL_ASK: allowed only if the GM agrees, and why. */
const SOUL_CLASS = 'Orthodoxy Soul';
const SOUL_BARRED = /^(?:bomb|sneak attack|kinetic blast|infusion|gather power|burn|unarmed strike|flurry of blow|painful stare|shifter claw|iaijutsu strike|iaijutsu technique|mount|animal companion|eidolon|life link|phantom|shared consciousnes|etheric tether|spirit animal|witch's familiar|summon monster i|favored enemy)$/;
const DAMAGE_ASK = 'it adds to damage', POWER_ASK = 'only a power that deals no damage and gives no companion', SPELL_ASK = 'it needs spells of its own';
const SOUL_ASK = {
  'inspire courage': DAMAGE_ASK, 'smite good': DAMAGE_ASK, 'smite evil': DAMAGE_ASK, challenge: DAMAGE_ASK, 'studied target': DAMAGE_ASK, 'channel energy': 'it can deal damage', 'throw anything': DAMAGE_ASK, 'finesse training': DAMAGE_ASK,
  'Barbarian (Unchained)|rage': DAMAGE_ASK, 'sacred weapon': 'it changes weapon damage', 'arcane pool': 'its weapon bonus adds to damage', judgment: 'not the judgment of destruction', 'vigilante specialization': DAMAGE_ASK, deed: 'only a deed that deals no damage',
  domain: POWER_ASK, bloodline: POWER_ASK, 'bloodline power': POWER_ASK, mystery: POWER_ASK, revelation: POWER_ASK, order: POWER_ASK, spirit: POWER_ASK, 'spirit power': POWER_ASK, 'arcane school': POWER_ASK, 'focus power': POWER_ASK, implement: POWER_ASK, 'blessing': POWER_ASK, hex: POWER_ASK, 'arcanist exploit': POWER_ASK,
  'nature bond': 'a domain, not the animal', 'arcane bond': 'an object, not the familiar', 'discipline power': POWER_ASK, 'psychic discipline': POWER_ASK, 'mesmerist trick': 'only a trick that deals no damage',
  cantrip: SPELL_ASK, orison: SPELL_ASK, knack: SPELL_ASK, 'discipline spell': SPELL_ASK, 'spirit magic': SPELL_ASK, 'spell combat': SPELL_ASK, 'consume spell': SPELL_ASK, 'phrenic amplification': SPELL_ASK,
};
/** What the class rows don't cover: { fx: n => effects, feat: name or { allow }, pool: the feature whose uses a day it spends, from: the feature whose rows it uses, picks: the option list of .sub, says: (n, M) => a line }. By feature, or "Class|feature". */
const halfSkill = (names, type = '') => n => names.map(s => `skill:${s} ${type}+${halfLevel(n)}`).join('; ');
const SOUL_ABILITY = {
  'bardic knowledge': { fx: halfSkill(['Knowledge']) }, 'nature sense': { fx: () => 'skill:Knowledge (nature) +2; skill:Survival +2' }, 'stern gaze': { fx: halfSkill(['Intimidate', 'Sense Motive'], 'morale ') },
  'consummate liar': { fx: halfSkill(['Bluff']) }, trapfinding: { fx: halfSkill(['Disable Device']) }, 'wild empathy': { says: (n, M) => `1d20 ${sgn(n + M.Cha)} to change an animal's attitude` },
  'brew potion': { feat: 'Brew Potion' }, 'scribe scroll': { feat: 'Scribe Scroll' }, 'eschew material': { feat: 'Eschew Materials' }, 'throw anything': { feat: 'Throw Anything' }, gunsmith: { feat: 'Gunsmithing' }, 'stunning fist': { feat: 'Stunning Fist' },
  'Fighter|bonus feat': { feat: { allow: () => ALLOW.combat } }, 'bonus feat': { feat: { allow: () => ALLOW.list(MONK_FEATS[0][1].split(', '), 'monk bonus feat') } },
  countersong: { pool: 'bardic performance' }, distraction: { pool: 'bardic performance' }, fascinate: { pool: 'bardic performance' }, 'inspire courage': { pool: 'bardic performance' }, 'inspired rage': { pool: 'raging song', from: 'raging song' },
  hex: { picks: 'witch-hexes' }, 'arcanist exploit': { picks: 'arcanist-exploits' }, order: { picks: 'cavalier-orders' }, mystery: { picks: 'oracle-mysteries' }, 'oracle\'s curse': { picks: 'oracle-curses' }, 'mesmerist trick': { picks: 'mesmerist-tricks' }, deed: { picks: 'gunslinger-deeds' },
  'Swashbuckler|deed': { picks: 'swashbuckler-deeds' }, 'phrenic amplification': { picks: 'psychic-phrenic-amplifications' }, 'psychic discipline': { picks: 'psychic-disciplines' }, 'social talent': { picks: 'vigilante-talents' }, 'animal focu': { picks: 'hunter-animal-focus' }, 'shifter aspect': { picks: 'shifter-aspects' }, 'Shaman|spirit': { picks: 'shaman-spirits' }, 'Medium|spirit': { picks: 'medium-spirits' },
  domain: { picks: 'domains' }, bloodline: { picks: 'bloodrager-bloodlines' }, implement: { picks: 'occultist-implements' },
};
/** Every 1st-level class ability the rule allows: [{ id, cls, n, k (featKey), ask }]. */
const SOUL_CHOICES = lazyList(() => {
  const out = [];
  for (const [cls, c] of Object.entries(D.classes)) { if (!c.prog || c.kind === 'prestige' || !c.pick && !c.text) continue; const seen = new Set();
    for (const raw of S(c.prog[0][5]).split(/,\s*(?![^(]*\))/)) { const n = cap(raw.trim().replace(/\s*\(?\b\d+\/day\)?/, '').replace(/\s+[+-]?\d+(?:d\d+)?(?:\s*\(.*\))?$/, '').replace(/^\d+(?:st|nd|rd|th) /, '').replace(/^Summon monster I$/i, 'Summon monster I')), k = featKey(n);
      if (!k || k === '—' || seen.has(k) || SOUL_BARRED.test(k) || !featureText(cls, n)) continue; seen.add(k); out.push({ id: `${cls}: ${n}`, cls, n, k, ask: SOUL_ASK[`${cls}|${k}`] || SOUL_ASK[k] || '' }); } }
  return out.sort((a, b) => a.id.localeCompare(b.id));
});
/** The ability picked, or null: { id, cls, n, k, ask, rule, text }. */
function borrowed() {
  if (!hasSoul('soul-orthodoxy')) return null; const want = soulPick('soul-orthodoxy').ability; if (!want) return null;
  const x = SOUL_CHOICES().find(c => lc(c.id) === lc(want)); return x ? Object.assign({ rule: SOUL_ABILITY[`${x.cls}|${x.k}`] || SOUL_ABILITY[x.k] || {}, text: featureText(x.cls, x.n) }, x) : null;
}
const borrowedList = g => g === 'domains' ? D.domains : COPT.get(g) || [];
/** What was picked for it (which hex...): { n, text } or null. */
const borrowedSub = b => { const s = S(soulPick('soul-orthodoxy').sub).trim(); return b && b.rule.picks && s ? borrowedList(b.rule.picks).find(r => lc(r.n) === lc(s)) || { n: s, text: '' } : null; };
/** Rows for classFxRows (38-class-fx.js): the class's own rows, at the character's level. */
function borrowedRows() {
  const b = borrowed(); if (!b || levelsIn(b.cls)) return []; const n = C.level, src = `${SOUL_CLASS}: ${lc(b.n)}`;
  const rows = b.k === 'mutagen' ? brews(new Set(['mutagen']), n).map(([fx, state]) => ({ fx, state }))
    : (CLASS_FX[b.cls] || []).filter(r => !r[0] && featKey(r[1]) === (b.rule.from || b.k) && r[2] <= n).map(r => ({ fx: r[3], state: r[4] }));
  return rows.filter(r => !(b.k === 'judgment' && /destruction/.test(r.state))).map(r => Object.assign({ cls: '', n, src }, r));
}
/** Effects of its own (collectEffects, 30-calc.js); a bonus the class itself already gives does not count twice. */
const borrowedEffects = () => { const b = borrowed(); return b && b.rule.fx && !levelsIn(b.cls) ? parseEffects(b.rule.fx(C.level), `${SOUL_CLASS}: ${lc(b.n)}`) : []; };
/** Fast movement (31-speed.js): +10 ft. in medium armor or lighter; with levels in the class it is already there. */
const borrowedSpeed = worn => { const b = borrowed(); return b && b.k === 'fast movement' && !['Barbarian', 'Barbarian (Unchained)', 'Bloodrager'].some(c => levelsIn(c)) && worn <= ARMOR_RANK.medium ? [{ t: 'speed', v: 10, type: 'untyped', src: `${SOUL_CLASS}: fast movement` }] : []; };
function borrowedSlots() {
  const b = borrowed(), f = b && b.rule.feat; if (!f) return []; const why = `${SOUL_CLASS}: ${lc(b.n)}`;
  return [f.allow ? { key: 'soul1', lvl: 1, why, allow: f.allow() } : { key: 'soul1', lvl: 1, why, fixed: f, noPrereq: 'Granted by your soul kind' }];
}
/** Its uses a day (extraResources, 99-mythic.js). */
function borrowedUses(R) {
  const b = borrowed(); if (!b) return []; const key = b.rule.pool || b.k, x = { n: C.level, L: C.level, cls: b.cls, M: modsFor(b.cls, R.mod), at: 1 };
  if (b.k === 'stunning fist') return []; // the feat's row; a monk's number of uses is in borrowedMonk()
  const text = ownText(b.rule.pool ? featureText(b.cls, b.rule.pool) : b.text), rule = POOL_RULES[`${b.cls}|${key}`], u = rule ? rule(x) : usesIn(text, x) || (POOL_NAME.test(key) ? poolIn(text, x) : null);
  return u && u.v > 0 ? [Object.assign({ key: 'soul:' + b.k, n: resourceName(b.rule.pool ? cap(b.rule.pool) : b.n), cls: SOUL_CLASS, f: b.k, src: SOUL_CLASS }, /^(grit|panache)$/.test(key) ? Object.assign(u, { unit: 'points' }) : u)] : [];
}
/** Monk levels for Stunning Fist's uses (82-resources.js). */
const borrowedMonk = () => { const b = borrowed(); return b && b.k === 'stunning fist' ? C.level : 0; };
/** The line on the sheet and in the exports (sheetFeatures, 78-sheet.js). */
function borrowedFeatures() {
  const b = borrowed(); if (!b) return []; const sub = borrowedSub(b), says = b.rule.says && b.rule.says(C.level, R ? R.mod : NO_MODS);
  return [{ n: b.n, cls: SOUL_CLASS, n0: 1, l: 1, last: 1, rep: null, note: [sub && sub.n, says].filter(Boolean).join('; ') }];
}
const borrowedText = () => { const b = borrowed(); if (!b) return ''; const sub = borrowedSub(b); return [b.text, sub && sub.text && `${sub.n}\n${sub.text}`].filter(Boolean).join('\n\n'); };
const borrowedSource = () => { const b = borrowed(); return `Gambit house rule R0042: Orthodoxy Soul, ${b ? `${b.cls} ability` : 'class ability'} as a level ${C.level} ${b ? lc(b.cls) : 'character'}${b && b.ask ? ' (ASK YOUR GM)' : ''}`; };

/** The picker on the SoulKind tab. */
function orthodoxyTool(R) {
  const p = 'homebrew.soul-orthodoxy', b = borrowed(), typed = S(soulPick('soul-orthodoxy').ability), old = S(soulPick('soul-orthodoxy').ask);
  let h = `<div class="row"><label><b>Class ability</b> <input data-p="${p}.ability" list="soulAbil" value="${esc(typed)}" placeholder="Type a class or an ability" autocomplete="off" style="width:21em"></label><datalist id="soulAbil">${SOUL_CHOICES().map(x => `<option value="${esc(x.id)}">${x.ask ? 'ASK YOUR GM' : ''}</option>`).join('')}</datalist>${b ? ` <a class="rl" data-cfeat="${esc(b.cls + '|' + b.n)}">rules text</a>` : ''}</div>`;
  if (!b) return h + (typed ? `<p class="issue bad">"${esc(typed)}" isn't a 1st-level class ability your soul can give (no damage, no companion). Pick one from the list.</p>` : `${old ? `<p class="small">You wrote before: <b>${esc(old)}</b>. Pick it from the list to make it count.</p>` : ''}<p class="hint">Any class's 1st-level ability that deals no damage and gives no companion. It works as if you had that class at your character level.</p>`);
  if (levelsIn(b.cls)) h += `<p class="issue warn small">You have ${esc(b.cls)} levels, so you already have this from the class. Another ability gives you more.</p>`;
  if (b.ask) h += `<p class="issue warn small">${pill('ASK YOUR GM')} Your soul can't take an ability that deals damage or gives a companion: ${esc(b.ask)}.</p>`;
  if (b.rule.picks) h += `<div class="row"><label>Which one <input data-p="${p}.sub" list="soulSub" value="${esc(soulPick('soul-orthodoxy').sub || '')}" placeholder="Type to search" autocomplete="off" style="width:18em"></label><datalist id="soulSub">${borrowedList(b.rule.picks).map(r => `<option value="${esc(r.n)}">`).join('')}</datalist></div>`;
  const got = []; const fx = [...borrowedRows().filter(r => !r.state).flatMap(r => readFx(r, R.mod, R)), ...borrowedEffects()]; if (fx.length) got.push(fxWords(fx));
  if (b.k === 'fast movement') got.push('+10 ft. speed'); const states = [...new Set(borrowedRows().map(r => r.state).filter(Boolean))]; if (states.length) got.push(`on the Play screen: ${states.join(', ')}`);
  for (const u of borrowedUses(R)) got.push(`${u.n}: ${usesText(u)}`); if (b.k === 'stunning fist') got.push(`${stunningUses(C.level).v}/day`);
  for (const s of borrowedSlots()) got.push(s.fixed ? `feat: ${s.fixed}` : `a bonus feat to pick on the Feats tab (${s.allow.txt})`); if (b.rule.says) got.push(b.rule.says(C.level, R.mod));
  return h + `<p class="small"><b>At your level ${C.level}:</b> ${esc(got.join(' · ') || (borrowedSub(b) ? 'as its rules text says' : 'as its rules text says; nothing the builder adds to a number'))}</p>`;
}
