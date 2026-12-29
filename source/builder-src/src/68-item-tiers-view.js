/* ---------- tiers of an item: the drop-down, what a tier does, the panel ----------
   The tiers themselves are in 00-item-tiers.js. tierNote(text, name, label) finds what the item's own text says about one tier: its
   paragraph ("Djinni: ..."), its row in a table (Bag of Holding), the "+1 to +5" it stands for, or the sentences that name it.
   TIER_NOTES: items whose text leaves it out or says it for all tiers at once. [name, (the label's key, the text) => note]. */
const LEVEL_OF = { lesser: '3rd', normal: '6th', standard: '6th', greater: '9th' };
const upToLevel = what => k => LEVEL_OF[k] && `${what} of up to ${LEVEL_OF[k]} level.`;
const ofLevel = f => k => /^\d(st|nd|rd|th)$/.test(k) && f(k);
const TYPE_LEVEL = { i: '1st', ii: '2nd', iii: '3rd', iv: '4th' };
const BAG = { i: '250 lbs. or 30 cubic feet; weighs 15 lbs', ii: '500 lbs. or 70 cubic feet; weighs 25 lbs', iii: '1,000 lbs. or 150 cubic feet; weighs 35 lbs', iv: '1,500 lbs. or 250 cubic feet; weighs 60 lbs' };
/** The animals one bag of tricks makes: the table has two columns for each bag. */
function bagAnimals(text, k) {
  const rows = String(text).split('\n').filter(l => l[0] === '|').map(l => l.split('|').slice(1, -1).map(c => c.trim())), i = rows.length ? rows[0].findIndex(c => lc(c) === k + ' bag') : -1;
  return i < 0 ? '' : rows.slice(2).filter(r => /^\d/.test(r[i])).map(r => `${r[i + 1].replace(/ \(.*$/, '')} (${r[i]})`).join(', ') + '.';
}
const TIER_NOTES = [
  [/^rod of metamagic/i, upToLevel('Works on spells')],
  [/^(rod of (giant summoning|the thriceborn)|caster's tattoo|book of extended summoning|fetish of the frog queen|root of the world tree)$/i, upToLevel('Works on spells')],
  [/^pearl of power$/i, k => k === 'two spells' ? 'Once per day, recalls two spells you prepared and cast that day, each of a different level, 6th or lower.' : ofLevel(l => `Once per day, recalls one ${l}-level spell you prepared and cast that day.`)(k)],
  [/^boro bead$/i, ofLevel(l => `Once per day, recharges one ${l}-level extract you mixed and drank that day.`)],
  [/^runestone of power$/i, ofLevel(l => `Once per day, a spontaneous caster casts one ${l}-level spell without using a spell slot.`)],
  [/^kitsune star gem$/i, ofLevel(l => `Once per day, a kitsune recovers a spent use of a spell-like ability of ${l} level.`)],
  [/^(page of spell knowledge|shard of psychic power)$/i, ofLevel(l => `Holds the knowledge of one ${l}-level spell.`)],
  [/^guiding vellum$/i, ofLevel(l => `Each day it names one ${l}-level divine spell that should prove useful.`)],
  [/^preserving flask$/i, ofLevel(l => `Keeps one ${l}-level extract.`)],
  [/^spell lattice$/i, ofLevel(l => `Holds one ${l}-level spell.`)],
  [/^volatile vaporizer$/i, ofLevel(l => `Works on potions of ${l}-level spells.`)],
  [/^ring of (wizardry|mysticism)$/i, k => TYPE_LEVEL[k] && `Doubles your ${TYPE_LEVEL[k]}-level spells per day. Bonus spells are not doubled.`],
  [/^ring of spell knowledge$/i, k => TYPE_LEVEL[k] && `Holds one spell${k === 'i' ? ' of 1st level' : ` of up to ${TYPE_LEVEL[k]} level`}.`],
  [/^bag of (concealment|holding)$/i, k => BAG[k] && `Holds ${BAG[k]}.`],
  [/^(kineticist's|esoteric) diadem$/i, k => ({ lesser: 1, normal: 2, greater: 3 })[k] && `Blasts of the gem's element deal ${({ lesser: 1, normal: 2, greater: 3 })[k]}d6 more damage (d8s for a physical blast).`],
  [/^metamagic gem$/i, k => { const f = { enlarging: 'Enlarge', extending: 'Extend', silent: 'Silent', still: 'Still', empowering: 'Empower', maximizing: 'Maximize', widening: 'Widen', quickening: 'Quicken' }[k.split(' ')[0]]; return f && `Applies ${f} Spell to one spell, then it is used up.`; }],
  [/^crystal ball$/i, k => ({ normal: 'Scrying (Will DC 16 negates).', 'see invisibility': 'Scrying, with see invisibility on what you view.', 'detect thoughts': 'Scrying, with detect thoughts on the target (Will DC 13 negates).', telepathy: 'Scrying, with silent messages both ways and one suggestion a day (Will DC 14 negates).', 'true seeing': 'Scrying, with true seeing on what you view.' })[k]],
  [/^glorious tabard$/i, k => k === 'lesser' ? 'Once per day, +2 sacred bonus to AC and saves for 10 minutes against evil outsiders and creatures with an evil aura.' : 'Twice per day, the lesser tabard\'s bonus; longswords within 20 feet shed light and ignore the damage reduction of evil creatures for 3 rounds; as a divine focus it replaces costly material components.'],
  [/^ironbound ring$/i, k => k === 'master' ? 'Gives instructions of up to 50 words to the minion\'s rings you hold.' : 'Recalls its instructions at will; +3 resistance bonus on Will saves against effects that would make you act against them.'],
  [/^dungeon ring$/i, k => k === "jailer's" ? 'Puts prisoner\'s rings on others, takes them off, and senses their wearers as with constant status.' : 'Can\'t be taken off without a remove curse, limited wish, miracle or wish.'],
  [/^gloves of unexpected violence$/i, k => k === 'expert' ? 'You have Catch Off-Guard and Improvised Weapon Mastery.' : 'You have the Catch Off-Guard feat.'],
  [/^goblin fire drum$/i, k => k === 'greater' ? 'Fires within 30 feet deal 2 more points of fire damage; pyrotechnics once per day.' : 'Fires within 30 feet deal 1 more point of fire damage.'],
  [/^banner of tactical command$/i, k => k === 'normal' && 'Affects armies of any size.'],
  [/^healer's satchel$/i, k => k === 'normal' && 'A healer\'s kit that renews its 10 uses every day.'],
  [/^slaying arrow$/i, k => k === 'normal' && 'Fortitude DC 20 or 50 points of damage to its kind of creature.'],
  [/^hushing arrow$/i, k => k === 'normal' && 'Will DC 13 or the target is affected by silence for 5 rounds.'],
  [/^burrowing bullet$/i, k => k === 'lesser' && 'Staggers for 1d3 rounds; Heal DC 15 removes it.'],
  [/^talon sword$/i, k => k === 'normal' ? 'Alchemical silver +2 defending bastard sword.' : 'As the normal one, and casts dimensional anchor on the target as a free action when it hits.'],
  [/^machete of clearing$/i, k => k === 'normal' ? '+1 short sword that casts defoliate once per day.' : 'As the normal one, with animal bane or plant bane.'],
  [/^leng flail$/i, k => k === 'greater' ? '+2 throwing heavy flail; spider climb at will; a critical hit confuses the target for 1d4 rounds (Will DC 19 negates).' : '+1 heavy flail; spider climb at will.'],
  [/^(cape of free will|cloak of quick reflexes|pauldrons of unflinching fortitude)$/i, k => { const m = /^\+(\d)\/\+(\d) (\w+)$/.exec(k); return m && `+${m[1]} resistance bonus on all saves, +${m[2]} on ${cap(m[3])} saves.`; }],
  [/^swordlord's cloak$/i, k => `${k.replace(' bonus', '')} resistance bonus on all saves, and the same insight bonus to AC while you use defensive parry.`],
  [/^ring of resistance$/i, k => `${k} resistance bonus on all saves.`],
  [/^caparison of resistance$/i, k => `${k.replace(' bonus', '')} resistance bonus on all saves, for the mount and one rider.`],
  [/^protean cloak$/i, k => `${k.replace(' bonus', '')} resistance bonus on one type of save, usually Will. You can change the type once per day.`],
  [/^ring of the godless$/i, k => `${k} luck bonus on saves against divine spells; ${k} to spell resistance against divine spells; divine arcane sight ${k.slice(1)} times a day.`],
  [/^horseshoes of crushing blows$/i, k => `${k} enhancement bonus on attack and damage rolls with hooves.`],
  [/^amulet of bullet protection$/i, k => `${k} luck bonus to AC against firearm attacks that target touch AC.`],
  [/^giant-hide armor$/i, k => `+3 hide armor; once per day, take the size and shape of ${k === 'ogre' ? 'an' : 'a'} ${k} (giant form ${/cloud|storm/.test(k) ? 'II' : 'I'}) for up to 15 minutes.`],
  [/^lycanthrope skin/i, k => `Speak with animals and, for a skinwalker of that kind, take the shape: ${k}.`],
  [/^lantern of the four elements$/i, k => k === 'standard' && 'Light, endure elements, and +2 on Spellcraft and Knowledge (planes) checks about the elements.'],
  [/^nursing necklace$/i, k => k === 'scarab' && 'The published book leaves out what the scarab does.'],
  [/^strand of prayer beads$/i, k => k === 'lesser' && 'A bead of blessing and a bead of healing.'],
  [/^bag of tricks$/i, (k, text) => bagAnimals(text, k)],
  [/^spell winder/i, ofLevel(l => `Delays spells of up to ${l} level, ${parseInt(l, 10)} spell levels a day in total.`)],
  [/^riffle scroll$/i, k => k === 'cantrip' ? 'Holds one cantrip or orison.' : ofLevel(l => `Holds one ${l}-level spell.`)(k)],
  [/^circlet of spell-eating$/i, k => ({ i: 'Holds one 1st-level spell.', ii: 'Holds one spell of up to 2nd level.', iii: 'Holds one spell of up to 3rd level.', iv: 'Holds one spell of up to 4th level.' })[k]],
  [/^ring of delayed doom$/i, k => /^\d/.test(k) && `Has ${k} left: each delays one harmful effect by a minute, then it is used up.`],
  [/^bridle of tricks$/i, k => /^\d/.test(k) && `The animal knows ${k} more while it wears the bridle.`],
  [/^(luck blade|pale maiden)$/i, k => /^\d/.test(k) && (k[0] === '0' ? 'No wishes left in it.' : `Holds ${k}.`)],
  [/^death's head talisman$/i, k => /^\d/.test(k) && `Commands ${k.replace('hd', 'Hit Dice')} of undead made with it.`],
  [/^infernal cord$/i, k => k === 'normal' && '+2 enhancement bonus to Constitution; fast healing 1 for 1 minute when an enemy scores a critical hit on you.'],
  [/^caltrop bead$/i, k => `Bursts into ${k} caltrops.`],
  [/^quickmetal bracers$/i, k => `The covered weapons count as ${k} for 10 rounds.`],
  [/^golem manuals$/i, k => `For making ${/^[aeiou]/.test(k) ? 'an' : 'a'} ${k} golem.`],
  [/^leshy mulch manual$/i, k => `For making a ${k}.`],
];
const RX = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const TIER_WORD = /^(lesser|minor|major|greater|superior|expert|specialized|minion|master|[a-z]+er's)$/;
/** What the item's text says about one tier, or ''. */
function tierNote(text, name, label) {
  const k = tierKey(label), row = TIER_NOTES.find(([re]) => re.test(name)), own = row && row[1](k, text); if (own) return own;
  const t = armsProse(text).replace(/\*/g, '').replace(/’/g, "'"), lines = t.replace(/\n(?=[a-z\d(])/g, ' ').replace(/ (?=Spiked Pit: |Tracking A )/g, '\n').split('\n').map(l => l.trim()).filter(Boolean), l = RX(k.replace('trickelion', 'triskelion').replace(/s$/, '')) + 's?', any = `(?:type )?${l}(?: pit| talismans?)?`;
  const stem = RX(lc(name).replace(/^the /, '').replace(/s$/, '')) + 's?';
  // its own paragraph: "Battle: ...", "Boulder Bullet, Greater (CL 14th): ...", "Greater Infernal Cord: ..."
  const head = new RegExp(`^(?:(?:${any}|${stem},? \\(?${any}\\)?|${any} ${stem}|talisman of ${l}|terra-cotta ${l})(?: \\([^()]*\\))?)(?:: | —| (?=A conquering))`, 'i'), para = lines.find(x => head.test(x));
  if (para) return para.replace(head, '').replace(/[.;]*\s*(?:(?:Faint|Moderate|Strong|Overwhelming) [a-z][\w ,()]*)?; CL \d.*$/, '.').trim();
  const inline = new RegExp(`(?:^|[.] )${l} \\([\\d,]+ gp\\): (.+?)(?= [A-Z][a-z]+ \\([\\d,]+ gp\\): |$)`, 'i').exec(t.replace(/\n/g, ' ')); if (inline) return inline[1];
  // its row in a table
  const cells = x => x.split('|').slice(1, -1).map(c => c.trim()), at = lines.findIndex(x => x[0] === '|' && tierKey(cells(x)[0]) === k);
  if (at > 0) { let top = at; while (top > 0 && lines[top - 1][0] === '|') top--; const h = cells(lines[top]), out = cells(lines[at]).map((c, i) => i && c && c !== '—' && !/price|cost/i.test(h[i] || '') ? `${h[i]}: ${c}` : '').filter(Boolean); if (out.length) return out.join(' · '); }
  const flat = t.replace(/\s*\n\s*/g, ' ');
  // "a bonus of +1 to +5", "+2, +4, or +6"
  const plus = /^\+\d$/.test(k) && /[^.]*?(?:from )?(?:\+\d to \+\d|\+\d,(?: \+\d,)* or \+\d)[^.]*\./.exec(flat); if (plus) return plus[0].trim().replace(/(?:from )?(?:\+\d to \+\d|\+\d,(?: \+\d,)* or \+\d)/g, label);
  // the sentences that name it: "A greater slaying arrow ..."; the usual one goes by the item's plain name
  const usual = /^(normal|standard)$/.test(k); if (!usual && !TIER_WORD.test(k)) return '';
  const said = flat.split(/(?<=[.!])\s+(?=[A-Z])/), word = new RegExp(`(?<!no )\\b${l}\\b(?! control)`, 'i'), others = /\b(lesser|greater|minor|major|superior|expert|specialized)\b/i, hits = usual ? [] : said.filter(s => word.test(s));
  const plain = usual && said.filter(s => new RegExp(`^an? ${stem}\\b`, 'i').test(s) && !others.test(s)); return (hits.length ? hits : plain || []).join(' ');
}
const sharedText = (rec, list) => list.every(t => tierBase(findItem(t.n) || {}) === tierBase(rec)); // one entry, or an entry for each tier with a text of its own
const noteOf = (rec, t) => { const b0 = tierBase(rec), b = b0.n === 'Talisman (Greater)' ? ITEM.get('talisman (lesser)') : b0; return tierNote(b.text, b.n, t.label); };
/** The tier a gear row has: by its name; an older row without one ("Rod of Metamagic, Extend", 11,000 gp) by its price. */
function tierNow(g, rec, list) {
  const named = list.find(t => lc(t.n) === lc(rec.n)); if (named) return named;
  const same = list.filter(t => Math.abs(t.gp * gearQty(g) - +g.market) < 0.005); return same.length === 1 ? same[0] : null;
}
const rowTiers = g => { if (g.made || namedSigil(g.item)) return null; const rec = itemRecord(g.item); return rec && !(rec.gp == null && (gearOptions(rec.n) || []).some(o => o.gp != null)) && tiersOf(rec); };
/** The drop-down on a gear row, and what the chosen tier does. */
function gearTierSelect(g, i) {
  const list = rowTiers(g); if (!list) return ''; const rec = itemRecord(g.item), now = tierNow(g, rec, list);
  const pick = `<div class="small${now ? '' : ' warn'}">Tier <select data-gtier="${i}" aria-label="Tier of ${esc(g.item)}">${now ? '' : '<option value="">choose</option>'}${list.map(t => `<option value="${esc(t.n)}"${t === now ? ' selected' : ''}>${esc(cap(t.label))} · ${gp(priceOf(findItem(t.n) || t))}</option>`).join('')}</select></div>`;
  return pick + (now && sharedText(rec, list) ? `<div class="small">${lateBrief(tierBase(rec), 220, () => noteOf(rec, now), '')}</div>` : '');
}
/** Another tier for a gear row: the name, the price and what the builder applies follow. The amount ("×2"), a remark in the name ("(Str, Con)") and effects typed in by hand stay. */
function setGearTier(i, n) {
  const g = C.gear[i], rec = itemRecord(g.item), to = findItem(n); if (!to) return;
  const was = g.item, own = gearFxUntouched(was, g.effects), pick = gearOptionNow(g), tail = lc(was).startsWith(lc(rec.n)) ? was.slice(rec.n.length) : (/\s*×\s*\d+\s*$/.exec(was) || [''])[0];
  g.item = n + tail; g.market = Math.round(priceOf(to) * gearQty(g) * 100) / 100;
  if (own) { const same = pick && (gearOptions(g.item) || []).find(o => o.n === pick.n); g.effects = same ? same.fx : gearEffectGuess(g.item, g.note); }
  const open = document.querySelector('#rule.on [data-tiers-of]'); if (open && open.dataset.tiersOf === tierId(rec)) showRule(itemHtml(g.item)); // the panel shows the new one
}
const tierId = rec => (tiersOf(rec) || [{ n: rec.n }])[0].n;
/** In the panel, above the text: this tier, its price and what it does, and the other ones. */
function tierBox(rec) {
  const list = tiersOf(rec); if (!list) return ''; const now = list.find(t => t.n === rec.n), shared = sharedText(rec, list), note = now && shared && noteOf(rec, now);
  return `<div data-tiers-of="${esc(tierId(rec))}">${now ? `<p><b>${esc(cap(now.label))}: ${gp(priceOf(rec))}.</b>${note ? ' ' + esc(note) : ''}</p>` : ''}<p class="small">${now ? 'Tiers' : 'Sold in tiers'}: ${list.map(t => t === now ? `<b>${esc(cap(t.label))}</b>` : `<a class="rl" data-item="${esc(t.n)}">${esc(cap(t.label))}</a> ${gp(t.gp)}`).join(' · ')}</p>${now && shared ? '<p class="hint">The text below covers every tier.</p>' : ''}</div>`;
}
