/* ---------- a bloodrager's bloodline powers ----------
   What each power changes, for bloodragers and for the magus archetype that borrows their bloodlines (Eldritch Scion).
   A power works only while bloodraging (a scion: in mystical focus), so its numbers sit behind that switch on the Play screen;
   rows marked ALWAYS count all the time ("even while not bloodraging").
   RAGER_POWERS[bloodline] = rows of [class level of the power, its name in the text, effects or level => effects, ALWAYS or another switch].
   Powers that only add damage dice, reach or a spell to choose stay text. Claws, bites and tails: 33-natural-attacks.js.
   Which powers are held (ragerPowers): archetypes move, swap or drop them. Test: tests/bloodrager-bloodlines.js. */
const ALWAYS = 'always';
const RAGER_STATE = { 'Bloodrager': 'Rage', 'Magus': 'Mystical focus' };
const POWER_LEVELS = [1, 4, 8, 12, 16, 20];
const ragerWings = stepped({ 12: 'speed:fly =60', 16: 'speed:fly =80' }), ragerScales = stepped({ 4: 'ac natural +1', 8: 'ac natural +2', 16: 'ac natural +4' });
const resistFrom = (types, steps) => stepped(Object.fromEntries(Object.entries(steps).map(([k, v]) => [k, resists(types, v)])));
const savesOn = (v, vs, type = '') => `saves ${type} +${v} vs ${vs}`;
const savesFrom = (vs, steps, type = '') => stepped(Object.fromEntries(Object.entries(steps).map(([k, v]) => [k, savesOn(v, vs, type)])));
const ragerFx = (...fs) => (n, src) => fs.map(f => typeof f === 'function' ? f(n, src) : f).filter(Boolean).join('; ');
const ragerWill = n => hasArch('Urban Bloodrager') ? 0 : hasArch('Crossblooded Rager') ? (n >= 20 ? 2 : n >= 11 ? 1 : 0) : RAGE_UP(n) / 2; // the bloodrage's morale bonus on Will saves
const moreRage = k => (n, src) => src === 'Bloodrager' ? `Str morale +${k(n)} stacks` : ''; // raises the bloodrage's own bonus, which a scion has not
const RAGER_POWERS = {
  'Aberrant': [[8, 'Aberrant Fortitude', immunes('sickened, nauseated')], [16, 'Aberrant Resistance', immunes('disease, exhausted, fatigued, poison, staggered')],
    [20, 'Aberrant Form', (n, src) => `${immunes('critical hits, sneak attacks')}; sense:blindsight =60${src === 'Bloodrager' ? '; dr +1 stacks' : ''}`, ALWAYS]],
  'Abyssal': [[4, 'Demonic Bulk', () => `Str size +2; Dex size -2; ${growFx(1)}`, 'Demonic bulk (one size larger)'], [8, 'Demon Resistances', resistFrom('acid cold fire', { 8: 5, 16: 10 })],
    [12, 'Abyssal Bloodrage', ragerFx(stepped({ 12: 'Str morale +2 stacks', 16: 'Str morale +4 stacks', 20: 'Str morale +6 stacks' }), 'ac -2'), 'rage only'], [20, 'Demonic Immunities', immunes('electricity, poison'), ALWAYS]],
  'Aquatic': [[4, 'Aquatic Adaptation', stepped({ 4: 'speed:swim =30', 12: 'speed:swim =60' })], [4, 'Aquatic Adaptation', stepped({ 12: 'speed:swim =30' }), ALWAYS], [4, 'Aquatic Adaptation', stepped({ 8: resists('cold', 5) })],
    [8, 'Watersense', stepped({ 8: 'sense:tremorsense (in water) =30', 12: 'sense:tremorsense (in water) =60' })], [20, 'Deep Fury', `sense:tremorsense (in water) =120; ${immunes('cold, pressure')}`, ALWAYS]],
  'Arcane': [],
  'Black Blood': [[1, 'Black Blood', immunes('black blood'), ALWAYS], [8, 'Black Blood Resistance', ragerFx(resistFrom('cold', { 8: 5, 16: 10 }), savesFrom('ability drain, death effects, disease, energy drain, paralysis and poison', { 8: 2, 16: 4 }))],
    [20, 'Black Blood Immunity', immunes('cold, nonlethal damage, critical hits, sneak attacks'), ALWAYS]],
  'Celestial': [[4, 'Celestial Resistances', resistFrom('acid cold', { 4: 5, 12: 10 })], [12, 'Wings of Heaven', stepped({ 12: 'speed:fly =60', 20: 'speed:fly =80' })], [16, 'Angelic Protection', `ac deflection +4 vs evil creatures; ${savesOn(4, 'evil creatures', 'resistance')}`],
    [20, 'Ascension', `${immunes('acid, cold, petrification')}; ${resists('electricity fire', 10)}; ${savesOn(4, 'poison', 'racial')}`, ALWAYS]],
  'Destined': [[1, 'Destined Strike', n => `attack:melee insight +${halfLevel(n)}`, 'Destined strike (one attack)'], [4, 'Fated Bloodrager', n => `ac luck +${Math.floor(n / 4)}; saves luck +${Math.floor(n / 4)}`],
    [20, 'Victory or Death', immunes('paralysis, petrification, stunned, dazed, staggered'), ALWAYS]],
  'Draconic': [[4, 'Draconic Resistance', ragerFx((n, src) => { const [e, solid] = ragerDragon(src); return !e ? '' : solid ? `resist:${e} damage =${n >= 8 ? 5 : 2}` : resists(e, n >= 8 ? 10 : 5); }, ragerScales)], [12, 'Dragon Wings', ragerWings],
    [20, 'Power of Wyrms', (n, src) => { const [e, solid] = ragerDragon(src); return `${immunes(`paralysis, sleep${e ? `, ${e}${solid ? ' damage' : ''}` : ''}`)}; sense:blindsense =60`; }, ALWAYS]],
  'Elemental': [[4, 'Elemental Resistance', (n, src) => ragerElement(src) ? resists(ragerElement(src)[0], 10) : ''], [8, 'Elemental Movement', (n, src) => ragerElement(src) ? ragerElement(src)[1] : ''],
    [20, 'Elemental Body', (n, src) => immunes(['critical hits, sneak attacks', ...(ragerElement(src) || []).slice(0, 1)].join(', ')), ALWAYS]],
  'Fey': [],
  'Hag': [[4, 'Hag Fortitude', ragerFx(immunes('disease'), stepped({ 8: immunes('poison') }))], [12, 'Hag Transformation', ragerFx(moreRage(() => 2), () => lowLight(), () => seesDark() ? '' : 'sense:darkvision =60', 'Dex -2; Wis -2')],
    [12, 'Hag Transformation', n => n >= 16 && ragerWill(n) ? `fort morale +${ragerWill(n)} vs spells; ref morale +${ragerWill(n)} vs spells` : '', 'rage only'], [20, 'Curse Conduit', immunes('negative energy, curse spells')]],
  'Infernal': [[4, 'Infernal Resistance', ragerFx(resistFrom('fire', { 4: 5, 8: 10 }), savesFrom('poison', { 4: 2, 8: 4 }))], [8, 'Diabolical Arrogance', savesOn(4, 'enchantment and fear')], [12, 'Dark Wings', ragerWings],
    [20, 'Fiend of the Pit', `${immunes('fire, poison')}; ${resists('acid cold', 10)}; sense:see in darkness =0`, ALWAYS]],
  'Kyton': [[4, 'Grasping Chains', n => n >= 9 ? `skill:Climb +8; speed:climb =${5 * Math.floor(raceLand() / 10)}` : 'skill:Climb +4'], [8, 'Armor of Chains', ragerFx(resistFrom('cold', { 8: 5, 16: 10 }), stepped({ 8: 'ac armor +4', 16: 'ac armor +8' }))],
    [12, "Agony's Embrace", moreRage(n => n >= 20 ? 6 : n >= 16 ? 4 : 2), "Agony's embrace (after a critical hit on you)"], [20, 'Kyton Immunities', 'immune:cold =1; dr =10 vs good and silver', ALWAYS]],
  'Martyred': [[4, "Martyr's Resistances", ragerFx(resistFrom('fire', { 4: 5, 8: 10 }), savesFrom('fear and pain effects', { 4: 2, 8: 4 }))], [20, 'Eternal Martyr', immunes('death effects'), ALWAYS]],
  'Medusa': [[4, 'Gift of the Ancients', ragerFx(savesFrom('gaze attacks and poison', { 4: 2, 8: 4 }, 'resistance'), stepped({ 4: 'skill:Perception competence +2', 8: 'skill:Perception competence +4' }))],
    [16, 'Stone Resistance', `${resists('acid', 10)}; ${immunes('disease, poison, sickened, staggered, flanking')}`]],
  'Naga': [[4, 'Serpentine Swim', () => `speed:swim =${raceLand()}`], [8, 'Naga Defenses', stepped({ 8: `ac natural +2 enhances; ${savesOn(4, 'poison')}`, 16: `ac natural +4 enhances; ${savesOn(8, 'poison')}`, 20: 'ac natural +6 enhances; immune:poison =1' })],
    [20, 'Naga Thoughts', `${immunes('charm, mind reading')}; ${savesOn(2, 'other mind-affecting effects')}; sense:see invisibility =0`]],
  'Phoenix': [[4, 'Heart of Fire', resistFrom('fire', { 4: 5, 8: 10 })], [12, 'Molten Wings', ragerWings]],
  'Salamander': [[1, 'Serpent’s Tail', stepped({ 1: 'speed -10; immune:trip =1', 4: 'immune:trip =1' })], [4, 'Salamander Scales', ragerFx(resistFrom('fire', { 4: 5, 8: 10, 16: 20 }), stepped({ 4: 'ac natural +1', 8: 'ac natural +2', 16: 'ac natural +3' }))],
    [20, 'Essence of Fire', (n, src) => `immune:fire =1; ${src === 'Bloodrager' && !replacedBy('damage reduction') ? 'dr +5 stacks' : 'dr =10 vs magic'}`, ALWAYS]],
  'Shadow': [[1, 'Shadow Vision', n => n >= 10 ? darkvision(30) : seesLow() ? seesDark() ? '' : 'sense:darkvision =30' : 'sense:low-light vision =0'], [8, 'Strength of Shadows', ragerFx(resistFrom('cold', { 8: 10, 13: 20 }), stepped({ 18: 'immune:cold =1' }))],
    [20, 'Shadow Warrior', 'sense:see in darkness =0']],
  'Shapechanger': [[1, 'Shifting Aspect', () => lowLightOrDark(), 'Shifting aspect: night senses'], [1, 'Shifting Aspect', 'init +2; skill:Survival +2', 'Shifting aspect: wild instinct'], [12, 'Beastskin', (n, src) => src === 'Bloodrager' ? 'dr +2 stacks' : ''], [20, 'True Shapechanger', immunes('transmutation spells (unless you are willing)'), ALWAYS]],
  'Sphinx': [[8, 'Desert Fortitude', ragerFx(resistFrom('electricity fire', { 8: 5, 16: 10 }), n => n >= 20 ? '' : savesOn(2, 'arcane spells', 'competence'))], [16, 'Master of Mysteries', n => `sr =${11 + n}`],
    [20, 'Final Riddle', `${immunes('electricity, fire')}; ${savesOn(6, 'arcane spells', 'competence')}`, ALWAYS]],
  'Undead': [[8, "Death's Gift", `${resists('cold', 10)}; resist:nonlethal damage =10`], [20, 'One Foot in the Grave', (n, src) => `${immunes('cold, nonlethal damage, paralysis, sleep')}${src === 'Bloodrager' ? '; dr =8 vs —' : ''}; ${savesOn(4, 'spells of the undead', 'morale')}`, ALWAYS]],
  'Verdant': [[4, 'Oaken Skin', n => `ac natural +${1 + Math.floor(n / 4)} enhances`], [20, 'Verdant Apotheosis', 'sense:tremorsense =30'], [20, 'Verdant Apotheosis', immunes('paralysis, poison, sleep, stunning'), ALWAYS]],
  'Vestige': [],
};
const lowLightOrDark = () => seesLow() ? seesDark() ? '' : 'sense:darkvision =30' : 'sense:low-light vision =0'; // Aspect of the Beast

