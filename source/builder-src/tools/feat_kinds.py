"""Sorts every feat into the kind its rune shows (melee, ranged, defense, skill, magic...) and writes src/71-feat-stones-data.js.
Usage: node tools/feat_texts.js <page> feats.json; python3 -I tools/feat_kinds.py feats.json src/71-feat-stones-data.js     (again when feats are added)"""
import json, re, sys
L = json.load(open(sys.argv[1], encoding='utf-8'))
ORDER=[('teamwork',{'Teamwork','Betrayal','Coven'}),('style',{'Style','Armor Style','Shield Style','Meditation','Combination'}),('critical',{'Critical','Called Shot'}),('magic',{'Metamagic','Words of Power','Conduit','Esoteric','Blood Hex'}),('craft',{'Item Creation','Item Mastery'}),('story',{'Story','Faction','Achievement','Origin','Alignment','Damnation'})]
R=lambda s:re.compile(s,re.I)
SK='acrobatics|appraise|bluff|climb|craft|diplomacy|disable device|disguise|escape artist|fly|handle animal|heal|intimidate|knowledge|linguistics|perception|perform|profession|ride|sense motive|sleight of hand|spellcraft|stealth|survival|swim|use magic device'
RX={
'ranged':[(R(r'ranged|\b(?:cross)?bows?\b|longbow|firearm|\bthrow|\bthrown|ammunition|point-blank|\barrows?\b|\bbolts?\b|misfire|\bsling|\bguns?\b|pistol|musket|\bshoot|range increment|splash weapon|\bbombs?\b|within 30 feet of (?:the|your) target'),1)],
'melee':[(R(r'\bmelee|\bcharg(?:e|ing)|power attack|cleave|unarmed|\btrip\b|bull rush|grappl|disarm|sunder|overrun|\bdrag\b|reposition|natural (?:weapon|attack)|\bbite\b|\bclaws?\b|two weapons|two-handed|off-hand|flank|\blance|\breach\b|\btrample|\bdirty trick|attacks? of opportunity|threaten|\bswords?\b|adjacent|\bstagger|vital strike|\bfeint|\bpin(?:ned)?\b|weapon finesse|\bslam|\baxe'),1)],
'defense':[(R(r'(?:bonus|bonuses) (?:to|on) (?:your )?(?:AC|armor class|CMD)|dodge bonus|shield bonus|armor bonus|natural armor|armor check penalty|damage reduction|\bDR\b|fight(?:ing)? defensively|total defense|combat expertise|\bdeflect|attacks? (?:made )?against you|hits? you\b|attacks? you\b|targets? you\b|damage (?:dealt )?to you\b|(?:bonus|bonuses) (?:to|on) (?:all |your )?(?:\w+,? (?:and |or )?)*(?:saving throws?|saves)|temporary hit points|reduce the damage|\bparry|\bcover\b|maximum dexterity|(?:light|medium|heavy|wearing|tower) (?:armor|shield)|\bbuckler|energy resistance|provoke attacks|instead of you|you take (?:half|less|no)|fortification|miss chance'),1)]}
def parts(t):
    m=re.search(r'Benefits?(?:\(s\))?:?(.*?)(?=\n\s*(?:Normal|Special|Note|Q:|FAQ|Goal|Completion)\b|\Z)',t,re.S);b=m[1] if m and len(m[1])>20 else t
    p=re.search(r'Prerequisites?(?:\(s\))?:?([^\n]*)',t);return b,(p[1] if p else ''),t[:t.find('Prereq')] if 'Prereq' in t else t[:t.find('Benefit')]
