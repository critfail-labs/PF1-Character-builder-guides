/* ---------- quick picks: fills the class choices still open ----------
   Used by Quick build and by "Fill the open choices for me" on the Class tab. For every open pick, in level order:
     0. what PLAN_PICKS names for it (54-plan-picks.js);
     1. what the build path names for it, in the order the path takes them;
     2. the guide's best rated option;   3. QUICK_FIRST below;   4. the first option on the list.
   Only options the pick may take count (level, element, mystery... choiceOptions, 66-class-choices.js), never one the
   character already has or whose own requirements aren't met (optionReady). Nothing already chosen is changed.
   quickPicks() returns what it chose, [{ label, n }], so the page can say so. */
const QUICK_FIRST = {
  // a street magician's spells, the highest first: a slot takes the best its level allows
  smMagic: ['Teleport', 'Dimension Door', 'Invisibility, Greater', 'Displacement', 'Haste', 'Scorching Ray', 'Mirror Image', 'Invisibility', 'Vanish', 'Color Spray', 'Shield', 'Silent Image', 'Detect Magic', 'Mage Hand', 'Daze'],
  familiar: ['Compsognathus dinosaur', 'Raven', 'Cat'], animal: ['Raven', 'Cat'], comp: ['Wolf'], mount: ['Horse', 'Pony'], order: ['Order of the Sword'], bond: ['Weapon'], boon: ['Weapon bond'],
  fe: ['Humanoid (human)', 'Undead', 'Outsider (evil)', 'Magical beast', 'Aberration'], ftr: ['Urban', 'Underground', 'Forest', 'Mountain', 'Plains'],
  wt: ['Blades, Heavy', 'Bows', 'Close', 'Thrown'], vp: ['Perform (oratory)', 'Perform (sing)', 'Perform (dance)', 'Perform (comedy)', 'Perform (act)'],
  finesse: ['Rapier', 'Dagger', 'Short sword'], edge: ['Stealth', 'Acrobatics', 'Perception', 'Disable Device'],
  // legendary samurai
  tech: ['Nightmare Slash', 'Bloody Slash', 'Ranged Cut', 'Forceful Slash', 'Hindering Slash', 'Tornado Cut', 'Soul Slash', 'Death Slash', 'Armor-rending Slash', 'Lethargy Slash', 'Bullet Slash'], grace: ['Social Grace', 'Loyal Aid', 'Celebrity Discount', 'Safe House', 'Triumphant Return', 'Gossip Collector', 'Instant Recognition'],
  mind: ['Perception', 'Sense Motive', 'Knowledge (history)'], magic: ['Ranger'], cantrip: ['Guidance', 'Detect Magic', 'Light', 'Read Magic'], weapon: ['Katana', 'Longsword'], exotic: ['Naginata', 'Nodachi', 'Tetsubo', 'Wakizashi', 'Bastard sword'], blade: ['Katana'], rage: ['Superstition', 'Reckless Abandon'], element: ['Air'],
  aspect: ['Bull', 'Bear', 'Tiger', 'Snake', 'Falcon'], wild: [],
  evo: ['Claws', 'Bite', 'Improved Natural Armor', 'Large', 'Ability Increase', 'Reach', 'Improved Damage', 'Energy Attacks', 'Magic Attacks', 'Scent', 'Resistance', 'Climb', 'Swim', 'Skilled', 'Push', 'Pull'],
  petSkills: ['Perception', 'Stealth', 'Acrobatics', 'Sense Motive', 'Climb', 'Intimidate', 'Escape Artist', 'Swim', 'Bluff', 'Survival'],
  pet: ['Power Attack', 'Improved Natural Armor', 'Toughness', 'Dodge', 'Iron Will', 'Combat Reflexes', 'Improved Initiative', 'Lightning Reflexes'],
};
// kinds of rated entries that are not class options, so a feat's stars never decide a talent of the same name
const NOT_OPTIONS = new Set(['feat', 'spell', 'item', 'race', 'trait', 'archetype', 'prestige', 'multiclass', 'role', 'feature', 'capstone', 'skill', 'companion-feat', 'companion-archetype', 'firearm', 'ammo']);
const optionStars = () => { const m = new Map(); for (const x of RLIST) if (!NOT_OPTIONS.has(x.kind)) { const r = rnum(rating(x.kind, x.n)), k = planName(x.n); if (r > (m.get(k) || 0)) m.set(k, r); } return m; };
const spellStars = () => new Map(RLIST.filter(x => x.kind === 'spell').map(x => [planName(normSpellName(x.n)), rnum(rating('spell', x.n))]));
const GRADE = '(lesser|greater|improved)';
/** An option's name as plans write it: "transmutation" for "Transmutation Implements", "lesser beast totem" for "Beast Totem, Lesser". */
const planName = n => coptKey(n).replace(/[*]/g, '').replace(new RegExp(`^(.+), ${GRADE}\\b`), '$2 $1').replace(/’/g, "'").replace(/ \(unchained\)$/, '').replace(/ (implements|bloodline|spirit|inquisition|dinosaur|blessing)$/, '').trim();

/** Every option a text names, in reading order. namesIn (12-classes.js) sees only the first mention of a name, so it
    misses "beast totem" after "lesser beast totem". names are planName texts. */
