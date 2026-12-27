/* ---------- what every VTT export adds ----------
   Shared by the Roll20 sheets (86-roll20-*.js) and Foundry (98-foundry.js):
   - uses per day: exportUses(R) hands out the rows of resourcesOf (82-resources.js) to the class features, feats, traits and
     racial traits they belong to; what is left (domain powers and the like) becomes an entry of its own in r20Features;
   - creatureBlocks(R): the animal companion, familiar, eidolon, phantom and chosen wild shape form as text and attacks, with
     the numbers of the sheet's own cards;
   - exportDefenses(R): resistances, immunities, damage reduction, spell resistance and the bonuses that only count sometimes. */

/** "5/day", "23 rounds/day"; hero points and the like, which a new day doesn't refill, have no "/day". */
const usesText = r => resourceCount(r) + (r.day === false ? '' : '/day');
/** The first line an export writes on top of the rules text. */
const usesLine = r => `Uses: ${usesText(r)}${r.note ? ` (${r.note})` : ''}`;
/** Gives each resource row to the first entry that asks for it: take(kind, name, cls), kind 'class', 'feat', 'trait' or 'race'; left() = the rows nobody took. */
function exportUses(R) {
  const rows = resourcesOf(R), used = new Set(), PRE = { feat: 'fe:', trait: 'tr:', race: 'ra:' };
  const bare = n => lc(S(n).replace(/\s*\(.*\)$/, '')), fits = {
    class: (r, n, cls) => (!r.cls || r.cls === cls) && !/^(fe|tr|ra):/.test(r.key) && (r.f ? r.f === featKey(n) || r.f === featKey(bare(n)) : bare(r.n) === bare(n)),
    feat: (r, n) => r.key.startsWith('fe:') && bare(r.n) === bare(n), power: (r, n) => r.key.startsWith('cp:') && r.n === n };
  return {
    take(kind, n, cls) { const r = rows.find(x => !used.has(x) && (fits[kind] ? fits[kind](x, n, cls) : x.key.startsWith(PRE[kind]) && bare(x.n) === bare(n))); if (r) used.add(r); return r || null; },
    items: n => rows.filter(r => r.item && lc(r.item) === lc(n)), // the daily powers of an item on the Gear tab
    left: () => rows.filter(r => !used.has(r) && !r.item),
  };
}

