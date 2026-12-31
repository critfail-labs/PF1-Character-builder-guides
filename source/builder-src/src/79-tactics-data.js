/* ---------- advice tables for the sheet's summary and tactics ----------
   Read by 79-tactics.js. Every line has a moment of the fight:
     pre = before a fight · open = first round · round = every round after · keep = held in reserve
   Lines are plain advice about a rule the character has; numbers are worked out from the character.

   CLASS_PLAY: class -> [{ f, at, when, t }]. f: the class feature the line is about (an archetype that takes it away
   removes the line; '' for none), at: class level it starts, t: text, or (n, R, M) => text with n = class level,
   M = ability modifiers, U(pool) = how much of it there is a day, from the character's resources (82-resources.js), such as
   "26 rounds a day", or '' without any. A text that comes out empty is left out. */
const perDay = n => n === 1 ? 'once a day' : n === 2 ? 'twice a day' : `${n} times a day`;
const plusDice = (n, first, step) => 1 + Math.floor((n - first) / step); // how often something improved: 1 at `first`, 2 at first + step...
const actionBy = (n, steps) => steps.filter(([l]) => n >= l).pop()[1];   // [[1, 'standard'], [7, 'move']] -> the action at level n
const posMod = v => Math.max(0, v);
const rageRounds = (n, M) => 4 + M.Con + 2 * (n - 1);
/** What stands in brackets behind a name: " (free action, 26 rounds a day)", '' when there is nothing to say. */
const aside = (...parts) => { const l = parts.filter(Boolean); return l.length ? ` (${l.join(', ')})` : ''; };
const CLASS_PLAY = {
  Alchemist: [
    { f: 'mutagen', at: 1, when: 'pre', t: 'Drink your mutagen when you expect trouble. It lasts 10 minutes per level.' },
    { f: 'alchemy', at: 1, when: 'pre', t: () => pickHeld('infusion') ? 'Hand out infused extracts before the fight, so allies can drink them themselves.' : 'Your extracts only work on you, so drink the long-lasting ones early.' },
    { f: 'bomb', at: 1, when: 'round', t: (n, R, M, U) => `Throw bombs${aside(U('bomb'))}. They hit touch AC, so aim them at heavily armored foes, and mind the splash next to allies.` },
  ],
  Antipaladin: [
    { f: 'smite good', at: 1, when: 'open', t: (n, R, M, U) => `Smite good${aside('swift action', U('smite good'))} on the most dangerous good foe.` },
    { f: 'aura of cowardice', at: 3, when: 'round', t: 'Stand next to enemies: your aura of cowardice makes every fear effect work better on them.' },
    { f: 'touch of corruption', at: 2, when: 'round', t: (n, R, M, U) => `Touch of corruption${aside(U('touch of corruption'))} harms the living with a touch attack.` },
  ],
  Arcanist: [
    { f: '', at: 1, when: 'pre', t: 'Prepare a broad mix. You cast any prepared spell as often as you have slots.' },
    { f: 'arcane reservoir', at: 1, when: 'round', t: 'Spend a reservoir point to raise the DC or caster level of the spell that has to work.' },
  ],
  Barbarian: [
    { f: 'rage', at: 1, when: 'open', t: (n, R, M, U) => `Rage${aside('free action', U('rage'))}, then get into melee.` },
    { f: 'rage', at: 1, when: 'keep', t: n => n < 17 ? 'You are fatigued after a rage. End it only when the fight is won.' : 'Tireless rage: drop out of rage whenever you like and start again.' },
  ],
  Bard: [
    { f: '', at: 1, when: 'open', t: (n, R, M, U) => { const own = CLASS_RULES.Bard.instead(), act = actionBy(n, [[1, 'standard'], [7, 'move'], [13, 'swift']]);
      return own ? `Start ${lc(own)}${aside(U('bardic performance'))}.` : R.courage ? `Start inspire courage (${act} action): +${R.courage} on attack and damage for the whole party${U('bardic performance') && ', ' + U('bardic performance')}.` : ''; } },
    { f: 'dirge of doom', at: 8, when: 'round', t: 'Dirge of doom leaves every enemy within 30 feet shaken, with no save.' },
    { f: 'countersong', at: 1, when: 'keep', t: 'Countersong protects the party from sound-based magic.' },
  ],
  Bloodrager: [
    { f: 'bloodrage', at: 1, when: 'open', t: (n, R, M, U) => `Bloodrage${aside('free action', U('bloodrage'))}. Your bloodline powers work while it lasts.` },
    { f: 'blood casting', at: 4, when: 'round', t: 'You can cast your bloodrager spells while raging, so a buff or a touch spell fits into any round.' },
  ],
  Brawler: [
    { f: 'martial flexibility', at: 1, when: 'open', t: (n, R, M, U) => `Martial flexibility${aside(actionBy(n, [[1, 'move'], [6, 'swift'], [10, 'free'], [12, 'immediate']]) + ' action', U('martial flexibility'))} gives you the combat feat this fight calls for. Decide on two or three favorites in advance.` },
    { f: "brawler's flurry", at: 2, when: 'round', t: "Full attack with brawler's flurry whenever you don't have to move." },
    { f: 'knockout', at: 4, when: 'keep', t: (n, R, M, U) => `Knockout${aside(U('knockout'))}: declare it before the attack, against a foe with a poor Fortitude save.` },
  ],
  Cavalier: [
    { f: 'challenge', at: 1, when: 'open', t: (n, R, M, U) => `Challenge the most dangerous foe${aside('swift action', U('challenge'))}. You take a penalty to AC against everyone else.` },
    { f: 'tactician', at: 1, when: 'open', t: n => `Tactician (${n >= 9 ? 'swift' : 'standard'} action) lends the party your teamwork feat. Use it when allies stand close.` },
    { f: "cavalier's charge", at: 3, when: 'round', t: 'Charge from the saddle: you get a bigger attack bonus and no penalty to AC.' },
  ],
  Cleric: [
    { f: 'channel energy', at: 1, when: 'keep', t: (n, R) => { const c = R.cleric; if (!c || !c.dice) return ''; return `Channel ${C.channel === 'negative' ? 'negative' : 'positive'} energy (${c.dice}d6, ${perDay(Math.max(1, c.uses))}): ${C.channel === 'negative' ? 'it hurts every living creature near you, allies too unless you have Selective Channeling.' : 'heal the group when several allies are hurt, or burn undead.'}`; } },
    { f: '', at: 1, when: 'keep', t: () => C.channel === 'negative' ? '' : 'You can turn any prepared spell into a cure spell, so prepare few or none of them.' },
  ],
  Druid: [
    { f: 'wild shape', at: 4, when: 'pre', t: 'Take your wild shape before the fight. It lasts an hour per level.' },
    { f: '', at: 1, when: 'round', t: "You can turn any prepared spell into a summon nature's ally spell of its level." },
  ],
  Fighter: [
    { f: '', at: 1, when: 'round', t: 'You have no daily limits: go first, take the front, and full attack every round you can.' },
    { f: 'weapon training', at: 5, when: 'keep', t: 'Your bonuses belong to your trained weapon group. Carry a spare weapon of the same group.' },
  ],
  Gunslinger: [
    { f: 'gunsmith', at: 1, when: 'round', t: 'Stay within the first range increment: there your gun hits touch AC.' },
    { f: 'grit', at: 1, when: 'round', t: (n, R, M, U) => `Spend grit${aside(U('grit') && U('grit') + ' at the start of the day')} on deeds. A confirmed critical hit or a killing blow gives a point back.` },
    { f: 'gunslinger initiative', at: 3, when: 'keep', t: 'Keep a point of grit unspent: it keeps your initiative bonus and several deeds working.' },
    { f: 'quick clear', at: 1, when: 'keep', t: "Quick clear unjams the gun after a misfire. Don't shoot a broken gun again before that." },
  ],
  Hunter: [
    { f: 'animal focus', at: 1, when: 'open', t: (n, R, M, U) => `Animal focus${aside('swift action', U('animal focus') && U('animal focus') + ' for you')}. Your companion keeps its own focus all day.` },
    { f: 'animal companion', at: 1, when: 'round', t: 'Fight as a pair: flank with your companion and use the teamwork feats you share.' },
  ],
  Inquisitor: [
    { f: 'judgment', at: 1, when: 'open', t: (n, R, M, U) => `Pronounce judgment${aside('swift action', U('judgment'))} at the start of a real fight. You can change it later with another swift action.` },
    { f: 'bane', at: 5, when: 'round', t: (n, R, M, U) => `Bane${aside('swift action', U('bane'))}: +2 to hit and ${n >= 12 ? '4d6' : '2d6'} damage against the creature type you face.` },
    { f: 'solo tactics', at: 3, when: 'round', t: "Solo tactics: your teamwork feats work even if your allies don't have them. Stand next to one." },
  ],
  Investigator: [
    { f: 'studied combat', at: 4, when: 'open', t: n => `Studied combat on your target (move action): +${Math.floor(n / 2)} on melee attack and damage rolls.` },
    { f: 'studied strike', at: 4, when: 'round', t: n => hasArch('Bonded Investigator') && n < 6 ? '' : `Studied strike adds ${hasArch('Bonded Investigator') ? 1 + Math.floor((n - 6) / 4) : 1 + Math.floor((n - 4) / 2)}d6 damage but ends studied combat, so save it for the finishing blow.` },
    { f: 'inspiration', at: 1, when: 'keep', t: (n, R, M, U) => `Inspiration${aside(U('inspiration'))} adds a die to a check. A saving throw costs two.` },
  ],
  Kineticist: [
    { f: 'elemental overflow', at: 3, when: 'pre', t: 'A little burn early in the day pays off: it improves your blasts through elemental overflow.' },
    { f: 'gather power', at: 1, when: 'round', t: 'Gather power (move action) before a blast with infusions. It takes 1 off the burn.' },
    { f: 'burn', at: 1, when: 'keep', t: (n, R, M) => `Your burn limit is ${3 + M.Con}. Each point costs ${R.L} hit points until you have slept.` },
  ],
  Magus: [
    { f: 'arcane pool', at: 1, when: 'open', t: (n, R, M, U) => `Arcane pool${aside('swift action', U('arcane pool'))}: +${Math.min(5, plusDice(n, 1, 4))} on your weapon for a minute.` },
    { f: 'spell combat', at: 1, when: 'round', t: 'Spell combat: a full attack and a spell in the same round. Cast defensively and keep the other hand free.' },
    { f: 'spellstrike', at: 2, when: 'round', t: 'Spellstrike delivers a touch spell through your weapon, so its critical hits count for the spell too.' },
  ],
  Medium: [
    { f: 'spirit', at: 1, when: 'pre', t: 'Pick the spirit for the day in the morning seance: Champion to fight, Archmage or Hierophant to cast, Guardian to protect.' },
    { f: 'spirit surge', at: 1, when: 'keep', t: n => `Spirit surge adds ${n >= 20 ? '1d10' : n >= 10 ? '1d8' : '1d6'} to a failed roll for 1 point of influence. Stay below 5 points or the spirit takes over.` },
  ],
  Mesmerist: [
    { f: 'mesmerist trick', at: 1, when: 'pre', t: (n, R, M, U) => `Implant a trick in an ally before the fight${aside(U('mesmerist trick'))}.` },
    { f: 'hypnotic stare', at: 1, when: 'open', t: n => `Hypnotic stare (swift action): -${n >= 8 ? 3 : 2} on the target's Will saves. Do it before your spells.` },
    { f: 'painful stare', at: 1, when: 'round', t: n => `Painful stare adds ${Math.max(1, Math.floor(n / 2))} damage once a round when anyone hits your stare's target.` },
  ],
  Monk: [
    { f: 'flurry of blows', at: 1, when: 'round', t: 'Flurry of blows is your best attack and needs a full round, so end your moves next to a foe.' },
    { f: 'stunning fist', at: 1, when: 'round', t: (n, R, M, U) => `Stunning fist${aside(U('stunning fist'))}: use it on foes with a poor Fortitude save, on the first hit of the round.` },
    { f: 'ki pool', at: 4, when: 'keep', t: (n, R, M, U) => `Ki pool${aside(U('ki pool'), 'swift action')}: an extra attack in a flurry, or +4 AC when you are in trouble.` },
  ],
  'Monk (Unchained)': [
    { f: 'flurry of blows', at: 1, when: 'round', t: 'Flurry of blows is your best attack and needs a full round, so end your moves next to a foe.' },
    { f: 'stunning fist', at: 1, when: 'round', t: (n, R, M, U) => `Stunning fist${aside(U('stunning fist'))}: use it on foes with a poor Fortitude save, on the first hit of the round.` },
    { f: 'ki pool', at: 3, when: 'keep', t: (n, R, M, U) => `Ki pool${aside(U('ki pool'))}: an extra attack in a flurry, or one of your ki powers.` },
  ],
  Ninja: [
    { f: 'ki pool', at: 2, when: 'round', t: (n, R, M, U) => `Ki pool${aside(U('ki pool'), 'swift action')}: an extra attack in a full attack.` },
    { f: 'poison use', at: 1, when: 'pre', t: 'You can poison your weapons safely. Do it before the fight.' },
  ],
  Occultist: [
    { f: 'mental focus', at: 1, when: 'pre', t: (n, R, M, U) => `Divide your mental focus${aside(U('mental focus'))} over your implements in the morning. The focus left in each one powers its passive bonus.` },
    { f: 'focus powers', at: 1, when: 'round', t: 'Use focus powers as your everyday actions and keep spells for the fights that matter.' },
  ],
  Oracle: [
    { f: '', at: 1, when: 'round', t: 'You know few spells but cast many: use your revelations first and spells where they decide the fight.' },
  ],
  Paladin: [
    { f: 'smite evil', at: 1, when: 'open', t: (n, R, M, U) => `Smite evil${aside('swift action', U('smite evil'))} on the most dangerous evil foe: +${posMod(M.Cha)} to hit, +${n} damage, and it ignores damage reduction.` },
    { f: 'lay on hands', at: 2, when: 'round', t: (n, R, M, U) => `Lay on hands${aside(Math.floor((n + starLevels()) / 2) + 'd6', U('lay on hands'))} is a swift action on yourself, so you can heal and still full attack.` },
    { f: 'aura of courage', at: 3, when: 'keep', t: 'Allies within 10 feet get +4 on saves against fear. Stay close to the ones who need it.' },
  ],
  Psychic: [
    { f: 'phrenic pool', at: 1, when: 'round', t: 'Spend phrenic points on the spells that have to land.' },
    { f: '', at: 1, when: 'keep', t: 'Fear stops you: spells with an emotion component fail while you are shaken. Thought components make concentration much harder unless you spend a move action first.' },
  ],
  Ranger: [
    { f: 'favored enemy', at: 1, when: 'open', t: 'Go for your favored enemies first. Your bonuses against them are large.' },
    { f: 'quarry', at: 11, when: 'open', t: 'Name your quarry (standard action): better attacks, and critical threats are confirmed by themselves.' },
  ],
  Rogue: [
    { f: 'sneak attack', at: 1, when: 'open', t: 'Act before the enemy does: anyone who has not acted yet is flat-footed and takes sneak attack.' },
    { f: 'sneak attack', at: 1, when: 'round', t: (n, R) => `Flank with a melee ally for sneak attack (${sneakText(R)}). Without it you do little damage, so move until you have it.` },
  ],
  'Rogue (Unchained)': [
    { f: 'sneak attack', at: 1, when: 'open', t: 'Act before the enemy does: anyone who has not acted yet is flat-footed and takes sneak attack.' },
    { f: 'sneak attack', at: 1, when: 'round', t: (n, R) => `Flank with a melee ally for sneak attack (${sneakText(R)}). Without it you do little damage, so move until you have it.` },
    { f: 'debilitating injury', at: 4, when: 'round', t: 'Debilitating injury on every sneak attack: lower the AC for the party, or the attack bonus when you are the target.' },
  ],
  'Legendary Samurai': [
    { f: 'iaijutsu strike', at: 1, when: 'pre', t: () => ['Oni Warrior', 'Yumi Sniper', 'Master Striker'].some(hasArch) ? '' : 'Walk into the fight with your weapon sheathed. An iaijutsu strike only works from the sheath, and you still threaten the squares around you.' },
    { f: 'spirit', at: 1, when: 'open', t: (n, R) => `Rolling initiative gives you ${R.legendary.start} spirit. You can hold ${R.legendary.spirit}, so spend it instead of saving it.` },
    { f: 'challenge', at: 1, when: 'open', t: (n, R) => R.legendary.challenge ? `Challenge the most dangerous foe (swift action, 1 spirit): +${R.legendary.challenge} damage on every melee hit against it. You take −2 to AC against everyone else.` : '' },
    { f: '', at: 1, when: 'open', t: (n, R) => R.legendary.rage ? `Rage (free action, ${R.legendary.rage} rounds a day), then get into melee.` : '' },
    { f: 'iaijutsu strike', at: 1, when: 'round', t: (n, R) => `Iaijutsu strike (one attack${R.legendary.tech ? `, plus a technique, DC ${R.legendary.dc}` : ''}). Damaging a foe with it gives back 1 spirit. Sheathe again as a free action.` },
    { f: 'spirit charge', at: 7, when: 'round', t: n => `Not moving? Spend your ${n >= 14 && !replacedBy('true spirit charge') ? 'swift' : 'move'} action on spirit charge first: a hit then gives 2 spirit.` },
    { f: 'opportune slash', at: 8, when: 'round', t: 'Once a round your attack of opportunity can be an iaijutsu strike too. Make foes move past you.' },
    { f: 'kiai arts', at: 3, when: 'round', t: 'Follow My Lead (1 spirit, after a hit) raises the damage of every ally against that foe. Soul-Rending Shout frightens a whole group, even one immune to fear.' },
    { f: 'resolve', at: 2, when: 'keep', t: n => `Keep 1 spirit for resolve: roll a Fortitude or Will save twice${hasArch('Steed Lord') ? '' : ', or stay up below 0 hit points'}${n >= 9 && !replacedBy('greater resolve') ? ', or turn a critical hit into a normal one' : ''}.` },
  ],
  Samurai: [
    { f: 'challenge', at: 1, when: 'open', t: (n, R, M, U) => `Challenge the most dangerous foe${aside('swift action', U('challenge'))}. You take a penalty to AC against everyone else.` },
    { f: 'resolve', at: 1, when: 'keep', t: (n, R, M, U) => `Resolve${aside(U('resolve'))}: roll a Fortitude or Will save twice, or stay up at 0 hit points. Defeating your challenge gives one back.` },
  ],
  Shaman: [
    { f: 'hex', at: 2, when: 'round', t: 'Hexes have no daily limit. Use them first and keep spells for hard fights.' },
    { f: 'wandering spirit', at: 4, when: 'pre', t: 'Choose the wandering spirit each morning for the day ahead.' },
  ],
  Shifter: [
    { f: 'shifter aspect', at: 1, when: 'open', t: (n, R, M, U) => `Take your aspect's minor form${aside('swift action', U('shifter aspect'))}.` },
    { f: 'wild shape', at: 4, when: 'pre', t: 'Take your wild shape before the fight. Your claws and natural attacks carry it.' },
  ],
  Skald: [
    { f: 'inspired rage', at: 1, when: 'open', t: (n, R, M, U) => `Start inspired rage${aside(actionBy(n, [[1, 'standard'], [7, 'move'], [13, 'swift']]) + ' action', U('raging song'))}. Allies choose each turn whether to take it; those who cast spells usually don't.` },
    { f: 'spell kenning', at: 5, when: 'keep', t: 'Spell kenning casts one spell from the bard, cleric or wizard list. Think of it when the party lacks an answer.' },
  ],
  Slayer: [
    { f: 'studied target', at: 1, when: 'open', t: n => `Study your target (${n >= 7 ? 'swift' : 'move'} action): +${1 + Math.floor(n / 5)} on attack and damage rolls against it.` },
    { f: 'sneak attack', at: 3, when: 'round', t: (n, R) => `Flank for sneak attack (${sneakText(R)}). A sneak attack also lets you study that target as an immediate action.` },
  ],
  Sorcerer: [
    { f: '', at: 1, when: 'round', t: 'You have more spells a day than most casters and know few. Repeat the ones that work.' },
  ],
  Spiritualist: [
    { f: 'phantom', at: 1, when: 'pre', t: 'Have your phantom out before the fight. In solid form it fights at the front, as a ghost it scouts.' },
    { f: 'phantom', at: 1, when: 'round', t: 'Let the phantom hold the front while you cast from behind it.' },
  ],
  Summoner: [
    { f: 'eidolon', at: 1, when: 'pre', t: 'Have your eidolon out before the fight. Calling it takes a full minute.' },
    { f: 'eidolon', at: 1, when: 'round', t: 'The eidolon is your weapon: buff it, let it full attack, and stay behind it.' },
    { f: 'summon monster i', at: 1, when: 'keep', t: (n, R, M, U) => `Your summon monster ability${aside(U('summon monster i'), 'standard action')} works only while the eidolon is away. It is your plan B.` },
  ],
  Swashbuckler: [
    { f: 'panache', at: 1, when: 'round', t: (n, R, M, U) => `Panache${aside(U('panache'))} comes back with critical hits and killing blows. Keep one point unspent for precise strike and your initiative bonus.` },
    { f: 'opportune parry and riposte', at: 1, when: 'keep', t: 'Opportune parry and riposte turns an enemy attack into one of your own. Keep an attack of opportunity for it.' },
    { f: 'charmed life', at: 2, when: 'keep', t: (n, R, M, U) => `Charmed life${aside(U('charmed life'))} adds Charisma to a save. Declare it before you roll.` },
  ],
  Vigilante: [
    { f: 'dual identity', at: 1, when: 'pre', t: 'Change into your vigilante identity before trouble starts. It normally takes a minute.' },
    { f: 'vigilante specialization', at: 1, when: 'round', t: n => pickHeld('stalker') ? `Hidden strike (${Math.ceil(n / 2)}d8) needs a foe who doesn't know you are there; otherwise flank for less.` : '' },
    { f: 'startling appearance', at: 5, when: 'open', t: 'Attack from hiding: a surprised foe stays flat-footed for your whole turn and has -4 to hit you.' },
  ],
  Warpriest: [
    { f: 'fervor', at: 2, when: 'open', t: (n, R, M, U) => `Fervor${aside(U('fervor'))} casts a prepared warpriest spell on yourself as a swift action. Buff and attack in the same round.` },
    { f: 'sacred weapon', at: 4, when: 'round', t: (n, R, M, U) => `Sacred weapon${aside('swift action', U('sacred weapon'))}: +${plusDice(n, 4, 4)} on your weapon, or an ability of that value.` },
    { f: 'blessings', at: 1, when: 'round', t: (n, R, M, U) => U('blessing') && `Blessings: ${U('blessing')} in all.` },
  ],
  Witch: [
    { f: 'hex', at: 1, when: 'round', t: 'Hexes have no daily limit, but many work on a creature only once a day. Then move on to the next target.' },
    { f: "witch's familiar", at: 1, when: 'keep', t: 'Your familiar holds your spells. Keep it out of the fight.' },
  ],
  Wizard: [
    { f: '', at: 1, when: 'pre', t: 'Prepare for the day you expect and leave a slot or two open to fill later.' },
    { f: 'arcane bond', at: 1, when: 'keep', t: () => familiarBond() ? '' : 'Your bonded item casts any one spell from your spellbook, once a day.' },
  ],
};

