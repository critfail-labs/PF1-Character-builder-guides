/* ---------- weapon and armor proficiency ----------
   Class armor and "all simple / martial weapons" come from build_data.py (D.classes[c].prof). Single weapons are read here
   from the rules text itself, because classes, archetypes and racial traits all say it in their own words ("simple weapons,
   plus the hand crossbow and rapier", "the club, crossbow (light or heavy)...", "treat any weapon with the word dwarven in
   its name as a martial weapon"). profSources() lists who gives what, profHeld() adds it up; weaponProf() asks it about one
   weapon, armorHeld() lists the armor. The sheet's list is made in 77-proficiency-view.js. */
const PROFS = {}; for (const [cn, c] of Object.entries(D.classes)) PROFS[cn] = c.prof || { simple: false, martial: false, list: [], armor: [] };
const weaponKey = n => lc(n).replace(/\s*[([].*$/, '');
let WEAPON_WORDS = null; // every weapon name of the equipment table as one pattern, longest first ("sword cane" before "sword")
function weaponsNamed(text) {
  if (!WEAPON_WORDS) { const ns = [...new Set(D.equipment.filter(e => /^weapons-(simple|martial|exotic|firearm)$/.test(e.g || '')).map(e => weaponKey(e.n)))].sort((a, b) => b.length - a.length);
    WEAPON_WORDS = new RegExp('(?<![\\w-])(' + ns.map(n => n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')(?:e?s)?(?![\\w-])', 'g'); }
  const t = lc(text).replace(/crossbow \(light or heavy\)/g, 'light crossbow, heavy crossbow').replace(/repeating crossbow(?!\w)/g, 'repeating hand crossbow, repeating light crossbow, repeating heavy crossbow').replace(/\bflails and heavy flails/g, 'light flail, heavy flail').replace(/shortsword/g, 'short sword').replace(/scarves\b/g, 'scarf').replace(/knives\b/g, 'knife');
  return [...t.matchAll(WEAPON_WORDS)].map(m => m[1]);
}
const PROF_TEXT = new Map();
/** What a rules text grants: { simple, martial, names, asMartial, words, firearms, monk, groups, deity }. */
function profFromText(text) {
  const key = String(text || ''); if (PROF_TEXT.has(key)) return PROF_TEXT.get(key);
  const out = { simple: false, martial: false, names: [], asMartial: [], words: [], firearms: false, monk: false, groups: [], deity: false };
  for (const line of key.replace(/’/g, "'").split(/(?<=[.;])\s+|\n/)) {
    const s0 = line.replace(/,? \bbut (?:not|loses|(?:he|she|they)(?:'s|'re)? not|(?:is|are|does|do) not|(?:is|are|does|do)n't)\b.*$/i, ''); // what comes after "but not" is taken away
    if (!/proficien/i.test(s0) || /\|/.test(s0) || /not (?:gain )?proficien|n't (?:gain )?proficien|\bloses?\b|must be proficient|prerequisite|provided that|\bif (?:he|she|it|the)\b/i.test(s0)) continue;
    // "replaces their proficiency with the rapier" grants nothing
    const [grant, treat] = s0.replace(/\b(?:this|which) (?:ability |trait )?(?:replaces|alters)\b.*$/i, '').split(/\btreats?\b/i);
    if (/simple (?:and martial )?weapons/i.test(grant)) out.simple = true;
    if (/(?:all|and) martial weapons|all simple and martial/i.test(grant)) out.martial = true;
    out.names.push(...weaponsNamed(grant));
    if (/\bfirearms\b/i.test(grant)) out.firearms = true;
    if (/monk special weapon quality/i.test(grant)) out.monk = true;
    if (/favored weapon/i.test(grant)) out.deity = true;
    for (const m of grant.matchAll(/weapons from the (\w+) (?:fighter )?weapon group/gi)) out.groups.push(lc(m[1]));
    if (treat) { const w = /the word ["“]?(\w+)["”]? in/i.exec(treat); if (w) out.words.push(lc(w[1])); if (/martial/i.test(treat)) out.asMartial.push(...weaponsNamed(treat)); }
  }
  PROF_TEXT.set(key, out); return out;
}
const profParagraph = cls => { const t = String((D.classes[cls] || {}).text || ''); return (/(?:^|\n)(?:Weapon and )?Armor Proficienc(?:y|ies): [^\n]+/.exec(t) || /(?:^|\n)Weapon Proficienc(?:y|ies): (?!Must be)[^\n]+/.exec(t) || [''])[0]; };
/* ----- who gives which proficiency ----- */
const PROF_FEAT_ARMOR = [[/^tower shield proficiency/i, 'T'], [/^shield proficiency/i, 'S'], [/^armor proficiency\W+light|^light armor proficiency/i, 'L'], [/^armor proficiency\W+medium|^medium armor proficiency/i, 'M'], [/^armor proficiency\W+heavy|^heavy armor proficiency/i, 'H']];
const EMPTY_PROF = { simple: false, martial: false, firearms: false, monk: false, deity: false, unsure: false, names: [], asMartial: [], words: [], groups: [], fits: [], armor: [] };
const profSource = (src, given) => Object.assign({}, EMPTY_PROF, { src }, given);
function classProfSource(cls) {
  const p = classProf(cls), all = k => p.L.flatMap(x => x[k]);
  return profSource(cls, { simple: p.simple, martial: p.martial, firearms: p.firearms, deity: p.deity, unsure: p.unsure, names: p.names, fits: p.fits, armor: [...p.armor], monk: p.L.some(x => x.monk), asMartial: all('asMartial'), words: all('words'), groups: all('groups') });
}
function raceProfSources() {
  const rep = stdReplaced(), own = customRace() ? [] : raceTraitsOf((RACE.get(lc(C.race.std)) || {}).n).filter(t => t.kind === 'standard' ? !rep.has(lc(t.n)) : (C.race.alts || []).some(a => a.n === t.n)).map(t => profSource(`${t.n} (${C.race.std})`, profFromText(t.text)));
  // custom race: Swordtrained names its weapons, Weapon Familiarity takes what the player typed next to the pick
  return [...own, ...racePickProfs(), ...builtTraits().filter(t => /weapon familiarity|swordtrained|weapon training/i.test(t.n)).map(t => { const d = RB.traits.get(lc(t.n)), names = [...weaponsNamed(t.param || ''), ...(d ? profFromText(rbTraitBenefit(d)).names : [])];
    return profSource(`${t.n} (${pointsOn() ? 'race points' : C.race.name || 'race'})`, { names, unsure: !names.length }); })];
}
function featProfSource(n) {
  const armor = PROF_FEAT_ARMOR.find(([re]) => re.test(n)); if (armor) return profSource(n, { armor: ARMOR_KINDS[armor[1]] });
  if (!/weapon proficiency/i.test(n)) return null;
  if (/^simple/i.test(n)) return profSource(n, { simple: true });
  const w = weaponKey(featParam(n) || ''); return profSource(n, { firearms: /^firearms?$/.test(w), names: w && !/^firearms?$/.test(w) ? [w] : [], unsure: !w });
}
// a trait with a choice of benefits (Heirloom Weapon, Regional Recluse) doesn't say here which one was taken
const traitProfSource = t => { const text = String((TRAIT.get(lc(t.n)) || {}).text || ''); return /one of the following/i.test(text) ? null : profSource(`${t.n} (trait)`, profFromText(text)); };
/** Everything that makes the character proficient with something, one entry per class, racial trait, trait, feat and house
    rule: { src, simple, martial, firearms, monk, deity, unsure, names, asMartial, words, groups, fits, armor }. The
    favored weapon of a core deity is known (66-deities.js); that of another deity and a weapon the player picks aren't
    (deity, unsure): "can't tell", not "not proficient". at: with the classes and feats of that character level. */
function profSources(at) {
  const out = [...heldClasses(at).map(([c]) => classProfSource(c)), ...raceProfSources(), ...(C.traits || []).filter(t => t.n).map(traitProfSource), ...chosenFeats(at).map(f => featProfSource(f.n)), ...choiceProfs(), ...optionProfs()];
  if (C.focusWeapon) out.push(profSource('Focus weapon', { names: [weaponKey(C.focusWeapon)] }));
  if (C.gambit) out.push(profSource('Gambit house rule R0002: firearms are simple weapons', { firearms: true, house: true }));
  return out.filter(s => s && Object.keys(EMPTY_PROF).some(k => Array.isArray(s[k]) ? s[k].length : s[k]));
}
/** All sources added up: what weaponProf() and armorHeld() look at. */
function profHeld(S = profSources()) {
  const any = k => S.some(s => s[k]), all = k => S.flatMap(s => s[k]);
  return { simple: any('simple'), martial: any('martial'), firearms: any('firearms'), monk: any('monk'), unsure: (any('deity') && !favoredWeaponKey()) || any('unsure'), names: new Set([...all('names'), ...(any('deity') && favoredWeaponKey() ? [favoredWeaponKey()] : [])]), asMartial: new Set(all('asMartial')), words: new Set(all('words')), groups: new Set(all('groups')), fits: all('fits'), armor: new Set(all('armor')) };
}
/** Kinds of armor and shield the character is proficient with, feats included: 'light armor', 'buckler', 'shield', 'tower shield'... */
const armorHeld = () => profHeld().armor;
/** Heavy weaponry (Technology Guide pg. 18): its own Exotic Weapon Proficiency, or that for firearms in a harness. */
const heavyProf = P => chosenFeats().some(f => /^exotic weapon proficiency \(heavy weapon(s|ry)\)$/i.test(f.n)) || (P.firearms && wearing('Heavy weapon harness'));
/** Is the character proficient with this equipment-table weapon? true, false, or null when it can't be told. */
function weaponProf(w, hand, P = profHeld()) {
  if (/natural|unarmed/i.test((w.cat || '') + ' ' + w.n)) return true;
  const k = weaponKey(w.n), named = s => s.has(k) || s.has(k.replace(/^composite /, ''));
  if (named(P.names) || (w.g === 'weapons-firearm' && P.firearms) || (w.g === 'weapons-heavy' && heavyProf(P)) || (P.monk && /\bmonk\b/.test(w.spec || '')) || groupsOf(w.n).some(g => P.groups.has(lc(g)))) return true;
  if (P.fits.some(f => f(w))) return true;
  const group = profOf(w); // guns are simple or martial weapons in some campaigns
  if (group === 'Simple' && (P.simple || P.martial)) return true;
  const martial = group === 'Martial' || named(P.asMartial) || [...P.words].some(x => k.split(/[ -]/).includes(x)) || (hand === 'two' && /^(bastard sword|dwarven waraxe|katana)$/.test(k)); // these three are martial in two hands
  return martial && P.martial ? true : P.unsure ? null : false;
}
