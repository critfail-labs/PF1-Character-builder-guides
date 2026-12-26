/* ---------- the third-party Street Magician (rogue archetype, Rogue Glory, Drop Dead Studios) ----------
   Its record is in third-party/rogue-glory.json (what it replaces, class skills), its skill ranks in ARCH_FRAME
   (33-archetype-bonuses.js). This file has its choices: rogue magic, its own rogue talents and what those ask for.
   The original and the unchained rogue share it. A spell-like ability works twice a day, and twice more for each Extra Magic. */
const STREET_MAGICIAN = 'Street Magician', SM_ROGUES = ['Rogue', 'Rogue (Unchained)'];
/** The highest spell level rogue magic reaches at a rogue level: 0, then one more at 4, 8, 12, 16 and 20. */
const smSpellLevel = n => Math.floor(n / 4);
const SM_SPELLS = new Map(); // spell level -> options, made once each
/** Sorcerer/wizard spells up to a level, the highest first; not prestidigitation, which she has at will. */
function smSpells(top) {
  if (!SM_SPELLS.has(top)) SM_SPELLS.set(top, D.spells.filter(sp => sp.lv.wizard <= top && sp.n !== 'Prestidigitation').map(sp => ({ n: sp.n, lvl: sp.lv.wizard, holds: true, tags: sp.tags, get text() { return `(${nth(sp.lv.wizard)} level, ${sp.sch}) ${sp.text || ''}`; } }))
    .sort((a, b) => b.lvl - a.lvl || a.n.localeCompare(b.n)));
  return SM_SPELLS.get(top);
}
/** The spell-like abilities chosen by rogue level n: [{ n, lvl, uses, k (rogue level) }]. */
function smMagic(cls, n) {
  const slots = choiceSlots(cls, n), more = slots.filter(s => s.sp.id === 'smExtra').map(s => lc(choiceVal(s)));
  return slots.filter(s => s.sp.id === 'smMagic' || s.sp.id === 'smMore').map(s => [s.k, choiceRec(s.sp, choiceVal(s), s)]).filter(([, r]) => r)
    .map(([k, r]) => ({ n: r.n, lvl: r.lvl, k, uses: 2 + 2 * more.filter(x => x === lc(r.n)).length }));
}
const smNumbers = (x, n, R) => `caster level ${n}, DC ${10 + x.lvl + R.mod.Int}`;
const smInfo = (R, n, v, s) => { const x = v && smMagic(s.cls, n).find(m => lc(m.n) === lc(v)); return x ? `${x.uses} times a day, ${smNumbers(x, n, R)}.` : ''; };
/** Rogue levels at which one of its talents was taken, for the choice that comes with it. */
const smTalentAt = (cls, name) => n => rogueTalentSlots(cls, n).filter(s => tkey((C.talents || {})[s.key] || '') === name).map(s => s.k);

for (const cls of SM_ROGUES) {
  const row = (id, at, label, more) => asPick(cls, STREET_MAGICIAN, id, at, label, more);
  row('smMagic', [1, ...everyN(2, 2)], 'Rogue magic: spell', { spell: true, from: s => smSpells(smSpellLevel(s ? s.k : 20)), info: smInfo });
  row('smMore', smTalentAt(cls, 'additional magic'), 'Additional magic: spell', { spell: true, from: s => smSpells(smSpellLevel(s ? s.k : 20)), info: smInfo });
  row('smExtra', smTalentAt(cls, 'extra magic'), 'Extra magic: ability used twice more a day', { from: () => smChosen(cls).map(x => ({ n: x, text: 'Two more uses a day.' })) });
  row('smMeta', smTalentAt(cls, 'improved magic'), 'Improved magic: metamagic feat', { from: () => D.feats.filter(ALLOW.metamagic.ok).map(f => ({ n: f.n, text: f.text })) });
  row('smBond', smTalentAt(cls, 'bonded object'), 'Bonded object', { names: ['Amulet', 'Ring', 'Staff', 'Wand', 'Weapon'] });

  const rules = CLASS_RULES[cls], { resources, open } = rules;
  rules.resources = function (R, n) {
    const own = resources ? resources.call(this, R, n) : []; if (!hasArch(STREET_MAGICIAN)) return own;
    return [...own, { key: 'smPool', n: 'Magic pool', v: Math.floor(n / 2) + R.mod.Int, unit: 'points', f: 'rogue magic' }, // f: that feature gets no row of its own, its spells have theirs below
      ...smMagic(cls, n).map(x => ({ key: 'pw:' + x.n, n: x.n, v: x.uses, unit: 'times', f: lc(x.n), note: smNumbers(x, n, R), src: `Level ${charLevelOf(cls, x.k)} · ${cls} level ${x.k}: rogue magic` }))];
  };
  rules.open = function (R, O, n) {
    if (open) open.call(this, R, O, n); if (!hasArch(STREET_MAGICIAN)) return;
    const int = R.abil.Int.total, high = smMagic(cls, n).filter(x => int < 10 + x.lvl), held = talentsHeld(n);
    if (high.length) O.push({ id: 'sm:int', label: 'CHECK', bad: true, title: `Rogue magic: Intelligence ${int} is too low for ${high.map(x => x.n).join(', ')}`, body: `A spell needs an Intelligence of 10 + its level, so ${10 + Math.max(...high.map(x => x.lvl))} here. Raise Intelligence or choose lower spells on the Class tab.` });
    if (held.includes('familiar') && held.includes('bonded object')) O.push({ id: 'sm:bond', label: 'CHECK', bad: true, title: 'Street magician: familiar and bonded object', body: 'She can have one of these two talents, not both.' });
  };
}
/** The names of the spells chosen, without asking the Extra Magic row (it lists them). */
const smChosen = cls => [...new Set(['smMagic', 'smMore'].flatMap(id => picksOf(cls, id)))];

/* Its rogue talents. The daily uses of the spells are counted above, so these texts leave the number to rogue magic. */
ROGUE_ARCH_TALENTS[STREET_MAGICIAN] = { own: [
  ['Additional Magic', 'Choose one more sorcerer/wizard spell, of a level no higher than the best one rogue magic gives you. It becomes a spell-like ability that works like those of rogue magic, with the same uses. You can take this talent more than once, for a different spell each time.'],
  ['Bonded Object', "You gain a bonded object, as the wizard's arcane bond. Once per day it lets you use one of your rogue magic spell-like abilities again. You can add magic to the object as if you had the item creation feats, with your rogue level as your caster level. If you aren't holding it, using a rogue magic ability takes a concentration check (DC 20 + the spell's level); on a failure the use is lost. You can't have a familiar as well."],
  ['Extra Magic', 'Choose one spell-like ability from rogue magic or a rogue talent: you can use it two more times a day. You can take this talent more than once, for the same ability or another.'],
  ['Familiar', "You gain a familiar, as the advanced talent of the same name, without needing its prerequisites. Your effective wizard level is your rogue level - 4. You can't have a bonded object as well."],
  ['Improved Magic', "Choose a metamagic feat. When you use a spell-like ability you can apply it by spending points from your magic pool equal to the spell levels the feat adds. That makes it a full-round action, except for Quicken Spell. You can take this talent more than once, for a different feat each time."],
  ['Ambush Spell', 'When a spell-like ability that deals damage hits a flat-footed target, it deals your sneak attack damage too, of the same type as the spell. If the spell allows a save to halve or avoid its damage, that counts for the sneak attack damage as well. With several targets, only one takes it.', 10],
] };
