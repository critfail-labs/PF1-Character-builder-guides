/* ---------- Favored class and its bonuses ----------
   C.favored is '' for "the main class", or a class picked on purpose. C.fcb[level] says what each level's bonus went to:
     'hp', 'skill', 'other' (typed in C.fcbOther), or a race's option: 'race:<class>:<race>' ('#2' for a race's second one).
   With the Gambit house rules and gestalt both on, every class held is a favored class, so every level gives its bonus,
   whichever class it is a level of (everyLevelFavored). It is still one bonus a level: both sides' options are in the list.
   The class is part of the key, so a pick never turns into another class's option. A bonus counts only on levels of a
   favored class. One place reads the picks (fcbPicks); the Class tab, sheet, numbers and exports all use it. */
const favored = () => C.favored || C.cls;
/* Multitalented (half-elf): two favored classes. The second is C.favored2, or else the first other base class held. */
const twoFavored = () => C.race.mode === 'standard' && stdTraitsHeld().some(t => /^Multitalented$/i.test(t.n));
const favored2 = () => { if (!twoFavored()) return ''; const c = C.favored2 || (heldClasses().find(([k]) => k !== favored() && CLS(k).kind !== 'prestige') || [''])[0]; return c === favored() ? '' : c; };
/** Gambit's gestalt rule: a favored class bonus at every level, prestige class levels included. */
const everyLevelFavored = () => !!C.gambit && gestaltOn();
const isFavored = c => !!c && (everyLevelFavored() || c === favored() || c === favored2());
/** The favored classes that count for this character: every class held under Gambit's gestalt rule. */
const favoredClasses = () => everyLevelFavored() ? heldClasses().map(([c]) => c) : [favored(), favored2()].filter(Boolean);
const favoredNames = () => favoredClasses().join(' and ');
const favoredAt = l => classesAt(l).filter(isFavored);
function fcbCount(kind, upTo, cls) { // cls: only that favored class's levels
  let n = 0; for (let l = 1; l <= upTo; l++) if (C.fcb[l] === kind && favoredAt(l).some(c => !cls || c === cls)) n++; return n;
}

/* ----- the races' options ----- */
const FCB_PRE = 'race:', isRaceFcb = k => String(k || '').startsWith(FCB_PRE);
/** A race's options for a class: [[class, text]]. An unchained class uses its original class's. */
const fcbFor = (r, cls = C.cls) => r ? [...(r.fcb || []).filter(f => !f[0] || archKey(f[0]) === archKey(cls)), ...classFcb(r, cls)] : [];
/** The options printed with the class that the race's own list lacks (most of the core races' in the Advanced Player's Guide):
    lines such as "Human (Advanced Race Guide pg. 73): Add one spell known...". They follow the race's list, so saved picks keep their number. */
