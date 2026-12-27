/* ---------- charges of wands, staves and devices ----------
   What was bought and what is left are two numbers, so using a wand never changes what it cost:
     - bought: made.charges, 1 to 50, set in the item maker (67-item-maker.js); the price follows it and the name says it, "[30 charges]".
     - left:   g.charges, only there once it was changed (on the gear row, or by an Electric Soul, 57-soul-kinds.js).
   chargesLeft(g) and chargesMax(g) are the only readers. isWandOrStaff(g) goes by the name alone, so a long gear list can ask it for every row. */
const WAND_CHARGES = 50, isWandOrStaff = g => /^(wand|staff) of /i.test(String(g.item || ''));
/** The most charges an item holds, 0 for one without: 50 for a wand, 10 for a staff, else what its text says. */
function chargesMax(g) { const n = String(g.item || ''); if (isWandOrStaff(g)) return /^wand/i.test(n) ? WAND_CHARGES : 10; const m = /(?:contains|holds?|has|with|capacity:?) (?:up to |a maximum of )?(\d+) charges|capacity:? (\d+)/i.exec(String((findItem(n) || {}).text || '')); return m ? +(m[1] || m[2]) : 0; }
/** The charges it came with: the number in the name ("(16 charges)", "[30 charges]"), else full. */
const chargesBought = g => +((/[([](\d+) charges?[)\]]/i.exec(String(g.item || '')) || [])[1] || chargesMax(g));
const chargesLeft = g => g.charges != null ? +g.charges : chargesBought(g);
const setCharges = (g, n) => { g.charges = Math.max(0, Math.min(chargesMax(g), Math.floor(+n) || 0)); };
const chargedGear = () => C.gear.map((g, i) => [g, i]).filter(([g]) => chargesMax(g));
const addCharges = (g, n) => { const was = chargesLeft(g); setCharges(g, was + n); return g.charges - was; };
/** The share of its price a used wand still sells for; a staff is charged again by its owner, so it keeps its price. */
const chargesWorth = g => g.charges != null && /^wand of /i.test(String(g.item || '')) ? Math.min(1, chargesLeft(g) / (chargesBought(g) || 1)) : 1;
/** "12 of 50 charges left" for the sheet and the exports, '' while it is as it was bought. */
const chargesSay = g => g.charges != null && isWandOrStaff(g) ? `${chargesLeft(g)} of ${chargesMax(g)} charges left` : '';
/** The number on a gear row. */
const chargesInput = (g, i) => isWandOrStaff(g) ? `<div class="small">Charges left <input type="number" data-charges="${i}" value="${chargesLeft(g)}" min="0" max="${chargesMax(g)}" style="width:52px" aria-label="Charges left in ${esc(g.item)}"> of ${chargesMax(g)}</div>` : '';
document.addEventListener('change', e => { const i = e.target.dataset && e.target.dataset.charges; if (i == null || !C.gear[+i]) return; if (e.target.value === '') delete C.gear[+i].charges; else setCharges(C.gear[+i], e.target.value); render(); });
