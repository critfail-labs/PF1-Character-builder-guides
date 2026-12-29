/* ---------- character profiles: the menu under the Gambit switch (Start tab) and the note about what is new ----------
   The rules are in 58-character-profiles.js. */
function profileCard() {
  const list = profileList(), held = C.profile && C.profile.id, p = profileOf(); if (!C.gambit || !(list.length || held)) return '';
  const items = p ? profileItems(p) : [], on = items.filter(x => x.has()), off = items.filter(x => !x.has()), named = !held && list.find(x => lc(x.name) === lc((C.name || '').trim()));
  const unknown = held && !p ? `<option value="${esc(held)}" selected>A character this builder doesn't have</option>` : '';
  const guides = p ? companionGuidesHere('animal').filter(g => g.profile) : [];
  return `<div class="profile"><div class="profpick"><label for="profilePick">Your character</label> <select id="profilePick"><option value="">Someone else</option>${unknown}${list.map(x => `<option value="${esc(x.id)}" ${x.id === held ? 'selected' : ''}>${esc(x.name)}</option>`).join('')}</select>
    ${named ? `<button type="button" class="btn small pri" data-prof="take" data-id="${esc(named.id)}">Use ${esc(named.name)}'s profile</button>` : ''}
    ${guides.map(g => `<button type="button" class="btn small" data-bguide="${esc(g.key)}">${esc(guideName(g))} guide</button>`).join('')}${helpBtn('profile', 'the character menu')}</div>
    ${helpText('profile', unknown ? 'What it already has stays. A newer builder has the rest.' : 'Brings in the rituals, boons and other things only this character has. When a new version of the builder adds something, it goes on your saved character by itself when you open it.')}
    ${unknown ? '<div class="small mut">What it already has stays.</div>' : ''}
    ${p ? (on.length ? `<details class="profhas" data-fold="profhas" ${HELP_OPEN.has('profhas') ? 'open' : ''}><summary>${on.length} from ${esc(p.name)}'s profile</summary>${on.map(x => esc(x.n)).join(', ')}</details>` : `<div class="small mut">${items.length ? 'Nothing is on.' : `Nothing is in ${esc(p.name)}'s profile yet.`}</div>`) : ''}
    ${off.length ? `<div class="small"><span class="mut">Taken off: ${off.map(x => esc(x.n)).join(', ')}.</span> <button type="button" class="btn small" data-prof="back">Put back</button></div>` : ''}</div>`;
}
/** Says what profileSync() did, in the rules panel. After the current work, so that the message of a build just loaded isn't lost. */
function profileTell(news) {
  if (!news) return; const p = profileOf(), line = (t, l) => l.length ? `<p><b>${t}</b> ${l.map(esc).join(', ')}</p>` : '';
  setTimeout(() => { const r = document.getElementById('rule'), h = `<div class="profnews"><h3>From ${esc(p.name)}'s profile</h3>${line('New:', news.fresh)}${line('Changed:', news.changed)}${line('No longer yours:', news.gone)}<p class="small">Saved with the character. Press Save to keep it in your character file too.</p></div>`;
    r.querySelector('.profnews')?.remove(); // an older note
    if (r.classList.contains('on') && r.querySelector('h3')) r.insertAdjacentHTML('beforeend', h); else showRule(h); }, 0);
}
document.addEventListener('change', e => { if (e.target.id === 'profilePick') { confirmReplace(); profileChoose(e.target.value); render(); document.getElementById('profilePick')?.focus(); } });
document.addEventListener('click', e => {
  const b = e.target.closest('[data-prof]'); if (!b) return; confirmReplace();
  if (b.dataset.prof === 'take') profileChoose(b.dataset.id); else { const p = profileOf(); if (p) for (const it of profileItems(p)) if (!it.has()) it.give(); }
  render();
});