/* ----- which powers are held ----- */
/** What the archetypes make of the levels: { level the power has in the text: level it comes at }; a power not named is gone. */
const RAGER_SHIFTS = { 'Enlightened Bloodrager': { 1: 8, 4: 12, 8: 16, 12: 20 }, "Prowler at World's End": { 1: 4, 4: 9, 8: 12, 12: 15, 16: 20 } };
/** A bloodline's powers as its text lists them: [{ n, at }]. The text gives a power for each of the six levels, or names its level. */
const ragerPowerList = (seen => rec => { if (seen.has(rec)) return seen.get(rec);
  const parts = String(rec.text || '').split(/Bloodline Powers:?/).slice(1).join(' ').split(/\*?([A-Z][^.(|\n:]{2,40}?) \((?:Ex|Su|Sp)[^)]*\)\*?\s*:/).slice(1), all = [];
  for (let i = 0; i < parts.length && all.length < 6; i += 2) all.push({ n: parts[i].trim(), text: parts[i + 1].trim() });
  all.forEach((p, i) => { p.at = all.length === 6 ? POWER_LEVELS[i] : +(/\bAt (\d+)\w\w level/.exec(p.text) || [0, 1])[1]; });
  seen.set(rec, all); return all; })(new Map());
const ragerBare = rec => rec.n.replace(/ Bloodline$/, '');
/** The bloodrager bloodlines a class holds (Magus: an eldritch scion's). */
const ragerBlood = cls => (cls === 'Magus' ? !hasArch('Eldritch Scion') : !levelsIn(cls) || replacedBy('bloodline')) ? []
  : [...pickedFor(cls, 'bloodline').slice(0, 1), ...(cls === 'Bloodrager' && hasArch('Crossblooded Rager') ? pickedFor(cls, 'bloodline2') : [])].map(n => optionNamed('bloodrager-bloodlines', n)).filter(Boolean);
