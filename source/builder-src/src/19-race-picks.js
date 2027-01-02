/* ---------- racial traits where the player picks the skill, or something else ----------
   RACE_PICKS says what such a trait gives, by "Race|Trait" ("*|Trait" for every race; races built with the race builder use "custom"):
     n        how many skills are picked (0: the skills are fixed, only the extra bonus needs working out)
     of       the skills to pick from; a bare "Craft", "Knowledge", "Perform" or "Profession" means its kinds. Left out: any skill
     v, type  the bonus on each picked skill ('half': half the character level) and its type (racial unless said)
     cs       the picked skills are class skills
     never    the picked skills can never be class skills
     also     a second set of picks of the same trait, like an entry of its own; `as` names it. No skill can be in both
     ask      skills (pattern) that need the GM's permission: offered last and marked; bar: skills (pattern) never offered
     hint     a few words beside the drop-downs
     ifClass  the bonus on a skill that is a class skill from class levels anyway
     fx       a flat bonus in the same trait that the text reader doesn't find, or () => it when it grows with level
     opts     a choice that is no skill: { option: its effects }
     abil     the trait's own ability modifiers, for one that replaces the race's (raceMods, 30-calc.js); with n, `of` lists the
              abilities to pick from and v is what a picked one gets
   Choices that are no skill (a terrain, a foe, an energy) and their fields: 19-race-trait-choices.js.
   Picks are kept in C.race.picks[trait name] by position. A skill the player already typed an effect for is not added twice. */
