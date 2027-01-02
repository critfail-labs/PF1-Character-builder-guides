/* ---------- Where each exported thing came from ----------
   Every export (Roll20 both sheets, Forge / Foundry) puts a plain "Source:" line at the top of each feat, class
   feature, class choice, archetype, racial trait, trait, spell, homebrew pick and mythic pick, so a GM can check the
   sheet against the rulebooks without opening the builder. The wording is as short as a player would write it:
     Source: Level 3 feat
     Source: Druid 4 (Skinshaper)
     Source: Level 7, Cavalier 6: bonus feat      (the character level only where it isn't the class level)
     Source: Racial trait (Human)
   Rule for every text that goes onto a sheet: rules shorthand only. Nothing about the builder, no advice, no reminders to the
   GM, no capitals for emphasis; those belong on the builder's own screens. tests/plain-sheet.js checks it.
   r20Source (88-roll20-read.js) reads these lines back, and the longer ones written before v0.62 ("Level 7 · Cavalier level 6:
   bonus feat"), so change both together.
   Slot fields read (featSlots, 30-calc.js): key, lvl, why, cls (class hooks, archetypes), arch + clsLvl
   (archetype bonus feats), bonus (C.bonusFeats index), eitrFree. */

const raceNameOf = () => S(C.race.mode === 'custom' ? C.race.name || 'custom race' : C.race.std);
// Gestalt: a class only on the second side gets a note, since a GM checks both class tables.
const gestaltNote = cls => gestaltOn() && cls && sideClasses(1).some(([c]) => c === cls) && !sideClasses(0).some(([c]) => c === cls) ? ' (gestalt, second class)' : '';

/** "Cavalier 6", with the character level in front where it is another one: "Level 7, Cavalier 6". */
const classAt = (cls, n, lvl) => `${lvl && +lvl !== +n ? `Level ${lvl}, ` : ''}${r20ClassName(cls)} ${n}`;
/** What gives a feat slot: "Level 7, Cavalier 6: bonus feat", "Level 3 feat". */
function featSlotSource(s) {
  const why = S(s.why);
  if (/^c\d+$/.test(s.key)) return `Level ${s.lvl} feat`;
  const at = t => `Level ${s.lvl}, ${t}`;
  if (s.bonus != null) { const b = C.bonusFeats[s.bonus] || {};
    if (b.bought) return at('purchased');
    return at(b.why && b.why !== 'Bonus feat' ? 'bonus feat: ' + b.why : 'bonus feat'); }
  if (s.eitrFree) return at(why.replace(/^Elephant in the Room: free/, 'Elephant in the Room'));
  if (/^hb/.test(s.key)) return at(why.replace(/^Homebrew: /, 'homebrew: '));
  if (/^r(ace|f)/.test(s.key)) { const t = why === 'Race bonus feat' ? 'Bonus Feat' : why.replace(/ \(racial trait\)$/, ''); return at(`racial trait: ${t} (${raceNameOf()})`); }
  if (s.arch) return `${classAt(s.cls, s.clsLvl, s.lvl)} (${s.arch}): bonus feat${gestaltNote(s.cls)}`;
  if (s.cls) {
    const m = /^(.+?) (\d+):? (.+)$/.exec(why); // "Fighter 4: bonus feat", "Wizard 5 bonus feat (...)"
    if (m && lc(m[1]) === lc(s.cls)) return `${classAt(s.cls, m[2], s.lvl)}: ${m[3]}${gestaltNote(s.cls)}`;
    return `${classAt(s.cls, levelsIn(s.cls, s.lvl), s.lvl)}: ${why.replace(new RegExp('^' + s.cls.replace(/[^\w ]/g, '.') + ':?\\s*', 'i'), '')}${gestaltNote(s.cls)}`;
  }
  return at(why || 'feat');
}
/** The same for a chosen feat ({ lvl, slot }, chosenFeats in 30-calc.js). */
const featSource = f => featSlotSource(Object.assign({}, f.slot, { lvl: f.lvl }));

/** Feats as every exporter writes them: chosen feats by the level they came at, then mythic feats ({ n, lvl, src, mythic }). */
function exportFeats() {
  const out = chosenFeats().map(f => ({ n: f.n, lvl: f.lvl, src: featSource(f), mythic: false })).sort((a, b) => a.lvl - b.lvl), have = new Set(out.map(f => lc(f.n)));
  const t = mythicTier(); // 99-mythic.js
  if (t) for (const [k, n] of Object.entries(C.mythic.feats || {})) if (n && +k <= t && !have.has(lc(n))) { have.add(lc(n)); out.push({ n, lvl: C.level, src: mythicSource('Mythic feat', k, C.mythic.path), mythic: true }); }
  return out;
}
/** A feat's rules text with its Source line on top (mythic feats read the mythic feat list). */
const featExportText = (f, uses) => srcLine(f.src, (uses ? usesLine(uses) + '\n' : '') + (f.mythic ? r20Text((mythFeatRec(f.n) || {}).text) || r20FeatText(f.n) : r20FeatText(f.n))); // uses: 85-vtt-extras.js

