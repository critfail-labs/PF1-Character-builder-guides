/* ---------- hero points: the tracker, spending and what a spent point does ----------
   Advanced Player's Guide pg. 322; on with "Hero points" under Campaign settings or with the Gambit house rules (heroOn).
   What is held is part of the character (C.hero) and a new day never refills it.
     C.hero = { pts      points held; null = never touched: the starting amount
                next     what waits for the next d20 roll on the Play screen: { n, add, twist, paid } or null
                active   what is running: [{ id, kind, n, t, ... }], see heroStart()
                round    the round a point was last spent in (one a round), 0 = none this fight
                traders  other Commerce Souls in the party (57-soul-kinds.js) }
   A use, general (HERO_USES) or of a soul kind (SOUL_USES, 57-soul-kinds.js):
     { id, n, t (what it does), cost (1), free (doesn't count for one a round), form(R) => fields shown beside its button,
       go(x) => message | { no: why it can't be done } }     x: { f: the fields by name, R, P: playState(), use }
   heroUse(id, fields) is the only place that takes points. The view is 74-soul-view.js; dice are rolled in 94-play.js,
   which calls heroOnRoll() for every d20 so a waiting bonus lands on the right roll. */
const heroOn = () => (!!C.gambit || optOn('hero')) && !C.cohort; // cohorts, companions and familiars get none
const HERO_BLANK = () => ({ pts: null, next: null, active: [], round: 0, traders: 0 });
/** C.hero with every field; always the same object, so it can be held on to while it changes. */
const heroState = () => { const H = C.hero = C.hero || {}; for (const [k, v] of Object.entries(HERO_BLANK())) if (H[k] === undefined) H[k] = v; return H; };
const heroFeat = n => hasFeat(n);
const heroicRace = () => racialTexts().some(([n]) => /^heroic$/i.test(n));
/** Three at most; Hero's Fortune: five. */
const heroMax = () => heroFeat("Hero's Fortune") ? 5 : 3;
/** Points for a new level: 1, or 2 with Blood of Heroes or the Heroic racial trait, 3 with both. */
const heroGain = () => 1 + (heroFeat('Blood of Heroes') ? 1 : 0) + (heroicRace() ? 1 : 0);
/** Every character starts with 1, whatever the level; Hero's Fortune gives 1 more. */
const heroFirst = () => 1 + (heroFeat("Hero's Fortune") ? 1 : 0);
const heroHeld = () => { const p = heroState().pts; return Math.max(0, Math.min(heroMax(), p == null ? heroFirst() : +p || 0)); };
const heroSet = n => { heroState().pts = Math.max(0, Math.min(heroMax(), n)); };
const heroRoundNow = () => +(C.used.round || 1);
/** What happened last, shown on the tracker: { t, bad }. Not saved. */
let HERO_SAID = null;
const heroSay = (t, bad) => { HERO_SAID = t ? { t, bad: !!bad } : null; };

/* ----- things that run for a while ----- */
let HERO_ID = 0;
/** Starts an effect: { kind, n, t, dur (shown), days, rounds, left (charges), fight (until the fight ends), keep (until ended by hand), data, btns: [[action, label]] }. Without days, rounds or keep it ends with a new day. */
function heroStart(a) { const H = heroState(); const x = Object.assign({ id: Date.now().toString(36) + (HERO_ID++).toString(36) }, a); H.active.push(x); return x; }
const heroRunning = kind => heroState().active.filter(a => a.kind === kind);
const heroEnd = id => { const H = heroState(); H.active = H.active.filter(a => a.id !== id); };
/** What the buttons of a running effect do: action => (effect, R). */
const HERO_ACTS = { end: a => { heroEnd(a.id); heroSay(`${a.n} ended.`); } };
function heroAct(id, act, R) { const a = heroState().active.find(x => x.id === id); if (a && HERO_ACTS[act]) HERO_ACTS[act](a, R); }
/** A new day: effects measured in days lose one, the shorter ones end. Points stay as they are. */
function heroNewDay() { const H = heroState(); H.round = 0; H.next = null;
  H.active = H.active.filter(a => { if (a.keep) return true; if (!(a.days > 1)) return false; a.days--; return true; }); }