function namesInOrder(text, names) {
  if (!names.length) return [];
  const t = lc(text).replace(/’/g, "'").replace(new RegExp(`([\\w ']+), ${GRADE}(?=[,.;)]|$)`, 'g'), ' $2 $1').replace(/ +/g, ' ');
  const any = [...names].sort((a, b) => b.length - a.length).map(n => n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|');
  return [...new Set([...t.matchAll(new RegExp(`(?<![a-z0-9])(?:${any})(?![a-z0-9])`, 'g'))].map(m => m[0]))];
}

/** Does a text name a short option (Fey, War, Sun), which is also a plain word? Only alone or with what it is after it. */
function namedInFull(text, n) { return lc(text).trim() === n || lc(text).includes(`(${n})`) || new RegExp(`(?<![a-z])${n} (?:blood|bloodline|domain|mystery|school|spirit|element|familiar)(?![a-z])|familiar:? \\(?(?:an? )?${n}(?![a-z])`, 'i').test(text) || new RegExp(`(?:^|, |; |aspect: )${n} ?\\((?:at )?\\d+(?:st|nd|rd|th)|aspect: ${n}(?![a-z])`, 'i').test(text); }

/** The followed build path as part("label") texts, like fromBuildPath makes: levels first where order matters. */
function planParts() {
  const fp = focusPath(), bp = fp && fp.bp, build = (bp && bp.build) || [];
  const part = re => build.filter(x => new RegExp(re, 'i').test(x.what)).map(x => x.text).join(' ');
  part.levels = ((bp && bp.levels) || []).map(l => l.text).join('; ');
  part.rest = build.filter(x => !/^(race|scores|abilit|traits?|feats?|spells|key spells|gear|skills?|archetype|extra )/i.test(x.what)).map(x => x.text).join(' ; ');
  return part;
}
/** Whether an option's own requirements hold: options of the same list it names must be in "have", ability scores must be
    high enough, and "only a stalker can select" needs that pick in "others" (all picks of the class). Levels are checked
    by choiceOptions. Anything else it asks for (a race, a feat, an alignment) counts as not met: nobody can say here. */
function optionReady(rec, have, group, others = have) {
  const plans = group.map(r => planName(r.n)), owned = new Set(have.map(planName)), asks = [];
  if (rec.holds) return true; // its text is about the options inside it
  if (rec.pre) asks.push(rec.pre);
  for (const s of String(rec.text || '').split(/(?<=\.)\s+|\n/)) if (/\bmust\b.*\b(?:to|before)\b.{0,16}\b(?:select|tak|choos|learn|pick)|\b[Oo]nly an? .* can (?:select|take|choose)|\bonly available to\b|^(?:Prerequisites?|Requirements?):|\bmust (?:have|possess) the\b/.test(s) && !/^The linked spell must\b/.test(s)) asks.push(s); // a phrenic amplification says what spell it goes with
  return asks.every(s => s.replace(/^(?:Prerequisites?|Requirements?):\s*/, '').split(/;|, and | and (?=must)/).every(part => {
    const named = namesInOrder(part, plans).filter(n => n !== planName(rec.n));
    if (named.length) return / or /.test(part) ? named.some(n => owned.has(n)) : named.every(n => owned.has(n));
    const rest = part.replace(/\b(?:be )?(?:at least )?(?:an? )?(?:level )?\d+(?:st|nd|rd|th)(?:[ -]level)?(?: or higher)?/gi, '');
    const score = /\b(strength|dexterity|constitution|intelligence|wisdom|charisma)\b[^.]*?\b(\d+)\b/i.exec(part);
    if (score) return ((R && R.abil && R.abil[score[1].slice(0, 3)[0].toUpperCase() + score[1].slice(1, 3).toLowerCase()]) || { total: 10 }).total >= +score[2];
    const only = /^\s*only an? (\w+)/i.exec(rest); if (only && others.some(n => planName(n) === lc(only[1]))) return true;
    if (/^[^.]*\bmust\b[^.]*\.?\s*$/.test(rest) && !/\b(have|possess|worship|good|evil|lawful|chaotic|race|member|able to|proficient)\b/i.test(rest)) return true;
    if (/^\s*(?:summoner(?: level)?|medium size)\s*\.?\s*$/i.test(rest.replace(/\([^)]*\)/g, ''))) return true; // the level is checked already, and an eidolon starts Medium
    if (/base form|subtype/i.test(rest)) return have.some(n => new RegExp('\\b' + planName(n).replace(/[^\w ].*/, '') + '\\b', 'i').test(rest));
    const words = have.map(planName); return rec.pre ? part.split(/,\s*/).every(p => p.split(/ or /).some(x => words.includes(planName(x)))) : false;
  }));
}
/** An option that can be taken again ("This talent can be selected multiple times"): how often the plan's texts name it. */
const TAKEN_AGAIN = /\b(?:select|tak|chos)\w* (?:this (?:talent|trick|discovery|power|\w+ talent) )?(?:multiple times|more than once|up to (?:twice|\w+ times))/i;
const timesNamed = (n, plan) => Math.max(0, ...plan.map(t => (lc(t).match(new RegExp(`(?<![a-z])${n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![a-z])`, 'g')) || []).length));
/** Options that need a feature the archetypes gave up, or that the class has already: legal or not, they do nothing. [what they are, () => gone] */
const traded = f => !!replacedBy(f), sneakLeft = () => levelsIn('Rogue') + levelsIn('Rogue (Unchained)') + levelsIn('Ninja') > 0 && !traded('sneak attack') || (levelsIn('Slayer') > 2 && !traded('sneak attack'));
const IDLE_OPTIONS = [
  [r => /\*$/.test(r.n) && !/\bbombs?\b/i.test(S(r.text)) || /^(Bleeding Attack|Slow Reactions|Deadly Range|Powerful Sneak|Deadly Sneak|Double Debilitation|Crippling Strike|Dispelling Attack)$/.test(optionName(r.n)), () => heldClasses().some(([c]) => /^(Rogue|Rogue \(Unchained\)|Slayer|Ninja)$/.test(c)) && !sneakLeft()],
  [r => /^(Blood Reader|Studied Ally|Assassinate)$/.test(optionName(r.n)), () => levelsIn('Slayer') > 0 && traded('studied target')],
  [r => /^(Diamond Body|Diamond Soul|Quivering Palm|Empty Body|Wholeness of Body|Abundant Step)$/.test(optionName(r.n)), r => traded(lc(optionName(r.n)))],
  [r => optionName(r.n) === 'Increased Damage Reduction', () => traded('damage reduction')],
  [r => optionName(r.n) === 'Mutagen', () => levelsIn('Alchemist') > 0], [r => optionName(r.n) === 'Cognatogen', () => hasArch('Mindchemist')], [r => /^(Feral|Greater|Grand|Infuse) mutagen$/i.test(optionName(r.n)), () => hasArch('Mindchemist')], // it brews no mutagens
  [r => /\b(mutagen|cognatogen)$/i.test(optionName(r.n)), () => hasArch('Mixologist')], // "can't ever gain a mutagen"
  [r => /^Precise bombs$/i.test(optionName(r.n)), () => hasArch('Grenadier')], [r => optionName(r.n) === 'Familiar', () => hasArch('Unlettered Arcanist')], [r => r.kinds && r.ranks > C.level, () => true],
];
const optionName = n => String(n).replace(/\s*\((Ex|Su|Sp)[^)]*\)|\*/g, '').trim(), optionIdle = r => IDLE_OPTIONS.some(([is, when]) => is(r) && when(r));
/** The best of a list for one pick: { have, told (names the plan's entry has for it), plan (texts in order), first (names), group } -> record or null. */
function bestOption(recs, { have = [], told = [], plan = [], first = [], group = recs, stars = new Map(), repeat = false, others = have }) {
  const useful = recs.filter(r => !optionIdle(r)); if (useful.length) recs = useful;
  const said = firstPlanned(told, recs, have); if (said) return said;
  const had = have.map(planName), again = r => { const n = planName(r.n); return TAKEN_AGAIN.test(S(r.text)) && timesNamed(n, plan) > had.filter(x => x === n).length; }, free = recs.filter(r => repeat || !had.includes(planName(r.n)) || again(r));
  const at = new Map(); let i = 0;
  const names = [...new Set(recs.map(r => planName(r.n)))], long = names.filter(n => n.length > 3), short = names.filter(n => n.length <= 3);
  const where = (t, n) => lc(t).search(new RegExp(`(?<![a-z])${n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![a-z])`));
  for (const t of plan) for (const n of (tiny => tiny.length ? [...namesInOrder(t, long), ...tiny].sort((a, b) => where(t, a) - where(t, b)) : namesInOrder(t, long))(short.filter(n => namedInFull(t, n)))) if (!at.has(n)) at.set(n, i++);
  const f = new Map(first.map((n, j) => [planName(n), j])), score = r => { const n = planName(r.n); return at.has(n) ? at.get(n) : 1e4 - (stars.get(n) || 0) * 1e3 + (f.has(n) ? f.get(n) : 500); };
  return free.map(r => [score(r), r]).sort((a, b) => a[0] - b[0]).map(x => x[1]).find(r => optionReady(r, have, group, others)) || null;
}