PINS = {  # by hand, where the words of the text mislead
    'combat': 'Improved Initiative; Weapon Focus; Greater Weapon Focus; Weapon Specialization; Greater Weapon Specialization; Arcane Strike; Penetrating Strike; Greater Penetrating Strike; Combat Stamina; Martial Focus; Quick Draw; Blind-Fight; Advanced Weapon Training; Shatter Defenses; Spellbreaker; Focused Target; Demoralizing Stare; Blinding Stare; Confusing Stare; Perturbing Stare; Explosive Weapon; Blooded Arcane Strike; Empty Quiver Flexibility; Focused Outsider Expertise',
    'melee': 'Combat Reflexes; Stunning Fist; Deadhand Master; Improved Shield Bash; Whip Mastery; Thunder and Fang; Stunning Assault; Bludgeoner; Misdirection Tactics; Shield Slam; Unhindering Shield; Shield Brace; Flame Blade Dervish; Sap Adept; Sap Master',
    'ranged': 'Improved Precise Shot; Snap Shot; Improved Snap Shot; Greater Snap Shot; Amateur Gunslinger; Startoss Shower; Kobold Sniper; Ricochet Toss; Ricochet Shot Deed; Deft Shootist; Extra Grit; Gunsmithing; Ranged Study; Named Bullet; Leaping Shot; Rapid Reload; Raging Hurler; Extra Bombs; Pinpoint Targeting; Two-Handed Thrower',
    'defense': "Advanced Armor Training; Shield Focus; Greater Shield Focus; Shield Master; Dodge; Mobility; Combat Expertise; Bodyguard; In Harm's Way; Deflect Arrows; Missile Shield; Ray Shield; Toughness; Iron Will; Improved Iron Will; Great Fortitude; Improved Great Fortitude; Lightning Reflexes; Improved Lightning Reflexes; Fast Healer; Stalwart; Improved Stalwart; Cut from the Air; Smash from the Air; Spellcut; Intercept Blow; Snatch Arrows; Fortified Armor Training; Sprightly Armor; Mounted Combat; Twist Away; Steel Soul; Resilient Armor; Armor of the Pit; Tough as Iron; Endurance; Diehard; Deathless Initiate; Deathless Master; Deathless Zealot; Musketeer's Dodge; Musketeer's Sidestep; Armor Proficiency, Light; Armor Proficiency, Medium; Armor Proficiency, Heavy; Shield Proficiency; Tower Shield Proficiency; Greater Blind-Fight",
    'magic': 'Combat Casting; Extra Arcanist Exploit; Extra Revelation; Extra Arcana; Greater Elemental Focus; Elemental Focus; Extra Focus Power; Extra Mental Focus; Extra Evolution; Spirit Focus; Abundant Revelations; Mad Magic; Improved Share Spells',
    'skill': 'Persuasive; Intimidating Prowess; Amateur Investigator; Extra Investigator Talent; Hellcat Stealth; Dazzling Display; Skill Focus',
    'general': 'Leadership; Vile Leadership; Additional Traits; Extra Feature; Recruits; Raking Claws; Angel Wings; Racial Heritage; Noble Scion',
}
PIN = {n: k for k, l in PINS.items() for n in l.split('; ')}
def kind(f):
    ft=set(f['ft']);n=f['n']
    if n in PIN:return PIN[n]
    for k,s in ORDER:
        if ft&s:return k
    b,p,fl=parts(f['t'])
    if re.search(r'\bStyle\b(?! Master| Shift)',p) and 'combat style' not in p.lower():return 'style'
    if 'Combat' in ft and re.search(r'\bCritical\b',n):return 'critical'
    if 'Combat' in ft:
        s={k:sum(len(x.findall(b))*w for x,w in v)+1.5*sum(len(x.findall(n)) for x,_ in v)+.5*min(2,sum(len(x.findall(fl)) for x,_ in v))+.5*min(2,sum(len(x.findall(p)) for x,_ in v)) for k,v in RX.items()}
        o=sorted(s,key=s.get)[::-1]
        if s[o[0]]<1:return 'combat'
        if {o[0],o[1]}=={'melee','ranged'} and s[o[1]]>.6*s[o[0]]:return 'combat'
        if s[o[0]]-s[o[1]]<.5:return 'combat' if 'ranged' in o[:2] else 'melee' if s['melee']>=s['defense'] else 'defense'
        return o[0]
    sk=len(R(r'\b(?:%s)\b[^.;]{0,60}\bchecks?\b|skill checks?|skill ranks?|class skill|take (?:10|20)'%SK).findall(b))+(2 if R(r'^Skill Focus|skill').search(n) else 0)
    mg=len(R(r'\bspells?\b|spell-like|caster level|\bcantrip|\bsummon|\bchannel|\bhex(?:es)?\b|\bbloodline|\bdomain|\bfamiliar|\bdispel|\bcast(?:ing)?\b|\bscroll|\bwands?\b|\bsupernatural|\bmesmeri|\bphrenic|\bkinetic|\bwild talent|\bextract|arcane|\bmagic').findall(b+' '+n))
    if n.startswith('Extra ') or 1:
        if not n.startswith('Extra ') and (sk>=2 or sk and re.search(r'bonus[^.]{0,60}(?:%s)|(?:%s)[^.]{0,60}bonus|class skill|take (?:10|20)'%(SK,SK),b,re.I)) and sk>=mg*.8 and not R(r'\battack rolls?|damage roll|hit points').search(b):return 'skill'
        if mg>=2 or mg and R(r'spell|cast|magic|channel|arcane|hex|bloodline|domain').search(n+' '+p):return 'magic'
    return 'general'
def by_types(f):  # what featKind() in src/71-feat-stones.js says without the table; same order as KIND_TYPES there
    ft = set(f['ft']); return next((k for k, s in ORDER if ft & s), 'combat' if 'Combat' in ft else 'general')
if __name__ == '__main__':
    out = {}
    for f in sorted(L, key=lambda f: f['n']):
        if kind(f) != by_types(f): out.setdefault(kind(f), []).append(f['n'])
    head = "/* The kind of each feat, for the rune on its stone (71-feat-stones.js): only feats whose types in the rules data don't say it already.\n   Written by tools/feat_kinds.py from the rules texts, with the exceptions listed there; to correct one, pin it there. Plain data only (DATA_MODULES in pack_lib.py). */\n"
    open(sys.argv[2], 'w', encoding='utf-8').write(head + 'const FEAT_KINDS = ' + json.dumps({k: '\n'.join(v) for k, v in out.items()}, ensure_ascii=False) + ';\n')
    print({k: len(v) for k, v in out.items()}, 'pins not found:', [n for n in PIN if n not in {f['n'] for f in L}])