CLASS_PLAY['Barbarian (Unchained)'] = CLASS_PLAY.Barbarian; CLASS_PLAY['Summoner (Unchained)'] = CLASS_PLAY.Summoner;

/* FEAT_PLAY: feat -> [when, text or (R, st) => text]. st: how the character attacks (fightStyle, 79-tactics.js) */
const paStep = R => 1 + Math.floor(R.bab / 4);
const FEAT_PLAY = {
  'Power Attack': ['round', (R, st) => `Power Attack: -${paStep(R)} to hit for +${(st.kind === 'two' ? 3 : 2) * paStep(R)} damage${st.kind === 'twf' ? ` (+${paStep(R)} in the off hand)` : ''}. Leave it off against high AC.`],
  'Deadly Aim': ['round', R => `Deadly Aim: -${paStep(R)} to hit for +${2 * paStep(R)} damage with ranged weapons. Leave it off against high AC.`],
  'Piranha Strike': ['round', R => `Piranha Strike: -${paStep(R)} to hit for +${2 * paStep(R)} damage with light weapons.`],
  'Combat Expertise': ['keep', R => `Combat Expertise: -${paStep(R)} to hit for +${paStep(R)} AC when you have to hold out.`],
  'Vital Strike': ['round', 'Vital Strike: when you had to move and get only one attack, it rolls extra weapon dice.'],
  'Cleave': ['round', 'Cleave: if two foes stand side by side, hit both with one standard action.'],
  'Great Cleave': ['round', 'Great Cleave: wade into groups of weak foes standing together.'],
  'Rapid Shot': ['round', 'Rapid Shot: one more arrow or bullet in every full attack, at -2 on all of them.'],
  'Manyshot': ['round', 'Manyshot: the first arrow of a full attack is two arrows.'],
  'Point-Blank Shot': ['round', 'Point-Blank Shot: stay within 30 feet when it is safe, for +1 to hit and damage.'],
  'Precise Shot': ['round', 'Precise Shot: shoot into melee without a penalty.'],
  'Clustered Shots': ['round', 'Clustered Shots: put all shots of a round into one foe with damage reduction.'],
  'Snap Shot': ['round', 'Snap Shot: you threaten with your ranged weapon, so stand where enemies have to pass.'],
  'Two-Weapon Fighting': ['round', 'Two-Weapon Fighting pays off only in a full attack. Get next to your target first.'],
  'Whirlwind Attack': ['round', 'Whirlwind Attack: step into the middle of a group and hit everyone in reach.'],
  'Spring Attack': ['round', 'Spring Attack: move in, hit, and move out of reach again.'],
  'Shot on the Run': ['round', 'Shot on the Run: step out of cover, shoot, and step back.'],
  'Lunge': ['round', 'Lunge: 5 feet more reach for -2 AC, enough for a full attack without moving.'],
  'Combat Reflexes': ['keep', R => `Combat Reflexes: ${1 + posMod(R.mod.Dex)} attacks of opportunity a round. Stand where enemies must walk past you.`],
  'Stand Still': ['keep', 'Stand Still: stop an enemy that tries to get past you.'],
  'Step Up': ['keep', 'Step Up: follow a caster or archer who takes a 5-foot step away.'],
  'Disruptive': ['round', 'Disruptive: stand next to spellcasters. Casting defensively is harder for them.'],
  'Improved Trip': ['round', R => `Trip (CMB ${sgn(R.cmb.total)}) foes on two legs, then hit them while they are down. Not against flying or much larger ones.`],
  'Greater Trip': ['round', 'Greater Trip: every trip gives you and your allies an attack of opportunity.'],
  'Improved Grapple': ['round', R => `Grapple (CMB ${sgn(R.cmb.total)}) spellcasters and archers. Avoid big monsters.`],
  'Improved Disarm': ['round', R => `Disarm (CMB ${sgn(R.cmb.total)}) foes who depend on a weapon.`],
  'Improved Dirty Trick': ['round', R => `Dirty trick (CMB ${sgn(R.cmb.total)}): blind or entangle the foe the party is hitting.`],
  'Improved Bull Rush': ['round', R => `Bull rush (CMB ${sgn(R.cmb.total)}) foes away from your casters or over an edge.`],
  'Improved Sunder': ['round', R => `Sunder (CMB ${sgn(R.cmb.total)}) weapons and shields, but not the ones you want to keep.`],
  'Improved Feint': ['round', 'Improved Feint: feint as a move action, then hit a foe who has lost Dexterity to AC.'],
  'Dazzling Display': ['open', R => R.skill.Intimidate ? `Dazzling Display: Intimidate (${sgn(R.skill.Intimidate.total)}) every foe within 30 feet at once.` : ''],
  'Cornugon Smash': ['round', 'Cornugon Smash: each Power Attack that hits lets you demoralize for free.'],
  'Shatter Defenses': ['round', 'Shatter Defenses: a shaken foe you hit is flat-footed to you until the end of your next turn.'],
  'Arcane Strike': ['round', 'Arcane Strike (swift action): a damage bonus on your weapon, every round nothing else needs the swift action.'],
  'Spirited Charge': ['round', 'Spirited Charge: double damage on a mounted charge, triple with a lance. Line up charges.'],
  'Ride-By Attack': ['round', 'Ride-By Attack: charge, hit, and ride on out of reach.'],
  'Mounted Combat': ['keep', 'Mounted Combat: a Ride check can undo one hit on your mount each round.'],
  'Pummeling Charge': ['round', 'Pummeling Charge: charge and still make your full attack.'],
  'Dimensional Dervish': ['round', 'Dimensional Dervish: teleport between the attacks of one full attack.'],
  'Lingering Performance': ['round', 'Lingering Performance: your performance lasts 2 rounds after you stop, so start it, stop it, and save rounds.'],
  'Selective Channeling': ['keep', 'Selective Channeling: leave enemies out of your healing, or allies out of the harm.'],
  'Quick Channel': ['keep', 'Quick Channel: channel as a move action for two uses.'],
  'Quicken Spell': ['round', 'Quicken Spell: a second spell in the same round. Use it when the fight hangs on it.'],
  'Dazing Spell': ['round', 'Dazing Spell on an area damage spell takes whole groups out for several rounds.'],
  'Persistent Spell': ['round', 'Persistent Spell makes the target save twice. Use it on the spell that ends the fight.'],
  'Reach Spell': ['round', 'Reach Spell: deliver touch spells from a distance.'],
  'Augment Summoning': ['open', 'Augment Summoning: your summoned creatures are stronger, so summon early.'],
  'Superior Summoning': ['open', 'Superior Summoning: pick the option that brings several creatures. You get one more.'],
  'Natural Spell': ['round', 'Natural Spell: cast while in wild shape, so stay in your animal form.'],
  'Bodyguard': ['keep', 'Bodyguard: stay next to the ally who needs protection and raise their AC.'],
  'In Harm’s Way': ['keep', 'In Harm’s Way: take the hit meant for the ally next to you.'],
  'Outflank': ['round', 'Outflank: flank with the ally who has it too, for +4 instead of +2.'],
  'Paired Opportunists': ['round', 'Paired Opportunists: stay next to the ally who has it too.'],
  'Improved Initiative': ['open', R => `You usually act early (initiative ${sgn(R.init.total)}). Use the first turn before enemies spread out.`],
};

