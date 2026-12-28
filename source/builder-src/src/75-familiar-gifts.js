/* ---------- what the master's feats, archetypes and race add to a familiar ----------
   The familiar's side of 75-companion-master.js, with the same helpers (MasterGifts). FAM_GIFTS, one row each:
     cls, arch  the archetype that has the feature and the class whose levels count (as "n"); hex: a witch's hex instead
     feat       a feat of the character instead ("n" is the character level)
     trait      an alternate racial trait of the character
     kept       with a feat: the familiar archetype it asks for
     at         the level it starts
     give(G, n, F)  what it does. F: the familiar (familiarOf)
   A new archetype or feat = one row, then tests/familiar.js. Evolutions (Evolved Familiar, homunculist, clocksmith, figment)
   are kept in C.fam.evo = [{ n, c }], the familiar's own feats in C.fam.feats (text), the half-orc's raise in C.fam.raise. */
class FamGifts extends MasterGifts {
  constructor(size) { super(size); Object.assign(this, { type: '', armor: null, attacks: [], up: [], heavy: [], noSpecials: false, ranksOf: {} }); }
  is(type) { this.type = type; return this; }
  /** Every speed of one mode: fly, swim, climb... as fast as it walks, unless it is faster already. */
  move(mode, more = '') { this.speeds.push(s => { const v = parseInt(s, 10) || 10, had = new RegExp(`\\b${mode} (\\d+)`).exec(s); return had && +had[1] >= v ? s : had ? s.replace(had[0], `${mode} ${v}`) : /^\d/.test(s) ? `${s}, ${mode} ${v} ft.${more}` : s; }); return this; }
}
const combatFeats = () => [...new Set(chosenFeats().map(f => f.n))].filter(n => { const f = findFeat(n); return f && (f.ft || []).includes('Combat'); });
const daily = (n, at, by) => 1 + Math.floor(Math.max(0, n - at) / by);
const FAM_GIFTS = [
  { cls: 'Fighter', arch: 'Eldritch Guardian', at: 2, give(G) { const own = combatFeats(); G.feat(...own); G.text(`Share training: uses your combat feats while it sees and hears you${own.length ? '' : ' (you have none yet)'}`); } },
  { cls: 'Alchemist', arch: 'Horticulturist', give: G => G.is('plant') }, { cls: 'Wizard', arch: 'Clocksmith', give: G => G.is('construct (clockwork)').text('Construct immunities') },
  { cls: 'Alchemist', arch: 'Tinkerer', at: 2, give: (G, n) => G.text(`Tinkering, ${n >= 5 ? 'two' : 'one'} of: DR 2/adamantine, resist cold 5, resist fire 5, average maneuverability`) },
  { cls: 'Alchemist', arch: 'Tinkerer', at: 8, give: G => G.text('Greater tinkering, one of: bite 1d4, DR 10/adamantine, a bonus feat, +10 alchemical on Stealth') },
  { cls: 'Alchemist', arch: 'Cruorchymist', at: 4, give: (G, n) => G.text(`Blood augmentation: ${n >= 12 ? 'two animal aspects' : 'an animal aspect'} for 1 minute (swift action, 1 Constitution damage${n >= 12 ? '; 2 a minute for two' : ''})`) },
  { cls: 'Witch', arch: 'Coral Witch', give: G => G.is('vermin (aquatic)').text('Breathes air and water; immune to mind-affecting effects') },
  { cls: 'Witch', arch: 'Gingerbread Witch', give(G) { G.is('construct').text('Construct immunities, darkvision 60 ft.; none of the animal\'s special abilities'); G.noSpecials = true; } },
  { cls: 'Witch', arch: 'Venom Siphoner', give: (G, n) => G.text(`Siphoner poison on its bite or claws: Fort DC ${10 + famHalf(n) + (R_MOD.Int || 0)}, 1/round for 6 rounds, 1d2 Dex, cure 1 save (a familiar with poison of its own: that lasts half again as long)`) },
  { cls: 'Witch', arch: 'Synergist', give: (G, n) => G.text(`Symbiosis: melds with your body as a standard action and can't be targeted there; you get its darkvision or low-light vision${n >= 5 ? ', other senses and movement' : ''}${n >= 8 ? `, its flight ${n >= 11 ? 'all day' : `${n} minutes a day`}` : ''} and a natural attack of its kind`) },
  { cls: 'Wizard', arch: 'First World Caller', give(G, n) { G.is('fey and animal').text('Fey-touched template'); G.armor = v => Math.floor(v / 2); if (n >= 10) G.move('fly', ' (average)').text('Gossamer wings', 10); } },
  { cls: 'Wizard', arch: 'Familiar Adept', give: (G, n) => G.text(`Focused school: your 1st-level school ability ${1 + Math.floor(n / 5)}/day, without using up yours`) },
  { cls: 'Wizard', arch: 'Spirit Binder', give: (G, n) => G.text(`Attack bonus and base saves of the loved one's favored class at your level (type the difference under other effects); lost talents: ${1 + Math.floor(n / 5)} feat${n >= 5 ? 's' : ''} of its own`) },
  { cls: 'Paladin', arch: 'Chosen One', give(G, n) { G.ranksOf['Knowledge (religion)'] = n; } },
  { cls: 'Paladin', arch: 'Chosen One', at: 2, give: (G, n) => G.text(`Lay on paws: your lay on hands with its mercies, for two of your uses${n >= 4 ? '; channels positive energy for four' : ''}`) },
  { cls: 'Paladin', arch: 'Chosen One', at: 7, give: G => G.text('Changes between its true form and its animal form at will') }, { cls: 'Paladin', arch: 'Chosen One', at: 11, give: G => G.text('Smites with you whenever you smite evil') },
  { cls: 'Bard', arch: 'Duettist', at: 4, give: (G, n) => G.text(`Performs for you: 2 rounds of your performance a round${n >= 8 ? '; the same one together +2 DC and +1 competence for 3' : ''}${n >= 14 ? '; two different ones at once for 3' : ''}`) },
  { cls: 'Rogue', arch: 'Carnivalist', at: 2, give: (G, n) => G.text(`Sneak attack +${daily(n, 2, 4)}d6 within 30 ft. of you`) }, { cls: 'Rogue', arch: 'Carnivalist', at: 6, give: (G, n) => G.text(`Trained legerdemain: Disable Device or Sleight of Hand at your command, +${famHalf(n)} competence`) },
  { cls: 'Investigator', arch: 'Bonded Investigator', at: 4, give: G => G.text('Uses your inspiration pool on its own rolls') },
  { cls: 'Magus', arch: 'Beastblade', at: 4, give: G => G.text('Holds a touch spell while you cast others') }, { cls: 'Magus', arch: 'Beastblade', at: 7, give: G => G.text(`Familiar pool: up to ${Math.max(0, R_MOD.Int || 0)} magus spells a day as its own spell-like abilities, one arcane pool point each, three spell levels below your best`) },
  { cls: 'Magus', arch: 'Beastblade', at: 11, give: G => G.text('When it delivers a touch spell to a creature you threaten, that creature provokes an attack from you') },
  { cls: 'Magus', arch: 'Nature-Bonded Magus', at: 4, give: (G, n) => G.text(`Merges with you as a standard action: half its natural armor adjustment is yours${n >= 11 ? ', and +4 enhancement to Strength and Constitution' : ''}`) },
  { cls: 'Cleric', arch: 'Demonic Apostle', at: 3, give(G, n) { if (n < 7) G.template('Fiendish', n); } },
  { cls: 'Cleric', arch: 'Fiendish Vessel', at: 3, give: (G, n) => G.text(`Augury${n >= 9 ? ' and divination' : ''} through it 1/day; your channeled energy may start from it within 30 ft.`) },
  { cls: 'Druid', arch: 'Swarm Monger', give: (G, n) => G.text(`Swarm form ${Math.max(1, R_MOD.Wis || 0)}/day (standard action, ${n} minutes): fills four squares, ${n >= 16 ? 4 : n >= 11 ? 3 : n >= 6 ? 2 : 1}d6 swarm damage, temporary hit points equal to half yours${n >= 5 ? `; Fort DC ${10 + famHalf(n) + (R_MOD.Wis || 0)} or ${n >= 12 ? 'nauseated' : 'sickened'}` : ''}`) },
  { cls: 'Vigilante', arch: 'Magical Child', at: 3, give: (G, n) => G.text(`DR ${n}/magic in its vigilante form${n >= 9 ? '; changes between its forms at will' : ''}`) }, { cls: 'Vigilante', arch: 'Magical Child', at: 20, give: G => G.text('Makes vengeance strikes as you do') },
  { cls: 'Mesmerist', arch: 'Eyebiter', give: G => G.text('Leaves your eye socket as a standard action; you are dazzled while it is out') }, { cls: 'Mesmerist', arch: 'Eyebiter', at: 5, give: G => G.text('For one mesmerist trick you see through it, or use your stare from its place') }, { cls: 'Mesmerist', arch: 'Eyebiter', at: 11, give: G => G.text('All-around vision for you while it is out: you can\'t be flanked') },
  { cls: 'Spiritualist', arch: 'Soul Warden', at: 2, give: (G, n) => G.text(`Bonded senses with it${n >= 6 ? '; phantom recall brings it to you' : ''}`) },
  { cls: 'Gunslinger', arch: 'Buccaneer', at: 5, give: G => G.text('You have evasion while it is within 30 ft.') },
  { cls: 'Witch', hex: 'Iceplant', give: G => G.text('Iceplant: +2 natural armor (doesn\'t add to natural armor it has) and endure elements') },
  { feat: 'Celestial Servant', give(G) { G.template('Celestial', C.level).is('magical beast'); } },
  { feat: 'Vampiric Companion', give: G => G.is('undead').text('Fast healing 5; has your dhampir or vampire weaknesses') },
  { feat: 'Victory Through Unity', give(G, n, F, param) { const k = Object.keys(ANIMAL_FOCI['']).find(x => lc(x) === lc(param)); if (k) giveFocus(G, k, focusFx(ANIMAL_FOCI[''][k], 1)); else if (pickSays('Victory Through Unity', param)) G.text(`${param}: ${pickSays('Victory Through Unity', param)}`); else G.text('One animal aspect of a 1st-level hunter (choose it on the Feats tab)'); } },
  { feat: 'Spark of the Uncanny', give: G => G.text('Speaks one language you know') }, { feat: 'Shapeless Familiar', give: G => G.text('Change shape into one other form of its size, as beast shape II') }, { feat: 'Changeling Familiar', give: G => G.text('Change shape into one child or teenager of your kind, as alter self') },
  { feat: 'Far-Roaming Familiar', give: G => G.text('The empathic link reaches any distance') }, { feat: 'Unfettered Familiar', give: G => G.text('Once a day you give it a touch spell from up to 30 ft. away') },
  { feat: 'Distant Spell Link', give: G => G.text(`Share spells and handing over touch spells reach ${25 + 5 * Math.floor(C.level / 2)} ft.`) }, { feat: 'Die for Your Master', give: G => G.text('Attached to you, it throws itself in the way of a blow that would drop you (Reflex DC = the damage)') },
  { feat: 'Polyglot Familiar', give: (G, n, F, param) => G.text(`Speaks with ${param || 'one category of animals'}`) },
  { feat: 'Telepathic Link', give: G => G.text('Telepathy with you up to 1 mile') }, { feat: 'Familiar Spell', give: G => G.text('You can hand it a prepared spell (three spell levels higher), which it casts later at your caster level') },
  { feat: 'Improved Share Spells', give: G => G.text('A lasting spell you cast on yourself also works on it within 5 ft., for half the time on each') },
  { feat: "Mauler's Endurance", kept: 'Mauler', give: G => G.effect(`hp +${2 * C.level}`) }, { feat: "Guardian's Return", kept: 'Protector', give: G => G.text('Once a day, when a melee attack hurts you, it teleports back into your square (immediate action)') },
  { feat: "Sage's Guidance", kept: 'Sage', give: G => G.text('When it knows a foe or a hazard, you get +2 insight on attacks and skill checks against it for 1 round') }, { feat: "Decoy's Misdirection", kept: 'Decoy', give: G => G.text('Within 30 ft. you notice scrying you resist, and can show it something else') },
  { feat: "Emissary's Emboldening", kept: 'Emissary', give: G => G.text(C.level >= 20 ? 'You are immune to fear effects while it is beside you' : `+${1 + Math.floor(C.level / 4)} morale against fear effects for you while it is beside you`) },
  { feat: "Figment's Fluidity", kept: 'Figment', give: (G, n, F) => G.text(`Moves 1 of its evolution points ${F.lv >= 13 ? 3 : F.lv >= 7 ? 2 : 1}/day (full-round action)`) }, { feat: "Mascot's Affection", kept: 'Mascot', give: G => G.text('Its team may have two members more') },
  { trait: 'Shaman Enhancement', give(G) { const a = (C.fam || {}).raise; if (a) G.ability({ [a]: 2 }); else G.text('+2 Strength, Dexterity or Constitution: choose below'); } },
];
/** All of it for this familiar: a FamGifts. */
function famGifts(F) {
  const G = new FamGifts(F.rec.size);
  for (const r of FAM_GIFTS) {
    let n = C.level, param = '';
    if (r.feat) { if (!hasFeat(r.feat) || (r.kept && !famArchNames(F).includes(r.kept))) continue; param = chosenFeats().map(f => f.n).filter(x => lc(x).startsWith(lc(r.feat))).map(featParam).find(Boolean) || ''; }
    else if (r.trait) { if (!altTraitsHeld().some(t => t.n === r.trait)) continue; }
    else { n = levelsOf(r.cls); if (n < (r.at || 1) || (r.arch && !hasArch(r.arch)) || (r.hex && !pickedFor(r.cls, 'hex', n).some(h => lc(h).startsWith(lc(r.hex))))) continue; }
    G.src = r.feat ? `Feat: ${r.feat}` : r.arch || r.hex || r.trait; G.at = r.at || 1; r.give(G, n, F, param);
  }
  if (F.rec.tpl) { G.src = F.rec.n; G.template(F.rec.tpl, Math.max(C.level, F.rec.hd)); }
  if (F.tumor) { G.src = 'Tumor familiar'; G.text('Fast healing 5 while attached to you; comes off or goes back on as a standard action; helps you attached or not'); }
  if (F.voice) { G.src = 'Elemental Whispers'; G.text('A voice in your mind. Standard action: a body of your element within 30 ft., for as long as you concentrate and it takes no damage; no Alertness for you meanwhile'); }
  G.src = 'Its own feat'; G.feat(...famOwnFeats());
  for (const e of famEvos(F)) { G.src = 'Evolution'; famEvolve(G, e, F); }
  const fcb = fcbForCreature(FAM_FCB); G.fx.push(...fcb.fx); G.nat.push(...fcb.natural);
  for (const [src, l, t] of fcb.lines) { const p = fcbPicks().find(x => fcbName(x) === src), half = p && /\+?1\/2 bonus on Stealth checks and Perception/i.test(p.text) ? Math.floor(p.n / 2) : 0; if (half) G.fx.push(...parseEffects(`skill:Stealth +${half}; skill:Perception +${half}`, src)); else G.lines.push([src, l, t]); }
  return G;
}
/** Favored class bonuses that go to the familiar itself. Spells stored in it are the witch's; the halfling's level is famRaceLevels(). */
const FAM_FCB = /^(?!.*(?:\bspell from\b|effective class level)).*\bfamiliar\b/;
/** Halfling wizards: half a level more for the familiar's natural armor, Intelligence and special abilities each time. */
const famRaceLevels = () => fcbPicks().filter(p => /effective class level.*\bfamiliar/i.test(p.text)).reduce((t, p) => t + Math.floor(p.n / 2), 0);
const famOwnFeats = () => String((C.fam || {}).feats || '').split(/,\s*(?![^(]*\))/).map(f => f.trim()).filter(Boolean);
/** What lets the familiar have feats of its own: [text]; the field shows then, or when something is in it. */
const famFeatSources = () => [hasArch('Beast-Bonded') && 'Beast-Bonded: any feat you give it instead of taking one', hasArch('Spirit Binder') && levelsIn('Wizard') && `Spirit Binder: ${1 + Math.floor(levelsIn('Wizard') / 5)}`, hasArch('Tinkerer') && levelsIn('Alchemist') >= 8 && 'Tinkerer: one, if you choose it as greater tinkering'].filter(Boolean);

