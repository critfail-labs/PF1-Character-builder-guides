/* ---------- Foundry export: companions as actors of their own ----------
   In Foundry a companion, familiar, eidolon or phantom is an actor with its own token, so foundryExport() saves one more
   file for each: foundryCreatureDocs(R) -> [{ name, doc }]. (The main character's file has their stat block as text as well;
   a wild shape form is only there, because it is the character.) The block's numbers (creatureBlocks, 85-vtt-extras.js) are
   the sheet's. Like the main file it carries inputs, not totals: ability scores, one racial class item with the Hit Dice,
   base attack bonus and base saves, natural attacks as attack items, and fvReconcile's changes for what is left. */
function foundryCreatureDocs(R) { return creatureBlocks(R).filter(b => !b.form).map(b => ({ name: b.name, doc: fvCreature(b) })); }
const creatureFileName = p => charFileName({ ...C, name: `${C.name || 'Character'} - ${p.name}` }).replace(/\.json$/, '') + ' (Foundry).json';
function fvCreature(b) {
  const c = b.calc, ab = a => c.abil[a].total, si = Math.max(0, FV_SIZE_ORDER.indexOf(FV_SIZE[c.size] || 'med')), items = [], total = v => v.total ?? v;
  const item = (type, name, system) => { const it = { _id: fvId(), name, type, img: FV_IMG[type], system, effects: [], flags: {}, sort: items.length * 100 }; items.push(it); return it; };
  const abilMod = a => ab(a) == null ? 0 : mod(ab(a)), base = (k, a) => { const p = c.save[k].parts[0]; return p && /base save/i.test(p.src) ? p.v : c.save[k].total - abilMod(a); };
  const race = item('class', b.kind, { description: { value: fvHtml(srcLine(b.src, '')) }, subType: 'racial', tag: fvTag(b.kind), level: c.hd, hd: c.die || 8, hp: total(c.hp.total ?? c.hp.faq) - abilMod('Con') * c.hd, bab: 'custom', babFormula: String(c.bab), skillsPerLevel: 0,
    savingThrows: Object.fromEntries([['fort', 'Con'], ['ref', 'Dex'], ['will', 'Wis']].map(([k, a]) => [k, { value: 'custom', custom: String(base(k, a)) }])), fc: { hp: { value: 0 }, skill: { value: 0 }, alt: { value: 0, notes: '' } }, classSkills: {}, changes: [], links: { classAssociations: [] } });
  const own = item('feat', b.title, { description: { value: fvHtml(srcLine(b.src, b.text)) }, subType: 'misc', abilityType: 'na', changes: [], tags: [] });
  const natural = c.ac.parts.filter(p => p.type === 'natural' && p.on !== false).reduce((t, p) => t + p.v, 0); if (natural) own.system.changes.push(fvChange('nac', 'base', natural, 'Natural armor'));
  for (const x of b.attacks) { const a = attackNumbers(x.dmg, x.crit || (/19.20/.test(x.note) ? '19-20/x2' : '')), n = +((/^(\d+) /.exec(x.n) || [, 1])[1]);
    const action = { _id: fvId(), name: 'Attack', actionType: 'mwak', activation: { type: 'attack', cost: 1 }, range: { units: 'melee', value: '' }, ability: { attack: 'str', damage: '', damageMult: 1, critRange: a.critRange, critMult: a.critMult },
      attackBonus: S(x.its[0] - c.bab - abilMod('Str') - FV_SIZE_MOD[si]), damage: { parts: [{ formula: (a.dice || '0') + (a.plus ? ` ${a.plus > 0 ? '+' : '-'} ${Math.abs(a.plus)}` : ''), types: [] }], critParts: [], nonCritParts: [] },
      extraAttacks: n > 1 || x.its.length > 1 ? { type: 'custom', manual: Array.from({ length: Math.max(n, x.its.length) - 1 }, (_, i) => ({ _id: fvId(), name: `Attack ${i + 2}`, formula: String((x.its[i + 1] ?? x.its[0]) - x.its[0]) })) } : { type: '', manual: [] }, held: '1h', naturalAttack: { primary: !/secondary/.test(x.note) }, notes: { effect: x.note ? [x.note] : [], footer: [] } };
    item('attack', cap(x.n), { description: { value: `<p>Builder: ${esc(sgn(x.its[0]))} to hit, ${esc(x.dmg)}${x.note ? ' (' + esc(x.note) + ')' : ''}.</p>` }, subType: x.weapon ? 'weapon' : 'natural', enh: null, masterwork: false, actions: [action], baseTypes: [], changes: [], showInQuickbar: true }); }
  const skills = Object.fromEntries(Object.entries(FV_SKILL_DEF).map(([k, [a, rt, acp]]) => [k, { ability: a, rt: !!rt, acp: !!acp, rank: 0 }])), want = {};
  for (const s of c.skills instanceof Array ? c.skills : []) { const k = fvSkillKey(s.n); if (!k || k.sub || !skills[k.key]) continue; const r = s.parts.find(p => /rank/i.test(p.src)); if (r) skills[k.key].rank = Math.max(0, r.v); want[fvSkillPath(k.key, k.sub)] = s.total; }
  const speeds = Object.fromEntries([...S(c.speed).matchAll(/(climb|swim|burrow|fly)?\s*(\d+) ?(?:ft|feet)\.?(?:[^,]*?\((\w+)\))?/gi)].map(m => [lc(m[1] || 'land'), { base: +m[2], ...(m[1] && lc(m[1]) === 'fly' ? { maneuverability: lc(m[3] || 'average') } : {}) }]));
  const system = { abilities: Object.fromEntries(ABIL.map(a => [FV_ABIL[a], { value: ab(a), damage: 0, drain: 0, userPenalty: 0 }])),
    attributes: { hpAbility: 'con', cmbAbility: 'str', naturalAC: 0, ac: { normal: { ability: 'dex' }, touch: { ability: 'dex' }, flatFooted: {} }, cmd: { strAbility: 'str', dexAbility: 'dex' }, sr: { formula: '' }, attack: { meleeAbility: 'str', rangedAbility: 'dex' },
      savingThrows: { fort: { base: 0, ability: 'con' }, ref: { base: 0, ability: 'dex' }, will: { base: 0, ability: 'wis' } }, hp: { temp: 0, nonlethal: 0, offset: 0 }, init: { value: 0, ability: 'dex' },
      speed: Object.assign({ land: { base: 0 }, climb: { base: 0 }, swim: { base: 0 }, burrow: { base: 0 }, fly: { base: 0, maneuverability: 'average' } }, speeds) },
    details: { alignment: FV_ALIGN[C.alignment] || 'tn', cr: { base: 0 }, biography: { value: fvHtml(b.text) }, notes: { value: '' } }, skills, traits: { size: FV_SIZE[c.size] || 'med', senses: { dv: { value: /darkvision/i.test(b.text) ? 60 : 0 }, ll: { enabled: /low-light/i.test(b.text), multiplier: { dim: 2, bright: 2 } }, sc: { value: /\bscent\b/i.test(b.text) ? 30 : 0 }, custom: '' } } };
  const name = `${b.name} (${C.name || 'Character'})`, doc = { name, type: 'npc', img: 'icons/svg/pawprint.svg', system, items, effects: [], folder: null, flags: { pf1builder: { exported: new Date().toISOString(), companion: true } },
    prototypeToken: { name: b.name, actorLink: true, disposition: 1 }, _stats: { systemId: 'pf1', systemVersion: FV_VERSION.system, coreVersion: FV_VERSION.core } };
  const adj = item('feat', 'Builder adjustments', { description: { value: '' }, subType: 'misc', abilityType: 'na', changes: [], tags: ['builder'], classSkills: {} });
  fvReconcile(doc, { abil: Object.fromEntries(ABIL.filter(a => ab(a) != null).map(a => [FV_ABIL[a], ab(a)])), skill: want, bab: c.bab, fort: c.save.fort.total, ref: c.save.ref.total, will: c.save.will.total, ac: c.ac.total, touch: c.touch ?? c.ac.touch, ff: c.ff ?? c.ac.ff,
    cmb: c.cmb, cmd: c.cmd, init: c.init.total, speed: (speeds.land || { base: 0 }).base, hp: total(c.hp.total ?? c.hp.faq) }, adj);
  if (!adj.system.changes.length) items.splice(items.indexOf(adj), 1);
  return doc;
}
