/* ---------- companions a feat of the character makes special (rows for MASTER_RULES, 75-companion-master.js) ----------
   Genie-Touched Companion (Hidden Desert Satrapy, Jewel of the East pg. 61): a horse of one of four breeds. The breed stands in brackets behind the
   feat, "Genie-Touched Companion (Hidden Name 107)". The 4th- and 8th-level abilities go by the effective druid level.
   Companion Figurine (Classic Treasures Revisited pg. 25): a figurine of wondrous power as the companion, "Companion Figurine (Ebony Fly)". */
const GENIE_BREEDS = {
  'Hidden Name 108': ['acid', 'Steadfast: +4 racial on saves against mind-affecting and fear effects; immune to fear while you ride it', G => G.natural(2).text('Scion of stone: +2 natural armor (counted), rocky ground is no difficult terrain, immune to petrification, spike stones and caltrops', 4), 'Thundering hooves once a day: a trip attempt against everything on the ground within 30 ft.'],
  'Hidden Name 107': ['fire', 'Firesight: sees through fire and smoke; never dazzled', G => G.text('Sunborn: +4 racial on initiative by day outdoors; its rider is warm in the cold and takes −2 on saves against heat', 4), 'Flaming trail once a day on a charge: a wall of fire 20 ft. long for 1 round, and +2d6 fire on a single hoof attack'],
  'Hidden Name 106': ['cold', 'Water sense: finds water with Survival (+4 racial)', G => G.text('Fluid movement: +2 on its CMD; its rider has +5 on Ride checks to stay on and on concentration checks because of its motion', 4), G => { G.speeds.push(s => /swim/.test(s) ? s : `${s}, swim 30 ft.`); G.text('Waterborn: breathes water; for 1 hour a day so does its rider', 8); }],
  'Hidden Name 105': ['electricity', 'Desert walker: heat and desert ground don\'t trouble it; +4 on Survival in a desert', G => G.text('Sand sense: +5 racial on Perception in sandy deserts, +2 racial on Will saves against illusions, sees through sandstorms', 4), 'Air walk once a day (caster level 7th)'],
};
const FIGURINES = {
  'Ebony Fly': ['Horse', (G, eff) => eff >= 8 && G.speeds.push(s => `${s}, fly 120 ft. (average)`), 'Needs the Vermin Heart feat. Counts as a horse; flies 120 ft. from 8th level'],
  'Golden Lion': ['Cat, Big (Lion, Tiger)', null, 'One lion of the pair is your companion'], 'Ivory Goat of Traveling': ['Horse', null, 'Never tired by long travel'],
  'Ivory Goat of Travail': ['Horse', null, 'Two horn attacks (1d8 + Strength) besides the attacks of a horse'], 'Ivory Goat of Terror': ['Horse', null, 'Fear aura and magic horns as the figurine describes'],
  'Marble Elephant': ['Elephant', null, ''], 'Serpentine Owl': ['Bird', null, ''], 'Silver Raven': ['Bird', null, 'Keeps its animal messenger ability'],
};
const breedNamed = (table, name) => Object.keys(table).find(k => lc(k) === lc(name)) || '';
MASTER_RULES.push(
  { feat: 'Genie-Touched Companion', give(G, n, { P, eff, param }) {
    const k = breedNamed(GENIE_BREEDS, param), B = GENIE_BREEDS[k]; if (P.n !== 'Horse') G.text('Applies to a horse companion only'); if (!B) return G.text(`Write the breed behind the feat: Genie-Touched Companion (${Object.keys(GENIE_BREEDS).join(', ')})`);
    if (P.n !== 'Horse') return G; const [energy, first, fourth, eighth] = B; G.text(`${k}: resist ${energy} 10`).text(first); if (eff >= 4) fourth(G); if (eff >= 8) typeof eighth === 'function' ? eighth(G) : G.text(eighth, 8); return G; } },
  { feat: 'Companion Figurine', give(G, n, { P, eff, param }) {
    const k = breedNamed(FIGURINES, param), F = FIGURINES[k]; if (!F) return G.text(`Write the figurine behind the feat: Companion Figurine (${Object.keys(FIGURINES).join(', ')})`);
    if (!P.n.startsWith(F[0])) G.text(`A ${k.toLowerCase()} uses the ${F[0].toLowerCase()} companion`); else if (F[1]) F[1](G, eff);
    return G.text(`${k}: killed, it turns back into a statue and can be used again; the time you can use it doubles${F[2] ? `. ${F[2]}` : ''}`); } },
);
