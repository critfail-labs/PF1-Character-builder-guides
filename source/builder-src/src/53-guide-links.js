/* ---------- Build guides: links and plain words ----------
   Every rule a build guide leans on gets a link to its page, so a reader can check the reasoning. The writers don't write
   links: bgLinker() finds the names in a text by itself.
     names   feats, spells, items, weapon abilities, class options, archetypes, domains, traits, classes, in Capitals as the
             rules write them ("Greater Invisibility" is found as "Invisibility, Greater"); address from url() (00-core.js)
     class features of the build's own classes and archetypes, and its race's traits, in any case ("studied target"): the class's page
     terms   BG_TERMS below: the first mention gets a link and a tooltip, and "In plain words" at the end explains it
   A name is linked at its first mention in each section. By hand: [[Name]], [[shown words|Name]], [[shown words|spell:Name]],
   [[shown words|https://...]], and [[words|]] for no link. */
const BG_RULE = id => `https://www.aonprd.com/Rules.aspx?ID=${id}`;
const EITR_URL = 'https://paizo.com/threads/rzs2uuin'; // The Elephant in the Room: Feat Taxes in MathFinder, its full rules document
/** [words in the text (a regular expression), the term, what it means, its page]. */
const BG_TERMS = [
  ['hit (?:dice|die)', 'Hit Dice', 'How many dice of hit points a creature has. For a character that is the same as its level.', 101],
  ['touch AC', 'Touch AC', 'How hard you are to merely touch. Armor, shields and thick hide don\'t count, so big monsters often have a very low one.', 99],
  ['flat-footed', 'Flat-footed', 'Caught before you could act. You lose your Dexterity bonus to AC, which is what sneak attack waits for.', 413],
  ['armor class|AC', 'AC', 'Armor Class: the number an attack roll has to reach to hit.', 99],
  ['critical hits?|critical threats?|threatens?|confirms?|crits?', 'Critical hit', 'Rolling high enough (a natural 20, or 19 to 20 and so on) threatens one. Roll the attack again: if that hits too, it is confirmed and the weapon\'s damage is multiplied.', 131],
  ['sneak attacks?', 'Sneak attack', 'Extra dice of damage against a target that can\'t defend itself: flanked, flat-footed or unable to see you. The extra dice are not multiplied on a critical hit.', 'class:Rogue'],
  ['swift actions?', 'Swift action', 'A very quick action on top of your normal turn. You get one a round.', 157],
  ['immediate actions?', 'Immediate action', 'Like a swift action, but you may use it on someone else\'s turn. It uses up your next swift action.', 159],
  ['move actions?', 'Move action', 'The smaller half of a normal turn: walk your speed, draw a weapon, reload.', 137],
  ['standard actions?', 'Standard action', 'The bigger half of a normal turn: one attack, or one spell.', 130],
  ['full attacks?', 'Full attack', 'Using the whole turn to make all your attacks instead of one. You can only shift 5 feet.', 146],
  ['full-round actions?|full rounds?', 'Full-round action', 'It takes your whole turn. You can still take a 5-foot step.', 145],
  ['free actions?', 'Free action', 'It takes next to no time, so you may do it beside everything else.', 152],
  ['base attack bonus|BAB', 'Base attack bonus', 'How good your class is at fighting. At +6, +11 and +16 you get another attack when you attack with your whole turn.', 98],
  ['attacks? of opportunity', 'Attack of opportunity', 'A free swing at someone who does something careless next to you, such as walking away or casting.', 102],
  ['saving throws?|(?:fortitude|reflex|will|a|no|the) saves?', 'Saving throw', 'The target\'s roll to shrug off or halve an effect: Fortitude for the body, Reflex for dodging, Will for the mind.', 104],
  ['save DCs?|DCs?', 'DC', 'Difficulty Class: the number a roll has to reach. For your spells: 10 + the spell\'s level + your casting score\'s modifier.', 338],
  ['spell resistance', 'Spell resistance', 'Some monsters ignore spells unless you beat a number with d20 + your caster level.', 435],
  ['damage reduction|DR', 'Damage reduction', 'Taken off every hit from a weapon. DR 10 turns a 12 into a 2, so many small hits suffer most.', 424],
  ['caster levels?', 'Caster level', 'How strong your spells count as. Usually your level in the class; it sets damage, range and duration.', 207],
  ['spell slots?|slots?', 'Spell slot', 'One casting for the day. Better spells need higher-level slots.', 203],
  ['metamagic', 'Metamagic', 'Feats that improve a spell for the price of a higher-level slot.', 203],
  ['concentration', 'Concentration', 'The roll that keeps a spell from being lost when you are hurt or threatened while casting.', 205],
  ['surprise rounds?', 'Surprise round', 'If only some of the fighters know there is a fight, they get one action each before it starts.', 96],
  ['initiative', 'Initiative', 'The roll that decides who goes first.', 95],
  ['cover', 'Cover', 'Something solid between you and the attacker: +4 to AC.', 181],
  ['concealment', 'Concealment', 'Fog, darkness or a blur: a share of the hits (20% or 50%) miss anyway.', 182],
  ['flank(?:s|ed|ing)?', 'Flanking', 'You and a friend on opposite sides of a target: +2 to hit for both, and it lets sneak attack work.', 183],
  ['combat maneuvers?|CMB|CMD', 'Combat maneuver', 'Tripping, grabbing, shoving and the like. You roll with your CMB against the target\'s CMD.', 188],
  ['grappl(?:e|es|ed|ing)', 'Grapple', 'Holding on to someone: they can\'t move away, and most of what they try gets harder.', 191],
  ['range (?:increments?|steps?)', 'Range step', 'Each full range increment between you and the target costs 2 on the attack roll.', 105],
  ['misfires?', 'Misfire', 'On a low roll a gun jams (it is broken, and shoots worse) until it is cleared or repaired.', 1068],
  ['temporary hit points', 'Temporary hit points', 'Extra hit points on top that are lost first and can\'t be healed back.', 171],
  ['energy resistance|(?:fire|cold|acid|electricity) resistance', 'Energy resistance', 'Taken off every dose of that kind of damage.', 429],
  ['hidden catastrophic decline tormentor(?:e|es|ing)', 'Charge', 'Run at least 10 feet in a straight line and attack once: +2 to hit, -2 to AC.', 187],
  ['two-weapon fighting', 'Two-weapon fighting', 'One more attack with your other hand, and a penalty on all of them.', 198],
  ['stunned|staggered|nauseated|shaken|frightened|panicked|dazed|entangled|sickened|prone|helpless|paralyzed|blinded|fatigued|exhausted', 'Conditions', 'Named states with fixed effects, such as stunned or shaken. The page lists what each of them does.', 413],
].map(([rx, n, say, at]) => ({ rx: new RegExp(`(?<![\\w-])(?:${rx})(?![\\w-])`, /AC|BAB|DR|CMB|DCs/.test(rx) && !/touch|armor/.test(rx) ? '' : 'i'), n, say, at }));
BG_TERMS.find(t => t.n === 'AC').rx = /(?<![\w-])(?:[Aa]rmor [Cc]lass|AC)(?![\w-])/;
BG_TERMS.find(t => t.n === 'DC').rx = /(?<![\w-])(?:save DCs?|DCs?)(?![\w-])/;

