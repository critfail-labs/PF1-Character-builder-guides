/* ---------- armor and shield special abilities that change a number ----------
   armorAbilities(name)  the effects of the abilities in an armor's name: "+1 improved shadow chain shirt", also as older
                         versions of the item maker wrote it ("+1 shadow, improved chain shirt").
   ARMOR_ABILITIES       [ability, its effect: text, or grade => text]; the grade is 0 (normal), 1 (improved, moderate) or
                         2 (greater, heavy). Abilities used on command aren't here.
   Energy resistance needs its energy: "+1 fire resistance breastplate", or the choice on the Gear tab (36-gear-options.js). */
const GRADE_WORD = { improved: 1, greater: 2 };
const ARMOR_ABILITIES = [
  ['shadow', g => `skill:Stealth competence +${5 + 5 * g}`], ['slick', g => `skill:Escape Artist competence +${5 + 5 * g}`], ['trackless', 'skill:Stealth competence +5'], ['corsair', 'skill:Acrobatics competence +5'],
  ['invulnerability', 'dr =5 vs magic'], ['harmonizing', 'skill:Perform competence +5; skill:Stealth -5'], ['jousting', 'skill:Ride competence +5'], ['amorphous', 'skill:Escape Artist competence +5; cmd competence +5 vs grapple'],
  ['mental focus', 'concentration enhancement +2'], ['mind buttressing', 'will resistance +2'], ['poison-resistant', 'saves resistance +3 vs poison'], ['malevolent', 'skill:Bluff competence +2 when in combat; skill:Intimidate competence +2 when in combat'],
  ['aquadynamic', g => g ? `skill:Swim competence +${5 + 5 * g}` : ''], ['frosted', 'cmd +4 vs grapple'], ['delving', 'saves +4 vs landslides, avalanches and tunnel collapses'], ['spell dodging', 'AC dodge +4 vs attack rolls of spells and spell-like abilities'],
  ['spirit-bonded', 'saves +1 vs psychic spells and the effects of incorporeal creatures'], ['brawling', 'attack:unarmed +2; damage:unarmed +2'],
];
const ABILITY_RE = ARMOR_ABILITIES.map(([n, fx]) => [new RegExp(`(?:\\b(improved|greater) )?\\b${n}\\b(?:, (improved|greater)\\b| \\((improved|greater)\\))?`, 'i'), fx]);
/** Resistance points of an "energy resistance" ability in a name, or 0; and the energy, if the name says it ("fire resistance"). */
function energyResistanceIn(name) {
  const m = new RegExp(`(?:\\b(improved|greater) )?\\b(?:(${ENERGY_KINDS.join('|')}) |energy )resistance\\b(?:, (improved|greater)\\b)?(?: \\((${ENERGY_KINDS.join('|')})\\))?`, 'i').exec(name);
  return m ? { v: 10 + 10 * (GRADE_WORD[lc(m[1] || m[3] || '')] || 0), e: lc(m[2] || m[4] || '') } : null;
}
function armorAbilities(name) {
  const out = []; if (!/[a-z]/i.test(name)) return '';
  for (const [re, fx] of ABILITY_RE) { const m = re.exec(name); if (m) out.push(typeof fx === 'function' ? fx(GRADE_WORD[lc(m[1] || m[2] || m[3] || '')] || 0) : fx); }
  const er = energyResistanceIn(name); if (er && er.e) out.push(`resist:${er.e} =${er.v}`);
  const sr = /\bspell resistance \(?(1[3579])\b/i.exec(name) || /\b(1[3579]) spell resistance\b/i.exec(name); if (sr) out.push(`sr =${sr[1]}`);
  return out.filter(Boolean).join('; ');
}
