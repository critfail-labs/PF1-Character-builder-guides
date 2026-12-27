/* ---------- class skills ----------
   Every class taken brings its list; its archetypes add to it, drop from it or replace it, and class choices (an
   oracle's mystery, a cavalier's order, a kineticist's element, a domain) add their own. The changes are read from the
   rules text by build_data.py (class_skills.py): cs = { add, drop, set, lvl } on archetypes, class options and domains.
   Traits and race count for every class. A bare "Knowledge", "Craft", "Perform" or "Profession" means every kind. */
const KNOWLEDGES = D.skills.map(s => s.n).filter(n => n.startsWith('Knowledge ('));
// Archetypes that keep their choice but not its class skills, where the "replaces" line does not say so
const NO_CHOICE_SKILLS = new Set(['dual-cursed oracle', 'pei zin practitioner']);
function dropSkill(set, n) {
  const kind = n.replace(/\s*\(.*\)$/, '');
  if (n.startsWith('Knowledge (') && set.delete('Knowledge')) for (const k of KNOWLEDGES) set.add(k); // "every Knowledge" minus one kind
  for (const k of [...set]) if (k === n || (n === kind && k.startsWith(n + ' ('))) set.delete(k);
}
function applyClassSkills(set, cs, n) {
  if (!cs || n < (cs.lvl || 1)) return;
  if (cs.set) { set.clear(); for (const k of cs.set) set.add(k); }
  for (const k of cs.drop || []) dropSkill(set, k);
  for (const k of cs.add || []) set.add(k);
}
/** The class skills one class gives at class level n, with its archetypes and choices. */
function classSkillsOf(cls, n) {
  const out = new Set(CLS(cls).cskills || []), arch = C.archetypes.map(a => ARCH.get(lc(a))).filter(a => a && archClassOf(a) === cls);
  for (const a of arch) if (a.cs && a.cs.set) applyClassSkills(out, a.cs, n);
  if (!arch.some(a => NO_CHOICE_SKILLS.has(lc(a.n)) || (a.repl || []).some(r => /\bskills\b.*\bmystery\b/i.test(r)))) for (const r of choicesHeld(cls, n)) applyClassSkills(out, r.cs, n);
  for (const a of arch) if (!(a.cs && a.cs.set)) applyClassSkills(out, a.cs, n);
  for (const d of domainsOf(cls)) applyClassSkills(out, d.cs, n);
  return out;
}
/** The class skills that come from class levels: all classes and class modules (sorcerer bloodline). */
/** Class features that make every skill a class skill: a bard's jack-of-all-trades from 16th level, an archivist's from 11th. */
const everyClassSkill = () => hasArch('Archivist') ? levelsIn('Bard') >= 11 : levelsIn('Bard') >= 16 && !replacedBy('jack-of-all-trades');
function classLevelSkills() {
  const s = new Set(everyClassSkill() ? allSkillNames() : []); for (const [c, n] of featureClasses()) for (const k of classSkillsOf(c, n)) s.add(k);
  for (const l of hookAll('classSkills', (h, n) => h(n))) for (const k of l) s.add(k);
  return s;
}
/** Takes one skill out of a set for good; a bare "Perform" in it becomes the other kinds of Perform. */
function barSkill(set, n) {
  const kind = n.replace(/\s*\(.*\)$/, '');
  if (kind !== n && kind !== 'Knowledge' && set.delete(kind)) for (const k of [...(SKILL_KINDS[kind] || []), ...allSkillNames().filter(k => k.startsWith(kind + ' ('))]) set.add(k);
  dropSkill(set, n);
}
/** Every class skill of the character: from class levels, traits, race and feats, without those the race can never have. */
function classSkillList(withRacePicks = true) {
  const s = classLevelSkills();
  for (const k of [...traitClassSkills(), ...raceClassSkills(), ...featClassSkills(), ...(withRacePicks ? racePickClassSkills() : [])]) s.add(k);
  for (const k of raceNeverSkills()) barSkill(s, k);
  return s;
}
const inClassSkills = (set, n) => set.has(n) || set.has(n.replace(/\s*\(.*\)$/, ''))
  || n === 'Lore' // Unchained: Lore is always a class skill (background skills only)
  || (n.startsWith('Artistry') && [...set].some(k => /^(Craft|Perform)/.test(k)));
// One skill for the character on the page. The virtual table calls it by name (its builder-bridge.js), so keep it.
function isClassSkill(n) { return inClassSkills(classSkillList(), n); }
