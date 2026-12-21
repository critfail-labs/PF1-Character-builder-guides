/* ---------- Feats tab: moving and clearing feats between slots ----------
   Drag a feat by its name (press on the feat box and move) or by its ⠿ handle onto another slot: the two slots swap
   feats (an empty slot just takes it). A press on the feat box without moving still edits it as usual.
   Alt+↑ / Alt+↓ in a feat box does the same with the slot above or below; the "clear" button empties a slot.
   Granted feats (archetype bonus feats, s.fixed) neither move nor take a dropped feat. Each slot's feat is stored
   in C.feats[key] or, for added bonus slots, C.bonusFeats[i].n: slotFeat/setSlotFeat hide that difference.
   Moving never changes the feat itself: the prerequisite check at the new level shows at once in the table. */
const movableSlot = s => !!s && !s.fixed;
const slotByKey = k => featSlots().find(s => s.key === k);
function slotFeat(s) { return (s.bonus != null ? C.bonusFeats[s.bonus].n : C.feats[s.key]) || ''; }
function setSlotFeat(s, n) {
  if (s.bonus != null) C.bonusFeats[s.bonus].n = n || '';
  else if (n) C.feats[s.key] = n;
  else delete C.feats[s.key];
}
/** Swap the feats in two slots (by key). Returns false when either slot can't take part. */
function swapFeatSlots(ka, kb) {
  const a = slotByKey(ka), b = slotByKey(kb);
  if (!movableSlot(a) || !movableSlot(b) || a.key === b.key) return false;
  const na = slotFeat(a), nb = slotFeat(b); setSlotFeat(a, nb); setSlotFeat(b, na); return true;
}
/** Empty a slot and point the feat browser at it, so the next Take or typed feat lands there. */
function clearFeatSlot(k) { const s = slotByKey(k); if (!movableSlot(s)) return false; setSlotFeat(s, ''); FB.slot = k; return true; }
// Row parts for VIEWS.feats (70-views.js)
const featDragHandle = s => movableSlot(s) ? `<span class="fdrag" data-fdrag="${esc(s.key)}" title="Drag onto another slot to move this feat there (the two swap). Keyboard: Alt+↑ / Alt+↓ in the feat box.">⠿</span>` : '';
const featClearBtn = (s, n) => movableSlot(s) && n ? `<button class="btn fclr" data-act="clrFeat" data-k="${esc(s.key)}" title="Empty this slot">clear</button>` : '';
// a movable slot's filled feat box is also a drag source (class fmove: grab cursor until it has the focus)
const featBoxAttrs = (s, n) => movableSlot(s) && n ? ' class="fmove" title="Drag to another slot to move this feat, or click to edit it"' : '';
const refocusFeat = k => { const el = document.querySelector(`tr[data-fslot="${CSS.escape(k)}"] input[list="featList"]`); if (el) el.focus(); };

/* Dragging, with pointer events (HTML5 drag and drop can't start from a text box). A press on a handle, or on a
   filled feat box that doesn't have the focus, arms a drag; moving 5 px starts it (a ghost with the feat's name
   follows the pointer, the slot under it is highlighted, the page scrolls near the window's top and bottom edges);
   releasing over another movable slot swaps the two. Released without moving, a feat box gets the focus as if
   clicked. Escape cancels. A focused feat box is left alone, so text can be selected in it. */
const FD = { on: false, from: null, box: null, x: 0, y: 0, ghost: null, over: null, scroll: 0 };
function fdClear() {
  document.querySelectorAll('tr.fdrop,tr.fdragging').forEach(x => x.classList.remove('fdrop', 'fdragging'));
  if (FD.ghost) FD.ghost.remove(); document.body.classList.remove('fdrag-on'); clearInterval(FD.scroll);
  Object.assign(FD, { on: false, from: null, box: null, ghost: null, over: null, scroll: 0 });
}
const fdRowAt = (x, y) => { const el = document.elementFromPoint(x, y); const r = el && el.closest('tr[data-fslot]'); return r && r.dataset.fslot !== FD.from ? r : null; };
document.addEventListener('pointerdown', e => {
  if (e.button !== 0) return;
  const h = e.target.closest && e.target.closest('[data-fdrag]');
  const box = !h && e.target.matches && e.target.matches('tr[data-fslot] input.fmove') && document.activeElement !== e.target ? e.target : null;
  if (!h && !box) return;
  e.preventDefault(); // no focus or text selection until we know it's a click
  Object.assign(FD, { from: (h || box).closest('tr').dataset.fslot, box, x: e.clientX, y: e.clientY });
});
document.addEventListener('pointermove', e => {
  if (!FD.from) return;
  if (!FD.on) {
    if (Math.abs(e.clientX - FD.x) + Math.abs(e.clientY - FD.y) < 5) return;
    FD.on = true; const row = document.querySelector(`tr[data-fslot="${CSS.escape(FD.from)}"]`); if (row) row.classList.add('fdragging');
    const g = FD.ghost = document.createElement('div'); g.className = 'fghost'; g.textContent = slotFeat(slotByKey(FD.from) || {}) || '(empty slot)';
    document.body.appendChild(g); document.body.classList.add('fdrag-on');
    FD.scroll = setInterval(() => { if (FD.dy) window.scrollBy(0, FD.dy); }, 30);
  }
  FD.ghost.style.left = e.clientX + 12 + 'px'; FD.ghost.style.top = e.clientY + 8 + 'px';
  FD.dy = e.clientY < 60 ? -14 : e.clientY > innerHeight - 60 ? 14 : 0;
  const r = fdRowAt(e.clientX, e.clientY);
  if (r !== FD.over) { if (FD.over) FD.over.classList.remove('fdrop'); FD.over = r; if (r) r.classList.add('fdrop'); }
});
document.addEventListener('pointerup', e => {
  if (!FD.from) return;
  const { on, from, box } = FD; const r = on ? fdRowAt(e.clientX, e.clientY) : null; fdClear();
  if (!on) { if (box) { box.focus(); const n = box.value.length; box.setSelectionRange(n, n); } return; }
  if (r && swapFeatSlots(from, r.dataset.fslot)) render();
});
document.addEventListener('pointercancel', fdClear);
document.addEventListener('keydown', e => { if (e.key === 'Escape' && FD.from) fdClear(); });

// Alt+↑ / Alt+↓ in a feat box: swap with the nearest movable slot above or below, keeping the focus on the feat
document.addEventListener('keydown', e => {
  if (!e.altKey || (e.key !== 'ArrowUp' && e.key !== 'ArrowDown')) return;
  const row = e.target.closest && e.target.closest('tr[data-fslot]'); if (!row || e.target.getAttribute('list') !== 'featList') return;
  e.preventDefault();
  const S = featSlots().filter(movableSlot); const i = S.findIndex(s => s.key === row.dataset.fslot); const j = i + (e.key === 'ArrowUp' ? -1 : 1);
  if (i < 0 || !S[j]) return;
  setSlotFeat(S[i], e.target.value.trim()); // a name typed but not yet committed moves with the slot
  if (swapFeatSlots(S[i].key, S[j].key)) { render(); refocusFeat(S[j].key); }
});
