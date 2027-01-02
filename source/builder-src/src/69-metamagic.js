/* ---------- metamagic ----------
   A prepared spell carries its metamagic in the brackets after its name, as guides write it: "Entangle (extended)",
   "Fireball (empowered, heightened +1)". metaOf() reads that, metaName() writes it. Everything that knows spells by name (sheet,
   exports, tactics) goes on working, since spellParts() (00-core.js) keeps the brackets apart as the tag.

   METAMAGIC: feat | the word in the brackets | how many levels higher the slot is | what it does, in short (the feat's text says the rest)
   metaLevels() is what a spell costs more, with what makes it cheaper: Magical Lineage, Wayang Spellhunter, Spell Perfection. */
const METAMAGIC = `Apocalyptic Spell|apocalyptic|1
Aquatic Spell|aquatic|1
Ascendant Spell|ascendant|5
Authoritative Spell|authoritative|2
Benthic Spell|benthic|1
Blissful Spell|blissful|1
Bouncing Spell|bouncing|1
Brackish Spell|brackish|0
Brisk Spell|brisk|0
Burning Spell|burning|2
Centered Spell|centered|0
Cherry Blossom Spell|cherry blossom|3
Coaxing Spell|coaxing|2
Concussive Spell|concussive|2
Conditional Spell|conditional|1
Consecrate Spell|consecrated|2
Contagious Spell|contagious|2
Contingent Spell|contingent|2
Crypt Spell|crypt|1
Dazing Spell|dazing|3|whoever it damages is dazed for rounds equal to its own level
Delayed Spell|delayed|1
Disruptive Spell|disruptive|1
Echoing Spell|echoing|3|can be cast a second time that day
Eclipsed Spell|eclipsed|0
Ectoplasmic Spell|ectoplasmic|1|works fully on incorporeal and ethereal creatures
Elemental Spell|elemental|1|its damage is of your element
Empower Spell|empowered|2|half again as much on its dice
Encouraging Spell|encouraging|1
Enlarge Spell|enlarged|1|twice the range
Extend Spell|extended|1|lasts twice as long
Familiar Spell|familiar|3
Fearsome Spell|fearsome|2
Flaring Spell|flaring|1
Fleeting Spell|fleeting|0
Focused Spell|focused|1
Furious Spell|furious|1
Heighten Spell|heightened|1|counts as a spell of the higher level, save DC included
Intensified Spell|intensified|1|up to 5 more damage dice
Intuitive Spell|intuitive|1
Jinxed Spell|jinxed|1
Latent Curse|latent curse|1
Lingering Spell|lingering|1|an instantaneous area stays until your next turn
Logical Spell|logical|1
Maximize Spell|maximized|3|all its dice at their highest
Merciful Spell|merciful|0|its damage is nonlethal
Murky Spell|murky|0
Persistent Spell|persistent|2|a target that saves must save again
Piercing Spell|piercing|1
Quicken Spell|quickened|4|cast as a swift action
Reach Spell|reach|1|range one step longer
Rime Spell|rime|1
Scarring Spell|scarring|1
Scouting Summons|scouting summons|2
Seeking Spell|seeking|2
Selective Spell|selective|1|leaves out targets you choose
Shadow Grasp|shadow grasp|1
Sickening Spell|sickening|2
Silent Spell|silent|1|no verbal components
Snuffing Spell|snuffing|2
Solar Spell|solar|1
Solid Shadows|solid shadows|1
Stable Spell|stable|1
Steam Spell|steam|0
Still Spell|stilled|1|no somatic components
Studied Spell|studied|2
Stygian Spell|stygian|2
Stylized Spell|stylized|1
Tenacious Spell|tenacious|1
Tenebrous Spell|tenebrous|1
Thanatopic Spell|thanatopic|2
Threatening Illusion|threatening|1
Threnodic Spell|threnodic|2
Thundering Spell|thundering|2
Toppling Spell|toppling|1
Toxic Spell|toxic|1
Traumatic Spell|traumatic|2
Trick Spell|trick|1
Tumultuous Spell|tumultuous|1
Umbral Spell|umbral|2
Ursurping Spell|usurping|1
Vast Spell|vast|1
Verdant Spell|verdant|2
Widen Spell|widened|3|its area is twice as wide
Yai-Mimic Spell|yai-mimic|3`.split('\n').map(l => { const [feat, word, up, says = ''] = l.split('|'); return { feat, word, up: +up, says, short: feat.replace(/ Spell$/, '') }; });
const META_WORD = new Map(METAMAGIC.flatMap(m => [[lc(m.short), m], [m.word, m]])); // "extend" and "extended"
const HEIGHTEN = META_WORD.get('heightened');

