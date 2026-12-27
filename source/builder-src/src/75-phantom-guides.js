/* ---------- phantom guides: the row of GUIDE_KINDS (75-companion-guides.js) for phantoms ----------
   A build's creature is the emotional focus. Its picks: "1 | skill | Perception" (the skills beside the focus's two, in the order they are
   filled) and "1 | size | Small". Levels are the phantom's (one lower than a plague eater's). "arch: Haunted" = only with that archetype. Archetypes with
   something in place of the focus: its name (Emotionless, Shade, War, Flame spirit). */
/** The names of what the archetype has in place of an emotional focus; null: it has none, the focus is chosen. */
const phantomOwnFoci = () => { const a = petArchs('Spiritualist').find(x => x.focus || x.foci); return !a || phantomClass() !== 'Spiritualist' ? null : a.foci ? Object.keys(a.foci) : [GUIDE_KINDS.phantom.now()]; };
GUIDE_KINDS.phantom = {
  word: 'phantom',
  level: () => { const cls = phantomClass(); return cls && !petGone(cls) ? petLevel(cls, levelsIn(cls)) : 0; },
  now: () => { const cls = phantomClass(), F = cls && phantomFocus(cls); return F ? F.n : ''; },
  may: b => { const own = phantomOwnFoci(); return (own ? own.includes(b.on) : phantomMay(b.on) && !!optionNamed('phantom-focus', b.on)) && (b.arch || []).every(hasArch); },
  state: () => { const cls = phantomClass(); return { pet: petSet(cls), feats: byPosition((C.petFeats || {})[cls]), on: phantomOwnFoci() ? GUIDE_KINDS.phantom.now() : pickedFor(cls, 'phantom')[0] || '' }; },
  put(s) {
    const cls = phantomClass(); (C.pet = C.pet || {})[cls] = s.pet; (C.petFeats = C.petFeats || {})[cls] = s.feats;
    if (phantomOwnFoci()) { if (petArchs(cls).some(a => a.foci)) s.pet.focus = s.on === 'War' ? '' : s.on; return; }
    const own = (C.choices = C.choices || {})[cls] = C.choices[cls] || {}; own.phantom = Object.assign({}, own.phantom, { 1: s.on });
  },
  make(b, level, was) {
    const picks = f => (b.picks || []).filter(([l, k]) => l <= level && k === f).map(p => p[2]);
    return { on: b.on, feats: guideFeats(b, level).slice(0, petFeatSlots(phantomClass(), levelsIn(phantomClass()))),
      pet: { ...was.pet, size: picks('size')[0] || '', skills: picks('skill'), incs: Object.fromEntries(Object.entries(b.raises).filter(([l]) => +l <= level)) } };
  },
  picksText: b => { const of = f => (b.picks || []).filter(p => p[1] === f).map(p => esc(p[2])).join(', '); return ` <b>Skills:</b> ${of('skill')}${of('size') ? ` <b>Size:</b> ${of('size')}` : ''}.`; },
  calc: R => phantomCalc(R, phantomClass(), levelsIn(phantomClass())),
  rows: (c, foe) => [['Attacks', compAttackText(c)], [`Full attack against AC ${foe[0]}, with its powers`, phantomAverage(R, c, foe[0]).toFixed(1) + ' damage'], ['AC solid / as a ghost', [c.ecto, c.incorp].map(x => x ? x.total : '—').join(' / ')], ['Hit points', String(c.hp.total)],
    ['Fort / Ref / Will', ['fort', 'ref', 'will'].map(k => sgn(c.save[k].total)).join(' / ')], ['Save DC of its powers', String(c.dc)], ['Skills', petSkillText(c)]],
};
