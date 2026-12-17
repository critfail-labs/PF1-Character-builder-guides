/* ---------- homebrew items ----------
   Items come from homebrew.json (embedded as <script id="homebrew">), so a new item is data, not code.
   Per character: C.homebrew[id] = { on, style, abil }. Features unlock by character level; the chosen
   style decides which attacks and effects apply. Every open question in an item is listed as a ruling. */
const HB = (() => { try { return JSON.parse(document.getElementById('homebrew').textContent).items || []; } catch (e) { return []; } })();
const hbState = it => (C.homebrew = C.homebrew || {})[it.id] = Object.assign({ on: false, style: 'claws', abil: '' }, (C.homebrew || {})[it.id]);
// An item can belong to a campaign setting ("requires": "gambit" = only with the Gambit house rules on the Start tab).
const hbAvail = it => !it.requires || !!C[it.requires];
const hbOn = () => HB.filter(it => hbAvail(it) && (C.homebrew || {})[it.id] && C.homebrew[it.id].on);
function hbStyle(it) {
  const st = hbState(it); const ok = it.styles.filter(s => s.from <= C.level);
  return ok.find(s => s.id === st.style) || ok[0] || it.styles[0];
}
// "primary caster mod OR DEX": the ability the player picked, else the casting ability if higher than Dex, else Dex.
function hbAbil(it, M) { const st = hbState(it); if (st.abil) return st.abil; const ci = casterInfo(); return ci && M && M[ci.SB.cast] > M.Dex ? ci.SB.cast : 'Dex'; }
function homebrewEffects() {
  const E = [];
  for (const it of hbOn()) {
    const s = hbStyle(it); const src = 'Homebrew: ' + it.n.split(':')[0] + ' (' + s.n + ')';
    if (C.level >= 4 && s.claws && it.effects.feral_speed) E.push(...parseEffects(it.effects.feral_speed, src + ', feral acrobatics'));
    if (s.starvation) { E.push(...parseEffects(it.effects.starvation, src)); E.push(...parseEffects('attack +1; AC dodge +1; ref dodge +1; speed enhancement +30', src + ', haste')); }
  }
  return E;
}
function homebrewAttacks(M) {
  const rows = [];
  for (const it of hbOn()) {
    const s = hbStyle(it); const ab = hbAbil(it, M); const finesse = hasFeat('Weapon Finesse');
    const mk = (key, extra) => { const d = it.attacks[key]; return Object.assign({ weapon: d.n, homebrew: it.id, abil: finesse ? 'Dex' : 'Str', dmgAbil: ab, enh: 0, dmg: d.dice, hand: d.hand || 'one', single: !!d.single, mult: d.mult, auto: !!d.auto, noSneak: !!d.noSneak, note: d.note, crit: d.crit || 'x2' }, extra || {}); };
    if (s.gun && it.attacks.gun) rows.push(mk('gun', { single: false }));
    if (s.claws) rows.push(mk('claws'));
    if (s.lunge) rows.push(mk('lunge'));
    if (s.rake && C.level >= 8) rows.push(mk('rake'));
    if (s.wings) rows.push(mk('wings'));
    if (s.feathers) rows.push(mk('feathers', { dmgAbil: ab }));
  }
  return rows;
}
function homebrewOpen(O) {
  for (const it of hbOn()) for (const r of it.rulings) O.push({ id: 'hb:' + it.id + ':' + r.id, label: r.label, title: `${it.n.split(':')[0]}: ${r.title}`, body: esc(r.body) + ' <span class="pill p-house">HOMEBREW</span>' });
}
function homebrewCard(R) {
  const list = HB.filter(hbAvail); if (!list.length) return '';
  return `<div class="card"><h2>Homebrew items <span class="pill p-house">HOMEBREW</span></h2>${list.map(it => {
    const st = hbState(it); const s = hbStyle(it); const p = 'homebrew.' + it.id;
    const styles = it.styles.map(x => [x.id, x.n + (x.from > C.level ? ` (from level ${x.from})` : '')]);
    return `<div style="margin:6px 0"><label><input type="checkbox" data-p="${p}.on" ${st.on ? 'checked' : ''}> <b>${esc(it.n)}</b></label> <span class="small mut">${esc(it.source)}</span>
      ${st.on ? `<div class="row small" style="margin-top:4px"><label>Style ${sel(p + '.style', styles)}</label><label>"${esc(it.mod_choice)}" uses ${sel(p + '.abil', [['', 'auto (' + hbAbil(it, R.mod) + ')'], ...ABIL.map(a => [a, a])])}</label>${s.fly ? `<span class="chip">Fly ${R.speed.total} ft. (good)</span>` : ''}${s.swap ? `<span class="chip">Switch style: ${esc(s.swap)}</span>` : ''}</div>
      <table class="bd small">${it.features.map(f => `<tr class="${f.lvl > C.level ? 'na' : ''}"><td class="n">${f.lvl}</td><td><b>${esc(f.n)}</b>${f.lvl > C.level ? ' <span class="mut">(not yet)</span>' : ''}<details><summary>Text</summary><p style="white-space:pre-wrap">${esc(f.text)}</p></details></td></tr>`).join('')}</table>
      <p class="hint">Attacks for the chosen style appear in the Attacks table below. Numbers applied: claws 1d4, lunge 2d4 + 1.5× the modifier, wings 1d4 + half, feathers 1d4 force (auto-hit), +10 ft. land speed from 4th level while wielding claws${C.level >= 12 ? ', +200 ft., haste and the base gun (' + esc(it.base_stats ? it.base_stats.dice + ', ' + it.base_stats.crit : 'stats not set') + ') in Angelic Starvation' : ''}. Open questions are on the Rulings tab.</p>
      <details class="small"><summary>Full item text (verbatim)</summary><p style="white-space:pre-wrap">${esc(it.text)}</p></details>` : ''}</div>`;
  }).join('')}</div>`;
}
