/* ---------- variant multiclassing (MathFinder Unchained pg. 88, optional rule) ----------
   A character trains in a second class (C.vmc) without taking levels in it: no feats at character levels 3, 7, 11, 15
   and 19, but the features D.vmc[class] lists ([character level, name, rules text], variant_multiclass.py). The rules
   treat it like a class whose level is the character level, so it takes part in the class machinery under the name VMC:
   levelsIn(VMC) is the character level (12-classes.js), hookAll calls CLASS_RULES[VMC], and CLASS_CHOICES[VMC] holds its
   picks (66-class-choices.js). It is never in heldClasses: no Hit Dice, saves, skill points, class skills or spells. */
const VMC = 'Variant multiclass';
const vmcClass = () => (optOn('vmc') && C.vmc && D.vmc[C.vmc] && !vmcBarred(C.vmc)) ? C.vmc : '';
/** Why a class can't be the second one ('' = it can): the character has levels in it. */
const vmcBarred = cls => heldClasses().some(([c]) => c.replace(/ \(Unchained\)$/, '') === cls) ? `you have ${cls} levels` : '';
const isVmc = (cls, at = 1) => vmcClass() === cls && C.level >= at;
/** The features gained so far, shaped like the class features of sheetFeatures (78-sheet.js). */
const vmcFeatures = (upTo = C.level) => vmcClass() ? D.vmc[vmcClass()].filter(([l]) => l <= upTo).map(([l, n, text]) => ({ n: cap(lc(n)), cls: VMC, n0: l, l, last: l, rep: null, text, note: '' })) : [];
const vmcText = name => (vmcFeatures().find(f => lc(name).startsWith(lc(f.n))) || {}).text || '';
const VMC_FEAT_LEVELS = [3, 7, 11, 15, 19];
const vmcTakesFeat = l => !!vmcClass() && VMC_FEAT_LEVELS.includes(l);

/* Numbers by class. L is the character level.
     fx     (L, M) => effects string            uses  (L, M) => [[name, uses per day, what one use does]] (sheet boxes and the daily uses)
     says   (L, M) => a line for the sheet      feats (L) => bonus feat slots { key, lvl, fixed | allow } */
