/* ---------- What a weapon, armor or shield does (rule panel) ----------
   The rules data describes "Pistol" and "Reliable" apart; a "+1 reliable pistol" is put together from them here:
   readArms() reads the name (typed, from a kit, from a guide or from the item maker) into the maker's recipe form, and
   armsHtml() writes one description: its numbers with the bonus worked in, what the plus does, every special ability's
   rule text, the special material and the base item's own text. itemHtml() is what a click on any item link shows. */

const ARMS_SIZE = /^(fine|diminutive|tiny|small|medium|large|huge|gargantuan|colossal)$/;
const ARMS_MATERIAL = { silver: 'Alchemical silver', silvered: 'Alchemical silver', 'cold-iron': 'Cold iron' }; // other spellings
/** An ability's name the ways people write it: "Lucky, Greater" and "Reliable (greater)" also as "greater reliable". */
function abilitySpellings(n) {
  const l = lc(n), m = /^(.+?)(?:, (\w+)| \(([^()]+)\))$/.exec(l); return m ? [`${m[2] || m[3]} ${m[1]}`, l] : [l];
}
const ARMS_WORDS = {}; // per mode: [[spelling, ability]], longest first
const armsWords = m => ARMS_WORDS[m] || (ARMS_WORDS[m] = abilitiesOf(m).flatMap(it => abilitySpellings(it.n).map(w => [w, it])).sort((a, b) => b[0].length - a[0].length));
/** The base item a name ends in: { e, mode, before: the words in front of it }. The longest match wins, so "composite longbow" beats "longbow". */
function armsBase(name) {
  const words = name.split(/\s+/), plain = w => EQUIP.get(w) || EQUIP.get(w.replace(/s$/, '')); // "+1 arrows": also in the singular
  for (let i = 0; i < words.length; i++) {
    const end = words.slice(i).join(' '), suit = armorRec(end), e = suit || plain(end) || plain(end + 's (20)') || plain(end + ' (20)');
    const mode = suit ? (suit.g === 'armor-shield' ? 'shield' : 'armor') : /^weapons-(?!mod)/.test((e || {}).g || '') ? 'weapon' : '';
    if (mode) return { e, mode, before: words.slice(0, i).join(' ') };
  }
  return null;
}
/** "+1 reliable pistol" -> { mode, e, enh, mw, mat, abil: [records], size, left: words not understood, named: the item whose sigil is on it }, or null when it is no weapon or armor. */
function readArms(name) {
  let s = lc(bareArms(name)).replace(/’/g, "'").replace(/\s*×\s*\d+$/, '').trim(), size = '';
  const sizeOf = /\((fine|diminutive|tiny|small|medium|large|huge|gargantuan|colossal)\)$/.exec(s); if (sizeOf) size = sizeOf[1];
  let enh = 0; s = s.replace(/^\+(\d+)(?:\/\+\d+)?\s+/, (x, n) => { enh = +n; return ''; });
  if (!enh) s = s.replace(/\s\+(\d)$/, (x, n) => { enh = +n; return ''; }); // "Longsword +1"
  const B = armsBase(s) || armsBase(s.replace(/(?:\s*\([^()]*\))+$/, '').replace(/,\s*(masterwork|mwk)$/, (x, w) => { s = w; return ''; }));
  if (!B) return null;
  const out = { mode: B.mode, e: B.e, enh, mw: enh > 0 || s === 'masterwork' || s === 'mwk', mat: '', abil: [], size, left: '', named: namedOn(name) };
  let rest = ` ${B.before} `;
  const take = (w, f) => { const at = rest.indexOf(` ${w} `); if (at < 0) return false; rest = rest.slice(0, at) + ' ' + rest.slice(at + w.length + 1); f(); return true; };
  for (const [w, it] of armsWords(B.mode)) take(w, () => { if (!out.abil.some(a => a.it === it)) out.abil.push({ it, at: s.indexOf(w) }); });
  out.abil = out.abil.sort((a, b) => a.at - b.at).map(a => a.it); // in the order of the name
  for (const w of ['masterwork', 'mwk']) take(w, () => { out.mw = true; });
  for (const [w, mat] of [...Object.keys(MATERIALS).map(k => [lc(k), k]), ...Object.entries(ARMS_MATERIAL)]) if (!out.mat) take(w, () => { out.mat = mat; });
  out.left = rest.trim().split(/\s+/).filter(w => { if (ARMS_SIZE.test(w)) { out.size = w; return false; } return w && !/^(and|of|the|,)$/.test(w); }).join(' ');
  return out;
}
/** The recipe of a gear row made in the item maker, in readArms' form. */
function recipeArms(x) {
  const e = isArmsMode(x.mode) && EQUIP.get(lc(x.base || '')); if (!e) return null;
  return { mode: x.mode, e, enh: +x.enh || 0, mw: !!x.mw || +x.enh > 0, mat: x.mat === 'other' ? '' : x.mat || '', abil: (x.abil || []).map(n => qItem(n, x.mode)).filter(Boolean), size: '', left: x.mat === 'other' ? x.matName || '' : '' };
}
const isSpecialArms = A => !!A && !!(A.enh || A.mw || A.mat || A.abil.length);
/** Its price by the magic item rules, or null when a part of the name wasn't understood. */
function armsPrice(A) {
  if (A.left || A.size && !/^(small|medium)$/.test(A.size) || !mkGroupOk(A.mode, A.e.g)) return null;
  const Q = sigilQuote({ mode: A.mode, base: A.e.n, enh: A.enh, mw: A.mw, mat: A.mat, abil: A.abil.map(it => it.n), named: A.named && A.named.n }); return Q.problems.length ? null : Q.total;
}

