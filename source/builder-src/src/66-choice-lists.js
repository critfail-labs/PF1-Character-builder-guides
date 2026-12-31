/* ---------- option lists that depend on another choice ----------
   Some picks are not a list of their own in the reference files: an oracle's revelations stand in the text of the mystery,
   an occultist's focus powers in the implement school, a shaman's hexes partly in the spirit. optionsInText() reads them
   from there. CLASS_CHOICES (66-class-choices.js) uses the functions below as its "from" and "fit". */
const OPTION_END = /^(Final Revelation|Sacred Implements|Spirit Animal)\b/;
const OPTION_HEAD = /^([A-Z][^:.(\n]{2,48}?)\s*(?:\((?:Ex|Su|Sp)[^)]*\))?:\s/;
const TEXT_OPTIONS = new WeakMap(); // record -> options, read once
const TEXT_OPTION_RULES = []; // (heading, option) => adds what the option changes (66-option-effects.js)
/** The options after "<heading>:" in a record's text: [{ n, text, min?, of }]. */
function optionsInText(rec, heading) {
  if (TEXT_OPTIONS.has(rec)) return TEXT_OPTIONS.get(rec);
  const out = [], text = String(rec.text || ''), at = text.indexOf(heading + ':');
  for (const p of at < 0 ? [] : text.slice(at).split(/\n\n/).slice(1)) {
    if (OPTION_END.test(p)) break;
    const m = OPTION_HEAD.exec(p);
    if (m) out.push({ n: m[1].trim(), text: p.slice(m[0].length), of: rec.n }); else if (out.length) out[out.length - 1].text += '\n\n' + p;
  }
  for (const o of out) { const m = /\bmust (?:be|have)\b[^.]*?\b(\d+)(?:st|nd|rd|th)[ -]level/i.exec(o.text) || /\b(\d+)(?:st|nd|rd|th)[ -]level\b[^.]*\bbefore (?:select|tak|choos)/i.exec(o.text); if (m && +m[1] > 1) o.min = +m[1]; }
  for (const o of out) for (const f of TEXT_OPTION_RULES) f(heading, o);
  TEXT_OPTIONS.set(rec, out); return out;
}
const optionNamed = (grp, n) => n ? (COPT.get(grp) || []).find(r => coptKey(r.n) === coptKey(n)) : null;
/** What a class picked for one of its choices up to class level k, in level order. */
const pickedFor = (cls, id, k = 20) => Object.entries(((C.choices || {})[cls] || {})[id] || {}).filter(([key, v]) => v && parseInt(key, 10) <= k)
  .sort((a, b) => parseInt(a[0], 10) - parseInt(b[0], 10) || a[0].length - b[0].length).map(([, v]) => v);
