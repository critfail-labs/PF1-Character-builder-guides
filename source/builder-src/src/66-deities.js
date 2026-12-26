/* ---------- deities ----------
   D.deities (deities.py) holds the deities, demigods and other patrons of the official books without their names, the core
   deities first within an alignment: each entry is described by its alignment, domains and favored weapon ("LN god: Earth, Law, Nobility, Protection, Travel (light crossbow)"), and that text is what
   C.deity stores. Every deity field suggests them and says what the one chosen grants; anything else can still be typed.
   A name isn't in the page, but its fingerprint is (key; godKey, 19-renamed.js): a name in an older character, typed by hand, or asked for by a
   feat or trait is still recognised (deityRec, worshipsNamed). as: what rules texts call the god (unnamed.py). For a name without an entry nothing is checked.
   Deities that read the same are one entry. more: subdomains that need the Acolyte of Apocrypha trait; text: the obedience
   and its boons (66-obedience.js).
   The favored weapon counts as a proficiency where the class gives it (profHeld, 13-proficiency.js). */
const GODS = once(() => { const m = new Map(); for (const d of D.deities) { m.set(lc(d.n), d); for (const k of d.key) m.set(k, d); } return m; });
/** The entry for a description or a name; null for one the builder doesn't know. */
const deityRec = (n = C.deity) => n ? GODS.get().get(lc(String(n).trim())) || GODS.get().get(godKey(String(n).replace(/^\s*the (?=Hidden )/i, ''))) || null : null;
/** Does the character worship the deity a rule names? null when the deity chosen isn't one the builder knows by that name. */
const worshipsNamed = name => { const mine = deityRec(); return mine ? mine === deityRec(name) : null; };
/** The same for the text of a religion trait, which may list several: "A, B, C", "[Halfling] A". */
const worshipsOneOf = text => lc(text).includes(lc(C.deity)) || String(text).replace(/\[[^\]]*\]/g, '').split(/,|\u2014| or /).some(n => n.trim() && worshipsNamed(n));
const ALIGN_STEP = a => { const x = String(a || '').toUpperCase(); return x === 'N' ? 'NN' : x; };
/** How many steps apart two alignments are; 0 when one isn't known. */
const alignSteps = (a, b) => { const [x, y] = [a, b].map(ALIGN_STEP), ok = /^[LNC][GNE]$/; return ok.test(x) && ok.test(y) ? ['LNC', 'GNE'].reduce((t, axis, i) => t + Math.abs(axis.indexOf(x[i]) - axis.indexOf(y[i])), 0) : 0; };
/** The deity that suits these domains (all of them granted, subdomains too) and this alignment (at most one step away):
    one that favors `weapon` first, then the closest alignment, then a good or neutral one. '' when there is none.
    Without an alignment any will do. */
function godFor(domains, align, weapon) {
  const want = (domains || []).filter(Boolean).map(x => lc(bareDomain(x))), rank = d => alignSteps(align, d.align) * 2 + (d.align.endsWith('E') ? 1 : 0) - (weapon && lc(d.weapon) === lc(weapon) ? 100 : 0);
  const fits = D.deities.filter(d => alignSteps(align, d.align) <= 1 && want.every(w => [...d.dom, ...d.sub].some(x => lc(x) === w)));
  return fits.length ? fits.reduce((a, b) => rank(b) < rank(a) ? b : a).n : '';
}
const deityList = () => datalist('deityList', 'all', () => D.deities.map(d => `<option value="${esc(d.n)}" label="${esc((d.as || []).slice(0, 1).join())}"></option>`).join(''));
const deityInput = () => inp('deity', 'text', 'list="deityList" style="width:min(420px,100%)" placeholder="Search alignment, domain or weapon…"') + deityList();
/** "LN god. Domains: ... Favored weapon: ..." for the deity chosen ('' for one the builder doesn't know). */
function deityText(d = deityRec()) {
  if (!d) return '';
  const sub = [...d.sub, ...(d.more && acolyteOfApocrypha() ? d.more : [])];
  return `${d.align} god${d.as && d.as.length === 1 ? `, called the ${esc(d.as[0])} in rules texts` : ''}. <b>Domains</b> ${esc(d.dom.join(', '))}${sub.length ? `; <b>subdomains</b> ${esc(sub.join(', '))}` : ''}.${d.weapon ? ` <b>Favored weapon</b> ${esc(d.weapon)}.` : ''}`;
}
const deityNote = () => deityRec() ? `<p class="small">${deityText()}</p>` : '';
const acolyteOfApocrypha = () => (C.traits || []).some(t => lc(t.n) === 'acolyte of apocrypha');
const bareDomain = n => String(n || '').replace(/ (Domain|Subdomain|Blessing|\(possession variant\))$/, '');
/** Whether the deity grants a domain, subdomain or blessing (true for a deity the builder doesn't know). */
const deityGrants = (n, d = deityRec()) => !d || [...d.dom, ...d.sub, ...(d.more || [])].some(x => lc(x) === lc(bareDomain(n)));
const favoredWeaponKey = () => { const d = deityRec(); return d && d.weapon ? weaponKey(d.weapon.split(' or ').pop()) : ''; };
/** Checks for the classes that must follow a deity: alignment within one step, and picks the deity grants. */
const DEITY_CLASSES = ['Cleric', 'Inquisitor', 'Warpriest'];
function deityOpen(cls, picks, O) {
  const d = deityRec(); if (!d || !DEITY_CLASSES.includes(cls)) return;
  if (alignSteps(C.alignment, d.align) > 1)
    O.push({ id: 'deityalign:' + cls, label: 'CHECK', bad: true, title: `${cls}: alignment too far from the deity's`, body: `Your deity is ${d.align} and you are ${esc(C.alignment)}. ${/^[AEIOU]/.test(cls) ? 'An' : 'A'} ${lc(cls)}'s alignment must be within one step of the deity's.` });
  if (hasArch('Separatist')) return; // may take one domain the deity doesn't grant
  for (const p of picks.filter(p => p && !deityGrants(p))) O.push({ id: `deitydom:${cls}:${p}`, label: 'CHECK', bad: true, title: `Your deity doesn't grant ${bareDomain(p)}`, body: `Your ${d.align} god grants ${esc(d.dom.join(', '))}, and the subdomains ${esc(d.sub.join(', ') || 'none')}.` });
  if (d.more && !acolyteOfApocrypha()) for (const p of picks.filter(p => p && [d.more, d.sub].map(l => l.some(x => lc(x) === lc(bareDomain(p)))).join() === 'true,false'))
    O.push({ id: `deitymore:${cls}:${p}`, label: 'CHECK', title: `${bareDomain(p)} needs a trait`, body: 'Your deity grants this subdomain only to a character with the Acolyte of Apocrypha trait.' });
}
