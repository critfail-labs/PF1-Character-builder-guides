"""Builds the "Gambit: new items" pack from the Gambit house rules (section 11, #new-items, R0059-R0089), text verbatim.
Usage: python3 -I new_items.py "<Gambit-Home-Rules (plain).txt>" <pack .json out> [homebrew.json to add/replace the pack in]
(the plain text is: pdftotext Gambit-Home-Rules.pdf, without -layout)"""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()

def body(rid):
    m = re.search(r'^\f?%s[ \t]*\n(.*?)EVIDENCE / DISCORD SOURCE' % rid, t, re.S | re.M)
    if not m: sys.exit('not found: ' + rid)
    lines = [l.rstrip() for l in m.group(1).split('\n')]
    lines = [l for l in lines if l.strip() and not l.startswith('The Gambit · Home Rules') and l not in ('DESIGNATED CHANNEL',)
             and not re.match(r'^(status: |Summary: |Posted by |Flags: )', l)]
    lines = lines[1:]  # the title line (repeated as the first line of the text)
    return lines
def join(lines):
    # PDF line wraps -> spaces: a line that runs to the margin (70+ characters) continues on the next one
    out = []
    for l in lines:
        if out and len(out[-1]) >= 70: out[-1] += ' ' + l.strip()
        else: out.append(l.strip())
    return '\n'.join(out).replace('**', '')
def cut(lines, start, end=None):
    i = next(k for k, l in enumerate(lines) if l.strip().lower().startswith(start.lower()))
    j = next((k for k, l in enumerate(lines) if end and k > i and l.strip().lower().startswith(end.lower())), len(lines))
    return lines[i:j]

