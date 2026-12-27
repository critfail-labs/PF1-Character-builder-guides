/* ---------- the ways to get a cohort besides the plain Leadership feat (77-cohort.js uses these rows) ----------
   LEAD_SOURCES, best first; the first one the character has is in use unless C.lead.by names another:
     n        its name: a feat, or an archetype with cls (its class) and at (class level)
     gap      the cohort is at least so many levels lower (Leadership: 2)
     only     classes the cohort may take; one: it can't multiclass
     followers: false  none            level(n)  the cohort's highest level when it isn't the Leadership table's
     feat7    the feat turns into Leadership at 7th character level     abil  the ability of the score instead of Charisma
     vile     Vile Leadership's own list of modifiers                    say   what else to know
   MONSTER_COHORTS: creatures that serve as cohorts and the cohort level each counts as (Bestiary, appendix "Monster Cohorts", all five
   books). Ultimate Intrigue moved a few of them, so the page says to ask the GM. */
const MARTIAL_CLASSES = ['Antipaladin', 'Barbarian', 'Barbarian (Unchained)', 'Bloodrager', 'Cavalier', 'Fighter', 'Gunslinger', 'Legendary Samurai', 'Magus', 'Paladin', 'Ranger', 'Samurai', 'Skald', 'Slayer', 'Warpriest'];
const FULL_ATTACK_CLASSES = ['Antipaladin', 'Barbarian', 'Barbarian (Unchained)', 'Bloodrager', 'Brawler', 'Cavalier', 'Fighter', 'Gunslinger', 'Legendary Samurai', 'Paladin', 'Ranger', 'Samurai', 'Shifter', 'Slayer', 'Swashbuckler'];
const SERVING = 'It starts as a 1st-level character and gains levels with you. No followers.';
const LEAD_SOURCES = [
  { n: 'Leadership', gap: 2 },
  { n: 'Vile Leadership', gap: 2, vile: true, say: 'Evil leaders only. The score uses its own list of modifiers.' },
  { n: 'Monstrous Companion', gap: 2, beast: true, followers: false, say: 'A magical beast in place of the animal companion. Its cohort level follows your effective druid level, not the Leadership score.' },
  { n: 'Noble Scion', cls: 'Noble Scion', at: 2, gap: n => n >= 10 ? 0 : 1, say: 'The cohort may be one level lower than you, and of your own level when you are a 10th-level noble scion.' },
  { n: 'Daring General', arch: true, cls: 'Cavalier', at: 6, gap: 4, only: FULL_ATTACK_CLASSES, say: 'A second cohort at 12th cavalier level (count the score 3 lower for it) and a third at 18th (6 lower). Followers are warriors; twice as many at 12th, three times at 18th.' },
  { n: 'Esquire', arch: true, cls: 'Cavalier', at: 3, gap: 2, only: MARTIAL_CLASSES, one: true, followers: false, say: 'The aide-de-camp has Swift Aid as a bonus feat and gives +2 with it. A cavalier must follow your order. It may multiclass once you are 7th level.' },
  { n: 'Instructor', arch: true, cls: 'Wizard', at: 1, gap: 2, only: ['Wizard'], one: true, abil: 'Int', followers: false, level: (table, n) => n < 3 ? 0 : table, say: 'Before 3rd level the apprentice is a 1st-level commoner. After that it is a wizard of your school who never takes item creation feats.' },
  { n: 'Life Channeler', arch: true, cls: 'Druid', at: 6, gap: 2 }, { n: 'Warlord', arch: true, cls: 'Skald', at: 7, gap: 2 }, { n: 'Hidden Revolution Land Agitator', arch: true, cls: 'Rogue', at: 12, gap: 2 },
  { n: 'Squire', gap: 3, at: 4, only: MARTIAL_CLASSES, one: true, followers: false, feat7: true, say: `${SERVING} From 7th level the feat is Leadership, but the squire stays three levels lower until, at 4th level or later, it defeats a foe with as many Hit Dice as it has, alone, with you watching.` },
  { n: 'Page', gap: 3, at: 4, only: ['Bard', 'Cavalier', 'Paladin'], one: true, followers: false, feat7: true, say: SERVING }, { n: 'Groom', gap: 3, at: 4, only: ['Bard', 'Fighter', 'Ranger'], one: true, followers: false, feat7: true, say: SERVING },
  { n: 'Light Bearer', gap: 3, at: 4, only: ['Alchemist', 'Fighter', 'Rogue', 'Rogue (Unchained)'], one: true, followers: false, feat7: true, say: SERVING }, { n: 'Weapon Bearer', gap: 3, at: 4, only: ['Cavalier', 'Fighter', 'Gunslinger'], one: true, followers: false, feat7: true, say: SERVING },
  { n: 'Torchbearer', gap: 3, at: 5, only: ['Alchemist', 'Bard', 'Fighter', 'Ranger', 'Rogue', 'Rogue (Unchained)'], one: true, followers: false, say: SERVING },
  { n: 'Recruits', gap: 4, at: 5, followers: false, many: n => Math.floor(n / 2), say: 'Half your level in cohorts, but only one travels with you; swap in a big town. The others study, or look after your holdings.' },
];
const VILE_REP = [['ruthless', 'Ruthless', 2], ['rewards', 'Rewards loyalty', 1], ['power', 'Special power', 1], ['betrayer', 'Rose by eliminating a superior', 1], ['indecisive', 'Indecisive', -1], ['tolerant', 'Tolerant of failure', -1], ['merciful', 'Merciful', -2]];
/** Effective cohort level of a monstrous companion by effective druid level. */
const BEAST_COHORT = [0, 0, 0, 0, 0, 0, 0, 4, 5, 6, 6, 6, 7, 8, 9, 9, 9, 10, 11, 11, 12];
const BEAST_LIST = ['Ahuizotl', 'Aranea', 'Blink Dog', 'Dragonne', 'Giant Eagle', 'Giant Owl', 'Giant Vulture', 'Griffon', 'Leucrotta', 'Manticore', 'Pegasus', 'Sea Cat', 'Worg']; // the feat's list, those within its highest cohort level
const leadGap = s => typeof s.gap === 'function' ? s.gap(levelsIn(s.cls)) : s.gap;
const hasLead = s => s.cls ? (!s.arch || hasArch(s.n)) && levelsOf(s.cls) >= s.at : hasFeat(s.n);
/** Every way this character has to get a cohort. */
const leadSources = () => LEAD_SOURCES.filter(hasLead);
const leadSource = () => { const all = leadSources(); return all.find(s => s.n === (C.lead || {}).by) || all[0] || null; };

/* ----- ready cohorts in the companion guides (75-companion-guides.js) -----
   A build is a class build (53-class-builds.js) by its name, with its class as the creature: "build: The Flag and Song | Bard | ...".
   "Use this build" fills in the maker (COH, 77-cohort.js); "Make the cohort" then builds it at the level chosen there. */
const cohortPlan = b => classList(b.on).length ? classPlans(b.on).find(p => p.n === b.n) : null;
GUIDE_KINDS.cohort = { word: 'cohort', level: R => C.cohort || !cohortTab() ? 0 : Math.max(1, leadCalc(R).max), now: () => '', state: () => ({ ...COH }), put: v => { Object.assign(COH, v); }, calc: () => null, rows: () => [],
  may: b => { const by = leadBy(); return !by.beast && (!by.only || by.only.includes(b.on)) && classOffered(b.on) && !!cohortPlan(b); },
  make: (b, level, was) => ({ ...was, cls: b.on, plan: b.n, path: cohortPlan(b).key, race: '' }) };