const CLASS_FCB = new Map(), fcbWords = s => lc(s).replace(/[^a-z0-9]+/g, '').slice(0, 40);
function classFcb(r, cls) {
  const key = `${r.n}|${cls}`; if (CLASS_FCB.has(key)) return CLASS_FCB.get(key);
  const have = new Set((r.fcb || []).filter(f => !f[0] || archKey(f[0]) === archKey(cls)).map(f => fcbWords(f[1]))), out = [];
  for (const [, race, text] of String((D.classes[cls] || {}).text || '').matchAll(/^([A-Z][\w' -]+?) \([^)\n]*pg\. \d+[^)\n]*\): (.+)$/gm)) if (lc(race) === lc(r.n) && !have.has(fcbWords(text))) { have.add(fcbWords(text)); out.push([cls, text]); }
  CLASS_FCB.set(key, out); return out;
}
// races that count as another race too, so they may take its options (Advanced Race Guide FAQ)
const FCB_ALSO = { 'Half-Elf': ['Elf', 'Human'], 'Half-Orc': ['Human', 'Orc'] };
const ownFcbRaces = () => C.race.mode === 'standard' ? [C.race.std, ...(FCB_ALSO[C.race.std] || [])] : [];
/** Bonuses a class opens to every race (fcb of its record, third-party classes), in the shape of a race. */
const ANY_RACE = 'Any race', anyRace = cls => ({ n: ANY_RACE, fcb: ((D.classes[cls] || {}).fcb || []).map(t => [cls, t]) });
const fcbOptionsOf = (r, cls) => fcbFor(r, cls).map((f, i) => ({ key: `${FCB_PRE}${cls}:${r.n}${i ? '#' + (i + 1) : ''}`, cls, race: r.n, text: f[1], own: r.n === ANY_RACE || ownFcbRaces().includes(r.n) }));
/** What a character may pick for a class: its own race's options first, then every race's with the Gambit house rules on. */
function fcbOptions(cls) {
  const own = ownFcbRaces(), races = [...own.map(n => RACE.get(lc(n))), ...(C.gambit ? D.races.filter(r => !own.includes(r.n)) : [])];
  return [anyRace(cls), ...races.filter(Boolean)].flatMap(r => fcbOptionsOf(r, cls));
}
/** The option a stored key means, or null. */
function fcbOption(key) {
  const m = /^race:([^:]+):(.+?)(?:#(\d+))?$/.exec(key || ''); if (!m) return null;
  return fcbOptionsOf(m[2] === ANY_RACE ? anyRace(m[1]) : RACE.get(lc(m[2])), m[1]).find(o => o.key === key) || null;
}
/** The racial options in use up to a level: [{ key, cls, race, text, own, n, levels }], n = how many times taken. */
function fcbPicks(upTo = C.level) {
  const by = new Map();
  for (let l = 1; l <= upTo; l++) { const o = fcbOption(C.fcb[l]); if (!o || !favoredAt(l).includes(o.cls)) continue;
    if (!by.has(o.key)) by.set(o.key, Object.assign(o, { n: 0, levels: [] })); const p = by.get(o.key); p.n++; p.levels.push(l); }
  return [...by.values()];
}

/** Its name in breakdowns and exports (the same in both, so an export can attach the numbers to the row). */
const fcbName = o => `Favored Class Bonus (${o.race} ${lc(o.cls)}${/#/.test(o.key) ? ', second option' : ''})`;

/* ----- what an option adds up to ----- */
const fcbFirst = text => S(text).replace(/’/g, "'").split(/\.\s/)[0].replace(/\.$/, '');
/** The amount after n picks, rounded down and held to a maximum the text states; null when the text has no single amount. */
function fcbTotal(text, n) {
  const m = /^(?:Add|Gain) (?:an? )?(?:additional )?\+?(\d+)(?:\/(\d+))?(?= )/.exec(fcbFirst(text)); if (!m) return null;
  if ((fcbFirst(text).match(/\d+\/\d+/g) || []).length > 1 || /\band \+?\d/.test(fcbFirst(text))) return null;
  // a maximum for each spell, enemy or skill isn't a maximum for the total
  const max = /different (?:skill|creature)/.test(text) ? null : /\bmax(?:imum)?(?: bonus)?(?: of)? \+?(\d+)(?![^).]*\b(?:per|any)\b)/.exec(text), v = Math.floor(n * m[1] / (m[2] || 1));
  return { each: m[1] + (m[2] ? '/' + m[2] : ''), v: max ? Math.min(v, +max[1]) : v };
}
/** "6 × 1/4 = 1", or "taken 6 times". */
const fcbTally = p => { const t = fcbTotal(p.text, p.n); return t ? `${p.n} × ${t.each} = ${t.v}` : `taken ${p.n} time${p.n > 1 ? 's' : ''}`; };
/** The part of an option the builder can add to the numbers: always-on bonuses on whole skills or concentration, performance
    rounds and base speed. Anything that depends on the situation stays text, for the player to apply. */
function fcbEffect(text, n) {
  const s = fcbFirst(text), out = (t, v, type) => v ? [`${t}${type ? ' ' + type : ''} +${v}`] : [];
  if (/^Add \+?1 to the bard's total number of bardic performance rounds per day$/.test(s)) return out('perf', n).join('');
  if (/^Add \+?1 (?:foot )?to the (?:barbarian|bloodrager|brawler|monk|shifter)'s base speed$/.test(s)) return out('speed', 5 * Math.floor(n / 5)).join('');
  const cmd = /^(?:Add|Gain) (?:a )?\+?1 (?:bonus )?to the \w+'s CMD when (?:she's )?resisting (?:an? )?((?!two )[\w ]+?)(?: attempts?| combat maneuver)?$/.exec(s); if (cmd && !/\band\b/.test(cmd[1])) return `cmd +${n} vs ${cmd[1]}`;
  const m = /^(?:Add|Gain) (?:a )?\+?(\d+)(?:\/(\d+))? (racial )?(?:bonus )?(?:on|to) (.+)$/.exec(s); if (!m) return '';
  const each = m[1] + (m[2] ? '/' + m[2] : ''), list = m[4].split(`a +${each} bonus on`).join(',').replace(/\b(?:skill )?checks\b/g, '').split(/,|\band\b/).map(x => x.trim()).filter(Boolean);
  const names = list.map(x => x === 'concentration' ? x : (D.skills.find(k => k.n === x) || {}).n); if (!names.length || names.some(x => !x)) return '';
  const v = Math.floor(n * m[1] / (m[2] || 1)); return names.flatMap(x => out(x === 'concentration' ? x : 'skill:' + x, v, m[3] && 'racial')).join('; ');
}
const fcbEffects = () => fcbPicks().flatMap(p => parseEffects(fcbEffect(p.text, p.n), fcbName(p)));
/** Extra spells known from "Add one spell known..." for a class that knows a set number of spells. */
const fcbSpellsKnown = cls => fcbPicks().filter(p => p.cls === cls && /^Add one (?:\w+ )?spell\b/.test(p.text)).reduce((s, p) => s + p.n, 0);

/** Levels of a class whose bonus went to anything but hp or a skill rank. */
const fcbAltCount = cls => fcbCount('other', C.level, cls) + fcbPicks().filter(p => p.cls === cls).reduce((s, p) => s + p.n, 0);

/* ----- picking ----- */
const fcbShort = o => `${o.race}: ${o.text.length > 70 ? o.text.slice(0, 68).trim() + '…' : o.text}`;
/** The drop-down for one level (Class tab and the level up panel). */
function fcbSelect(l) {
  const v = C.fcb[l], opts = favoredAt(l).flatMap(fcbOptions), now = isRaceFcb(v) && !opts.some(o => o.key === v) ? fcbOption(v) : null;
  return sel('fcb.' + l, [['hp', '+1 hp'], ['skill', '+1 skill rank'], ...opts.map(o => [o.key, fcbShort(o)]), ...(isRaceFcb(v) && !opts.some(o => o.key === v) ? [[v, now ? `CHECK: ${fcbShort(now)}` : 'CHECK: unknown option']] : []), ['other', 'Something else (type it below)']], 'style="max-width:210px" aria-label="Favored class bonus, level ' + l + '"');
}
/** Puts an option on every level of its class, future ones too; a second click puts those levels back to +1 hp. */
function toggleFcb(key) {
  const o = fcbOption(key); if (!o) return; confirmReplace();
  const on = fcbPicks().some(p => p.key === key);
  for (let l = 1; l <= 20; l++) if (on ? C.fcb[l] === key : favoredAt(l).includes(o.cls)) C.fcb[l] = on ? 'hp' : key;
}
/** The main class changed: options of the old class go back to +1 hp. */
function dropFcbOf(cls) { for (const l of Object.keys(C.fcb)) if (String(C.fcb[l]).startsWith(`${FCB_PRE}${cls}:`)) C.fcb[l] = 'hp'; }
const FCB_LIST = { open: false };
document.addEventListener('toggle', e => { if (e.target.id === 'fcbAll') FCB_LIST.open = e.target.open; }, true);
function fcbRows(opts, picks) {
  return opts.map(o => { const p = picks.find(x => x.key === o.key);
    return `<tr data-q="${esc(lc(o.race + ' ' + o.text))}"><td style="width:76px"><button class="btn small ${p ? 'pri' : ''}" data-act="fcb" data-k="${esc(o.key)}" aria-pressed="${!!p}" title="${p ? 'Click to take it off (those levels go back to +1 hp)' : `Use it on all your ${esc(o.cls)} levels`}">${p ? '✓ Used' : 'Use'}</button></td><td style="width:110px">${esc(o.race)}</td><td>${esc(o.text)}${p ? ` <b>${fcbTally(p)}</b>` : ''}</td></tr>`; }).join('');
}
/** The Class tab part under the level table: what is in use, the race's own options, and with Gambit every race's. */
function fcbCard() {
  const picks = fcbPicks(), classes = [...new Set(favoredClasses())].filter(c => heldClasses().some(([x]) => x === c));
  const all = classes.flatMap(fcbOptions), own = all.filter(o => o.own), rest = all.filter(o => !o.own);
  const typed = Object.keys(C.fcb).some(l => +l <= C.level && C.fcb[l] === 'other') || C.fcbOther;
  let h = '';
  if (all.length) h += `<h3>Favored class bonus</h3><p class="hint">"Use" puts it on every level of the class and on your sheet. For a mix, pick level by level in the table above.</p>`;
  if (own.length) h += `<table class="bd">${fcbRows(own, picks)}</table>`;
  if (rest.length) { const used = rest.filter(o => picks.some(p => p.key === o.key));
    h += `${used.length ? `<table class="bd">${fcbRows(used, picks)}</table>` : ''}<details id="fcbAll" ${FCB_LIST.open ? 'open' : ''}><summary class="small">Every race's options (${rest.length}) <span class="pill p-house">HOUSE RULE</span> Gambit R0002: any favored class bonus "within reason"</summary>
      <input type="search" id="fcbq" placeholder="Filter by race or bonus..." aria-label="Filter favored class bonuses" style="margin:6px 0;width:260px"><table class="bd" id="fcbTable">${fcbRows(rest.filter(o => !used.includes(o)), picks)}</table></details>`; }
  if (typed) h += `<p class="small">Something else: ${inp('fcbOther', 'text', 'style="width:420px;max-width:100%" placeholder="describe the bonus; it goes on the sheet"')}</p>`;
  return h;
}
/** Lines for the sheet: hp and skill ranks, then each option with its total. */
function fcbSheet() {
  const hp = fcbCount('hp', C.level), sk = fcbCount('skill', C.level), other = fcbCount('other', C.level), picks = fcbPicks(); if (!(hp || sk || other || picks.length)) return '';
  const short = [hp && `+${hp} hp`, sk && `+${sk} skill ranks`].filter(Boolean).join(', ');
  return [short && `<span class="sk"${tipAttr(`Favored class (${favoredNames()}) bonus taken on ${hp + sk} levels.`)}>FCB: ${short}</span>`,
    ...picks.map(p => `<div class="small fcbLine"><b>Favored class bonus</b> (${esc(p.race)} ${esc(lc(p.cls))}, ${fcbTally(p)}): ${esc(p.text)}</div>`),
    other && C.fcbOther && `<div class="small fcbLine"><b>Favored class bonus</b> (taken ${other} time${other > 1 ? 's' : ''}): ${esc(C.fcbOther)}</div>`].filter(Boolean);
}
/** The same for the exports: [{ n, src, text, cls }]. */
function fcbExport() {
  const other = fcbCount('other', C.level), at = Object.keys(C.fcb).map(Number).filter(l => C.fcb[l] === 'other' && l <= C.level && favoredAt(l).length);
  const list = fcbPicks().map(p => ({ n: fcbName(p), cls: p.cls, src: `Level ${p.levels[0]} · ${p.cls} favored class bonus, ${p.race} option${p.own ? '' : C.gambit ? ' (Gambit HOUSE RULE: any race)' : ' (ASK YOUR GM)'}`, text: `${p.text}\n${cap(fcbTally(p))}.` }));
  if (other && C.fcbOther) list.push({ n: 'Favored Class Bonus', cls: favoredAt(at[0])[0], src: `Level ${at[0]} · ${favoredAt(at[0])[0]} favored class bonus (written in by the player)`, text: `${C.fcbOther}\nTaken ${other} time${other > 1 ? 's' : ''}.` });
  return list;
}
/** Picks the rules don't allow: another race's option without the Gambit rule. */
function fcbOpen(O) { if (C.gambit) return; const l = fcbPicks().filter(p => !p.own);
  if (l.length) O.push({ id: 'fcbrace', label: 'CHECK', bad: true, title: 'Favored class bonus of another race', body: l.map(p => `${esc(p.race)}: ${esc(p.text)}`).join('<br>') + ' Your race doesn\'t have this option. Pick another on the Class tab, or ask your GM.' }); }