ATK = lambda n, dice, **k: dict(dict(n=n, dice=dice, single=True, dmgAbil='none'), **k)
# rid, name, price (gp, None = not given), summary, part of the post (start, end), extra item fields
ITEMS = [
 ('R0059', "Head Engine Kind's personal welder", None, 'Caster tool: welding, or a 15-ft. ranged touch attack for 1d4 + primary caster mod fire (+1 per 4 caster levels); from 4th level the first hit lowers DR or energy resistance; from 8th welds twice as fast.', None,
  dict(mod_choice='primary caster mod', attacks={'weld': ATK('Welder (15-ft. ranged touch)', '1d4 fire', abil='Dex', dmgAbil='item', mods=[{'src': 'Caster tool (+1 per 4 caster levels)', 'dmg': 'floor(cl / 4)'}], note='ranged touch; needs caster level 1; from 4th: first hit reduces DR or energy resistance by the damage')})),
 ('R0061', 'Pepper pills', 50, 'Drug: suppresses fear effects for 1 minute (failed fear saves take effect when it fades); 1d2 Wisdom damage.', ('pepper pills', 'Toxic Grenade'), {}),
 ('R0061', 'Toxic Grenade', None, 'Gas grenade: creatures in the cloud cough and can\'t speak or breathe; DC 14 (or tool DC) or still unable to speak 1 round after leaving. Gas masks protect.', ('Toxic Grenade', 'foaming bomb'), {}),
 ('R0061', 'Foaming bomb', None, 'Bomb that spreads 2-ft.-deep foam (difficult terrain) for 3 rounds (5, 10, 15 ft. squares); the foam hardens after 1 hour.', ('foaming bomb', None), {}),
 ('R0062', 'Venom Kind Gas mask', 4500, 'Advanced gas mask (not the eyes); drink potions through it. Powered (10 charges): immune to inhaled toxins and diseases; unpowered: +3 resistance on saves against them.', None, {}),
 ('R0064', 'Derringer', 100, 'Hidden one-shot firearm, 1d4 (1d3 Small) piercing and bludgeoning, 15 ft.; belt property: fire as a swift action from the swift belt slot once per combat.', ('Derringer', None),
  dict(attacks={'shot': ATK('Derringer (15 ft.)', '1d4 piercing and bludgeoning', abil='Dex', hand='one', note='holds 1 round; from the belt slot: swift action, once per combat')})),
 ('R0067', 'Heroin', 50, 'Drug: fear and pain effects suppressed for 10 minutes; moderate drowsiness, 1d2 Wisdom and 1d2 Intelligence damage.', None, {}),
 ('R0068', 'Chemist Belt', 2500, 'Specialty belt: two slots for alchemical items (not potions or class bomb abilities).', None, {}),
 ('R0069', 'Specialty belt', 2500, 'A belt that gives two slots for one item type instead of the usual benefit (2,500 gp unless the item says otherwise).', None, {}),
 ('R0070', 'Machine lubricant', 5, 'A 5-ft. grease puddle: Reflex (tool DC) or fall prone on first entering; half speed avoids it, as grease.', None, {}),
 ('R0071', 'Blast land mine', 250, 'A fuse grenade that explodes when stepped on: tool DC, 2d6 bludgeoning + 1d6 fire.', None, {}),
 ('R0072', 'Medical kit', 500, 'Heals 1d8 + Wisdom modifier hit points, 10 charges.', None, {}),
 ('R0073', 'Oplate station gun', 10000, 'Mounted machine gun: 2d8 piercing and bludgeoning, 120 ft., x4, 250 rounds, 140 lbs.; automatic, overwhelming fire, partial cover while mounted.', None,
  dict(attacks={'gun': ATK('Oplate station gun (120 ft.)', '2d8 piercing and bludgeoning', abil='Dex', hand='two', crit='x4', single=False, note='automatic; overwhelming fire: full-round action for one more attack; partial cover while manning it')})),
 ('R0074', 'Opium', None, 'Drug: 1d8 temporary hit points (doesn\'t stack), heavily impaired thinking, 1d4 Wisdom damage.', None, {}),
 ('R0075', 'Nevermoor star', None, 'Crush it to heal the party to full and regain all spell slots and hero points. Very rare.', None, {}),
 ('R0076', 'Harpoon gun', 750, 'Ranged 60 ft., 1d10 piercing, x3, plus a 1d4 light melee spike; the harpoon embeds and reels the target 10 ft. closer once per turn (free action).', None,
  dict(attacks={'harpoon': ATK('Harpoon gun (60 ft.)', '1d10 piercing', abil='Dex', hand='two', crit='x3', note='targets normal AC; embeds: free action once per turn to pull 10 ft.; standard action to remove'),
                'spike': ATK('Harpoon gun spike (light melee)', '1d4 piercing', abil='Str', dmgAbil='Str', hand='one', single=False)})),
 ('R0077', 'Pocket air canister gun', None, 'Pocket tool: Reflex (tool DC) or the target is blown back 5 ft. per 5 it failed by (at least 5 ft.) and knocked prone.', None, {}),
 ('R0078', 'Death head trap jars', None, 'Four fragile contact bombs: Reflex (tool DC) 2d6 piercing + 1d6 fire; poisoned needles, Fortitude or 1d4 Str and 1d2 Con damage.', None, {}),
 ('R0079', 'Implosion bomb', None, 'Crafted (100 metal scrap, 100 Nevermoor scrap): 30 ft. range, 20-ft. radius, 3d6 force, pushes 30 ft. away, Reflex (tool DC) or prone; or a land mine (10 ft., launches 20 ft. up).', None, {}),
 ('R0080', 'Perpetual motion crank', None, 'Crafted (250 Nevermoor scrap, 1,000 electronic scrap): a 5-charge battery that regains 1 charge every 10 minutes.', None, {}),
 ('R0081', 'Gravity gun', None, 'Crafted, restricted: lift an object up to 135 lbs. within 30 ft. (swift), launch it 60 ft. (standard, 1d6 per 10 lbs.); launch creatures 60 ft. (damage only if they hit a wall).', None, {}),
 ('R0082', 'Nav Grenade pouch', None, 'Crafted, restricted: 3 self-charging anti-gravity grenades (3/hour), 30 ft. range, 10-ft. sphere for 1 round: free straight-line movement, airborne creatures Reflex (tool DC) or stuck.', None, {}),
 ('R0083', 'Splatter gun', None, 'A shotgun that can only use the scatter option.', None, {}),
 ('R0084', 'Pocket darts', None, 'Belt tool, 5 darts, 20 ft., 1 + Dex modifier damage; each can hold a dose of poison (1 minute to load, standard action with poison training).', None,
  dict(attacks={'dart': ATK('Pocket dart (20 ft.)', '1', abil='Dex', dmgAbil='Dex', hand='one', note='5 darts; can carry a dose of poison each')})),
 ('R0085', 'Combat pouch', 2500, 'Two pocket slots, for pocket tools only.', None, {}),
 ('R0086', 'Plague bomber kit', 6000, 'Three bombs, 1d6 bludgeoning + 1d6 fire, each can hold a dose of poison.', None, {}),
 ('R0087', 'Bomber gloves', 6000, 'Hands slot: grenades get +20 ft. range and +1d6 fire damage; fuse grenades explode at once.', None, {}),
 ('R0088', 'Kobold Stitching', 12000, 'Body slot: use one pocket slot item as a free action once per round, even on another creature\'s turn.', None, {}),
 ('R0089', 'Prototype machine gun', None, '1d8 bludgeoning and piercing, 30 ft., x2, 30 rounds, misfire 4; automatic: one attack roll (at -2) against each creature in a line.', None,
  dict(attacks={'burst': ATK('Prototype machine gun (30-ft. line)', '1d8 bludgeoning and piercing', abil='Dex', hand='two', mods=[{'src': 'Automatic recoil', 'atk': '-2'}], note='automatic: a separate attack against each creature in the line; no precision damage or Vital Strike; misfire 4')})),
]
LEFT_OUT = {'R0060': 'a note about what the channel is for', 'R0063': 'chat, not an item',
            'R0065': 'Shotgun Hammer wording (built in already as "Shotgun Hammer")', 'R0066': 'Shotgun Hammer wording (built in already)'}
entries = []
for rid, n, price, summary, part, extra in ITEMS:
    lines = body(rid)
    if part: lines = cut(lines, part[0], part[1])
    text = join(lines)
    e = {'id': 'gambit-' + re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-'), 'type': 'item', 'requires': 'gambit', 'n': n, 'label': 'HOMEBREW', 'summary': summary,
         'source': f'Gambit house rules {rid} (#new-items), verbatim', 'text': text, 'features': [{'lvl': 1, 'n': n, 'text': text}]}
    if price: e['price'] = price
    e.update(extra)
    entries.append(e)
pack = {'schema': 'pf1-homebrew/1', 'id': 'gambit-new-items', 'pack': 'Gambit: new items', 'requires': 'gambit', 'source': 'Gambit house rules, section 11 (#new-items), R0059-R0089',
        'about': 'Left out: ' + '; '.join(f'{k} ({v})' for k, v in LEFT_OUT.items()) + '.', 'entries': entries}
json.dump(pack, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(entries), 'items')
if len(sys.argv) > 3:
    hb = json.load(open(sys.argv[3], encoding='utf-8'))
    hb['packs'] = [p for p in hb['packs'] if p.get('id') != pack['id']] + [pack]
    json.dump(hb, open(sys.argv[3], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