/** Class feature from the class table: "Cavalier 3", "Druid 4 (Skinshaper)". */
function classFeatureSource(f) {
  if (f.cls === VMC) return `Level ${f.l}, variant multiclassing (${vmcClass()})`; // 66-variant-multiclass.js
  if (f.cls === SOUL_CLASS) return borrowedSource(); // 57-soul-orthodoxy.js
  if (f.cls === OBEY) return `${obeyClass() ? obeyClass().cls : obeyFeat()}: ${/^Obedience to/.test(f.n) ? 'daily obedience' : `divine boon ${f.n0} of your god`}`; // 66-obedience.js
  const at = charLevelOf(f.cls, f.n0) || f.l || f.n0;
  return `${classAt(f.cls, f.n0, at)}${f.arch ? ` (${f.arch})` : ''}${gestaltNote(f.cls)}`;
}
/** Class choice (order, domain, talent...): "Rogue 2: Rogue talent". */
const choiceSource = p => p.cls === VMC ? `Level ${p.k}, variant multiclassing (${vmcClass()}): ${p.label}`
  : `${p.k ? classAt(p.cls, p.k, charLevelOf(p.cls, p.k)) : r20ClassName(p.cls)}: ${p.label}${gestaltNote(p.cls)}`;
const archetypeSource = cls => `${r20ClassName(cls)} archetype${gestaltNote(cls)}`;
const raceTraitSource = kind => `${kind} (${raceNameOf()})`;
function traitSource(t) {
  const r = TRAIT.get(lc(t.n)) || {}, raw = S(r.cat || t.cat), cat = ((/\(([^)]+)\)/.exec(raw) || [, raw])[1]).replace(/\s*traits?$/i, '');
  return /drawback/i.test(cat) ? 'Drawback' : cat ? cat + ' trait' : 'Character trait';
}
const homebrewSource = r => r.e.type === 'power' ? POWER_SOURCE : `Homebrew, ${S((r.e.pack || {}).pack || (r.e.pack || {}).name || 'own').replace(/^([^:]+): /, '$1 ')} (${r.type})`;

/** Spell: "Cleric 2", plus domain or bloodline when the spell is one of those. */
function spellSource(K, name, lvl) {
  const cls = K.ci.cls, plain = n => lc(spellParts(n).base), base = plain(name);
  let why = '';
  if (isDaySpell(name)) why = ', Occult Focus spell of the day'; // 69-occult-focus.js
  else if (K.bonusKnown && plain(K.bonusKnown[lvl]) === base) why = `, ${lc(bonusSpellLabel(cls))} spell`;
  else if (((K.archKnown || {})[lvl] || []).some(n => plain(n) === base)) why = ', bonus spell';
  else for (const [d, sp] of slotSpells(K)) if (plain(sp[lvl]) === base) { why = `, ${d.n.replace(/ (Domain|Spirit)$/, '')} ${K.slotLabel === 'spirit magic' ? 'spirit' : 'domain'} spell`; break; }
  return `${r20ClassName(cls)} ${lvl}${why}${gestaltNote(cls)}`;
}
const mythicSource = (what, tier, path) => `Mythic tier ${tier || 1}: ${what.replace(/^(General )?mythic /i, '')}${path ? ` (${S(path)})` : ''}`;
// Plain text and Foundry HTML versions of the Source line, put at the top of each description.
const srcLine = (src, desc) => [src && `Source: ${src}`, S(desc).trim()].filter(Boolean).join('\n\n'); // '' where there is nothing to name
const srcHtml = src => `<p><b>Source:</b> ${esc(src)}</p>`;
const GEAR_HOW = { bought: 'Bought', crafted: 'Crafted', found: 'Found', custom: 'Bought' };
/** Gear: "Bought for 2,000 gp", "Crafted for 375 gp, custom item", "Found". The price itself has its own field on every sheet. */
function gearSource(g) {
  const r = findItem(g.item) || {}, paid = gearPaid(g);
  return `${GEAR_HOW[g.how] || 'Bought'}${paid ? ` for ${paid.toLocaleString('en-US')} gp` : ''}${g.made ? ', custom item' : ''}${r.hb ? ', homebrew' : ''}`;
}
