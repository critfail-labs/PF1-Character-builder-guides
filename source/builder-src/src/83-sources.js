/* ---------- Where each exported thing came from ----------
   Every export (Roll20 both sheets, Forge / Foundry) puts a plain "Source:" line at the top of each feat, class
   feature, class choice, archetype, racial trait, trait, spell, homebrew pick and mythic pick, so a GM can check the
   sheet against the rulebooks without opening the builder. The wording is fixed and rule-book style, for example
     Source: Level 7 · Cavalier level 6: bonus feat
     Source: Level 1 · General feat (every odd level)
     Source: Level 1 · Racial trait: Bonus Feat (Human)
   One place makes the wording, so the exports and the builder can't drift apart.
   Slot fields read (featSlots, 30-calc.js): key, lvl, why, cls (class hooks, archetypes), arch + clsLvl
   (archetype bonus feats), bonus (C.bonusFeats index), eitrFree. */

const raceNameOf = () => S(C.race.mode === 'custom' ? C.race.name || 'custom race' : C.race.std);
// Gestalt: a class only on the second side gets a note, since a GM checks both class tables.
const gestaltNote = cls => gestaltOn() && cls && sideClasses(1).some(([c]) => c === cls) && !sideClasses(0).some(([c]) => c === cls) ? ' (gestalt, second class)' : '';

/** What a feat slot is, in words, without the character level: "Cavalier level 6: bonus feat". */
function featSlotSource(s) {
  const why = S(s.why);
  if (/^c\d+$/.test(s.key)) return 'General feat (every odd level)';
  if (s.bonus != null) { const b = C.bonusFeats[s.bonus] || {};
    if (b.bought) return 'Bought with gold (Gambit HOUSE RULE: buying feats)';
    return b.why && b.why !== 'Bonus feat' ? 'Bonus feat: ' + b.why : 'Bonus feat (added by the player, no source written down)'; }
  if (s.eitrFree) return why.replace(/^Elephant in the Room: free/, 'Elephant in the Room (THIRD-PARTY rule): free feat');
  if (/^hb/.test(s.key)) return why.replace(/^Homebrew: /, 'HOMEBREW pack: ');
  if (/^r(ace|f)/.test(s.key)) { const t = why === 'Race bonus feat' ? 'Bonus Feat' : why.replace(/ \(racial trait\)$/, ''); return `Racial trait: ${t} (${raceNameOf()})`; }
  if (s.arch) return `${s.arch} archetype, ${s.cls} level ${s.clsLvl}: bonus feat${gestaltNote(s.cls)}`;
  if (s.cls) {
    const m = /^(.+?) (\d+):? (.+)$/.exec(why); // "Fighter 4: bonus feat", "Wizard 5 bonus feat (...)"
    if (m && lc(m[1]) === lc(s.cls)) return `${s.cls} level ${m[2]}: ${m[3]}${gestaltNote(s.cls)}`;
    return `${s.cls} level ${levelsIn(s.cls, s.lvl)}: ${why.replace(new RegExp('^' + s.cls.replace(/[^\w ]/g, '.') + ':?\\s*', 'i'), '')}${gestaltNote(s.cls)}`;
  }
  return why || 'Feat';
}
/** "Level 7 · Cavalier level 6: bonus feat" for a chosen feat ({ lvl, slot }, chosenFeats in 30-calc.js). */
const featSource = f => `Level ${f.lvl} · ${featSlotSource(f.slot)}`;

/** Feats as every exporter writes them: chosen feats by the level they came at, then mythic feats ({ n, lvl, src, mythic }). */
function exportFeats() {
  const out = chosenFeats().map(f => ({ n: f.n, lvl: f.lvl, src: featSource(f), mythic: false })).sort((a, b) => a.lvl - b.lvl), have = new Set(out.map(f => lc(f.n)));
  const t = mythicTier(); // 99-mythic.js
  if (t) for (const [k, n] of Object.entries(C.mythic.feats || {})) if (n && +k <= t && !have.has(lc(n))) { have.add(lc(n)); out.push({ n, lvl: C.level, src: mythicSource('Mythic feat', k, C.mythic.path), mythic: true }); }
  return out;
}
/** A feat's rules text with its Source line on top (mythic feats read the mythic feat list). */
const featExportText = (f, uses) => srcLine(f.src, (uses ? usesLine(uses) + '\n' : '') + (f.mythic ? r20Text((mythFeatRec(f.n) || {}).text) || r20FeatText(f.n) : r20FeatText(f.n))); // uses: 85-vtt-extras.js