/* ----- evolutions ----- */
/** Evolution points of the familiar: [[source, points]]. */
const famEvoSources = F => [['Evolved Familiar', chosenFeats().filter(f => /^Evolved Familiar\b/i.test(f.n)).length], ['Homunculist', hasArch('Homunculist') ? Math.floor(levelsIn('Alchemist') / 4) : 0], ['Clocksmith', hasArch('Clocksmith') ? Math.floor(levelsIn('Wizard') / 5) : 0],
  ['Figment', famArchNames(F).includes('Figment') && F.lv >= 3 ? F.lv >= 13 ? 3 : F.lv >= 7 ? 2 : 1 : 0]].filter(x => x[1]);
const famEvoRec = n => (COPT.get(EVO.Summoner.grp) || []).find(x => evoKey(x.n) === evoKey(n));
const famEvoCost = e => { const k = evoKey(e.n), base = EVO_COST.Summoner.get(k); return base == null ? 0 : base + (EVO_MORE[k] ? EVO_MORE[k](evoChoice(e)) : 0); };
/** The evolutions chosen, when something gives points: [{ n, c }]. */
const famEvos = F => famEvoSources(F).length ? ((C.fam || {}).evo || []).filter(e => e && e.n) : [];
const famDie = (die, size) => { for (let i = SIZE_ORDER.indexOf(size); i < 4; i++) die = DIE_DOWN[die] || die; return die; }; // PET_ATTACKS has a Medium creature's dice
function famEvolve(G, e, F) {
  const k = evoKey(e.n), c = evoChoice(e), name = e.n.replace(/\s*\(.*\)$/, '');
  if (k === 'bite' && F.rec.atk.some(a => attackKind(a[0]) === 'bite')) { G.heavy.push('bite'); G.text('Its bite adds 1½ times its Strength'); }
  else if (PET_ATTACKS[k]) { const [count, die, secondary] = PET_ATTACKS[k]; G.attacks.push({ n: count > 1 ? `${count} ${/s$/.test(k) ? k : k + 's'}` : k, die: famDie(die, G.size), secondary: !!secondary }); }
  else if (k === 'improved natural armor') G.natural(2); else if (k === 'ability increase' && ABIL.includes(c)) G.ability({ [c]: 2 }); else if (k === 'skilled' && c) G.effect(`skill:${c} racial +8`);
  else if (k === 'improved damage') { G.up.push(c); } else if (k === 'swim' || k === 'climb') G.move(k); else if (k === 'flight') G.move('fly', ' (good)'); else if (k === 'burrow') G.speeds.push(s => /burrow/.test(s) ? s : `${s}, burrow ${Math.max(5, Math.floor(parseInt(s, 10) / 2))} ft.`);
  if (k === 'resistance') G.text(`Resist ${c || 'one energy type'} ${Math.min(15, 5 + 5 * Math.floor(C.level / 5))}`); else if (!/^(improved natural armor|ability increase|swim|climb|flight|burrow)$/.test(k) && !PET_ATTACKS[k]) G.text(`${name}${c ? ` (${c})` : ''}`);
}
/** What is wrong with the evolutions: [text]. */
function famEvoProblems(F) {
  const src = famEvoSources(F), pool = src.reduce((t, x) => t + x[1], 0), own = famEvos(F), spent = own.reduce((t, e) => t + famEvoCost(e), 0), out = [];
  if (spent > pool) out.push(`${spent} evolution points spent, it has ${pool}`);
  const onlyFeat = src.length === 1 && src[0][0] === 'Evolved Familiar'; for (const e of own) { const r = famEvoRec(e.n); if (!r) out.push(`${e.n}: no such evolution`); else if (onlyFeat && famEvoCost(e) > 1) out.push(`${r.n.replace(/\s*\(.*/, '')} costs ${famEvoCost(e)} points: Evolved Familiar gives 1-point evolutions`);
    else if (/only available to[^.]*base form|must (?:have|be)[^.]*base form/.test(r.text) && src.some(x => x[0] !== 'Evolved Familiar')) out.push(`${r.n.replace(/\s*\(.*/, '')} asks for a base form, which a familiar doesn't have`); }
  return out;
}
/** The card's part for them: rows to pick, points left. */
function famEvoCard(F) {
  const src = famEvoSources(F); if (!src.length) return ''; const pool = src.reduce((t, x) => t + x[1], 0), rows = C.fam.evo || [], spent = famEvos(F).reduce((t, e) => t + famEvoCost(e), 0);
  datalist('famEvoList', 'famEvo', () => (COPT.get(EVO.Summoner.grp) || []).filter(r => (EVO_COST.Summoner.get(evoKey(r.n)) || 9) <= 3).map(r => `<option value="${esc(r.n.replace(/\s*\(.*\)$/, ''))}" label="${EVO_COST.Summoner.get(evoKey(r.n))}"></option>`).join(''));
  return `<div class="row" style="margin-top:6px"><b>Evolutions</b> <span class="small mut">${spent} of ${pool} point${pool > 1 ? 's' : ''} (${src.map(([n, v]) => `${esc(n)} ${v}`).join(', ')})</span>${rows.map((e, i) => { const ask = EVO_ASK[evoKey((e || {}).n || '')], r = e && e.n && famEvoRec(e.n);
    return `<span class="chip"><input list="famEvoList" data-p="fam.evo.${i}.n" value="${esc((e || {}).n || '')}" placeholder="Evolution…" style="width:150px" aria-label="Evolution ${i + 1}">${ask && ask[0] ? sel(`fam.evo.${i}.c`, [['', ask[0] + '…'], ...ask[1]]) : ''}${r ? abilityFold('rules', r.text, '', r) : ''}<button class="btn x" data-del="fam.evo" data-i="${i}" aria-label="Remove">×</button></span>`; }).join('')}
    ${spent < pool ? '<button class="btn small" data-famevo>Add evolution</button>' : ''}</div>${famEvoProblems(F).map(t => `<div class="issue">${esc(t)}</div>`).join('')}`;
}
document.addEventListener('click', e => { if (!e.target.closest('[data-famevo]')) return; const S = C.fam = C.fam || {}; (S.evo = Array.isArray(S.evo) ? S.evo : []).push({ n: '', c: '' }); render(); document.querySelector(`[data-p="fam.evo.${S.evo.length - 1}.n"]`)?.focus(); });
