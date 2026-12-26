/* ---------- companion attacks (Companion tab) ----------
   Reads the Attack line of an animal's rule text and works out each attack:
     "bite (1d6) or tail slap (1d8, reach 10 ft.)", "bite (1d4), 2 hooves* (1d6)", "gore (1d4) or thorn* (ranged attack,
     60-foot range, 1d8 piercing damage)", "bite (1d6), tail barbs (secondary natural attack; 1d4 plus poison)".
   Primary or secondary (Bestiary, Natural Attacks): what the animal's own text says (in the brackets or in the note its
   asterisk points to), else the kind of attack below. An animal with one kind of attack only uses it as a primary attack. */
const PRIMARY_NATURAL = /^(bite|claw|gore|slam|sting|talon)s?$/;
const attackKind = n => lc(n).replace(/^\d+ /, '').replace(/^hooves$/, 'hoof').replace(/s$/, '').trim(); // "2 claws" -> "claw"
/** The attacks of one Attack line: [{ n, kind, count, dice, note, ranged, starred, says }]. says: 'primary' | 'secondary' | ''. */
function attackList(line) {
  const out = [];
  for (const m of String(line || '').matchAll(/(\d+ )?([a-z][a-z -]*?) ?(\*?) ?\(([^)]*)\)/gi)) {
    const name = m[2].replace(/^(?:and|or) /i, '').trim(), says = (/\b(primary|secondary) natural attack/.exec(m[4]) || ['', ''])[1];
    const bits = m[4].replace(/\b(primary|secondary) natural attack;? ?/, '').split(/,\s*/), at = bits.findIndex(b => /\d+d\d+/.test(b)), ranged = /\branged\b/.test(m[4]), die = at < 0 || ranged ? null : /^(\d+d\d+) ((?:plus|and) .+)$/.exec(bits[at].trim()); // "1d8 plus trip": the bonus goes behind the dice
    out.push({ n: (m[1] || '') + name, kind: attackKind(name), count: m[1] ? +m[1] : 1, dice: die ? die[1] : at < 0 || (ranged && !/^\d/.test(bits[at])) ? '' : bits[at].trim(), note: [die && die[2], ...bits.filter((_, i) => i !== at)].filter(Boolean).join(', '), ranged, starred: !!m[3], says });
  }
  return out;
}
/** An animal's attacks: the starting line, with those its advancement lists in their place (or added). */
function animalAttacks(P, advd) {
  const start = attackList(P.start.attack), adv = advd && P.adv ? attackList(P.adv.attack) : [];
  const list = [...adv, ...start.filter(a => !adv.some(b => b.kind === a.kind))];
  const star = (/\*\s*((?:This|The)\b[^*\n]*)/.exec(P.text) || ['', ''])[1], says = (/\b(primary|secondary)\b/.exec(star) || ['', ''])[1];
  const kinds = new Set(list.filter(a => !a.ranged).map(a => a.kind));
  for (const a of list) {
    const said = a.says || (a.starred || new RegExp(`\\b${a.kind === 'hoof' ? 'hooves' : a.kind}`).test(star) ? says : '');
    a.secondary = !a.ranged && (said ? said === 'secondary' : kinds.size > 1 && !PRIMARY_NATURAL.test(a.kind));
    a.noStr = a.ranged || (a.starred && /no bonus from .*Strength/.test(star));
  }
  return list;
}
/** What the gear marked for the companion, eidolon, phantom or familiar gives it; its attacks are natural ones, so an amulet of mighty fists counts on all of them. In a pack the first animal wears it. */
const companionGearFx = () => PACK_AT > 0 ? [] : C.gear.filter(g => !g.off && g.forComp).flatMap(g => { const v = (/amulet of mighty fists \+(\d)/i.exec(g.item || '') || [])[1];
  return parseEffects([g.effects, v && !/\battack\b/.test(g.effects || '') && `attack enhancement +${v}; damage enhancement +${v}`].filter(Boolean).join('; '), 'Gear: ' + g.item); });
/** Attack bonus and damage of every attack. c: { P, advd, eff, bab, M, size (the size modifier), feats, atkFx, dmgFx, X }.
    Secondary: −5 (−2 with Multiattack, which the companion table gives from 9th to animals with three or more attacks)
    and half Strength; the only natural attack an animal has adds 1½ times Strength. */
function companionAttacks({ P, advd, eff, bab, M, size, feats, atkFx, dmgFx, X, grown = 0 }) {
  const list = animalAttacks(P, advd), melee = list.filter(a => !a.ranged).reduce((t, a) => t + a.count, 0);
  const has = n => feats.some(f => lc(f) === n);
  const multi = has('multiattack') || (melee >= 3 && !X.replaced.multiattack && D.companion_table.some(r => r[0] <= eff && /multiattack/i.test(r[11])));
  // "Weapon Focus (bite)": that attack; with no attack named, the first one
  const forAttack = (feat, a) => feats.some(f => lc(f.replace(/\s*\(.*\)$/, '')) === feat && (featParam(f) ? attackKind(featParam(f)) === a.kind : a === list[0]));
  return list.map(a => {
    const abil = a.ranged || (has('weapon finesse') && M.Dex > M.Str) ? M.Dex : M.Str;
    const str = a.noStr ? Math.min(0, a.ranged ? 0 : M.Str) : M.Str > 0 ? Math.floor(M.Str * (melee === 1 ? 1.5 : a.secondary ? 0.5 : 1)) : M.Str;
    const up = grown + forAttack('improved natural attack', a), dice = a.dice.replace(/\d+d\d+/, d => { for (let i = 0; i < up; i++) d = DIE_UP[d] || d; return d; });
    return { n: a.n, kind: a.kind, secondary: a.secondary, ranged: a.ranged, note: a.note, atk: bab + abil + size + atkFx + (forAttack('weapon focus', a) ? 1 : 0) - (a.secondary ? multi ? 2 : 5 : 0), dmg: dice ? `${dice} ${sgn(str + dmgFx)}` : '' };
  });
}
const compAttackText = c => c.attacks.map(a => { const inside = [a.dmg, a.note, a.secondary && 'secondary'].filter(Boolean).join(', '); return `${esc(a.n)} ${sgn(a.atk)}${inside ? ` (${esc(inside)})` : ''}`; }).join(', ');
/** Whether an animal of this size carries the character: a mount is at least one size larger (Undersized Mount: the same size). */
const SIZE_ORDER = ['Fine', 'Diminutive', 'Tiny', 'Small', 'Medium', 'Large', 'Huge', 'Gargantuan', 'Colossal'];
const mountFits = size => SIZE_ORDER.indexOf(size) - SIZE_ORDER.indexOf(sizeNameNow() || 'Medium') >= (hasFeat('Undersized Mount') ? 0 : 1);
/** An animal's size at an effective druid level. */
const animalSize = (rec, eff) => { const P = parseComp(rec); return (P.adv && eff >= P.advLevel && P.adv.size) || P.start.size || 'Medium'; };
