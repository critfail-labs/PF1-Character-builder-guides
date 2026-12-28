/* ---------- what was picked in a class's own card ----------
   Most class choices are rows of CLASS_CHOICES (66-class-choices.js) and choicePicks() lists them. The older classes keep
   some picks in fields of their own (C.domains, C.bloodline, C.talents...). This file says what those are, so the sheet, the
   one-page summary, the search and the VTT exports show them as well. A class with such a pick has one of two hooks:
   - chosen(n) -> [{ k (class level, 0 = no fixed level), label, n (name), rec ({ n, text }), held }] for picks with rules
     text of their own. held: the class lists its powers itself (resources, 82-resources.js), so its text isn't read again.
   - featureNote(name, n) -> the pick in a few words behind the class feature it belongs to: "Weapon training 2: Bows +1". */
/** An option's rules text; one printed under another (subdomain, focused school) with the powers it keeps from it. */
function heldText(kind, rec) {
  const up = parentRec(kind, rec); if (!up) return rec.text;
  const kept = optionPowers(rec, up, null).filter(p => p.opt !== rec);
  return rec.text + (kept.length ? `\n\nKept from ${up.n}:\n` + kept.map(p => `${p.n}: ${p.text}`).join('\n\n') : '');
}
const heldPick = (kind, label, rec, n = rec.n) => ({ k: 1, label, n, rec: { n: rec.n, text: heldText(kind, rec) }, held: true });
const domainPicked = d => heldPick('domain', 'Domain', d, /domain$/i.test(d.n) ? d.n : d.n + ' Domain');
const picksUpTo = (map, n) => Object.entries(map || {}).filter(([k, v]) => v && +k <= n).map(([k, v]) => [+k, v]);
const noteLines = (rows, none = '') => rows.join(', ') || none;

for (const cls of ['Cleric', 'Druid']) CLASS_RULES[cls].chosen = () => domainsOf(cls).map(domainPicked);
CLASS_RULES.Warpriest.chosen = () => replacedBy('blessings') ? [] : blessingsHeld().map(blessRec).filter(Boolean).map(b => heldPick('blessing', 'Blessing', b));
CLASS_RULES.Sorcerer.chosen = () => { const w = wildRec(), b = bloodline(); return [...(b ? [heldPick('bloodline', 'Bloodline', b.rec)] : []), ...(w ? [heldPick('wildblooded', 'Wildblooded bloodline', { n: w.n, text: w.text }, w.n + ' (wildblooded)')] : [])]; };
CLASS_RULES.Wizard.chosen = () => { const sc = schoolGone() ? null : optFind('school', C.school); return sc ? [heldPick('school', 'Arcane school', sc)] : []; };
CLASS_RULES.Fighter.chosen = () => (C.adv || []).map(n => { const rec = optFind('awt', n) || optFind('aat', n); return { k: 0, label: optFind('aat', n) ? 'Advanced armor training' : 'Advanced weapon training', n, rec }; });
for (const cls of ['Rogue', 'Rogue (Unchained)']) CLASS_RULES[cls].chosen = n => [
  ...rogueTalentSlots(cls, n).map(s => [s.k, (C.talents || {})[s.key]]).filter(([, t]) => t).map(([k, t]) => ({ k, label: 'Rogue talent', n: t, rec: talentRec(t, cls) })),
  ...(/Unchained/.test(cls) ? picksUpTo(C.edge, n).map(([k, s]) => { const rec = (D.options.edge || []).find(x => x.n === s); return { k, label: "Rogue's edge", n: `Rogue's edge: ${s}`, rec: rec ? { n: s, text: skillUnlockAt(rec.text, ranksIn(s)) } : null, held: true }; }) : [])];

/** Picks named behind their class feature: [class, feature, n => words]. */
const PICK_NOTES = [
  ['Fighter', /^weapon training/, function (n) { return noteLines(trainingBonuses(this.wtLevels(n), C.wt).map(x => `${x.pick} +${x.bonus}`)); }],
  ['Brawler', /^maneuver training/, function (n) { return noteLines(trainingBonuses(this.mtLevels(n), C.mt).map(x => `${x.pick} +${x.bonus}`)); }],
  ['Bard', /^versatile performance/, n => noteLines(picksUpTo(C.vp, n).map(([, p]) => `${p} for ${vpSkills(p).join(' and ')}`))],
  ['Ranger', /^combat style/, () => (styleRec() || {}).n || ''],
  ['Rogue (Unchained)', /^finesse training/, n => noteLines(picksUpTo(C.finesse, n).map(([, w]) => w))],
  ['Warpriest', /^focus weapon/, () => C.focusWeapon || ''],
  ['Wizard', /^arcane school/, () => [C.school, oppSchools().length ? (sinMagic() ? sinMagic().sin + ' magic, prohibited: ' : 'opposed to ') + oppSchools().join(' and ') : ''].filter(Boolean).join(', ')],
  ['Wizard', /^arcane bond/, () => C.arcaneBond || ''],
];
for (const cls of new Set(PICK_NOTES.map(x => x[0]))) { const own = CLASS_RULES[cls].featureNote, mine = PICK_NOTES.filter(x => x[0] === cls);
  CLASS_RULES[cls].featureNote = function (name, n) { const row = mine.find(x => x[1].test(name)); return row ? row[2].call(this, n) : own ? own.call(this, name, n) : ''; }; }