/* SPELL_PLAY: spell -> [use, why]. Uses: long (cast early, lasts) · buff (first rounds) · control · damage · heal ·
   summon · escape · keep (for the right moment). Names in plain order ("lesser restoration"). Spells not listed get their use from their rules data and guide tags (spellUse, 79-tactics.js). */
const SPELL_PLAY = {
  'mage armor': ['long', '+4 AC'], 'shield': ['buff', '+4 AC'], 'heroism': ['long', '+2 on attacks, saves and skills'], 'greater heroism': ['buff'], 'false life': ['long', 'extra hit points'], 'greater false life': ['long', 'extra hit points'],
  'barkskin': ['long', 'natural armor'], 'greater magic weapon': ['long', 'better weapon'], 'magic vestment': ['long', 'better armor'], 'overland flight': ['long', 'you fly all day'], 'fly': ['buff', 'reach flying foes'], 'freedom of movement': ['long', 'no grapples or webs'],
  'longstrider': ['long'], 'see invisibility': ['long'], 'stoneskin': ['long', 'damage reduction'], 'death ward': ['long', 'against undead and death magic'], 'delay poison': ['long'], 'greater magic fang': ['long', 'better natural attacks'], 'life bubble': ['long'], 'ant haul': ['long'], 'endure elements': ['long'], 'mind blank': ['long'], 'resist energy': ['long'], 'protection from energy': ['long'], 'communal resist energy': ['long'], 'darkvision': ['long'], 'water breathing': ['long'], 'contingency': ['long'], 'status': ['long'], 'tongues': ['long'],
  'haste': ['buff', 'an extra attack for the whole party'], 'good hope': ['buff', '+2 on attacks, damage, saves and checks for all'], 'bless': ['buff'], 'prayer': ['buff', 'better for you, worse for them'], 'blessing of fervor': ['buff', 'each ally picks a benefit every round'], 'divine favor': ['buff', 'attack and damage'], 'divine power': ['buff', 'attack, damage and an extra attack'], 'righteous might': ['buff', 'you grow Large'], 'shield of faith': ['buff', 'AC'], 'enlarge person': ['buff', 'reach and bigger dice'], "bull's strength": ['buff'], "cat's grace": ['buff'], "bear's endurance": ['buff'], "eagle's splendor": ['buff'], 'mirror image': ['buff', 'most attacks miss you'], 'displacement': ['buff', 'half of all attacks miss'], 'blur': ['buff', 'one attack in five misses'], 'greater invisibility': ['buff', 'attack unseen'], 'protection from evil': ['buff', 'stops mind control'], 'magic circle against evil': ['long', 'stops mind control'], 'communal protection from evil': ['buff', 'stops mind control'], 'remove fear': ['buff'], 'gravity bow': ['buff', 'bigger arrows'], 'lead blades': ['buff', 'bigger weapon dice'], 'instant enemy': ['buff', 'anyone becomes your favored enemy'], "hunter's howl": ['buff'], 'aspect of the falcon': ['buff', 'better criticals with a bow'], 'wrath': ['buff'], 'long arm': ['buff', 'reach'], 'keen edge': ['long', 'more critical hits'], 'form of the dragon i': ['buff'], 'form of the dragon ii': ['buff'], 'transformation': ['buff'], 'veil of positive energy': ['long'], 'litany of righteousness': ['buff', 'more damage against evil foes'], 'bestow grace of the champion': ['buff'], 'holy sword': ['buff'], 'weapon of awe': ['buff'], 'air walk': ['long', 'walk on air'], "archon's aura": ['buff'], 'unbreakable heart': ['buff'], 'liberating command': ['escape', 'frees a grappled ally'], 'saving finale': ['keep', 'a second try at a failed save'], 'gallant inspiration': ['keep', 'turns a miss into a hit'], 'resurgent transformation': ['keep'], 'feather fall': ['escape'],
  'grease': ['control', 'foes fall or drop weapons'], 'sleep': ['control', 'ends low-level fights'], 'color spray': ['control', 'ends low-level fights'], 'entangle': ['control', 'pins a whole group outdoors'], 'web': ['control', 'blocks a corridor'], 'glitterdust': ['control', 'blinds, and shows the invisible'], 'stinking cloud': ['control', 'nauseates a group'], 'slow': ['control', 'one action a round for them'], 'hold person': ['control', 'a held foe is as good as dead'], 'hold monster': ['control', 'a held foe is as good as dead'], 'create pit': ['control', 'drops a foe out of the fight'], 'spiked pit': ['control', 'drops foes out of the fight'], 'acid pit': ['control', 'drops foes out of the fight'], 'black tentacles': ['control', 'grapples a whole area'], 'confusion': ['control', 'they attack each other'], 'wall of stone': ['control', 'splits the enemy group'], 'wall of force': ['control', 'splits the enemy group'], 'wall of ice': ['control', 'splits the enemy group'], 'wall of thorns': ['control'], 'spike growth': ['control'], 'spike stones': ['control'], 'sleet storm': ['control', 'blinds and trips an area'], 'solid fog': ['control', 'stops movement'], 'baleful polymorph': ['control', 'turns a foe into a harmless animal'], 'dominate person': ['control', 'their fighter becomes yours'], 'dominate monster': ['control'], 'feeblemind': ['control', 'shuts down a caster'], 'hideous laughter': ['control', 'one foe loses its turns'], 'charm person': ['control'], 'charm monster': ['control'], 'suggestion': ['control'], 'command': ['control'], 'greater command': ['control', 'a whole group loses its turn'], 'murderous command': ['control', 'a foe attacks its ally'], 'blindness/deafness': ['control'], 'bestow curse': ['control'], 'ray of enfeeblement': ['control', 'weakens a melee foe'], 'fear': ['control', 'they run'], 'cause fear': ['control'], 'scare': ['control'], 'silence': ['control', 'shuts down casters'], 'dispel magic': ['keep', 'removes enemy buffs'], 'greater dispel magic': ['keep', 'removes enemy buffs'], 'ill omen': ['control', 'they roll twice and take the worse'], 'enervation': ['control', 'negative levels, no save'], 'vomit swarm': ['control'], 'reverse gravity': ['control'], 'maze': ['control', 'no save'], 'irresistible dance': ['control'], 'mass suffocation': ['control'], 'waves of exhaustion': ['control', 'no save'], 'waves of fatigue': ['control', 'no save'], 'telekinesis': ['control'], 'plane shift': ['escape'], 'chain of perdition': ['control'], 'burst of radiance': ['control', 'blinds, and hurts evil foes'], 'euphoric tranquility': ['control'], 'cloudkill': ['control'],
  'fireball': ['damage'], 'lightning bolt': ['damage'], 'scorching ray': ['damage', 'hits touch AC'], 'magic missile': ['damage', 'never misses'], 'burning hands': ['damage'], 'shocking grasp': ['damage', 'hits touch AC'], 'snowball': ['damage', 'hits touch AC, no spell resistance'], 'cone of cold': ['damage'], 'chain lightning': ['damage'], 'disintegrate': ['damage', 'hits touch AC'], 'flame strike': ['damage'], 'call lightning': ['damage', 'a bolt every round'], 'holy smite': ['damage'], 'searing light': ['damage'], 'spiritual weapon': ['damage', 'attacks by itself'], 'spiritual ally': ['damage', 'attacks by itself'], 'harm': ['damage'], 'ear-piercing scream': ['damage'], 'ball lightning': ['damage'], 'finger of death': ['damage'], 'polar ray': ['damage'], 'meteor swarm': ['damage'], 'frigid touch': ['damage', 'staggers, no save'], 'vampiric touch': ['damage'], 'slay living': ['damage'], 'destruction': ['damage'], 'wail of the banshee': ['damage'], 'flaming sphere': ['damage'], 'boneshatter': ['damage'], 'fire storm': ['damage'], 'phantasmal killer': ['damage'],
  'heal': ['heal', 'the big one'], 'mass heal': ['heal'], 'breath of life': ['heal', 'saves someone who just died'], 'lesser restoration': ['heal'], 'restoration': ['heal'], 'infernal healing': ['heal', 'between fights'], 'remove curse': ['heal'], 'remove disease': ['heal'], 'neutralize poison': ['heal'], 'shield other': ['long', 'you take half of an ally’s damage'], 'path of glory': ['heal'],
  'dimension door': ['escape'], 'teleport': ['escape'], 'greater teleport': ['escape'], 'invisibility': ['escape'], 'expeditious retreat': ['escape'], 'gaseous form': ['escape'], 'obscuring mist': ['escape'], 'vanish': ['escape'], 'fog cloud': ['escape'], 'word of recall': ['escape'], 'ethereal jaunt': ['escape'], 'etherealness': ['escape'], 'sanctuary': ['escape'], 'emergency force sphere': ['escape', 'immediate action'], 'time stop': ['buff', 'free rounds'], 'wind walk': ['escape'], 'tree stride': ['escape'], 'bladed dash': ['damage', 'move and attack'], 'blink': ['buff'], 'animate dead': ['summon'], 'planar ally': ['summon'], 'gate': ['summon'],
};