function heroNextRound() { const H = heroState(); for (const a of H.active) if (a.rounds != null) a.rounds--; H.active = H.active.filter(a => a.rounds == null || a.rounds > 0); }
function heroEndFight() { const H = heroState(); H.round = 0; H.active = H.active.filter(a => !a.fight && a.rounds == null); }

/* ----- the next roll and the last one ----- */
const isD20 = r => !!r && !r.bad && !r.note && r.parts.filter(p => /^1d20$/.test(p.dice || '')).length === 1;
/** Adds to a roll in the log: { n: total, src }. */
const addToRoll = (r, v, src) => { r.parts.push({ n: v, src }); r.total += v; };
const tagRoll = (r, t) => { r.tags = [...(r.tags || []), t]; };
/** Luck of Heroes: a point paid for a reroll or for a bonus before the roll comes back on a natural 16 or higher. */
function luckOfHeroes(r) { if (r.sent) { if (heroFeat('Luck of Heroes')) tagRoll(r, 'Luck of Heroes: on a natural 16 or higher, add the point back'); return; } const d = r.parts.find(p => p.dice === '1d20').rolls[0]; if (d < 16 || !heroFeat('Luck of Heroes')) return; heroSet(heroHeld() + 1); tagRoll(r, 'Luck of Heroes: point back'); }
/** Called for every roll in the log (logRoll, 94-play.js): puts what is waiting on it. True when something changed. */
function heroOnRoll(r) {
  if (!heroOn() || !isD20(r)) return false;
  const H = heroState(), w = H.next; H.next = null; soulOnRoll(r, w); if (!w) return false;
  if (w.add) { addToRoll(r, w.add, w.n); tagRoll(r, `${w.n} ${sgn(w.add)}`); }
  if (w.paid) luckOfHeroes(r);
  return true;
}
const waitFor = (n, more) => { const H = heroState(), w = H.next || {}; H.next = Object.assign({}, w, more, { n: more.add && !(w.add >= more.add) ? n : w.n || n, add: Math.max(w.add || 0, more.add || 0) }); }; // two luck bonuses don't add up
/** The result of a roll in words: Roll20's own dice aren't known here (r.sent, logRoll). */
const rolledTotal = r => r.sent ? 'the result in Roll20\'s chat' : r.total;
const lastD20 = i => i != null ? (isD20(PLAY.log[i]) ? PLAY.log[i] : null) : PLAY.log.find(isD20) || null;

