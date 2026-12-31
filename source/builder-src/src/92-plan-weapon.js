/* ---------- The weapon a plan names ----------
   Class kits (67-kits-data.js) are written for a class's usual builds; a guide has more build paths than its class has kits.
   Quick build then took the nearest kit, weapon and all: a greatsword for a paladin whose plan is a pistol. planKit()
   gives that kit the plan's own weapon, with the numbers of the right style, so price, ammunition and attack rows follow
   from the kit rules as usual. A kit that already has the weapon is left as it is. */

/** Feats whose choice is a weapon: "Weapon Focus (glaive)", "Rapid Reload (pistol)". */
const WEAPON_FEAT_TEXT = /\b(?:Weapon Focus|Weapon Specialization|Rapid Reload|Exotic Weapon Proficiency|Improved Critical|Slashing Grace|Fencing Grace|Starry Grace) \(([^)]+)\)/g;
/** A weapon by the way people write it: "two +1 sawtooth sabres", "several starknives", "a better pistol". Its name in the data,
    or '' ("sabre, sawtooth" and "shuriken (5)" are written the other way round or with their number there). Shields don't count. */
function weaponWritten(text) {
  const words = lc(text).replace(/\+\d+/g, ' ').replace(/['’]s\b/g, '').trim().split(/\s+/), last = words.pop() || '';
  const ends = new Set([last, last.replace(/knives$/, 'knife').replace(/staves$/, 'staff').replace(/([^s])s$/, '$1')]);
  for (const end of ends) for (const before of [words.slice(-2).join(' '), words.slice(-1).join('')]) for (const x of [`${before} ${end}`, `${end}, ${before}`, end, `${end} (5)`]) {
    const w = weaponOf(x.trim()).w; if (w && /^weapons/.test(w.g || '') && !/shield/i.test(w.n)) return w.n; }
  return '';
}
/** A plan's Weapon entry as it stands at the character's level: "Light crossbow until 5th, then a light mace" is the mace from 5th on. */
function weaponEntry(bp, allLevels = false) {
  const text = (bp && bp.build || []).filter(x => /^(weapon|gun)/i.test(x.what)).map(x => S(x.text)).join(' '), later = /^(.*?) until (?:\w+ )?(\d+)(?:st|nd|rd|th)(?: level)?,? then (.*)$/i.exec(text);
  return !later || allLevels ? text : C.level >= +later[2] ? later[3] : later[1];
}
/** The weapons a build path names, first choice first: its Weapon entry, then the feats that pick one, then its item list. */
function planWeapons(bp, allLevels = false) {
  const part = weaponEntry(bp, allLevels), out = namesIn(part, WEAPON_NAMES().filter(n => n.length > 3 && !/shield/i.test(n)));
  if (/^[\w' -]{3,24}$/.test(part)) out.unshift(weaponWritten(part)); // "Composite longbow" is more than the longbow in it
  const levels = (bp.levels || []).map(x => x.text).join('; ') + '; ' + (bp.build || []).filter(x => /^feat/i.test(x.what)).map(x => x.text).join('; ');
  for (const m of levels.matchAll(WEAPON_FEAT_TEXT)) out.push(weaponWritten(m[1]));
  for (const i of bp.items || []) for (const x of String(i.item).split(/,\s*|\/| then | or | and /)) out.push(weaponWritten(x));
  const bash = /Weapon Focus \((heavy|light) shield\)/i.exec(levels); if (bash && !out.some(Boolean)) out.push(`${cap(lc(bash[1]))} shield`); // a shield champion strikes with the shield itself
  if (!out.some(Boolean) && /\bunarmed strike/i.test(part)) out.push('Unarmed strike');
  return [...new Set(out.filter(Boolean))];
}
/** In how many hands the plan holds its melee weapon: a bastard sword is a martial weapon in two. */
const planHand = bp => planShield(bp) || twoWeapons() ? undefined : 'two';
/** Archetypes and alternate features whose AC bonus ends when armor is worn, or whose armor doesn't count (a synthesist fused with the eidolon; bracers do). */
const UNARMORED = ['Synthesist', 'Warrior Poet', 'Elemental Ascetic', 'Alternate feature: AC Bonus'];
/** The armor set of a kit when the character can't wear the kit's own (an archetype took the training away): the heaviest
    one it can, leather where the kit is hide (druids and shifters wear no metal), '' for none. null: the kit's is fine. */
function wearableArmor(kit) {
  const cast = gestaltOn() ? castingArmor(kit) : null; if (cast != null) return cast; // 53-gestalt.js
  if (UNARMORED.some(hasArch) || (monkLevels() && !hasArch('Sohei') && Math.max(R.abil.Wis.total, R.abil.Cha.total) >= 14 && bareHanded(followedPath()))) return ''; // a monk of two classes: Wisdom, and bracers
  const suit = kit.lines.find(l => l.arms === 'armor' && l.rec), kind = suit && (/^armor-(light|medium|heavy)/.exec(suit.rec.g) || [])[1], can = k => proficientWith(`${k} armor`, hasFeat) !== false;
  if (suit && Object.keys(NO_METAL).some(c => levelsIn(c, C.level)) && !/hide|leather|padded|quilted|wood/i.test(suit.rec.n)) return Array(4).fill('Leather'); // a druid of two classes
  if (!kind || can(kind)) return null;
  if (/^hide/i.test(suit.rec.n)) return can('light') ? Array(4).fill('Leather') : '';
  return ['medium', 'light'].find(can) || '';
}
/** Full plate for a plan that spends a feat on wearing it, where the class's kit is lighter. The feat may still wait for its slot here. */
const plateArmor = (kit, bp) => bp && (bp.levels || []).some(l => l.lvl <= C.level && /Armor Proficiency, Heavy/i.test(l.text)) && kit.lines.some(l => l.arms === 'armor' && l.rec && /^armor-(light|medium)/.test(l.rec.g)) ? 'heavy' : null;
/** Light armor for a plan that lives on Dexterity, where the class's kit is heavier: full plate caps the bonus at +1. */
const nimbleArmor = (kit, bp) => bp && planBest(bp) === 'Dex' && !Object.keys(NO_METAL).some(c => levelsIn(c, C.level)) && kit.lines.some(l => l.arms === 'armor' && l.rec && /^armor-(medium|heavy)/.test(l.rec.g)) ? 'light' : null;
/** Can the character use the kit's shield, and does the plan leave room for it? A Dexterity fighter carries one only when the plan says so, a cape on the arm takes its place. */
const shieldFits = (sh, bp) => { if (gestaltOn() && !castsWithShield()) return false; if ((bp && bp.levels || []).some(l => l.lvl <= C.level && /Dueling Cape Deed/.test(l.text))) return false; const can = k => proficientWith(k, hasFeat) !== false; return (/buckler/i.test(sh) ? can('buckler') : can('shield')) && !(bp && planBest(bp) === 'Dex' && !/buckler/i.test(sh) && !planShield(bp)); };
/** The kit theme's belt and headband, for the score the plan raises: { b } where the kit's belt is for another score, and for a
    plan that lives on Int, Wis or Cha the belt's price in a headband instead. null: the kit's are right already. */
function planBelt(T, b, bp) {
  const best = bp && planBest(bp); if (!best) return null;
  if (KIT_BELT[best]) return KIT_BELT[b] && b !== best ? { b: best } : null;
  if ((T.h && Object.values(KIT_STYLES[T.st] || {}).some(s => s.head)) || !KIT_HEAD[best] || Object.values(T.x || {}).flat().some(x => x.startsWith(KIT_HEAD[best]))) return null;
  const o = {}; for (const [lv, s] of Object.entries(KIT_STYLES[T.st] || {})) o[lv] = Object.assign({}, (T.o || {})[lv], s.belt && !s.head && { belt: 0, head: s.belt });
  return { h: best, o, x: Object.fromEntries(Object.entries(T.x || {}).map(([lv, list]) => [lv, list.filter(x => !/^Headband/.test(x))])) };
}
/** The plan's own mental score, when it is clearly the highest of the three: a vigilante with an occultist's focus powers lives on Intelligence. */
function planMental(bp) {
  const text = (bp && bp.build || []).filter(x => /^scores/i.test(x.what)).map(x => x.text).join(' '), v = [...text.matchAll(/\b(Int|Wis|Cha) (\d+)/g)].map(m => [+m[2], m[1]]).sort((a, b) => b[0] - a[0]);
  return v.length > 1 && v[0][0] >= v[1][0] + 2 ? v[0][1] : '';
}
/** The headband the plan names first; else the one for the score the class casts with here (a magus archetype that casts with
    Charisma has no use for the kit's Intelligence); without spells the one for the plan's mental score. */
function planHead(T, cls, bp) {
  const K = (R.casterCalc || []).find(k => k.ci.cls === cls), named = bp && /Headband of (?:Vast (Int)elligence|Inspired (Wis)dom|Alluring (Cha)risma)/i.exec(planGearText(bp)), ca = named ? cap(lc(named[1] || named[2] || named[3])) : K ? K.ca : planMental(bp); if (!ca || !KIT_HEAD[ca]) return null;
  const other = n => Object.keys(KIT_HEAD).some(a => a !== ca && n.startsWith(KIT_HEAD[a])), swap = n => other(n) ? n.replace(/^.*(?= \+\d)/, KIT_HEAD[ca]) : n;
  const wrong = T.h && T.h !== ca, x = Object.entries(T.x || {}); if (!wrong && !x.some(([, l]) => l.some(other))) return null;
  return Object.assign({ x: Object.fromEntries(x.map(([lv, l]) => [lv, l.map(swap)])) }, wrong && { h: ca });
}
/** A kineticist's diadem holds a gem for air, earth, fire, water or aether; the esoteric diadem has those for void and wood. */
const planDiadem = T => /^(void|wood)$/.test((kinElements(1)[0] || {}).el || '') && Object.values(T.x || {}).flat().some(n => /^Kineticist's Diadem/.test(n))
  ? { x: Object.fromEntries(Object.entries(T.x).map(([lv, l]) => [lv, l.map(n => n.replace(/^Kineticist's Diadem \((\w)/, (m, c) => `Esoteric Diadem (${c.toUpperCase()}`))])) } : null;
/** At 1st level a dearer weapon than the kit's own can cost more than the starting money: then the spare weapon and the like stay in the shop. */
function affordable(cls, lv, lines) {
  let over = lv === 1 ? lines.reduce((t, l) => t + (l.gp || 0), 0) - kitBudget(cls, 1) : 0;
  while (over > 0) {
    const spare = lines.slice(1).filter(l => l.gp > 0 && !l.weapon && !l.arms).sort((a, b) => (b.gp >= over) - (a.gp >= over) || (a.gp >= over ? a.gp - b.gp : b.gp - a.gp))[0] || (lines[0].gp >= over && lines[0]) || lines.find(l => l.arms && l.arms !== 'weapon' && l.gp > 0); if (!spare) break; // at last the bedroll and rope, or the armor
    lines = lines.filter(l => l !== spare); over -= spare.gp;
  }
  return lines;
}
/** Does a feat or finesse training already add Dexterity to this weapon's damage? */
const dexByFeat = n => { const w = weaponOf(n || '').w; return !!w && !!(dexDamageFeat(w, w.n, { weapon: w.n, abil: '', hand: 'one' }) || (levelsIn('Rogue (Unchained)') && Object.values(C.finesse || {}).some(x => x && choiceCovers(x, w.n)))); };
/** The kit for a plan: the class kit given, or the same kit with the first of the plan's weapons the character can use and
    armor it can wear. */
function planKit(kit, bp, cls) {
  if (!kit) return kit;
  const [, , theme, lv] = kit.id.split(':'), T = (CLASS_KITS[cls] || []).find(x => x.n === theme); if (!T) return kit;
  const own = bp && T.st !== 'kinetic' ? planArms(T, bp) : null, a = wearableArmor(kit) ?? nimbleArmor(kit, bp) ?? plateArmor(kit, bp), noShield = T.sh && !(own && own.sh === '') && !shieldFits(T.sh, bp), shield = shieldToo(Object.assign({}, T, own, noShield && { sh: '' }), bp), U = Object.assign({}, T, own), belt = planBelt(U, U.b, bp);
  const head = (belt && belt.h ? null : planHead(Object.assign({}, U, belt), cls, bp)) || planDiadem(Object.assign({}, U, belt)), blunt = /keen/i.test(U.q || '') && (chosenFeats().some(f => f.lvl <= C.level && /^Improved Critical/i.test(f.n)) || (levelsIn('Swashbuckler') >= 5 && (hasArch('Inspired Blade') || !replacedBy('swashbuckler weapon training')))); // the two don't add up
  const blade = weaponOf([].concat(U.w || [])[0] || '').w, nimble = /agile/i.test(U.q || '') && (dexByFeat([].concat(U.w || [])[0]) || (!!blade && !finesseBy(blade, blade.n, { weapon: blade.n, abil: '', hand: 'two' }))); // Dexterity to damage twice is no use, nor is agile on a blade Dexterity can't swing
  if (!own && a == null && !noShield && !shield && !belt && !head && !blunt && !nimble) return kit;
  const change = Object.assign({}, own, a == null ? null : { a, a1: '' }, noShield && { sh: '' }, shield, belt, head, (blunt || nimble) && { q: '' });
  return kitDone(Object.assign({}, kit, { id: [kit.id, own ? own.w : '', a == null ? '' : a || 'no armor', noShield ? 'no shield' : '', shield ? shield.sh : '', belt ? planBest(bp) : '', head ? head.h || 'head' : '', blunt ? 'not keen' : nimble ? 'not agile' : ''].join(':') }, own && { n: `${T.n}, ${own.w ? 'with ' + lc([].concat(own.w).filter((x, i, l) => l.indexOf(x) === i).join(' and ')) : 'bare hands'}`, w: [].concat(own.w)[0], fits: true }), () => affordable(cls, +lv, classKitLines(cls, Object.assign({}, T, change), +lv)), change);
}
const planLevelsText = bp => (bp && bp.levels || []).map(x => x.text).join('; ');
/** Does the plan fight with its bare hands? Its Weapon entry opens with "Unarmed strike", or it has none, names no other weapon and takes Weapon Focus for it. */
const bareHanded = bp => { const text = weaponEntry(bp).trim(); return text ? /^unarmed strike/i.test(text) : /\bWeapon Focus \(unarmed strike\)/i.test(planLevelsText(bp)) && planWeapons(bp).every(n => n === 'Unarmed strike'); };
/** Does it fight with claws and teeth of its own? Its Weapon entry says so, or it has none and its feats are for a natural weapon.
    Below 4th level most of them haven't grown yet, so the kit's weapon stays. */
function naturalPlan(bp) {
  if (!bp || C.level < 4) return false;
  const text = weaponEntry(bp).trim(); if (text) return /^(claws?|teeth|bites?|gore|talons?|hooves|natural (?:attacks|weapons))\b|\breal weapons are claws/i.test(text);
  return planFights(bp) && /\b(?:Weapon Focus \((?:claws?|bite|gore|talons?|slam|tentacles?|hoof|hooves|tail slap)\)|focus weapon: (?:claw|bite|gore|talon))/.test(planLevelsText(bp)) && !planWeapons(bp).length;
}
/** The score a plan's increases go to ("Every increase to Dex"). */
const planBest = bp => {
  const text = (bp.build || []).filter(x => /^(scores|abilit)/i.test(x.what)).map(x => x.text).join(' '), said = /increases? to (Str|Dex|Con|Int|Wis|Cha)/i.exec(text); if (said) return said[1];
  const v = [...text.matchAll(/\b(Str|Dex|Con|Int|Wis|Cha) (\d+)/g)].map(m => [+m[2], m[1]]); return v.length ? v.reduce((a, b) => b[0] > a[0] ? b : a)[1] : '';
};
/** Does the plan name a shield? */
const planShield = bp => /\bshield (?:focus|wall|slam|spec|brace)|(?:tower|missile|heavy|light|and) shield/i.test([...(bp.build || []).filter(x => /^(weapon|armor|style|archetype)/i.test(x.what)), ...(bp.levels || [])].map(x => x.text).join('; '));
/** Attack rows for a bare-handed plan whose class has no unarmed strike of its own: one fist, or both with Two-Weapon Fighting. */
function bareHandRows(bp) {
  if (!bareHanded(bp) || C.attacks.some(a => /unarmed/i.test(a.weapon)) || R.attacks.some(x => /unarmed|flurry/i.test(x.label || ''))) return;
  const fist = hand => ({ weapon: 'Unarmed strike', abil: '', dmgAbil: '', hand, enh: '' }); // the amulet of mighty fists worn counts by itself
  C.attacks = [fist('main'), ...(chosenFeats().some(f => /^Two-Weapon Fighting/i.test(f.n)) ? [fist('off')] : [])];
}
const twoWeapons = () => chosenFeats().some(f => /^Two-Weapon Fighting/i.test(f.n)) || (levelsIn('Ranger', C.level) >= 2 && /^Two-Weapon Combat/i.test((styleRec() || {}).n || '')); // a ranger's style slots are filled after the gear is bought
/** A plan that raises Strength or Dexterity fights with its weapon: a caster's kit would leave that weapon plain. */
const planFights = bp => /^(Str|Dex)$/.test(planBest(bp)), isMartial = w => !!w.n && !isRangedWeapon(w) && /^weapons-(martial|exotic)/.test(w.g || '');
/** Two different weapons in the plan's Weapon entry. "Rapier and a Pistol": one in each hand; "Composite Longbow and a Rapier": the bow,
    and the blade at the side (theme field "side"). null for anything else. */
function planPair(T, bp, named) {
  const text = lc(weaponEntry(bp)), here = named.map(n => weaponOf(n).w).filter(w => w && text.includes(lc(w.n)) && !/two-handed/i.test(w.cat || '') && weaponProf(w) !== false && techFits(w));
  const blade = here.find(w => !isRangedWeapon(w)), gun = here.find(isGun), bow = here.find(w => /bow$/i.test(w.n)); if (!/\band an?\b/.test(text) || !blade) return null;
  if (gun) return { w: [blade.n, gun.n], w1: '', st: 'twin', b: 'Dex', sh: '', q: '', qf: '' };
  return bow && text.indexOf(lc(bow.n)) < text.indexOf(lc(blade.n)) ? { w: bow.n, w1: '', side: blade.n, st: 'archer', b: 'Dex', sh: /buckler/i.test(T.sh) ? T.sh : '', q: '', qf: strongBow(bow) } : null;
}
/** Adaptive: a composite bow uses all of the archer's Strength. */
const strongBow = w => /composite/i.test(w.n) && +C.pointBuy.Str > 11 ? 'Adaptive' : '';
/** A second gun is as good as the first one: every other shot is its. */
const TWO_GUNS = { 4: { w2: 0 }, 8: { w2: 1 }, 12: { w: 3, w2: 3 } };
const SHIELD_WORDS = [[/\bbuckler\b(?! gun)/, 'Buckler'], [/\btower shield\b/, 'Tower'], [/\blight (?:steel |wooden )?shield\b/, 'Light steel'], [/\bheavy (?:steel |wooden )?shield\b|\band an? shield\b/, 'Heavy steel']];
/** The first shield a text names, or ''. */
function shieldSaid(text) {
  const t = lc(text).replace(/\b(?:no|not an?) (?:(?:light|heavy|tower) )?(?:buckler|shield)s?\b(?: one)?|\bwithout a shield\b/g, '');
  return (SHIELD_WORDS.map(([re, n]) => [t.search(re), n]).filter(x => x[0] >= 0).sort((a, b) => a[0] - b[0])[0] || [])[1] || '';
}
/** Where a plan names what it wears: armor and gear entries, and its item list. */
const planGearText = bp => [...(bp.build || []).filter(x => /^(armor|shield|gear)/i.test(x.what)).map(x => x.text), ...(bp.items || []).map(i => i.item)].join('; ');
/** Where it names its shield: there, or with the weapon. */
const planShieldText = bp => [weaponEntry(bp), planGearText(bp)].join('; ');
/** The shield a plan names: in its Weapon, Armor, Shield or Gear entry or its item list ("a battleaxe and a heavy shield"), else by its
    shield feats. '' for none. Who may wear no metal gets a wooden one. */
function planShieldItem(bp) {
  const said = shieldSaid(planShieldText(bp));
  const n = said || (planFights(bp) && /\b(?:shield (?:focus|wall|slam|specialization|brace)|missile shield|mounted shield)\b/i.test((bp.levels || []).map(x => x.text).join('; ')) ? 'Heavy steel' : '');
  return Object.keys(NO_METAL).some(c => levelsIn(c, C.level)) ? n.replace('steel', 'wooden') : n;
}
/** The plan's shield for a theme that has none: when the character is trained with it and has a hand for it. A two-handed weapon
    leaves one only to a rider's lance, to who may hold it in one hand, and to a buckler the plan names. */
function shieldToo(T, bp) {
  if (T.side || !bp) return null;
  const trained = n => proficientWith(n === 'Buckler' ? 'buckler' : n === 'Tower' ? 'tower shield' : 'shield', hasFeat) !== false;
  if (T.sh) { const own = shieldSaid(planShieldText(bp)) || shieldSaid(`${bp.pitch || ''} ${bp.round || ''}`); return own && own !== T.sh && trained(own) ? { sh: own } : null; } // "carry a light shield, not a heavy one"
  const n = planShieldItem(bp), w = [].concat(T.w || []), big = w.length && /two-handed/i.test((weaponOf(w[0]).w || {}).cat || '') && !/lance/i.test(w[0]) && !hasArch('Titan Mauler');
  if (!n || w.length > 1 || isRangedWeapon(weaponOf(w[0] || '').w || {}) || (big && n !== 'Buckler')) return null;
  return trained(n) ? { sh: n } : null;
}
/** What the plan's weapon changes in a kit theme, or null when the theme has it already. */
function planArms(T, bp) {
  if (naturalPlan(bp)) return T.st === 'fist' && !T.w ? null : { w: '', w1: '', st: 'fist', b: /^Dex/.test(planBest(bp)) ? 'Dex' : 'Str', sh: '', q: '', qf: '', h: T.st === 'fist' ? T.h : '' };
  const has = [].concat(T.w || [], T.w1 || []).map(n => lc(n.split('@')[0])), named = planWeapons(bp), first = weaponOf(named[0] || '').w || {}, pair = planPair(T, bp, named); if (pair) return pair;
  const gun2 = isGun(first) && twoWeapons() && !/two-handed/i.test(first.cat || '') && { o: Object.fromEntries(KIT_TIERS.map(l => [l, Object.assign({}, (T.o || {})[l], TWO_GUNS[l])])) };
  const needsTwo = [].concat(T.w || []).length < 2 && !/two-handed/i.test(first.cat || '') && (T.st === 'gun' || !isRangedWeapon(first)) && !planShield(bp) && twoWeapons(), needsOne = [].concat(T.w || []).length > 1 && first.n && !twoWeapons() && !!planShieldItem(bp);
  if (!needsTwo && !needsOne && !(T.st === 'caster' && planFights(bp) && isMartial(first)) && named.some(n => has.includes(lc(n)) || has.includes(lc(n).replace(/^(\w+), composite$/, 'composite $1')))) return null;
  if (bareHanded(bp)) return T.st === 'fist' && (!T.w || (C.level < 8 && !weaponEntry(bp).trim())) ? null : // a brawler's cestus stays until the kit has an amulet of mighty fists
    { w: '', w1: '', st: 'fist', b: /^Dex/.test(planBest(bp)) ? 'Dex' : T.b, sh: '', q: '', qf: '' };
  const w = named.map(n => weaponOf(n).w).find(x => x && weaponProf(x, planHand(bp)) !== false && techFits(x)); if (!w) return null;
  const gun = isGun(w), ranged = isRangedWeapon(w), big = /two-handed/i.test(w.cat || ''), twin = (!ranged || gun) && !big && !planShield(bp) && twoWeapons();
  const st = gun ? 'gun' : ranged ? 'archer' : twin ? 'twin' : /^(gun|archer|twin|fist)$/.test(T.st) ? 'melee' : T.st === 'caster' && planFights(bp) ? 'gish' : T.st;
  const near = !ranged && /^(archer|gun)$/.test(T.st) && { x: Object.fromEntries(Object.entries(T.x || {}).map(([lv, l]) => [lv, l.filter(n => !/quiver|falcon|cartridge|bullets/i.test(n))])) }; // an archer's things are no use to a swordsman
  return { ...near, ...(twin && gun2), w: twin ? [w.n, w.n] : w.n, w1: '', st, b: ranged || planBest(bp) === 'Dex' ? 'Dex' : T.b === 'Dex' && +C.pointBuy.Str > +C.pointBuy.Dex + 2 ? 'Str' : T.b, sh: ranged || big || twin ? '' : T.sh, q: gun ? 'Reliable' : st === T.st && !ranged && !(/keen/i.test(T.q) && !/[SP]/.test(w.type || '')) ? T.q : '', qf: (st === 'archer' && strongBow(w)) || (st === T.st && !(/adaptive/i.test(T.qf) && !/composite/i.test(w.n)) ? T.qf : '') };
}
