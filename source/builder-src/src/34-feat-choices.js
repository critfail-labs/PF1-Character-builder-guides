/* ---------- feats that ask for a choice, and what each choice does ----------
   FEAT_CHOICES  feat name (lower case) -> what it lets the player choose, for the feats that FEAT_PICKS (34-feat-rules.js) doesn't have.
                 A row there changes numbers and is asked for on the step card; a row here is offered on the Feats tab only.
                 { n: how many, what, of: () => names, say: name => what that one does } or { n, what, list: a <datalist> to type from }.
   pickSays(feat, name)    the rules text of one choice, '' when it has none (a skill, a weapon).
   featOptionsHtml(name)   every choice of a feat with its text, for the rules card: only when the feat's own text doesn't have them.
   Where the choices come from:
     recs()  a list of the reference files (animal focuses, ranger traps, totem powers...), with its rules text
     own()   the feat's own text, cut at the names given here ("Golden Legion: Each round...")
     plainNames()  names that need no text
   To add a feat: one row below; tests/feat-list.js checks that every choice with a text has one.
   The names are written into the feat ("Totem Beast (Bull)"), so a name must not be changed later. */
const pickName = n => n.replace(/\s*\((?:Ex|Su|Sp)\b[^)]*\)/g, '').replace(/^(.+), (Lesser|Greater|Improved)$/, '$2 $1').trim();
/** The table row that starts at `at`, without its first cell: each cell with the heading of its column. */
function tableRow(text, at) {
  const cells = line => line.split('|').slice(1, -1).map(x => x.trim().replace(/([a-z])(?:UM|UC|APG)$/, '$1')), row = cells(text.slice(at).split('\n')[0]);
  const lines = text.slice(0, at).trimEnd().split('\n'); let i = lines.length; while (i > 0 && lines[i - 1].startsWith('|')) i--;
  const head = cells(lines[i] || '');
  return row.slice(1).map((x, k) => head[k + 1] ? `${head[k + 1]}: ${x}` : x).join(' · ');
}
/** The part of a feat's text that belongs to one of the names: from its line to the next name's line. from: the feat whose text has them. */
function ownPart(from, list, n) {
  const f = findFeat(from), t = f ? ownFeatText(f) : '', at = new Map(), esc1 = x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/['’]/g, "['’]");
  const first = Math.max(0, t.search(/\nBenefits?:/)) + 1;
  for (const x of list) { const m = new RegExp(`\\n(?:\\| |\\* ?)?${esc1(x)}(?: Tricks)?(?: \\([^)\\n]*\\))?(?::| ?\\||[ \\t]*\\n)`).exec(t.slice(first)); if (m) at.set(x, first + m.index + 1); }
  if (!at.has(n)) return '';
  const start = at.get(n), stops = [...at.values(), ...[...t.matchAll(/\n(?:Special|Note|Normal)\b/g)].map(m => m.index)].filter(i => i > start);
  if (t[start] === '|') return tableRow(t, start); // "Alignment: NG · Descriptor: Good"
  const part = t.slice(start, stops.length ? Math.min(...stops) : undefined).trim().replace(/(^|\n)Source [^\n]*\n/, '$1');
  return part.replace(new RegExp(`^${esc1(n)}(?: Tricks)?(?: \\((?:Ex|Su|Sp)\\))?(?::| ·|(?= \\())?\\s*`), ''); // its name stands beside it anyway
}

