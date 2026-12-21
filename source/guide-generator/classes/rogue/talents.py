"""Rogue tome: rogue talents, ninja tricks, rogue's edge skill unlocks, and minor and major magic picks."""
import re

from .talent_data import TALENT_GROUPS, TRICKS, UNLOCKS

CORE, UNCH = 'rogue-talents', 'rogue-unchained-talents'
ADVANCED = re.compile(r'advanced (?:rogue )?talent', re.I)


def mark_lists(ref, entries):
    """Fill opts['lists'] (which talent list prints the talent) and lvl=10 when the talent's own text calls it an advanced talent.
    Both come from builder-ref, so they stay right when the reference data changes."""
    for e in entries:
        name = e.opts.get('db') or e.name
        core = ref.find('option', name, group=CORE)
        rewritten = ref.find('option', name + ' (Unchained)', group=UNCH)
        unch = rewritten or ref.find('option', name, group=UNCH)
        if core and rewritten:
            e.opts['lists'] = 'Core and Unchained (rewritten)'
        elif core and unch:
            e.opts['lists'] = 'Core and Unchained'
        elif unch:
            e.opts['lists'] = 'Unchained only'
        elif core:
            e.opts['lists'] = 'Core only'
        hit = unch or core
        if hit and 'lvl' not in e.opts:
            t = ref.text(hit['cat'], hit['idx'])
            if ADVANCED.search(t.get('t', '') if isinstance(t, dict) else str(t)):
                e.opts['lvl'] = '10'


def talents(g, ref, ask):
    c = g.chapter('Rogue Talents', 'Every rogue talent, rated, by what it does, with the list that prints it', key='talents')
    c.bottom('Take [[Weapon Training]] or [[Combat Trick]] for your fighting style\'s feats, [[Minor Magic]] and [[Major Magic]] for '
             '[[Vanish]], and [[Fast Stealth]] or [[Trap Spotter]] for the skill side. From 10th, [[Improved Evasion]], [[Dispelling Attack]], '
             '[[Opportunist]] and (Unchained) [[Double Debilitation]] are the best advanced talents. Most talents are rated 2: fine for a theme, '
             'never a priority.')
    c.p(f'You gain a talent at 2nd and every even level; from 10th an advanced talent can replace one. Each row says which list prints the talent: '
        f'"Core and Unchained (rewritten)" means the Unchained version differs, and this tome rates that one. Whether an Unchained rogue may take '
        f'Core-only talents is Ask Your GM #{ask["unchained"]}. The reference files don\'t flag advanced talents; Lvl 10 appears only where the '
        f'talent\'s own text calls it one, so check the class list before taking any other talent at 10th or later.', 'small')
    for key, title, rows in TALENT_GROUPS:
        c.h(title)
        es = c.rated('talent', rows.replace('{ASK_EITR}', str(ask['eitr'])), extra='lists')
        mark_lists(ref, es)


def tricks(g, ask):
    c = g.chapter('Ninja Tricks for Rogues', 'Through the ninja trick talent, the ki pool and master tricks', key='tricks')
    c.bottom('[[Ninja Trick]] opens this list once per pick; [[Ki Pool]] gives ki (Wis modifier, more with [[Unlock Ki]]). The prize is '
             '[[Vanishing Trick]]: 1 ki, swift action, invisible, and your next attack is a sneak attack. [[Master Tricks]] (advanced) adds '
             '[[Invisible Blade]], which makes that invisibility greater invisibility.')
    c.p(f'A rogue can\'t pick a ninja trick with the same name as a rogue talent, and tricks that spend ki need a ki pool. Tables read these '
        f'interactions differently (Ask Your GM #{ask["ninja"]}).', 'small')
    c.rated('trick', TRICKS)


def edge(g, ask):
    c = g.chapter('Rogue\'s Edge: Skill Unlocks', 'Which skill to master at 5th, 10th, 15th and 20th', key='edge')
    c.bottom('Unchained only. Take Stealth first: at 5 ranks the sniping penalty drops, and at 15 the foe stays denied Dex against all your '
             'attacks that turn. Then Acrobatics or Disable Device for a trapfinder, or Use Magic Device for a wand user.')
    c.p('Each pick gives that skill\'s unlocks at 5, 10, 15 and 20 ranks. The Signature Skill feat gives the same unlocks to any character.', 'small')
    c.rated('unlock', UNLOCKS)


def magic(g, ask):
    c = g.chapter('Minor and Major Magic', 'The cantrip and the 1st-level spell to take with the magic talents', key='magic')
    c.bottom('[[Minor Magic]] (Unchained: at will) wants [[Detect Magic]]. [[Major Magic]] casts one 1st-level spell once a day per 2 rogue '
             'levels; [[Vanish]] gives you invisibility for a sneak attack, [[Shield]] or [[Grease]] solve other problems. Major magic is also the '
             'prerequisite for [[Dispelling Attack]].')
    c.p('Both are spell-like abilities at your rogue level; save DCs are 10 + spell level + Int. Minor magic needs Int 10, major magic Int 11 and '
        'minor magic. The [[Elf]] favored class bonus adds uses.', 'small')
    c.h('Minor magic: a sorcerer/wizard cantrip')
    c.rated('spell', '''
5 | Detect Magic | At will: find magic auras, including magic traps and items. A trapfinder's best cantrip. |
4 | Prestidigitation | Clean, flavor, warm, soil or lift a pound. Endless small solutions for a scout or a face. |
3 | Message | Whisper to allies at range while you scout. |
3 | Ghost Sound | Noises that draw guards away from where you're sneaking. |
3 | Mage Hand | Move a 5-lb. object at range: trigger pressure plates and lift keys. |
''')
    c.h('Major magic: a 1st-level sorcerer/wizard spell')
    c.rated('spell', '''
5 | Vanish | Invisibility for 1 round a level (5 at most), ending when you attack: your next attack is a sneak attack. Several a day from 4th. |
4 | Shield | +4 shield AC and immunity to magic missile. Your light armor needs it. |
4 | Grease | Foes in the area fall prone, or grease yourself to escape a grapple. Control at 1st level. |
3 | Disguise Self | A quick disguise for infiltration. |
3 | Silent Image | A figment for distraction, cover or a fake wall. |
3 | True Strike | +20 on your next attack and no concealment miss chance. A sure sneak attack against one hard target. |
3 | Feather Fall | An immediate action that saves a falling party. |
3 | Expeditious Retreat | +30 ft. speed for minutes: get to the flank, or out. |
2 | Comprehend Languages | Read the coded ledger. |
2 | Unseen Servant | Carries, opens and triggers things for you. |
2 | Color Spray | A low DC (11 + Int) but strong effects at low level. |
2 | Mage Armor | +4 armor bonus; it doesn't stack with your armor, so only for an unarmored rogue. |
''')