const everyVmc = (L, from, each) => Math.max(0, 1 + Math.floor((L - from) / each));
const halfDown = n => Math.floor(n / 2);
const VMC_RULES = {
  Alchemist: { fx: L => L >= 3 ? `skill:Craft (alchemy) competence +${L}` : '',
    uses: (L, M) => [...(L >= 7 ? [['Bombs', Math.max(1, M.Int + halfDown(L)), `${halfDown(L + 1)}d6 fire, DC ${10 + halfDown(L) + M.Int}`]] : []), ...(L >= 11 ? [['Mutagen', 1, `${L * 10} minutes`]] : [])] },
  Barbarian: { fx: L => L >= 15 ? 'dr +3' : '', uses: (L, M) => L >= 3 ? [['Rage rounds', Math.max(1, M.Con + L), L >= 19 ? 'greater rage: +6 Str and Con, +3 Will, −2 AC' : '+4 Str and Con, +2 Will, −2 AC']] : [] },
  Bard: { fx: L => L >= 3 ? `skill:Knowledge +${Math.max(1, halfDown(L))}` : '',
    uses: (L, M) => [...(L >= 7 ? [['Performance rounds', Math.max(1, M.Cha + L), `inspire courage +${1 + Math.floor((L - 4 + 1) / 6)}, competence +${2 + Math.max(0, Math.floor((L - 4 - 3) / 4))}`]] : []), ...(L >= 15 ? [['Lore master', 1, 'take 20 on a Knowledge check']] : [])] },
  Cavalier: { uses: (L, M) => L >= 3 ? [['Challenge', 1, `+${L - 2} damage against the target, −2 AC against others`]] : [],
    feats: L => [[11, 'tactician'], [19, 'greater tactician']].map(([l, n]) => ({ key: 'vmct' + l, lvl: l, why: `Cavalier (variant multiclass): ${n}`, allow: ALLOW.teamwork })) },
  Cleric: { uses: (L, M) => L >= 7 ? [['Channel energy', Math.max(1, M.Cha + 1), `${halfDown(L - (L >= 19 ? 2 : L >= 11 ? 4 : 6) + 1)}d6, DC ${10 + halfDown(L - (L >= 19 ? 2 : L >= 11 ? 4 : 6)) + M.Cha}`]] : [] },
  Druid: { says: (L, M) => L >= 3 ? `Wild empathy ${sgn(L + M.Cha)}` : '' },
  Fighter: { says: L => L >= 3 ? `Bravery +${everyVmc(L - 1, 2, 4)} on Will saves against fear` : '' },
  Gunslinger: { feats: () => [{ key: 'vmcg7', lvl: 7, why: 'Gunslinger (variant multiclass): gunsmith', fixed: 'Gunsmithing' }, { key: 'vmcg11', lvl: 11, why: 'Gunslinger (variant multiclass): deed', fixed: 'Amateur Gunslinger' }] },
  Inquisitor: { fx: L => L >= 3 ? `skill:Intimidate morale +${halfDown(L)}; skill:Sense Motive morale +${halfDown(L)}` : '', uses: L => L >= 7 ? [['Judgment', L >= 15 ? 2 : 1, `as an inquisitor of level ${L - 3}${L >= 19 ? ', two at once' : ''}`]] : [] },
  Magus: { uses: (L, M) => L >= 3 ? [['Arcane pool', Math.max(1, Math.max(1, halfDown(L - 2)) + M.Int), `weapon +${1 + Math.floor((L - 3) / 4)} for 1 minute`]] : [] },
  Monk: { fx: L => L >= 15 && !armorWorn() && !shieldGear() ? 'ac dodge +3' : '', uses: (L, M) => L >= 11 ? [['Ki pool', halfDown(L), 'an extra attack, +20 ft. speed or +4 dodge AC']] : [],
    feats: () => [{ key: 'vmcm3', lvl: 3, why: 'Monk (variant multiclass): unarmed strike', fixed: 'Improved Unarmed Strike' }] },
  Oracle: {},
  Paladin: { uses: (L, M) => [...(L >= 7 ? [['Lay on hands', halfDown(L), `${halfDown(L - 4)}d6`]] : []), ...(L >= 11 ? [['Smite evil', 1, `+${Math.max(0, M.Cha)} attack and AC, +${L - 4} damage`]] : [])] },
  Ranger: { says: L => L >= 3 ? `Track: +${Math.max(1, halfDown(L))} on Survival checks to follow tracks` : '' },
  Rogue: { fx: L => [L >= 3 && `skill:Disable Device +${Math.max(1, halfDown(L))}`, L >= 7 && `sneak +${Math.min(4, everyVmc(L, 7, 4))}`].filter(Boolean).join('; '), says: L => L >= 3 ? `Trapfinding: +${Math.max(1, halfDown(L))} on Perception checks to find traps` : '' },
  Sorcerer: { feats: () => { const b = vmcBloodline(); return [{ key: 'vmcs11', lvl: 11, why: 'Sorcerer (variant multiclass): blood feat', allow: ALLOW.list([...(b ? b.feats : []), 'Eschew Materials'], 'bloodline feat or Eschew Materials') }]; } },
  Summoner: { uses: L => L >= 3 ? [['Summon monster', L >= 11 ? 3 : 1, `summon monster ${['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'][Math.min(9, halfDown(L - 2 + 1)) - 1]}, ${L - 2} rounds`]] : [] },
  Witch: {},
  Wizard: {},
};
const vmcRules = () => VMC_RULES[vmcClass()] || {};
const vmcPicked = id => pickedFor(VMC, id, C.level);
const vmcBloodline = () => { const n = vmcPicked('bloodline')[0]; return n ? bloodline(n) : null; }; // 64-divine-arcane.js
const VMC_COMPANION = L => !isVmc('Druid', 7) ? 0 : L >= 11 ? L : L - 4;
/** Wild shape of a druid as second class (wildSource, 37-wild-shape.js): Small and Medium animals, from 19th level as a 6th-level druid. */
const vmcWild = () => isVmc('Druid', 15) ? { cls: VMC, n: C.level, kind: 'druid', rule: {}, says: [], uses: C.level >= 19 ? 3 : 2, base: C.level >= 19 ? 6 : 4 } : null;
/** A familiar from a wizard or witch as second class, at the character level (familiarSources, 75-familiar-calc.js). */
const vmcFamiliar = () => isVmc('Wizard', 3) || isVmc('Witch', 3) ? [{ cls: VMC, lv: C.level, why: `${vmcClass()} (variant multiclass)`, path: 'fam.kind', kind: famName((C.fam || {}).kind) }] : [];
/** Level of a monk as second class for unarmed damage (33-class-attacks.js). */
const vmcMonk = () => isVmc('Monk', 3) && !levelsIn('Monk') && !levelsIn('Monk (Unchained)') ? C.level - 2 : 0;

