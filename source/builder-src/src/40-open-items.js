/* ---------- open items / rulings ---------- */
/** Groups of the character's classes that are versions of one class: [["Rogue", "Ninja"]]. */
function versionClashes() {
  const by = new Map(); for (const [c] of heldClasses()) { const k = classRoot(c); by.set(k, [...(by.get(k) || []), c]); }
  return [...by.values()].filter(l => l.length > 1);
}
function openItems(R) {
  const O = [], L = C.level;
  if (C.gambit || R.hp.how === 'both') O.push({ id: 'hp', label: C.gambit ? 'ASK YOUR GM' : 'HOUSE RULE', title: 'Hit points after 1st level', body: `RAW average rounded down gives <b>${R.hp.raw}</b>; the common house rule (average rounded up) gives <b>${R.hp.house}</b>.` + (C.gambit ? `<div class="issue">Gambit R0122 is <b>UNRESOLVED</b>: the GM's Discord post says roll until you get average or higher; a separate Rules Auditor answer gave half HD + 1 (half the die + 1 per level). The handbook says not to choose silently.</div>` : '') });
  if (C.gambit) {
    O.push({ id: 'bgskills', label: 'ASK YOUR GM', title: 'What the background-skills rule covers', body: `Gambit R0001 adopts "background skills" and links the d20pfsrd page; the full Gambit wording isn't in your files. The Unchained rule (shown here) gives 2 extra ranks per level for background skills only: ${D.background_skills.join(', ')}. ${C.cls === 'Bard' ? '<b>Perform is on that list</b>, so as written a bard can put background ranks into Perform, which then feeds versatile performance. ' : ''}${C.cls === 'Druid' ? '<b>Handle Animal is on that list</b>, so as written a druid can put background ranks into it for the companion. ' : ''}Ask whether the table uses that list as written, and whether Artistry and Lore exist. <a class="rl" data-rule="Skill Changes">Unchained list</a> · <a class="rl" data-rule="Gaining Background Skills">Gaining background skills</a>` });
    O.push({ id: 'extraknown', label: 'ASK YOUR GM', title: 'Extra spell known per level (Gambit R0002)', body: '"You gain an extra spell known per level." It is not clear whether that means one per character level or one per spell level. Set the extra spells known on the Spells tab to match the ruling.' });
    O.push({ id: 'fcbany', label: 'HOUSE RULE', title: 'Any favored class bonus regardless of race (Gambit R0002, "within reason")', body: 'The Class tab has every race\'s option for your class, each with a Use button, when Gambit is on. Confirm unusual picks with the GM.' });
  }
  if (gestaltOn()) {
    O.push({ id: 'gestalt', label: 'ASK YOUR GM', title: 'Gestalt is a variant rule', body: 'Gestalt comes from the d20 System Reference Document (Unearthed Arcana), not an official book. The builder uses its rules: the larger Hit Die, the better BAB and each better save, the higher skill points, both classes\' features and class skills, and separate spellcasting. A feature both classes have goes at the rate of the faster class: sneak attack of a rogue and a slayer isn\'t added up. Confirm them with your GM, and whether a prestige class may advance the other side\'s spellcasting.' });
    const same = [], twoPre = []; const MIX = /^(arcane trickster|mystic theurge|eldritch knight|dragon disciple|evangelist|exalted|holy vindicator)$/i;
    for (let l = 1; l <= L; l++) { const a = clsAt(l, 0), b = clsAt(l, 1); if (a === b) same.push(l); else if (CLS(a).kind === 'prestige' && CLS(b).kind === 'prestige') twoPre.push(l); }
    if (same.length) O.push({ id: 'gestalt-same', label: 'CHECK', bad: true, title: 'The same class on both gestalt sides', body: `Levels ${same.join(', ')}: a gestalt character can't combine two versions of the same class. Change one side on the Class tab.` });
    if (twoPre.length) O.push({ id: 'gestalt-pre', label: 'CHECK', bad: true, title: 'Two prestige classes at one level', body: `Levels ${twoPre.join(', ')}: gestalt can't combine two prestige classes at the same level.` });
    const mixed = heldClasses().map(([c]) => c).filter(c => MIX.test(c)); if (mixed.length) O.push({ id: 'gestalt-mix', label: 'ASK YOUR GM', title: `${mixed.join(', ')} with gestalt`, body: 'The gestalt rules suggest banning prestige classes that combine two classes, since gestalt already does that.' });
  }
  for (const l of versionClashes()) O.push({ id: 'versions:' + l.join('+'), label: 'CHECK', bad: true, title: `${l.join(' and ')} are versions of the same class`, body: 'A character can have levels in only one version of a class: not in a class and its alternate or unchained version. Change one of them on the Class tab.' });
  for (const [cls, b] of scionClash()) O.push({ id: 'scion-blood:' + cls, label: 'CHECK', bad: true, title: `Two bloodlines: ${scionBlood()} and ${b}`, body: `An eldritch scion's bloodline and that of another class must be the same. Change the ${esc(cls)}'s or the scion's on the Class tab.` });
  for (const x of alignmentClashes()) O.push({ id: 'classalign:' + x.cls, label: 'CHECK', bad: true, title: `${x.cls}: not possible with your alignment`, body: `You are ${esc(C.alignment)}; ${esc(x.cls)} levels ask for ${x.allowed.join(', ') || 'an alignment your archetypes don\'t agree on'}. Change the alignment on the Start tab, or the class.` });
  { const pb = pointBuyNow(); // 68-steps.js
    if (pb.over > 0 || pb.outside.length) O.push({ id: 'pointbuy', label: 'CHECK', bad: true, title: pb.over > 0 ? `Point buy overspent: ${pb.spent} of ${C.pbBudget} points` : `Scores no point buy gives: ${pb.outside.join(', ')}`,
      body: `${pb.over > 0 ? `${pb.over} point${pb.over > 1 ? 's' : ''} too many. ` : ''}${pb.outside.length ? `Points buy a score from 7 to 18 before race; not so for ${pb.outside.join(', ')}. ` : ''}Change it on the Abilities tab, where the budget can be set too. Rolled scores: record that here.` }); }
  if (C.race.mode === 'custom') O.push({ id: 'race', label: 'ASK YOUR GM', title: 'Custom race', body: `${esc(C.race.name)}: ${rpTotal().tot} RP, ${C.race.power} power level. The Vessa standard allows 25 RP; confirm the race and its trait choices with your GM.` });
  if (pointsOn() && pointsChanged()) O.push({ id: 'race-points', label: 'ASK YOUR GM', title: `${C.race.std} changed with race points`, body: `${rpTotalText(rpTotal())} of ${raceLimit()}. ${[C.race.points.drop.length && `Taken away: ${esc(C.race.points.drop.join(', '))}.`, builtTraits().length && `Bought: ${esc(builtTraits().map(t => t.n).join(', '))}.`, ...pointsQualities().map(([k, v]) => `${k}: ${esc(v)}.`)].filter(Boolean).join(' ')} Changing a race is up to your GM.` });
  if (C.race.mode === 'standard' && (C.race.alts || []).length) O.push({ id: 'race-alts', label: 'ASK YOUR GM', title: 'Alternate racial traits', body: `${esc(C.race.std)} with ${C.race.alts.map(a => esc(a.n)).join(', ')}. Alternate racial traits need your GM's OK. Check each one's effect on the Race tab: only simple wordings are applied automatically.` });
  for (const an of C.archetypes) { const a = ARCH.get(lc(an)); if (!archBorrowed(a)) continue; const uc = archClassOf(a);
    O.push({ id: 'arch-unch:' + a.n, label: 'ASK YOUR GM', title: `${a.n} on the ${uc}`, body: `${esc(a.n)} was written for the original ${esc(a.cls)}. MathFinder Unchained lets an unchained class use its original class's archetypes only where every feature the archetype replaces or changes still exists in the unchained version. It replaces: ${esc((a.repl || []).join(', ') || 'not parsed (read the text)')}. Check each one against the ${esc(uc)}'s features, and ask your GM.` }); }
  for (const K of R.casterCalc || []) { const l = barredSpells(K); if (l.length) O.push({ id: 'spellalign:' + K.ci.cls, label: 'CHECK', bad: true, title: `${K.ci.cls}: spells ${l.some(([n]) => sinBarred(spellNamed(n), K.ci.cls)) ? 'of a prohibited school' : 'opposed to your alignment'}`, body: l.map(([n, why]) => `${esc(n)}: ${esc(why)}`).join('; ') + '. Swap them on the Spells tab.' }); }
  O.push(...offListIssues(R)); // 69-spells-off-list.js
  for (const K of R.casterCalc || []) { const no = Object.keys(K.spd).filter(s => !scoreAllows(K, s)); // 92-quick-fill.js
    if (no.length) O.push({ id: 'castscore:' + K.ci.cls, label: 'CHECK', bad: true, title: `${K.ci.cls}: ${K.ca} ${castScore(K)} is too low for ${nth(no[0])}-level spells${no.length > 1 ? ' and higher' : ''}`, body: `Casting a spell takes a ${K.ca} of at least 10 + its level, so ${K.ca} ${10 + +no[no.length - 1]} for all of yours. The slots can still hold lower-level spells. Raise it on the Abilities tab or with a headband.` }); }
  for (const c of archConflicts(C.archetypes)) {
    if (c.hard.length) O.push({ id: 'arch:' + c.a + c.b, label: 'CHECK', bad: true, title: `Archetype conflict: ${c.a} + ${c.b}`, body: `Both replace or change: ${c.hard.map(esc).join(', ')}. These cannot be combined (FAQ). <a class="rl" data-rule="Archetype Stacking and Altering">FAQ</a>` });
    else O.push({ id: 'arch:' + c.a + c.b, label: 'ASK YOUR GM', title: `Archetypes may overlap: ${c.a} + ${c.b}`, body: (c.soft.length ? `Similar entries: ${c.soft.map(esc).join('; ')}.` : 'One of these archetypes has no parsed "replaces" list.') + ' Read both texts and the FAQ. <a class="rl" data-rule="Archetype Stacking and Altering">FAQ</a>' });
  }
  O.push(...prestigeIssues()); // 35-prestige-entry.js
  for (const f of chosenFeats()) {
    const r = checkFeat(f.n, f.lvl, f.slot); const ff = findFeat(f.n);
    if (r.bad.length) O.push({ id: 'feat:' + f.n, label: 'CHECK', bad: true, title: `${f.n} (level ${f.lvl}): prerequisites not met`, body: r.bad.map(esc).join('; ') });
    if (r.check.length) O.push({ id: 'featchk:' + f.n, label: 'ASK YOUR GM', title: `${f.n}: prerequisite the builder can't check`, body: r.check.map(esc).join('; ') + (ff ? ` <a class="rl" data-feat="${esc(ff.n)}">rule</a>` : '') });
    { const en = C.eitr && EITR() && EITR().note(ff ? ff.n : f.n); if (en) O.push({ id: 'eitr:' + f.n, label: 'THIRD-PARTY', title: `${f.n} under The Elephant in the Room`, body: esc(en) }); }
    if (ff && (ff.tags || []).includes('3.5e')) O.push({ id: '35:' + f.n, label: 'CHECK', title: `${f.n} is 3.5e-era material`, body: 'Not reprinted in an MF1 book. Confirm it is allowed.' });
  }
  O.push(...thirdPartyIssues(), ...techIssues(), ...metalIssues(), ...armorProfIssues(R), ...implantIssues(R), ...toolSlotIssues());
  for (const l of repeatedFeats()) O.push({ id: 'dup:' + l.n, label: 'CHECK', bad: true, title: `${l.n} is taken ${l.copies.length} times`, body: `Levels ${l.copies.map(f => f.lvl).join(' and ')}. ${l.why}, so a slot is free for another feat.` });
  { const w = mainWeapon(); for (const f of bareWeaponFeats()) O.push({ id: 'wpn:' + f.n, label: 'CHECK', bad: true, title: `${f.n} (level ${f.lvl}): no weapon chosen`, body: w ? `Counted for ${esc(w)}, the first weapon on your Attacks table. Confirm it, or pick another, on the Feats tab.` : 'It gives no bonus until you name the weapon on the Feats tab or add an attack on the Gear tab.' }); }
  for (const a of (G.ask_your_gm || [])) {
    if (a.n === 1 || a.n === 8) continue;
    const hit = (a.entries || []).some(e => hasFeat(e)); if (hit) O.push({ id: 'guide:' + a.n, label: 'ASK YOUR GM', title: a.title, body: esc(a.text) + ' ' + gLink((G.sections || {})['Ask Your GM'], '(guide)') });
  }
  for (const g of C.gear) {
    if (g.how !== 'crafted') continue;
    const cf = craftFeatFor(g);
    if (cf == null) O.push({ id: 'craft:' + g.item, label: 'CHECK', title: `Crafted: ${g.item}`, body: 'Item not found in the reference data, so the crafting feat can\'t be checked ("not in reference files").' });
    else if (cf.length && !cf.some(hasFeat)) O.push({ id: 'craft:' + g.item, label: 'CHECK', bad: true, title: `Crafted without the feat: ${g.item}`, body: `Half price needs ${cf.join(' or ')}.` });
  }
  if (C.eitr) { const e = EITR(); O.push({ id: 'eitr', label: 'THIRD-PARTY', title: 'The Elephant in the Room is ON', body: e ? `Third-party rules (${esc(e.source)}). Feat changes are listed per feat; nothing here changes the official rules text. ${gLink(e.page, 'Guide section')}` : 'This guide has no Elephant in the Room section, so the builder lists no per-feat changes.' }); }
  if (R.bad.length) O.push({ id: 'fx', label: 'CHECK', bad: true, title: 'Effects the builder could not read', body: R.bad.map(b => esc(b.src + ': "' + b.bad + '"')).join('<br>') + '<div class="hint">Format: <code>target type +N</code>, e.g. <code>AC deflection +2</code>, <code>saves resistance +4</code>, <code>skill:Perform (oratory) racial +2</code>, <code>maxdex =6</code>.</div>' });
  hookAll('open', (f, n) => f(R, O, n));
  fcbOpen(O);
  companionOpen(R, O); bondOpen(O); // 36-archetype-bonds.js
  homebrewOpen(O); gambitRaceOpen(O); // 22-gambit-races.js
  const recorded = new Set(C.rulings.map(r => r.item).filter(Boolean));
  O.forEach(o => o.done = recorded.has(o.id));
  O.push(...gambitIssues(R)); // choices that break a Gambit house rule (41-gambit-check.js)
  return O;
}
