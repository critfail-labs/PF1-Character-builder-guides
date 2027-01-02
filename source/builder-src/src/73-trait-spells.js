/* ---------- traits that help certain spells or channel energy ----------
   "Choose any one spell of the enchantment school; its save DC increases by +1" (Eager Performer), "pick three spells on your
   spell list" (Outlander, for the benefits Lore Seeker and Missionary), "you cast all cure spells at +1 caster level" (Student of Faith).
   A row of TRAIT_SPELLS: { n: how many spells the player picks (0: all: names them), sch: only of this school, kind: only for arcane or
   divine casters, dc, cl: the bonuses, meta: metamagic takes one level less (metaCuts, 69-metamagic.js), top: only up to this spell level, all: "cure" }. The picks are C.traits[i].spell, spell2 and spell3; missing in older saves, which then ask.
   They become the effects "spelldc:charm person" and "spellcl:charm person" ("spellcl:cure": every cure spell). casterCalc (30-calc.js)
   puts them into K.dcSchool and K.clSpell, and everything that shows a spell's DC or caster level asks spellDcMore() and spellClMore().
   "channeldc" is the save DC of channel energy, which Improved Channel raises too. */
const TRAIT_SPELLS = {
  'magical lineage': { n: 1, meta: 1 }, 'wayang spellhunter': { n: 1, meta: 1, top: 3 },
  'eager performer': { n: 1, sch: 'enchantment', dc: 1 }, 'student of faith': { n: 0, all: 'cure', cl: 1 },
  'outlander|Lore Seeker': { n: 3, kind: 'arcane', dc: 1, cl: 1 }, 'outlander|Missionary': { n: 3, kind: 'divine', dc: 1, cl: 1 },
};
const TRAIT_CHANNEL = { 'student of faith': 1, 'sacred conduit': 1 };
const TRAIT_SPELL_FIELDS = ['spell', 'spell2', 'spell3'];
const traitSpellRule = t => TRAIT_SPELLS[lc(t.n)] || TRAIT_SPELLS[`${lc(t.n)}|${t.opt || ''}`] || null;
/** The spells picked for a chosen trait, by the name the rules use. */
const traitSpells = (t, r = traitSpellRule(t)) => r ? [...new Set(TRAIT_SPELL_FIELDS.slice(0, r.n).map(f => spellNamed(t[f])).filter(Boolean).map(sp => sp.n))] : [];
function traitSpellEffects() {
  const out = [];
  for (const t of C.traits) {
    const r = traitSpellRule(t), src = `Trait: ${t.n}`; if (TRAIT_CHANNEL[lc(t.n)]) out.push({ t: 'channeldc', type: 'trait', v: TRAIT_CHANNEL[lc(t.n)], src });
    if (r) for (const n of r.all ? [r.all] : traitSpells(t, r)) for (const [k, v] of [['spelldc:', r.dc], ['spellcl:', r.cl]]) if (v) out.push({ t: k + lc(n), type: 'trait', v, src, kind: r.kind });
  }
  if (hasFeat('Improved Channel')) out.push({ t: 'channeldc', type: 'untyped', v: 2, src: 'Feat: Improved Channel' });
  return out;
}
const channelDcMore = E => stat([], t => t === 'channeldc', E).total;
/** What a caster's save DC and caster level get for this spell on top of the usual: its school, and the spell itself. */
const spellDcMore = (K, sp) => !sp ? 0 : (K.dcSchool[sp.sch] || 0) + (K.dcSchool[lc(sp.n)] || 0);
const spellClMore = (K, sp) => !sp ? 0 : (K.clSpell[lc(sp.n)] || 0) + (/^cure (light|moderate|serious|critical) wounds/i.test(sp.n) ? K.clSpell.cure || 0 : 0);
/** " · caster level +1: cure spells" for the caster's card and sheet. */
const spellClText = K => Object.entries(K.clSpell || {}).map(([n, v]) => ` · CL ${sgn(v)}: ${esc(n === 'cure' ? 'cure spells' : n)}`).join('');
/** The boxes for the spells on the Traits tab. */
function traitSpellInputs(t, i) {
  const r = traitSpellRule(t); if (!r || !r.n) return ''; const id = 'traitSpells' + (r.sch ? '-' + r.sch : '');
  datalist(id, (C.hide35 ? 1 : 0) + techKey(), () => D.spells.filter(s => (!r.sch || s.sch === r.sch) && techFits(s) && !(C.hide35 && (s.tags || []).includes('3.5e'))).map(s => `<option value="${esc(s.n)}"></option>`).join(''));
  return `<div class="small">${r.n > 1 ? 'Spells' : 'Spell'}: ${TRAIT_SPELL_FIELDS.slice(0, r.n).map(f => inp(`traits.${i}.${f}`, 'text', `list="${id}" style="width:170px" class="${spellNamed(t[f]) ? '' : 'warn'}" placeholder="choose a spell…" aria-label="Spell for ${esc(t.n)}"`)).join(' ')}</div>`;
}
/** What the trait does to spells and channeling, in words ("Builder applies"). */
function traitSpellNote(t) {
  const r = traitSpellRule(t), b = []; if (!t) return '';
  if (r) { const l = traitSpells(t, r), who = r.all ? 'cure spells' : l.join(', ') || (r.n > 1 ? 'the spells you choose' : 'the spell you choose'); b.push(`${who}: ${[r.cl && `caster level +${r.cl}`, r.dc && `save DC +${r.dc}`, r.meta && 'metamagic takes a slot one level lower'].filter(Boolean).join(', ')}${r.kind ? ` (${r.kind} casters)` : ''}`); }
  if (TRAIT_CHANNEL[lc(t.n)]) b.push('channel energy save DC +1'); return b.join(' · ');
}
/** Problems with the picks, for traitIssues(). */
function traitSpellIssues(t) {
  const r = traitSpellRule(t); if (!r || !r.n) return []; const out = [], picked = traitSpells(t, r);
  if (picked.length < r.n) out.push({ lvl: 'warn', msg: r.n > 1 ? `Choose the ${r.n} spells below.` : 'Choose the spell below.' });
  if (r.sch) for (const n of picked) if (lc(spellNamed(n).sch) !== r.sch) out.push({ lvl: 'bad', msg: `${n} isn't ${/^[aeiou]/.test(r.sch) ? 'an' : 'a'} ${r.sch} spell.` });
  if (r.top) for (const n of picked) if (Math.min(...Object.values(spellNamed(n).lv || {})) > r.top) out.push({ lvl: 'bad', msg: `${n} is above ${nth(r.top)} level.` });
  if (r.kind && !(R.casters || []).some(c => c.kind === r.kind)) out.push({ lvl: 'mut', msg: `The spells count once you cast ${r.kind} spells.` });
  return out;
}