// the oracle revelations each mystery may give here, from the Revelation feature's text ("Battle: Battlecry, ...")
const VMC_REVELATIONS = (() => { const out = {}, t = ((D.vmc.Oracle || []).find(r => r[1] === 'Revelation') || [])[2] || ''; for (const m of t.matchAll(/^([A-Z][a-z]+): (.+?)\.?$/gm)) out[m[1]] = m[2].split(/,\s*/).map(x => cap(x.trim())); return out; })();
const vmcRevelations = s => { const eff = Math.max(1, (s ? s.k : C.level) - 6); const m = vmcPicked('mystery')[0], names = VMC_REVELATIONS[m] || [], recs = m ? optionsInText(optionNamed('oracle-mysteries', m), 'Revelations') : []; return names.map(n => recs.find(r => coptKey(r.n) === lc(n)) || { n }).filter(r => (r.min || 1) <= eff).map(r => Object.assign({}, r, { min: 1 })); };
const upTo = (grp, level) => (COPT.get(grp) || []).filter(r => (r.min || 1) <= level).map(r => Object.assign({}, r, { min: 1 }));
const cantripsOf = (list, fit) => () => D.spells.filter(s => (s.lv || {})[list] === 0 && (!fit || fit(s))).map(s => ({ n: s.n }));
const vmcAt = (cls, levels) => () => vmcClass() === cls ? levels : [];
const pickRow = (cls, levels, id, label, from, more) => Object.assign({ id, at: vmcAt(cls, [].concat(levels)), label, from }, more);
CLASS_CHOICES[VMC] = [
  pickRow('Barbarian', 11, 'rage', 'Rage power', () => upTo('barbarian-rage-powers', halfDown(C.level))),
  pickRow('Bard', 11, 'vp', 'Versatile performance', () => Object.values(PERFORM_TYPES).map(n => ({ n, text: `Also counts for ${vpSkills(n).join(' and ')}.` })), { vp: true }),
  pickRow('Cavalier', 1, 'order', 'Order', () => COPT.get('cavalier-orders') || []),
  pickRow('Cleric', 1, 'deity', 'Deity', null, { field: 'deity', sheet: false, names: D.deities.map(d => d.n), info: () => deityText() }),
  pickRow('Cleric', 3, 'domain', 'Domain', () => clericDomains()),
  pickRow('Cleric', 7, 'channel', 'Channeled energy', null, { opts: CHANNEL_OPTS, field: 'channel' }),
  pickRow('Druid', 7, 'comp', 'Animal companion', () => COMPANIONS(), { field: 'comp.kind' }),
  pickRow('Fighter', [11, 19], 'group', 'Weapon training: weapon group', () => Object.keys(WGROUPS).sort().map(n => ({ n, text: WGROUPS[n].join(', ') })), { info: () => 'Attack and damage bonus with these weapons (counted on the Attacks table).' }),
  pickRow('Gunslinger', 7, 'gun', 'Starting firearm (gunsmith)', () => ['Blunderbuss', 'Musket', 'Pistol'].map(n => ({ n }))),
  pickRow('Gunslinger', 15, 'deed3', '3rd-level deed', () => ['Gunslinger Initiative', 'Pistol-Whip', 'Utility Shot'].map(n => optionNamed('gunslinger-deeds', n) || { n })),
  pickRow('Gunslinger', 19, 'deed7', '7th-level deed', () => ['Dead Shot', 'Startling Shot', 'Targeting'].map(n => optionNamed('gunslinger-deeds', n) || { n })),
  pickRow('Inquisitor', 1, 'ideity', 'Deity', null, { field: 'deity', sheet: false, names: D.deities.map(d => d.n), info: () => deityText() }),
  pickRow('Magus', [7, 15, 19], 'arcana', 'Magus arcana', () => upTo('magus-arcana', C.level)),
  pickRow('Oracle', 1, 'mystery', 'Mystery', () => Object.keys(VMC_REVELATIONS).map(n => optionNamed('oracle-mysteries', n) || { n })),
  pickRow('Oracle', 1, 'curse', 'Curse', () => COPT.get('oracle-curses') || [], { info: (R, n) => `Its effects are at oracle level ${halfDown(n) + (n >= 11 ? 5 : 0)}.` }),
  pickRow('Oracle', [3, 15, 19], 'rev', 'Revelation', vmcRevelations, { info: (R, n) => `Works as for an oracle of level ${Math.max(1, n - 6)}.` }),
  pickRow('Oracle', 7, 'orison', 'Orison (at will)', cantripsOf('oracle')),
  pickRow('Paladin', 15, 'mercy', 'Mercy', () => upTo('paladin-mercies', 3)),
  pickRow('Ranger', 7, 'enemy', 'Favored enemy', () => (CLS('Ranger').enemies || []).map(n => ({ n })), { info: () => '+2 on attack and damage rolls and on Bluff, Knowledge, Perception, Sense Motive and Survival checks against them.' }),
  pickRow('Ranger', 11, 'terrain', 'Favored terrain', () => (CLS('Ranger').terrains || []).map(n => ({ n })), { info: () => '+2 on initiative and on Knowledge (geography), Perception, Stealth and Survival checks there.' }),
  pickRow('Sorcerer', 1, 'bloodline', 'Bloodline', () => D.options.bloodline || [], { info: (R, n) => `Bloodline powers so far: ${[[3, '1st'], [7, '3rd'], [15, '9th'], [19, '15th']].filter(([l]) => n >= l).map(x => x[1]).join(', ') || 'none until 3rd level'}, as a sorcerer of level ${n}.` }),
  pickRow('Witch', 1, 'patron', 'Patron', () => COPT.get('witch-patrons') || []),
  pickRow('Witch', 7, 'hex', 'Hex', () => upTo('witch-hexes', 1), { info: (R, n) => `Works as for a witch of level ${n >= 15 ? 8 : 1}.` }),
  pickRow('Witch', 11, 'cantrip', 'Cantrip (at will)', cantripsOf('witch')),
  pickRow('Witch', 15, 'hex2', 'Second hex', () => upTo('witch-hexes', 1), { info: () => 'Works as for a witch of level 1.' }),
  pickRow('Witch', 19, 'major', 'Major hex', () => (COPT.get('witch-hexes') || []).filter(r => r.min === 10 && !/^ice tomb/i.test(r.n)).map(r => Object.assign({}, r, { min: 1 })), { info: () => 'Works as for a witch of level 10.' }),
  pickRow('Wizard', 1, 'school', 'Arcane school', () => (D.options.school || []).filter(r => !/^Universalist/i.test(r.n))),
  pickRow('Wizard', 11, 'cantrip', 'Cantrip of your school (at will)', cantripsOf('wizard')),
  pickRow('Wizard', 15, 'disc', 'Arcane discovery (or leave blank and take a wizard bonus feat)', () => (D.options.discovery || []), { optional: true }),
];
CLASS_RULES[VMC] = {
  effects(L) { const r = vmcRules(); return r.fx ? parseEffects(r.fx(L), `${vmcClass()} (variant multiclass)`).map(e => e.t === 'dr' ? Object.assign(e, { vs: '—' }) : e) : []; },
  featSlots(L) { const r = vmcRules(), out = r.feats ? r.feats(L) : [];
    return isVmc('Wizard') && !vmcPicked('disc')[0] ? [...out, { key: 'vmcw15', lvl: 15, why: 'Wizard (variant multiclass): wizard bonus feat (metamagic, item creation or Spell Mastery)' }] : out; },
  armorLimits(R, L) {
    const at = isVmc('Fighter') ? (L >= 15 ? 2 : L >= 7 ? 1 : 0) : 0; if (!at || !R.armor) return;
    R.armorTraining = (R.armorTraining || 0) + at; if (R.maxdex != null) R.maxdex += at; if (R.acp) R.acp = Math.min(0, R.acp + at);
  },
  attackMods(base) {
    if (!isVmc('Fighter', 11)) return []; const mine = trainingBonuses([11, 19].filter(l => l <= C.level), ((C.choices || {})[VMC] || {}).group || {}), gs = groupsOf(base);
    const best = mine.filter(x => gs.includes(x.pick)).sort((a, b) => b.bonus - a.bonus)[0];
    return best ? [{ src: `Weapon training (${best.pick})`, atk: best.bonus, dmg: best.bonus }] : [];
  },
  attacks(R, M) { return vmcMonk() && !levelsIn('Brawler') ? [Object.assign(unarmedRow(VMC, M), { note: 'Monk (variant multiclass) unarmed strike.' })] : []; },
  companionLevel(L) { return VMC_COMPANION(L); },
  uses(R, L) { const r = vmcRules(); return r.uses ? r.uses(L, R.mod) : []; },
  classCard(R, L) {
    const cls = vmcClass(), gone = VMC_FEAT_LEVELS.filter(l => l <= L);
    return vmcPickCard() + `<div class="card"><h2>${esc(cls)}: second class features</h2><table><tr><th class="n">Level</th><th>Feature</th></tr>${D.vmc[cls].map(([l, n, t]) => `<tr class="${l > L ? 'mut' : ''}"><td class="n">${l}</td><td class="small"><b>${esc(n)}</b>: ${esc(t.split('\n')[0])}</td></tr>`).join('')}</table>
      <p class="hint">${gone.length ? `No feats from character level${gone.length > 1 ? 's' : ''} ${gone.join(', ')}: a feat saved there stays in the file and comes back when you switch the second class off.` : 'The feat at 3rd level is the first one given up.'}</p></div>`;
  },
  sheetBoxes(R, L) { return this.uses(R, L).map(([n, v, what]) => statBox('', n, v, null, what)).join(''); },
  sheetNotes(R, L) { const r = vmcRules(), t = r.says && r.says(L, R.mod); return t ? `<p class="small">${esc(t)}.</p>` : ''; },
  resources(R, L) { return this.uses(R, L).map(([n, v]) => ({ key: 'vmc' + lc(n).replace(/\W+/g, ''), n, v, unit: 'times' })); },
};
/** Class tab: the second class itself, whenever the optional rule is on. */
function vmcPickCard() {
  if (!optOn('vmc')) return '';
  return `<div class="card" id="vmc"><h2>Variant multiclassing <span class="pill p-ask">ASK YOUR GM</span></h2><label>Second class ${sel('vmc', [['', '— none —'], ...Object.keys(D.vmc).sort().filter(c => !vmcBarred(c)).map(c => [c, c])])}</label>${C.vmc && !vmcClass() ? ` <span class="bad">${esc(C.vmc)}: ${esc(vmcBarred(C.vmc) || 'not a second class')}.</span>` : ''}
   <p class="hint">Its features take the place of your feats at character levels 3, 7, 11, 15 and 19. You can't take levels in the same class.</p></div>`;
}