/* ----- companions, familiars, eidolons, phantoms, wild shape ----- */
/** The sheet cards' own rows (html) as plain text. */
function plainRows(rows) { const el = document.createElement('div'); return rows.map(([l, h]) => { el.innerHTML = h; return `${l}: ${el.textContent.trim()}`; }); }
function creatureBlocks(R) {
  const out = [], saves = c => `Fort ${sgn(c.save.fort.total)}, Ref ${sgn(c.save.ref.total)}, Will ${sgn(c.save.will.total)}`;
  const abil = (a, v) => a.map(x => `${x} ${v(x) == null ? '—' : v(x)}`).join(', ');
  const add = (kind, name, what, src, c, hp, ac, rows, attacks, form = false) => out.push({ kind, name, form /* the character's own body, not another creature */, src, calc: c, attacks, title: `${kind}: ${name}`,
    text: [what, abil(ABIL, a => c.abil[a].total), `HP ${hp}; AC ${ac}`, `${saves(c)}; Init ${sgn(c.init.total)}; CMB ${sgn(c.cmb.total ?? c.cmb)}, CMD ${c.cmd.total ?? c.cmd}`, ...plainRows(rows)].filter(Boolean).join('\n') });
  const acText = c => `${c.ac.total} (touch ${c.touch.total ?? c.touch}, flat-footed ${c.ff.total ?? c.ff})`, one = c => c.attacks.map(a => ({ n: a.n, its: a.its || [a.atk], dmg: a.dmg, crit: a.crit || '', weapon: a.weapon, note: [a.note, a.secondary && 'secondary'].filter(Boolean).join(', ') }));
  const animal = (k, own) => { if (k && !k.none) add('Animal companion', own.name || k.P.n, `${k.P.n}${k.X.list.length ? ` (${k.X.list.map(x => x.n).join(', ')})` : ''}, ${k.size}, ${k.hd} Hit Dice`, `Class feature: companion of effective druid level ${k.eff}`, k, k.hp.faq, acText(k),
    [['Attacks', compAttackText(k)], ['Speed', esc(k.speed)], ['Feats', [...(own.feats || []), ...[...k.X.feats, ...k.G.feats].map(f => f[0])].filter(Boolean).map(esc).join(', ')], ['Special', esc([k.sa, k.sq, ...k.special].filter(Boolean).join('; '))], ['Skills', esc(own.skills || '')], ['Tricks', `${own.tricks ? esc(own.tricks) + '; ' : ''}${k.tricks} bonus tricks`], ...k.archLines.map(([, , t]) => ['Archetype', esc(t)]), ...k.G.lines.map(([src, , t]) => [esc(src), esc(t)])].filter(r => S(r[1]).trim()), one(k)); };
  animal(R.comp, C.comp); for (const x of R.pack || []) animal(x.c, x.p);
  for (const [cls, c] of Object.entries(R.pets || {})) if (!c.none) add(cap(c.pet), petName(cls, c), `${petKind(c)}, ${c.size}, ${c.hd} Hit Dice`, `${cls} class feature`, c, c.hp.total, plainRows([['', petAcText(c)]])[0].slice(2), petRows(c), one(c));
  const f = R.familiar; if (f && !f.none) add('Familiar', f.name || f.rec.n, `${f.rec.n}, ${f.size} ${f.type}`, `${f.sources.map(s => `${s.cls}: ${lc(s.why) === 'familiar' ? 'familiar' : s.why}`).join('; ')}`, f, f.hp.total, `${f.ac.total} (touch ${f.ac.touch}, flat-footed ${f.ac.ff})`, [['Gives you', famGivesYou(f)], ...famRows(f)], one(f));
  const w = wildChoice(R); if (w) { const X = inForm(w.form);
    add((w.w.rule || {}).skin ? 'Skinshaping' : 'Wild shape', w.form.n, `${w.form.size}, ${formUses(w.w, R)}. The numbers are the whole character in this form.`, `${w.w.cls || 'Class'} feature: ${(w.w.rule || {}).skin ? 'skinshaping' : 'wild shape'}${w.chosen ? '' : ' (best form for you; choose another on the Class tab)'}`, X, formHp(X), acText(X), formRows(w.form, X),
      X.attacks.filter(a => a.its[0] !== 'auto').map(a => ({ n: a.label, its: a.its, dmg: a.dmg, crit: a.crit, note: [a.a.natural === 'secondary' && 'secondary', a.a.note].filter(Boolean).join(', ') })), true); }
  return out;
}

/* ----- defenses and situational bonuses ----- */
/** The bonuses besides saves that count only sometimes, as an entry's text with its Source line; each names what gives it. */
const sometimesText = DF => srcLine('Named behind each bonus', DF.other.map(c => `${c.txt} (${c.src})`).join('\n'));
function exportDefenses(R) {
  const list = defenseList(R.E), of = re => list.filter(d => re.test(d.t)), what = d => d.t.split(':')[1] || '', cond = condEffects(R.E); // 34-granted-powers.js, 20-effects.js
  return { list, dr: of(/^dr$/).map(d => `${d.v}/${d.vs || '—'}`), sr: (of(/^sr$/)[0] || {}).v || 0, resist: of(/^resist/).map(d => `${what(d)} ${d.v}`.trim()), immune: of(/^immune/).map(what), miss: of(/^miss/).map(d => d.txt),
    saves: cond.filter(c => /\d (saves|Fortitude|Reflex|Will)\b/.test(c.txt)), other: cond.filter(c => !/\d (saves|Fortitude|Reflex|Will)\b/.test(c.txt)) };
}

/** Whether an attack row is made at range, and its range increment in feet (0 without one). A thrown dagger's row is a melee attack with a range. */
const attackRange = x => ({ ranged: x.w ? isRangedWeapon(x.w) : !!(x.a && x.a.ranged), ft: x.w ? +(/(\d+)\s*ft/.exec(S(x.w.rng)) || [, 0])[1] : +((x.a || {}).ranged) || 0 });
