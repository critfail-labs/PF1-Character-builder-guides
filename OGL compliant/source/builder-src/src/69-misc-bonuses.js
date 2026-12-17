/* ---------- Miscellaneous bonuses (Skills and Gear tabs) ----------
   A bonus the builder doesn't know about (a spell, a buff, a GM award): name, amount, what it applies to,
   bonus type and a description. Stored in C.bonuses as { source, amount, target, type, desc, off };
   older saves (and "Custom") keep a typed effect string in b.effect. Breakdowns show the bonus as
   "Misc: <name>" with its description under it. */
const BONUS_TYPES = ['untyped', 'alchemical', 'armor', 'circumstance', 'competence', 'deflection', 'dodge', 'enhancement', 'inherent', 'insight', 'luck', 'morale', 'natural', 'profane', 'racial', 'resistance', 'sacred', 'shield', 'size', 'trait'];
const BONUS_TARGETS = () => [
  ['Abilities', ABIL.map(a => [a, a])],
  ['Defense', [['AC', 'AC'], ['saves', 'All saves'], ['fort', 'Fortitude'], ['ref', 'Reflex'], ['will', 'Will'], ['cmd', 'CMD'], ['hp', 'Hit points']]],
  ['Offense', [['attack', 'Attack rolls'], ['damage', 'Damage'], ['cmb', 'CMB'], ['init', 'Initiative'], ['speed', 'Speed (ft.)']]],
  ['Magic', [['cl', 'Caster level'], ['concentration', 'Concentration']]],
  ['Skills', [['skills', 'All skills'], ...allSkillNames().map(s => ['skill:' + s, s])]],
  ['Other', [['', 'Custom (type the effect)']]],
];
const bonusSrc = b => 'Misc: ' + (b.source || 'bonus');
/** The effect string a bonus row adds: composed from its fields, or the typed effect for Custom and old rows. */
function bonusEffect(b) {
  if (!b.target) return b.effect || '';
  const v = +b.amount || 0; if (!v) return '';
  return `${b.target} ${b.type && b.type !== 'untyped' ? b.type + ' ' : ''}${v > 0 ? '+' : ''}${v}`;
}
const bonusOf = src => { const n = String(src).replace(/^Misc: /, ''); return C.bonuses.find(b => !b.off && (b.source || 'bonus') === n); };
function miscBonusCard(where) {
  const T = BONUS_TARGETS(); const def = where === 'skills' ? 'skills' : 'AC';
  const tsel = (b, i) => `<select data-p="bonuses.${i}.target" aria-label="Applies to" style="max-width:160px">${T.map(([g, opts]) => `<optgroup label="${g}">${opts.map(([v, l]) => `<option value="${esc(v)}" ${String(b.target ?? '') === v ? 'selected' : ''}>${esc(l)}</option>`).join('')}</optgroup>`).join('')}</select>`;
  const rows = C.bonuses.map((b, i) => `<tr${b.off ? ' class="na"' : ''}><td>${inp(`bonuses.${i}.source`, 'text', 'style="width:130px" placeholder="e.g. Heroism" aria-label="Name"')}</td>
    <td>${b.target ? inp(`bonuses.${i}.amount`, 'number', 'style="width:56px" aria-label="Amount"') : ''}</td><td>${tsel(b, i)}${b.target ? '' : `<br>${inp(`bonuses.${i}.effect`, 'text', 'style="width:180px" placeholder="e.g. AC dodge +1; init +2"')}`}</td>
    <td>${b.target ? sel(`bonuses.${i}.type`, BONUS_TYPES, 'aria-label="Bonus type"') : ''}</td><td>${inp(`bonuses.${i}.desc`, 'text', 'style="width:220px" placeholder="What it is, when it applies" aria-label="Description"')}</td>
    <td><input type="checkbox" data-p="bonuses.${i}.off" ${b.off ? '' : 'checked'} data-invert="1" aria-label="On"></td><td><button class="btn x" data-del="bonuses" data-i="${i}" aria-label="Remove">×</button></td></tr>`).join('');
  return `<div class="card"><h2>Miscellaneous bonuses</h2>${C.bonuses.length ? `<table><tr><th>Name</th><th>Amount</th><th>Applies to</th><th>Type</th><th>Description</th><th>On</th><th></th></tr>${rows}</table>` : '<p class="small mut">None yet.</p>'}
    <p><button class="btn" data-act="addBonus" data-target="${def}">Add bonus</button> <span class="hint">For anything the builder doesn't add itself: a spell, a buff, a GM award. It shows in the number's breakdown as "Misc: name" with your description. The same list is on the ${where === 'skills' ? 'Gear' : 'Skills'} tab. Bonuses of the same type don't stack (dodge, circumstance and untyped do).</span></p></div>`;
}