/* ---- the description ---- */
// The rule text without the lines the panel already shows as numbers (Source, Cost, Damage...) or that only matter to a crafter.
const armsProse = t => String(t || '').split('\nSource URLs')[0].split(/\n\n+/).filter(b => !/^(\d+$|Source\b|Aura\b|Slot\b|Price\b|Cost\b|Requirements\b|Construction\b|Category Special)/.test(b.trim())).join('\n\n').trim();
/** What "+N" (or masterwork) means. Core Rulebook p.462, 468 and 562 (damage reduction). */
function plusText(A) {
  const n = A.enh, w = A.mode === 'weapon';
  if (!n) return w ? '+1 on attack rolls, not on damage.' : 'The armor check penalty is 1 less.';
  if (!w) return `Adds ${n} to the ${A.mode} bonus to AC. The armor check penalty is 1 less, because magic ${A.mode === 'shield' ? 'shields are' : 'armor is'} always masterwork.`;
  const dr = ['magic', n >= 3 && 'cold iron', n >= 3 && 'silver', n >= 4 && 'adamantine', n >= 5 && 'alignment'].filter(Boolean);
  return `+${n} on attack and damage rolls. It counts as a magic weapon${dr.length > 1 ? `, and gets past damage reduction that needs ${dr.slice(1).join(', ').replace(/, ([^,]*)$/, ' or $1')}` : ' against damage reduction'}.`;
}
/** Its numbers as [label, value] rows, with the bonus and the material worked in. */
function armsNumbers(A, name) {
  const e = changedWeapon(A.e, A.named), has = v => v != null && !/^[—-]?$/.test(String(v).trim()), rows = [], add = (l, v) => { if (has(v)) rows.push([l, v]); };
  if (A.mode === 'weapon') {
    const dbl = /\d\/\d*d?\d/.test(e.dmg || '') || /double/i.test(e.spec || ''), n = dbl ? 0 : A.enh;
    add('Attack bonus', A.enh ? `+${A.enh}` : A.mw ? '+1' : '');
    add('Damage', String(e.dmg || '').replace(/(\d+d\d+|\b\d+)(?=\s*\()/g, x => n ? `${x}+${n}` : x).replace(/\((small|medium)\)/g, (x, s) => `(${cap(s)})`));
    add('Critical', e.crit); add('Range', e.rng); add('Damage type', e.type); add('Special', e.spec);
    const gun = /^Misfire ([^;\n]+)(?:; Capacity ([^\n]+))?/m.exec(e.text || ''); if (gun) { add('Misfire', gun[1]); add('Capacity', gun[2]); }
    add('Kind', [e.prof, lc(e.cat || '')].filter(Boolean).join(', '));
    if (dbl && A.enh) add('Double weapon', 'each end is enchanted and paid for separately');
  } else {
    const fx = (A.named ? gearEffectGuess : armorEffect)([A.enh ? '+' + A.enh : A.mw ? 'masterwork' : '', lc(A.mat), e.n, A.named && `(${namedLabel(A.named)} sigil)`].filter(Boolean).join(' ')), num = re => (re.exec(fx) || [])[1];
    add(A.mode === 'shield' ? 'Shield bonus' : 'Armor bonus', num(/^AC \w+ (\+\d+)/)); const dex = num(/maxdex =(\d+)/); add('Maximum Dex bonus', dex && '+' + dex);
    add('Armor check penalty', num(/acp =(-\d+)/) || '0'); add('Arcane spell failure', (num(/asf =(\d+)/) || 0) + '%');
    if (A.mode === 'armor') add('Kind', ((A.named && armorTypeOf({ item: name })) || armorWeight(e)) + ' armor');
  }
  const wt = itemWeight(e, `${name} ${A.mat}`); add('Weight', wt ? lb(wt) : '');
  const cl = Math.max(A.enh * 3, ...A.abil.map(it => parseInt(it.cl) || 0)); if (cl) add('Caster level', cl);
  const price = armsPrice(A); add('Price', price ? gp(price) : '');
  return rows;
}
/** The ability another one is built on, when its text leans on it: "nearly identical to a lucky firearm", "functions as a flaming weapon that also...". */
function abilityUnder(it, mode) {
  const t = lc(armsProse(it.text)), own = lc((it.base || it).n), stem = /^(.+?)(?:, \w+| \(\w+\))$/.exec(own);
  const m = /\b(?:identical to|functions? (?:as|like)|as|like) (?:an? |the )?([a-z' -]+?) (?:weapon|armor|shield|firearm|special|ability)/.exec(t);
  return [stem && m && stem[1], m && m[1]].filter(n => n && n !== own).map(n => abilitiesOf(mode).find(x => lc(x.n) === n)).find(Boolean) || null;
}
function armsHtml(name, A) {
  const aonLink = rec => url(rec) ? ` <a class="small" href="${esc(url(rec))}" target="_blank" rel="noopener">Archives of Nethys ↗</a>` : '';
  const part = (title, note, body, rec) => `<div class="itempart"><b>${esc(title)}</b>${note ? ` <span class="small mut">${esc(note)}</span>` : ''}${body}${rec ? aonLink(rec) : ''}</div>`;
  const mat = A.mat && MATERIALS[A.mat], e = A.e, own = armsProse(e.text);
  return `<h3>${esc(cap(name))} ${tagPills(e)}</h3><table class="small itemnums">${armsNumbers(A, name).map(([l, v]) => `<tr><td class="mut">${esc(l)}</td><td>${esc(v)}</td></tr>`).join('')}</table>`
    + (A.size && !/^(small|medium)$/.test(A.size) ? `<p class="hint">Made for a ${esc(cap(A.size))} creature. The numbers above are those of the normal sizes.</p>` : '')
    + (A.named ? part(`${A.named.n}, as a sigil`, 'its own text; the numbers above are worked in', namedLines(name).length ? `<pre>${esc(namedLines(name).map(s => s.slice(A.named.n.length + 2)).join('\n'))}</pre>` : '', null) + ruleHtml(A.named) : '')
    + (A.enh || A.mw && !A.mat ? part(A.enh ? `+${A.enh} enhancement bonus` : 'Masterwork', '', `<pre>${esc(plusText(A))}</pre>`) : '')
    + A.abil.map(it => { const under = abilityUnder(it, A.mode); return part(it.n, priceLabel(it), tagPills(it.base || it) + ruleText(armsProse(it.text)), it.base || it)
      + (under && !A.abil.includes(under) ? part(under.n, `what ${it.n} builds on`, ruleText(armsProse(under.text)), under) : ''); }).join('')
    + (mat ? part(A.mat, 'special material', `<pre>${esc(mat.note)}</pre>`, EQUIP.get(lc(A.mat))) : '')
    + (A.left ? `<p class="small warn">Not in the reference files: ${esc(A.left)}.</p>` : '')
    + part(e.n, 'the base item', own ? ruleText(own) : '', e);
}
/** "+2 elven chain": armor or a weapon with a name of its own and another plus. */
function namedPlus(name) { const m = /^\+(\d+)\s+(.+)$/.exec(String(name || '').trim()), it = m && ITEM.get(lc(m[2])); return it && /^(weapons|armor-and)-/.test(it.g || '') && !/^\+\d/.test(it.price || '') ? { it, plus: +m[1] } : null; }
/** The record of any item name for its text only: findItem, else without a remark at the end, "Belt of physical might +2 (Dex, Con)" or
    "(read)", and rods as guides write them, "lesser rod of extend metamagic". The numbers keep using findItem, which is stricter. */
function itemRecord(name) {
  const sigil = namedSigil(name); if (sigil) return sigil; // 56-sigils-named.js
  const rec = findItem(name); if (rec || !name) return rec;
  const bare = String(name).replace(/\s*×\s*\d+$/, '').replace(/(\s*\([^()]*\))+$/, ''), rod = /^(?:(lesser|greater) )?rod of (\w+) metamagic$/i.exec(bare);
  return rod ? findItem(`Rod of Metamagic, ${cap(lc(rod[2]))} (${lc(rod[1] || 'normal')})`) : bare !== name ? findItem(bare) : null;
}
/** The spell in "Wand of cure light wounds (50 charges)" or "Potions of fly (CL 5) ×4". */
function storedSpell(name) {
  const m = /^(?:potion|oil|scroll|wand)s? of (.+)$/i.exec(String(name || '').replace(/\s*×\s*\d+/, '').replace(/(\s*[([][^()[\]]*[)\]])+$/, '').trim()); return (m && spellNamed(m[1])) || null;
}
/** Can the panel say something about this name? */
const itemKnown = name => !!(itemRecord(name) || readArms(name) || storedSpell(name));
/** The panel for an item link. mode (weapon | armor | shield) marks a special ability; names may carry a plus, abilities and a material. */
function itemHtml(name, mode) {
  if (mode) { const it = qItem(name, mode); return ruleHtml(it && (it.base || it)); }
  const row = C.gear.find(g => g.item === name && g.made), made = row && recipeArms(row.made); if (made) return armsHtml(name, made);
  const own = ITEM.get(lc(name)); if (own) return ruleHtml(findItem(name)); // an item with a name of its own
  const N = namedPlus(name); if (N) return ruleHtml(N.it) + `<p class="hint">Yours has a +${N.plus} enhancement bonus. The text above gives the usual one.</p>`;
  const A = readArms(name), rec = itemRecord(name); if (A && A.named) return armsHtml(name, A);
  if (isSpecialArms(A) && !(rec && ITEM.get(lc(rec.n)) === rec)) return armsHtml(name, A);
  const sp = !rec && !A && storedSpell(name); if (sp) return `<h3>${esc(cap(name))}</h3><p class="hint">Holds this spell:</p>` + ruleHtml(sp, 'spell');
  return ruleHtml(rec || (A && A.e));
}