/** The combat styles that go with the plan's weapon, when the plan doesn't name one: no Archery for a greatsword. */
function stylesFor(styles, part) {
  if (planShoots() !== false || namesInOrder(part.levels + ' ' + part('style'), ['archery', 'crossbow', 'thrown weapon']).length) return styles;
  const named = [...plannedPicks('Ranger combat style'), ...plannedPicks('Combat style')].map(planName); if (styles.some(r => named.includes(planName(r.n)))) return styles;
  const best = chosenFeats().some(f => /^Two-Weapon Fighting/i.test(f.n)) ? 'Two-Weapon Combat' : 'Two-Handed Weapon', l = styles.filter(r => !/^(Archery|Crossbow|Thrown Weapon)$/.test(r.n));
  return l.some(r => r.n === best) ? l.filter(r => r.n === best) : l;
}

/** An optional choice (a primalist's rage powers in place of bloodline powers) is made only when the plan has an entry for it that names an option. */
function planAsks(s, part) {
  if (s.sp.plan && s.sp.plan(part, s)) return true; // the legend a medium channels most days
  const label = lc(s.sp.label.replace(/\s*\(.*\)$/, '')), text = part(`^${label.split(' ').slice(0, 2).join(' ')}`); if (!text || !/rage power/.test(label)) return false;
  return namesInOrder(text, choiceOptions(s).map(r => planName(r.n)).filter(n => n.length > 3)).length > 0;
}

/** What the plan wants from "Extra Hex", "Extra Discovery" and the like: its "Extra Hex picks" entry, then the names in
    brackets behind the feat. Such names are for that feat's own pick, so the ordinary picks don't read them (withoutExtras). */
const EXTRA_FEAT = /\bExtra [A-Z][\w' ]+? \(([^)]*)\)/g;
const extraText = (feat, part) => [part(`^${feat}`), ...[part.levels, part('feat')].map(t => [...t.matchAll(EXTRA_FEAT)].filter(m => m[0].startsWith(feat)).map(m => m[1]).join(', '))];
/** The option in the brackets of the very feat a pick belongs to ("Extra Revelation (life link)"), as a list of names. Those picks are filled first, so an ordinary one doesn't take the option away. */
const extraNamed = (s, opts) => { const said = featParam(s.stored), n = said && planName(said); return n && opts.some(r => planName(r.n) === n) ? [said] : []; };
const withoutExtras = t => t.replace(EXTRA_FEAT, '');

/** An esoteric knight's wild talents come between those of the kineticist levels before and after them. */
const knightFirst = () => kineticKnight() ? [['Kineticist', C.classLevels.slice(0, C.classLevels.indexOf('Esoteric Knight')).filter(c => c === 'Kineticist').length], ['Esoteric Knight', levelsIn('Esoteric Knight')]].filter(x => x[1]) : [];
/** What a pick is called in lists: "Hex" for "Hex (from either spirit)". */
const pickLabel = sp => sp.label.replace(/\s*\(.*\)$/, '');
/** Rogue talents come from many classes (rogue, slayer, ninja, shadowdancer...), each with a field of its own: the ones held
    outside the picks with this id, so that no class takes one a second time. */
const rogueTalentsTaken = (label, id) => label !== 'Rogue talent' ? [] : [...(id ? Object.values(C.talents || {}) : []),
  ...pickClasses().flatMap(([cls, n]) => choiceSlots(cls, n)).filter(x => x.sp.id !== id && pickLabel(x.sp) === label).map(choiceVal)].filter(Boolean);
/** Schools of magic, the ones the plan's wizard spells use least first: what a spellslinger gives up. */
function leastPlanned(schools) {
  const used = [1, 2, 3, 4, 5, 6, 7, 8, 9].flatMap(l => plannedSpells('Wizard', l)).map(n => lc((spellNamed(n) || {}).sch)), first = ['Necromancy', 'Enchantment', 'Divination', 'Abjuration'];
  const rank = n => used.filter(u => u.startsWith(lc(n))).length * 10 + (first.includes(n) ? first.indexOf(n) : 9); return [...schools].sort((a, b) => rank(a) - rank(b));
}
/** Fills every open class choice of the character C. Returns [{ label, n }]. */
function quickPicks() {
  const out = [], part = planParts(), stars = optionStars(), plan = [part.levels, part.rest];
  const put = (path, label, n) => { set(path, n); out.push({ label, n }); };
  for (const [cls, n] of [...knightFirst(), ...pickClasses()]) {
    // one pick can open others (a mystery its revelations, an element its blast), so the open picks are read again each time
    for (let guard = 0, skip = new Set(); guard < 60; guard++) {
      const slots = choiceSlots(cls, n), left = slots.filter(x => (!x.sp.optional || planAsks(x, part) || plannedPicks(pickLabel(x.sp)).length) && x.sp.field !== 'deity' && !choiceVal(x) && !skip.has(x.path)), s = left.find(x => x.stored && extraNamed(x, choiceOptions(x)).length) || left.filter(x => x.sp.id === left[0].sp.id).reduce((a, x) => x.k < a.k ? x : a, left[0]); if (!s) break; // in level order, so a low level has the same picks as a high one
      skip.add(s.path); const sp = s.sp, all = choiceOptions(s), opts = sp.spell && all.some(r => r.lvl) ? all.filter(r => r.lvl) : sp.comp === 'mount' ? all.filter(r => mountFits(animalSize(r, n))) : all; const fit = /combat style/i.test(sp.label) ? stylesFor(opts, part) : opts; if (!opts.length) continue; // a mount must be big enough to ride
      const label = pickLabel(sp), byFeat = extraNamed(s, opts), told = byFeat.length ? byFeat : plannedPicks(label), named = part(`^${label.split(' ').slice(-1)[0]}|^${label.split(' ')[0]}`) || (sp.id === 'gun' ? [...C.archetypes, part('^gun|^weapon')].join('; ') : ''); // a Musket Master starts with a musket
      const known = sp.spell && sp.known && !told.some(n => fit.some(r => planName(r.n) === planName(n))) ? fit.filter(r => !plannedSpells(cls, r.lvl).some(n => lc(n) === lc(r.n))) : [], from = known.length ? known : fit; // a spell the plan learns anyway is no gain
      const hexes = cls === 'Shaman' && /\bhex$/i.test(label); // Witch Hex shouldn't give a hex the shaman has under the same name
      const given = (sp.given ? sp.given(s.k) : []).map(n => ({ n })); // of the same kind, from the class itself
      const pick = (!told.length || sp.exact) && sp.plan && sp.plan(part, s), rec = (pick && opts.find(r => r.n === pick)) || bestOption(from, { told, stars: sp.spell ? spellStars() : stars, first: QUICK_FIRST[sp.id], group: [...choiceRecs(sp, s), ...given], others: slots.map(choiceVal).filter(Boolean),
        have: slots.filter(x => x !== s && (x.sp.id === sp.id || sp.grp === 'kineticist-talents' || hexes && /\bhex$/i.test(pickLabel(x.sp)))).map(choiceVal).filter(Boolean).concat(cls === 'Kineticist' ? kinHas(s.k) : [], Object.entries(C.choices || {}).flatMap(([c, o]) => c === cls ? [] : (sp.grp === 'kineticist-talents' ? ['infusion', 'utility'] : [sp.id]).flatMap(id => Object.values((o || {})[id] || {}))).filter(Boolean), rogueTalentsTaken(label, sp.id), given.map(r => r.n)), plan: sp.once ? [named] : [...(s.feat ? extraText(s.feat, part) : []), withoutExtras(part.levels), named, part.rest] });
      if (rec) put(s.path, label, sp.opts ? rec.n : rec.n.replace(/\s*\((Ex|Su|Sp)[^)]*\)/g, ''));
    }
    const own = QUICK_CLASS[cls]; if (own) own({ cls, n, part, plan, stars, put });
    if (PETS[petLike(cls)]) quickPet(cls, n, part, put);
  }
  quickServants(put); // 75-servants.js
  quickAnimal(part, put); // 92-quick-animals.js
  quickCompanion(part, put); packAnimals().forEach((_, i) => asPackAnimal(i, () => quickCompanion(part, put)));
  quickFamiliar(part, stars, put); // 75-familiar-view.js
  quickRacePicks(part, put); // 19-race-picks.js
  return out;
}

