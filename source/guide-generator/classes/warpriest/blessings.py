"""Warpriest tome: blessings (all 42, with the deities that grant them) and a deity table.

Deities come from each blessing's own "Deities:" line in the reference text, so the table is built from data, not typed in.
Community ratings: N. Jolly rates blessing powers by power name (War Mind, Battle Lust), so community() looks up the minor and
major power names parsed from the reference text and writes "N. Jolly minor 4/5 · major 3/5".
"""
import json
import re

from guidegen import community as comm

GROUP = 'warpriest-blessings'

# A short pick for each deity whose blessings the reference text lists. Only names from the deity's own list.
DEITY_PICKS = {
    'Hidden Coin God': 'Travel + Protection', 'Hidden Hell Prince': 'Trickery + Law or Evil', 'Hidden Revenge Goddess': 'Luck + Trickery',
    'Hidden Ale God': 'Travel + Strength', 'Hidden Star Goddess': 'Luck + Travel', 'Hidden Hunt God': 'Community + Good or Law (archers)',
    'Hidden Battle God': 'War + Destruction (the sample build)', 'Hidden Storm God': 'Air + Weather (archers)', 'Hidden Valor Goddess': 'War + Glory or Good',
    'Hidden Perfection God': 'Strength + Healing (Sacred Fist)', 'Hidden Monster Mother': 'Strength + Trickery', 'Hidden Magic God': 'Destruction + Protection',
    'Hidden Secrets God': 'Trickery + Death or Shadow', 'Hidden Fate Goddess': 'Healing + Death', 'Hidden World-Eater': 'War + Destruction',
    'Hidden Sun Goddess': 'Glory + Healing or Good', 'Hidden Beauty Goddess': 'Luck + Protection', 'Hidden Forge God': 'Protection + Earth',
    'Hidden Undeath Goddess': 'War + Death', 'Hidden Pain God': 'Destruction + Darkness',
}


def _text(ref, name):
    h = ref.find('option', name, group=GROUP)
    t = ref.text(h['cat'], h['idx'])
    return re.sub(r'\s+', ' ', t.get('t', '') if isinstance(t, dict) else str(t))


def _split(ref, name):
    """(deity list, minor power, major power) from the blessing text. Most texts end the deity list with a period; the
    Hidden Five-Claw Order text doesn't, so a deity name can run into the minor power's name ("Hidden Forge God Command Obedience (minor)")."""
    t = _text(ref, name)
    d = re.search(r'Deities: (.*?)\s*\(minor\)', t)
    head = d.group(1) if d else ''
    if '.' in head:
        gods, minor = head.split('.', 1)
    elif ',' not in head:   # disaster blessings: "Evil deities that offer ... portfolios Stone's Base"
        m = re.search(r"((?:[A-Z][\w'’-]*\s?)+)$", head)
        gods, minor = '', m.group(1) if m else ''
    else:   # no period: the last comma item is "<deity> <minor power>"
        *first, last = head.split(',')
        words = last.split()
        gods, minor = ','.join(first + [words[0]]), ' '.join(words[1:])
    gods = [x.strip() for x in gods.split(',') if x.strip()]
    minor = re.sub(r"^.*?([A-Z][\w'’ -]*)$", r'\1', minor.strip())
    ma = re.search(r"([A-Z][\w'’ -]+?) \(major\)", t)
    return gods, minor.strip(), ma.group(1).strip() if ma else ''


def powers(ref, name):
    """(minor power name, major power name)."""
    _, mi, ma = _split(ref, name)
    return mi, ma


def deities(ref, name):
    return _split(ref, name)[0]


def community(ref, entries, path):
    """Fill e.opts['community'] from the N. Jolly table, by power name."""
    with open(path, encoding='utf-8') as fh:
        table = {comm.key(k): v for k, v in json.load(fh).items()}
    for e in entries:
        mi, ma = powers(ref, e.opts.get('db') or e.name)
        bits = [f'{lbl} {table[comm.key(p)]}' for lbl, p in (('minor', mi), ('major', ma)) if p and comm.key(p) in table]
        if bits:
            e.opts['community'] = 'N. Jolly ' + ' · '.join(bits)


