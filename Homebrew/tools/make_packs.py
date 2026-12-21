"""Builds the built-in homebrew packs: source/homebrew.json (embedded in the page) and one file per pack for a homebrew folder.
Usage: python3 -I make_packs.py <old homebrew.json> <souls.json> <new homebrew.json> <pack folder>"""
import json, re, sys, os
old, souls, out, folder = sys.argv[1:5]
items = json.load(open(old, encoding='utf-8'))['items']
for it in items: it['type'] = 'item'

def join(text):
    # PDF line wraps -> spaces; keep a new line before a hero point option ("Name: ...") and before "This is the soul"
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    out = []
    for l in lines:
        if out and not re.match(r"^([A-Z][A-Za-z' ]{2,40}): ", l) and not l.startswith('This is ') and not l.startswith('Ability:') and not out[-1].endswith(':'):
            out[-1] += ' ' + l
        else: out.append(l)
    return '\n'.join(out)
def options(hp):
    opts, cur = [], None
    for l in [l.strip() for l in hp.split('\n') if l.strip()]:
        m = re.match(r"^([A-Z][A-Za-z' ]{2,40}): (.*)$", l)
        if m: cur = {'n': 'Hero point: ' + m.group(1).strip(), 'text': l}; opts.append(cur)
        elif cur: cur['text'] += ' ' + l
    return opts
SUM = {
 'Engine Soul': 'Speak to machines at will. Hero points: Instant Repair (undo the last damage to an object, no action), Better Finds (find a useful item worth up to 200 gp).',
 'Clay Soul': 'Animate one tiny figurine you made, at will. Hero points: Make and Mender (swift action: clear any condition in touch range, regrows limbs), Bend (soften and reshape a non-living object).',
 'Orthodoxy/Common Soul': 'Gain a 1st-level ability of any class (no damage or companion), scaling with your Hit Dice. Hero points: Truth Seeker (better Inspiration), Prepared Cheat (+8 luck bonus to a goal up to a week ahead).',
 'Wild soul': '+10 ft. movement speed, + your level in feet to high jumps and twice your level to long jumps. Hero points: Wild Friend (tame an animal for a day), Feral (halve travel time outside towns).',
 'Fire Soul': 'Double damage to walls and doors, ignore hardness of buildings and unattended objects. Hero points: Five Knuckle Discount (free unarmed attack without provoking), Powder Packer (+2d6 and DC +2 on a mundane explosive).',
 'Commerce Soul': 'Party sells items for 10% more and finds 10% more loot (+5% per extra Commerce soul). Hero points: Bring the Market (an 8-hour buying stall), Power of Coin (turn gold into spell components).',
 'Electric Soul': 'Slowly recharge electric devices, or short a machine on or off by touch. Hero points: Live Wire (recharge 5 uses of an item), Jumper Cable (steal up to 10 charges, item off for 1 round).',
 'Venom Soul': 'No negative effects from narcotics and similar substances that have a benefit. Hero points: Envile (saliva becomes a poison or drug worth up to 200 gp for 1 hour), Blood Gurgle (poison DC +5).',
 'Light soul': 'Swim through shadows at will. Hero points: Light Bringer (teleport a creature, object or your group within sight in light), Shadow Sink (on another\'s turn, sink and reappear in darkness within 60 ft., even after spending a hero point this round).',
 'Life Soul': 'Touch a corpse to make an infant-like thing that gathers its belongings or answers yes/no questions. Hero points: Fertile Ground (grow 100 gp of a buried material), Death Denial (drop to 1 hp and land somewhere safe within 100 ft.).',
 'Probability Soul': 'Natural 20s and 1s cause something unexpected (the GM decides). Hero points: Luck Streak (next 3 chance effects go your way within an hour), Twist of Fate (trigger your ability whatever you roll).',
 'Innocence Soul': 'Talk to toys and plushies. Hero points: Friendship into Ebon (a creature is friendly for an hour, childlike), Plushophilia (animate a loyal toy).',
 'Justice (punishment) Kind': 'Know how many times a creature in sight slighted you or a blood relative in the last 3 months. Hero points: Can\'t Run from the Guillotine (track one who slighted you), Face the Judge (demoralize all who slighted you at +8, frightened 1 round).',
}
EXTRA = {
 'Wild soul': {'effects': 'speed +10', 'readouts': [{'n': 'High jump', 'v': '+{lvl} ft. (your level)'}, {'n': 'Long jump', 'v': '+{lvl * 2} ft. (twice your level)'}],
               'applied': 'Speed +10 ft. is added to your land speed. The jump distances are listed here (the builder has no jump numbers).'},
 'Orthodoxy/Common Soul': {'ask': 'Which 1st-level class ability did you take?'},
 'Commerce Soul': {'readouts': [{'n': 'Selling and loot', 'v': '+10% (each other Commerce soul in the party adds +5%)'}]},
}
ents = []
for s in json.load(open(souls, encoding='utf-8')):
    n = s['n']; slug = re.sub(r'[^a-z]+', '-', re.sub(r' (soul|kind)$', '', n.lower().split(' (')[0].split('/')[0])).strip('-')
    parts = [{'n': 'Ability', 'text': join(s['ability'])}] + options(s['hero points'])
    full = '\n\n'.join(x for x in [n, join(s['intro']), 'Ability\n' + join(s['ability']), 'Hero points\n' + join(s['hero points']),
                                   ('Typical magic appearance: ' + join(s['typical magic appearance'])) if s.get('typical magic appearance') else ''] if x)
    e = {'id': 'soul-' + slug, 'type': 'soul-kind', 'n': n, 'summary': SUM[n], 'source': 'Gambit house rules ' + s['rid'] + ' (#soul-kind), verbatim', 'text': full, 'parts': parts}
    e.update(EXTRA.get(n, {})); ents.append(e)
    assert len(parts) == 3, (n, [p['n'] for p in parts])
souls_pack = {'schema': 'pf1-homebrew/1', 'id': 'gambit-soul-kinds', 'pack': 'Gambit: soul kinds', 'requires': 'gambit',
  'source': 'Gambit house rules, section 8 (R0038-R0052), text verbatim', 'version': '2026-12-21',
  'types': {'soul-kind': {'n': 'Soul kind', 'one': True, 'dest': 'abilities',
     'about': 'Gambit (R0039): your soul-kind determines how you can use your hero points and grants you personal abilities, these do not determine your character\'s personality or path in life, you can be an engine soul and have no interest in engineering or skill in it so pick what appeals to you freely.'}},
  'entries': ents}
items_pack = {'schema': 'pf1-homebrew/1', 'id': 'gambit-items', 'pack': 'Gambit: homebrew items', 'requires': 'gambit',
  'source': 'Critical Fail Labs table homebrew, text verbatim', 'version': '2026-12-21', 'entries': items}
about = ('Built-in homebrew packs. Each pack is the same format as a homebrew pack file in the homebrew folder (schema pf1-homebrew/1); '
         'a pack file with the same id replaces the built-in one. Format: see src/56-homebrew-packs.js and HOW TO MAKE A HOMEBREW PACK.txt.')
json.dump({'_about': about, 'packs': [items_pack, souls_pack]}, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
os.makedirs(folder, exist_ok=True)
for p in (items_pack, souls_pack):
    json.dump(p, open(os.path.join(folder, p['pack'].replace(':', ' -') + '.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(ents), 'soul kinds,', len(items), 'items')
