/* ---------- the spell of the day: Occult Focus with its boon ----------
   The Gambit racial trait Occult Focus (22-gambit-races.js) with its boon (the extra power "Occult Focus (boon): spell of the day" of a
   character profile, gambit-characters.json) lets a character pick one spell a day from any class list: cast once for free, again after
   the day's meditation, and for casters spontaneously with any spell slot of its level or higher. Both the trait and the boon are needed.

   The pick is C.daySpell (a spell's name; '' or missing: none). It may be a 1st or 2nd level spell, and its level is the fair one:
     1. what full casters get it at (FULL_CASTERS): the average of their lists, rounded to the nearest, a half up
     2. only when no full caster has it: the average of the other lists that do
   so a bard's 2nd level spell that wizards get at 3rd counts as 3rd.

   Shown by daySpellCard() on the Spells tab. Everywhere else it is one more spell of its level in bookWithBonus() (00-core.js), marked
   DAY_TAG, which brings it to the sheet, Play, the one-page summary and the exports; the free casting is the power's own daily box. */
const FULL_CASTERS = [['cleric', 'oracle'], ['wizard', 'sorcerer', 'arcanist'], ['druid'], ['witch'], ['shaman'], ['psychic']]; // classes that share a list count once
const DAY_TRAIT = 'Occult Focus', DAY_POWER = /^occult focus\b.*\bspell of the day$/i, DAY_MEDITATION = /^occult focus\b.*\bmeditation$/i, DAY_TAG = ' (Occult Focus)', DAY_LEVELS = [1, 2];

const meanLevel = l => Math.round(l.reduce((a, b) => a + b, 0) / l.length);
/** The level the spell of the day counts as (undefined: on no list). */
function fairSpellLevel(sp) {
  const lv = (sp && sp.lv) || {}, full = FULL_CASTERS.map(l => l.map(c => lv[c]).find(v => v != null)).filter(v => v != null); if (full.length) return meanLevel(full);
  const others = Object.entries(lv).filter(([c]) => c !== 'adept').map(([, v]) => v), all = others.length ? others : Object.values(lv); return all.length ? meanLevel(all) : undefined;
}
const dayPower = () => powersHeld().find(p => DAY_POWER.test(p.n)), dayMeditation = () => powersHeld().find(p => DAY_MEDITATION.test(p.n));
const daySpellOn = () => !!C.gambit && !!dayPower() && builtTraits().some(t => t.n === DAY_TRAIT);
const daySpellFits = sp => !!sp && DAY_LEVELS.includes(fairSpellLevel(sp));
/** The spell picked, when the character can have one: { sp, lv }, or null. */
function daySpell() { const sp = C.daySpell && daySpellOn() ? spellNamed(C.daySpell) : null; return daySpellFits(sp) ? { sp, lv: fairSpellLevel(sp) } : null; }
const isDaySpell = name => String(name || '').endsWith(DAY_TAG);
/** What bookWithBonus() adds for caster K: { spell level: name }. Not where the spell is known anyway, and not before K has slots of that level. */
function daySpellIn(K, book) {
  const d = daySpell(); if (!d || typeof (K.spd[d.lv] || {}).total !== 'number') return {};
  return K.SB.spont && (book[d.lv] || []).some(n => (spellNamed(n) || {}).n === d.sp.n) ? {} : { [d.lv]: d.sp.n + DAY_TAG };
}
/** The save DC with caster K, or '' for a spell without a save. */
const daySpellDc = (K, { sp, lv }) => sp.save && !/^none/i.test(sp.save) ? `DC ${K.dcBase + lv + spellDcMore(K, sp)}` : '';
/** What the power's own row says beside its box (57-custom-powers.js): "today: Entangle, 1st level, DC 15". */
function daySpellNote(p, R) {
  if (!DAY_POWER.test(p.n) || !daySpellOn()) return ''; const d = daySpell(); if (!d) return 'no spell picked yet (Spells tab)';
  return `today: ${[d.sp.n, `${nth(d.lv)} level`, ...new Set((R.casterCalc || []).map(K => daySpellDc(K, d)))].filter(Boolean).join(', ')}`;
}

