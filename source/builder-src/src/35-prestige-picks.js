/* ---------- prestige class picks read from the class text ----------
   Many prestige classes let the player pick from a list printed in the class text ("Adrenaline Deed: ... from the following
   list"). TEXT_PICKS names, per class, the pick, the feature in the class table, the heading the list follows and the
   heading that ends it; the options are read from the text, so their rules open with a click. rows: what an option changes
   besides its text (fields as in 66-option-effects.js). Picks with rules of their own come after the table. */
// The class data stops in the middle of the esoteric knight's Eldritch Weapon; the rest of the printed text (Chronicle of Legends, OGL)
{ const k = D.classes['Esoteric Knight']; if (k && /defending, frost$/.test(k.text)) k.text = k.text.replace(/frost$/, `flaming, frost, keen, merciful, or shock. This benefit stacks with (but cannot duplicate) any existing weapon enhancements. The esoteric knight can alternatively cause the weapon to be treated as cold iron or silver for the purpose of bypassing damage reduction for 1 minute.

Phantom’s Armory (Su): By expending a 2nd-level spell slot as a swift action, the esoteric knight can cause her attacks (whether weapon attacks or kinetic blasts) and her armor to be treated as ghost touch weapons and armor for 1 minute, regardless of weapon or armor type or any other abilities modifying the weapons and armor.

Shadow Projection (Su): By expending a 3rd-level spell slot as a standard action, the esoteric knight can summon a phantom ally resembling herself. This ability functions as the shadowdancer’s summon shadow ability except that the summoned creature remains for 1 minute per esoteric knight level, and there is no penalty for the creature’s death or dismissal.

Step through Reality (Sp): By expending a 3rd-level spell slot as a swift action, the esoteric knight can teleport to a space within 30 feet as if using dimension door. This movement does not provoke attacks of opportunity. The esoteric knight cannot bring other creatures with her.`); }
const prestigeOptions = new Map(); // "class|heading" -> records, read once
function classTextOptions(cls, start, end, rows = {}) {
  const key = `${cls}|${start}`; if (prestigeOptions.has(key)) return prestigeOptions.get(key);
  const lines = String(D.classes[cls].text).split('\n').map(l => l.trim()), at = lines.findIndex(l => l.startsWith(start)), out = []; let min = 0;
  for (const l of at < 0 ? [] : lines.slice(at + 1)) {
    if (l.startsWith(end)) break;
    const step = /^At (\d+)\w\w level, .*(?:adds the following|can also select|select one of the following)/.exec(l); if (step) { min = +step[1]; const more = /\. ([A-Z]\w+): (.+)$/.exec(l); if (more) out.push({ n: more[1], text: more[2], min }); continue; }
    const m = /^([A-Z][^:.(|]{1,45}?)\s*(?:\(((?:Ex|Su|Sp)[^)]*)\))?\*?::?\s+(.+)$/.exec(l);
    if (!m) { if (out.length && l) out[out.length - 1].text += '\n\n' + l; continue; }
    const need = /at least (\d+)(?: levels in this prestige class|\w\w level (?:before selecting|to select))/.exec(m[3]);
    out.push(Object.assign({ n: m[1].trim().replace(/’/g, "'"), kind: m[2] || '', text: m[3] }, (need || min > 0) && { min: Math.max(min, need ? +need[1] : 0) }, rows[m[1].trim().replace(/’/g, "'")]));
  }
  prestigeOptions.set(key, out); return out;
}
const TEXT_PICKS = [
  ['Cyphermage', 'lore', /^cypher lore$/i, 'Cypher Lore:', 'Cypherlord', 'Cypher lore'],
  ['Darechaser', 'deed', /^adrenaline deed$/i, 'Adrenaline Deed', 'Record Breaker', 'Adrenaline deed', { 'Impossible Speed': { on: [{ when: 'adrenaline', fx: n => `speed +${n >= 10 ? 30 : n >= 6 ? 20 : 10}` }] }, 'Untouchable': { on: [{ when: 'adrenaline', fx: 'AC dodge +1' }] } }],
  ['Envoy of Balance', 'endowment', /^endowment$/i, 'Endowment', 'Contravening Armament', 'Endowment'],
  ['Esoteric Knight', 'psychic', /^(psychic|physic) esoterica$/i, 'Psychic Esoterica', 'Ex-', 'Psychic esoterica'],
  ['Hidden Middle Sea Pirate', 'trick', /^pirate trick$/i, 'Pirate Talent', 'Advanced Tricks', 'Pirate trick', {}, () => classTextOptions('Hidden Middle Sea Pirate', 'Advanced Tricks', 'Ex-').map(r => Object.assign({}, r, { min: 6 }))],
  ['Master Chymist', 'mutagen', /^advanced mutagen$/i, 'Advanced Mutagen', 'Brutality', 'Advanced mutagen', { 'Dual Mind': { fx: 'will +2' }, 'Nimble': { on: [{ when: 'mutagen', fx: n => `AC natural +${halfLevel(n)}; cmd alchemical +${halfLevel(n)}; ${['Acrobatics', 'Disable Device', 'Escape Artist', 'Fly', 'Ride', 'Sleight of Hand', 'Stealth'].map(s => `skill:${s} alchemical +${halfLevel(n)}`).join('; ')}` }] }, 'Burly': { on: [{ when: 'mutagen', fx: n => `cmb alchemical +${halfLevel(n)}; cmd alchemical +${halfLevel(n)}; skill:Climb alchemical +${halfLevel(n)}; skill:Swim alchemical +${halfLevel(n)}` }] } }],
  ['Stalwart Defender', 'power', /^defensive power$/i, 'Defensive Powers', 'Uncanny Dodge', 'Defensive power', { 'Increased Damage Reduction': { vs: '—', on: [{ when: 'stance', fx: 'dr +1' }] } }],
  ['Hidden Consortium Agent', 'secret', /^agency secrets?$/i, 'Agency Secrets', 'Mask Alignment', 'Agency secret', { 'Bonus Feat': { feat: { names: ['Advanced Ranger Trap', 'Antagonize', 'Combat Expertise', 'Enforcer', 'Greater Dirty Trick', 'Improved Dirty Trick', 'Improved Whip Mastery', 'Intimidating Prowess', 'Learn Ranger Trap', 'Skill Focus (Intimidate)', 'Whip Mastery'], txt: 'feat of the agency secret list' } } }],
  ['Hidden Sun Goddess Anchorite', 'credence', /^credence$/i, 'Credence:', 'Bask in Radiance', 'Credence', { 'Dervish Dance': { feat: 'Dervish Dance' }, 'Shining Servants': { feat: 'Sunlight Summons' } }],
  ['Brewkeeper', 'harmful', /^harmful homebrew$/i, 'At 3rd level, the brewkeeper can select', 'Potion Master', 'Harmful homebrew'],
  ['Rose Warden', 'technique', /^insurgent technique$/i, 'Insurgent Technique', 'Liberated Mind', 'Insurgent technique'],
  ['Rose Warden', 'technique2', /^advanced insurgent technique$/i, 'Insurgent Technique', 'Liberated Mind', 'Insurgent technique (advanced allowed)', {}, () => classTextOptions('Rose Warden', 'Advanced Insurgent Technique', 'Obfuscate')],
  ['Runeguard', 'rune', /^virtuous rune$/i, 'Virtuous Rune', 'Rune Focus', 'Virtuous rune'],
  ['Sanguine Angel', 'discipline', /^tyrant.s discipline$/i, 'Tyrant', 'Armored Angel', "Tyrant's discipline"],
  ['Scar Seeker', 'scar', /^enduring scar$/i, 'Enduring Scar', 'Painful Purification', 'Enduring scar'],
  ['Tattooed Mystic', 'tattoo', /^mystic tattoo$/i, 'Mystic Tattoo', 'Magical Tattoo Artist', 'Mystic tattoo'],
  ['Hidden Elixir Land Alchemist', 'discovery', /^hidden elixir land discovery$/i, 'Hidden Elixir Land Discovery', 'Bombs', 'Hidden Elixir Land discovery', {}, () => { const l = ['bottled ooze', 'combine extracts', 'dilution', 'elixir of life', 'enhance potion', 'eternal potion', 'extend potion', 'healing touch', 'infusion', 'mummification', 'preserve organs', 'spontaneous healing']; return (COPT.get('alchemist-discoveries') || []).filter(r => l.includes(coptKey(r.n))); }, n => n + levelsIn('Alchemist')],
  ['Hidden Poisoners Guild Poisoner', 'trick', /^toxic trick$/i, 'Toxic Trick', 'Toxic Manufactory', 'Toxic trick'],
  ['Battle Herald', 'command', /^\d\w\w inspiring command\b/i, 'Issuing an inspiring command', 'Improved Leadership', 'Inspiring command'],
  ['Argent Dramaturge', 'flourish', /^dramaturgical flourish$/i, 'Dramaturgical Flourish', 'Ex-', 'Dramaturgical flourish'],
];
for (const [cls, id, re, start, end, label, rows, more, lv] of TEXT_PICKS)
  (PRESTIGE_CHOICES[cls] = PRESTIGE_CHOICES[cls] || []).push(Object.assign({ id, re, label, from: () => [...classTextOptions(cls, start, end, rows), ...(more ? more() : [])] }, lv && { lv }));

