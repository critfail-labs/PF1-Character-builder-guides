/* ---------- soul kinds: what each one does ----------
   The soul kinds themselves (names, texts) are entries of type "soul-kind" in a homebrew pack (56-homebrew-packs.js); a
   character has one, kept as C.homebrew[id].on. This file makes the Gambit's thirteen work, by entry id:
     SOUL_USES[id][name of the part]   the hero point uses, as in 57-hero-points.js; a part of any soul kind named
                                       "Hero point: X" is a use, so one from another pack gets a button that spends the point
     SOUL_FX[id]                       effects while it is held (20-effects.js), besides the pack's own
     SOUL_ROLL[id](roll, waiting)      looks at every d20 rolled on the Play screen
     SOUL_TOOLS[id](R)                 what the sheet and the Play screen show for using the ability itself
     SOUL_PICKS[id](R)                 what the tab asks to choose for it
   The Orthodoxy Soul's borrowed class ability is in 57-soul-orthodoxy.js. */
const soulKinds = () => hbVisible().filter(e => e.type === 'soul-kind');
const soulHeld = () => soulKinds().find(hbIsOn) || null;
const hasSoul = id => { const e = soulHeld(); return !!e && e.id === id; };
/** The picks stored with a soul kind: { on, ask, ability, sub }. */
const soulPick = id => ((C.homebrew || {})[id] || {});
const soulPart = p => p.n.replace(/^Hero point: */, '');
const partText = p => { const t = S(p.text).replace(/^[^:]{1,40}: /, '').replace(/,$/, '.'); return t && cap(t); };
/** The hero point uses of the soul kind held; every list of them (Play screen, sheet, Spell-Like) is made from this one. src: where it is from. */
function soulUses() {
  const e = soulHeld(), own = e && SOUL_USES[e.id] || {};
  return (e && e.parts || []).filter(p => /^Hero point: /.test(p.n)).map(p => Object.assign({ id: `${e.id}:${hbSlug(soulPart(p))}`, n: cap(soulPart(p)), t: partText(p), src: `Soul kind: ${e.n}`, soul: true }, own[lc(soulPart(p))])).concat(powerHeroUses()); // and the extra powers paid with points (57-custom-powers.js)
}
const soulAbility = e => partText((e.parts || []).find(p => p.n === 'Ability') || { text: e.summary });

/** What a soul kind's own ability is called when it is something you do, at will; the others are always on. */
const SOUL_AT_WILL = { 'soul-engine': 'Speak to machines', 'soul-clay': 'Animate a figurine', 'soul-electric': 'Recharge or short out a machine', 'soul-light': 'Swim through shadows', 'soul-life': 'Question a corpse', 'soul-innocence': 'Talk to toys', 'soul-justice': 'Sense who slighted you' };
const soulHow = s => s.cost ? soulCost(s) : s.how || 'at will';
const soulCost = s => `${s.cost} hero point${s.cost > 1 ? 's' : ''}`;
/** The abilities of the soul kind held that are used, and extra powers paid with points (one with uses per day has a counter there already), and the other
    extra powers without uses per day, passive ones too, for the Spell-Like lists: [{ n, t, src, cost (hero points), how (without a cost: "always on"...; none: at will) }]. */
function soulLikes() {
  const e = soulHeld(), own = e && SOUL_AT_WILL[e.id];
  return [...(own ? [{ n: own, t: soulAbility(e), src: `Soul kind: ${e.n}` }] : []), ...soulUses().filter(u => !u.daily).map(u => ({ n: u.n, t: u.t, src: u.src, cost: u.cost || 1 })), ...powerFreeRows()];
}