const FEAT_CHOICES = (() => { // the helpers and lists below are needed nowhere else
  /** list(): the records; name(record): what the choice is called; fits: which of them count. */
  const recs = (list, name = r => pickName(r.n), fits = () => true) => {
    let from = null, by = null; // read once for as long as the list stays the same
    const all = () => { const l = list() || []; if (l !== from) { from = l; by = new Map(l.filter(fits).map(r => [lc(name(r)), r])); } return by; };
    return { of: () => [...all().values()].map(name), say: n => { const r = all().get(lc(n)); return r ? ruleBody(String(r.text || '').replace(/^\((?:Ex|Su|Sp)[^)]*\)\s*(?=Source )/, '')) : ''; } };
  };
  const coptRecs = (grp, fits) => recs(() => COPT.get(grp), undefined, fits), optRecs = (kind, cut) => recs(() => D.options[kind], cut && (r => r.n.replace(cut, '')));
  const plainNames = (...list) => ({ of: () => list });
  const own = (from, ...list) => ({ of: () => list, own: true, say: n => ownPart(from, list, list.find(x => lc(x) === lc(n)) || n) });

  const FOCUS_ANIMALS = coptRecs('hunter-animal-focus', r => !/^Specific/.test(r.n)), TOTEM_POWERS = re => coptRecs('barbarian-rage-powers', r => /totem/i.test(r.n) && re.test(r.n));
  const ONE_POINT = coptRecs('eidolon-summoner-evolutions', r => EVO_COST.Summoner.get(evoKey(r.n)) === 1);
  const TERRAIN_NAMES = { of: () => (CLS('Ranger').terrains || []).map(t => t.replace(/\s*\(.*$/, '')).filter(t => t !== 'Planes') };
  const FOE_NAMES = { of: () => (CLS('Ranger').enemies || []).map(e => S(e.n || e)) }, HERITAGE_RACES = { of: () => D.races.map(r => r.n) };
  const SCHOOL_NAMES = { of: () => SCHOOLS }, ENERGY_NAMES = { of: () => FEAT_ENERGIES }, GROUP_NAMES = { of: () => Object.keys(WGROUPS) };
  const skillNames = ok => ({ of: () => allSkillNames().filter(ok) }), KNOWLEDGES = skillNames(n => /^Knowledge/.test(n)), abilSkills = (...a) => skillNames(n => a.includes(skillAbil(n)));
  const ARMS = { list: 'weaponList' }, SPELLS = { list: 'featSpellList' };
  const PLANES = ['Abyss', 'Abaddon', 'Akashic Record', 'Astral Plane', 'Hidden Law City', 'Hidden Graveyard Plane', 'Cynosure', 'Dead Vault', 'Dimension of Dreams/Dreamlands', 'Dimension of Time', 'Elysium', 'Ethereal Plane', 'First World', 'Hao Jin Tapestry', 'Harrowed Realm', 'Heaven', 'Hell', 'Jandelay', 'Leng', 'Maelstrom', 'Material Plane', 'Negative Energy Plane', 'Nirvana', 'Plane of Air', 'Plane of Earth', 'Plane of Fire', 'Plane of Water', 'Positive Energy Plane', 'Shadow Plane', 'Xibalba'];
  const choice = (what, from, n = 1) => ({ n, what, ...from });
  /** Several feats with the same choice. */
  const alike = (feats, row) => Object.fromEntries(feats.split(', ').map(f => [lc(f), row]));

  return {
    // an animal of the hunter's animal focus
    ...alike("Totem Beast, Victory Through Unity, Stalker's Focus", choice('animal aspect', FOCUS_ANIMALS)),
    'favored animal focus': choice('animal focus', own('Favored Animal Focus', 'Bat', 'Bear', 'Bull', 'Falcon', 'Frog', 'Monkey', 'Mouse', 'Owl', 'Snake', 'Stag', 'Tiger', 'Wolf')),
    // lists of a class
    'totemic initiate': choice('lesser totem rage power', TOTEM_POWERS(/, Lesser/)), 'totemic disciple': choice('totem rage power', TOTEM_POWERS(/Totem(?: \(|$)/)), 'totemic master': choice('greater totem rage power', TOTEM_POWERS(/, Greater/)),
    'raging brute': choice('rage power', coptRecs('barbarian-rage-powers')), 'learn ranger trap': choice('ranger trap', coptRecs('ranger-traps')), ...alike('Channeling Variance, Extra Variance', choice('variant channeling', coptRecs('cleric-variant-channeling'))),
    ...alike('Evolved Companion, Evolved Familiar', choice('1-point evolution', ONE_POINT)), ...alike('Channel Spirit, Spirit Focus', choice('spirit legend', coptRecs('medium-spirits'))),
    'impressive grit': choice('deed', coptRecs('gunslinger-deeds', r => /^(Dead Shot|Startling Shot|Targeting)\b/i.test(r.n))), 'signature deed': choice('deed', coptRecs('gunslinger-deeds')),
    'eldritch heritage': choice('sorcerer bloodline', optRecs('bloodline', / Bloodline$/)), 'war blessing': choice('blessing', optRecs('blessing', / Blessing$/), 2),
    'advanced weapon training': choice('advanced weapon training', optRecs('awt')), 'advanced armor training': choice('advanced armor training', optRecs('aat')),
    // choices the feat's own text describes
    'aspect of the beast': choice('manifestation', own('Aspect of the Beast', 'Night Senses', 'Claws of the Beast', "Predator's Leap", 'Wild Instinct')), 'catfolk exemplar': choice('manifestation', own('Catfolk Exemplar', 'Enhanced Senses', 'Fast Sprinter', 'Sharp Claws')),
    'hidden eagle order knight candidate': choice('branch', own('Hidden Eagle Order knight Candidate', 'Golden Legion', 'Steel Falcons', 'Twilight Talons')), 'ki diversity': choice('ki power', own('Ki Diversity', 'Bone Crusher', 'Dim Mak', 'Mind of the Kensai', 'Wings of the Crane', 'Zen Combatant')),
    'noble scion': choice('family', own('Noble Scion', ...'the Arts, Lore, Magic, Peace, War, Hidden Capital City, Hidden Divided Kingdom, Hidden Devil Empire, Hidden Name 224, Hidden Dwarf Hold, Hidden Winter Realm, Hidden Island of Monks, Hidden Trade City, Hidden Elf Kingdom, Hidden Shadow Nation, Hidden Star-Metal Land, Hidden Pharaoh Land, Hidden Desert Satrapy, the Hidden River Lands, Hidden Old Empire, Hidden Gothic Kingdom'.split(', ').map(x => 'Scion of ' + x))),
    'orc weapon expertise': choice('benefit', own('Orc Weapon Expertise', 'Bully', 'Defender', 'Disrupter', 'Killer', 'Thug', 'Trickster')), 'whispered knowledge': choice('secret', own('Whispered Knowledge', 'Secret of Blood', 'Secret of Bone', 'Secret of Brains', 'Secret of the Grave')),
    'variant prayer scroll': choice('prayer scroll', own('Variant Prayer Scroll', 'Embalmed Form', 'Enduring Dust', 'Positive Energy Immunity', 'Spell Immunity')), 'agonizing obedience': choice('agony', own('Agonizing Obedience', 'Amputation', 'Blinding', 'Flensing')),
    'emotional conduit': choice('emotion', own('Emotional Conduit', 'Anger', 'Despair', 'Devotion', 'Fear', 'Hatred', 'Jealousy', 'Zeal')), 'masked symbol': choice('ideal', own('Masked Symbol', 'Fear', 'Hope', 'Leadership', 'Mystery', 'The People', 'Trust')),
    'draconic heritage': choice('kind of dragon', own('Draconic Heritage', 'Chromatic', 'Esoteric', 'Imperial', 'Metallic', 'Outer', 'Primal', 'Drake', 'Linnorm')), 'virtuous creed': choice('virtue', own('Virtuous Creed', 'Humility', 'Courage', 'Freedom', 'Purity', 'Protection', 'Mercy')),
    'pantheistic blessing': choice('pantheon', own('Pantheistic Blessing', 'Archdevils', 'Ascended Pantheon', 'Demon Lords', 'Dwarven Pantheon', 'Eldest', 'Elven Pantheon', 'Empyreal Lords', 'Order of the God Claw Pantheon', 'Hidden Coast Town Pantheon', 'Hidden Old Empire Pantheon', 'Hidden Eastern Empire Pantheon')),
    'polytheistic blessing': choice('pantheon', own('Polytheistic Blessing', 'Juju Pantheon', 'Sar-Hidden Name 915 Pantheon')), ...alike('Planar Infusion, Improved Planar Infusion, Greater Planar Infusion', choice('plane', { ...own('Planar Infusion', ...PLANES), own: false })),
    'outer planes traveler': choice('plane', own('Outer Planes Traveler', 'Heaven', 'Nirvana', 'Elysium', 'Hidden Law City', 'The Hidden Graveyard Plane', 'The Maelstrom', 'Hell', 'Abaddon', 'The Abyss')), 'heavenly radiance': choice('spell', own('Heavenly Radiance', 'Flare burst', 'Wake of light', 'Searing light', 'Wandering star motes', 'Sunbeam')),
    'object of legend': choice('quest object', own('Object of Legend', 'Axe of the Dwarvish Lords', 'Chronicle of the Righteous', 'Linnorm Head', 'Hidden Mantis Order Hit List', 'Sun Orchid Elixir', 'Throne Card')),
    'divine fighting technique': choice('technique', own('Divine Fighting Technique', "Hidden Coin God's Crossbow", 'Hidden Hell Prince’s Mandate', "Hidden Revenge Goddess's Poisoned Lash", "Hidden Ale God's Blade and Tankard", "Hidden Star Goddess's Shooting Star", "Hidden Hunt God's Distracting Shot", "Hidden Battle God's Swordmanship", "Hidden Valor Goddess's Inspiring Sword", 'Hidden Perfection God’s Perfected Fist', "Hidden Monster Mother's Carving", 'Hidden Secrets God’s Silent Shiv', 'Hidden World-Eater’s Thunder', "Hidden Sun Goddess's Mercy", "Hidden Forge God's Patient Strikes", "Hidden Undeath Goddess's Hunger", "Hidden Pain God's Flensing")),
    'equipment trick': choice('equipment', own('Equipment Trick', 'Anvil', 'Boot', 'Cloak', 'Heavy Blade Scabbard', 'Instrument', 'Hidden Name 140 Musk', 'Ladder', 'Lantern', 'Mirror', 'Net', 'Pole', 'Rope', 'Shield', 'Sling', 'Smokestick', 'Sunrod', 'Tanglefoot Bag', "Thieves' Tools", 'Thunderstone', 'Wondrous Item')),
    'magic trick': choice('spell', own('Magic Trick', 'Daylight', 'Fireball', 'Floating Disk', 'Mage Hand', 'Obscuring Mist', 'Prestidigitation', 'Shield', 'Unseen Servant')), 'armor trick': choice('kind of armor', own('Armor Trick', 'Heavy Armor', 'Light Armor', 'Medium Armor')),
    'weapon trick': choice('weapon style', own('Weapon Trick', 'One-Handed Weapon', 'Polearm', 'Ranged Weapon', 'Two-Handed Weapon', 'Two-Weapon', 'Weapon and Shield')), 'vampiric companion': choice('kind of vampire', own('Vampiric Companion', 'Jiang-Shi', 'Moroi', 'Nosferatu')),
    // names that explain themselves
    ...alike('Attuned to the Wild, Bounding Step, Animal Call, Beast Hunter, Lay of the Land', choice('terrain', TERRAIN_NAMES)), ...alike('Spell Denial, Extend Resonant Power, Implement Focus', choice('school of magic', SCHOOL_NAMES)),
    'expanded resistance': choice('school of magic', { of: () => SCHOOLS.filter(s => s !== 'Illusion') }), ...alike('Elemental Spell, Expanded Fiendish Resistance', choice('energy type', ENERGY_NAMES)), 'fiendish resilience': choice('energy type', plainNames('Cold', 'Electricity', 'Fire')),
    'draconic aspect': choice('dragon', plainNames('Black', 'Blue', 'Green', 'Red', 'White')), 'racial heritage': choice('humanoid race', HERITAGE_RACES), 'favored enemy spellcasting': choice('creature type', FOE_NAMES),
    'revered guidance': choice('subtype', plainNames('Dwarf', 'Elf', 'Gnome', 'Halfling', 'Human', 'Orc')), 'greater wild empathy': choice('kind of creature', plainNames('Elementals', 'Fey', 'Lycanthropes', 'Plants', 'Vermin')),
    'polyglot familiar': choice('category of creature', plainNames('Amphibians', 'Birds', 'Felines', 'Invertebrates', 'Reptiles', 'Rodents', 'Simians', 'Vermin')), ...alike('Spirit Beacon, Spirit Rebuke', choice('kind of spirit', plainNames('Fey', 'Outsiders', 'Undead'))),
    'great expectations': choice('ability score', plainNames('Intelligence', 'Wisdom', 'Charisma')), 'versatile jinx': choice('ability score', plainNames('Intelligence', 'Wisdom')), "lion's heart": choice('ability score', plainNames('Strength', 'Dexterity', 'Constitution', 'Intelligence', 'Wisdom', 'Charisma')),
    'beast rider': choice('mount', plainNames('Elephant', 'Pteranodon', 'Rhinoceros', 'Stegosaurus', 'Triceratops')), 'huntmaster': choice('kind of companion', plainNames('Bird', 'Dog', 'Small cat', 'Horse')), 'genie-touched companion': choice('breed', plainNames('Hidden Name 108', 'Hidden Name 107', 'Hidden Name 106', 'Hidden Name 105')),
    'share feature': choice('class feature', plainNames('Bravery', 'Camouflage', 'Favored terrain', 'Hide in plain sight', "Resist nature's lure", 'Track', 'Trackless step', 'Venom immunity', 'Woodland stride')), 'umbral scion': choice('spell', plainNames('Dispel Magic', 'Divine Favor', 'Suggestion')),
    'improved swarm form': choice('swarm', plainNames('Bat', 'Centipede', 'Cockroach', 'Leech', 'Rat', 'Spider')), 'versatile summon monster': choice('template', plainNames('Aerial', 'Aqueous', 'Chthonic', 'Dark', 'Fiery', 'Primordial'), 2), 'lashing tail': choice('damage type', plainNames('Bludgeoning', 'Piercing', 'Slashing')),
    'hidden dueling school artistry': choice('combat maneuver', plainNames('Disarm', 'Reposition', 'Steal', 'Sunder', 'Trip')), 'expanded metakinesis': choice('metamagic feat', plainNames('Disrupting Spell', 'Ectoplasmic Spell', 'Furious Spell', 'Merciful Spell', 'Piercing Spell')),
    'metamagic invocation': choice('metamagic feat', plainNames('Enlarge Spell', 'Extend Spell', 'Intuitive Spell', 'Logical Spell', 'Quicken Spell', 'Reach Spell', 'Tenacious Spell')), 'perfect style': choice('House of Perfection', plainNames('Untwisting Iron', 'Unblinking Flame', 'Unfolding Wind')),
    // skills
    'knowledgeable spellcaster': choice('Knowledge skill', KNOWLEDGES), 'master of knowledge': choice('Knowledge skill', KNOWLEDGES), 'magnum opus': choice('Craft or Perform skill', skillNames(n => /^(Craft|Perform)/.test(n))), 'skilled rager': choice('Cha, Dex or Int skill', abilSkills('Cha', 'Dex', 'Int')),
    ...alike('Hidden Name 768, Scholarly Samurai', choice('Int skill', abilSkills('Int'))), 'wizened samurai': choice('Wis skill', abilSkills('Wis')), ...alike('Overachiever, Omnipresent Mentor', choice('skill', skillNames(() => true))), 'focused inspiration': choice('skill', skillNames(() => true), 2),
    // weapons
    ...alike('Martial Focus, Defensive Weapon Training', choice('weapon group', GROUP_NAMES)),
    ...alike('Anatomical Savant, Ascetic Style, Cloak and Dagger Style, Close-Quarters Thrower, False Opening, Modified Weapon Proficiency, Outslug Style, Point-Blank Master, Ranged Study, Smashing Style, Spear Dancing Style, Startoss Style, Swordplay Style, Tangled Limbs, Titan\'s Tangle', choice('weapon', ARMS)),
    // spells
    ...alike('Arcane Talent, Gifted Mesmerist, Major Spell Expertise, Minor Spell Expertise, Preferred Spell, Spell Hex, Spell Perfection, Spell Specialization, Spontaneous Metafocus, Wyvaran Spellcasting', choice('spell', SPELLS)),
  };
})();
/** The spells a feat's choice is typed from: the character's own first. */
const featSpellList = () => { const mine = [...new Set([C.spells, C.prepared].flatMap(l => Object.values(l || {}).flat()).filter(n => typeof n === 'string').map(n => (spellNamed(n) || {}).n).filter(Boolean))].sort(), have = new Set(mine);
  return datalist('featSpellList', mine.join('|'), () => [...mine.map(n => `<option value="${esc(n)}" label="yours"></option>`), ...D.spells.filter(s => !have.has(s.n)).map(s => `<option value="${esc(s.n)}"></option>`)].join('')); };

/** The texts of the older rows (FEAT_PICKS) whose choices the feat's own text describes. */
const OWN_TEXTS = ['totem spirit', 'tribal scars', 'elongated cranium', 'auspicious birth', 'angelic flesh', "mother's gift", 'hidden maiden guard initiate'];
/** What one choice of a feat does, as written in the rules. */
function pickSays(feat, name) {
  const sp = featPickSpec(feat), k = featBase(feat); if (!sp || !name) return '';
  return sp.say ? sp.say(name) : OWN_TEXTS.includes(k) ? ownPart(k, sp.of(), name) : '';
}
const hasOptionTexts = feat => { const sp = featPickSpec(feat); return !!sp && (!!sp.say || OWN_TEXTS.includes(featBase(feat))); };
/** Under a feat's rules text: what was chosen, and every choice when the feat's own text only points to a list elsewhere. */
function featOptionsHtml(name) {
  const sp = featPickSpec(name); if (!sp || !hasOptionTexts(name) || sp.own || OWN_TEXTS.includes(featBase(name))) return '';
  const had = featChosen(name, sp).map(lc);
  return `<h4>What you can choose (${esc(sp.what)})</h4>${sp.of().map(o => `<div class="fopt${had.includes(lc(o)) ? ' on' : ''}"><b>${had.includes(lc(o)) ? '✓ ' : ''}${esc(o)}</b><div>${esc(pickSays(name, o))}</div></div>`).join('')}`;
}

/* ---- the drop-down that says what each choice does ----
   FP.open: which one is open ("feats.c5|0"), FP.q what was typed in its search box. Page state, not part of the character. */
const FP = { open: '', q: '' };
const FP_SEARCH = 12; // from this many choices on there is a search box
const fpRows = (n, sp, now) => { const words = lc(FP.q).split(/\s+/).filter(Boolean), l = sp.of().map(o => [o, pickSays(n, o)]).filter(([o, t]) => words.every(w => lc(o + ' ' + t).includes(w)));
  return l.map(([o, t]) => `<button class="fpo" role="option" aria-selected="${lc(o) === lc(now)}" data-fpo="${esc(o)}"><b>${esc(o)}</b><span>${esc(briefText(t, 420))}</span></button>`).join('') || '<p class="mut small">Nothing matches.</p>'; };
/** A choice with texts: a button that opens the list, and under it what the chosen one does. */
function fpDrop(path, i, n, sp, now) {
  const id = `${path}|${i}`, open = FP.open === id, text = now && pickSays(n, now);
  return `<div class="fpd" data-fpd="${esc(id)}"><button class="btn fpb" data-fpopen="${esc(id)}" aria-expanded="${open}" aria-haspopup="listbox"><span>${now ? `${esc(cap(sp.what))}: <b>${esc(now)}</b>` : `Choose the ${esc(sp.what)}`}</span><span aria-hidden="true">${open ? '▴' : '▾'}</span></button>${open ? `<div class="fpl">${sp.of().length >= FP_SEARCH ? `<input data-fpq value="${esc(FP.q)}" placeholder="Search" aria-label="Search the choices" autocomplete="off">` : ''}<div class="fprows" role="listbox" aria-label="${esc(cap(sp.what))}">${fpRows(n, sp, now)}</div></div>` : text ? `<div class="fpsay small">${esc(briefText(text, 600))}</div>` : ''}</div>`;
}
const fpFeat = path => { const p = path.split('.'); return (p[0] === 'bonusFeats' ? (C.bonusFeats[+p[1]] || {}).n : C.feats[p[1]]) || ''; };
document.addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-fpopen],[data-fpo]');
  if (!b) { if (FP.open && !(e.target.closest && e.target.closest('.fpd'))) { FP.open = ''; const l = document.querySelector('.fpl'); if (l) render(); } return; }
  if (b.dataset.fpopen) { FP.open = FP.open === b.dataset.fpopen ? '' : b.dataset.fpopen; FP.q = ''; return render(); }
  const [path, i] = b.closest('[data-fpd]').dataset.fpd.split('|'); FP.open = ''; setFeatPick(path, +i, b.dataset.fpo); render();
});
document.addEventListener('input', e => {
  if (!e.target.dataset || !('fpq' in e.target.dataset)) return; FP.q = e.target.value; const [path, i] = FP.open.split('|'), n = fpFeat(path), sp = featPickSpec(n);
  if (sp) e.target.closest('.fpl').querySelector('.fprows').innerHTML = fpRows(n, sp, featChosen(n, sp)[+i]);
});
document.addEventListener('keydown', e => { if (e.key === 'Escape' && FP.open && e.target.closest && e.target.closest('.fpd')) { e.stopPropagation(); const id = FP.open; FP.open = ''; render(); document.querySelector(`[data-fpopen="${CSS.escape(id)}"]`)?.focus(); } }, true);
