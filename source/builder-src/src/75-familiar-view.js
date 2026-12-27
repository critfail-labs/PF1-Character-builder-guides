/* ---------- familiars: what you see ----------
   The card on the Class tab, the block on the sheet, the steps still to do, the warnings and Quick build's choice.
   The numbers come from R.familiar (75-familiar-numbers.js). */
const FAM_WHERE = [['', "Within arm's reach: its bonus and Alertness"], ['mile', 'Within 1 mile: its bonus only'], ['away', 'Farther away, or none right now']];
const famGiftText = r => r.gift ? r.gift.replace(/^Master gains (?:an? )?/, '').replace(/ \((?:use |if familiar).*$/, '') : r.min ? `improved familiar, caster level ${r.min}` : '';
/** The animals this familiar may be. */
const famOptions = F => F.only ? F.only.map(famRec).filter(Boolean) : (D.familiars || []).filter(r => !r.only && (!r.min || F.improved) && !famChanges().some(x => x.not && x.not(r)));
function famPicker(F, path) {
  if (F.only) return sel(path, [['', 'choose…'], ...F.only]);
  datalist('famList', 'fam' + (F.improved ? 1 : 0), () => famOptions(F).map(r => `<option value="${esc(r.n)}">${esc(famGiftText(r))}</option>`).join(''));
  return inp(path, 'text', 'list="famList" style="width:190px" placeholder="Cat, raven, toad…"');
}
/** Power Attack as a familiar uses it: "−2 to hit, +6 damage". */
const famPowerText = p => p ? `${sgn(p.atk)} to hit, ${sgn(p.dmg)} damage` : '';
/** A mauler's battle form in one line. */
const famFormText = (c, f) => f ? `${esc(f.uses)}: ${esc(f.size)}, Str ${f.total.Str}, Dex ${f.total.Dex}, AC ${f.ac.total} (touch ${f.ac.touch}, flat-footed ${f.ac.ff}), CMB ${sgn(f.cmb)}, CMD ${f.cmd}; ${compAttackText(f)}${f.power ? `; ${powerWord()}: ${famPowerText(f.power)}` : ''}; reach 5 ft.` : '';
const powerWord = () => eitrOn() ? 'Risky Strike' : 'Power Attack';
/** The numbers and lists under them, for the card, the sheet and the exports: [[label, html]]. */
const famRows = c => [['Attacks', compAttackText(c)], [powerWord(), c.attacks.length ? famPowerText(c.power) : ''], ['Touch spells', c.special.some(t => /^Deliver touch spells/.test(t)) ? `${sgn(c.touchAtk)} to touch` : ''], [c.form ? c.form.n : '', famFormText(c, c.form)], ['Poison', esc(c.poison)],
  ['Speed', esc(c.speed) + (famSmall(c.size) ? '; reach 0 ft.: it enters the enemy\'s square to attack, which provokes' : '')], ['Senses', esc(c.rec.sn || '')], ['Defenses', esc([c.rec.def, c.rec.fh].filter(Boolean).join('; '))], ['Spell-like abilities', esc(c.rec.sla || '')], ['Languages', esc(c.rec.lang || '')], ['Skills', petSkillText(c)], ['Feats', esc(c.feats)],
  ['Special', [...c.special, c.sa, c.G.noSpecials ? '' : c.rec.sq].filter(Boolean).map(esc).join(', ')], ...famFrom(c)].filter(r => r[0] && r[1]);
/** What your class, feats and race add, one row for each source. */
function famFrom(c) { const by = new Map(); for (const [src, l, t] of [...c.from].sort((a, b) => a[1] - b[1])) by.set(src, [...(by.get(src) || []), esc(t)]); return [...by].map(([src, ts]) => [esc(src), ts.join('; ')]); }
function famGivesYou(c) {
  const situation = c.gift && !c.giftFx ? ' (not counted: it depends on the situation)' : '', w = familiarNear();
  return [c.gift && (w === 'away' ? '' : esc(cap(famGiftText(c.rec))) + (c.giftFx && !c.rec.fx.endsWith(c.giftFx.replace(/^.*\+/, '+')) ? ` (${esc(c.giftFx.replace(/^.*\+/, '+'))} from this one)` : '') + situation), c.alert && 'Alertness'].filter(Boolean).join('; ') || 'nothing right now';
}
function familiarCard(cls, R) {
  const src = familiarTaken(familiarSources()); if (!src.length || src[0].cls !== cls) return '';
  if (familiarOffer(src)) return `<div class="card"><h2>Familiar <span class="small mut">optional: ${esc(src[0].why)}</span></h2><div class="row"><label>Animal ${famPicker({ only: null, improved: hasFeat('Improved Familiar') }, 'fam.kind')}</label></div><p class="hint">You may have a familiar instead of the other choice here. Leave it blank if you don't.</p></div>`;
  const c = R.familiar; if (!c) return ''; const box = (k, l, v, sub) => statBox('fam.' + k, l, v, null, sub), bad = familiarProblem(c);
  const pick = c.fixed ? '' : c.path === 'fam.kind' ? `<label>Animal ${famPicker(c, 'fam.kind')}</label>` : c.none ? `<span class="small">Choose the animal in ${c.bond ? 'the Arcane bond box' : 'its row'} above${c.bond ? ', for example "Familiar: Cat"' : ''}.</span>` : '';
  const top = `<div class="row"><label>Name ${inp('fam.name')}</label>${pick}<label>Where it is ${sel('fam.where', FAM_WHERE)}</label></div>${bad ? `<div class="issue">${esc(bad)}</div>` : ''}${c.none ? '' : famArchPicker(c) + famEvoCard(c)}${guideCards('familiar', R)}`;
  if (c.none) return `<div class="card"><h2>Familiar</h2>${top}<p class="hint">Its numbers, and the bonus it gives you, appear here once you pick the animal.</p></div>`;
  return `<div class="card"><h2>Familiar: ${esc(c.name || c.rec.n)} <span class="small mut">${esc(c.rec.n)}, ${esc(c.size)} ${esc(c.type)}, master level ${c.lv}</span></h2>${top}
    <p class="small"><b>Gives you:</b> ${famGivesYou(c)}</p>${c.notes.map(t => `<p class="small mut">${esc(t)}</p>`).join('')}
    <div class="grid" style="margin-top:8px">${ABIL.map(a => box('abil.' + a, a, `${c.abil[a].total ?? '—'} <span class="small">${c.abil[a].total == null ? '' : '(' + sgn(c.M[a]) + ')'}</span>`)).join('')}</div>
    <div class="grid" style="margin-top:8px">${box('hp', 'HP', c.hp.total, 'half of yours')}${box('ac', 'AC', c.ac.total, `touch ${c.ac.touch}, flat-footed ${c.ac.ff}`)}
      ${box('save.fort', 'Fort', sgn(c.save.fort.total))}${box('save.ref', 'Ref', sgn(c.save.ref.total))}${box('save.will', 'Will', sgn(c.save.will.total))}${box('init', 'Init', sgn(c.init.total))}${statBox('', 'CMB / CMD', sgn(c.cmb) + ' / ' + c.cmd)}</div>
    ${famRows(c).map(([l, t]) => `<p class="small"><b>${l}:</b> ${t}</p>`).join('')}${famOwnFields()}
    <p class="small">Other effects ${inp('fam.effects', 'text', 'style="width:300px" placeholder="e.g. AC armor +4; saves +1"')}</p></div>`;
}
/** Fields only some characters need: the familiar's own feats, a half-orc's ability raise for it. */
function famOwnFields() {
  const why = famFeatSources(), feats = why.length || famOwnFeats().length, raise = altTraitsHeld().some(t => t.n === 'Shaman Enhancement');
  return feats || raise ? `<div class="row small">${feats ? `<label>Its own feats ${inp('fam.feats', 'text', 'style="width:300px" placeholder="Toughness, Dodge…"')}</label>${why.map(t => `<span class="mut">${esc(t)}</span>`).join(' ')}` : ''}${raise ? `<label>+2 to ${sel('fam.raise', [['', 'choose…'], 'Str', 'Dex', 'Con'])}</label>` : ''}</div>` : '';
}
/** The stat block on page 3 of the sheet. */
function familiarSheetCard(R) {
  const c = R.familiar; if (!c || c.none) return '';
  return `<div class="card"><h2>${esc(c.name || c.rec.n)} <span class="small mut">${esc([...c.X.list.map(x => x.n.replace(/ Familiars?$/, '')), c.rec.n].join(' '))}, ${esc(c.size)} ${esc(c.type)}</span></h2>
  <p class="small">${ABIL.map(a => `${a} ${c.abil[a].total ?? '—'}`).join(', ')}</p>
  <p class="small">HP <b>${c.hp.total}</b> · AC <b>${c.ac.total}</b> (touch ${c.ac.touch}, flat-footed ${c.ac.ff}) · Fort ${sgn(c.save.fort.total)} Ref ${sgn(c.save.ref.total)} Will ${sgn(c.save.will.total)} · Init ${sgn(c.init.total)} · CMB ${sgn(c.cmb)} CMD ${c.cmd}</p>
  ${[['Gives you', famGivesYou(c)], ...famRows(c)].map(([l, t]) => `<p class="small"><b>${l}</b> ${t}</p>`).join('')}</div>`;
}
/** Step: the animal. A witch's and a shaman's is one of their class choices already. */
function familiarTodo(cls) {
  const F = familiarOf(); if (!F || F.cls !== cls || F.fixed || (F.path !== 'fam.kind' && !F.bond)) return [];
  return [{ tab: 'class', t: 'Choose the animal of your familiar', done: !!F.rec, focus: `[data-p="${F.path}"]` }];
}
function familiarOpen(cls, O) {
  const F = familiarOf(); if (!F || F.cls !== cls) return; const bad = familiarProblem(F);
  if (F.kind && !F.rec && F.path === 'fam.kind') O.push({ id: 'fam', label: 'CHECK', title: `Familiar not found: ${F.kind}`, body: 'Not in the reference files. Pick one from the list on the Class tab.' });
  famArchOpen(R.familiar && !R.familiar.none ? R.familiar : F, O);
  for (const t of F.rec ? famEvoProblems(F) : []) O.push({ id: 'famevo', label: 'CHECK', bad: true, title: 'Familiar evolutions: ' + t, body: 'Change them on the familiar\'s card (Class tab).' });
  if (bad) O.push({ id: 'fam', label: 'CHECK', bad: true, title: 'Familiar: ' + bad, body: 'Choose another animal on the Class tab, or record a ruling.' });
}
/** Quick build: the animal the plan names, else the best rated. Never changes one that is chosen. */
function quickFamiliar(part, stars, put) {
  const F = familiarOf(); if (!F || F.rec || F.fixed || (F.bond && C.arcaneBond && !/familiar/i.test(C.arcaneBond))) return;
  const rec = bestOption(famOptions(F).filter(r => F.only || !r.min), { stars, first: QUICK_FIRST.familiar, plan: [part('bond|familiar')] });
  if (rec) put(F.path, 'Familiar', (F.bond ? 'Familiar: ' : '') + rec.n);
}