/** Class feature from the class table: "Level 3 · Cavalier level 3 class feature (improves at Cavalier level 9)". */
function classFeatureSource(f) {
  if (f.cls === VMC) return `Level ${f.l} · ${vmcClass()} feature from variant multiclassing (optional rule, ASK YOUR GM)`; // 66-variant-multiclass.js
  if (f.cls === SOUL_CLASS) return borrowedSource(); // 57-soul-orthodoxy.js
  if (f.cls === OBEY) return `${obeyClass() ? obeyClass().cls : obeyFeat()}: ${/^Obedience to/.test(f.n) ? 'daily obedience' : `divine boon ${f.n0} of your god`}`; // 66-obedience.js
  const at = charLevelOf(f.cls, f.n0) || f.l || f.n0;
  return `Level ${at} · ${f.cls} level ${f.n0} ${f.arch ? f.arch + ' archetype' : 'class'} feature${f.last !== f.n0 ? ` (improves up to ${f.cls} level ${f.last})` : ''}${gestaltNote(f.cls)}`;
}
/** Class choice (order, domain, talent...): "Level 2 · Rogue level 2 choice: Rogue talent". */
const choiceSource = p => p.cls === VMC ? `Level ${p.k} · ${vmcClass()} choice from variant multiclassing (optional rule, ASK YOUR GM): ${p.label}`
  : `${p.k ? `Level ${charLevelOf(p.cls, p.k) || p.k} · ${p.cls} level ${p.k}` : p.cls} choice: ${p.label}${gestaltNote(p.cls)}`;
const archetypeSource = cls => `Level 1 · ${cls} archetype (changes the class features it replaces)${gestaltNote(cls)}`;
const raceTraitSource = kind => `Level 1 · ${kind} (${raceNameOf()})`;
function traitSource(t) {
  const r = TRAIT.get(lc(t.n)) || {}, raw = S(r.cat || t.cat), cat = ((/\(([^)]+)\)/.exec(raw) || [, raw])[1]).replace(/\s*traits?$/i, '');
  return /drawback/i.test(cat) ? `Level 1 · Drawback (${C.gambit ? 'Gambit HOUSE RULE R0008' : 'optional rule, ASK YOUR GM'})` : `Level 1 · ${cat ? cat + ' trait' : 'Character trait'} (character trait)`;
}
const homebrewSource = r => r.e.type === 'power' ? POWER_SOURCE : `HOMEBREW pack: ${S((r.e.pack || {}).pack || (r.e.pack || {}).name || 'homebrew')} (${r.type})`;

/** Spell: "Cleric spell level 2 (caster level 5)", plus domain or bloodline when the spell is one of those. */
function spellSource(K, name, lvl) {
  const cls = K.ci.cls, plain = n => lc(spellParts(n).base), base = plain(name);
  let why = '';
  if (isDaySpell(name)) why = ', Occult Focus spell of the day: once for free, then with your spell slots'; // 69-occult-focus.js
  else if (K.bonusKnown && plain(K.bonusKnown[lvl]) === base) why = `, ${lc(bonusSpellLabel(cls))} spell`;
  else if (((K.archKnown || {})[lvl] || []).some(n => plain(n) === base)) why = ', known for free';
  else for (const [d, sp] of slotSpells(K)) if (plain(sp[lvl]) === base) { why = `, ${d.n.replace(/ (Domain|Spirit)$/, '')} ${K.slotLabel === 'spirit magic' ? 'spirit' : 'domain'} spell`; break; }
  return `${cls} spell level ${lvl}${why} (caster level ${K.cl})${gestaltNote(cls)}`;
}
const mythicSource = (what, tier, path) => `Mythic tier ${tier || 1} · ${what} (${S(path) || 'mythic path'})`;
// Plain text and Foundry HTML versions of the Source line, put at the top of each description.
const srcLine = (src, desc) => `Source: ${src}` + (S(desc).trim() ? '\n\n' + S(desc).trim() : '');
const srcHtml = src => `<p><b>Source:</b> ${esc(src)}</p>`;
const GEAR_HOW = { bought: 'Bought', crafted: 'Crafted (half price for the part the crafter makes)', found: 'Found or given (no gold spent)', custom: 'Paid a price set by hand' };
/** Gear: "Bought, 2,000 gp (market 2,000 gp)" plus whether it was made in the item maker or comes from a homebrew pack. */
function gearSource(g) {
  const r = findItem(g.item) || {}, paid = gearPaid(g), mk = +g.market || 0;
  return `${GEAR_HOW[g.how] || 'Bought'}, ${paid.toLocaleString('en-US')} gp${paid !== mk ? ` (market ${mk.toLocaleString('en-US')} gp)` : ''}` +
    (g.made ? ', made with the builder\'s item maker from the core pricing rules' : '') + (r.hb ? ', HOMEBREW item' : '');
}
