/* ---------- the animals: reading their rules text ----------
   parseComp(record) turns "Starting Statistics: ... 4th-Level Advancement: ..." into
     { n, start, adv, advLevel, text, u, src }, with start and adv = { size, speed, nat, attack, abil, sa, sq, feats, cmd }
   A field ends at a semicolon outside brackets: "poison (frequency 1 round [4]; effect 1 Str damage)" is one thing.
   What the advancement says is added to the start and takes the place of what has the same name:
     animalSpecials(P, 'sa' | 'sq', advd), animalSpeed(P, advd), animalFeats(P, advd), animalTrip(P). */
const COMP = byName(D.companions);
const COMP_FIELD = String.raw`((?:\((?:[^()]|\([^()]*\))*\)|[^;])+)`; // brackets, or anything but a semicolon
function parseComp(rec) {
  if (!rec) return null;
  const t = rec.text.replace(/\s+/g, ' ').replace(/(\([^()]*)\((?=[;.])/g, '$1)').replace(/\*(effect)\*/g, '$1 '), body = (/Starting Statistics: (.*?)(?=Source|$)/.exec(t) || ['', ''])[1], cut = /\b(\d+)\w\w-Level Advancement: /.exec(body);
  const fields = s => {
    const g = label => { const m = new RegExp(`${label} ${COMP_FIELD}`).exec(s); return m ? m[1].replace(/\s*(?:\*\s*This\b.*|Mastery \(.*)$/, '').replace(/[\s.]+$/, '').replace(/ ft$/, ' ft.') : null; }, abil = {};
    // "Attack Str +2" in one animal's advancement means its ability scores
    for (const m of (g('(?:Ability Scores|Attack(?= Str))') || '').matchAll(/(Str|Dex|Con|Int|Wis|Cha),? ?([+\-–]?\d+|—)/gi)) abil[m[1][0].toUpperCase() + m[1].slice(1).toLowerCase()] = m[2] === '—' ? null : +m[2].replace('–', '-');
    return { size: (/Size (\w+)/.exec(s) || [])[1] || null, speed: g('Speed'), nat: +(/AC \+(\d+) natural armor/.exec(s) || [0, 0])[1], attack: g('(?<!Special )Attacks?(?! Str)'), abil,
      sa: g('Special Attacks'), sq: g('Special Qualities'), feats: (g(String.raw`Bonus Feat\(s\)`) || '').split(/, /).filter(Boolean), cmd: (/CMD ([^;]*?trip(?:ped)?)/.exec(s) || ['', ''])[1] };
  };
  return { n: rec.n, start: fields(cut ? body.slice(0, cut.index) : body), adv: cut ? fields(body.slice(cut.index + cut[0].length)) : null, advLevel: cut ? +cut[1] : null, text: rec.text, u: rec.u, src: rec.src };
}
/** "grab, rake (1d4, two claws)" -> its parts; a comma inside brackets doesn't count. */
const listParts = s => String(s || '').match(/(?:\([^)]*\)|[^,(])+/g)?.map(x => x.trim()).filter(Boolean) || [];
/** What makes two parts the same thing: "rake (1d4)" and "rake (1d6)", "blindsense 30 ft." and "blindsense 60 ft.". Blindsight replaces blindsense. */
const partKey = s => lc(s).replace(/\s*(?:\(|\+?\d).*$/, '').replace(/^aquatic (?=blind)/, '').replace('blindsight', 'blindsense').replace('poision', 'poison');
function animalSpecials(P, field, advd) {
  const more = advd && P.adv ? listParts(P.adv[field]).filter(x => !/^speed increase|\(Bonus Feat\)/i.test(x)) : [], other = advd && P.adv ? listParts(P.adv[field === 'sa' ? 'sq' : 'sa']) : [], keys = new Set([...more, ...other].map(partKey));
  return [...listParts(P.start[field]).filter(x => !keys.has(partKey(x))), ...more].join(', ');
}
/** All its ways to move: the first is the one on land ("swim 60 ft." has none). The advancement may write a faster walk among the special qualities. */
function animalSpeed(P, advd) {
  const read = s => new Map(listParts(String(s || '').replace(/ (?=(?:climb|swim|fly|burrow) \d)/gi, ', ')).map(x => [(/^[a-z]+/i.exec(x) || ['land'])[0].toLowerCase(), x[0].toLowerCase() + x.slice(1).replace(/(\d)(?: ft)?$/, '$1 ft.')])), out = read(P.start.speed);
  if (advd && P.adv) for (const s of [P.adv.speed, (/speed increase \(([^)]*)\)/i.exec(P.adv.sq || '') || [])[1]]) for (const [k, v] of read(s)) out.set(k, v);
  return [...out].sort((a, b) => (b[0] === 'land') - (a[0] === 'land')).map(x => x[1]).join(', ');
}
/** Bonus feats of the animal itself. */
const animalFeats = (P, advd) => [...P.start.feats, ...(advd && P.adv ? [...P.adv.feats, ...listParts(P.adv.sq).filter(x => /\(Bonus Feat\)/.test(x)).map(x => x.replace(/ \(Bonus Feat\)/, ''))] : [])];
/** What it has on its CMD against being tripped, in words. */
const animalTrip = P => P.start.cmd ? /can't/.test(P.start.cmd) ? "can't be tripped" : P.start.cmd.replace(/ vs\.? trip$/, ' against trip') : '';
/** The animals as options, the best rated first in every group (36-archetype-bonds.js). */
function companionOptions() {
  const stars = n => (rating('companion', n) || {}).rating || 0, one = r => `<option value="${esc(r.n)}"${r.n === C.comp.kind ? ' selected' : ''}>${stars(r.n) ? `★${stars(r.n)} ` : ''}${esc(r.n)}</option>`;
  return companionGroups().map(([name, list]) => { const h = list.slice().sort((a, b) => stars(b.n) - stars(a.n) || a.n.localeCompare(b.n)).map(one).join(''); return name ? `<optgroup label="${esc(name)}">${h}</optgroup>` : h; }).join('');
}
