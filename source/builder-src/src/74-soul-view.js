/* ---------- SoulKind tab and the hero point tracker ----------
   The tab is only for choosing: which soul kind, what it asks to pick, and reading what it does and costs. Hero points are
   tracked and spent in two places, the character sheet and "Hit points & conditions" (the Play screen), with the same buttons.
   The rules are in 57-hero-points.js, 57-soul-kinds.js and 57-soul-orthodoxy.js; this is what shows them:
     VIEWS.soulkind   the tab (with the Gambit house rules, or when a pack brings soul kinds): the chosen one in full on
                      top, then all of them to pick from with a search box; nothing is spent here
     heroCard(R)      the tracker card of the Play screen
     sheetHero(R)     "Hero points" and "Soul kind" on page 1 of the character sheet (buttons don't print)
     heroAnyone(R)    what anyone can do with a point, folded: both places
     heroOnePage()    the line of the one-page summary
   Every button is [data-hero]; a use reads the fields beside it ([data-hf]). */
const soulTab = () => !!C.gambit || soulKinds().length > 0;
const heroDots = () => { const have = heroHeld(), max = heroMax(); return `<span class="hdots" role="group" aria-label="${have} of ${max} hero points">${Array.from({ length: max }, (_, i) => `<button class="hdot ${i < have ? 'on' : ''}" data-hero="dot" data-n="${i + 1}" aria-label="${i + 1} hero point${i ? 's' : ''}"></button>`).join('')}</span>`; };
const heroCount = () => `${heroDots()} <b class="hnum">${heroHeld()}</b> <span class="mut">of ${heroMax()}</span> <span class="noprint">${soulBtn('minus', '−', 'aria-label="One hero point less"')}${soulBtn('plus', '+', 'aria-label="One hero point more"')}${soulBtn('level', `New level: +${heroGain()}`, 'title="Level up in the builder adds it by itself"')}</span>`;
const heroSaid = () => HERO_SAID ? `<p class="hsaid ${HERO_SAID.bad ? 'bad' : ''} noprint" role="status">${esc(HERO_SAID.t)}</p>` : '';
/** One use: what it does, its fields and its button. */
const heroUseRow = (u, R) => { const cost = u.cost || 1; return `<div class="huse"><div><b>${esc(u.n)}</b> <span class="small mut">(${cost} hero point${cost > 1 ? 's' : ''})</span> <span class="small">${esc(u.t)}</span></div><div class="row noprint">${u.form ? u.form(R) : ''}<button class="btn pri" data-hero="use" data-id="${esc(u.id)}" ${heroHeld() < cost ? 'disabled title="Not enough hero points"' : ''}>Spend ${cost === 1 ? 'a point' : cost + ' points'}</button></div></div>`; };
const heroDur = a => a.left != null ? `${a.left} left${a.dur ? ', ' + a.dur : ''}` : a.days ? `${a.days} day${a.days > 1 ? 's' : ''} left` : a.rounds ? `${a.rounds} round${a.rounds > 1 ? 's' : ''}` : a.fight ? 'this fight' : a.dur || '';
/** What is waiting for the next roll and what is running. */
function heroRunningHtml() {
  const H = heroState(), w = H.next; if (!w && !H.active.length) return '';
  return `<div class="hrun">${w ? `<div><b>Next d20 roll</b> <span class="small">${esc([w.add ? `${w.n} ${sgn(w.add)}` : '', w.twist ? 'Twist Of Fate' : ''].filter(Boolean).join(', '))}</span> ${soulBtn('nonext', 'Drop it')}</div>` : ''}
    ${H.active.map(a => `<div><b>${esc(a.n)}</b> <span class="small mut">${esc(heroDur(a))}</span> <span class="small">${esc(a.t)}</span> <span class="noprint">${[...(a.btns || []), ['end', 'End']].map(([k, n]) => soulBtn('act', esc(n), `data-id="${esc(a.id)}" data-k="${esc(k)}"`)).join('')}</span></div>`).join('')}</div>`;
}
/** Buttons under a roll in the log: the newest few d20 rolls can still be changed with a point. */
const heroRollButtons = (r, i) => heroOn() && i < 6 && isD20(r) && !r.gone && heroHeld() ? ` ${soulBtn('log', 'Reroll', `data-id="reroll" data-i="${i}" title="Spends a hero point"`)}${r.after || (r.tags || []).some(t => /\+8$/.test(t)) ? '' : soulBtn('log', '+4', `data-id="after" data-i="${i}" title="Spends a hero point"`)}` : '';
const heroAnyone = R => `<details class="noprint" data-hopen="uses" ${HERO_OPEN.uses ? 'open' : ''}><summary>What anyone can do with a point</summary>${HERO_USES.map(u => heroUseRow(u, R)).join('')}<p class="hint">One point a round in a fight${hasSoul('soul-light') ? ' (Shadow sink is extra)' : ''}. A new day does not bring points back; a new level gives ${heroGain()}${C.gambit ? ', and your GM can hand them out' : ''}. A hero point can't undo what another hero point did.</p></details>`;
function heroCard(R) {
  const e = soulHeld(); if (!heroOn()) return '';
  return `<div class="card hero"><h2>Hero points ${C.gambit ? '<span class="pill p-house">HOUSE RULE</span>' : ''} ${ruleLink('rule', 'Using Hero Points', 'rule')}</h2><div class="row">${heroCount()}</div>${heroSaid()}${heroRunningHtml()}
    ${e ? `<h3>${esc(e.n)}</h3><p class="small">${esc(soulAbility(e))}</p>${soulTools(R)}` : ''}${soulUses().map(u => heroUseRow(u, R)).join('')}
    ${heroAnyone(R)}</div>`;
}
const HERO_OPEN = { uses: false };