/* ----- lists to pick from ----- */
const lazyList = f => { let v; return () => v || (v = f()); };
const allGear = () => [...D.equipment, ...D.items];
const saveDC = x => +(/(?:Fortitude|Reflex|Will)(?: save)? DC (\d+)|DC (\d+) (?:Fortitude|Reflex|Will)|\(DC (\d+)[^)]*\)/.exec(S(x && x.text)) || []).slice(1).find(Boolean) || 0;
const POISONS = lazyList(() => D.equipment.concat(D.items).filter(x => /^poisons-/.test(x.g || '')));
const DRUGS = lazyList(() => allGear().filter(x => x.g === 'drugs'));
const DRINKS = lazyList(() => D.equipment.filter(x => x.cat === 'Food/Drink' && /\b(ale|beer|wine|mead|whiskey|baijiu|kumis|stout|metheglin|rumboozle|cauim|tepache|liquor|alcohol)\b/i.test(x.n + ' ' + S(x.text))));
/** Explosives without magic that have a price: [{ n, gp, dice, dc }]. dice: what the text says it deals ('' when the text covers several). */
const EXPLOSIVES = lazyList(() => D.equipment.concat(D.items).filter(x => x.gp > 0 && !x.cl && (x.cat === 'Explosive' || /^Black powder|^Cylex|^Grenade \(/.test(x.n) || (x.cat === 'Alchemical Weapons' && /grenade|bomb|charge|firework|alchemist.s fire|hidden name 260|explo/i.test(x.n + S(x.text)) && /\d+d\d+[^.]*damage/.test(S(x.text))) || x.n === 'Pull-cord grenade'))
  .map(x => { const said = /[^.]*?\d+d\d+[^.]{0,60}damage[^.]*/.exec(S(x.text)); return { n: x.n, gp: x.gp, dc: saveDC(x), dice: /^(Grenade \(|Black powder)/.test(x.n) || !said ? '' : [...said[0].split(/\badditional\b/)[0].matchAll(/\d+d\d+(?!(?:–\d)? (?:rounds?|minutes?|hours?)\b)(?=[^.]*damage)/g)].map(m => m[0]).slice(0, 2).join('+') }; }));
const known = (list, n) => list.find(x => lc(x.n) === lc(S(n).trim()));
/** A search box over a list (type to filter). */
const heroFind = (name, list, label, value = '') => { const id = 'hf-' + name; return `<input data-hf="${name}" list="${id}" value="${esc(value)}" placeholder="${esc(label)}" aria-label="${esc(label)}" autocomplete="off" style="width:15em"><datalist id="${id}">${list.map(x => `<option value="${esc(x.n)}">${x.gp != null ? gp(x.gp) : ''}</option>`).join('')}</datalist>`; };
const heroText = (name, label, width = '15em') => `<input data-hf="${name}" placeholder="${esc(label)}" aria-label="${esc(label)}" autocomplete="off" style="width:${width}">`;
const heroNum = (name, label, v, max) => `<label class="small">${esc(label)} <input type="number" data-hf="${name}" value="${v}" min="0"${max ? ` max="${max}"` : ''} style="width:5.5em"></label>`;
const foundGear = (item, market, note) => { C.gear.push({ item, market, how: 'found', effects: gearEffectGuess(item, ''), note }); };

/* ----- charges on wands, staves and devices (Electric Soul) ----- */
/** The most charges an item holds, 0 for one without: 50 for a wand, 10 for a staff, else what its text says. */
function chargesMax(g) { const n = S(g.item); if (/^wand of /i.test(n)) return 50; if (/^staff of /i.test(n)) return 10; const m = /(?:contains|holds?|has|with|capacity:?) (?:up to |a maximum of )?(\d+) charges|capacity:? (\d+)/i.exec(S((findItem(n) || {}).text)); return m ? +(m[1] || m[2]) : 0; }
/** Charges left: g.charges once it was changed, the number in the name ("(16 charges)"), else full. */
const chargesLeft = g => g.charges != null ? +g.charges : +((/\((\d+) charges?\)/i.exec(S(g.item)) || [])[1] || chargesMax(g));
const chargedGear = () => C.gear.map((g, i) => [g, i]).filter(([g]) => chargesMax(g));
const addCharges = (g, n) => { const was = chargesLeft(g); g.charges = Math.max(0, Math.min(chargesMax(g), was + n)); return g.charges - was; };
const chargedSel = (name, label) => { const L = chargedGear(); return L.length ? heroSel(name, [...L.map(([g, i]) => [i, `${g.item}: ${chargesLeft(g)} of ${chargesMax(g)}`]), ['', "something that isn't on your gear list"]], label) : ''; };

/* ----- jumping (Wild Soul) ----- */
/** The bonus on a running jump: Acrobatics, +4 for each 10 ft. of speed over 30 (-4 under), and bonuses "when jumping". */
function jumpBonus(R) {
  const from = R.E.filter(e => e.t === 'cond:skill:Acrobatics' && /jump/i.test(e.cond || '') && e.v), v = Math.trunc((R.speed.total - 30) / 10) * 4;
  return R.skill.Acrobatics.total + (from.length ? stack(from.map(e => Object.assign({}, e))) : 0) + v;
}
/** Feet covered with a check result: a long jump covers its result, a high jump a quarter of it; the Wild Soul adds its level (twice for a long jump). */
const jumpFeet = (kind, total, L = C.level) => kind === 'high' ? Math.max(0, Math.floor(total / 4)) + L : Math.max(0, total) + 2 * L;

/* ----- selling (Commerce Soul) ----- */
const traderCount = () => (hasSoul('soul-commerce') ? 1 : 0) + (C.gambit ? Math.max(0, +(C.hero || {}).traders || 0) : 0);
/** What the party sells and finds is worth this much more: 10% with one Commerce Soul, 5% for each other one. */
const tradeBonus = (n = traderCount()) => n ? 0.1 + 0.05 * (n - 1) : 0;

/** An unarmed attack as the character makes it now, ticked conditions and options included. */
function unarmedNow() {
  const has = PLAY_R && PLAY_R.attacks.find(x => isUnarmed(x) && !isFlurry(x)); if (has) return has;
  const kept = C.attacks; C.attacks = [...kept, { weapon: 'Unarmed strike', abil: '', dmgAbil: '', enh: '', hand: 'one' }];
  try { return (tableCalc(null) || calc()).attacks.find(isUnarmed); } finally { C.attacks = kept; }
}
const attackExpr = v => '1d20' + sgn(v);

const SOUL_USES = {
  'soul-engine': {
    'instant repair': { form: () => heroText('what', 'what you repair (optional)'), go: ({ f }) => `The last damage to ${f.what || 'the object'} is undone and its conditions are cleared. No action.` },
    'better finds': { form: () => heroFind('item', allGear().filter(x => x.gp != null && x.gp <= 200 && x.gp > 0), 'item, 200 gp or less'),
      go: ({ f }) => { const it = findItem(S(f.item).trim()); if (!S(f.item).trim()) return { no: 'Type the item you want to find.' }; if (!it || it.gp == null) return { no: `"${f.item}" isn't an item with a price in the lists.` }; if (priceOf(it) > 200) return { no: `${it.n} costs ${gp(priceOf(it))}; the limit is 200 gp.` };
        foundGear(it.n, priceOf(it), 'Better Finds (Engine Soul)'); return `You find ${it.n} (${gp(priceOf(it))}). It is on your gear list, paid 0.`; } },
  },
  'soul-clay': {
    'make and mender': { form: () => heroSel('cond', [...playState().cond.map(n => [n, `you: ${n}`]), ['', 'someone you touch']], 'What it clears'),
      go: ({ f, P }) => { if (!f.cond) return 'Swift action, touch: one condition or negative effect on the target is gone. Limbs and organs grow back; hit points and ability damage do not.'; P.cond = P.cond.filter(x => x !== f.cond); return `${f.cond} is gone (swift action).`; } },
    bend: { go: () => 'The object is soft while you touch it and hardens in its new shape when you let go.' },
  },
  'soul-orthodoxy': {
    'truth seeker': { go: () => 'Ask your GM for the prompt: solve it for a far better answer than Inspiration gives.' },
    'prepared cheat': { form: () => heroText('goal', 'the goal you prepare for'), go: ({ f }) => { if (!S(f.goal).trim()) return { no: 'Write down the goal you prepare for.' };
      heroStart({ kind: 'cheat', n: 'Prepared Cheat', t: `+8 luck bonus: ${f.goal}`, days: 7, btns: [['luck8', 'Use it on my next roll']] }); return `Prepared for: ${f.goal}. The +8 waits for up to a week.`; } },
  },
  'soul-wild': {
    'wild friend': { form: () => heroText('who', 'the animal'), go: ({ f }) => { heroStart({ kind: 'friend', n: 'Wild Friend', t: `${cap(f.who || 'the animal')} follows you and helps in a fight. When it ends, how you treated it decides what it does.`, dur: '1 day' }); return `${cap(f.who || 'the animal')} is your friend for a day.`; } },
    feral: { form: () => heroNum('hours', 'hours left to travel', 8), go: ({ f }) => `Outside towns: the ${+f.hours || 0}-hour trip takes ${(+f.hours || 0) / 2} hours.` },
  },
  'soul-fire': {
    'five knuckle discount': { go: () => {
      if (heroRunning('knuckle').length) return { no: heroRunning('knuckle')[0].data === 'locked' ? 'The last target stayed up, so not again in this fight (End combat clears it).' : 'First say how the last one went.' };
      const x = unarmedNow(); if (!x) return { no: 'There is no unarmed attack to roll in this form.' };
      logRoll('Five Knuckle Discount (unarmed)', attackExpr(x.its[0]), { dmg: rollExpr(S(x.dmg).replace(/\s+/g, '')), dmgExpr: S(x.dmg).replace(/\s+/g, ''), crit: x.crit }); const r = PLAY.log[0];
      heroStart({ kind: 'knuckle', n: 'Five Knuckle Discount', t: `${r.sent ? 'Rolled in Roll20\'s chat' : `Attack ${r.total}, damage ${r.dmg ? r.dmg.total : '?'}`}. Is the target out?`, fight: true, btns: [['ko', 'Out cold or dead: point back'], ['up', 'Still standing']] });
      return `free action, no attack of opportunity: ${r.sent ? 'see Roll20\'s chat' : `${r.total} to hit, ${r.dmg ? r.dmg.total : '?'} damage`}.`; } },
    'powder packer': { form: () => heroFind('bomb', EXPLOSIVES(), 'a non-magical explosive'), go: ({ f }) => { if (!S(f.bomb).trim()) return { no: 'Type which explosive you pack.' }; const x = known(EXPLOSIVES(), f.bomb) || { n: f.bomb, dice: '', dc: 0 };
      heroStart({ kind: 'packed', n: `Packed ${x.n}`, t: `${x.dice ? x.dice.replace('+', ' + ') + ' + 2d6' : 'its damage + 2d6'}, ${x.dc ? `DC ${x.dc + 2}` : 'DC +2'}, ignores hardness`, dur: 'until it goes off', keep: true, data: { dice: x.dice }, btns: [['boom', x.dice ? 'Roll its damage' : 'Roll the extra 2d6']] }); return `${x.n} is packed.`; } },
  },
  'soul-commerce': {
    'bring the market': { form: () => { const L = C.gear.map((g, i) => [g, i]).filter(([g]) => marketMagic(g)); return heroSel('swap', [['', 'only sell'], ...L.map(([g, i]) => [i, `swap ${g.item} (${gp(+g.market)})`])], 'Trade in a magic item'); },
      go: ({ f }) => { let said = 'The stall is here for 8 hours. It buys anything, for gold.'; const g = f.swap !== '' && f.swap != null ? C.gear[+f.swap] : null;
        if (g) { const x = marketSwap(+g.market); if (!x) return { no: `No magic item is worth between ${gp(+g.market * 0.75)} and ${gp(+g.market)}.` }; const was = g.item; C.gear.splice(+f.swap, 1); foundGear(x.n, x.gp, `was ${was} (Bring The Market)`); said += ` ${was} became ${x.n} (${gp(x.gp)}).`; }
        heroStart({ kind: 'market', n: 'Bring The Market', t: 'A 10 ft. by 10 ft. stall buys your items for gold, with no limit.', dur: '8 hours' }); return said; } },
    'power of coin': { form: () => heroNum('gold', 'gold', 100) + ' ' + heroText('what', 'component, e.g. diamond dust'), go: ({ f }) => { const n = Math.floor(+f.gold || 0); if (n <= 0) return { no: 'How much gold do you crush?' };
      if (n > PLAY_LEFT()) return { no: `You have ${gp(PLAY_LEFT())} left.` }; const what = cap(S(f.what).trim() || 'spell components'); C.gear.push({ item: `${what} (${n.toLocaleString('en-US')} gp worth)`, market: n, how: 'bought', effects: '', note: 'Power of Coin' }); return `${gp(n)} became ${lc(what)} worth ${gp(n)}. It is on your gear list.`; } },
  },
  'soul-electric': {
    'live wire': { form: () => chargedSel('item', 'What to recharge') || heroText('what', 'what you recharge'), go: ({ f }) => { const g = f.item ? C.gear[+f.item] : null; if (!g) return `${f.what || 'The item'} gets 5 uses back.`;
      const n = addCharges(g, 5); if (!n) return { no: `${g.item} is full.` }; return `${g.item}: +${n}, now ${g.charges} of ${chargesMax(g)}.`; } },
    'jumper cable': { form: () => heroNum('n', 'charges taken', 10, 10) + ' ' + chargedSel('item', 'Where they go'), go: ({ f }) => { const n = Math.max(0, Math.min(10, Math.floor(+f.n || 0))), g = f.item ? C.gear[+f.item] : null, got = g ? addCharges(g, n) : 0;
      heroStart({ kind: 'cable', n: 'Jumper Cable', t: 'The enemy\'s item does nothing.', rounds: 1 }); return `You take ${n} charge${n === 1 ? '' : 's'}${g ? `; ${g.item} gets ${got}, now ${g.charges}` : ''}. Their item is dead for 1 round.`; } },
  },
  'soul-venom': {
    envile: { form: () => heroFind('sub', ENVILE(), 'poison, drug or drink, 200 gp or less'), go: ({ f }) => { if (!S(f.sub).trim()) return { no: 'Type the poison, drug or drink.' }; const x = known(ENVILE(), f.sub); if (!x) { const y = findItem(S(f.sub).trim()); return { no: y && y.gp > 200 ? `${y.n} costs ${gp(y.gp)}; the limit is 200 gp.` : `"${f.sub}" isn't a poison, drug or drink of 200 gp or less in the lists.` }; }
      heroRunning('envile').forEach(a => heroEnd(a.id)); const dc = saveDC(x); heroStart({ kind: 'envile', n: `Envile: ${x.n}`, t: `${dc ? `DC ${dc}. ` : ''}Coat your weapon as a swift action, or spit in a drink.`, dur: '1 hour', left: 2, data: { n: x.n, dc, item: x.n }, btns: [['dose', 'Use a dose']] }); return `Your saliva is ${x.n} for 1 hour, 2 doses at most.`; } },
    'blood gurgle': { form: () => heroFind('sub', POISONS(), 'the poison', (heroRunning('envile')[0] || { data: {} }).data.n || ''), go: ({ f }) => { const n = S(f.sub).trim(); if (!n) return { no: 'Type which poison you mix.' }; const mine = heroRunning('envile').find(a => lc(a.data.n) === lc(n)), x = known(POISONS(), n) || {};
      if (mine) { if (mine.data.blood) return { no: 'That poison already has your blood in it; once is all.' }; mine.data.blood = true; const dc = mine.data.dc; if (dc) mine.data.dc += 5; mine.t = mine.t.replace(/^(DC \d+\. )?/, dc ? `DC ${dc + 5} with your blood. ` : 'DC +5 with your blood. '); return `${mine.data.n}: ${dc ? `DC ${dc} is now ${dc + 5}` : 'DC +5'}.`; }
      const dc = saveDC(x); heroStart({ kind: 'blood', n: `${cap(x.n || n)} with your blood`, t: dc ? `DC ${dc + 5} (was ${dc})` : 'DC +5', dur: 'until used', keep: true }); return `${cap(x.n || n)}: ${dc ? `DC ${dc} is now ${dc + 5}` : 'DC +5'}.`; } },
  },
  'soul-light': {
    'light bringer': { form: () => heroSel('who', [['you', 'yourself'], ['a creature or a 5 ft. object', 'a creature or object'], ['your whole group, holding hands', 'the whole group']], 'Who travels'), go: ({ f }) => `Free action: ${f.who || 'you'} to any spot in sight in bright or normal light. An unwilling creature can only be moved sideways.` },
    'shadow sink': { free: true, go: () => 'Free action, on anyone\'s turn: into your shadow and out in dim light or darkness within 60 ft., before the danger hits. It works even if you already spent a point this round.' },
  },
  'soul-life': {
    'fertile ground': { form: () => heroText('what', 'the material you bury'), go: ({ f }) => { if (!S(f.what).trim()) return { no: 'What do you bury?' }; const what = cap(S(f.what).trim()); heroStart({ kind: 'ground', n: 'Fertile Ground', t: `A plant grows ${lc(what)}: 100 gp worth to harvest. Liquids come as fruit.`, dur: 'until harvested', keep: true, data: { what }, btns: [['harvest', 'Harvest 100 gp worth']] }); return `The ground grows ${lc(what)}.`; } },
    'death denial': { go: ({ P }) => { P.hp = 1; P.stable = false; return 'You are at 1 hit point in a safe place within 100 ft. Your GM decides what strange thing happens.'; } },
  },
  'soul-probability': {
    'luck streak': { go: () => { heroRunning('streak').forEach(a => heroEnd(a.id)); heroStart({ kind: 'streak', n: 'Luck Streak', t: 'Mirror image, concealment, divination and the like go your way. Not attacks, damage, saves or skill checks.', dur: '1 hour', left: 3, btns: [['charge', 'Use one']] }); return 'The next 3 chance rolls within an hour go your way.'; } },
    'twist of fate': { go: () => { if ((heroState().next || {}).twist) return { no: 'A twist is already waiting for your next roll.' }; waitFor('Twist Of Fate', { twist: true }); return 'Your next d20 roll brings something unexpected and helpful, whatever it shows.'; } },
  },
  'soul-innocence': {
    'friendship into ebon': { form: () => heroText('who', 'the creature'), go: ({ f }) => { heroStart({ kind: 'charmed', n: 'Friendship into Ebon', t: `${cap(f.who || 'the creature')} is friendly and childlike. Any threat ends it at once; afterwards they know what you did.`, dur: '1 hour' }); return `${cap(f.who || 'the creature')} is your friend for an hour.`; } },
    plushophilia: { form: () => heroText('who', "the toy's name"), go: ({ f }) => { heroStart({ kind: 'plush', n: f.who || 'Living toy', t: 'An awake toy: loyal to you, talks with anyone, has the mind of a child.', dur: 'stays', keep: true }); return `${f.who || 'The toy'} wakes up.`; } },
  },
  'soul-justice': {
    "can't run from the guillotine": { form: () => heroText('who', 'who slighted you'), go: ({ f }) => { const old = heroRunning('judged'); old.forEach(a => heroEnd(a.id)); const who = cap(S(f.who).trim() || 'the guilty one'); heroStart({ kind: 'judged', n: 'Judgement', t: `You know how far away ${who} is, and in which direction.`, days: C.level });
      return `${who} is judged for ${C.level} day${C.level > 1 ? 's' : ''}${old.length ? '; the earlier judgement ended' : ''}.`; } },
    'face the judge': { go: ({ R }) => { const t = R.skill.Intimidate.total + 8; logRoll('Face the Judge (Intimidate +8)', attackExpr(t)); const r = PLAY.log[0]; heroStart({ kind: 'feared', n: 'Face the Judge', t: `Everyone in sight who slighted you, with a DC of ${rolledTotal(r)} or less (10 + Hit Dice + Wisdom modifier), is frightened.`, rounds: 1 }); return `Intimidate ${rolledTotal(r)}, against everyone in sight who slighted you: frightened for 1 round.`; } },
  },
};
const ENVILE = lazyList(() => [...POISONS(), ...DRUGS(), ...DRINKS()].filter(x => x.gp > 0 && x.gp <= 200));
const PLAY_LEFT = () => R ? Math.max(0, Math.floor(R.wealth.left)) : 0;
/** Magic items the stall takes and gives: with a price and a caster level. */
const marketMagic = g => +g.market > 0 && ((findItem(g.item) || {}).cl || /^\+\d/.test(S(g.item)) || /^(wand|scroll|potion|staff) of /i.test(S(g.item)));
const MARKET = lazyList(() => D.items.filter(x => x.gp > 0 && x.cl && !/^(artifacts|other-|cursed)/.test(x.g || '')));
/** A random magic item worth 75% to 100% of a price. */
const marketSwap = v => { const L = MARKET().filter(x => x.gp <= v && x.gp >= v * 0.75); return L[Math.floor(Math.random() * L.length)] || null; };

Object.assign(HERO_ACTS, {
  luck8: a => { waitFor('Prepared Cheat', { add: 8 }); heroEnd(a.id); heroSay('Prepared Cheat: your next d20 roll here gets +8.'); },
  ko: a => { heroEnd(a.id); heroSet(heroHeld() + 1); heroSay('The target is out: your hero point is back.'); },
  up: a => { a.data = 'locked'; a.t = 'The target stayed up: not again in this fight.'; a.btns = []; heroSay('The point is spent, and no Five Knuckle Discount until the fight ends.'); },
  boom: a => { logRoll(a.n, [a.data.dice, '2d6'].filter(Boolean).join('+')); heroEnd(a.id); heroSay(`${a.n}: ${rolledTotal(PLAY.log[0])} damage.`); },
  dose: a => useOne(a, 'dose'), charge: a => useOne(a, 'chance roll'),
  harvest: a => { foundGear(`${a.data.what} (100 gp worth)`, 100, 'Fertile Ground (Life Soul)'); heroEnd(a.id); heroSay(`${a.data.what} worth 100 gp is on your gear list.`); },
});
function useOne(a, what) { a.left--; heroSay(`${a.n}: ${a.left} ${what}${a.left === 1 ? '' : 's'} left.`); if (a.left <= 0) heroEnd(a.id); }

/* ----- the abilities ----- */
const SOUL_FX = { 'soul-venom': 'immune:the downsides of drugs and drink =1' };
const soulEffects = () => { const e = soulHeld(); return e && SOUL_FX[e.id] ? parseEffects(SOUL_FX[e.id], `Soul kind: ${e.n}`) : []; };
const SOUL_ROLL = {
  'soul-probability': (r, w) => { const d = r.parts.find(p => p.dice === '1d20').rolls[0], twist = w && w.twist;
    if (r.sent) tagRoll(r, twist ? 'TWIST OF FATE: something unexpected but helpful, x3 on a natural 20 or 1' : 'Probability: something unexpected on a natural 20 or 1');
    else if (twist) tagRoll(r, d === 20 ? 'TWIST OF FATE x3: a massive turn of fate' : d === 1 ? 'TWIST OF FATE x3: an ultra disaster' : 'TWIST OF FATE: something unexpected but helpful');
    else if (d === 20) tagRoll(r, 'Probability: something unexpected and good'); else if (d === 1) tagRoll(r, 'Probability: something unexpected, for better or worse'); },
};
function soulOnRoll(r, waiting) { const e = soulHeld(); if (e && SOUL_ROLL[e.id]) SOUL_ROLL[e.id](r, waiting); }
// Fire Soul: a switch on the Play screen that doubles every attack row (finishRows, 38-table-effects.js)
ATTACK_OPTIONS.push({ n: 'Hitting a wall or door', has: () => hasSoul('soul-fire'), t: 'Fire Soul: double damage, and hardness is ignored', row: () => ({ times: 2, note: 'Fire Soul: double damage to walls and doors; ignores the hardness of buildings and unattended objects' }) });

const toolRow = (label, html) => `<div class="row small"><b>${esc(label)}</b> ${html}</div>`;
const soulBtn = (act, label, extra = '') => `<button class="btn" data-hero="${act}" ${extra}>${label}</button>`;
const SOUL_TOOLS = {
  'soul-clay': () => heroRunning('figurine').length ? '' : toolRow('Figurine', `Tiny, 1 hit point, Str 4, every other score 2; 5 minutes away from your touch. ${soulBtn('figurine', 'Animate one')}`),
  'soul-wild': R => { const b = jumpBonus(R); return toolRow('Running jumps', `${soulBtn('jump', `Long jump <b>${sgn(b)}</b>`, 'data-k="long"')}${soulBtn('jump', `High jump <b>${sgn(b)}</b>`, 'data-k="high"')} <span class="mut">On an average roll of 10: ${jumpFeet('long', 10 + b)} ft. long, ${jumpFeet('high', 10 + b)} ft. high (+${2 * C.level} and +${C.level} ft. from your soul are in it).</span>`); },
  'soul-fire': () => toolRow('Walls and doors', `Tick "Hitting a wall or door" under Attack options on the Play screen: every attack shows double damage.`),
  'soul-commerce': () => toolRow('Selling', `Your gear list sells for ${Math.round(tradeBonus() * 100)}% more, and 100 gp of loot becomes ${100 + Math.round(tradeBonus() * 100)} gp.`),
  'soul-electric': () => { const L = chargedGear(); return toolRow('Charges', L.length ? L.map(([g, i]) => `<span class="nowrap">${esc(g.item)}: ${soulBtn('charge', '−', `data-i="${i}" data-n="-1" aria-label="Use a charge of ${esc(g.item)}"`)} <b>${chargesLeft(g)}</b> of ${chargesMax(g)} ${soulBtn('charge', '+', `data-i="${i}" data-n="1" aria-label="Add a charge to ${esc(g.item)}"`)}</span>`).join(' ') : '<span class="mut">Wands, staves and devices on your gear list show here with their charges.</span>'); },
};
/** Choices that belong to a soul kind, made on its tab. */
const SOUL_PICKS = { 'soul-orthodoxy': R => orthodoxyTool(R) };
const soulPicks = R => { const e = soulHeld(), f = e && SOUL_PICKS[e.id]; return f ? f(R) : ''; };
const soulTools = R => { const e = soulHeld(), f = e && SOUL_TOOLS[e.id]; return f ? f(R) : ''; };
/** The buttons of SOUL_TOOLS: [data-hero] => (its data, R). */
const SOUL_CLICKS = {
  figurine: () => { heroStart({ kind: 'figurine', n: 'Animated figurine', t: 'Tiny, 1 hit point, Str 4, every other score 2. Obeys simple mental orders.', dur: '5 minutes without your touch' }); heroSay('The figurine moves. Only one at a time.'); },
  jump: (d, R) => { logRoll(d.k === 'high' ? 'High jump' : 'Long jump', attackExpr(jumpBonus(R)), { jump: d.k }); const r = PLAY.log[0]; heroSay(`${r.label}: ${r.sent ? `${d.k === 'high' ? 'a quarter of ' : ''}${rolledTotal(r)}, + ${jumpFeet(d.k, 0)} ft.` : `${jumpFeet(d.k, r.total)} ft.`}`); },
  charge: d => { const g = C.gear[+d.i]; if (g) addCharges(g, +d.n); },
};