const ragerHas = (cls, re) => ragerBlood(cls).some(r => re.test(r.n));
/** The class level that counts for a bloodline: dragon disciple levels add to a draconic one. */
const ragerLevel = (cls, rec) => levelsIn(cls) + (/^Draconic/.test(rec.n) ? levelsIn('Dragon Disciple', C.level) : 0);
/** [energy type, whether it is a kind of physical damage] of the dragon chosen, and [energy, movement] of the element. */
const ragerDragon = cls => { const e = (DRAGON_TYPES().find(d => d.n === pickedFor(cls, 'dragon')[0]) || {}).energy || ''; return [e, /bludgeoning|piercing/.test(e)]; };
const ragerElement = cls => ELEMENT_TYPES[pickedFor(cls, 'element')[0]] || null;
/** The powers held now: [{ rec, n: name, at: level in the text, level: the class level that counts }]. */
function ragerPowers(cls) {
  const shift = cls === 'Bloodrager' ? (Object.entries(RAGER_SHIFTS).find(([a]) => hasArch(a)) || [])[1] : null, comes = at => shift ? shift[at] || 99 : at;
  const swapped = new Set(cls === 'Bloodrager' ? POWER_LEVELS.filter(k => pickedAt(cls, 'mutation', k) || (hasArch('Primalist') && [k, `${k}_2`].some(x => pickedAt(cls, 'primal', x)))) : []);
  const crossed = cls === 'Bloodrager' && hasArch('Crossblooded Rager') ? new Set(pickedFor(cls, 'power', levelsIn(cls))) : null;
  return ragerBlood(cls).flatMap(rec => { const level = ragerLevel(cls, rec);
    return ragerPowerList(rec).filter(p => crossed ? crossed.has(ragerPowerName(p, rec)) : level >= comes(p.at) && !swapped.has(comes(p.at))).map(p => ({ rec, n: p.n, at: p.at, level })); });
}
const samePower = (a, b) => plainName(a) === plainName(b);
STATE_ROWS.push(function bloodragerPowers() {
  const out = [];
  for (const [cls, state] of Object.entries(RAGER_STATE)) for (const p of ragerPowers(cls)) for (const [at, name, fx, when] of RAGER_POWERS[ragerBare(p.rec)] || []) {
    if (at !== p.at || !samePower(name, p.n) || (when === 'rage only' && cls !== 'Bloodrager')) continue;
    const now = typeof fx === 'function' ? fx(p.level, cls) : fx; if (now) out.push([cls, lc(p.n), now, when === ALWAYS ? undefined : !when || when === 'rage only' ? state : when]);
  }
  return out;
});
/** A bloodline's natural attacks (33-natural-attacks.js) come with one of its powers: the level that counts, or 0 while it isn't held. */
const RAGER_ATTACK_POWER = { 'Shapechanger': 'Shifting Aspect', 'Medusa': "Viper's Touch", 'Naga': 'Serpent Fangs', 'Salamander': 'Serpent’s Tail' };
const ragerClawLevel = (cls, rec) => (ragerPowers(cls).find(p => p.rec.n === rec.n && samePower(p.n, RAGER_ATTACK_POWER[ragerBare(rec)] || 'Claws')) || { level: 0 }).level;

