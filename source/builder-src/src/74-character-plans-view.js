/* ---------- the builds of a character profile, one of the lists of ready-made builds on the Start tab ----------
   The rules are in 58-character-plans.js, the guide of each build in character-guides/ (tools/character_guides.py). */
const planFeatLine = b => `${b.bought.join(', ')} · ${Object.entries(b.feats).map(([l, n]) => `${l} ${n}`).join(' · ')}`;
function planCard(p) {
  const P = p && p.plan; if (!P) return ''; const fits = planFits(P), f = C.profile.fill, used = f && planBuild(f.build), who = esc(p.name);
  const row = b => { const on = used === b; return `<div class="planbox ${on ? 'on' : ''}" data-planrow="${esc(b.id)}"><div><b>${esc(b.n)}</b>${b.best ? ' <span class="small mut">recommended</span>' : ''}${on ? ' <span class="small ok">in use</span>' : ''}</div>
      <div class="small">${esc(b.text)}</div><div class="small mut">${esc(planFeatLine(b))}</div>
      <div class="row"><button type="button" class="btn small ${on || used || !b.best ? '' : 'pri'}" data-plan="${esc(b.id)}" ${fits ? '' : 'disabled'}>${on ? 'Fill in again' : used ? 'Switch to this' : 'Fill in the blanks'}</button> ${guideBtn(guideKeyOf(`${p.name}|${b.n}`))}</div></div>`; };
  const now = !fits ? `For ${who}'s own character file` : !used ? `${P.builds.length} builds to try` : f.level !== C.level ? `<span class="warn">${esc(used.n)}, filled in at level ${f.level}: ${who} is level ${C.level} now</span>` : `In use: ${esc(used.n)}`;
  return section({ id: 'plans', cls: 'plans', name: `Fill in ${who}'s blanks`, now, body: `
    ${fits ? '' : `<div class="issue">These are for ${who}, a ${esc([P.arch, P.cls].filter(Boolean).join(' '))}. Open ${who}'s character file first.</div>`}
    ${used && f.level !== C.level ? `<div class="issue">${who} is level ${C.level} now; this was filled in at level ${f.level}. <button type="button" class="btn small pri" data-plan="${esc(used.id)}">Fill in for level ${C.level}</button></div>` : ''}
    <div class="hint">Fills only what is still empty, up to level ${C.level}: feats, trait, skill ranks, languages, spells, skinshaping and the companion. What you chose yourself stays, and so does your inventory; ${esc(P.items.map(i => HBP.byId.get(i)).filter(Boolean).map(e => e.n.replace(/:.*$/, '')).join(' and '))} are added to it. Another build replaces what the last one filled in.</div>
    <div class="planrows">${P.builds.map(row).join('')}</div>${used ? `<button type="button" class="btn small" data-plan="">Take out what ${esc(used.n)} filled in</button>` : ''}` });
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-plan]'); if (!b) return; const id = b.dataset.plan, before = (planBuild((C.profile.fill || {}).build) || {}).n; confirmReplace();
  if (!id) { planTakeOut(); render(); return showRule(`<h3>Taken out</h3><p>What ${esc(before)} filled in is empty again. Changes you made since then stay, and so does your gear.</p>`); }
  const out = planFill(id); render(); if (!out) return;
  showRule(`<h3>${esc(planBuild(id).n)}, level ${C.level}</h3>${out.picks.length ? `<ul class="small">${picksList(out.picks)}</ul>` : '<p>Nothing was empty, so nothing changed.</p>'}${out.left.length ? `<p class="small"><b>No open slot for:</b> ${out.left.map(esc).join(', ')}. To try ${out.left.length > 1 ? 'them' : 'it'}, empty a slot on the Feats tab or buy a feat there, then fill in again.</p>` : ''}<p class="small">Undo replace (top bar) takes it all back.</p>`);
});
