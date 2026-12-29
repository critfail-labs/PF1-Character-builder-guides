/* ---------- spells that aren't on the class's list ----------
   A spell can be typed on any list. offListSpells() names those the class can't have there: not on its spell list (spellLv,
   70-views.js, which knows what archetypes, schools, feats and class choices add), or of a higher level than the row it stands
   in. The Spells tab marks them, the step list and Rulings name them. A spell the builder doesn't know is left alone. */

/** Class picks that open other lists, without the builder following which spells the player takes. Feats, traits and racial traits are read (listGivers). */
const LIST_PICKS = ['Spell Blending', 'Arcane Enlightenment', 'Lore Keeper'];
const LIST_WORDS = /\b(?:to|on|part of) (?:your|her|his|their|the character's) (?:\w+ ){0,3}(?:class )?(?:spells? lists?|list of spells)\b|\bspells? (?:from|on) (?:another|any other) (?:class|spell)|\bchoose (?:\w+ )?spells? from the \w+ spell list/i;
/** What the character has that may put other spells on its list: names. */
function listGivers() {
  const raceAlts = ((C.race && C.race.alts) || []).map(a => altRec(C.race.std, a.n)), says = r => r && LIST_WORDS.test(String(r.text || ''));
  return [...new Set([...chosenFeats().map(f => findFeat(f.n)), ...(C.traits || []).map(t => TRAIT.get(lc(t.n))), ...raceAlts].filter(says).map(r => r.n).concat(LIST_PICKS.filter(n => pickedWords().includes(lc(n)))))];
}
/** Why caster K can't have spell sp in the row of spell level s, or ''. tag: what is written after its name; a metamagic feat there moves the spell to a higher row. */
function offListWhy(sp, s, K, tag = '') {
  if (!sp) return ''; const same = n => lc((spellNamed(n) || {}).n || n) === lc(sp.n);
  if (Object.values(K.bonusKnown || {}).some(same) || Object.values(K.archKnown || {}).flat().some(same) || slotSpells(K).some(([, own]) => Object.values(own).some(same))) return '';
  const lv = spellLv(sp, K.SB); if (lv == null) return `not on the ${K.ci.cls.replace(/ \(Unchained\)$/, '').toLowerCase()} spell list`;
  return lv > s && !tag ? `a ${nth(lv)}-level spell among those of ${s ? nth(s) + ' level' : 'level 0'}` : '';
}
/** All of them for one caster: [[name, why]], each once. */
const offListSpells = K => { const out = new Map();
  for (const [s, l] of Object.entries(C[K.SB.spont ? K.store.spells : K.store.prepared] || {})) for (const n of l || []) { const p = spellParts(n), why = offListWhy(p.sp, +s, K, p.tag); if (why) out.set(p.sp.n, why); }
  return [...out]; };
/** Their rows in Rulings: a mistake, or a question for the GM when something of the character's may allow them. */
function offListIssues(R) {
  return (R.casterCalc || []).flatMap(K => { const l = offListSpells(K); if (!l.length) return []; const by = listGivers();
    return [{ id: 'offlist:' + K.ci.cls, label: by.length ? 'ASK YOUR GM' : 'CHECK', bad: !by.length, title: `${K.ci.cls}: ${l.length > 1 ? `${l.length} spells` : 'a spell'} it can't normally have`,
      body: l.map(([n, why]) => `${esc(n)}: ${esc(why)}`).join('; ') + (by.length ? `. ${esc(by.join(', '))} may allow ${l.length > 1 ? 'them' : 'it'}: check its text.` : '. Swap it on the Spells tab, or record here what allows it.') }]; });
}