/* ----- what the class asks (rows of CLASS_CHOICES, 66-class-choices.js) ----- */
/** A crossblooded rager's power as the choice names it; two bloodlines can have a power of the same name. */
const ragerPowerName = (p, rec) => `${p.n} (${ragerBare(rec)})`;
const isCrossRager = () => ragerBlood('Bloodrager').length > 1;
const ragerPowerOffer = s => ragerBlood('Bloodrager').flatMap(rec => ragerPowerList(rec).filter(p => p.at <= s.k && !POWER_LEVELS.some(k => k < s.k && pickedAt('Bloodrager', 'power', k) === ragerPowerName(p, rec)))
  .map(p => ({ n: ragerPowerName(p, rec), text: p.text })));
/** Bonus spells: at each level one of the two that the bloodlines give there. */
const RAGER_SPELL_LEVELS = [7, 10, 13, 16];
const ragerSpellOffer = s => ragerBlood('Bloodrager').map(rec => [rec, (rec.sp || {})[(s.k - 4) / 3]]).filter(([, n]) => n).map(([rec, n]) => ({ n, text: `From the ${ragerBare(rec)} bloodline.` }));
/** { spell level: name } a crossblooded rager picked. */
const ragerSpells = () => Object.fromEntries(RAGER_SPELL_LEVELS.map(k => [(k - 4) / 3, pickedAt('Bloodrager', 'spell', k)]).filter(([, n]) => n));
const dragonChoice = cls => ({ id: 'dragon', at: 1, from: () => DRAGON_TYPES(), hide: () => !ragerHas(cls, /^Draconic/), under: { id: 'bloodline' }, label: 'Dragon type' });
const elementChoice = cls => ({ id: 'element', at: 1, opts: Object.entries(ELEMENT_TYPES).map(([k, [e]]) => [k, `${k}: ${e}`]), hide: () => !ragerHas(cls, /^Elemental/), under: { id: 'bloodline' }, label: 'Element' });
const RAGER_CHOICES = [
  { id: 'bloodline2', arch: 'Crossblooded Rager', at: 1, grp: 'bloodrager-bloodlines', fit: r => coptKey(r.n) !== coptKey(pickedFor('Bloodrager', 'bloodline')[0] || ''), label: 'Second bloodline' },
  dragonChoice('Bloodrager'), elementChoice('Bloodrager'),
  { id: 'power', arch: 'Crossblooded Rager', at: POWER_LEVELS, from: ragerPowerOffer, hide: () => !isCrossRager(), label: 'Bloodline power' },
  { id: 'spell', arch: 'Crossblooded Rager', at: RAGER_SPELL_LEVELS, from: ragerSpellOffer, hide: () => !isCrossRager(), label: 'Bloodline spell' },
  { id: 'primal', arch: 'Primalist', at: POWER_LEVELS.slice(1).flatMap(k => [k, k]), grp: 'barbarian-rage-powers', optional: true, label: 'Rage power (optional: two in place of the bloodline power)' },
];
