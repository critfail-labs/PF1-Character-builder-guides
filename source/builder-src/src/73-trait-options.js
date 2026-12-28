/* ---------- traits with a choice of benefits ----------
   "Choose one of the following benefits. Orphaned: ... All Alone: ...": the player picks one on the Traits tab and only
   that one counts, for the numbers and for class skills. Kept in C.traits[i].opt (the option's name, '' = not chosen).
   Most are read from the rules text (a line "Name: what it gives" after "choose one"); TRAIT_OPTIONS has the ones the
   text lists in a sentence. Used by 73-traits.js. */
const TRAIT_OPTIONS = { // by lower-case name: { option: text }
  'blood of dragons': { 'Perception': 'You gain a +1 trait bonus on Perception checks.', 'Low-light vision': 'You gain low-light vision.', 'Sleep and paralysis': 'You gain a +2 trait bonus on saving throws against effects that cause sleep or paralysis.' },
  'younger sibling': { 'Hidden Innkeeper': 'You gain a +1 trait bonus on Will saves.', 'Hidden Name 163': 'You gain a +1 trait bonus on Fortitude saves.', 'Hidden Elf Ranger': 'You gain a +1 trait bonus on Reflex saves.' },
  'best friend': { 'Hidden Innkeeper': 'You gain a +2 trait bonus on Diplomacy checks, and Diplomacy is a class skill for you.', 'Hidden Name 163': 'You gain a +2 trait bonus on Bluff checks, and Bluff is a class skill for you.' },
  'urban sleuth': Object.fromEntries([['Devil’s Bells', ['arcana', 'planes']], ['Local Dragons', ['arcana', 'history']], ['Professor Hidden Name 154', ['local', 'planes']], ['Silver Ravens', ['local', 'history']]]
    .flatMap(([q, two]) => two.map(k => [`${q}: Knowledge (${k})`, `You gain a +1 trait bonus on Knowledge (${k}) checks, and Knowledge (${k}) is a class skill for you.`]))),
};
const OPTION_INTRO = /\b(choose|pick|select)\b[^.]*\b(one|which|any one)\b|one of the following/i;
const OPTION_LINE = /^([A-Z“"][^.;]{0,70}?(?:\([^)]*\))?”?): (.+)$/;
const NO_TRAIT_OPTIONS = new Set(['fey protection', 'well-provisioned adventurer']);
const handOptions = tr => TRAIT_OPTIONS[lc(tr.n)] || TRAIT_CHOICES[lc(noApos(tr.n))]; // TRAIT_CHOICES: 21-trait-rows.js
const traitOptionCache = new WeakMap();
/** { base, options: [{ n, text }] }: the text that always counts and the benefits to choose from; null without a choice. */
function traitOptions(tr, before43) {
  if (!tr || before43 && TRAIT_CHOICES[lc(noApos(tr.n))]) return null; if (traitOptionCache.has(tr)) return traitOptionCache.get(tr);
  const body = traitBody(tr.text), hand = handOptions(tr); let out = null;
  if (hand) out = { base: '', options: Object.entries(hand).map(([n, text]) => ({ n, text })) };
  else if (OPTION_INTRO.test(body) && !NO_TRAIT_OPTIONS.has(lc(tr.n))) {
    const lines = body.split('\n'), opt = lines.map(l => OPTION_LINE.exec(l.trim())), options = opt.filter(Boolean).map(m => ({ n: m[1].replace(/[“”"]/g, ''), text: m[2].trim() }));
    if (options.length > 1) out = { base: lines.filter((l, i) => !opt[i]).join('\n'), options };
  }
  traitOptionCache.set(tr, out); return out;
}
const chosenOption = (tr, opt) => (traitOptions(tr)?.options || []).find(o => o.n === opt) || null;
/** The effect string of a trait with this option chosen. */
function traitFx(tr, opt, before43) {
  const O = traitOptions(tr, before43); if (!O) return readEffect(tr, traitBody(tr.text), before43);
  if (FX_BY_NAME[lc(tr.n)] === '' && !TRAIT_CHOICES[lc(noApos(tr.n))]) return '';
  const read = [...new Set([O.base, ((chosenOption(tr, opt) || {}).text || '').replace(/(^|\. )If you already [^.]*\./g, '$1')].flatMap(t => readEffect({ n: '' }, t).split('; ')).filter(Boolean))].join('; ');
  return before43 ? read : withRow(read, TRAIT_ROWS[lc(noApos(tr.n))]);
}
/** The trait's record as chosen: its class skills and skill pick, without those of the benefits not taken. */
function traitAsChosen(t) {
  const tr = traitRec(t), O = traitOptions(tr); if (!O) return tr;
  const text = O.base + '\n' + ((chosenOption(tr, t.opt) || {}).text || ''), out = Object.assign({}, tr);
  const names = handOptions(tr) ? D.skills.map(s => s.n) : tr.cs || [];
  out.cs = names.filter(k => text.split(/(?<=[.;])\s+/).some(s => /class skill/.test(s) && s.includes(k)));
  if (tr.pick && !TRAIT_PICKS[lc(noApos(tr.n))] && !/\bchoose\b/i.test((chosenOption(tr, t.opt) || {}).text || '')) { delete out.pick; delete out.pickCs; delete out.pickBonus; }
  return out;
}
/** The choice on the Traits tab. */
function traitOptionSelect(t, i) {
  const O = traitOptions(traitRec(t)); if (!O) return '';
  const now = chosenOption(traitRec(t), t.opt);
  return `<div class="small">Benefit: <select data-topt="${i}" style="max-width:260px" class="${now ? '' : 'warn'}" aria-label="Benefit of ${esc(t.n)}">${[['', 'choose one…'], ...O.options.map(o => [o.n, o.n])].map(([v, l]) => `<option value="${esc(v)}" ${v === (t.opt || '') ? 'selected' : ''}>${esc(l)}</option>`).join('')}</select>${now ? `<div class="mut">${esc(now.text)}</div>` : ''}</div>`;
}
/** A benefit was chosen: the effect follows it, unless the player wrote an own effect. */
function chooseTraitOption(i, opt) {
  const t = C.traits[i], tr = traitRec(t); if (!tr) return;
  if (!String(t.effect || '').trim() || t.effect === traitFx(tr, t.opt)) t.effect = traitFx(tr, opt);
  if (t.opt !== opt) for (const f of TRAIT_SPELL_FIELDS) delete t[f];
  t.opt = opt; if (!traitAsChosen(t).pick) for (const f of PICK_FIELDS) delete t[f];
}