/* ----- the card on the Spells tab ----- */
const daySpellList = () => D.spells.filter(s => daySpellFits(s) && techFits(s) && !(C.hide35 && (s.tags || []).includes('3.5e')));
function daySpellPick() {
  const lists = sp => Object.entries(sp.lv).sort((a, b) => a[1] - b[1] || a[0].localeCompare(b[0])).map(([c, l]) => `${c} ${l}`).join(', ');
  return {
    placeholder: 'Any 1st or 2nd level spell, any list…', width: 280,
    opts: daySpellList().sort((a, b) => fairSpellLevel(a) - fairSpellLevel(b) || a.n.localeCompare(b.n)).map(s => ({ v: s.n, label: `${nth(fairSpellLevel(s))} · ${s.sch || ''}` })),
    find: v => { const sp = spellNamed(v); return daySpellFits(sp) ? sp : null; },
    why: v => { const sp = spellNamed(v), l = fairSpellLevel(sp); return sp && !daySpellFits(sp) ? `${sp.n} counts as ${l == null ? 'no spell of any list' : l ? nth(l) + ' level' : 'a cantrip'} here (${lists(sp)}): only 1st and 2nd level spells can be picked.` : ''; },
    preview: sp => pkCard(esc(sp.n) + techPill(sp), esc([`${nth(fairSpellLevel(sp))} level`, sp.sch, sp.ct, sp.rng, sp.dur, sp.save].filter(Boolean).join(' · ')), `<div class="mut">${esc(lists(sp))}</div>${sp.text ? pkText(sp.text) : ''}`),
    add: sp => { C.daySpell = sp.n; },
  };
}
/** The boxes of a counter in C.used, in this tab as on the sheet. */
const usedBoxes = (key, n) => Array.from({ length: n }, (_, i) => `<span class="box ${i < +(C.used[key] || 0) ? 'used' : ''}" data-box="${esc(key)}" data-i="${i}"></span>`).join('');
/** A prepared caster's slots of one level: a click loses that slot's spell for the spell of the day. */
const dayRow = (K, s, d) => `<div class="row dayrow suses"><span class="daylabel">${nth(s)}</span>${slotsOf(K, s).map(x => `<span class="suse${x.spent ? ' spent' : ''}"><span class="box ${x.spent ? 'used' : ''}" role="checkbox" aria-checked="${x.spent}" tabindex="0" data-spslot="day" data-k="${esc(x.key)}" title="${x.spent ? 'Spent. Click to give the slot back' : `Lose ${esc(x.n || 'this slot')} to cast ${esc(d.sp.n)}`}"></span><span class="slname">${esc(x.n || 'open')}</span>${x.as ? `<span class="small mut sdone"> lost for ${esc(x.as)}</span>` : ''}</span>`).join('')}</div>`;
function daySpellCard(R) {
  if (!daySpellOn()) return ''; const d = daySpell(), p = dayPower(), med = dayMeditation(), free = powerKey(p), cs = R.casterCalc || [];
  const row = (label, boxes, more = '') => `<div class="row dayrow"><span class="daylabel">${label}</span>${boxes}${more ? `<span class="small mut">${more}</span>` : ''}</div>`;
  let h = `<div class="card" id="daySpell"><h2>Occult Focus: spell of the day <span class="pill p-house">HOUSE RULE</span></h2>`;
  if (d) {
    h += `<p><span class="chip"><b>${ruleLink('spell', d.sp.n)}</b> <span class="small mut">${nth(d.lv)} level</span><button class="btn x" data-act="daySpellOff" title="Take it out" aria-label="Take out ${esc(d.sp.n)}">×</button></span></p>`;
    h += row('Free casting', usedBoxes(free, powerUsesNow(p, R.mod)), med ? 'comes back when you meditate' : '') + (med ? row('Meditation', usedBoxes(powerKey(med), powerUsesNow(med, R.mod)), 'once a day; then clear the box above') : '');
    for (const K of cs) { const lv = Object.keys(K.spd).map(Number).filter(s => s >= d.lv && typeof K.spd[s].total === 'number' && K.spd[s].total > 0), dc = daySpellDc(K, d);
      h += `<div class="small dayslots"><b>${cs.length > 1 ? `With your ${esc(K.ci.cls.toLowerCase())} slots` : 'With your spell slots'}</b> <span class="mut">${[dc, `caster level ${K.cl + spellClMore(K, d.sp)}`].filter(Boolean).join(' · ')}</span>${lv.length ? '' : ` <span class="mut">· no ${nth(d.lv)} level slots yet</span>`}</div>`
        + lv.map(s => isPrepared(K) ? dayRow(K, s, d) : row(nth(s), usedBoxes(spellPool(K, s), K.spd[s].total))).join(''); }
    if (!cs.length) h += '<p class="small mut">You have no spell slots, so only the free casting. Ask your GM which ability its save DC uses.</p>';
  } else if (C.daySpell) h += `<p class="small bad">${esc(C.daySpell)} can't be your spell of the day: ${esc(daySpellPick().why(C.daySpell) || 'it is not in the reference files.')}</p>`;
  return h + picker('daySpell', daySpellPick()) + `<details class="hint"><summary>How it works</summary><p>Pick a spell each day from any class list. You cast it once for free, and with any slot of its level or higher without preparing it. Click a box to use it. A spell counts at the level full casters get it, the average where they differ; one that only other classes have keeps the level it has there.</p></details></div>`;
}
/** The open step on the Spells tab (68-steps.js). */
const daySpellTodo = () => daySpellOn() ? [{ t: 'Pick your Occult Focus spell of the day', done: !!daySpell(), focus: '#pk-daySpell' }] : [];
