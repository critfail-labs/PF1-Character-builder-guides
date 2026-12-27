#!/usr/bin/env python3
"""The creatures behind the corpse companion, the shadowdancer's shadow and the fiendish servant -> src/75-servants-data.js.

Usage: python3 -I tools/servants.py <builder-ref folder>          (in the source folder; then splice)
Reads data/creatures.json, text/creatures.json, data/core.json (book names) and the two summoning tables in text/spells.json.
  SERVANT_STATS  every creature of the Summon Monster and Summon Nature's Ally tables, and the shadow, with its printed numbers:
     { n, al, sz, ty, hd, hp, ab: [Str..Cha], bab, sv, init, ac: [total, touch, flat-footed], sp, atk: [[count, name, [attack bonuses], dice,
       damage bonus, critical, rest, 1 if it begins another way to attack]], sa, sq, dr, im, re, sr, ft, sk: [[skill, bonus]], cmb, cmd, reach,
       sm, sna: table levels, co: the cohort level it counts as, tpl: 1 when it comes with the celestial or fiendish template }
  CORPSES  bodies for a skeleton or zombie, from the six Bestiaries: [name, size, racial Hit Dice, Str, Dex, speed, natural attacks [[count, name,
     dice, secondary]], melee weapon [name, dice, critical] or 0, hands, has bones, type, reach]"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
from forms import attacks as natural_attacks
REF = sys.argv[1]; CORE = next(p for p in ('data/core.json', 'core.json') if os.path.exists(os.path.join(REF, p))); load = lambda p: json.load(open(os.path.join(REF, p), encoding='utf-8'))
MONSTERS, TEXTS, BOOKS = load('data/creatures.json'), [t['t'] for t in load('text/creatures.json')], load(CORE)['legend']['books']
FIX = {'Cloud Giant': {'align': 'NG or NE', 'size': 'Huge', 'ctype': 'humanoid (air, giant)'}}  # its line reads "NG or NE Huge humanoid"
for c in MONSTERS: c.update(FIX.get(c['n'], {}))
clean = lambda s: re.sub(r'\s+', ' ', str(s or '').replace('–', '-').replace('\u2011', '-')).strip()
number = lambda s: int((re.search(r'[+-]?\d+', clean(s)) or [0])[0])
hit_dice = lambda c: re.fullmatch(r'\d+ \((\d+)d(\d+)(?:[+-]\d+)?\)', clean(c.get('hp')).split(';')[0])
kind = lambda c: re.split(r' ?\(', clean(c.get('ctype')))[0]

# ---------- printed stat blocks ----------
ATTACK = re.compile(r'(?:(\d+) )?((?:\+\d+ |mwk )?[a-z][a-zA-Z\' -]*?)(?: melee(?: touch)?)? ([+-]\d+(?:/[+-]\d+)*)(?: melee| touch| ranged)* ?(?:\(([^)]*)\))?')
def printed_attacks(line):
    out = []
    for way in re.split(r'\bor\b(?![^(]*\))', clean(line).replace('\u00d7', 'x')):
        first = bool(out)
        for m in ATTACK.finditer(way):
            inside = m[4] or ''; d = re.match(r'(\d+d\d+)([+-]\d+)?((?:/(?:\d+-20|x\d))*)(.*)', inside)
            name = re.sub(r'^(and|plus) ', '', m[2]).strip()
            out.append([int(m[1] or 1), name, [int(x) for x in m[3].split('/')], d[1] if d else '', int(d[2] or 0) if d else 0, (d[3] if d else '').strip('/'), re.sub(r'^[ ,;]+', '', d[4] if d else inside), int(first)]); first = False
    return out
def skills(line): return [[m[1].strip(), int(m[2])] for m in re.finditer(r'([A-Z][A-Za-z ]*(?:\([a-z ,]+\))?) ([+-]\d+)', re.sub(r'\((?=[+-]?\d)[^)]*\)', '', clean(line)))]
def printed(c):
    ac = [number(x) for x in re.split(r'touch|flat-footed', clean(c['ac']))[:3]]; d = hit_dice(c); r = {'n': c['n'], 'al': c['align'], 'sz': c['size'], 'ty': clean(c['ctype']), 'hd': int(d[1]), 'hp': number(c['hp']), 'ab': c['abil'], 'bab': c['bab'], 'sv': c['saves'],
        'init': number(c['init']), 'ac': ac, 'sp': clean(c['speed']), 'atk': printed_attacks(c.get('melee')), 'ft': clean(c.get('feats')), 'sk': skills(c.get('skills')), 'cmb': number(c['cmb']), 'cmd': number(c['cmd'])}
    for key, src in (('sa', 'sa'), ('sq', 'sq'), ('dr', 'dr'), ('im', 'immune'), ('re', 'resist'), ('reach', 'reach'), ('wk', 'weak'), ('se', 'senses')):
        if c.get(src) and clean(c[src]) != '5 ft.': r[key] = clean(c[src])
    if number(c.get('sr')): r['sr'] = number(c['sr'])
    return r
# the tables' names that the Bestiary prints another way
SAME = {'poisonous frog': 'poison frog', 'pony (horse)': 'pony', 'viper (snake)': 'venomous snake', 'ant, giant (worker)': 'giant ant', 'ant, giant (soldier)': 'giant ant', 'ant, giant (drone)': 'giant ant', 'mite (gremlin)': 'mite',
        'constrictor snake': 'constrictor snake', 'dolphin (orca)': 'orca', 'orca (dolphin)': 'orca', 'wooly rhinoceros': 'woolly rhinoceros', 'mastadon (elephant)': 'mastodon', 'dire shark': 'dire shark (megalodon)', 'dire bear': 'dire bear (cave bear)',
        'bralani azata': 'bralani', 'lillend azata': 'lillend', 'ghaele azata': 'ghaele', 'bebelith': 'bebilith', 'dire tiger': 'dire tiger (smilodon)', 'dire lion': 'dire lion (spotted lion)', 'dire ape': 'dire ape (gigantopithecus)', 'dire boar': 'dire boar (daeodon)', 'pixie (w/irresistable dance and sleep arrows)': 'pixie'}
def table(first):
    text = next(t['t'] for s, t in zip(load('data/spells.json'), load('text/spells.json')) if s['n'].startswith(first)); level, out = 0, []
    for a, _ in re.findall(r'^\| ([^|]+) \| ([^|]*) \|$', text, re.M):
        head = re.match(r'(\d)\w\w Level', a)
        if head: level = int(head[1])
        elif not a.startswith('*'): out.append((level, a.rstrip('*').strip(), a.endswith('*')))
    return out
core = {}
for i, c in enumerate(MONSTERS):
    if c.get('src') == 3 or (isinstance(c.get('src'), list) and 3 in c['src']): core.setdefault(c['n'].lower(), c)
def find(name):
    low = name.lower(); ele = re.match(r'elemental \((\w+)\)', low)
    if ele: return [core[f'{ele[1]} {e} elemental'] for e in ('air', 'earth', 'fire', 'water')]
    if low.startswith('mephit'): return [c for n, c in core.items() if 'mephit' in n]
    low = SAME.get(low, low); bare = re.sub(r' \([^)]*\)$', '', low)
    for test in (lambda n: n == low, lambda n: n == bare, lambda n: n.startswith(bare + ' ('), lambda n: n.startswith(bare), lambda n: bare in n):
        hit = [c for n, c in core.items() if test(n)]
        if hit: return hit[:1]
    return []
stats, lost = {}, []
for key, first in (('sm', 'Summon Monster 1'), ('sna', "Summon Nature's Ally 1")):
    for level, name, star in table(first):
        hits = find(name)
        if not hits: lost.append(name)
        for c in hits:
            r = stats.setdefault(c['n'], printed(c)); r.setdefault(key, level)
            if star: r['tpl'] = 1
stats['Shadow'] = printed(core['shadow'])
# creatures that serve as cohorts and the cohort level they count as: Bestiary 1 to 5, "Monster Cohorts" (legacy.aonprd.com, read 2026-12-27)
COHORTS = (
    'Babau (demon) 11, Bralani (azata) 11, Drider 11, Erinyes (devil) 16, Ettin 15, Ghoul 5, Giant eagle 6, Griffon 8, Hell hound 7, Hound archon 7, '
    'Manticore 9, Pegasus 6, Pixie 8, Satyr 7, Skeletal champion 6, Stone giant 18, Unicorn 8, Worg 5, Wyvern 10, Aranea 8, Avoral 15, Axiomite 14, Azer 5, '
    'Blink dog 4, Dragon horse 16, Howler 7, Leonal 17, Leucrotta 9, Redcap 10, Adlet 14, Ahuizotl 11, Derhii 10, Dragonne 10, Garuda 16, Giant owl 8, '
    'Giant vulture 7, Kech 6, Kirin 13, Maftet 11, Nephilim 13, Sabosan 9, Sasquatch 6, Shadow mastiff 8, Shae 7, Shedu 14, Sleipnir 16, Tanuki 8, Blood '
    'Hag 16, Contemplative 7, Fossegrim 8, Huldra 9, Nependis 13, Owb 11, Phantom armor, giant 9, Phantom armor, guardian 7, Saguaroi 9, Sea cat 8, Shobhad '
    '8, Shriezyx 7, Shulsaga 7, Snallygaster 7, Svartalfar 12, Swan maiden 10, Vanth (psychopomp) 13, Xanthos 17, Apallie 4, Cambion (demon) 5, Chuspiki 6, '
    'Deep merfolk 6, Dragonkin 12, Encantado 11, Firbolg 8, Flytrap leshy 6, Gancanagh (azata) 8, Heikegani 6, Kabandha (cyclops) 14, Karkadann 7, Liminal '
    'sprite 6, Lotus leshy 8, Muckdweller 1, Psychemental 15, Pyrausta 3, Reptial (agathion) 7, Thought eater 7, Uraeus 9, Wysp 6 ')
every = {}
for c in MONSTERS: every.setdefault(c['n'].lower(), c)
for name, level in re.findall(r"([A-Z][^\d]*?) (\d+)(?:, |$)", COHORTS.strip()):
    bare = re.sub(r' \([^)]*\)$', '', name).lower(); turned = ' '.join(reversed(bare.split(', ')))
    c = every.get(bare) or every.get(turned) or next((c for n, c in every.items() if n.startswith(bare + ' (')), None)
    if not c or not hit_dice(c): lost.append('cohort ' + name); continue
    try: stats.setdefault(c['n'], printed(c))['co'] = int(level)
    except KeyError as e: lost.append(f'cohort {name}: no {e}')

# ---------- bodies ----------
BONES = {'animal', 'magical beast', 'monstrous humanoid', 'humanoid', 'dragon', 'fey', 'outsider', 'aberration'}; BOUND = ('vermin', 'plant')
CLASSED = re.compile(r'\b(warrior|fighter|cleric|rogue|wizard|sorcerer|adept|expert|aristocrat|commoner|ranger|barbarian|bard|druid|monk|paladin|oracle|witch|alchemist|inquisitor|summoner|cavalier|magus|gunslinger)(?: \([^)]*\))? (\d+)\b', re.I)
WEAPON = re.compile(r'(sword|axe|club|spear|mace|hammer|morningstar|flail|falchion|scimitar|glaive|halberd|trident|dagger|scythe|pick|staff|kukri|rapier|guisarme|ranseur|lance|sickle|whip|chain|maul|kama|pitchfork|sap|cutlass|falcata|bardiche|cleaver)s?\b', re.I)
def body(c, text):
    d = hit_dice(c); t = kind(c)
    if not d or t not in BONES and t not in BOUND or re.search(r'incorporeal|swarm|troop|undead', clean(c['ctype']) + ' ' + c['n'], re.I) or None in (c.get('abil') or [None])[:2] or c.get('bab') is None or 'elemental' in clean(c['ctype']) or 'Elemental' in c['n']: return None  # an elemental leaves no body
    hd = int(d[1]); block = text[max(0, text.find('XP ')):text.find('Init ')]; levels = CLASSED.search(block)
    if levels:
        if t not in ('humanoid', 'outsider') or int(levels[2]) != hd or hd > 1: return None  # Hit Dice from class levels go; what is left is not printed
    if hd > 20: return None
    first = re.split(r'\bor\b(?![^(]*\))', clean(c.get('melee')))
    weapon = next(([re.sub(r'^((\+\d+|mwk|holy|unholy|axiomatic|anarchic|flaming|frost|shock|keen|vorpal|burst|wounding|vicious|corrosive|thundering|returning|merciful|ghost touch|dancing|defending|speed) )+', '', a[1]), a[3], a[5]] for way in first for a in printed_attacks(way) if WEAPON.search(a[1]) and a[3]), 0)
    natural = {}
    for way in first:
        for a in natural_attacks(re.sub(r'(?:\+\d+ )?(?:mwk )?[\w ]*' + WEAPON.pattern + r'(?:(?! and )[^,])*', '', way) if weapon else way, c.get('feats')):
            name = a[1].rstrip('s') if a[1] != 'hooves' else 'hoof'
            if a[2] and not re.search(r'touch|unarmed|weapon|stake|web', a[1]) and (name not in natural or a[0] > natural[name][0]): natural[name] = [a[0], a[1], a[2], a[3]]
    hands = int(bool(weapon) or t in ('humanoid', 'monstrous humanoid', 'fey')); speed = clean(c.get('speed'))
    base = re.search(r'\((\d+) ft\. (?:base|without armor)\)', speed); speed = re.sub(r'\((?:\d+ ft\.? (?:base|without armor|in armor))\)', '', speed)
    if base: speed = re.sub(r'^\d+', base[1], speed)
    if not natural and not weapon and not hands: return None
    r = clean(c.get('reach')); reach = number(r) if r else 5
    return [c['n'], c['size'], hd, c['abil'][0], c['abil'][1], re.sub(r'\s+', ' ', re.split(r';', speed)[0]).replace(' ,', ',').strip(), list(natural.values()), weapon, hands, int(t in BONES and not re.search(r'jelly|ooze|octopus|squid|worm|slug|leech', c['n'], re.I)), t, reach]
BESTIARIES = {'MathFinder RPG Bestiary', 'B2', 'B3', 'B4', 'B5', 'B6'}; book = lambda i: BOOKS[str(i)] if isinstance(BOOKS, dict) else BOOKS[i]
bestiary = lambda c: any(book(s) in BESTIARIES for s in (c['src'] if isinstance(c.get('src'), list) else [c.get('src')]) if s is not None)
bodies, seen = [], set()
for c, text in zip(MONSTERS, TEXTS):
    if c['n'] in seen or not bestiary(c) or 'Yog-' in c['n']: continue  # no god of the setting is named in the page
    b = body(c, text)
    if b: seen.add(c['n']); bodies.append(b)
bodies.append(['Human', 'Medium', 1, 15, 12, '30 ft.', [], ['longsword', '1d8', '19-20'], 1, 1, 'humanoid', 5])
bodies.sort(key=lambda b: b[0].lower())
js = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
with open(os.path.join(ROOT, 'src/75-servants-data.js'), 'w', encoding='utf-8') as f:
    f.write('/* Creatures of 75-servants.js. Written by tools/servants.py, which explains the fields; don\'t edit by hand. Plain data only (DATA_MODULES in pack_lib.py). */\n')
    f.write('const SERVANT_STATS = [\n' + ',\n'.join(js(r) for r in sorted(stats.values(), key=lambda r: r['n'])) + '\n];\n')
    f.write('const CORPSES = [\n' + ',\n'.join(js(b) for b in bodies) + '\n];\n')
print(len(stats), 'servants,', len(bodies), 'bodies; not found:', lost)
