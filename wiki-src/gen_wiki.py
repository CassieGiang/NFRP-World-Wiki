#!/usr/bin/env python3
"""NFRP World wiki: a static site generated from the mod's own Defs and textures.
usage: python3 gen_wiki.py <mod_src> <out>
  mod_src: folder with Defs/, Patches/, About/ and img/ (thumbnails made from Textures/, same relative paths)
Writes a plain HTML site (no build step) for GitHub Pages."""
import os, sys, re, json, glob, shutil, html
from copy import deepcopy
import xml.etree.ElementTree as ET

SRC, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
E = lambda s: html.escape(s or '', quote=True)

# ───────────────────────────── read defs
defs = {}; named = {}
allel = []
for f in sorted(glob.glob(os.path.join(SRC, 'Defs', '*.xml'))):
    try:
        for ch in ET.parse(f).getroot():
            allel.append(ch)
            if ch.get('Name'): named[ch.get('Name')] = ch
    except ET.ParseError as e:
        print('skip', f, e)

# The Kedōin extension ships its 1.7 changes as concrete XML patches.
# Apply these before inheritance so the wiki reads the same definitions as the game.
def apply_kedoin_patches(elements, paths):
    root = ET.Element('Defs')
    root.extend(elements)
    for path in sorted(paths):
        for op in ET.parse(path).getroot().findall('Operation'):
            xpath = op.findtext('xpath')
            targets = root.findall('.' + xpath.removeprefix('Defs'))
            if len(targets) != 1:
                raise ValueError(f'{path}: expected one Kedōin patch target at {xpath}, got {len(targets)}')
            target = targets[0]
            kind = op.get('Class')
            additions = [deepcopy(child) for child in op.findall('value/*')]
            if kind == 'PatchOperationAdd':
                target.extend(additions)
            elif kind in ('PatchOperationRemove', 'PatchOperationReplace'):
                parent = next(node for node in root.iter() if target in list(node))
                i = list(parent).index(target)
                parent.remove(target)
                for j, child in enumerate(additions):
                    parent.insert(i + j, child)
            else:
                raise ValueError(f'{path}: unsupported Kedōin patch operation {kind}')

apply_kedoin_patches(allel, glob.glob(os.path.join(SRC, 'Patches', '*NF_Kedoin*.xml')))
# resolve XML inheritance (Name / ParentName) for the fields we read: copy missing children from parents
def resolve(el, depth=0):
    par = named.get(el.get('ParentName') or '')
    if par is None or depth > 8: return
    resolve(par, depth + 1)
    have = {c.tag for c in el}
    for c in par:
        if c.tag not in have: el.append(c)
for ch in allel:
    if ch.findtext('defName'):
        resolve(ch); defs.setdefault(ch.tag, {})[ch.findtext('defName')] = ch

def T(tag): return defs.get(tag, {})
trees, abilities, tiers = T('TaranMagicFramework.AbilityTreeDef'), T('TaranMagicFramework.AbilityDef'), T('TaranMagicFramework.AbilityTierDef')
# u282: the signature-technique slots are empty places filled at runtime (each save has its own inventions): not wiki cards
abilities = {d: a for d, a in abilities.items() if not d.startswith('NF_Sig_')}
# u569: retired techniques are hidden (in the def or by a patch adding <hidden>true</hidden>) and get no wiki card
HIDDEN = {d for d, a in abilities.items() if (a.findtext('hidden') or '').strip().lower() == 'true'}
for _f in glob.glob(os.path.join(SRC, 'Patches', '*.xml')):
    try: _r = ET.parse(_f).getroot()
    except ET.ParseError: continue
    for _op in _r.iter('Operation'):
        _m = re.search(r'AbilityDef\[defName="([^"]+)"\]$', (_op.findtext('xpath') or '').strip())
        if _m and (_op.findtext('value/hidden') or '').strip().lower() == 'true': HIDDEN.add(_m.group(1))
abilities = {d: a for d, a in abilities.items() if d not in HIDDEN}
tiers = {d: t for d, t in tiers.items() if not d.startswith('NF_Sig_')}
trees = {d: t for d, t in trees.items() if d != 'NF_Signature'}
things, seals, genes = T('ThingDef'), T('CassieNFRP.SealDef'), T('GeneDef')
RES_LABEL = {d: (r.findtext('label') or d) for d, r in T('ResearchProjectDef').items()}
RES_LABEL.update({'Smithing': 'smithing', 'LongBlades': 'long blades', 'PlateArmor': 'plate armor', 'ComplexFurniture': 'complex furniture', 'ComplexClothing': 'complex clothing',
                  'Machining': 'machining', 'MicroelectronicsBasics': 'microelectronics', 'Electricity': 'electricity', 'Stonecutting': 'stonecutting', 'Brewing': 'brewing',
                  'WN_NinjaTools': 'ninja tools', 'WN_NinjaApparel': 'ninja apparel', 'WN_NinjaLab': 'ninja lab'})
def research_of(t):
    # research needed to make or build a thing: its own researchPrerequisite(s) or its recipeMaker's
    out = []
    for base in (t, t.find('recipeMaker')):
        if base is None: continue
        one = base.findtext('researchPrerequisite')
        if one: out.append(one.strip())
        lst = base.find('researchPrerequisites')
        if lst is not None: out += [li.text.strip() for li in lst if (li.text or '').strip()]
    seen = []
    for r in out:
        if r not in seen: seen.append(r)
    return [RES_LABEL.get(r, re.sub(r'(?<!^)(?=[A-Z])', ' ', r.replace('WN_', '').replace('NF_Res_', '')).lower()) for r in seen]
# gene labels from World of Naruto and NFRP World (WoN's genes aren't in the wiki source files)
import json as _json
try: GENE_LABELS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gene_labels.json'), encoding='utf-8'))
except Exception: GENE_LABELS = {}
def gene_label(g):
    gd = genes.get(g)
    return (gd.findtext('label') if gd is not None else None) or GENE_LABELS.get(g) or g

# which class each tree belongs to (from patches)
tree_class = {}
for f in glob.glob(os.path.join(SRC, 'Patches', '*.xml')):
    try: root = ET.parse(f).getroot()
    except ET.ParseError: continue
    for op in root.iter('Operation'):
        xp = op.findtext('xpath') or ''
        m = re.search(r'AbilityClassDef\[defName="([^"]+)"\]/abilityTrees', xp)
        if m:
            for li in op.findall('value/li'): tree_class[li.text] = m.group(1)

# icons next to bolded names in the guides (Cassie, 29 Oct: "the wiki doesn't have much of visuals"): label -> image, filled as pages are built
NAMEIC = {}
import hashlib as _hl   # a new stylesheet or script reaches visitors at once (their browser cached the old one)
ASSET_V = _hl.sha1(b''.join(open(os.path.join(HERE, f), 'rb').read() for f in ('style.css', 'mock.css', 'search.js', 'mock.js', 'puppetry.css', 'puppetry.js'))).hexdigest()[:8]
def _nkey(s): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', (s or '').lower())).strip()
def name_icon(label, im, prio):
    k = _nkey(label)
    if not im or len(k) < 4: return
    if k not in NAMEIC or NAMEIC[k][1] > prio: NAMEIC[k] = (im, prio)
def img(path, tree=False):
    if not path: return None
    rel = path + ('.jpg' if tree else '.png')
    return rel if os.path.exists(os.path.join(SRC, 'img', rel)) else None

RANKS = 'DCBAS'
def rank_of(label):
    m = re.search(r'\(([SABCDE])\)\s*$', label or '')
    return m.group(1) if m else None

def group_of(t):
    if t.startswith(('NF_Clan', 'KZ_Clan')): return 'Clans and bloodlines'
    if t in ('NF_NinjutsuCrystal', 'NF_NinjutsuPaper'): return 'Elements'
    if t.startswith('NF_Arts'): return 'Elements'
    if t.startswith('NF_Gen'): return 'Genjutsu'
    if t.startswith('NF_Style'): return 'Fighting and weapon styles'
    if t.startswith('NF_UTai'): return 'Universal taijutsu'
    if t.startswith(('NF_Prof', 'NF_Anbu')): return 'Professions and ANBU'
    if t.startswith(('NF_Craft', 'NF_ArtEnh', 'NF_Alch')): return 'Crafting arts'
    if t == 'NF_Medical': return 'Medical'
    if t.startswith('NF_Arch'):   # archive trees (u41/u42) go by the class they sit in
        c = tree_class.get(t)
        if t == 'NF_ArchMedicalSkill': return 'Medical'
        if c == 'WN_Clan': return 'Clans and bloodlines'
        if c == 'WN_Genjutsu': return 'Genjutsu'
        if c == 'WN_Taijutsu': return 'Fighting and weapon styles'
        if t[7:].startswith(('Skill', 'Onimusha', 'Veritas', 'ArtisanPaths', 'Troll')): return 'Skills and beast arts'
    return 'Universal ninjutsu'
