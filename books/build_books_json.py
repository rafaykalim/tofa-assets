"""Turn the book Markdown files into books/books.json for the store preview editor. Run: python books/build_books_json.py books > books/books.json"""
import json, re, sys, pathlib

ROOT = pathlib.Path(sys.argv[1])
LABEL = re.compile(r'^[*_]{1,2}(.+?)[*_]{0,2}:[*_]{1,2}\s*(.*)$')
SUB = re.compile(r'^\*\*((?:Pages? [\d–-]+[^*]*|Spread \([^)]*\)[^*]*|Text page[^*]*|Full page[^*]*|Page \d+ text[^*]*|Page \d+ \(text page\)[^*]*))\*\*\s*(.*)$')
PAGES = re.compile(r'[Pp]ages? (\d+)(?:\s*[–-]\s*(\d+))?|\((\d+)(?:\s*[–-]\s*(\d+))?\)')

def clean(s):
    s = re.sub(r'\*\*(.+?)\*\*', r'\1', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'\1', s)
    return s.strip()

def pages_of(label):
    m = PAGES.search(label)
    if not m: return None
    a = m.group(1) or m.group(3); b = m.group(2) or m.group(4)
    return [int(a), int(b)] if b else [int(a)]

def parse(path):
    lines = path.read_text(encoding='utf-8').splitlines()
    book = {'id': path.stem[3:], 'group': path.parent.name, 'title': clean(lines[0].lstrip('# ')), 'meta': '', 'summary': '', 'entries': [], 'appendix': [], 'style': '', 'cast': []}
    section = None; cur = None; mode = None; in_appendix = False; appendix_buf = None
    def new(label, kind):
        nonlocal cur, mode
        cur = {'label': clean(label), 'pages': pages_of(label), 'kind': kind, 'text': [], 'alts': [], 'prompts': [], 'notes': []}
        book['entries'].append(cur); mode = None
    for raw in lines[1:]:
        line = raw.rstrip()
        if line.startswith('**Audience:**') or line.startswith('**Ages:**'):
            book['meta'] = clean(line); continue
        if line.startswith('**Story in one line:**'):
            book['summary'] = clean(line.split(':**', 1)[1]); continue
        h = re.match(r'^(#{2,3}) (.*)$', line)
        if h:
            title = h.group(2)
            if in_appendix:
                appendix_buf = {'title': clean(title), 'lines': []}; book['appendix'].append(appendix_buf); continue
            if re.search(r'\bbank\b', title, re.I) and h.group(1) == '##':
                in_appendix = True; appendix_buf = {'title': clean(title), 'lines': []}; book['appendix'].append(appendix_buf); cur = None; continue
            if title.startswith('[STYLE]'): section = 'style'; cur = None; continue
            if title.startswith('[CAST]'): section = 'cast'; cur = None; continue
            if title.startswith(('Buyer inputs', 'How the writing works', 'Format', 'Fact rules', 'Search-spread rules', 'Production', 'Dinosaur builder', 'How photos', 'Page layout', 'Part ', 'Activity bank')):
                section = 'skip'; cur = None; continue
            section = 'story'
            kind = 'bank' if re.match(r'(Spreads|Chapters) \d', title) else ('chapter' if title.startswith('Chapter') else 'page')
            new(title, kind); continue
        if in_appendix:
            if line.strip() and appendix_buf is not None and line.strip() != '---': appendix_buf['lines'].append(clean(line))
            continue
        if section == 'style':
            if line.strip(): book['style'] += (' ' if book['style'] else '') + clean(line)
            continue
        if section == 'cast':
            if line.startswith('- '): book['cast'].append(clean(line[2:]))
            continue
        if section != 'story' or cur is None or not line.strip() or line.strip() == '---':
            continue
        s = SUB.match(line)
        if s:
            label = s.group(1).rstrip(':').strip()
            parent = book['entries'][-1]['label'] if cur else ''
            chap = cur['chapter'] if 'chapter' in cur else cur['label']
            new(label, 'sub'); cur['chapter'] = chap
            rest = s.group(2).strip()
            if rest: cur['text'].append(clean(rest.strip('"')))
            mode = 'text' if 'Text page' in label or 'text' in label.lower() and 'Full' not in label else None
            continue
        m = LABEL.match(line.strip())
        if m:
            key = m.group(1).lower(); val = clean(m.group(2))
            if 'prompt' in key or 'panels' in key or 'layout' in key or key.startswith('📷') or 'scene' in key:
                cur['prompts'].append(val); mode = 'prompt'
            elif 'alternative' in key:
                cur['alts'] += [clean(a) for a in re.split(r'\s+·\s+', val) if a.strip()]; mode = None
            elif key in ('text', 'title (typeset)', 'title (typeset, comic logo style)', 'title (typeset on a paper label)') or key.startswith('text') or key.startswith('page ') and 'text' in key:
                if val: cur['text'].append(val)
                mode = 'text'
            elif key.startswith('default'):
                cur['text'].append('Default: ' + val); mode = None
            elif key.startswith('spot'):
                cur['prompts'].append('Spot illustration: ' + val); mode = None
            else:
                cur['notes'].append(m.group(1).strip('*_ ') + ': ' + val); mode = None
            continue
        txt = clean(line.lstrip('- ').strip())
        if mode == 'text' or (cur['kind'] == 'sub' and not cur['prompts']):
            cur['text'].append(txt)
        elif mode == 'prompt':
            cur['prompts'].append(txt)
        else:
            cur['notes'].append(txt)
    # tidy
    for e in book['entries']:
        e['text'] = '\n\n'.join(t for t in e['text'] if t)
    book['entries'] = [e for e in book['entries'] if e['text'] or e['prompts'] or e['notes']]
    book['placeholders'] = sorted(set(re.findall(r'\{([A-Za-z0-9_]+)\}', json.dumps(book['entries']))))
    return book