/** The metamagic in a spell's tag: { meta: [{ ...row, up }], rest: brackets that aren't metamagic }. Heighten has its own number of levels. */
function metaOf(tag) {
  const meta = []; let rest = '';
  for (const [whole, inside] of String(tag || '').matchAll(/\s*\(([^()]*)\)/g)) {
    const words = inside.split(/\s*[,;+](?!\d)\s*|\s+and\s+/).map(w => /^(.*?)(?:\s*\+?(\d))?$/.exec(lc(w.trim()))), rows = words.map(([, w, n]) => { const m = META_WORD.get(w); return m && (!n || m === HEIGHTEN) ? { ...m, up: n ? +n : m.up } : null; });
    if (rows.every(Boolean)) meta.push(...rows); else rest += whole;
  }
  return { meta, rest };
}
const metaName = (base, meta, rest = '') => base + rest + (meta.length ? ` (${meta.map(m => m.word + (m.feat === HEIGHTEN.feat ? ' +' + m.up : '')).join(', ')})` : '');
/** The metamagic feats the character has. */
const metaFeats = () => framed('metaFeats', () => { const have = new Set(chosenFeats().flatMap(f => [lc(f.n), lc(f.n.replace(/\s*\(.*\)$/, ''))])); return METAMAGIC.filter(m => have.has(lc(m.feat))); });

/** Traits and feats that make metamagic on one spell cheaper: [{ n, sp, free }]; free: one metamagic costs nothing at all. */
function metaCuts() {
  return framed('metaCuts', () => [
    ...(C.traits || []).filter(t => (traitSpellRule(t) || {}).meta).flatMap(t => traitSpells(t).map(n => ({ n: t.n, sp: n, top: traitSpellRule(t).top }))),
    ...chosenFeats().filter(f => /^Spell Perfection\b/i.test(f.n)).map(f => ({ n: 'Spell Perfection', sp: (spellNamed(featParam(f.n)) || {}).n, free: true })),
  ]);
}
/** How many levels higher the slot must be: { up, by: names of what made it cheaper }. base: the spell's own level. */
function metaLevels(sp, meta, base) {
  let up = meta.reduce((n, m) => n + m.up, 0); const by = []; if (!up || !sp) return { up, by };
  const cuts = metaCuts().filter(c => c.sp === sp.n && !(c.top && base > c.top)), free = cuts.find(c => c.free), most = Math.max(...meta.map(m => m.up));
  if (free && base + up <= 9) { up -= most; by.push(free.n); }
  for (const c of cuts) if (!c.free && up > 0) { up--; by.push(c.n); }
  return { up, by };
}
/** Why a metamagic feat does nothing for a spell, as far as its entry tells, or ''. */
function metaMisfit(m, sp) {
  if (!sp) return ''; const dur = lc(sp.dur || ''), rng = lc(sp.rng || ''), text = S(sp.text), parts = (/\nComponents ([^\n]+)/.exec(text) || [])[1], area = /\nArea /.test(text) || /\nEffect [^\n]*(spread|emanation|burst|radius)/.test(text);
  switch (m.word) {
    case 'extended': return /^(instantaneous|permanent|concentration)\b/.test(dur) && !/\+|\bor\b|plus|up to/.test(dur) ? `its duration is ${dur}` : '';
    case 'enlarged': return rng && !/close|medium|long/.test(rng) ? `its range is ${rng}` : '';
    case 'reach': return rng && !/touch|close|medium/.test(rng) ? `its range is ${rng}` : '';
    case 'quickened': return /minute|hour|day|\b([2-9]|\d\d) rounds/.test(lc(sp.ct || '')) ? `it takes ${lc(sp.ct)} to cast` : '';
    case 'silent': return parts && !/\bV\b/.test(parts) ? 'it has no verbal component' : '';
    case 'stilled': return parts && !/\bS\b/.test(parts) ? 'it has no somatic component' : '';
    case 'persistent': return !sp.save || /^none/i.test(sp.save) ? 'it has no saving throw' : '';
    case 'empowered': case 'maximized': return text && !/\bd\d|\dd\d/.test(text) ? 'nothing in it is rolled' : '';
    case 'intensified': case 'dazing': return text && !/\bdamage\b/i.test(text) ? 'it deals no damage' : '';
    case 'widened': return text && !area ? 'it has no area' : '';
  }
  return '';
}
/** "extended: lasts twice as long; quickened: cast as a swift action" */
const metaSays = meta => meta.map(m => m.word + (m.says ? `: ${m.says}` : '')).join('; ');