/* ----- character sheet ----- */
/** A use in words, with what it costs. */
const soulUseText = u => `<p><b>${esc(u.n)}</b> (${u.cost || 1} hero point${u.cost > 1 ? 's' : ''}): ${esc(u.t)}</p>`;
function sheetHero(R) {
  const e = soulHeld(); let h = '';
  if (heroOn()) h += shead('Hero points') + `<div class="shero"><div>${heroCount()}</div>${heroSaid()}${heroRunningHtml()}
    <p class="snote">+${heroGain()} at each new level, ${heroMax()} at most; a new day brings none back. ${HERO_USES.map(u => esc(u.n) + (u.cost ? ` (${u.cost})` : '')).join(' · ')}.</p>${heroAnyone(R)}</div>`;
  if (e) { const reads = [...hbReadouts(e).map(([n, v]) => `${n} ${v}`), soulSheetLine(R)].filter(Boolean), tools = soulTools(R);
    h += shead(`Soul kind: ${e.n}`) + `<div class="shero"><p><b>Ability:</b> ${esc(soulAbility(e))}${reads.length ? ` <b>${esc(reads.join('; '))}.</b>` : ''}</p>${tools ? `<div class="noprint">${tools}</div>` : ''}${soulUses().filter(u => u.soul).map(u => heroOn() ? heroUseRow(u, R) : soulUseText(u)).join('')}</div>`; }
  return h;
}
/** The numbers of a soul kind worked out for this character, in words. */
function soulSheetLine(R) {
  if (hasSoul('soul-wild')) return `Jump checks ${sgn(jumpBonus(R))} with a running start`;
  if (hasSoul('soul-commerce')) return `Gear sells for ${Math.round(tradeBonus() * 100)}% more`;
  const b = borrowed(); return b ? `${b.cls}: ${b.n}${borrowedSub(b) ? ` (${borrowedSub(b).n})` : ''}, as level ${C.level}${b.ask ? ', ask your GM' : ''}` : '';
}
const heroOnePage = () => { const e = soulHeld(); return (heroOn() ? `<h2>Hero points <span class="mut">${heroHeld()} of ${heroMax()}</span></h2><p>${Array.from({ length: heroMax() }, (_, i) => `<span class="hdot ${i < heroHeld() ? 'on' : ''}"></span>`).join('')}</p>` : '') + (e ? `<h2>${esc(e.n)}</h2><p class="small">${esc(e.summary || soulAbility(e))}</p>` : ''); };