# Sample values for production slots, so the preview reads like a finished book.
SAMPLES = {
  'academy-of-extraordinary-things': {'HOUSE': 'Ember', 'HOUSE_TRAIT': 'courage', 'HOUSE_COLOUR': 'deep red', 'SUBJECT': 'Talking to Animals', 'SUBJECT_FIRST_LESSON': 'had a whole conversation with a very opinionated hedgehog', 'CREATURE': 'griffin', 'SUBJECT_CLUE': 'a family of mice told {them} where the greenhouse key was hidden'},
  'atlas-of-forgotten-worlds': {'W1': 'Lilliput', 'W2': 'Blefuscu', 'W3': 'Brobdingnag', 'W4': 'Laputa', 'RIDDLE_LINE_W1': 'Where the small tie down the tall, be gentle, giant, to them all.', 'RIDDLE_LINE_W2': "Where a war was fought for an egg's small end, the bravest captain makes a friend.", 'RIDDLE_LINE_W3': "Where the giants' children play, the smallest voice can find the way.", 'RIDDLE_LINE_W4': 'Where an island sails upon a stone, the lodestone leads you north.', 'WORLD_LESSONS': 'how to be a gentle giant among the people of Lilliput, how silly it is to fight over the end of an egg, how brave you can be when you are the smallest in the room, and how important it is to look at things properly', 'GRANDPARENT_OR_BUYER': 'Nani'},
  'book-of-trivia': {'BIRTHDAY': 'June 14, 2021', 'BIRTH_WEEKDAY': 'Monday', 'SEASON': 'summer', 'BIRTHSTONE': 'pearl', 'BIRTH_FLOWER': 'the rose', 'STAR_SIGN': 'Gemini', 'STAR_SYMBOL': 'the Twins', 'BIRTH_YEAR': '2021', 'FACT_YEAR_1': '(researched fact about 2021)', 'FACT_YEAR_2': '(researched fact about 2021)', 'FACT_YEAR_3': '(researched fact about 2021)', 'DAYS_OLD': '2,000', 'FACT_AGE_1': '(researched: something else that is 5)', 'FACT_AGE_2': '(researched: something else that is 5)', 'BIRTH_DAY_MONTH': 'June 14', 'FACT_BDAY_1': '(researched June 14 fact)', 'FACT_BDAY_2': '(researched June 14 fact)', 'RECORD_1': 'the cheetah is the fastest land animal', 'I1': 'animals', 'WEEKDAY_FACT': 'Monday is named after the Moon: it means Moon\'s day!', 'BIRTHSTONE_FACT': 'Pearls are the only gems made by a living animal: an oyster or a mussel!', 'ZODIAC_ANIMAL': 'Ox', 'WORLD_POP': '7.9 billion', 'HEARTBEATS': '288 million', 'BREATHS': '72 million', 'SUN_KM': '5 billion kilometres', 'HAIR_CM': '66'},
  'guardians-of-the-hidden-kingdom': {'CREATURE': 'little dog'},
  'little-explorer-and-the-secret-world': {'CREATURE_1_LINE': 'a family of snails racing (very slowly) with tiny flags on their shells', 'CREATURE_2_LINE': 'a hundred fireflies, glowing like tiny stars', 'CREATURE_3_LINE': 'a large, friendly frog wearing a lily-pad hat'},
  'night-the-stars-went-missing': {'ANIMAL': 'fox', 'SPACE_OBJECT_LINE': 'Saturn, spinning its rings like a hula hoop'},
  'the-great-x': {'POWER_1': 'flight', 'POWER_2': 'super strength', 'POWER_1_DISCOVERY': '{they} could float! {Their} feet just lifted right off the floor.', 'POWER_2_DISCOVERY': '{they} lifted the sofa with one finger. With Grandpa still on it.', 'SIDEKICK_1': 'Ruby', 'SIDEKICK_2': 'Kai', 'VILLAIN': 'Professor Grumblebot', 'VILLAIN_ENTRANCE': 'Suddenly, a giant robot stomped into town. Inside was Professor Grumblebot, the grumpiest man in Brightvale.', 'VILLAIN_PLAN': "'Fun is ANNOYING!' he bellowed, and began sucking up every toy, ball and kite in the city with his Vacuum-o-Tron 3000.", 'VILLAIN_COUNTER': "The Vacuum-o-Tron sucked the heroes' powers right off course!", 'VILLAIN_TRAP': 'a giant toy box with a super-sticky lid', 'VILLAIN_WEAKNESS_HINT': "Grumblebot's robot only works when he's grumpy. What if he laughed?", 'VILLAIN_DEFEAT': 'The heroes told Grumblebot the funniest joke in the world. He giggled. He chuckled. He LAUGHED, and his robot fell apart into a pile of springs. Every toy came raining back down!', 'VILLAIN_REDEMPTION': 'Maybe you just need someone to play with.'},
  'the-story-of-our-life': {'MET_PLACE': "a friend's birthday party", 'PLACE_1': 'Paris', 'PLACE_2': 'Banff', 'PLACE_3': 'Lisbon', 'CHILD_NAME': 'Aria', 'PET_NAME': 'Biscuit'},
}
# Names used in the sample art, so the preview's default names match the pictures.
ART_NAMES = {
  'christmas-past-present-future': {'NAME_1': 'Sam', 'NAME_2': 'Alex'}, 'no-one-else-but-you': {'PARTNER': 'Sam', 'BUYER': 'Alex'},
  'the-story-of-our-life': {'PARTNER': 'Sam', 'BUYER': 'Alex'}, 'goodnight': {'NAME': 'Mia'}, 'mighty-o-raptor': {'D1': 'Leo', 'D2': 'Zara', 'D3': 'Max'},
  'beanstalk': {'NAME': 'Omar'}, 'journey-through-the-universe': {'NAME': 'Priya'}, 'book-of-trivia': {'NAME': 'Noah'},
  'giant-steps': {'NAME': 'Amara', 'GIANT_WORD': 'Girl'}, 'look-what-i-can-do': {'NAME': 'Mia', 'INITIAL': 'M', 'GROWNUP': 'Mummy', 'TOY': 'Teddy', 'PET_NAME': 'Biscuit'}, 'the-great-x': {'NAME': 'Ethan', 'ALIAS': 'Captain Ethan'},
  'academy-of-extraordinary-things': {'NAME': 'Leila'}, 'little-explorer-and-the-secret-world': {'NAME': 'Yusuf'},
  'night-the-stars-went-missing': {'NAME': 'Hana'}, 'atlas-of-forgotten-worlds': {'NAME': 'Zayn', 'GRANDPARENT': 'Nani'},
  'guardians-of-the-hidden-kingdom': {'NAME': 'Maya'}, 'last-hour-of-tomorrow': {'NAME': 'Ben', 'COMPANION_NAME': 'Juno'},
}
ART_PRONOUN = {'goodnight': 'she', 'journey-through-the-universe': 'she', 'giant-steps': 'she', 'academy-of-extraordinary-things': 'she', 'night-the-stars-went-missing': 'she', 'guardians-of-the-hidden-kingdom': 'she', 'look-what-i-can-do': 'she'}
books = [parse(p) for p in sorted(ROOT.glob('*/*.md')) if p.parent.name != 'reference']
for b in books:
    b['samples'] = {**SAMPLES.get(b['id'], {}), **ART_NAMES.get(b['id'], {})}
    b['sample_pronoun'] = ART_PRONOUN.get(b['id'], 'he')