const CRAFTS = ['Craft', 'Profession'], FEY_SKILLS = ['Acrobatics', 'Bluff', 'Climb', 'Diplomacy', 'Disguise', 'Escape Artist', 'Fly', 'Knowledge (nature)', 'Perception', 'Perform', 'Sense Motive', 'Sleight of Hand', 'Stealth', 'Swim', 'Use Magic Device'];
const energies = kinds => Object.fromEntries(kinds.map(k => [k, `resist:${lc(k)} =5`]));
const RACE_PICKS = {
  'Changeling|Witchborn': { n: 0, abil: { Int: 2, Cha: 2, Con: -2 } }, 'Kitsune|Keen Kitsune': { n: 0, abil: { Dex: 2, Int: 2, Str: -2 } }, 'Vine Leshy|Agile': { n: 0, abil: { Dex: 2, Wis: 2, Int: -2 } },
  'Half-Elf|Kindred-Raised': { n: 1, abil: { Cha: 2 }, of: ['Str', 'Dex', 'Con', 'Int', 'Wis'], v: 2 }, 'Half-Orc|Orc Atavism': { n: 1, abil: { Str: 2 }, of: ['Int', 'Wis', 'Cha'], v: -2 }, 'Human|Dual Talent': { n: 2, abil: {}, of: ABIL, v: 2 },
  'Elf|Elemental Resistance': { n: 1, opts: energies(['Acid', 'Cold', 'Electricity', 'Fire']) },
  'Kobold|Dragon-Scaled': { n: 1, opts: { 'Black or green scales': 'resist:acid =5', 'Blue scales': 'resist:electricity =5', 'Red scales': 'resist:fire =5', 'White scales': 'resist:cold =5' } },
  'Gathlain|Fey Resilience': { n: 0, of: [], fx: () => `dr =${1 + Math.floor(C.level / 5)} vs cold iron` },
  'Human|Aquatic Ancestry': { n: 0, of: ['Swim'], v: 'half' }, 'Human|Comprehensive Education': { n: 0, of: KNOWLEDGES, ifClass: 1 },
  'Gnome|Academician': { n: 1, of: ['Knowledge'], v: 2, type: 'untyped' },
  'Aphorite|Skilled': { n: 1, of: ['Craft'], v: 2 },
  'Catfolk|Curiosity': { n: 0, of: ['Knowledge (history)', 'Knowledge (local)'], ifClass: 2 },
  'Drow|Ambitious Schemer': { n: 1, of: ['Bluff', 'Diplomacy'], v: 2, type: 'untyped', cs: 1 },
  '*|Fey Thoughts': { n: 2, of: FEY_SKILLS, cs: 1 },
  'Elf|Memories Beyond Death': { n: 2, of: ['Knowledge'], cs: 1, ifClass: 1 },
  'Gathlain|Otherworldly Gossip': { n: 1, of: ['Knowledge'], v: 2 },
  'Gnome|Obsessive': { n: 1, of: CRAFTS, v: 2 },
  'Gnome|Explorer': { n: 1, of: ['Knowledge'], v: 2 },
  'Gnome|Artistic': { n: 1, of: ['Perform'], v: 2 },
  'Halfling|Practicality': { n: 1, of: CRAFTS, v: 2, type: 'untyped', fx: 'skill:Sense Motive +2' },
  'Halfling|Ingratiating': { n: 1, of: ['Perform'], v: 2, type: 'untyped' },
  'Halfling|Driven Worker': { n: 1, of: ['Craft', 'Perform', 'Profession'], v: 4 },
  'Human|Heart of the Fields': { n: 1, of: CRAFTS, v: 'half' },
  'Human|Industrious': { n: 1, of: CRAFTS, v: 2 },
  'Kobold|Wyrmcrowned': { n: 1, of: ['Diplomacy', 'Intimidate'], v: 2, cs: 1 },
  'Lashunta|Knowledgeable': { n: 1, of: ['Knowledge'], v: 2 },
  'Samsaran|Shards of the Past': { n: 2, v: 2, cs: 1 },
  'Vishkanya|Sensual': { n: 1, of: ['Perform'], v: 2, type: 'untyped' },
  'Wayang|In the Shadows': { n: 2, of: ['Appraise', 'Bluff', 'Craft', 'Profession', 'Sleight of Hand'], v: 2 },
  'Wyvaran|Memories of the Forgotten': { n: 2, of: ['Knowledge'], v: 2, cs: 1 },
  'custom|Skill Training': { n: 2, cs: 1 },
};
/** The held traits with skills to pick: [{ n: trait name (and `as` of a second set), of: trait name, sp, picks: [skill or ''] }]. */
function racePicks() {
  const seen = new Set(), out = [], alts = altTraitsHeld().map(t => noApos(t.n));
  for (const [race, t] of [...[...stdTraitsHeld(), ...altTraitsHeld()].map(t => [C.race.std, t]), ...builtTraits().map(t => ['custom', t])]) {
    const sp = RACE_PICKS[race + '|' + t.n] || RACE_PICKS['*|' + t.n]; if (!sp || seen.has(t.n) || (sp.unless || []).some(n => alts.includes(noApos(n)))) continue; seen.add(t.n);
    for (const [n, x] of [[t.n, sp], ...[].concat(sp.also || []).map(a => [`${t.n} (${a.as})`, a])]) { const got = (C.race.picks || {})[n] || {}; out.push({ n, of: t.n, sp: x, picks: Array.from({ length: x.n }, (_, i) => got[i] || '') }); }
  }
  return out;
}
const racePicksOpen = () => racePicks().filter(p => p.picks.filter(Boolean).length < (p.sp.few || p.sp.n));
/** Skills the player typed an effect for by hand. */
const raceTyped = n => new RegExp('skill:' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\w| \\()', 'i').test([C.race.stdEffect, ...(C.race.alts || []).map(a => a.effect)].join(';'));
const racePickClassSkills = () => racePicks().flatMap(p => p.sp.cs ? p.picks.filter(Boolean) : []);
const raceNeverSkills = () => racePicks().flatMap(p => p.sp.never ? p.picks.filter(Boolean) : []);
function racePickEffects() {
  const out = []; let own = null;
  for (const { n, sp, picks } of racePicks()) {
    const src = 'Race: ' + n, add = (k, v) => { if (v && !raceTyped(k)) out.push({ t: 'skill:' + k, type: sp.type || 'racial', v, src }); };
    if (sp.fx) out.push(...parseEffects(typeof sp.fx === 'function' ? sp.fx() : sp.fx, src).filter(e => !/^skill:/.test(e.t) || !raceTyped(e.t.slice(6))));
    if (sp.opts) out.push(...picks.flatMap(k => parseEffects(sp.opts[k], src)));
    if (raceChoiceOnly(sp) || sp.abil) continue;
    for (const k of new Set(sp.n ? picks.filter(Boolean) : sp.of)) { add(k, sp.v === 'half' ? Math.floor(C.level / 2) : sp.v); if (sp.ifClass) { own = own || classLevelSkills(); if (inClassSkills(own, k)) add(k, sp.ifClass); } }
  }
  out.push(...raceEnergyEffects());
  // the race builder's Skill Bonus names its skill in the trait itself: +2 on one, or +1 on each of two
  for (const t of builtTraits()) if (t.n === 'Skill Bonus' && !/skill:/.test(t.effect || '')) {
    const k = skillsNamed(t.param); for (const s of k.slice(0, 2)) out.push({ t: 'skill:' + s, type: 'racial', v: k.length > 1 ? 1 : 2, src: `Race: Skill Bonus (${t.param})` });
  }
  return out;
}
/** The ability modifiers of an alternate trait that replaces the race's: the trait's own and the picked ones. A player who
    typed them in the trait's effect box (the only way before v0.43) keeps those. */
function raceTraitAbil() {
  const m = {}, typed = (C.race.alts || []).some(a => parseEffects(a.effect).some(e => ABIL.includes(e.t))); if (typed) return m;
  for (const { sp, picks } of racePicks()) if (sp.abil) { for (const [a, v] of Object.entries(sp.abil)) m[a] = (m[a] || 0) + v; for (const a of new Set(picks.filter(Boolean))) m[a] = (m[a] || 0) + sp.v; }
  return m;
}
/** The skills a text names, separated by commas, "and" or "/": "Stealth, Climb". */
const skillsNamed = text => { const all = allSkillNames(); return String(text || '').split(/\s*(?:,|;|\/| and )\s*/).map(x => all.find(n => lc(n) === lc(x.trim()))).filter(Boolean); };
/** What a held trait's picks are, for the sheet and the exports: "Craft (armor) +2, class skill". '' when it has none. */
function racePickText(name) { return racePicks().filter(x => x.of === name && x.sp.n).map(onePickText).join('; '); }
function onePickText(p) {
  const v = p.sp.v === 'half' ? Math.floor(C.level / 2) : p.sp.v;
  return (p.picks.filter(Boolean).join(', ') || (raceChoiceOnly(p.sp) || p.sp.abil ? 'not chosen' : 'skill not chosen')) + (v ? ` ${sgn(v)}` : '') + (p.sp.cs ? `, class skill${p.sp.n > 1 ? 's' : ''}` : p.sp.never ? ', never class skills' : '');
}
/** What a trait's drop-downs offer. */
function racePickOptions(sp, now) {
  if (raceChoiceOnly(sp)) return raceChoiceNames(sp); if (sp.abil) return sp.of;
  const l = skillPickOptions(sp.of, now).filter(k => !sp.bar || !sp.bar.test(k)), late = k => +!!(sp.ask && sp.ask.test(k)); return sp.ask ? l.sort((a, b) => late(a) - late(b)) : l;
}
/** What the trait's picks hold, both sets together. */
const racePicksTaken = p => racePicks().filter(x => x.of === p.of).flatMap(x => x.picks).filter(Boolean);
/** The drop-downs, one line per trait. A trait bought in the race builder has them in its own row: `built` is its name there. */
function racePicksHtml(built) {
  const bought = new Set(builtTraits().map(t => t.n)), list = racePicks().filter(p => p.sp.n && (built ? p.of === built : !bought.has(p.of))), open = new Set(racePicksOpen().map(p => p.n)); if (!list.length) return '';
  return `<div class="racepicks">${list.map(p => { const { n, sp, picks } = p, taken = racePicksTaken(p); return `<div class="row small">${built ? '' : `<b>${esc(n)}</b> `}${picks.map((v, i) => sel(`race.picks.${n}.${i}`, [['', raceChoiceOnly(sp) ? 'choose…' : sp.abil ? 'choose an ability…' : 'choose a skill…'], ...racePickOptions(sp, [v]).filter(k => k === v || !taken.includes(k)).map(k => [k, k + (sp.ask && sp.ask.test(k) ? ' (ask your GM)' : '')])], `aria-label="Choice for ${esc(n)}" style="max-width:220px" class="${v || !open.has(n) ? '' : 'warn'}"`)).join(' ')}
    <span class="mut">${[sp.opts && picks[0] && fxSummary(sp.opts[picks[0]]), sp.v && `${sgn(sp.v === 'half' ? Math.floor(C.level / 2) : sp.v)}${sp.type ? '' : ' racial'}`, sp.cs && 'class skill', sp.never && 'never a class skill', sp.ifClass && `${sgn(sp.ifClass)} if it already is one`].filter(Boolean).join(', ').replace(/.$/, '$& (counted)')}${sp.hint ? ` ${esc(sp.hint)}` : ''}</span></div>`; }).join('')}</div>`;
}
/** Quick build's pick: a skill the plan names, else one that gains the most (a new class skill, or one the class already trains). */
const RACE_PICK_FIRST = ['Perception', 'Stealth', 'Diplomacy', 'Bluff', 'Acrobatics', 'Use Magic Device', 'Knowledge (religion)', 'Knowledge (arcana)', 'Intimidate', 'Craft (alchemy)'];
/** The same for skills a trait makes worse: seldom rolled ones first. */
const RACE_WEAK_FIRST = ['Appraise', 'Disguise', 'Handle Animal', 'Sleight of Hand', 'Escape Artist', 'Swim', 'Ride', 'Linguistics', 'Fly', 'Heal', 'Climb'];
function quickRacePicks(part, put) {
  const said = lc(part('skill'));
  for (const p of racePicksOpen()) p.picks.forEach((v, i) => {
    const { n, sp } = p; if (v) return;
    if (sp.never) { const cs = classSkillList(), free = racePickOptions(sp).filter(k => !sp.ask.test(k) && !racePicksTaken(p).includes(k)), idle = free.filter(k => !cs.has(k) && !ranksIn(k) && !said.includes(lc(k))); put(`race.picks.${n}.${i}`, n, RACE_WEAK_FIRST.find(k => idle.includes(k)) || idle[0] || free[0]); return; }
    if (sp.first) { const o = racePickOptions(sp), taken = racePicksTaken(p); put(`race.picks.${n}.${i}`, n, [...sp.first, ...o].find(k => o.includes(k) && !taken.includes(k))); return; }
    if (raceChoiceOnly(sp) || sp.abil) { const o = racePickOptions(sp), key = keyAbil(C.cls), best = sp.v < 0 ? o.filter(k => k !== key)[0] : [key, 'Con', 'Dex', ...o].find(k => o.includes(k) && !Object.values((C.race.picks || {})[n] || {}).includes(k)) || o[0]; put(`race.picks.${n}.${i}`, n, best); return; }
    const own = classSkillList(), taken = racePicksTaken(p), at = k => { const j = said.indexOf(lc(k)), f = RACE_PICK_FIRST.indexOf(k); return (j >= 0 ? j : 5e3 + (f < 0 ? 50 : f)) + (sp.cs === undefined === inClassSkills(own, k) ? 0 : 1e4); };
    const best = skillPickOptions(sp.of).filter(k => !taken.includes(k)).sort((a, b) => at(a) - at(b))[0]; if (best) put(`race.picks.${n}.${i}`, n, best);
  });
}