/* ----- the tab ----- */
const SOULV = { q: '' };
VIEWS.soulkind = R => {
  hbSync(); const list = soulKinds(), e = soulHeld();
  if (!list.length) return '<div class="card"><h2>SoulKind</h2><p>No soul kinds are loaded for this character. They come with the Gambit pack on the <a href="#" data-tab="homebrew">Homebrew tab</a>.</p></div>';
  const row = x => { const on = x === e; return `<div class="hbrow soulrow${on ? ' on' : ''}" data-q="${esc(hbQ(x))}"><label class="hbpick"><input type="radio" name="soul" data-hb="${esc(x.id)}" ${on ? 'checked' : ''}> <b>${esc(x.n)}</b></label> <a href="#" class="small" data-act="hbText" data-id="${esc(x.id)}">full text</a><div class="small">${esc(x.summary || soulAbility(x))}</div></div>`; };
  const traders = C.gambit ? `<p class="small"><label>Other Commerce Souls in your party ${inp('hero.traders', 'number', 'min="0" max="12" style="width:4em"')}</label> ${tradeBonus() ? `Your gear sells for <b>${Math.round(tradeBonus() * 100)}% more</b>.` : '<span class="mut">With one, everyone in the party sells for 10% more.</span>'}</p>` : '';
  const facts = e ? hbReadouts(e) : [];
  let h = e ? `<div class="card soul"><h2>${esc(e.n)} <span class="pill p-house">HOMEBREW</span> <a href="#" class="small" data-act="hbText" data-id="${esc(e.id)}">full text</a></h2>
      <p>${esc(soulAbility(e))}</p>${facts.length ? `<table class="bd small">${facts.map(([n, v]) => `<tr><td><b>${esc(n)}</b></td><td>${esc(v)}</td></tr>`).join('')}</table>` : ''}${soulPicks(R)}${soulUses().filter(u => u.soul).map(soulUseText).join('')}${heroOn() ? '<p class="hint">Hero points are spent on the character sheet or in Hit points &amp; conditions.</p>' : ''}</div>` : '';
  if (e) h += ritualCard() + powersCard(); // ritual paths and soul jars (74-soul-rituals-view.js), extra powers (74-custom-powers-view.js): above the long list once a soul kind is picked
  h += `<div class="card"><h2>${e ? 'Change your soul kind' : 'Pick your soul kind'} <span class="small mut">one of ${list.length}</span></h2>${traders}
    <input id="soulq" placeholder="Search soul kinds (shadows, poison, machines...)" value="${esc(SOULV.q)}" autocomplete="off" style="width:100%">
    <div class="soulgrid">${list.map(row).join('')}</div>
    ${e ? `<label class="hbpick small"><input type="radio" name="soul" data-hbnone="soul-kind"> No soul kind</label>` : ''}</div>`;
  if (!e) h += ritualCard() + powersCard();
  setTimeout(soulFilter, 0); return h;
};
function soulFilter() { const words = lc(SOULV.q).split(/\s+/).filter(Boolean); for (const el of document.querySelectorAll('.soulrow')) el.hidden = !words.every(w => el.dataset.q.includes(w)); }
document.addEventListener('input', e => { if (e.target.id === 'soulq') { SOULV.q = e.target.value; soulFilter(); } });
STEP_TODO.soulkind = () => [{ t: 'Pick a soul kind', done: !!soulHeld() }, ...(hasSoul('soul-orthodoxy') ? [{ t: 'Pick the class ability of your Orthodoxy Soul', done: !!borrowed() }] : [])];
TAB_CLEAR.soulkind = { what: 'the soul kind, its choices and running effects, the ritual paths and the soul jars (hero points stay)', keys: ['souls'], after: c => { for (const e of HBP.entries) if (e.type === 'soul-kind') delete (c.homebrew || {})[e.id]; Object.assign(heroState(), { active: [], next: null }); } };

/* ----- buttons ----- */
const HERO_CLICKS = Object.assign({
  minus: () => heroSet(heroHeld() - 1), plus: () => heroSet(heroHeld() + 1), dot: d => heroSet(heroHeld() === +d.n ? +d.n - 1 : +d.n),
  level: () => { const was = heroHeld(); heroSet(was + heroGain()); heroSay(heroHeld() === was ? `You already have ${was}, the most you can hold.` : `New level: ${was} to ${heroHeld()} hero points.`); },
  nonext: () => { const w = heroState().next; heroState().next = null; if (w && w.paid) { heroSet(heroHeld() + 1); heroSay('Dropped; the point is back.'); } },
  act: (d, R) => heroAct(d.id, d.k, R), log: (d, R) => heroUse(d.id, { i: +d.i }, R),
  use: (d, R, el) => { const f = {}; for (const x of el.closest('.huse').querySelectorAll('[data-hf]')) f[x.dataset.hf] = x.value; heroUse(d.id, f, R); },
}, SOUL_CLICKS);
document.addEventListener('click', e => {
  const b = e.target.closest('[data-hero]'); if (!b || !HERO_CLICKS[b.dataset.hero]) return;
  e.preventDefault(); HERO_SAID = null; HERO_CLICKS[b.dataset.hero](b.dataset, PREFS.mode === 'play' && PLAY_R || tableCalc(R), b); PLAY.stale = false; render();
});
document.addEventListener('toggle', e => { const d = e.target.dataset; if (d && d.hopen) HERO_OPEN[d.hopen] = e.target.open; }, true);
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.dataset && e.target.dataset.hf) { e.preventDefault(); e.target.closest('.huse').querySelector('[data-hero="use"]').click(); } });