GROUPS = ['Clans and bloodlines', 'Elements', 'Genjutsu', 'Fighting and weapon styles', 'Universal taijutsu', 'Universal ninjutsu',
          'Medical', 'Professions and ANBU', 'Skills and beast arts', 'Crafting arts']

KIND_TEXT = {'toggle': 'Toggle: drains chakra while on', 'passive': 'Passive (always on, no button)', 'nfsummon': 'Summon', 'fabled': 'Summon', 'cone': 'Area: cone', 'zone': 'Area: zone',
             'strike': 'Single target', 'hediff': 'Status', 'areahediff': 'Area status', 'heal': 'Healing', 'massheal': 'Area healing',
             'shield': 'Barrier', 'dash': 'Movement', 'bind': 'Bind', 'tame': 'Taming', 'capture': 'Capture', 'gas': 'Gas cloud'}
REQ_TEXT = {'bow': 'a bow, crossbow or sling', 'ranged': 'a ranged weapon', 'blade': 'a bladed weapon', 'sword': 'a sword', 'stab': 'a thrusting weapon', 'staff': 'a staff or spear',
            'scythe': 'a scythe, glaive or axe', 'blunt': 'a blunt weapon', 'fan': 'a war fan', 'yoyo': 'a battle yo-yo', 'melee': 'a melee weapon',
            'unarmed': 'empty hands', 'instrument': 'a musical instrument', 'contract': 'a Blood Pact', 'shield': 'a shield', 'water': 'rain or water nearby',
            'earth': 'bare ground underfoot', 'bond': 'a Contract Bond partner'}

# u520 (QA W1): Training Points price and class per rank, and the prerequisites from NFPrereqs.cs
TP_PRICE = {'E': 5, 'D': 10, 'C': 10, 'B': 40, 'A': 80, 'S': 100}
TP_CLASS = {'E': 'D', 'D': 'D', 'C': 'D', 'B': 'D', 'A': 'C', 'S': 'B'}
def tp_text(r, fixed=0): return f'{fixed or TP_PRICE[r]} TP, {TP_CLASS[r]} class' if r in TP_PRICE else '–'
WON_LABEL, GENE_LABEL = {}, {}
_won = os.environ.get('WON_DEFS', '/mnt/user-data/uploads/3025338958/1.6/Defs')
if os.path.isdir(_won):
    for _r, _d, _fs in os.walk(_won):
        for _f in _fs:
            if not _f.endswith('.xml'): continue
            try:
                for _el in ET.parse(os.path.join(_r, _f)).getroot():
                    _dn = _el.findtext('defName')
                    if not _dn: continue
                    if _el.tag.endswith('AbilityDef') and _el.findtext('label'): WON_LABEL[_dn] = _el.findtext('label')
                    if _el.tag == 'GeneDef' and _el.findtext('label'): GENE_LABEL[_dn] = _el.findtext('label')
            except ET.ParseError: pass
PREREQ = {}
_pr = os.path.join(SRC, 'NFPrereqs.cs')
if os.path.exists(_pr):
    for _m in re.finditer(r'Add\(("[^"]+"(?:\s*,\s*"[^"]+")+)\)', open(_pr, encoding='utf-8').read()):
        _names = re.findall(r'"([^"]+)"', _m.group(1))
        for _t in _names[1:]: PREREQ.setdefault(_t, []).append(_names[0])
def gene_label(g):
    d = T('GeneDef').get(g)
    return (d.findtext('label') if d is not None else None) or GENE_LABEL.get(g, g)
def ab_name(dn):
    a = abilities.get(dn)
    lab = (a.findtext('label') if a is not None else None) or WON_LABEL.get(dn) or dn
    return re.sub(r'\s*\((?:E|D|C|B|A|S)\)$', '', lab)
def prereq_text(dn):
    out = []
    for need in PREREQ.get(dn, []):
        opts = need.split('|'); txt = ' or '.join(ab_name(o) for o in opts)
        genes = set()
        for o in opts:
            a = abilities.get(o)
            if a is None: continue
            first = a.find('abilityTiers/li')
            t = tiers.get(first.text) if first is not None else None
            if t is not None: genes |= {g.text for g in t.findall('acquireRequirement/requiredGenes/li')}
        own = set()
        a0 = abilities.get(dn); f0 = a0.find('abilityTiers/li') if a0 is not None else None; t0 = tiers.get(f0.text) if f0 is not None else None
        if t0 is not None: own = {g.text for g in t0.findall('acquireRequirement/requiredGenes/li')}
        genes -= own   # a clan technique needing its own clan's technique: the tree already says so
        if genes: txt += ' (needs the ' + ' or '.join(gene_label(g) for g in sorted(genes)) + ')'
        out.append(txt)
    return out

def tier_info(tn):
    t = tiers.get(tn)
    if t is None: return None
    ext = t.find("modExtensions/li[@Class='CassieKazeraikou.KZEffect']")
    kind = ext.findtext('kind') if ext is not None else None
    req = ext.findtext('requires') if ext is not None else None
    if req and req.startswith('mask:'): req_t = 'an ANBU ' + req[5:].replace(',', ' or ').lower() + ' mask'
    else: req_t = REQ_TEXT.get(req, req)
    def num(x, d=0):
        try: return float(t.findtext(x) or d)
        except ValueError: return d
    lvl = int(num('acquireRequirement/minLevel'))
    if not lvl:
        m = t.find('acquireRequirement/requiredMinimumLevels')
        if m is not None and len(m): 
            try: lvl = int(float(m[0].text))
            except (TypeError, ValueError): pass
    gn = [g.text for g in t.findall('acquireRequirement/requiredGenes/li')]
    if not kind and t.findtext('regenRate'): kind = 'toggle'
    return dict(label=t.findtext('label') or tn, rank=rank_of(t.findtext('label')), cost=num('energyCost'), cd=num('cooldownTicks'),
                lvl=lvl, kind=kind, req=req_t, genes=gn, drain=num('regenRate'),
                tp=int(num("modExtensions/li[@Class='CassieNFRP.NFTPPrice']/tp")))   # u523: a fixed archive price

def tree_gate(el):
    g = el.find("modExtensions/li[@Class='CassieNFRP.NFGeneTree']")
    if g is None: return None
    if g.findtext('gene'):
        gene = g.findtext('gene')
        for h in T('HediffDef').values():
            membership = h.find("modExtensions/li[@Class='CassieNFRP.NFClanMember']")
            if membership is not None and membership.findtext('gene') == gene:
                return 'Requires membership in the ' + (membership.findtext('clan') or gene_label(gene)) + ' clan. See the clans and bloodlines guide for initiation and rituals.'
        return 'Unlocks for pawns with the ' + gene_label(gene) + ' gene.'
    if g.findtext('parentTree'):
        pt = trees.get(g.findtext('parentTree'))
        if pt is not None: return 'Unlocks once the pawn has ' + pt.findtext('label') + '.'
        ptn = g.findtext('parentTree'); m_ = re.match(r'WN_(Ninjutsu|Clan)?(\w+)', ptn or '')
        return 'Unlocks once the pawn has World of Naruto\'s ' + (re.sub(r'(?<!^)([A-Z])', r' \1', m_.group(2)).lower() + ' tree' if m_ else ptn) + '.'
    return None

NOTE = {
    'NF_Medical': 'Requires a Medical Specialist build, including D-rank techniques.',
    'NF_ProfSensor': 'Displayed under Other; requires a Medical Specialist build.',
    'NF_ProfSoulcaster': 'Displayed under Other; requires a Medical Specialist build.',
    'NF_ArtsIce': 'Ice arts are in Ninjutsu. Requires Water and Wind Release Skills; Yuki has an inherited head start. Demonic Ice Mirrors remains Yuki-only.',
    'NF_ArtsWood': 'Requires Earth and Water Release Skills. Senju has inherited advantages and a separate Clan tree.',
    'NF_ArtsSand': 'Requires Wind and Earth Release Skills unless the pawn has the corresponding inherited power.',
    'NF_NinjutsuCrystal': 'Requires 500 TP spent in Earth arts, or 250 TP in Lightning and 250 TP in Sand. Crystal is no longer birth-only.',
    'NF_NinjutsuPaper': 'Requires 500 TP spent in Wood arts. Paper is no longer birth-only.',
}
by_tree = {}
for dn, a in abilities.items():
    for li in a.findall('abilityTrees/li'):
        by_tree.setdefault(li.text, []).append(dn)

def pos(a):
    m = re.findall(r'[-\d.]+', a.findtext('uiPosition') or '')
    return (float(m[1]), float(m[0])) if len(m) >= 2 else (9, 9)

# ───────────────────────────── page shell
NAV = [('index.html', 'Home'), ('guides/index.html', 'Guides'), ('trees/index.html', 'Techniques'), ('items.html', 'Items & gear'),
       ('world.html', 'World'), ('guides/update-notes.html', 'What changed')]
