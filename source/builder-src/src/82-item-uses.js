/* ---------- magic items with uses per day ----------
   itemUses(R): one row for every power a worn or carried item has only so often a day (Boots of Speed: 10 rounds; Cape of the
   Mountebank: once), in the form of resourcesOf (82-resources.js), which lists them with everything else. The count is read
   from the item's rules text (81-uses-text.js), sentence by sentence, so an item with two powers gets two rows; the special
   abilities of a weapon, armor or shield are looked up too ("+1 calming breastplate").
     { key: 'it:' + item (and power), n, v, unit, item (its name on the Gear tab), src: 'Gear', text, note, holds, spell (what is put into it, and that spell) }
   Wands, staves, scrolls and potions work with charges or are used up, so they are left out. A staff that also has a power
   "once per day" is listed for that power. */
const ITEM_NOT_DAILY = /^(poisons|drugs|special-materials|vehicles|potions|gear-(?!technology)|weapons-(?:ammo|special|simple|martial|exotic)$|armor-(?:light|medium|heavy|shield)$)/; // without magic: "per day" in their texts is about wear, food or practice
const usedUpItem = n => /^(wand|scroll|potion|oil|elixir)s? of /i.test(n);
/** Counts that only item texts write: "three charges per day", "up to three spells per day", "any character wearing these may teleport three times per day". */
function itemOnlyUse(s) {
  let m = /\b(\w+) (?:charges|spells)(?: (?:per|each|a) day\b| daily\b)/i.exec(s); if (m && useNum(m[1]) && !/\b(?:regain|recharg|consum|restor|requir)/i.test(s)) return { v: useNum(m[1]), unit: 'times' };
  m = new RegExp(`\\b${USE_COUNT} ${USE_DAY}\\b`, 'i').exec(s); return m && !/\b(?:creatures?|targets?|opponents?|foes?|enem(?:y|ies)|victims?|person|individual|characters?|allies|ally)\b[^.;]{0,80}\b(?:only|more than|affected|targeted|benefit)\b|\b(?:no|not|never|cannot|must|needs?|requires?|less|rather) |\bcan['’]t\b|(?:damage|save|saves|checks?) (?:once|twice)/i.test(s) ? { v: useNum(m[1].split(' ')[0]), unit: 'times' } : null;
}
const NOT_A_POWER = /\bdoes not allow\b|^\W*(?:different \w+ exist|there are)\b|\b(?:sleep|rest)s?\b[^.]{0,40}\bhours?\b|\bhours? of (?:sleep|rest)\b/i;
// what stands in front of the power itself, taken off piece by piece
const POWER_LEAD = [/^[^a-z]+/i, /^\d*\w* ?level:/i, /^(?:in addition|additionally|furthermore|alternatively|likewise|lastly|secondly|also|finally|on command|benefit|resonance)\b[\s,:]*/i, /^(?:up to |a total of )?(?:once|twice|\w+ times?) (?:per|a|each|every) day\b[\s,—-]*/i, /^\d*\/?day\b[\s,—-]*/i,
  /^(?:as|with) an? (?:[\w-]+ )?(?:action|command word)\b(?: or [\w -]+? action\b)?[\s,]*/i, /^for (?:a total of |up to )*\w+ (?:rounds?|minutes?|hours?) (?:per|each|a) day\b[\s,]*/i, /^(?:when|if|while|whenever) [^,]{3,90},\s*/i,
  /^(?:the |its |an? |this |these |any )?(?:wearer|bearer|wielder|user|owner|possessor|holder|character|creature|she|he|it)(?: (?:of|wearing|wielding|carrying|holding) [^,]{3,40}?)? (?:can|may)\b(?: also| then)?[\s,]*/i, /^(?:use|cast|activate) (?:the |it to |this \w+ to )?/i];
/** What a power is called when its item has several: the spell it copies, else its first words. */
function dailyPowerName(s) {
  const t = s.replace(/\*/g, ''), spell = /\b(?:use|uses|using|cast|casts|as(?: per| though using| if using| with)?|with)(?: the)? ([a-z][a-z' ,/-]{2,60})/ig;
  for (const m of t.matchAll(spell)) { const w = m[1].split(' '); for (let n = Math.min(5, w.length); n; n--) { const k = lc(w.slice(0, n).join(' ').replace(/,$/, '')); if (SPELL.get(k)) return k; } }
  let rest = t.trim(); for (let was = ''; was !== rest;) { was = rest; for (const re of POWER_LEAD) rest = rest.replace(re, ''); }
  return rest.split(/[,.;:(]/)[0].split(' ').slice(0, 6).join(' ').replace(/(?: (?:an?|the|of|as|to|by|in|on|at|for|and|or|with|that|which|if|its|his|her|each|up|within|can|any))+$/i, '').trim();
}
const DAILY_LINES = new WeakMap(); // item record -> its sentences that speak of a day
function dailyLines(rec) {
  const text = rec.text; // read every time, so that it is kept for the next start (noting in 00-blocks.js)
  if (!DAILY_LINES.has(rec)) DAILY_LINES.set(rec, useClean(text).split(/(?<=[.;])\s+|\s+\*\s+|\s+\|\s+/).filter(s => /\bday\b|\/day|daily/i.test(s)));
  return DAILY_LINES.get(rec);
}
/** The daily powers of one record: [{ v, unit, power, text }]. */
function dailyPowers(rec, R) {
  const out = [];
  for (const s of dailyLines(rec)) {
    const from = /^\W*(\d+)\w\w Level:/i.exec(s); if (from && +from[1] > C.level) continue; // an item that grows with its owner
    if (NOT_A_POWER.test(s)) continue;
    const u = usesIn(s, { n: C.level, L: C.level, M: R.mod, at: 1 }) || itemOnlyUse(s); if (!u) continue;
    const again = /^\W*(?:this|these|the|each of these|all) (?:abilit|effect|power)/i.test(s) && out.find(x => x.v === u.v && x.unit === u.unit); if (again) continue; // says the count of the power before once more
    out.push({ v: u.v, unit: u.unit, power: dailyPowerName(s), text: s.replace(/\*/g, '').trim() });
  }
  return out;
}
function itemUses(R) {
  const rows = new Map();
  for (const g of C.gear) { const name = S(g.item).trim(); if (!name || g.forComp || usedUpItem(name) || looseSigils(g)) continue;
    const rec = (namedPlus(name) || {}).it || itemRecord(name), arms = g.made ? recipeArms(g.made) : readArms(name), parts = [...new Set([rec, ...(arms ? arms.abil.map(a => a.base || a) : [])])].filter(r => r && !ITEM_NOT_DAILY.test(S(r.g)));
    const list = parts.flatMap(r => dailyPowers(r, R)), names = new Set();
    for (const p of list) { let power = list.length > 1 ? p.power || 'power' : ''; for (let k = 2; names.has(power); k++) power = `${p.power} ${k}`; names.add(power);
      const key = `it:${lc(name)}${power && '|' + power}`, had = rows.get(key); if (had) { had.v += p.v; had.note = [...new Set([had.note, holdsNote(g)])].filter(Boolean).join('; '); had.holds = [...new Set([had.holds, holdsWhat(g)])].filter(Boolean).join(' / '); continue; } // two of the same item
      rows.set(key, { key, n: name + (power && `: ${power}`), v: p.v, unit: p.unit, item: name, src: 'Gear', text: p.text, note: [g.off && 'not worn now', beltOut(g) && 'not in the belt tool slot', holdsNote(g)].filter(Boolean).join('; '), holds: holdsWhat(g), spell: holdsSpell(g) /* 56-homebrew-gear.js */ }); } }
  return [...rows.values()];
}