def blessings(g, ref, ask, njolly_path):
    c = g.chapter('Blessings and Deities', 'All 42 blessings, the gods that grant them, and which pair to take', key='blessings')
    c.bottom('Pick one blessing for every fight and one for a problem. [[War]] and [[Destruction]] are the '
             'best damage pair (Hidden Battle God and Hidden World-Eater grant both); [[Travel]]\'s major power teleports you to the foe and still leaves your attack; '
             '[[Luck]] and [[Protection]] are the best defence. Your deity decides the list, so choose the god '
             'with the build.')
    c.p('Each blessing gives a minor power at 1st and a major power at 10th. You have 3 + 1/2 your level uses a day (13 at 20th), shared by both '
        'blessings. The DC is 10 + 1/2 level + Wis. Chaos, Evil, Good and Law need a matching alignment. [[Quicken Blessing]] (11th) turns one '
        'blessing that takes a standard action into a swift action for two uses.', 'small')
    c.p(f'Ratings are for the pair of powers together. Deities under each name come from the blessing\'s own text. Several blessings say "touch an '
        f'ally": whether that can be you is Ask Your GM #{ask["self"]}.', 'small')
    rows = f'''
5 | War | Minor: a touched ally picks +10 ft. speed, +1 dodge AC, +1 insight on attacks or +1 luck on saves at the start of each turn, for 1 minute. Major: vicious on every melee attack (the backlash is nonlethal) and +4 to confirm crits. | db=War Blessing; ask={ask["self"]}
5 | Destruction | Minor: a morale bonus on weapon damage equal to 1/2 your level for 1 minute (+10 at 20th). Major: +4 to confirm crits and 50% to treat crits and sneak attacks against the ally as normal hits. | db=Destruction Blessing; ask={ask["self"]}
4 | Travel | Minor: ignore difficult terrain for a round. Major: teleport 20 ft. as a move action without provoking, then attack with your standard action; extra uses add 20 ft. or bring allies. | db=Travel Blessing
4 | Luck | Minor: a touched ally rolls one attack, save, skill or ability check twice and takes the better. Major: immediate action, force an adjacent foe to reroll and take the lower. | db=Luck Blessing
4 | Protection | Minor: +1 sacred bonus on saves and AC for 1 minute (+2 at 10th, +3 at 20th); this one names you. Major: resistance 10 to all five energies for you and allies within 30 ft. (20 at 15th). | db=Protection Blessing
4 | Air | Minor: a ranged weapon takes no range penalties and doesn't provoke for 1 minute. The archer's blessing. Major: fly 60 ft. for an ally for 1 minute; flying charges add electricity damage. | db=Air Blessing
3 | Strength | Minor: swift action, an enhancement bonus of 1/2 level on melee attacks and Strength checks for 1 round. It costs the swift action fervor wants. Major: ignore armor and load speed penalties. | db=Strength Blessing
3 | Glory | Minor: sanctuary on an ally until it attacks. Major: after a melee hit, demoralize as a swift action using your level or Intimidate ranks. The fear build's blessing. | db=Glory Blessing
3 | Community | Minor: aid another gives +4 (you can use it on yourself as a swift action). Major: after your hit, allies within 10 ft. get +2 insight on that kind of attack against that foe. | db=Community Blessing
3 | Darkness | Minor: 20% concealment for an ally in combat for 1 minute. Major: blind a foe within 30 ft. for 1 minute (Will negates). | db=Darkness Blessing
3 | Death | Minor: +2 profane on saves against disease, mind-affecting, paralysis, poison and stun. Major: a negative level on a touch, or as a swift action when you hit in melee. | db=Death Blessing
3 | Healing | Minor: swift action, empower a cure spell as you cast it. Major: fast healing 3 for an ally for 1 minute. | db=Healing Blessing
3 | Liberation | Minor: swift action, freedom of movement for 1 round, even while paralyzed. Major: the same for allies in a 30-ft. aura. | db=Liberation Blessing
3 | Trickery | Minor: one illusory double as a move action (a single mirror image). Major: greater invisibility for 1 round as a swift action. | db=Trickery Blessing
3 | Good | Minor: a weapon deals +1d6 to evil creatures and counts as good for DR, for 1 minute. Major: summon one good outsider or celestial animal. | db=Good Blessing
3 | Evil | Minor: a weapon deals +1d6 to good creatures and counts as evil for DR, for 1 minute. Major: summon one evil outsider or fiendish animal. | db=Evil Blessing
3 | Law | Minor: a weapon deals +1d6 to chaotic creatures and counts as lawful for DR, for 1 minute. Major: summon one lawful outsider or resolute animal. | db=Law Blessing
3 | Chaos | Minor: a weapon deals +1d6 to lawful creatures and counts as chaotic for DR, for 1 minute. Major: summon one chaotic outsider or entropic animal. | db=Chaos Blessing
3 | Earth | Minor: a weapon deals +1d4 acid for 1 minute. Major: DR 1/– for an ally, rising to 5/– at 18th. | db=Earth Blessing
3 | Plant | Minor: swift action after a melee hit, the foe is entangled for 1 round (Reflex negates). Major: summon one plant creature. | db=Plant Blessing
3 | Magic | Minor: a melee weapon flies 30 ft. for one attack with Wis to hit. Major: cast a prepared spell at least 3 levels below your highest without using its slot. | db=Magic Blessing
3 | Nobility | Minor: +2 morale on attacks, checks or saves for a creature within 30 ft., for 1 minute. Major: swift action, allies who copy your next attack or check get +4. | db=Nobility Blessing
3 | Weather | Minor: a weapon deals +1d4 electricity for 1 minute. Major: a wind wall around your square that doesn't block your own ranged attacks. | db=Weather Blessing
2 | Fire | Minor: a weapon deals +1d4 fire for 1 minute. Major: warm fire shield on an ally. | db=Fire Blessing
2 | Water | Minor: a weapon deals +1d4 cold for 1 minute. Major: chill fire shield on an ally. | db=Water Blessing
2 | Sun | Minor: blind one foe for 1 round (Reflex for dazzled). Major: flaming or undead bane on a weapon (both for two uses). | db=Sun Blessing
2 | Animal | Minor: an ally gets two claws or a bite for 1 minute. Major: summon one animal. The Feral Champion must take it. | db=Animal Blessing
2 | Knowledge | Minor: a touch attack identifies a creature as a high Knowledge check. Major: +2 insight on attacks, saves, checks and AC against a creature you identified. | db=Knowledge Blessing
2 | Charm | Minor: sanctuary on an ally until it attacks. Major: swift-action command on one creature each round for 1 minute (Will negates). | db=Charm Blessing
2 | Hidden Five-Claw Order | Minor: an ally gets new saves against enchantments. Major: allies within 30 ft. take a free 5-ft. step, draw, or shake off flat-footed. The Fist of the Hidden Five-Claw Order must take it. | db=Hidden Five-Claw Order Blessing
2 | Tornado | Minor: swift action after a weapon hit, the target is dazzled for 1 minute. Major: large or smaller creatures can\'t 5-ft. step next to you. A disaster blessing. | db=Tornado Blessing
2 | Earthquake | Minor: +4 CMD against being moved or knocked prone. Major: a weapon trips on a hit (Reflex negates). A disaster blessing. | db=Earthquake Blessing
2 | Wildfire | Minor: +10 ft. speed and +1 dodge against attacks of opportunity. Major: your movement leaves a wall of fire. A disaster blessing. | db=Wildfire Blessing
2 | Scalykind | Minor: +1 to +5 enhancement to an ally\'s natural armor (it overlaps an amulet of natural armor). Major: a poison bite. | db=Scalykind Blessing
2 | Void | Minor: a touch stops a foe speaking or casting verbal spells for 1 round (staggered on a failed Fort). Major: an ally ignores gravity. | db=Void Blessing
2 | Rune | Minor: an invisible blast rune in an adjacent square. Major: store a spell in a magic weapon. | db=Rune Blessing
2 | Repose | Minor: a touch staggers a living foe for 1 round. Major: channel to heal also damages undead. | db=Repose Blessing
2 | Shadow | Minor: the first attack each round with a weapon ignores shield bonuses and cover. Major: +10 ft. speed and free movement over difficult terrain. | db=Shadow Blessing
2 | Curse | Minor: a weapon curses its next target: –2 on one kind of roll for 1 minute (Will negates). Major: curse a foe that crits you. | db=Curse Blessing
2 | Artifice | Minor: a weapon ignores hardness and DR against constructs and objects. Major: move a +1 or +2 weapon ability between two weapons. | db=Artifice Blessing
1 | Flood | Minor: hold your breath longer. Major: an immediate-action bull rush on a foe that hits you. A disaster blessing. | db=Flood Blessing
1 | Madness | Minor: turn a frightened or paralyzed foe confused for a round. Major: choose what confused creatures do. Needs someone else to cause the conditions. | db=Madness Blessing
'''
    es = c.rated('blessing', rows, extra='deities')
    for e in es:
        e.opts['deities'] = ', '.join(deities(ref, e.opts['db'])) or 'disaster deities (see below)'
    community(ref, es, njolly_path)
    c.callout('note', 'Replacement blessings',
              'Healer\'s Handbook swaps one power of some blessings: Cooperation (Community), Restoration (Healing, a swift touch that suppresses '
              'fatigue, shaken or sickened), Freedom (Liberation: the minor power lasts 1 minute) and Martyr (Nobility). The text is with each '
              'blessing\'s reference entry. Ask your GM before taking one.')
    c.h('Deities and their blessings')
    c.p('The blessings each deity grants, taken from the "Deities" line of every blessing in the reference files. The reference files give the favored weapon and alignment '
        'of the 20 core deities only (Planar Adventures); for any other deity, check its entry.', 'small')
    by_deity = {}
    for e in es:
        for d in deities(ref, e.opts['db']):
            if d in DEITY_PICKS:
                by_deity.setdefault(d, []).append(e.name)
    rows = [[f'**{d}**', ', '.join(sorted(by_deity[d])), DEITY_PICKS[d]] for d in sorted(by_deity)]
    c.table(['Deity', 'Blessings', 'Best pair for a warpriest'], rows, [0.16, 0.5, 0.34], small=False)
    c.p('The disaster blessings (Earthquake, Flood, Tornado, Wildfire) are for evil deities that grant the matching element, or nonevil deities '
        'with disasters in their portfolio. Curse, Scalykind, Shadow and Void list other deities in their text.', 'small')
    return es
