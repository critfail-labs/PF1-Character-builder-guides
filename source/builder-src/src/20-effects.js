/* ---------- effects mini-language ---------- */
// "Cha enhancement +6; saves resistance +4; AC armor +4; maxdex =6; skill:Perform (oratory) racial +2"
function normTarget(t) {
  t = t.trim(); const l = lc(t);
  for (const a of ABIL) if (l === lc(a)) return a;
  if (ABIL_FULL[l]) return ABIL_FULL[l];
  if (l.startsWith('skill:')) return 'skill:' + t.slice(6).trim();
  return l;
}
function parseEffects(str, src) {
  const out = []; if (!str) return out;
  for (let part of String(str).split(/;|\n/)) {
    part = part.trim().replace(/−/g, '-'); if (!part) continue;
    let m = /^(.+?)\s*=\s*(-?\d+)$/.exec(part);
    if (m) { out.push({ t: normTarget(m[1]), set: +m[2], src }); continue; }
    m = /^(.+?)\s+(?:([a-z]+)\s+)?([+-]\d+)$/i.exec(part);
    if (m) out.push({ t: normTarget(m[1]), type: lc(m[2] || 'untyped'), v: +m[3], src });
    else out.push({ t: '?', bad: part, src });
  }
  return out;
}
// Derive an effect string from rules text for simple, common wordings. Shown to the user and editable.
function deriveEffect(text) {
  if (!text) return '';
  const out = []; const t = text.replace(/\s+/g, ' ');
  const re = /\+(\d+) (\w+) bonus on (?:all )?([A-Za-z ()]+?)(?: checks| saving throws| saves)?[.,;]/g;
  for (const m of t.matchAll(re)) {
    const v = m[1], type = m[2], what = lc(m[3]);
    const pair = /^(\w+) and (\w+)$/.exec(what); // "concentration and initiative checks"
    if (pair && pair.every((w, i) => !i || ['concentration', 'initiative'].includes(w))) { for (const w of pair.slice(1)) out.push(`${w === 'initiative' ? 'init' : w} ${type} +${v}`); continue; }
    if (what === 'initiative') out.push(`init ${type} +${v}`);
    else if (what === 'concentration') out.push(`concentration ${type} +${v}`);
    else if (what === 'saving throws' || what === 'all saving throws' || what === 'all') out.push(`saves ${type} +${v}`);
    else if (/^fortitude/.test(what)) out.push(`fort ${type} +${v}`);
    else if (/^reflex/.test(what)) out.push(`ref ${type} +${v}`);
    else if (/^will/.test(what)) out.push(`will ${type} +${v}`);
    else { const sk = D.skills.find(s => lc(s.n) === what); if (sk) out.push(`skill:${sk.n} ${type} +${v}`); }
  }
  // skill lists, and a skill whose sentence goes on: "+1 trait bonus on Bluff, Knowledge (local), and Sense Motive checks",
  // "+1 trait bonus on Stealth checks and Stealth is a class skill". Every name must be a skill; "or" (a choice) and
  // conditions ("checks to...", "checks in...") are left for the player.
  for (const m of t.matchAll(/\+(\d+) (\w+) bonus on (?:all )?([A-Z][A-Za-z ()',]*?) (?:skill )?checks(?=[.;]|,? and |, but )/g)) {
    if (/ or /.test(m[3])) continue;
    const items = m[3].split(/,\s*(?:and\s+)?|\s+and\s+/).map(x => x.trim()).filter(Boolean);
    const sks = items.map(x => D.skills.find(s => lc(s.n) === lc(x)));
    if (sks.every(Boolean)) for (const sk of sks) { const e = `skill:${sk.n} ${m[2]} +${m[1]}`; if (!out.includes(e)) out.push(e); }
  }
  // race builder movement: "+10 foot bonus to their base speed" (Fast, Quadruped; untyped, so picks stack),
  // "+10 foot bonus to their swim speed" (Powerful Swimmer), "a climb speed of 20 feet" (Climb, Swim, Burrow, Flight)
  const bs = /\+(\d+) foot bonus to their base speed/.exec(t); if (bs) out.push(`speed +${bs[1]}`);
  const ms = /\+(\d+) foot bonus to their (climb|swim|burrow|fly) speed/.exec(t); if (ms) out.push(`speed:${ms[2]} +${ms[1]}`);
  for (const m of t.matchAll(/\b(?:gain|have) an? (climb|swim|burrow|fly) speed of (\d+) feet/g)) out.push(`speed:${m[1]} =${m[2]}`);
  const na = /\+(\d+) natural armor bonus/.exec(t); if (na) out.push(`AC natural +${na[1]}`); // race builder: natural armor traits (they stack)
  return out.join('; ');
}

/* known feat effects (benefits checked against the feat text in the reference data) */
function featEffect(name, ranksOf) {
  const hb = hbFeatFx(name); if (hb != null) return hb; // a homebrew feat: its pack's effects
  const b = lc(name.replace(/\s*\(.*\)$/, '')), p = featParam(name);
  switch (b) {
    case 'improved initiative': return 'init +4';
    case 'accomplished sneak attacker': return 'sneak +1';
    case 'iron will': return 'will +2';
    case 'lightning reflexes': return 'ref +2';
    case 'great fortitude': return 'fort +2';
    case 'dodge': return 'AC dodge +1';
    case 'extra performance': return 'perf +6';
    case 'spell focus': case 'greater spell focus': return p ? `spelldc:${lc(p)} +1` : '';
    case 'skill focus': { if (!p) return ''; const sk = matchSkillName(p); return sk ? `skill:${sk} +${(ranksOf(sk) >= 10) ? 6 : 3}` : ''; }
  }
  return '';
}
function matchSkillName(p) { const l = lc(p); const all = allSkillNames(); return all.find(s => lc(s) === l) || D.skills.map(s => s.n).find(s => lc(s) === l) || null; }