/* Choices that class modules keep in their own fields. Each: (context) => puts what is still open. */
const fillLevels = (x, levels, field, label, recs, first, plan, opt = {}) => {
  for (const at of levels) { const l = at.k || at, key = at.key || l; if ((C[field] || {})[key]) continue; const list = recs.map(r => typeof r === 'string' ? { n: r } : r).filter(r => (r.min || 1) <= l);
    const rec = bestOption(list, Object.assign({ have: [...Object.values(C[field] || {}).filter(Boolean), ...rogueTalentsTaken(label, '')], told: plannedPicks(label), first, plan, stars: x.stars, group: list }, opt)); if (rec) x.put(`${field}.${key}`, label, opt.write ? opt.write(rec.n) : rec.n); }
};
const quickRogue = x => {
  fillLevels(x, rogueTalentSlots(x.cls, x.n), 'talents', 'Rogue talent', D.options['talent:' + x.cls] || [], [], [x.part.levels, x.part('^talents?')], { write: n => n.replace(/\s*\((?:Ex|Su|Sp|Unchained)\)/g, '') });
  if (x.cls !== 'Rogue (Unchained)') return;
  const swords = [...x.part.levels.matchAll(/finesse training:? \(?([a-z ]+)/gi)].map(m => m[1]).join(' ; '), edges = [...x.part.levels.matchAll(/edge:? \(?([A-Z][\w ()]+)/g)].map(m => m[1]).join(' ; ');
  fillLevels(x, [3, 11, 19].filter(k => k <= x.n), 'finesse', 'Finesse training', [...WEAPON_NAMES(), 'Unarmed strike'], QUICK_FIRST.finesse, [swords, x.part('^weapon')], { write: lc });
  fillLevels(x, [5, 10, 15, 20].filter(k => k <= x.n), 'edge', "Rogue's edge", (D.options.edge || []).map(r => r.n), QUICK_FIRST.edge, [edges]);
};
/** A druid's domain when the plan names none its archetypes allow: the guide's best rated one. The companion: 92-quick-animals.js. */
const quickDruid = x => {
  if (bondLost() || druidBond() !== 'domain') return; const told = plannedPicks('Domain').map(lc), two = druidRules().find(r => r.second);
  if (druidDomainNames()[0]) { // a storm druid's second one
    if (!two || C.domain2 || levelsIn('Druid', C.level) < two.second) return; const more = druidDomainList().filter(r => lc(r.n) !== lc(druidDomainNames()[0])), r = more.find(r => told.includes(lc(r.n))) || more.sort((a, b) => rnum(rating('domain', b.n)) - rnum(rating('domain', a.n)))[0];
    if (r) x.put('domain2', 'Domain', r.n); return;
  }
  const best = druidDomainList().map(r => [rnum(rating('domain', r.n)), r.n]).sort((a, b) => b[0] - a[0] || a[1].localeCompare(b[1]))[0]; if (best) x.put('domain', 'Domain', best[1]);
};
/** A cleric's domains when the plan names none: PLAN_PICKS "Domain" first, then the guide's best rated ones that one deity near the character's alignment grants. */
const quickDomains = x => {
  const held = () => (C.domains || []).filter(Boolean); if (replacedBy('domains') || domainsOf('Cleric').length > held().length) return; // an archetype sets them
  const told = plannedPicks('Domain').map(lc), at = r => told.includes(lc(r.n)) ? told.indexOf(lc(r.n)) - 99 : -rnum(rating('domain', r.n)), list = clericDomains().filter(r => (!r.parent && r.n !== 'Animal') || told.includes(lc(r.n))).sort((a, b) => at(a) - at(b) || a.n.localeCompare(b.n));
  const god = deityRec(), granted = l => god ? l.every(n => [...god.dom, ...god.sub].some(d => lc(d) === lc(bareDomain(n)))) : godFor(l, C.alignment); // a prestige class may have brought its god (quickPatron)
  for (let i = 0; i < domainCount(); i++) {
    if ((C.domains || [])[i]) continue; const r = list.find(r => !held().includes(r.n) && granted([...held(), r.n])); if (!r) return;
    C.domains = [...(C.domains || [])]; x.put(`domains.${i}`, 'Domain', r.n);
  }
};
const QUICK_CLASS = {
  'Druid': quickDruid,
  'Rogue': quickRogue, 'Rogue (Unchained)': quickRogue,
  'Ranger': x => {
    const styles = D.options.style || [];
    if (x.n >= 2 && !styleRec() && !replacedBy('combat style feat')) { const r = bestOption(stylesFor(styles, x.part), { told: plannedPicks('Combat style'), stars: x.stars, first: ['Archery'], plan: [x.part('style')] }); if (r) x.put('style', 'Combat style', r.n); }
    const levels = (what, re) => replacedBy(what) ? [] : levelsWith('Ranger', x.n, re), T = CLS('Ranger').terrains || [];
    for (const [field, label, what, list, first] of [['fe', 'Favored enemy', 'favored enemy', CLS('Ranger').enemies || [], QUICK_FIRST.fe], ['ftr', 'Favored terrain', 'favored terrain', T, QUICK_FIRST.ftr.map(n => T.find(t => t.startsWith(n)))]]) {
      const lv = levels(what, new RegExp(what, 'i')); fillLevels(x, lv, field, label, list, first, [x.part(what.split(' ')[1])]);
      for (const l of lv.slice(1)) if (!(C[field + 'Inc'] || {})[l]) set(`${field}Inc.${l}`, lv[0]); // each later +2 goes to the first one
    }
  },
  'Fighter': x => fillLevels(x, CLASS_RULES.Fighter.wtLevels(x.n), 'wt', 'Weapon training', Object.keys(WGROUPS), [...groupsOf(mainWeapon()), ...QUICK_FIRST.wt], [x.part('training')]),
  'Sorcerer': x => {
    if (hasArch('Wildblooded') && !C.wildblooded) { const said = namesInOrder(x.part('bloodline'), (D.options.wildblooded || []).map(r => lc(r.n))), r = D.options.wildblooded.find(r => lc(r.n) === said[0]); if (r) x.put('wildblooded', 'Mutated bloodline', r.n); }
    if (C.bloodline) return; const scion = scionBlood(); const r = bestOption(D.options.bloodline || [], { told: plannedPicks('Bloodline'), stars: x.stars, first: [scion ? scion + ' Bloodline' : 'Arcane Bloodline'], plan: [x.part('bloodline')] }); if (r) x.put('bloodline', 'Bloodline', r.n);
  }, // most plans name it (fromPath)
  'Bard': x => { if (replacedBy('versatile performance')) return; const said = lc(x.part('versatile')), order = Object.values(PERFORM_TYPES).map(p => [said.indexOf(lc(p).replace(/^perform \(|\)$/g, '')), p]).filter(y => y[0] >= 0).sort((a, b) => a[0] - b[0]).map(y => y[1]);
    fillLevels(x, [2, 6, 10, 14, 18].filter(l => l <= x.n), 'vp', 'Versatile performance', Object.values(PERFORM_TYPES), [...order, ...QUICK_FIRST.vp], []); },
  'Brawler': x => fillLevels(x, CLASS_RULES.Brawler.mtLevels(x.n), 'mt', 'Maneuver training', MANEUVERS, ['trip', 'grapple', 'disarm', 'dirty trick', 'bull rush'], [x.part('maneuver')]),
  'Cleric': x => { quickDomains(x); quickDeity(x, C.domains); },
  'Inquisitor': x => quickDeity(x, pickedFor('Inquisitor', 'domain')),
  'Warpriest': x => { quickDeity(x, C.blessings); if (C.focusWeapon || replacedBy('focus weapon')) return; const m = /focus weapon:? \(?([a-z -]+)/i.exec(x.part.levels); const natural = /\b(claw|bite|gore|talon)/i.exec(m ? m[1] : ((/Weapon Focus \(([^)]*from focus weapon)/i.exec(x.part('feat')) || [])[1] || '')), fp = focusPath();
    x.put('focusWeapon', 'Focus weapon', lc(plannedPicks('Focus weapon')[0] || (natural ? natural[1] : namesIn(m ? m[1] : x.part('weapon'), WEAPON_NAMES())[0] || (fp && planWeapons(fp.bp)[0]) || mainWeapon() || 'longsword'))); },
  'Wizard': x => {
    const list = D.options.school || [], base = r => r.n.replace(/ School$/, ''), said = x.part('^school');
    const noSchool = schoolGone(); if (!C.school && !noSchool) { const head = said.split(/[;,.]/)[0], m = /\((\w+)\)/.exec(head), plain = lc(head).trim(), r = list.find(r => m && lc(base(r)) === lc(m[1]) || lc(base(r)) === plain) || bestOption(list, { told: plannedPicks('Arcane school'), stars: x.stars, first: ['Conjuration School'], plan: [said] }); if (r) x.put('school', 'Arcane school', r.n); }
    const want = oppositionCount(); if ((C.opp || []).filter(Boolean).length < want) { const names = oppositionOpts(0), opp = namesIn((/oppos[^.]*/i.exec(said) || [''])[0], names); C.opp = [...new Set([...opp, ...(isElemental() ? names : want > 3 ? leastPlanned(names) : ['Necromancy', 'Enchantment', 'Evocation'])])].filter(n => names.includes(n)).slice(0, want); }
    if (!C.arcaneBond && !familiarOf() && !replacedBy('arcane bond')) { if (/familiar/i.test(x.part('bond'))) C.arcaneBond = 'Familiar'; else x.put('arcaneBond', 'Arcane bond', 'Bonded object: amulet'); } // the animal: quickFamiliar
  },
};
/** "weapon focus (slam)" in a plan -> "Weapon Focus (slam)"; '' when it is no feat. */
function petFeatName(text) { const t = text.trim().replace(/\s*\(free\)/i, ''), f = t && findFeat(t), p = featParam(t); return f ? f.n + (p && !/\(/.test(f.n) ? ` (${p})` : '') : ''; }
/** The choice quick building makes for an evolution that needs one. */
function quickEvoChoice(cls, k, form) {
  const main = (form.evos.find(e => PET_ATTACKS[e.k]) || { k: 'bite' }).k, large = evoRows(cls).some(r => evoKey(r.n) === 'large');
  return { 'ability increase': large ? 'Dex' : 'Str', limbs: 'arms', large: 'Large', flight: 'wings', 'weapon training': 'simple', skilled: 'Perception', poison: 'bite', 'damage reduction': /G/.test(C.alignment || '') ? 'DR 5/evil' : 'DR 5/good',
    ...Object.fromEntries(['resistance', 'immunity', 'energy attacks', 'breath weapon'].map(x => [x, 'fire'])), ...Object.fromEntries(['reach', 'grab', 'improved damage', 'bleed', 'pull', 'push'].map(x => [x, main])) }[k] || '';
}
/** Teamwork feats need two: those of the character that an eidolon or phantom qualifies for take up to half of its feats, in
    place of the ones quickPet() gives every creature. After the character's own feats (93-quick-build.js). */
const PET_TEAMWORK = ['Outflank', 'Paired Opportunists', 'Precise Strike']; // the most useful of them first
function quickPetTeamwork() {
  const out = [], own = [...new Set(chosenFeats().map(f => f.n))].filter(n => ((findFeat(n) || {}).ft || []).includes('Teamwork')); if (!own.length) return out;
  const rank = n => (PET_TEAMWORK.indexOf(n) + 1) || 9; own.sort((a, b) => rank(a) - rank(b));
  for (const [cls, n] of pickClasses()) {
    if (!PETS[petLike(cls)] || petGone(cls) || petArchs(cls).some(a => a.sub === 'Twinned')) continue; // a twinned eidolon has them all anyway
    const feats = byPosition((C.petFeats || {})[cls]), c = PET_CALC[PETS[petLike(cls)]]({ comp: null }, cls, n), max = Math.ceil(petFeatSlots(cls, n) / 2); if (c.none) continue;
    const fits = f => { const { bab = 0, abil = {}, feats: needs = [], ...other } = f.req || {}; return !Object.keys(other).length && c.bab >= bab && Object.entries(abil).every(([a, v]) => (c.abil[a].total || 0) >= v) && needs.every(x => feats.some(y => lc(y) === lc(x))); };
    for (const name of own.filter(x => !feats.some(y => y && lc(x) === lc(y)) && fits(findFeat(x))).slice(0, max)) {
      const at = feats.findLastIndex(f => QUICK_FIRST.pet.includes(f)); if (at < 0) break;
      feats[at] = name; out.push({ label: `${cap(PETS[petLike(cls)])} feat`, n: name });
    }
    (C.petFeats = C.petFeats || {})[cls] = feats;
  }
  return out;
}
/** An eidolon's evolutions up to the pool, the feats of an eidolon or phantom, its ability increases and skills. */
function quickPet(cls, n, part, put) {
  if (petGone(cls)) return;
  if (EVO[petLike(cls)] && !evoRows(cls).some(r => r.n)) {
    const bare = petArchs(cls).some(a => a.unarmed), needsAttack = k => PET_ATTACKS[k] || EVO_ASK[k] === EVO_ONE_ATTACK || ['poison', 'energy attacks', 'magic attacks', 'constrict', 'rake', 'rend', 'pounce', 'swallow whole'].includes(k); // a guardian without natural attacks
    const own = (C.choices || {})[cls] || {}, forms = Object.values(own).flatMap(o => Object.values(o || {})).filter(Boolean), form = petForm(cls) || { evos: [] }, recs = (COPT.get(EVO[petLike(cls)].grp) || []).filter(r => (r.min || 1) <= petLevel(cls, n) && EVO_COST[petLike(cls)].has(evoKey(r.n)) && !(bare && needsAttack(evoKey(r.n))));
    const text = (/evolutions?:?([^.]*)/i.exec(part('eidolon|evolution')) || ['', ''])[1], rows = evoRows(cls), legs = form.evos.some(e => e.k === 'limbs'), name = r => r.n.replace(/\s*\((Ex|Su|Sp|Ex or Su)\)/g, '').replace(/ \(Unchained\)$/, '');
    const had = recs.filter(r => { const k = evoKey(r.n); return k === 'limbs' || form.evos.some(e => e.k === k) || (!legs && /^(claws|slam|hooves|pincers|rake)$/.test(k)); }).map(r => r.n); // what the base form has, and what needs limbs it lacks
    let left = evoPool(cls, n) - evoSpent(cls), hits = form.evos.reduce((t, e) => t + (PET_ATTACKS[e.k] || [0])[0], 0); rows.length = 0;
    while (left > 0) {
      const row = r => ({ n: name(r), c: quickEvoChoice(cls, evoKey(r.n), form), cost: '' }), can = recs.filter(r => evoFits(cls, n, form, row(r)) && evoAutoCost(cls, row(r)) <= left && hits + (PET_ATTACKS[evoKey(r.n)] || [0])[0] <= evoMaxAttacks(cls, n));
      const r = bestOption(can, { have: [...rows.map(x => x.n), ...had, ...forms], group: recs, plan: [text], first: QUICK_FIRST.evo }); if (!r) break;
      rows.push(row(r)); left -= evoAutoCost(cls, rows[rows.length - 1]); hits += (PET_ATTACKS[evoKey(r.n)] || [0])[0];
    }
    if (rows.length) put(`evo.${cls}`, 'Evolutions', rows);
  }
  const c = PET_CALC[PETS[petLike(cls)]]({ comp: null }, cls, n), given = (c.feats || []).slice(0, (c.feats || []).length - petFeats(cls, n).length).map(lc); // feats its focus or evolutions give
  const count = petFeatSlots(cls, n), feats = ((C.petFeats = C.petFeats || {})[cls] = [...byPosition(C.petFeats[cls])]), kind = cap(PETS[petLike(cls)]), free = f => !given.includes(lc(f)) && (!eitrOn() || eitrFeatNow(f)); // Elephant in the Room makes some feats free
  const wanted = [...part('(eidolon|phantom|drake).*feats').split(/,\s*|\.\s*/).map(petFeatName).filter(Boolean), ...QUICK_FIRST.pet].filter(free);
  for (let i = 0; i < count; i++) if (!feats[i]) { const f = wanted.find(w => !feats.some(x => x && lc(x) === lc(w))); if (f) put(`petFeats.${cls}.${i}`, `${kind} feat`, f); }
  if (c.none) return;
  const S = petSet(cls), up = c.pet === 'eidolon' && c.M.Dex > c.M.Str + 1 ? 'Dex' : 'Str';
  for (const l of c.incLv) if (!(S.incs || {})[l]) put(`pet.${cls}.incs.${l}`, `${kind} ability increase`, up);
  if (c.pet === 'eidolon') for (const [l, k] of petFreeChoices(cls, c.n)) if (!(S.free || {})[l]) put(`pet.${cls}.free.${l}`, `${kind} ${k}`, k === 'skilled' ? (/b$/.test(l) ? 'Stealth' : 'Acrobatics') : k === 'ability increase' ? up : petFreeChoices(cls, c.n).find(x => x[0] === l)[2][0]);
  const known = new Set([...byPosition(petSet(cls).skills).filter(Boolean), ...c.skills.map(s => s.n)]);
  for (let i = 0; i < c.perHD; i++) if (!byPosition(petSet(cls).skills)[i]) { const s = QUICK_FIRST.petSkills.find(x => !known.has(x)); if (s) { known.add(s); put(`pet.${cls}.skills.${i}`, `${kind} skill`, s); } }
}

/** An animal companion's feats (the plan's, then QUICK_FIRST.pet) and ability increases that are still open. */
function quickCompanion(part, put) {
  const c = PACK_AT ? companionCalc(R) : (R = calc()).comp; if (!c || c.none) return;
  const have = C.comp.feats = (C.comp.feats || []).filter(Boolean), given = [...have, ...c.X.feats.map(f => f[0]), ...c.G.feats.map(f => f[0])].map(lc), free = f => !given.includes(lc(f)) && (!eitrOn() || eitrFeatNow(f));
  const wanted = [...new Set([...part('(companion|mount).*feats').split(/,\s*|\.\s*/).map(petFeatName).filter(Boolean), ...QUICK_FIRST.pet])].filter(free), take = wanted.slice(0, Math.max(0, c.feats - have.length));
  if (take.length) { have.push(...take); put('comp.feats', 'Companion feats', have); }
  const up = mod((c.abil || {}).Dex || 10) > mod((c.abil || {}).Str || 10) + 1 ? 'Dex' : 'Str';
  for (const l of c.incLv) if (!(C.comp.incs || {})[l]) put(`comp.incs.${l}`, 'Companion ability increase', up);
}

/* ----- alignment ----- */
const ALIGN_ORDER = ['NG', 'N', 'LG', 'CG', 'LN', 'CN', 'NE', 'LE', 'CE'];
/* Archetypes with an alignment rule of their own, in place of the class's (each archetype's text). */
const PARTLY_NEUTRAL = ['NG', 'N', 'LN', 'CN', 'NE'], NOT_EVIL = ['NG', 'N', 'LG', 'CG', 'LN', 'CN'], LAWFUL = ['LG', 'LN', 'LE'], CHAOTIC = ['CG', 'CN', 'CE'], GOOD = ['NG', 'LG', 'CG'], EVIL = ['NE', 'LE', 'CE'];
const NOT_GOOD = ['N', 'LN', 'CN', 'NE', 'LE', 'CE'], NOT_LAWFUL = ['NG', 'N', 'CG', 'CN', 'NE', 'CE'];
const ARCH_ALIGN = {
  Antipaladin: { Insinuator: EVIL, Tyrant: ['LE'] }, Barbarian: { 'Geminate Invoker': PARTLY_NEUTRAL },
  Cleric: { 'Angelfire Apostle': NOT_EVIL, Appeaser: NOT_EVIL, 'Elder Mythos Cultist': ['CN', 'CE'], Lawspeaker: LAWFUL },
  Druid: { 'Life Channeler': ['N', 'LN', 'CN', 'NE'], 'Planar Extremist': ['LG', 'CG', 'LE', 'CE'], 'Tempest Druid': ['CN'] },
  Inquisitor: { Oathkeeper: LAWFUL, 'Ravener Hunter': NOT_EVIL, 'Suit Seeker': PARTLY_NEUTRAL },
  Monk: { 'Elemental Monk': ['N'], 'Hamatulatsu Master': ['LN', 'LE'], Hellcat: ['LN', 'LE'], 'Karmic Monk': ['N', ...LAWFUL], 'Martial Artist': ALIGN_ORDER, 'Menhir Guardian': ['NG', 'N', 'LN', 'NE'] },
  Paladin: { 'Gray Paladin': ['LG', 'NG', 'LN'] }, Samurai: { 'Sovereign Blade': PARTLY_NEUTRAL, 'Ward Speaker': NOT_EVIL },
  Skald: { Sunsinger: ['LG', 'NG', 'N'], 'Twilight Speaker': ['CG', 'NG', 'CN'] }, Warpriest: { 'Fist of the Hidden Five-Claw Order': LAWFUL, 'Mantis Zealot': ['LE'] },
  Arcanist: { 'Hidden Jungle Academy Initiate': GOOD }, Bard: { 'Silver Balladeer': GOOD }, Investigator: { 'Ruthless Agent': NOT_GOOD },
  Kineticist: { 'Dark Elementalist': EVIL, Elysiokineticist: ['CG'], Psammokinetic: LAWFUL }, Medium: { 'Fiend Keeper': NOT_EVIL }, Mesmerist: { Gaslighter: EVIL, 'Hate-Monger': NOT_GOOD },
  Oracle: { 'Community Guardian': GOOD, 'Enlightened Philosopher': LAWFUL, Shigenjo: PARTLY_NEUTRAL }, Psychic: { 'Psychic Marauder': NOT_LAWFUL }, Shaman: { 'Witch Doctor': NOT_EVIL },
  Shifter: { 'Fiendflesh Shifter': EVIL, Rageshaper: NOT_LAWFUL }, Slayer: { 'Bloody Jake': EVIL, 'Hidden Wanderer Gangs Executioner': EVIL }, Spiritualist: { Necrologist: EVIL },
  Summoner: { 'Morphic Savant': CHAOTIC, 'Unwavering Conduit': LAWFUL }, Swashbuckler: { Azatariel: ['CG'], 'Mysterious Avenger': GOOD },
  Vigilante: { Brute: CHAOTIC, 'Chu Ye Enforcer': NOT_GOOD, Darklantern: ['CE'], 'Serial Killer': EVIL }, Witch: { Bouda: EVIL, 'Flood Walker': EVIL, Putrefactor: CHAOTIC }, Wizard: { 'Hidden Devil Empire: Hidden Devil Capital Academy Infernal Binder': ['LE', 'LN', 'NE', 'N'] },
};
/** The alignments one class allows, from its text ("Any nonlawful.", "Chaotic evil.") or from the archetypes it is played with. */
function classAlignments(c, archs = []) { // a prestige class asks for its alignment on the way in
  const own = ARCH_ALIGN[c.replace(/ \(Unchained\)$/, '')] || {}, said = archs.map(a => own[a]).filter(Boolean); if (said.length) return ALIGN_ORDER.filter(a => said.every(l => l.includes(a)));
  const word = { lawful: a => a[0] === 'L', chaotic: a => a[0] === 'C', neutral: a => a.includes('N'), good: a => a.endsWith('G'), evil: a => a.endsWith('E') };
  const t = lc(((CLS(c) || {}).req || {}).align || (CLS(c) || {}).align || '').split('. ')[0].replace(/\.$/, ''), non = /^any non-?(\w+)/.exec(t), any = /^any (lawful|chaotic|neutral|good|evil)\b/.exec(t);
  const named = /^neutral$/.test(t) ? ['N'] : /cannot be true neutral/.test(t) ? ALIGN_ORDER.filter(a => a !== 'N') : Object.keys(ALIGN_WORDS).filter(w => t.includes(w)).map(w => ALIGN_WORDS[w]); // "Lawful good, neutral good, or chaotic good"
  return ALIGN_ORDER.filter(a => non ? !(word[non[1]] || (() => false))(a) : any ? word[any[1]](a) : !named.length || named.includes(a));
}
/** The alignments every class held allows (deity rules aside). */
const allowedAlignments = (classes = heldClasses().map(([c]) => c), archs = []) => { const sets = classes.map(c => classAlignments(c, archs)); return ALIGN_ORDER.filter(a => sets.every(l => l.includes(a))); };
/** Base classes the character can't have levels in with this alignment: [{ cls, allowed }]. A prestige class asks for it in its own prerequisites. */
const alignmentClashes = () => !C.alignment ? [] : heldClasses().filter(([c]) => CLS(c).kind !== 'prestige').map(([cls]) => ({ cls, allowed: classAlignments(cls, C.archetypes) })).filter(x => !x.allowed.includes(C.alignment));
/** The deity's alignment, or '' when it is unknown. */
const deityAlign = () => { const a = (deityRec() || {}).align || ''; return /^[LNC]?[GNE]$/.test(a) ? a : ''; }; // one is "Unaligned"
/** Picks a god that grants the domains or blessings already chosen and favors the weapon Quick build is about to buy (godFor, 66-deities.js); an inquisition is no domain and is left out. */
function quickDeity(x, picks) {
  if (C.deity) return; const known = new Set(D.deities.flatMap(d => [...d.dom, ...d.sub]).map(lc));
  const fp = focusPath(), own = ((fp && planWeapons(fp.bp)) || []).find(n => D.deities.some(d => lc(d.weapon) === lc(n)) && weaponOf(n).w && weaponProf(weaponOf(n).w) !== true); // the plan's weapon, when only a god can teach it
  const god = godFor((picks || []).map(bareDomain).filter(n => known.has(lc(n))), C.alignment, own || (qbKitChoice() || {}).w); if (god) x.put('deity', 'Deity', god);
}
const ALIGN_WORDS = { 'lawful good': 'LG', 'neutral good': 'NG', 'chaotic good': 'CG', 'lawful neutral': 'LN', 'true neutral': 'N', 'chaotic neutral': 'CN', 'lawful evil': 'LE', 'neutral evil': 'NE', 'chaotic evil': 'CE' };
/** A prestige class that serves a god brings it along: the one its requirements name first of all, so the other picks can follow
    it; with `any` also one that suits the character, for a class that only asks for a patron. */
function quickPatron(any = false) {
  const asks = heldClasses().filter(([c]) => CLS(c).kind === 'prestige').map(([c]) => (CLS(c).req || {}).deity || '').filter(t => t && !/^cannot/i.test(t)); if (C.deity || !asks.length) return;
  const named = asks.map(t => (/hidden .+/i.exec(t.split('. ')[0]) || [])[0]).map(n => n && deityRec(n)).find(Boolean), fp = focusPath();
  C.deity = named ? named.n : any ? godFor([], C.alignment, (fp && planWeapons(fp.bp) || [])[0]) : '';
}
/** "Same as chosen deity": the character takes the god's alignment where its classes allow it. */
function followPatron() {
  const a = deityAlign(); if (a && a !== C.alignment && prestigeEntries().some(E => /^(same as|must be identical to)/i.test((CLS(E.cls).req || {}).align || '')) && allowedAlignments(undefined, C.archetypes).includes(a)) C.alignment = a;
}
/** Sets an alignment when there is none: what the plan says, the deity's, else a good or neutral one the classes allow. */
function quickAlignment() {
  if (C.alignment) return ''; const all = allowedAlignments([...new Set(plannedClasses())], C.archetypes), ok = all.length ? all : allowedAlignments(undefined, C.archetypes), said = planParts()('^alignment'), word = namesIn(said, Object.keys(ALIGN_WORDS))[0];
  C.alignment = [word && ALIGN_WORDS[word], deityAlign(), ...ok].find(a => a && ok.includes(a)) || 'N';
  return C.alignment;
}
/** Evil clerics and warpriests channel negative energy, good ones positive (class text); neutral ones follow an evil deity, else keep their choice. */
function alignChannel() {
  const side = [C.alignment || '', deityAlign()].map(a => a.slice(-1)).find(x => x === 'E' || x === 'G');
  if (side) C.channel = side === 'E' ? 'negative' : 'positive';
}

const picksList = picks => { const by = new Map(); for (const p of picks) by.set(p.label, [...(by.get(p.label) || []), ...[].concat(p.n)]); return [...by].map(([l, ns]) => `<li><b>${esc(l)}</b>${ns.length ? ': ' + ns.map(esc).join(', ') : ''}</li>`).join(''); };
document.addEventListener('click', e => {
  if (!e.target.closest('[data-act="quickPicks"]')) return;
  e.preventDefault(); confirmReplace(); const picks = quickPicks(); render();
  showRule(picks.length ? `<h3>${picks.length} choices filled in</h3><ul class="small">${picksList(picks)}</ul><p class="small">Change any of them on the Class tab. Undo replace (top bar) takes them all back.</p>` : '<h3>Nothing to fill in</h3><p>The open choices need something decided first, such as a mystery or a deity.</p>');
});
