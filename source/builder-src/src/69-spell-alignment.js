/* ---------- spells opposed to the caster's alignment ----------
   Clerics, druids, hunters, inquisitors and warpriests can't cast spells with an alignment descriptor opposed to their own
   alignment or their deity's ("Chaotic, Evil, Good, and Lawful Spells" in each class). Everyone else casts them freely.
   A Hidden Sin Empire specialist's prohibited schools (62-sin-magic.js) are asked for here too.
   Spells tab, spell pickers and guide ratings ask spellBarred(); the virtual table may too. */
const ALIGN_BOUND = new Set(['Cleric', 'Druid', 'Hunter', 'Inquisitor', 'Warpriest']);
const alignBound = cls => (ALIGN_BOUND.has(cls) && !(cls === 'Inquisitor' && hasArch('Infiltrator'))) || (cls === 'Vigilante' && hasArch('Zealot'));
const OPPOSED = [['good', 'E', 'evil'], ['evil', 'G', 'good'], ['lawful', 'C', 'chaotic'], ['chaotic', 'L', 'lawful']]; // descriptor, letter of the opposed alignment, its name
/** Why this class may not cast the spell ("an evil spell, but you are good"), or ''. A spell whose descriptor depends on how it is cast ("good, or lawful") is allowed. */
function spellBarred(sp, cls) {
  const sin = sinBarred(sp, cls); if (sin) return sin;
  const d = sp && sp.desc; if (!d || !alignBound(cls) || /\bor\b/.test(d)) return '';
  const words = lc(d).split(/[,;]\s*/), a = word => (word === 'evil' ? 'an ' : 'a ') + word + ' spell';
  if (cls === 'Cleric' && hasArch('Appeaser')) { const w = words.find(x => x === 'good' || x === 'evil'); if (w) return `${a(w)}, which an Appeaser can't cast`; }
  for (const [word, letter, name] of OPPOSED) if (words.includes(word)) {
    if (String(C.alignment || '').includes(letter)) return `${a(word)}, but you are ${name}`;
    if (deityAlign().includes(letter)) return `${a(word)}, but ${deityRec() ? 'your deity' : C.deity} is ${name}`;
  }
  return '';
}
/** The spells on a caster's list it may not cast: [[name, why]]. */
const barredSpells = K => [...new Set(Object.values(C[K.SB.spont ? K.store.spells : K.store.prepared] || {}).flat())].map(n => [n, spellBarred(spellNamed(n), K.ci.cls)]).filter(x => x[1]);