# redesign (approved 27 Oct): every guide belongs to one group; the left rail and the guides page follow this order
GUIDE_GROUPS = [
    ('Start here', 'Read these first.', ['getting-started', 'questions-and-answers', 'becoming-a-ninja', 'builds', 'training-points', 'saves-and-armour-points', 'impact-l-stats', 'ranks', 'the-academy', 'windows', 'recommended-mods', 'mounts-and-flying', 'reporting-bugs', 'coming-next']),
    ('Your ninja', 'What a ninja can become.', ['bloodlines', 'tree-scrolls', 'world-of-naruto-techniques', 'rare-arts-and-legendary-blades', 'signature-techniques', 'custom-mangekyou', 'more-arts', 'genjutsu-schools', 'beast-and-skill-arts', 'eight-gates', 'hand-signs', 'chakra-paper', 'kazeraikou', 'names-and-backstories']),
    ('Fighting', 'How fights work, and how to win them.', ['break-and-combos', 'jutsu-chains-and-solo-combos', 'elemental-combos', 'stances-and-squads', 'tactical-sight', 'ninja-tool-kit', 'shinobi-weapons', 'summons', 'contract-bonds', 'creatures-and-undead', 'visual-effects']),
    ('The world', 'Villages, missions and the people in them.', ['factions', 'world', 'diplomacy', 'living-world', 'live-squad-missions', 'fame-bingo-book-and-rivals', 'reputation-duels-and-intel', 'storytellers']),
    ('Village and crafting', 'Building your hidden village.', ['crafting', 'seals', 'gear', 'professions', 'puppetry', 'ninja-research', 'rituals', 'ideology', 'stronghold-rooms']),
    ('More', '', ['for-modders', 'update-notes']),
]
GUIDE_NEW = {'stances-and-squads', 'bloodlines', 'mounts-and-flying', 'tactical-sight', 'puppetry', 'custom-mangekyou', 'impact-l-stats', 'saves-and-armour-points', 'the-academy', 'training-points', 'tree-scrolls'}
REFERENCE = [('trees/index.html', 'Technique trees'), ('items.html', 'Items and gear'), ('seals.html', 'Seals'), ('creatures.html', 'Creatures'),
             ('plants.html', 'Plants'), ('factions.html', 'Factions')]
def _guide_titles():
    out = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides', '*.md'))):
        n = re.sub(r'^\d+-', '', os.path.basename(f)[:-3]); out[n] = open(f, encoding='utf-8').readline().lstrip('# ').strip()
    return out
GUIDE_TITLES = _guide_titles()
_grouped = {n for _, _, l in GUIDE_GROUPS for n in l}
_left = [n for n in GUIDE_TITLES if n not in _grouped]
if _left: GUIDE_GROUPS[-1][2][:0] = _left          # a new guide nobody grouped yet still shows, under More
GUIDE_GROUP_OF = {n: g for g, _, l in GUIDE_GROUPS for n in l}

def rail(up, path):
    h = '<details class="railbox" open><summary>Browse the wiki</summary>'
    for g, _, l in GUIDE_GROUPS:
        h += f'<h4>{E(g)}</h4>'
        for n in l:
            if n not in GUIDE_TITLES: continue
            hp = f'guides/{n}.html'
            h += f'<a href="{up}{hp}"{" class=on aria-current=page" if hp == path else ""}>{E(GUIDE_TITLES[n])}{" <span class=new>NEW</span>" if n in GUIDE_NEW else ""}</a>'
    h += '<h4>Reference</h4>' + ''.join(f'<a href="{up}{hp}"{" class=on aria-current=page" if hp == path else ""}>{E(l)}</a>' for hp, l in REFERENCE)
    return '<nav class="rail" aria-label="All pages">' + h + '</details></nav>'


def cd_text(ticks):
    # the technique window shows cooldowns as in-game time (GenDate.ToStringTicksToPeriod): seconds under an hour, then hours, then days
    t = int(ticks or 0)
    if t <= 0: return 'none'
    if t < 2500: s = t / 60.0; return (f'{s:.1f}'.rstrip('0').rstrip('.') if s < 10 else f'{s:.0f}') + ' s'
    if t < 60000: h = t / 2500.0; return (f'{h:.1f}'.rstrip('0').rstrip('.')) + (' hour' if abs(h - 1) < 0.05 else ' hours')
    d = t / 60000.0; return (f'{d:.1f}'.rstrip('0').rstrip('.')) + (' day' if abs(d - 1) < 0.05 else ' days')

def fmt(x):
    return f'{x:.0f}' if abs(x - round(x)) < 0.01 else f'{x:.1f}'

def sec(title, body, count=None, open_=False, sid=None, cls='sec'):
    c = f' <small>{E(str(count))}</small>' if count is not None else ''
    return f'<details class="{cls}"{" open" if open_ else ""}{" id=" + chr(34) + sid + chr(34) if sid else ""}><summary><span class="st">{E(title)}</span>{c}</summary><div class="body">{body}</div></details>'

def toolbar(ph='Filter this page'):
    return f'<div class="toolbar"><input type="search" placeholder="{E(ph)}" aria-label="{E(ph)}" autocomplete="off"><button type="button" data-act="open">Expand all</button><button type="button" data-act="close">Collapse all</button><span class="count" aria-live="polite"></span></div>'

def seals_r(ranks):
    return '<span class="seals-r" aria-label="ranks ' + E(' '.join(ranks)) + '">' + ''.join(f'<span class="seal">{E(r)}</span>' for r in ranks) + '</span>' if ranks else ''

def page(path, title, body, depth=None, desc='', with_rail=True):
    depth = path.count('/') if depth is None else depth
    up = '../' * depth
    puppet_css = f'<link rel="stylesheet" href="{up}assets/puppetry.css?v={ASSET_V}">' if path == 'guides/puppetry.html' else ''
    puppet_js = f'<script src="{up}assets/puppetry.js?v={ASSET_V}"></script>' if path == 'guides/puppetry.html' else ''
    top = 'guides/index.html' if path.startswith('guides/') and path != 'guides/update-notes.html' else 'trees/index.html' if path.startswith('trees/') else \
          'world.html' if path in ('creatures.html', 'plants.html', 'factions.html') else 'items.html' if path == 'seals.html' else path
    nav = ''.join(f'<a href="{up}{h}"{" class=on" if h == top else ""}>{E(l)}</a>' for h, l in NAV)
    body = f'<div class="layout">{rail(up, path)}<div class="content">{body}</div></div>' if with_rail else body
    doc = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} · NFRP World</title><meta name="description" content="{E(desc or title)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@600;700&display=swap">
<link rel="stylesheet" href="{up}assets/style.css?v={ASSET_V}"><link rel="stylesheet" href="{up}assets/mock.css?v={ASSET_V}"><link rel="icon" href="{up}assets/icon.png">
{puppet_css}</head><body>
<header><div class="hin"><a class="brand" href="{up}index.html"><img src="{up}assets/icon.png" alt=""><span>NFRP World</span></a>
<nav>{nav}</nav>
<div class="search"><input id="q" type="search" placeholder="Search techniques, guides, items…" autocomplete="off" aria-label="Search"><kbd>/</kbd><div id="hits"></div></div>
</div></header>
<main{" class=wide" if with_rail else ""}>{body}</main>
<footer>NFRP World is a RimWorld mod by Cassie, an add-on for World of Naruto and Taran Magic Framework. Technique and clan material from the Naruto Forum Role-play (NFRP) community archive. The Kazeraikou clan was created by Marii from NFRP and is used with her permission. This wiki is generated from the mod's files.</footer>
<script>window.ROOT="{up}";</script><script src="{up}assets/search.js?v={ASSET_V}"></script><script src="{up}assets/mock.js?v={ASSET_V}"></script>
{puppet_js}</body></html>'''
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(doc)

def icon(path, up, cls='ic', tree=False):
    i = img(path, tree)
    return f'<img class="{cls}" src="{up}img/{E(i)}" alt="" loading="lazy">' if i else f'<span class="{cls} blank"></span>'

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

index = []   # search index: [label, kind, url, extra]

# ───────────────────────────── trees
def tech_card(dn, up, url_tree):
    a = abilities[dn]
    label = a.findtext('label') or dn
    ti = [x for x in (tier_info(li.text) for li in a.findall('abilityTiers/li')) if x]
    rk = [t['rank'] for t in ti if t['rank']]
    passive = a.findtext('abilityClass') in ('NFRPKedoin.HomunculusMastery', 'NFRPKedoin.MawMastery') or (
        ti and all(t['kind'] == 'passive' for t in ti))
    def chakra(t):
        if t['kind'] == 'passive': return '–'
        parts = []
        if t['cost']: parts.append(fmt(t['cost']))
        if t['drain']: parts.append(f"{-t['drain'] * 60:.2f}/s while on")
        return ' + '.join(parts) or '0'
    if not passive:
        rows = ''.join(f'<tr><td>{seals_r([t["rank"]]) if t["rank"] else "–"}</td><td>{E(chakra(t))}</td><td>{E(cd_text(t["cd"]) if t["kind"] != "passive" else "–")}</td><td>{E(tp_text(t["rank"], t.get("tp", 0)))}</td></tr>' for t in ti)
        rows = f'<div class="tw"><table class="tiers"><tr><th>Rank</th><th>Chakra</th><th>Cooldown</th><th>Training Points</th></tr>{rows}</table></div>'
        costs = [t['cost'] for t in ti if t['cost'] and t['kind'] != 'passive']
        drains = [-t['drain'] * 60 for t in ti if t['drain']]
        if costs: short = 'Chakra ' + (fmt(min(costs)) if min(costs) == max(costs) else f'{fmt(min(costs))} to {fmt(max(costs))}')
        elif drains: short = f'Drains {min(drains):.2f} to {max(drains):.2f} chakra a second' if min(drains) != max(drains) else f'Drains {drains[0]:.2f} chakra a second'
        else: short = 'No chakra cost'
    else:
        rows = '<p class="meta">Passive: always on once learned. Training Points: ' + ', '.join(f'{t["rank"] or "–"} {tp_text(t["rank"], t.get("tp", 0))}' for t in ti) + '.</p>'
        short = 'Passive'
    kinds = sorted({KIND_TEXT.get(t['kind'], '') for t in ti if t['kind']} - {''})
    reqs = sorted({t['req'] for t in ti if t['req']})
    prereqs = prereq_text(dn)
    if dn.startswith('NF_Kedo') and len(a.findall('abilityTiers/li')) > 0:
        first_tier = tiers.get(a.findtext('abilityTiers/li'))
        if first_tier is not None:
            for item in first_tier.findall('acquireRequirement/requiredMinimumAbilityLevels/*'):
                name = ab_name(item.tag)
                needed = int(item.text)
                other = abilities.get(item.tag)
                if needed > 0 and other is not None:
                    path = other.findall('abilityTiers/li')
                    if needed < len(path) and (rank := tier_info(path[needed].text)) and rank['rank']:
                        name += f' ({rank["rank"]})'
                if name not in prereqs:
                    prereqs.append(name)
    tags = ''.join(f'<span class="tag">{E(k)}</span>' for k in kinds) + ''.join(f'<span class="tag req">Needs {E(r)}</span>' for r in reqs) + ''.join(f'<span class="tag req">Needs {E(p)} first</span>' for p in prereqs)
    index.append([label, 'Technique', url_tree + '#' + slug(dn), '/'.join(rk)])
    desc = a.findtext('description') or ''
    return f'''<details class="card unit" id="{slug(dn)}"><summary>{icon(a.findtext('uiSkillIcon'), up)}<div class="sum"><h3>{E(label)} {seals_r(rk)}</h3><p class="line">{E(short)}. {E(desc)}</p></div></summary>