const addPick = (cls, ...specs) => (PRESTIGE_CHOICES[cls] = PRESTIGE_CHOICES[cls] || []).push(...specs);
// rogue talents given by other classes: advanced ones from the class level that opens them
const talentsFor = adv => s => ROGUE_TALENTS().filter(r => !isAdvanced(r) || (adv && s && adv(s.k)));
addPick('Shadowdancer', { id: 'talent', re: /^rogue talent$/i, from: talentsFor(() => levelsIn('Rogue') + levelsIn('Rogue (Unchained)') >= 10), lv: () => 20, label: 'Rogue talent' });
addPick('Hidden Twilight City Devil', { id: 'talent', re: /^council.s secret$/i, from: talentsFor(k => k >= 6), lv: () => 20, label: 'Rogue talent (council’s secret)' });
addPick('Brewkeeper', { id: 'helpful', re: /^helpful homebrew$/i, from: () => [['Extend Spell', 2], ['Tenacious Spell', 2], ['Empower Spell', 4], ['Fleeting Spell', 4], ['Silent Spell', 4], ['Maximize Spell', 6]].map(([n, min]) => ({ n, min, text: 'Metamagic effect you add to a spell, extract or draught for brew points (its level increase, minimum 1).' })), label: 'Helpful homebrew' });
addPick('Ritualist', { id: 'discovery', re: /^esoteric discovery$/i, from: () => skillRecs(null, () => ({ text: 'You can take 10 with this skill when casting an occult ritual, once per ritual.' })).map(({ n, text }) => ({ n, text })), label: 'Esoteric discovery: skill' });
addPick('Noble Scion', { id: 'region', at: 4, names: Object.keys(SCION_REGIONS), optional: true, label: 'Regional expertise: homeland', info: () => 'Your regional feats at 4th, 6th and 8th level come from this list or the general one.' });
addPick('Living Monolith', { id: 'stone', at: 1, names: ['Ka stone', 'Ib stone'], label: 'Soul stone', info: (R, n, v) => v === 'Ib stone' ? 'Spellcasting levels instead of the greater and master ka stone.' : 'Toughness as a bonus feat, and enlarge person on yourself.' });
addPick('Genie Binder', { id: 'mastery', at: 1, names: ['Spellcasting', 'Genie minion'], label: 'Genie mastery', info: (R, n, v) => v === 'Genie minion' ? 'An eidolon with the genie subtype.' : 'One more level of spellcasting at 3rd.' });
// Gray Corsair: what the gray boon gives at every even level follows the class picked at 1st
const FOCUS_CLASSES = ['Bard', 'Cleric', 'Fighter', 'Gunslinger', 'Inquisitor', 'Investigator', 'Magus', 'Mesmerist', 'Psychic', 'Rogue', 'Rogue (Unchained)', 'Swashbuckler', 'Sorcerer', 'Wizard'];
const focusText = n => /^(Fighter|Gunslinger|Swashbuckler)$/.test(n) ? 'A bonus combat feat at every even level.' : /^Rogue/.test(n) ? '+1d6 sneak attack at every even level.' : n === 'Investigator' ? '+1d6 studied strike at every even level.' : 'Spells as one more level of this class at every even level.';
addPick('Gray Corsair', { id: 'focus', at: 1, from: () => FOCUS_CLASSES.filter(c => D.classes[c] && levelsTaken(c) > 0).map(n => Object.assign({ n, text: focusText(n) }, /^Rogue/.test(n) && { fx: k => k >= 2 ? `sneak +${Math.floor(k / 2)}` : '' })), label: 'Gray focus' });
// Winter Witch: her levels stack with witch levels for hexes
const witchStack = k => k + levelsIn('Witch');
addPick('Winter Witch', { id: 'hex', at: n => Array.from({ length: n }, (_, i) => i + 1).filter(k => rowFeatures('Witch', witchStack(k), true).some(f => /^hex$/i.test(f))), grp: 'witch-hexes', lv: witchStack, label: 'Hex (witch and winter witch levels add up)' });
// Student of Perfection: the house decides which ki powers and bonus feats are open
const HOUSE_POWERS = { any: ['elemental fury', 'elemental burst|10', "genie's blade"], 'Unblinking Flame': ['furious defense', 'ki hurricane|4', 'sudden speed'], 'Unfolding Wind': ['high jump', 'ki range', 'wind jump'], 'Untwisting Iron': ['diamond body', 'diamond resilience|6', 'diamond soul|6'] };
function perfectionPowers() {
  const house = pickedFor('Student of Perfection', 'house')[0], own = classTextOptions('Student of Perfection', 'If he belongs to the Monastery of Untwisting Iron', 'Bonus Feat:').filter(r => !house || r.kind.includes(house) || /any/.test(r.kind));
  const named = Object.entries(HOUSE_POWERS).filter(([h]) => h === 'any' || !house || h === house).flatMap(([, l]) => l).map(x => x.split('|'));
  return [...own, ...(COPT.get('monk-unchained-ki-powers') || []).flatMap(r => { const x = named.find(([n]) => n === coptKey(r.n)); return x ? [Object.assign({}, r, { min: +x[1] || 1 })] : []; })];
}
addPick('Student of Perfection', { id: 'house', at: 1, names: ['Unblinking Flame', 'Unfolding Wind', 'Untwisting Iron'], label: 'House of Perfection' }, { id: 'ki', re: /^ki power$/i, from: perfectionPowers, lv: () => C.level, label: 'Ki power' });
addPick('Student of Perfection', { id: 'perfect', at: 10, opts: ABIL.map(a => [a, a]), label: 'Perfection: ability score', info: () => '+2 to this score (counted).' });