/** Order of the Star, from cavalier 2: half the cavalier levels count for the effects (dice and DC, not uses) of channel energy and lay on hands. */
const starLevels = () => ['Cavalier', 'Samurai'].reduce((t, c) => t + (levelsIn(c) >= 2 && pickedFor(c, 'order')[0] === 'Order of the Star' ? Math.floor(levelsIn(c) / 2) : 0), 0);
/** The bloodrager bloodline of an eldritch scion, or ''. A bloodline from another class must be the same one (Advanced Class Guide). */
const scionBlood = () => hasArch('Eldritch Scion') && levelsIn('Magus') ? S(pickedFor('Magus', 'bloodline')[0]).replace(/ \(.*$/, '') : '';
/** The bloodlines of other classes that don't fit the scion's: [[class, bloodline]]. */
const scionClash = () => { const own = scionBlood(), plain = n => lc(n).replace(/ bloodline$| \(.*$/g, '').trim(); return !own ? [] : [['Sorcerer', levelsIn('Sorcerer') ? C.bloodline : ''], ['Bloodrager', pickedFor('Bloodrager', 'bloodline')[0]]].filter(([c, b]) => b && levelsIn(c) && plain(b) !== plain(own)); };
const revelations = () => { const m = optionNamed('oracle-mysteries', pickedFor('Oracle', 'mystery')[0]); return [...(m ? optionsInText(m, 'Revelations') : []), ...(hasArch('Dual-Cursed Oracle') ? DUAL_REVELATIONS : [])]; };
const DUAL_REVELATIONS = [{ n: 'Misfortune', text: 'Immediate action: a creature within 30 feet rerolls a d20 it has just rolled, before the result is known, and takes the second roll. Each creature once a day.' }, { n: 'Fortune', min: 5, text: 'Immediate action: reroll a d20 you have just rolled, before the result is known, and take the second roll. Once a day at 5th level, one more time for every six levels after.' }];
/** Implement schools in the order a guide's plan names them ("Necromancy and illusion at 1st; conjuration at 2nd"): the slot's turn by level. */
function planSchool(part, s) {
  const short = n => n.replace(/ Implements$/, ''), all = (COPT.get('occultist-implements') || []).map(r => r.n), text = part('^schools?|^implements?'), order = namesIn(text, all.map(short)).map(n => all.find(x => short(x) === n));
  const turn = choiceSlots(s.cls, levelsIn(s.cls)).filter(x => x.sp.id === s.sp.id).sort((a, b) => a.k - b.k).findIndex(x => x.path === s.path); return order[turn] || null;
}
/** Focus powers of the implement schools picked up to a level: an occultist's, or those an archetype gives another class. */
const focusPowersOf = (cls, id) => s => [...new Set(pickedFor(cls, id, s ? s.k : 20))].flatMap(n => { const r = optionNamed('occultist-implements', n); return r ? optionsInText(r, 'Focus Powers') : []; });
const focusPowers = focusPowersOf('Occultist', 'impl');
/** Hexes a wandering hex may be: those of the shaman's own spirit and of the wandering spirit, not the general ones. */
const spiritHexes = names => names.map(n => optionNamed('shaman-spirits', n)).filter(Boolean).flatMap(sp => optionsInText(sp, 'Hexes'));
const wanderingHexes = () => spiritHexes([pickedFor('Shaman', 'spirit')[0], pickedFor('Shaman', 'wspirit')[0]]);
/** Extra Hex gives a shaman a hex of her own spirit only. */
const ownSpiritHexes = () => spiritHexes(pickedFor('Shaman', 'spirit').slice(0, 1));
/** An unsworn shaman's minor spirits: any shaman or witch hex that is no major or grand one, from 2nd level on also one of the day's wandering spirits. */
const minorSpiritHexes = s => [...(COPT.get('shaman-hexes') || []), ...(COPT.get('witch-hexes') || []).filter(r => (r.min || 1) < 10 && !optionNamed('shaman-hexes', r.n)), ...(s && s.k >= 2 ? spiritHexes(pickedFor('Shaman', 'wspirit', s.k)) : [])];
const shamanHexes = () => [...ownSpiritHexes(), ...(COPT.get('shaman-hexes') || [])];
/** An inquisitor takes a domain of the deity (not a subdomain by the class text's list) or an inquisition instead. */
const inquisitorDomains = () => { const rules = domainRules('Inquisitor'); return [...(COPT.get('inquisitor-inquisitions') || []), ...(D.domains || []).filter(r => r.grp === 'cleric-domains' || rules.length)].filter(r => domainFits('Inquisitor', r, rules)); }; // what an archetype allows: 36-archetype-bonds.js
const planDomain = part => { const names = inquisitorDomains().map(r => r.n), short = n => n.replace(/ (Domain|Inquisition)$/, ''), hit = namesIn(part('domain|inquisition'), names.map(short))[0]; return hit && names.find(n => short(n) === hit); };
/** Occultist archetypes that begin with one school, not two: [archetype, that school ('' any), class levels without a new one]. */
const ONE_SCHOOL = [['Battle Host', '', [6]], ['Necroccultist', 'Necromancy Implements', [14]], ['Planar Harmonizer', 'Conjuration Implements', [14]], ['Secret Broker', 'Divination Implements', []], ['Reliquarian', '', []]];
const noImplement = s => ONE_SCHOOL.some(([arch, , none]) => hasArch(arch) && (s.key === '1_2' || none.includes(s.k)));
const firstSchoolFits = (rec, s) => !(s && s.k === 1) || ONE_SCHOOL.every(([arch, school]) => !school || !hasArch(arch) || rec.n === school);
/** The legend a plan's medium channels: the first one its "Legends" entry names, else its first feat for one. */
const planLegend = part => { const names = (COPT.get('medium-spirits') || []).map(r => r.n), feat = /Spirit Focus \((\w+)\)/i.exec(part.levels); return namesIn(part('^legends?|^spirits?$'), names)[0] || (feat && names.find(n => lc(n) === lc(feat[1]))) || null; };
/** A panoply (Mage's Paraphernalia...) needs every implement school its "Implements:" line names. */
function panoplyFits(rec, s) {
  if (/ Implements$/.test(rec.n)) return true;
  const known = pickedFor('Occultist', 'impl', s.k).map(lc), line = (/\nImplements: ([^\n]+)/.exec(rec.text || '') || ['', ''])[1];
  return [...line.matchAll(/\((\w+)\)/g)].every(m => known.some(n => n.startsWith(lc(m[1]))));
}
/** An unchained eidolon's subtype says which base forms it may have ("Base Form: Biped, quadruped..."). */
function eidolonFormFits(rec) {
  const sub = optionNamed('eidolon-unchained-subtypes', pickedFor('Summoner (Unchained)', 'sub')[0]), line = sub && /Base Forms?:?\s*([^\n]+)/i.exec(sub.text || '');
  return !line || new RegExp('\\b' + rec.n.split(' ')[0], 'i').test(line[1]);
}
/** An archetype may fix the subtype, and one subtype (Fey) comes only from an archetype: sub in PET_ARCH (75-pet-calc.js). */
function eidolonAlignFits(rec) {
  const line = /^Alignment: ([^.\n]+)/m.exec(rec.text || ''), a = C.alignment; if (hasArch('Soulbound Summoner') || hasArch('Construct Caller')) return true; // it has the summoner's alignment, or any
  if (!line || !a || /^(any|varies)$/i.test(line[1])) return true;
  return ['LG', 'NG', 'CG', 'LN', 'N', 'CN', 'LE', 'NE', 'CE'].some(x => alignSteps(a, x) <= 1 && alignFits(line[1], x) !== false); // "within one alignment step of the summoner"
}
function eidolonSubtypeFits(rec) {
  const fixed = petArchs('Summoner (Unchained)').map(a => a.sub).find(Boolean), few = petArchs('Summoner (Unchained)').map(a => a.subs).find(Boolean);
  if (!eidolonAlignFits(rec) || (few && !few.includes(rec.n))) return false;
  return fixed ? rec.n === fixed : !Object.values(PET_ARCH).some(a => a.ownSub && a.sub === rec.n);
}
/** An anointing takes the place of a major hex, for a witch with the transformation patron (Arcane Anthology). */
const witchHexFits = (rec, s) => rec.grp !== 'alchemist-annointings' || (s.k >= 10 && coptKey(pickedFor('Witch', 'patron')[0] || '') === 'transformation');
/* Witch patrons. A wyrm witch has six of its own (Legacy of Dragons) and may take no others. */
const patronRec = (n, spells) => ({ n, sp: Object.fromEntries(spells.split(', ').map((s, i) => [i + 1, s.replace(/; /, ', ')])), holds: true, text: spells.split(', ').map((s, i) => `${2 * (i + 1)}${i ? 'th' : 'nd'}: ${lc(s).replace(/; /, ', ')}`).join(', ') + '.' });
const WYRM_PATRONS = [
  patronRec('Chromatic', 'Cause Fear, Hold Person, Suggestion, Aura of Doom, Dominate Person, Geas/Quest, Hold Person; Mass, Frightful Aspect, Overwhelming Presence'),
  patronRec('Esoteric', 'Memory Lapse, Psychic Reading, Nondetection, Hypercognition, Mind Probe, Telepathy, Insanity, Screen, Bilocation'),
  patronRec('Imperial', 'Endure Elements, Gust of Wind, Hydraulic Torrent, Obsidian Flow, Fickle Winds, Move Earth, Reverse Gravity, Wall of Lava, World Wave'),
  patronRec('Metallic', 'Protection from Evil, Weapon of Awe, Heroism, Dispel Evil, Commune, Heroism; Greater, Limited Wish, Holy Aura, Miracle'),
  patronRec('Outer', 'Deja Vu, Darkness, Blink, Black Tentacles, Mindwipe, Shadow Walk, Lunar Veil, Orb of the Void, Weird'),
  patronRec('Primal', 'Burning Hands, Elemental Touch, Elemental Aura, Planar Adaptation, Elemental Body II, Chain Lightning, Vortex, Polar Ray, Fiery Body'),
];
const witchPatrons = () => hasArch('Wyrm Witch') ? WYRM_PATRONS : COPT.get('witch-patrons') || [];
/* A bonded witch's item casts one of its spells once a day; it learns one at every even witch level (Advanced Race Guide). */
const BONDED_ITEMS = [
  ['Amulet', ['stone fist', "bear's endurance", 'burst of speed', 'mnemonic enhancer', 'stoneskin', 'monstrous physique IV', 'firebrand', 'iron body', 'overwhelming presence']],
  ['Ring', ['shield', 'ablative barrier', 'protection from energy', 'nondetection', 'life bubble', 'resinous skin', 'antimagic field', 'deflection', 'spell immunity']],
  ['Staff', ['shillelagh', 'warp wood', 'plant growth', 'arboreal hammer', 'passwall', 'move earth', 'changestaff', 'control plants', 'wooden phalanx']],
  ['Wand', ['magic missile', 'knock', 'fireball', 'restoration', 'maximized scorching ray', "mass bull's strength", 'greater restoration', 'empowered and maximized fireball', 'empowered and maximized fire shield']],
  ['Weapon', ['warding weapon', 'versatile weapon', 'greater magic weapon', 'telekinetic charge', 'energy siege shot', 'blade barrier', 'arcane cannon', 'earthquake', 'ride the lightning']],
].map(([n, spells]) => ({ n, spells }));
const bondedSpells = (item, n) => { const r = BONDED_ITEMS.find(x => coptKey(x.n) === coptKey(item || '')); return r ? r.spells.slice(0, Math.floor(n / 2)) : []; };
const bondedSpellsText = (item, n) => { const l = bondedSpells(item, n); return !item ? 'It holds your spells instead of a familiar.' : l.length ? `Once a day, cast one of: ${esc(l.join(', '))}. No metamagic.` : 'From 2nd level it casts a spell once a day.'; };
function bondedResource(n) {
  const item = hasArch('Bonded Witch') ? pickedFor('Witch', 'item')[0] : '', l = bondedSpells(item, n);
  return l.length ? [{ key: 'bonded', n: 'Bonded ' + lc(item), v: 1, unit: 'times', note: 'one of ' + l.join(', ') }] : [];
}
