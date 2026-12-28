/* ---------- Feats tab: custom feats, where a bonus feat came from, and bought feats (Gambit) ----------
   Custom feats: any name typed into a slot that isn't in the reference files is a custom feat. Its description is
   kept in C.featDesc[name] (by name, like C.featFx, so it follows the feat when it moves slots); what it does to the
   numbers goes in the effect column as for any feat. The description shows when the feat's name is clicked.
   Bonus feat slots (C.bonusFeats) say where the feat came from in b.why.
   Bought feats (HOUSE RULE, Gambit campaign): with the Gambit rules on, "Buy a feat" adds a bonus slot marked
   bought: true. The nth bought feat costs the nth price in the price list; past the end of the list each price is
   the last one times the list's last step (2,000, 4,000 -> 8,000, 16,000...). The price list is C.featPrices
   (blank = FEAT_PRICES_DEFAULT, so a later default reaches old saves). The cost counts against wealth (R.wealth.feats). */
const FEAT_PRICES_DEFAULT = '2000, 4000, 8000, 16000';
const featPriceList = () => { const l = String(C.featPrices || FEAT_PRICES_DEFAULT).split(/[,;\s]+/).map(x => +x.replace(/[^\d.]/g, '')).filter(x => x > 0); return l.length ? l : [2000]; };
/** Price of the nth bought feat (n from 0). */
function featPrice(n) {
  const l = featPriceList(); if (n < l.length) return l[n];
  const step = l.length > 1 ? l[l.length - 1] / l[l.length - 2] : 2; let p = l[l.length - 1];
  for (let i = l.length; i <= n; i++) p *= step; return Math.round(p);
}
const boughtFeats = () => C.bonusFeats.map((b, i) => ({ b, i })).filter(x => x.b.bought);
/** Price of the bonus feat at C.bonusFeats[i] if it was bought, else null. */
function boughtPrice(i) { const k = boughtFeats().findIndex(x => x.i === i); return k < 0 ? null : featPrice(k); }
const boughtTotal = () => boughtFeats().reduce((s, x, k) => s + featPrice(k), 0);
function buyFeat() { C.bonusFeats.push({ n: '', lvl: C.level, why: '', bought: true }); FB.slot = 'b' + (C.bonusFeats.length - 1); }

const isCustomFeat = n => !!n && !findFeat(n);
// The feat cell's extra line for a custom feat: a description box (the effect column covers the numbers)
const customFeatBox = n => isCustomFeat(n) ? `<div class="small"><span class="pill p-house">CUSTOM</span> <input data-p="featDesc.${esc(n)}" value="${esc((C.featDesc || {})[n] || '')}" placeholder="What it does (shown when you click its name)" style="width:330px"></div>` : '';
// The slot cell of an added bonus feat slot: where it came from, and its price if bought
function bonusSlotCell(s) {
  const b = C.bonusFeats[s.bonus]; const p = b.bought ? boughtPrice(s.bonus) : null;
  return `${b.bought ? '<span class="pill p-house">BOUGHT</span> ' : 'Bonus feat '}<label class="small mut">from <input data-p="bonusFeats.${s.bonus}.why" value="${esc(b.why === 'Bonus feat' ? '' : b.why || '')}" style="width:170px" placeholder="How you got it, e.g. archetype, item, GM"></label>${p != null ? ` <span class="small">${gp(p)}</span>` : ''}`;
}
// Gambit card under the feat table: buy a feat at the next price, and the price list
function featBuyCard() {
  if (!C.gambit) return '';
  const n = boughtFeats().length;
  return `<div class="row" style="margin-top:6px"><span class="pill p-house">HOUSE RULE</span><b>Buy a feat (Gambit)</b>
    <button class="btn use" data-act="buyFeat">Buy a feat: ${gp(featPrice(n))}</button>
    <span class="small">${n ? `${n} bought for ${gp(boughtTotal())} (counted against wealth)` : 'None bought yet'}</span>
    </div><details class="hint"><summary>Prices</summary><label>${inp('featPrices', 'text', `style="width:200px" placeholder="${FEAT_PRICES_DEFAULT}" aria-label="Prices of bought feats"`)}</label>
    <p>Each bought feat costs the next price in the list; after the list, each keeps growing by its last step. Removing a bought slot (×) moves the later ones down a price.</p></details>`;
}
/** Rule panel for a feat name: the reference text, or the description of a custom feat. */
function featRuleHtml(n) {
  const f = findFeat(n); if (f) return ruleHtml(f, 'feat') + featOptionsHtml(n);
  const d = (C.featDesc || {})[n];
  return `<h3>${esc(n)} <span class="pill p-house">CUSTOM</span></h3>${d ? `<pre>${esc(d)}</pre>` : '<p class="mut small">Not in the reference files. Add what it does in the box under it on the Feats tab.</p>'}${(C.featFx || {})[n] ? `<p class="small"><b>Effect used in numbers:</b> ${esc(C.featFx[n])}</p>` : ''}`;
}