<div class="body"><p>{E(desc)}</p><div class="tags">{tags}</div>{rows}</div></details>'''

COST_NOTE = ('<p class="note">Catalog reviewed through u706 on 4 December 2026. Cards show authored XML values; runtime progression can grant entry techniques or masteries for free, change repeat-training prices, or add restrictions. Read the in-game explanation before buying. Chakra is the technique\'s base cost, the number in its def. In play it is multiplied by the pawn\'s '
             '<b>chakra energy usage multiplier</b>, which traits (chakra artificer 90%, volatile conduit 110%), World of Naruto genes and jutsu enhancements change, '
             'so the technique window can show a slightly different number for each ninja. Cooldowns are in-game time, as the technique window shows them, '
             'and the pawn\'s cooldown stat shortens or lengthens them. World of Naruto gives every ninja a base of 100 maximum chakra; genes and traits change it.</p>')

tree_list = {}
for tdn, t in trees.items():
    if tdn not in by_tree: continue
    tree_list.setdefault(group_of(tdn), []).append(tdn)

for g in GROUPS:
    for tdn in sorted(tree_list.get(g, []), key=lambda x: trees[x].findtext('label') or x):
        t = trees[tdn]; path = f'trees/{slug(tdn)}.html'; up = '../'
        # Cassie, 29 Oct: sorted by rank, lowest first (E, D, C, B, A, S), then as the tree lays them out
        def _rk(d):
            rs = [t['rank'] for t in (tier_info(li.text) for li in abilities[d].findall('abilityTiers/li')) if t and t.get('rank')]
            return min(('EDCBAS'.index(r) for r in rs if r in 'EDCBAS'), default=9)
        techs = sorted(by_tree[tdn], key=lambda d: (_rk(d), pos(abilities[d])))
        gate = tree_gate(t)
        open_t = (t.findtext('unlockedByDefault') or '').lower() == 'true'
        if not gate:
            gl = set()
            for d in techs:
                for li in abilities[d].findall('abilityTiers/li'):
                    ti_ = tier_info(li.text)
                    if ti_: gl |= set(ti_['genes'])
            if gl: gate = 'Needs the ' + ' or '.join(gene_label(g) for g in sorted(gl)) + ' gene.'
        note = NOTE.get(tdn) or gate or ('Open to every ninja. How high a ninja can go depends on their ninja build.' if open_t else 'Learned from technique scrolls, mission rewards, written scrolls and scroll merchants; some NPC ninja know it. It counts toward the ninja build like other trees.' if tdn.startswith('NF_Arch') else 'Unlocks through World of Naruto\'s own trees, a gene, a build choice or a profession.')
        bg = img(t.findtext('backgroundTexPath'), True)
        hero = f'<img class="treebg" src="{up}img/{E(bg)}" alt="">' if bg else ''
        extra = f'<p><a href="../guides/bloodlines.html#{slug("Kedōin in RimWorld")}">Kedōin gameplay guide</a></p>' if tdn == 'NF_ClanKedoin' else ''
        body = f'''<div class="hero tree">{hero}<div><p class="crumb"><a href="../index.html">Home</a> › <a href="index.html">Techniques</a> › <a href="index.html#{slug(g)}">{E(g)}</a></p>
