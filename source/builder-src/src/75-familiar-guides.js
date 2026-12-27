/* ---------- ready builds and guides for familiars ----------
   The familiar's row of GUIDE_KINDS (75-companion-guides.js has the format and draws the box on the card). A build names the
   animal and its archetypes; "pick: level | field | value" lines set the rest, from the familiar level on:
     evo | name | (choice in brackets: "Skilled (Stealth)")    an evolution, while something gives points
     arch.X | value       the choice inside the archetype X
   Feats of a build are the familiar's own, for those that may have some (famFeatSources). */
GUIDE_KINDS.familiar = {
  word: 'familiar', level: R => R.familiar ? R.familiar.lv : 0, now: () => (familiarOf() || {}).kind || '',
  /** Only builds this character may have: its animal, its archetypes and, for improved ones, the level. */
  may(b) {
    const F = familiarOf(), rec = famRec(b.on); if (!F || !rec) return false; if (F.kind === rec.n && F.fixed) return true;
    const T = { ...F, kind: rec.n, rec }; return !F.fixed && !familiarProblem(T) && (b.arch || []).every(n => { const rule = FAM_ARCH_RULES[n]; return rule && !famArchBar(rule, T); });
  },
  state: () => { const F = familiarOf(); return { fam: C.fam || {}, path: F.path, kind: get(F.path) }; },
  put: v => { C.fam = v.fam; set(v.path, v.kind); },
  make(b, level, was) {
    const picks = (b.picks || []).filter(([l]) => l <= level), of = f => picks.filter(p => p[1] === f || p[1].startsWith(f + '.')), rec = famRec(b.on), bond = was.path === 'arcaneBond';
    const evo = of('evo').map(([, , v]) => ({ n: v.replace(/\s*\(.*\)$/, ''), c: featParam(v) || '' }));
    return { ...was, kind: (bond ? 'Familiar: ' : '') + rec.n, fam: { ...was.fam, ...(was.path === 'fam.kind' ? { kind: rec.n } : {}), arch: (b.arch || []).slice(), archPick: Object.fromEntries(of('arch').map(([, f, v]) => [f.slice(5), v])), ...(evo.length ? { evo } : {}), ...(b.feats.length && famFeatSources().length ? { feats: guideFeats(b, level).join(', ') } : {}) } };
  },
  calc: R => familiarCalc(R),
  rows: (c, foe) => { const f = c.form || c, p = f.power, hit = f.attacks.map(a => p && !a.ranged ? { ...a, dmg: a.dmg.replace(/^(\d+d\d+)((?:[+-]\d+)?)/, (_, d, v) => d + sgnPlain(+(v || 0) + p.dmg)), atk: a.atk + p.atk } : a);
    return [['Armor class / hit points', `${f.ac.total} / ${c.hp.total}`], ['Fort / Ref / Will', ['fort', 'ref', 'will'].map(k => sgn(c.save[k].total)).join(' / ')], [`Attacks${c.form ? ' (battle form)' : ''}`, compAttackText(f)], [`Full attack against AC ${foe[0]}`, `${Math.max(famAverage(f.attacks, foe[0]), famAverage(hit, foe[0])).toFixed(1)} damage`],
      ['Touch spells', `${sgn(c.touchAtk)} to touch`], ['Initiative', sgn(c.init.total)], ['Best skills', [...c.skills].sort((a, b) => b.total - a.total).slice(0, 4).map(s => `${esc(s.n)} ${sgn(s.total)}`).join(', ')]]; },
};
const sgnPlain = v => v ? (v > 0 ? '+' : '') + v : '';
/** Average damage of a familiar's full attack; "1d3-4" deals at least 1. */
const famAverage = (attacks, ac) => fullAttackAverage(attacks.map(a => ({ ...a, dmg: a.dmg.replace(/^(\d+d\d+)(?![+-]\d)/, '$1 +0').replace(/^(\d+d\d+)([+-])/, '$1 $2') })), ac);
