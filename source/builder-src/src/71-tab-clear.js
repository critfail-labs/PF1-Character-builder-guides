/* ---------- "Clear this tab": put one tab's choices back to a blank character's, keeping everything else ----------
   For a wrong start on one part (picked Bard, meant Gunslinger, already changed other tabs) without New character.
   TAB_CLEAR lists, per tab, the character fields that tab edits and a plain list of what goes; fields are reset
   to blankFor(main class) values. Campaign settings (Gambit, EitR, point-buy budget), the wealth budget and the
   misc bonuses list (shared by the Skills and Gear tabs) are kept. Undo in the header brings the tab back
   (confirmReplace). Tabs without an entry (Start) show no button. */
const TAB_CLEAR = {
  race: { what: 'race, racial traits and alternate traits', keys: ['race'] },
  abil: { what: 'ability scores, level-up increases and inherent bonuses (the point-buy budget stays)', keys: ['pointBuy', 'increases', 'inherent'] },
  class: { what: 'class levels (all back to your main class), archetypes, class choices, favored class bonuses and HP rolls',
    keys: ['classLevels', 'archetypes', 'fcbOther', 'hpRolls', 'favored', 'favored2', 'choices', 'talents', 'finesse', 'edge', 'school', 'opp', 'wt', 'adv', 'mt', 'unarmedEnh', 'style', 'fe', 'feInc', 'ftr', 'ftrInc', 'hbond', 'bond', 'domain', 'domains', 'channel', 'deity', 'blessings', 'focusWeapon', 'bloodline', 'wildblooded', 'blSkill', 'evo', 'petFeats', 'pet', 'fam', 'arcaneBond'],
    after: c => { c.fcb = {}; for (let l = 1; l <= c.level; l++) c.fcb[l] = 'hp'; if (c.cls2) c.classLevels2 = Array(20).fill(c.cls2); } },
  skills: { what: 'skill ranks, added skills, skill ability changes, versatile performance, headband skills and languages', keys: ['skills', 'bgRanks', 'skillList', 'vp', 'headband', 'skillAbil', 'languages'] },
  feats: { what: 'feats, bonus feat slots (bought ones too), feat descriptions and effects', keys: ['feats', 'bonusFeats', 'featFx', 'featDesc'] },
  traits: { what: 'traits and drawbacks', keys: ['traits'] },
  spells: { what: 'chosen, prepared and extra known spells', keys: ['spells', 'prepared', 'extraKnown', 'spells2', 'prepared2', 'extraKnown2', 'spells3', 'prepared3', 'extraKnown3', 'daySpell', 'ownSlots'] },
  gear: { what: 'gear and attacks (the wealth budget and misc bonuses stay)', keys: ['gear', 'attacks', 'toolSlots'] },
  rulings: { what: 'recorded rulings', keys: ['rulings'] },
  bond: { what: 'companion', keys: ['comp'] },
  story: { what: 'backstory, picture and token', keys: ['backstory', 'art', 'artW', 'artH', 'token'] },
};
const tabName = t => (TABS_NOW().find(x => x[0] === t) || [t, t])[1];
const clearTabBtn = t => TAB_CLEAR[t] ? `<button class="btn quiet" data-act="clearTab" data-t="${t}" title="Clears ${esc(TAB_CLEAR[t].what)}. "Undo replace" in the top bar brings it back.">Clear this tab</button>` : '';
function clearTab(t) {
  const spec = TAB_CLEAR[t]; if (!spec) return false;
  confirmReplace(); const b = blankFor(C.cls);
  for (const k of spec.keys) C[k] = JSON.parse(JSON.stringify(b[k] === undefined ? null : b[k]));
  if (spec.after) spec.after(C, b);
  if (t === 'feats') FB.slot = null;
  return true;
}