<h1>{E(t.findtext('label'))}</h1><p class="lead">{len(techs)} techniques in the {E(tree_class.get(tdn, '').replace('WN_', '') or 'class')} tab.</p><p>{E(note)}</p></div></div>
{extra}{toolbar('Filter techniques')}<section class="techs">{''.join(tech_card(d, up, path) for d in techs)}</section>{COST_NOTE}'''
        page(path, t.findtext('label'), body, desc=f'{t.findtext("label")}: all {len(techs)} techniques of the NFRP World tree.')
        index.append([t.findtext('label'), 'Tree', path, g])

cards = ''; chips = []
for g in GROUPS:
    lst = sorted(tree_list.get(g, []), key=lambda x: trees[x].findtext('label') or x)
    if not lst: continue
    inner = '<div class="grid trees">'
    for tdn in lst:
        t = trees[tdn]; bg = img(t.findtext('backgroundTexPath'), True)
        inner += f'<a class="treecard unit" href="{slug(tdn)}.html">{"<img src=../img/" + E(bg) + " alt=\"\" loading=lazy>" if bg else "<span class=blank></span>"}<b>{E(t.findtext("label"))}</b><small>{len(by_tree[tdn])} techniques</small></a>'
    inner += '</div>'
    cards += f'<div data-group="{slug(g)}">' + sec(g, inner, f'{len(lst)} trees', True, slug(g)) + '</div>'
    chips.append((slug(g), g, len(lst)))
ntech = sum(len(by_tree[t]) for g in tree_list.values() for t in g)
chipbar = '<div class="chips" data-filter role="group" aria-label="Show trees of one kind"><button type="button" class="chip on" data-k="all">All ' + str(sum(c for _, _, c in chips)) + '</button>' + ''.join(f'<button type="button" class="chip" data-k="{k}">{E(g)} {c}</button>' for k, g, c in chips) + '</div>'
page('trees/index.html', 'Technique trees', f'<p class="crumb"><a href="../index.html">Home</a> › Techniques</p><h1>Technique trees</h1><p class="lead">{sum(len(v) for v in tree_list.values())} trees and {ntech:,} techniques, read straight from the mod.</p>{chipbar}{toolbar('Filter trees')}{cards}')

# ───────────────────────────── items
ITEM_GROUPS = [('Brews, pills and drugs', ('MakeableDrugBase', 'DrugPillBase', 'DrugBase')), ('Bombs and grenades', ('BaseMakeableGrenade',)),
               ('Apparel and gear', ('Apparel', 'Headgear', 'Armor')), ('Weapons and instruments', ('BaseWeapon', 'BaseMelee', 'BaseHumanMakeableGun', 'Weapon')),
               ('Workbenches and buildings', ('BenchBase', 'BuildingBase', 'Building', 'DoorBase', 'StorageShelfBase', 'TableGatherSpotBase', 'FurnitureBase', 'FurnitureWithQualityBase', 'AnimalBedFurnitureBase')), ('Other items', ('ResourceBase', 'ResourceVerbBase', 'BodyPartBase', 'OrganicProductBase', 'MealBase'))]
items = {g: [] for g, _ in ITEM_GROUPS}
for dn, t in things.items():
    par = t.get('ParentName') or ''
    if dn.startswith('NF_SealItem_') or not t.findtext('description') or not t.findtext('label'): continue
    if any(x in par for x in ('Projectile', 'Ethereal', 'Shield', 'TMF_', 'Mote', 'AnimalThingBase', 'Blueprint')): continue
    for g, keys in ITEM_GROUPS:
        if any(k in par for k in keys) or (g == 'Apparel and gear' and t.find('apparel') is not None) or (g == 'Weapons and instruments' and (t.find('verbs') is not None or t.find('tools') is not None) and t.find('race') is None):
            items[g].append(dn); break
body = '<h1>Items</h1><p class="lead">Everything the mod adds that you can hold, wear, drink, throw or build. Seals have <a href="seals.html">their own page</a>.</p>' + toolbar('Filter items')
for g, _ in ITEM_GROUPS:
    if not items[g]: continue
    inner = '<div class="grid items">'
    for dn in sorted(items[g], key=lambda d: things[d].findtext('label').lower()):
        t = things[dn]
        tex = t.findtext('graphicData/texPath') or ''
        ic = img(tex) or img(tex + '_south') or img(tex + '/' + tex.split('/')[-1]) or img(t.findtext('uiIconPath'))
        name_icon(t.findtext('label'), ic, 0)
        if ':' in (t.findtext('label') or ''): name_icon(t.findtext('label').split(':', 1)[1], ic, 3)   # "forbidden scroll: Rasengan" also answers to "Rasengan"
        if (t.findtext('label') or '').startswith('contract scroll: '): name_icon(t.findtext('label')[17:].rstrip('s') + ' contract', ic, 3)   # "toad contract"
        icimg = f'<img class="ic" src="img/{E(ic)}" alt="" loading="lazy">' if ic else '<span class="ic blank"></span>'
        wg = t.findtext('apparel/wornGraphicPath')
        if wg:
            wi = img(wg + '_Male_south') or img(wg + '_south')
            if wi: icimg += f'<img class="ic worn" src="img/{E(wi)}" alt="worn" title="Worn look" loading="lazy">'
        inner += f'<article class="item unit" id="{slug(dn)}">{icimg}<div><h3>{E(t.findtext("label").capitalize())}</h3><p>{E(t.findtext("description"))}</p>{('<small class="res">Research: ' + E(', '.join(research_of(t))) + '</small>') if research_of(t) else ''}</div></article>'
        index.append([t.findtext('label'), 'Item', 'items.html#' + slug(dn), g])
    inner += '</div>'
    body += sec(g, inner, len(items[g]), False, slug(g))
page('items.html', 'Items', '<p class="crumb"><a href="index.html">Home</a> › Items &amp; gear</p>' + body)

# ───────────────────────────── seals
def seal_line(s):
    out = []
    for m in s.findall('statOffsets/*'):
        v = float(m.text or 0); nm = re.sub(r'(?<!^)([A-Z])', r' \1', m.tag).lower().replace('_', ' ')
        out.append(nm + ' ' + ('+' if v > 0 else '') + (m.text or ''))
    for k, lab in (('extraDamageDef', 'extra damage'), ('hediff', 'applies'), ('hitMental', 'can cause'), ('reactDamageDef', 'hurts melee attackers with'), ('wornHediff', 'worn effect')):
        if s.findtext(k): out.append(f'{lab}: {s.findtext(k)}')
    if s.find('resist') is not None: out.append('resists ' + ', '.join(li.text for li in s.findall('resist/li')))
    if s.findtext('storeJutsu') == 'true': out.append('stores a technique')
    if s.findtext('technique'): out.append('made with the ' + (abilities.get(s.findtext('technique')).findtext('label') if abilities.get(s.findtext('technique')) is not None else s.findtext('technique')) + ' technique')
    return '; '.join(out)
body = '''<h1>Enchantment seals</h1><p class="lead">Seals are inked at a crafting spot, tailoring bench or scribe desk and pressed into gear. Weapon seals act on every hit; armour seals help the wearer.</p>
<p>Gear has 1 seal slot, 2 at excellent or masterwork and 3 at legendary. A new seal goes on at C rank at most and then rises one rank at a time. Inscribing needs a minimum ninjutsu level (D 1, C 4, B 8, A 12, S 16); every level above it makes the seal stronger. Seals marked with a technique can only be made by an artisan who knows it (Equipment enhancing tree).</p>
<p>D-rank seals need no research. Higher ranks are unlocked on the ninja research tab: C rank by <b>scribe arts</b>, B rank by <b>sealing arts</b>, A rank by <b>high sealing</b> and S rank by <b>supreme sealing</b>. See <a href="guides/ninja-research.html">Ninja research</a>.</p>'''
body += toolbar('Filter seals')
for fw, title in (('true', 'Weapon seals'), ('false', 'Armour seals')):
    lst = sorted([s for s in seals.values() if (s.findtext('forWeapon') or 'true') == fw], key=lambda s: s.findtext('label').lower())
    inner = '<div class="tw"><table class="seals"><tr><th></th><th>Seal</th><th>Ranks</th><th>What it does</th></tr>'
    for s in lst:
        name = s.findtext('defName')[8:]
        lo, hi = int(s.findtext('minRank') or 0), int(s.findtext('maxRank') or 3)
        ic = img(f'NFRP/Seals/{name}_{RANKS[lo]}')
        inner += f'<tr class="unit" id="{slug(name)}"><td>{"<img class=sic src=img/" + E(ic) + " alt=\"\" loading=lazy>" if ic else ""}</td><td><b>{E(s.findtext("label").capitalize())}</b></td><td>{seals_r(list(RANKS[lo:hi + 1]))}</td><td>{E(s.findtext("description"))}<br><small>{E(seal_line(s))}</small></td></tr>'
        index.append([s.findtext('label') + ' seal', 'Seal', 'seals.html#' + slug(name), RANKS[lo] + '–' + RANKS[hi]])
    inner += '</table></div>'
    body += sec(title, inner, len(lst), False, slug(title))
page('seals.html', 'Enchantment seals', '<p class="crumb"><a href="index.html">Home</a> › <a href="items.html">Items &amp; gear</a> › Seals</p>' + body)


ARTS = {}
# creature arts (u53 beast arts): kept in the repo since 30 Oct; before, the generator read a file from an old session's outputs
# and a rebuild anywhere else silently dropped every creature's arts. A missing file is now an error, not an empty section.
_arts_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beastarts_wiki.json')
for _x in json.load(open(_arts_json, encoding='utf-8')): ARTS[_x['defName']] = _x['arts']
FLYERS = set()
for dn_, t_ in things.items():
    if any((e.get('Class') or '') == 'CassieNFRP.NFFlyingMount' for e in t_.iter()): FLYERS.add(dn_)
for f in glob.glob(os.path.join(SRC, 'Patches', '*.xml')):
    for op in ET.parse(f).getroot().iter('Operation'):
        if 'NFFlyingMount' in ET.tostring(op, encoding='unicode'):
            FLYERS.update(re.findall(r'defName="([^"]+)"', op.findtext('xpath') or ''))
def nice_biome(b): return re.sub(r'(?<!^)([A-Z])', r' \1', b).lower().replace('_', ' ')
def creature_roles(dn, t):
    r = t.find('race')
    if r is None: return ''
    tags = []
    if dn.startswith('NF_Undead_'): tags.append('undead')
    tr = r.findtext('trainability') or ''
    wild = float(t.findtext('statBases/Wildness') or 0.5)
    if not dn.startswith('NF_Undead_') and r.findtext('intelligence') != 'Humanlike' and wild < 0.98: tags.append('tameable')
    comps = [c.get('Class') or '' for c in t.findall('comps/li')]
    size = float(r.findtext('baseBodySize') or 1)
    cls = [(e.get('Class') or '') for e in t.iter()]
    if 'tameable' in tags and 'GiddyUp.NotMountable' not in cls and (size > 1.2 or 'GiddyUp.Mountable' in cls): tags.append('rideable (Giddy-Up)')
    if dn in FLYERS: tags.append('flying mount')
    if r.findtext('packAnimal') == 'true': tags.append('pack animal')
    if any('Milkable' in c for c in comps): tags.append('milk')
    if any('Shearable' in c for c in comps): tags.append('wool')
    if any('EggLayer' in c for c in comps): tags.append('eggs')
    if r.findtext('predator') == 'true': tags.append('predator')
    if r.findtext('herdAnimal') == 'true': tags.append('herds')
    bio = [nice_biome(b.tag) for b in r.findall('wildBiomes/*')]
    out = ''
    if tags: out += '<b>' + E(', '.join(tags)) + '</b>'
    if bio: out += (' · ' if out else '') + 'wild in ' + E(', '.join(bio))
    res = f'<p class="meta"><small>{out}</small></p>' if out else ''
    arts = ARTS.get(dn)
    if arts:
        res += '<details class="arts"><summary>Creature arts (' + str(len(arts)) + ')</summary><ul>' + ''.join(
            f'<li><b>{E(a["label"])}</b>{(" · " + E(a["element"])) if a.get("element") else ""} · {a["cooldownSeconds"]} s cooldown<br><small>{E(a["desc"])}</small></li>' for a in arts) + '</ul></details>'
    return res

# ───────────────────────────── creatures (summons)
CRE_GROUPS = ['Legendary beasts', 'Predators', 'Mounts, pack and farm animals', 'Other wildlife', 'Undead', 'Summons, golems and companions']
CRE_NOTE = {'Legendary beasts': 'Rare monsters with their own special attacks.', 'Undead': 'Never tame. They come with the restless-dead night event and some ruins.',
            'Summons, golems and companions': 'Called by techniques and contracts, never found wild.'}
def cre_group(dn, t):
    r = t.find('race'); comps = [c.get('Class') or '' for c in t.findall('comps/li')]
    if dn.startswith('NF_Undead_'): return 'Undead'
    if not r.findall('wildBiomes/*'): return 'Summons, golems and companions'
    if any('NFCreature' in c for c in comps): return 'Legendary beasts'
    if r.findtext('predator') == 'true': return 'Predators'
    if r.findtext('packAnimal') == 'true' or any(k in c for c in comps for k in ('Milkable', 'Shearable', 'EggLayer')) or float(t.findtext('statBases/Wildness') or 1) <= 0.6: return 'Mounts, pack and farm animals'
    return 'Other wildlife'
cre = {g: [] for g in CRE_GROUPS}
for dn, t in sorted(things.items(), key=lambda kv: (kv[1].findtext('label') or '')):
    if (t.get('ParentName') or '') != 'AnimalThingBase' or not t.findtext('description'): continue
    kind = T('PawnKindDef').get(dn)
    tex = kind.findtext('lifeStages/li/bodyGraphicData/texPath') if kind is not None else None
    ic = img((tex or '') + '_south') or img((tex or '') + '_east')
    name_icon(t.findtext('label'), ic, 1)
    icimg = f'<img class="ic big" src="img/{E(ic)}" alt="" loading="lazy">' if ic else '<span class="ic big blank"></span>'
    cre[cre_group(dn, t)].append(f'<article class="item unit" id="{slug(dn)}">{icimg}<div><h3>{E((t.findtext("label") or dn).capitalize())}</h3><p>{E(t.findtext("description"))}</p>{creature_roles(dn, t)}</div></article>')
    index.append([t.findtext('label'), 'Creature', 'creatures.html#' + slug(dn), cre_group(dn, t)])
ncre = sum(len(v) for v in cre.values())
body = f'<h1>Creatures</h1><p class="lead">{ncre} wild animals and monsters, undead, summons, golems and companions. Roles and the biomes each one lives in are listed under its description.</p>' + toolbar('Filter creatures')
for g in CRE_GROUPS:
    if cre[g]: body += sec(g, (f'<p class="meta">{E(CRE_NOTE[g])}</p>' if g in CRE_NOTE else '') + '<div class="grid items">' + ''.join(cre[g]) + '</div>', len(cre[g]), False, slug(g))
page('creatures.html', 'Creatures', '<p class="crumb"><a href="index.html">Home</a> › <a href="world.html">World</a> › Creatures</p>' + body)


# ───────────────────────────── plants
wild_in = {}
for f in glob.glob(os.path.join(SRC, 'Patches', '*.xml')):
    try: root = ET.parse(f).getroot()
    except ET.ParseError: continue
    for op in root.iter('Operation'):
        m = re.search(r'BiomeDef\[defName="([^"]+)"\]/wildPlants', op.findtext('xpath') or '')
        if not m: continue
        for v in op.iter('value'):
            for c in v:
                if c.tag.startswith('NF_Plant_'): wild_in.setdefault(c.tag, set()).add(m.group(1))
recipes = T('RecipeDef')
def uses_of(item):
    out = []
    for rd, r in recipes.items():
        names = [li.text for li in r.findall('ingredients/li/filter/thingDefs/li')] + [li.text for li in r.findall('fixedIngredientFilter/thingDefs/li')]
        if item in names:
            prod = [c.tag for c in r.findall('products/*')]
            lab = ', '.join((things[p].findtext('label') if p in things else re.sub(r'(?<!^)([A-Z])', r' \1', p).lower()) for p in prod) or (r.findtext('label') or rd)
            out.append(lab)
    return sorted(set(out))
plist = sorted([dn for dn, t in things.items() if dn.startswith(('NF_Plant_', 'NF_SaddiliaTree')) and t.find('plant') is not None], key=lambda d: (things[d].findtext('label') or d).lower())
PL_GROUPS = ['Medicinal herbs and alchemy ingredients', 'Poisonous plants', 'Food crops', 'Flowers', 'Trees']
pl_cards = {g: [] for g in PL_GROUPS}
for dn in plist:
    t = things[dn]; pl = t.find('plant')
    tex = t.findtext('graphicData/texPath') or ''
    ic = img(tex) or img(tex + '_a')
    name_icon(t.findtext('label'), ic, 1)
    icimg = f'<img class="ic big" src="img/{E(ic)}" alt="" loading="lazy">' if ic else '<span class="ic big blank"></span>'
    tree = (t.get('ParentName') or '').startswith('Tree') or pl.findtext('treeCategory') or 'Tree' in (t.get('ParentName') or '')
    sow = pl.find('sowTags') is not None
    facts = []
    facts.append('tree' if tree else 'plant')
    facts.append(f'sowable at growing skill {pl.findtext("sowMinSkill") or 0}' if sow else 'found wild or planted from a nut at Plants 18' if dn == 'NF_SaddiliaTree' else 'wild only')
    if pl.findtext('growDays'): facts.append(f'grows in {pl.findtext("growDays")} days')
    hv = pl.findtext('harvestedThingDef')
    extra = ''
    if hv:
        hl = things[hv].findtext('label') if hv in things else hv
        facts.append(f'yields {pl.findtext("harvestYield") or "?"} {hl}')
        u = uses_of(hv)
        if u: extra += '<br>Used for: ' + E(', '.join(u))
        if hv in things and hv != dn and things[hv].findtext('description') and not things[hv].findtext('description').startswith(t.findtext('description') or '~'):
            extra += '<br>' + E(hl.capitalize()) + ': ' + E(things[hv].findtext('description'))
    bio = sorted(nice_biome(b) for b in wild_in.get(dn, ()))
    if bio: extra += '<br>Grows wild in: ' + E(', '.join(bio))
    d = (t.findtext('description') or '').lower()
    g = 'Trees' if tree else 'Flowers' if not hv else 'Food crops' if hv.startswith('NF_Raw') else 'Poisonous plants' if any(k in d for k in ('poison', 'toxic', 'deadly', 'venom', 'lethal')) else 'Medicinal herbs and alchemy ingredients'
    pl_cards[g].append(f'<article class="item unit" id="{slug(dn)}">{icimg}<div><h3>{E((t.findtext("label") or dn).capitalize())}</h3><p>{E(t.findtext("description"))}</p><p class="meta"><small><b>{E(", ".join(facts).capitalize())}</b>{extra}</small></p></div></article>')
    index.append([t.findtext('label'), 'Plant', 'plants.html#' + slug(dn), g])
body = f'<h1>Plants</h1><p class="lead">{len(plist)} plants: medicinal herbs, poisons, alchemy ingredients, crops, flowers and trees. Sowable ones appear in a growing zone\'s plant list once a grower has the skill shown.</p>' + toolbar('Filter plants')
for g in PL_GROUPS:
    if pl_cards[g]: body += sec(g, '<div class="grid items">' + ''.join(pl_cards[g]) + '</div>', len(pl_cards[g]), False, slug(g))
page('plants.html', 'Plants', '<p class="crumb"><a href="index.html">Home</a> › <a href="world.html">World</a> › Plants</p>' + body)

# ───────────────────────────── factions
fcards = ''
for dn, f in sorted(T('FactionDef').items(), key=lambda kv: kv[1].findtext('label') or ''):
    ic = img(f.findtext('factionIconPath'))
    name_icon(f.findtext('label'), ic, 1)
    icimg = f'<img class="ic big" src="img/{E(ic)}" alt="" loading="lazy">' if ic else '<span class="ic big blank"></span>'
    fcards += f'<article class="item unit" id="{slug(dn)}">{icimg}<div><h3>{E((f.findtext("label") or dn))}</h3><p>{E(f.findtext("description"))}</p></div></article>'
    index.append([f.findtext('label'), 'Faction', 'factions.html#' + slug(dn), ''])
body = ('<h1>Factions</h1><p class="lead">Hidden villages, a criminal syndicate, an order of witch-hunters and three feudal houses.</p>' +
        sec('All factions', '<div class="grid items">' + fcards + '</div>', len(T('FactionDef')), True, 'all') +
        '<p>See the <a href="guides/factions.html">factions and missions guide</a> for the war, the one-year truce and ranked missions, and <a href="guides/diplomacy.html">diplomacy</a> for joining a village.</p>')
page('factions.html', 'Factions', '<p class="crumb"><a href="index.html">Home</a> › <a href="world.html">World</a> › Factions</p>' + body)

# ───────────────────────────── guides (hand-written, markdown-lite in guides/*.md)
SOON = 'Coming in the next update.'
GUIDE_SLUGS = {re.sub(r'^\d+-', '', os.path.basename(f)[:-3]) for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'guides', '*.md'))}
def _techicons():
    for dn, a in abilities.items(): name_icon(a.findtext('label'), img(a.findtext('uiSkillIcon')), 2)
    for dn, g in T('GeneDef').items():   # clan genes: "Nara", "Ryuugan", "Crystal release"...
        name_icon(g.findtext('label'), img(g.findtext('iconPath')), 4)
        if (g.findtext('label') or '').lower().endswith(' clan'): name_icon(g.findtext('label')[:-5], img(g.findtext('iconPath')), 4)
def _bold(m, up):
    txt = m.group(1); k = _nkey(html.unescape(txt))
    hit = None
    for v in (k, k[:-1] if k.endswith('s') else None, k[4:] if k.startswith('the ') else None):
        if v and v in NAMEIC: hit = NAMEIC[v][0]; break
    return (f'<b><img class="gic" src="{up}img/{E(hit)}" width="22" height="22" alt="" loading="lazy">{txt}</b>' if hit else f'<b>{txt}</b>')
def inline(s, up):
    if not getattr(inline, 'ready', False): _techicons(); inline.ready = True
    s2 = E(s)
    s2 = re.sub(r'\*\*(.+?)\*\*', lambda m: _bold(m, up), s2)
    def _href(t):
        if t.startswith('http') or t.startswith('#'): return t
        while t.startswith('../'): t = t[3:]
        base = t.split('#')[0]
        if '/' not in base and base.endswith('.html') and base[:-5] in GUIDE_SLUGS: t = 'guides/' + t
        return up + t
    s2 = re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: f'<a href="{_href(m.group(2))}">{m.group(1)}</a>', s2)
    return s2

def md(text, up, sections=False):
    """markdown-lite: #, ##, ###, - lists (indented '  - ' for a second level), | pipe tables |, **bold**, [links](..).
    With sections=True every ## part becomes a collapsible section. A line that says exactly 'Coming in the next update.'
    becomes a badge; '@@mock name' embeds the clickable mockup mockups/name.html."""
    out, para, lst, tbl = [], [], [], []
    toc = []; in_sec = False
    def flush_list():
        nonlocal lst
        if not lst: return
        h = '<ul>'; open_sub = False
        for lvl, x in lst:
            if lvl == 0:
                if open_sub: h += '</ul></li>'; open_sub = False
                elif h != '<ul>': h += '</li>'
                h += ('<li class="icli">' if x.startswith('<b><img class="gic"') else '<li>') + x   # a list of named things: the icon sits in a column on the left
            else:
                if not open_sub: h += '<ul>'; open_sub = True
                h += '<li>' + x + '</li>'
        h += ('</ul></li>' if open_sub else '</li>') + '</ul>'
        out.append(h); lst = []
    def flush_table():
        nonlocal tbl
        if not tbl: return
        rows = [r for r in tbl if not re.fullmatch(r'\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?', r.strip())]
        cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
        h = '<div class="tw"><table class="gt">'
        for i, row in enumerate(cells):
            tag = 'th' if i == 0 else 'td'
            h += '<tr>' + ''.join(f'<{tag}>{inline(c, up)}</{tag}>' for c in row) + '</tr>'
        out.append(h + '</table></div>'); tbl = []
    def flush():
        nonlocal para
        if para: out.append('<p>' + ' '.join(para) + '</p>'); para = []
        flush_list(); flush_table()
    for line in text.splitlines():
        s = line.rstrip()
        if not s: flush(); continue
        if s.strip() == SOON: flush(); out.append('<p class="soon">Coming in the next update</p>'); continue
        if s.startswith('@@summary '):
            flush(); out.append('<div class="insum"><b>In short</b><p>' + inline(s[10:], up) + '</p></div>'); continue
        if s.startswith('@@mock '):
            # a clickable window mockup from mockups/<name>.html (every tab and page button works)
            flush(); mp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mockups', s[7:].strip() + '.html')
            out.append(open(mp, encoding='utf-8').read() if os.path.exists(mp) else f'<p class="meta">(mockup {E(s[7:])} missing)</p>'); continue
        if s.lstrip().startswith('|'):
            if para or lst: f_t = tbl; tbl = []; flush(); tbl = f_t
            tbl.append(s); continue
        elif tbl: flush_table()
        s2 = inline(s, up)
        if s.startswith('# '): flush(); out.append(f'<h1>{s2[2:]}</h1>')
        elif s.startswith('## '):
            flush()
            if sections:
                if in_sec: out.append('</div></details>')
                sid = slug(s[3:]); toc.append((sid, s2[3:]))
                out.append(f'<details class="sec gsec" open id="{sid}"><summary><span class="st">{s2[3:]}</span></summary><div class="body">'); in_sec = True
            else: out.append(f'<h2>{s2[3:]}</h2>')
        elif s.startswith('### '): flush(); out.append(f'<h3 id="{slug(s[4:])}">{s2[4:]}</h3>')
        elif s.startswith('- '):
            if para: out.append('<p>' + ' '.join(para) + '</p>'); para = []
            lst.append((0, s2[2:]))
        elif re.match(r'^\s{2,}- ', s) and lst: lst.append((1, inline(s.lstrip()[2:], up)))
        else:
            flush_list(); para.append(s2)
    flush()
    if in_sec: out.append('</div></details>')
    return ('\n'.join(out), toc) if sections else '\n'.join(out)

gdir = os.path.join(HERE, 'guides')
glist = []; gtext = {}
for f in sorted(glob.glob(os.path.join(gdir, '*.md'))):
    name = os.path.basename(f)[:-3]
    text = open(f, encoding='utf-8').read()
    title = text.splitlines()[0].lstrip('# ').strip()
    blurb = next((l for l in text.splitlines()[1:] if l.strip() and not l.lstrip().startswith(('#', '@@', '|', '- '))), '')
    blurb = re.sub(r'\[(.+?)\]\(.+?\)', r'\1', blurb).replace('**', '')
    glist.append((name[3:], title, blurb)); gtext[name[3:]] = text
GBLURB = {n: b for n, t, b in glist}
def short(t, n):
    # the first sentence if it fits, else cut at a word with an ellipsis
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    if m and len(m.group(1)) <= n: return m.group(1)
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
for n, title, blurb in glist:
    gbody, toc = md(gtext[n], '../', True)
    grp = GUIDE_GROUP_OF.get(n, 'More')
    peers = [x for x in next(l for g, _, l in GUIDE_GROUPS if g == grp) if x in GUIDE_TITLES]
    i = peers.index(n) if n in peers else -1
    prev_ = peers[i - 1] if i > 0 else None; next_ = peers[i + 1] if 0 <= i < len(peers) - 1 else None
    crumb = f'<p class="crumb"><a href="../index.html">Home</a> › <a href="index.html#{slug(grp)}">{E(grp)}</a> › {E(title)}</p>'
    pn = '<nav class="pn" aria-label="More in this group">' + \
         (f'<a href="{prev_}.html"><small>Previous in {E(grp)}</small>‹ {E(GUIDE_TITLES[prev_])}</a>' if prev_ else '<span></span>') + \
         (f'<a class="nx" href="{next_}.html"><small>Next in {E(grp)}</small>{E(GUIDE_TITLES[next_])} ›</a>' if next_ else '<span></span>') + '</nav>'
    aside = ''
    if len(toc) >= 2:
        bar = '<div class="toolbar"><button type="button" data-act="open">Expand all</button><button type="button" data-act="close">Collapse all</button></div>'
        gbody = gbody.replace('<details', bar + '<details', 1)
        aside = '<aside class="otp"><b>On this page</b>' + ''.join(f'<a href="#{sid}">{lab}</a>' for sid, lab in toc) + '</aside>'
    page(f'guides/{n}.html', title, f'<div class="gpage"><article class="guide">{crumb}{gbody}{pn}</article>{aside}</div>', desc=blurb[:160])
    index.append([title, 'Guide', f'guides/{n}.html', grp])
gi = '<p class="crumb"><a href="../index.html">Home</a> › Guides</p><h1>Guides</h1><p class="lead">' + str(len(glist)) + ' guides, grouped by what you are doing. New ones are marked.</p>'
for g, d, l in GUIDE_GROUPS:
    l = [x for x in l if x in GUIDE_TITLES]
    if not l: continue
    gi += f'<section class="group" id="{slug(g)}"><h2>{E(g)}</h2>' + (f'<p>{E(d)}</p>' if d else '') + '<div class="glist">' + \
          ''.join(f'<a href="{x}.html"><b>{E(GUIDE_TITLES[x])}{" <span class=new>NEW</span>" if x in GUIDE_NEW else ""}</b><small>{E(short(GBLURB.get(x, ""), 110))}</small></a>' for x in l) + '</div></section>'
page('guides/index.html', 'Guides', gi)
index.extend([
    ['Sneak and guard detection', 'Guide', 'guides/tactical-sight.html#passing-a-guard', 'Tactical Sight add-on'],
    ['Inuzuka scent tracking and Strong Nose', 'Guide', 'guides/tactical-sight.html#tracking-by-scent', 'Tactical Sight add-on'],
    ['Fog of war and vision cones', 'Guide', 'guides/tactical-sight.html#display-and-performance', 'Tactical Sight add-on'],
    ['Saddilia nuts', 'Guide', 'guides/crafting.html#saddilia', 'Permanent and temporary chakra from a rare tree'],
    ['Casting in a fight', 'Guide', 'guides/stances-and-squads.html#casting-in-a-fight', 'Ninja on a stance use techniques while attacking'],
    ['Auto combat', 'Guide', 'guides/stances-and-squads.html#auto-combat', 'Drafted ninja fight by themselves'],
    ['Graft bloodline', 'Guide', 'guides/bloodlines.html#taking-a-bloodline', 'Extracting and grafting bloodlines'],
    ['Shadow clone experience', 'Guide', 'guides/rare-arts-and-legendary-blades.html#what-a-shadow-clone-learns', 'What a clone learns goes to its maker'],
    ['Food pills', 'Guide', 'guides/crafting.html#food-pills-dango-and-onigiri', 'Travel food that tastes of nothing'],
    ['Wayfarer\'s ration', 'Guide', 'guides/crafting.html#wayfarer-s-ration', 'Light travel food that keeps without a freezer'],
    ['Earth Grudge Fear and heart masks', 'Guide', 'guides/bloodlines.html#earth-grudge-fear', 'Ritual of Wires, stolen hearts and mask pairs'],
    ['Inuzuka pack arts', 'Guide', 'guides/bloodlines.html#inuzuka-pack-arts', 'Canine companions, wolf forms and Four Legs stances'],
    ['Gentle Fist', 'Guide', 'guides/bloodlines.html#hyuuga-gentle-fist', 'Eight Trigrams palms and Twin Lion Fists'],
    ['Puppets on draft', 'Guide', 'guides/puppetry.html#puppets-on-draft', 'Puppets come out when the Puppeteer is drafted'],
    ['Chakra thread range', 'Guide', 'guides/puppetry.html#thread-range', 'How far puppets can go and when they fall'],
    ['Puppet workshop designer', 'Guide', 'guides/puppetry.html#designer', 'Frames, mechanisms and who can build them'],
    ['Human puppet preservation', 'Guide', 'guides/puppetry.html#human-puppets', 'Donors, signatures and unique cores'],
    ['Breeding market', 'Guide', 'guides/crafting.html#breeding-market', 'Buy and sell living animals, two-day restock'],
    ['Animal traits and genes', 'Guide', 'guides/crafting.html#breeding-market', 'Inspect breeding stock before purchase'],
    ['Puppet control', 'Guide', 'guides/puppetry.html#control-and-chakra', 'Orders, ammunition and control capacity'],
])

# ───────────────────────────── world hub
def _count(path, pat='class="item unit"'):
    try: return open(os.path.join(OUT, path), encoding='utf-8').read().count(pat)
    except Exception: return 0
wcards = [('factions.html', 'Factions', 'Hidden villages, orders and syndicates.', f'{_count("factions.html")} factions'),
          ('creatures.html', 'Creatures', 'Summons, beasts and undead, with what they do.', f'{_count("creatures.html")} creatures'),
          ('plants.html', 'Plants', 'Herbs, trees and what they grow into.', f'{_count("plants.html")} plants'),
          ('guides/storytellers.html', 'Storytellers', 'Hisame, Genkō and Kitsunebi.', '3 storytellers'),
          ('guides/living-world.html', 'Living world', 'Villages that remember, news, teams and diplomacy.', 'guide'),
          ('guides/live-squad-missions.html', 'Squad missions', 'Send squads out and follow the trip.', 'guide')]
page('world.html', 'World', '<p class="crumb"><a href="index.html">Home</a> › World</p><h1>World</h1><p class="lead">What your ninja meet out there: the factions, creatures and plants, and how the world moves around you.</p><div class="cats">' +
     ''.join(f'<a class="cat" href="{h}"><b>{E(t)}</b><small>{E(d)}</small><span class="n">{E(c)}</span></a>' for h, t, d, c in wcards) + '</div>')

# ───────────────────────────── home
home = open(os.path.join(HERE, 'home.md'), encoding='utf-8').read()
hl = home.splitlines()
pitch = next((l for l in hl[1:] if l.strip()), '')
rest = '\n'.join(l for l in hl[1:] if l.strip() and l != pitch)
ngd = len(glist)
stats = f'<div class="stats"><div><b>{ntech:,}</b>techniques</div><div><b>{sum(len(v) for v in tree_list.values())}</b>trees</div><div><b>{ngd}</b>guides</div><div><b>{len(seals)}</b>seals</div><div><b>{sum(len(v) for v in items.values())}</b>items</div></div>'
first = '<div class="firsthour"><h3>Your first hour</h3><ol><li><a href="guides/builds.html">Pick a build</a> for each ninja.</li><li><a href="guides/getting-started.html">Learn a first technique</a> from a scroll.</li><li><a href="guides/ranks.html">Train for the rank exam</a>.</li><li><a href="guides/live-squad-missions.html">Send a squad</a> on a D-rank mission.</li></ol></div>'
hero = f'<div class="hero home"><div><h1>NFRP World</h1><p class="lead">{inline(pitch, "")}</p>{md(rest, "")}<div class="btns"><a class="btn pri" href="guides/getting-started.html">Start playing</a><a class="btn" href="trees/index.html">Browse techniques</a><a class="btn" href="guides/update-notes.html">What changed</a></div></div>{first}</div>'
cat_desc = {'Start here': 'Install, first build, ranks, the windows.', 'Your ninja': 'Bloodlines, arts, the Eight Gates, signature techniques.',
            'Fighting': 'Breaks, combos, chains, stances, tools and weapons.', 'The world': 'Villages at war, missions, rivals, storytellers.',
            'Village and crafting': 'Benches, seals, research, rituals, rooms.'}
cats = '<div class="cats">' + ''.join(f'<a class="cat" href="guides/index.html#{slug(g)}"><b>{E(g)}</b><small>{E(cat_desc[g])}</small><span class="n">{len([x for x in l if x in GUIDE_TITLES])} guides</span></a>' for g, _, l in GUIDE_GROUPS if g in cat_desc) + \
       f'<a class="cat" href="trees/index.html"><b>Technique trees</b><small>Every clan, element and style, ranked D to S.</small><span class="n">{sum(len(v) for v in tree_list.values())} trees</span></a></div>'
news = ''
un = gtext.get('update-notes', '')
for m in list(re.finditer(r'^## (.+)$', un, re.M))[:3]:
    h = m.group(1); parts = h.split(':', 1)
    news += f'<a href="guides/update-notes.html#{slug(h)}"><span>{E(parts[0].replace("Updates ", "").replace("Update ", ""))}</span><div><b>{E((parts[1] if len(parts) > 1 else h).strip().capitalize())}</b></div></a>'
page('index.html', 'Home', hero + stats + '<h2>Find it by what you are doing</h2>' + cats + '<h2>Latest changes</h2><div class="news">' + news + '</div>', with_rail=False)

# ───────────────────────────── assets
os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
for f in ('style.css', 'search.js', 'mock.css', 'mock.js', 'puppetry.css', 'puppetry.js'): shutil.copy(os.path.join(HERE, f), os.path.join(OUT, 'assets', f))
shutil.copytree(os.path.join(HERE, 'puppetry-assets'), os.path.join(OUT, 'assets', 'puppetry'), dirs_exist_ok=True)
shutil.copytree(os.path.join(HERE, 'tactical-assets'), os.path.join(OUT, 'assets', 'tactical'), dirs_exist_ok=True)
shutil.copytree(os.path.join(HERE, 'market-assets'), os.path.join(OUT, 'assets', 'market'), dirs_exist_ok=True)
pv = os.path.join(SRC, 'About', 'Preview.png')
if os.path.exists(pv):
    from PIL import Image
    im = Image.open(pv).convert('RGB'); im.thumbnail((640, 360)); im.save(os.path.join(OUT, 'assets', 'preview.png'))
    im.thumbnail((64, 64)); im.save(os.path.join(OUT, 'assets', 'icon.png'))
json.dump(index, open(os.path.join(OUT, 'assets', 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# only the images the pages use
used = set()
for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
    used |= set(re.findall(r'img/([^"\s>]+\.(?:png|jpg))', open(f, encoding='utf-8').read()))
for u in used:
    s = os.path.join(SRC, 'img', html.unescape(u)); d = os.path.join(OUT, 'img', html.unescape(u))
    if os.path.exists(s): os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy(s, d)
open(os.path.join(OUT, '.nojekyll'), 'w').close()
print('pages:', len(glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True)), 'images:', len(used), 'index:', len(index))