/* ----- what a point can do for anyone ----- */
/** Daily uses and spell slots that are ticked off: [[key, name]]. */
function usedUp(R) {
  const out = resourcesOf(R).filter(r => r.day !== false && !r.item && +(C.used[r.key] || 0) > 0).map(r => [r.key, r.n]);
  for (const x of allSlots(R)) if (x.spent) out.push([x.key, `${x.n || 'open slot'} (${nth(x.s)}-level slot${x.as ? `, lost for ${x.as}` : ''})`]);
  for (const K of (R.casterCalc || []).filter(K => K.SB.spont)) for (const s of Object.keys(K.spd)) { const k = (K.ci.idx ? 'sp' + K.ci.idx + '_' : 'sp') + s; if (+(C.used[k] || 0) > 0) out.push([k, `${K.ci.cls} ${s}${ordSuffix(+s)}-level spell`]); }
  return out;
}
const heroSel = (name, opts, label) => `<select data-hf="${name}" aria-label="${esc(label)}">${opts.map(([v, n]) => `<option value="${esc(v)}">${esc(n)}</option>`).join('')}</select>`;
const HERO_USES = [
  { id: 'bonus', n: 'Bonus before a roll', t: '+8 luck bonus on your next d20 roll (+4 when it is for an ally).', form: () => heroSel('who', [['me', 'my next roll: +8'], ['ally', "an ally's roll: +4"]], 'Who gets the bonus'),
    go: ({ f }) => { if (f.who === 'ally') return 'Your ally adds +4 to one d20 roll, before rolling (+2 after).'; if ((heroState().next || {}).add >= 8) return { no: 'A +8 is already waiting for your next roll.' }; waitFor('Hero point', { add: 8, paid: true }); return 'Your next d20 roll here gets +8.'; } },
  { id: 'after', n: 'Bonus after a roll', t: '+4 luck bonus on the d20 roll you just made, before you know how it turns out.',
    go: ({ f }) => { const r = lastD20(f.i); if (!r) return 'Add +4 to the d20 roll you just made.'; if (r.after || r.gone) return { no: r.gone ? 'That roll was replaced.' : 'That roll already has the +4.' }; if ((r.tags || []).some(t => /\+8$/.test(t))) return { no: 'That roll already has a +8 luck bonus, and luck bonuses don\'t add up.' };
      r.after = true; addToRoll(r, 4, 'Hero point'); tagRoll(r, 'Hero point +4'); return `${r.label}: ${r.sent ? 'add +4 to the result in Roll20\'s chat' : `now ${r.total}`}.`; } },
  { id: 'reroll', n: 'Reroll', t: 'Roll the d20 roll you just made again and take the second result, even if it is worse.',
    go: ({ f }) => { const r = lastD20(f.i); if (!r) return 'Roll that d20 again and take the second result.'; if (r.gone) return { no: 'That roll was already rolled again.' };
      const x = logRoll(r.label.replace(/ \(rolled again\)$/, '') + ' (rolled again)', r.expr, { dmg: r.dmg, dmgExpr: r.dmgExpr, crit: r.crit, jump: r.jump }); r.gone = true; const e = PLAY.log[0]; luckOfHeroes(e); return `${r.label}: ${r.sent || x.sent ? `rolled again, take ${rolledTotal(x)}` : `${r.total} became ${x.total}`}.`; } },
  { id: 'recall', n: 'Recall', t: 'Get back a spell you already cast or a limited ability you already used.', form: R => { const u = usedUp(R); return u.length ? heroSel('key', u, 'What to get back') : '<span class="small mut">nothing is used up yet</span>'; },
    go: ({ f, R }) => { const u = usedUp(R).find(([k]) => k === f.key); if (!u) return { no: 'Nothing is used up yet.' }; const x = spellSlotAt(R, u[0]); if (x) spendSlot(x, { back: true }); else C.used[u[0]] = Math.max(0, +C.used[u[0]] - 1); return `One use of ${u[1]} is back.`; } },
  { id: 'extra', n: 'Extra action', t: 'One more standard or move action on your turn.', go: () => 'Take one more standard or move action this turn.' },
  { id: 'act', n: 'Act out of turn', t: 'Take your turn at once; you act on that count from now on. If you already acted this round, only a move or a standard action.', go: () => 'Act now. Your initiative moves to this count.' },
  { id: 'inspire', n: 'Inspiration', t: 'Ask the GM for one hint about what to do next.', go: () => 'Ask your GM for a hint. If there is nothing to tell, the point is not spent.' },
  { id: 'special', n: 'Special', t: 'Try something the rules don\'t normally allow, if the GM agrees.', go: () => 'Ask your GM: something almost impossible may work.' },
  { id: 'cheat', n: 'Cheat death', cost: 2, free: true, t: 'Two points: how you live is up to the GM; you are left stable with negative hit points.',
    go: ({ P }) => { P.hp = -1; P.stable = true; return 'You are alive: stable at -1 hit points.'; } },
];
const heroUses = () => [...HERO_USES, ...soulUses()];
/** Spends the points for a use and does what it does. fields: the values beside its button. Returns true when it was done. */
function heroUse(id, f = {}, R = PLAY_R) {
  const u = heroUses().find(x => x.id === id); if (!u || !heroOn()) return false;
  const H = heroState(), cost = u.cost || 1, have = heroHeld(), now = heroRoundNow();
  if (have < cost) { heroSay(`${u.n} costs ${cost} hero point${cost > 1 ? 's' : ''}; you have ${have}.`, true); return false; }
  H.pts = have - cost;
  const said = u.go ? u.go({ f, R, P: playState(), use: u }) : u.t;
  if (said && said.no) { H.pts = have; heroSay(said.no, true); return false; } // a use that says no has changed nothing yet
  const twice = !u.free && H.round === now; if (!u.free) H.round = now;
  heroSay(`${u.n}: ${said || 'done.'}${!twice ? '' : now > 1 ? ` You already spent a point in round ${now}; the rule is one a round.` : ' (In a fight: one point a round.)'}`);
  PLAY.log.unshift({ label: `Hero point: ${u.n}`, note: said || u.t }); PLAY.log.length = Math.min(PLAY.log.length, 30);
  return true;
}