# Attach the sample art (books/art/<book>/<job>.jpg) made from art-run/jobs.json, where it exists.
ART = ROOT / 'art'
jobs_file = ROOT / 'art-run' / 'jobs.json'
if jobs_file.exists():
    by_id = {b['id']: b for b in books}
    for j in json.load(open(jobs_file, encoding='utf-8')):
        b = by_id.get(j['book']); rel = f"art/{j['book']}/{j['id']}.jpg"
        if not b or not (ART / j['book'] / f"{j['id']}.jpg").exists(): continue
        if j['id'] == 'product': b['product_image'] = rel
        elif j['id'] == 'sheet': b['sheet_image'] = rel
        elif j['entry'] is None: continue
        elif j['id'].startswith('b'): b['entries'][j['entry']].setdefault('images', []).append(rel)
        else: b['entries'][j['entry']]['image'] = rel
# Where each page's words sit on its picture (same placement in the store preview and the printed book).
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from text_layout import layout
for b in books:
    for e in b['entries']:
        if e.get('image') and e.get('text'):
            wide = bool(e['pages'] and len(e['pages']) > 1) or 'spread' in e['label'].lower()
            e['text_layout'] = layout(ROOT / e['image'], e['text'], wide)
from preview_extras import enrich
enrich(books)
json.dump({'books': books}, sys.stdout, ensure_ascii=False)