const BG_LINKS = { names: null };
/** Every name with a page: lower-case name -> [{ kind, u, cls }], in the order they are preferred. */
function bgNames() {
  if (BG_LINKS.names) return BG_LINKS.names; const M = BG_LINKS.names = new Map();
  const add = (n, kind, u, cls = '') => { if (!u || !n) return; const k = lc(n); let l = M.get(k); if (!l) M.set(k, l = []); if (!l.some(x => x.kind === kind && x.cls === cls)) l.push({ kind, u, cls }); };
  const turned = n => { const m = /^(.+), (\w+)$/.exec(n); return m && m[2] + ' ' + m[1]; }; // "Invisibility, Greater"
  const bare = n => S(n).replace(/ \(Unchained\)$/, '').replace(/\s*\((?:Ex|Su|Sp)\)$/, '').replace(/ \+\d+$/, '');
  for (const [list, kind] of [[D.feats, 'feat'], [D.spells, 'spell'], [D.items, 'item'], [D.equipment, 'item'], [D.class_opts, 'option'], [D.domains, 'option'], [Object.values(D.archetypes), 'archetype'], [D.traits, 'trait'], [Object.values(D.classes), 'class']])
    for (const x of list) { const u = url(x), cls = kind === 'archetype' ? lc(x.cls) : kind === 'option' ? S(x.grp) : kind === 'class' && / \(Unchained\)$/.test(x.n) ? 'unchained' : ''; add(bare(x.n), kind, u, cls); add(turned(x.n), kind, u, cls); }
  for (const s of D.skills) if (!/^(Artistry|Lore)$/.test(s.n)) add(s.n, 'skill', 'https://www.aonprd.com/Skills.aspx?ItemName=' + encodeURIComponent(s.n.replace(/ \(.*/, ''))); // the two background-only skills have no page there
  for (const [list, cls] of [['talent:Rogue (Unchained)', 'rogue-unchained-talents'], ['talent:Rogue', 'rogue-talents']]) for (const r of D.options[list] || []) add(bare(r.n), 'option', url(r), cls);
  for (const f of Object.values((D.eitr || {}).feats || {})) if (f.status === 'new') add(f.n, 'feat', EITR_URL);
  for (const n of ['Risky Strike', 'Defensive Stance', 'The Elephant in the Room', 'Elephant in the Room', 'EitR']) add(n, 'feat', EITR_URL);
  add('Race Builder', 'rule', BG_RULE(1163));
  return M;
}
const BG_ONE_WORD_OFF = /^(?:dice|die|light|run|heavy|medium|human|will|set|bard|rogue|fighter|level|levels|small|large|first|open|table|water|fire|air|earth|good|evil|law|chaos|war|death|book|rope|horse|hide|shield|strength|dexterity|constitution|intelligence|wisdom|charisma|divination|evocation|conjuration|transmutation|abjuration|enchantment|necromancy|illusion)$/; // words that open sentences or mean something else
/** Names that are more than one thing, where a build guide nearly always means this one. */
const BG_MEANT = { 'named bullet': 'spell', fly: 'spell', heal: 'spell' };
/** Lists of options that don't belong to one class; the others only link in a build of that class. */
const BG_SHARED = /^(?:eidolon|familiar|phantom|prestige|drake)/;
const BG_SMALL = /^(?:of|the|and|with|in|to|from|for|a|an|on|by|or|at)$/;

/** Links for one guide: { text(s, where) -> s with markers, html(s) -> markers to links, section(), terms, unknown,
    unclear: names that are more than one thing (a feat and a spell), where the text doesn't say which }.
    where: 'item' or 'trait' prefers that kind; 'take' too links names that open the line. */
function bgLinker(g) {
  const names = bgNames(), at = [], seen = new Set(), terms = new Map(), unknown = [], unclear = new Set(); let here = new Set();
  const clsNames = Object.keys(D.classes).filter(c => S(g.cls).replace(new RegExp(`${c.replace(/[()]/g, '\\$&')} \\(Unchained\\)`, 'g'), '').includes(c)), clsKeys = clsNames.map(c => lc(c).replace(/ \(unchained\)/, ''));
  const own = new Map(); // class features of this build's classes and archetypes
  for (const c of clsNames) for (const f of D.classes[c].features || []) own.set(lc(S(f).replace(/\s*\(.*/, '')), url(D.classes[c])), own.set(lc(c).replace(/ \(unchained\)/, ''), url(D.classes[c]));
  for (const a of Object.values(D.archetypes)) if (clsKeys.includes(lc(a.cls)) && (g.arch || []).some(n => lc(n) === lc(a.n) || lc(n).startsWith(lc(a.n) + ' ('))) for (const f of a.abil || []) own.set(lc(S(f).replace(/\s*\(.*/, '')), url(a));
  for (const n of ['spells', 'spells per day', 'weapon and armor proficiency', 'parent class(es)', 'bonus feats', 'bonus feat', 'cantrips', 'talents', 'tricks', 'sneak attack', 'alignment', 'class skills']) own.delete(n);
  for (const [n] of (g.race || {}).parts || []) if (!names.has(lc(n))) own.set(lc(n), url(D.race_builder.find(x => x.n === 'Step 3: Racial Traits')) || BG_RULE(1163)); // the race's own traits
  const pick = (key, where) => {
    if (!where || where === 'take') where = BG_MEANT[key.replace(/s$/, '')] || where;
    const l = names.get(key) || names.get(key.replace(/s$/, '')) || names.get(key.replace(/\s*\(.*\)$/, '')); if (!l) return null;
    const fits = l.filter(x => x.kind === 'archetype' ? clsKeys.includes(x.cls) : x.kind === 'trait' ? where === 'trait' || key.includes(' ') || (g.traits || []).some(t => lc(t) === key) : x.kind === 'option' ? where === 'option' || BG_SHARED.test(x.cls) || /^rogue/.test(x.cls) && clsKeys.some(c => /^(?:slayer|ninja|investigator)$/.test(c)) || clsKeys.some(c => x.cls.startsWith(c)) : true); if (!fits.length) return null;
    const best = x => (x.kind === where ? -10 : 0) + (x.kind === 'option' && !clsKeys.some(c => x.cls.startsWith(c)) ? 6 : 0) + (x.cls === 'cleric-variant-channeling' || /unchained/.test(x.cls) !== /Unchained/.test(S(g.cls)) ? .5 : 0) + ['skill', 'feat', 'option', 'spell', 'item', 'archetype', 'trait', 'class', 'rule'].indexOf(x.kind);
    const own1 = fits.filter(x => best(x) < 6), top = fits.slice().sort((a, b) => best(a) - best(b))[0];
    if (top.kind !== where && new Set(own1.map(x => x.u)).size > 1 && new Set(own1.map(x => x.kind)).size > 1) unclear.add(`${key}: ${own1.map(x => x.kind + (x.kind === top.kind ? ' (used)' : '')).join(', ')}`);
    return top.u; };
  const mark = (shown, u, tip = '') => { at.push([u, tip]); return `\uE000${at.length - 1}\uE001${shown}\uE002`; };
  const termUrl = t => typeof t.at === 'number' ? BG_RULE(t.at) : own.get(lc(t.at.slice(6))) || url(D.classes[t.at.slice(6)]);
  function byHand(s) { return s.replace(/\[\[([^\]|]+)(?:\|([^\]]*))?\]\]/g, (_, shown, to) => {
    if (to === '') return `\uE003${shown}\uE004`; if (/^https:\/\//.test(to || '')) return mark(shown, to);
    const m = /^(\w+):(.+)$/.exec(to || ''), key = lc(m ? m[2] : to || shown), u = pick(key, m ? m[1] : '') || own.get(key) || (t => t && termUrl(t))(BG_TERMS.find(t => lc(t.n) === key));
    if (!u) { unknown.push(shown); return shown; } here.add(key); return mark(shown, u); }); }
  /** One word of a longer capitalised name ("Binding" in "Binding Contract")? The word that opens a sentence doesn't count. */
  const partOfName = (s, from, to) => /^ [A-Z][a-z]/.test(s.slice(to)) || /(?:[a-z,)] |')[A-Z][\w'’-]* $/.test(s.slice(0, from)) || /(?:^|[^.!?:;*] )(?:[A-Z][\w'’-]* ){2}$/.test(s.slice(0, from));
  /** The part of a text outside markers, name by name. */
  function auto(s, where) {
    const W = [...s.matchAll(/[A-Za-z][\w'’-]*(?: ?\([a-z-]+(?: [a-z-]+)?\))?/g)]; let out = '', pos = 0;
    for (let i = 0; i < W.length; i++) { const from = W[i].index; if (from < pos) continue; let hit = null;
      for (let n = Math.min(7, W.length - i); n > 0 && !hit; n--) { const last = W[i + n - 1], to = last.index + last[0].length, shown = s.slice(from, to); if (/[.;:!?*]|, (?!Greater|Lesser|Mass)/.test(shown.replace(/\(.*?\)/g, '')) || /, \w+$/.test(shown) && /^ [A-Z]/.test(s.slice(to))) continue;
        const key = lc(shown).replace(/’/g, "'"), words = shown.replace(/\(.*?\)/g, '').trim().split(/[ ]+/), caps = words.every((w, k) => /^[A-Z]/.test(w) || k && BG_SMALL.test(w)) && !BG_SMALL.test(words[words.length - 1]);
        const first = !where && /(?:^|[.!?:;] )(?:\*\*)?$/.test(s.slice(0, from));
        let u = (!where || where === 'take') && caps && own.get(key) || null; if (!u && caps && !(n === 1 && (BG_ONE_WORD_OFF.test(key) || first || partOfName(s, from, to)))) u = pick(key, where); if (!u && own.has(key)) u = own.get(key); if (!u && own.has(key.replace(/s$/, ''))) u = own.get(key.replace(/s$/, ''));
        if (u) hit = { key: key.replace(/s$/, ''), shown, to, u }; }
      if (hit) { out += s.slice(pos, from) + (here.has(hit.key) ? hit.shown : mark(hit.shown, hit.u)); here.add(hit.key); pos = hit.to; } }
    return out + s.slice(pos);
  }
  /** Rules terms: explained once a guide, wherever they come first. */
  function explain(s) { for (const t of BG_TERMS) { if (seen.has(t.n)) continue; const m = t.rx.exec(s); if (!m) continue; seen.add(t.n); terms.set(t.n, t); s = s.slice(0, m.index) + mark(m[0], termUrl(t), t.say) + s.slice(m.index + m[0].length); return explain(s); } return s; }
  const outside = (s, fn) => S(s).split(/(\uE000[^\uE002]*\uE002|\uE003[^\uE004]*\uE004)/).map((x, i) => i % 2 ? x : fn(x)).join('');
  return { terms, unknown, unclear, section() { here = new Set(); },
    text: (s, where = '') => outside(outside(byHand(S(s)), x => auto(x, where)), explain),
    html: s => s.replace(/\uE000(\d+)\uE001/g, (_, i) => `<a href="${esc(at[i][0])}" target="_blank" rel="noopener"${at[i][1] ? ` class="term" title="${esc(at[i][1])}"` : ''}>`).replace(/\uE002/g, '</a>').replace(/[\uE003\uE004]/g, '') };
}
/** "In plain words": the rules terms this guide used. */
const bgWords = L => L.terms.size ? `<section class="bg-words"><h2>In plain words</h2><dl>${[...L.terms.values()].sort((a, b) => a.n.localeCompare(b.n)).map(t => `<div><dt>${esc(t.n)}</dt><dd>${esc(t.say)}</dd></div>`).join('')}</dl></section>` : '';
