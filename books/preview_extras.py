"""Extra data the store preview needs on top of the parsed book text. Called by build_books_json.py.

- fields: which builder answer fills which placeholder. Keys are the builder field keys
  (the data-key on each personalize-page input). A list means "choice 1, 2, 3".
- bank: for story pages built from a bank (seven goodnights, three qualities, three interests),
  the rows the preview picks from, so it can show the customer's own pages before they buy.
- Label tidy-up: no camera icons (no photo upload), and "Page 6 text" becomes "Page 6".
"""
import re

FIELDS = {
    'goodnight': {'loved': 'LOVED', 'fav': 'FAV'},
    'book-of-trivia': {'birthday': 'BIRTHDAY', 'interests': ['I1', 'I2', 'I3']},
    'the-great-x': {'power': 'POWER_1'},
    'no-one-else-but-you': {'about': ['Q1', 'Q2', 'Q3'], 'together': ['T1', 'T2', 'T3']},
    'the-story-of-our-life': {'together': ['T1', 'T2', 'T3'], 'about': ['A1', 'A2', 'A3']},
    'christmas-past-present-future': {'together': ['T1', 'T2', 'T3'], 'about': ['A1', 'A2', 'A3']},
}

# Builder choice -> bank row, where the wording differs.
ALIASES = {
    'no-one-else-but-you': {
        'Their kindness': 'Kindness', 'Their sense of humour': 'Sense of humour', 'Their laugh': 'Sense of humour',
        'Their smile': 'The way you make me feel', 'How smart they are': 'Intelligence', 'Their ambition': 'Ambition',
        'Their creativity': 'Creativity', 'Their patience': 'Patience', 'Their generosity': 'Generosity',
        'Their confidence': 'Confidence', 'How thoughtful they are': 'Thoughtfulness',
        'Their sense of adventure': 'Adventurousness', 'The way they make me feel': 'The way you make me feel',
        'The way they treat people': 'The way you treat people',
    },
    'the-great-x': {'Flying': 'Flight', 'Talking to animals': 'Talk to animals'},
}

EXTRA_SAMPLES = {'no-one-else-but-you': {'Q1': 'Kindness', 'Q2': 'Sense of humour', 'Q3': 'Creativity'}}


def _table(lines):
    rows = []
    for line in lines:
        if not line.startswith('|') or set(line) <= set('|- '):
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        rows.append(cells)
    return rows[1:] if rows else []


def _unquote(s):
    return re.sub(r'^"|"$', '', s.strip()).replace(' / ', '\n')


def _goodnight_bank(book):
    rows = _table(book['appendix'][0]['lines'])
    out = []
    for cells in rows:
        if len(cells) < 2 or not cells[1].startswith('"'):
            continue
        key = re.sub(r'\s*\(custom name\)', '', cells[0])
        out.append({'key': key, 'custom': '(custom name)' in cells[0], 'text': _unquote(cells[1])})
    return out


def _quality_bank(book):
    out = []
    for cells in _table(book['appendix'][0]['lines']):
        if len(cells) >= 3 and cells[1].startswith('"'):
            out.append({'key': cells[0], 'text': _unquote(cells[1]) + '\n\n' + _unquote(cells[2])})
    return out


def _interest_bank(book):
    out = []
    for line in book['appendix'][0]['lines']:
        m = re.match(r'^([A-Z][A-Za-z ]+): \(1\) (.*)$', line)
        if not m:
            continue
        facts = re.split(r'\s*\(\d+\)\s*', '(1) ' + m.group(2))
        facts = [f for f in facts if f]
        last = re.split(r'\s*Record fallback:\s*', facts[-1])
        facts[-1] = last[0]
        out.append({'key': m.group(1), 'text': ' '.join(facts[:4]), 'record': last[1].rstrip('.') if len(last) > 1 else ''})
    return out


def _power_bank(book):
    out = []
    for cells in _table(book['appendix'][0]['lines']):
        if len(cells) >= 2 and cells[1].startswith('"'):
            out.append({'key': cells[0], 'text': _unquote(cells[1]).lstrip('.').strip()})
    return out


def enrich(books):
    for b in books:
        for e in b['entries']:
            e['label'] = re.sub(r'\s*📷+', '', e['label']).strip()
            e['label'] = re.sub(r'^(Page \d+) text$', r'\1', e['label'])
        b['samples'] = {**b.get('samples', {}), **EXTRA_SAMPLES.get(b['id'], {})}
        if b['id'] in FIELDS:
            b['fields'] = FIELDS[b['id']]
        if b['id'] in ALIASES:
            b['aliases'] = ALIASES[b['id']]
        if b['id'] == 'goodnight':
            for e in b['entries']:
                if 'Seven goodnights' in e['label']:
                    e['bank'] = {'kind': 'goodnight', 'rows': _goodnight_bank(b)}
        if b['id'] == 'no-one-else-but-you':
            rows = _quality_bank(b)
            for e in b['entries']:
                m = re.search(r'quality: \{(Q\d)\}', e['label'])
                if m:
                    e['bank'] = {'kind': 'pick', 'key': m.group(1), 'rows': rows}
        if b['id'] == 'book-of-trivia':
            rows = _interest_bank(b)
            b['interest_bank'] = rows
            for e in b['entries']:
                if 'three favourite things' in e['label']:
                    e['bank'] = {'kind': 'list', 'keys': ['I1', 'I2', 'I3'], 'rows': rows}
        if b['id'] == 'the-great-x':
            b['power_bank'] = _power_bank(b)
    return books




ENTRY_KEYS = ('label', 'pages', 'kind', 'text', 'alts', 'image', 'images', 'text_layout', 'bank')
BOOK_KEYS = ('id', 'title', 'samples', 'sample_pronoun', 'fields', 'aliases', 'interest_bank', 'power_bank')


def store_copy(books):
    """The part of books.json the store's personalize page needs (no art prompts, notes or banks it doesn't use).
    Upload it to the theme as assets/books.json: python books/preview_extras.py --store books/books.json > books-store.json"""
    out = []
    for b in books:
        nb = {k: b[k] for k in BOOK_KEYS if k in b}
        nb['entries'] = []
        for e in b['entries']:
            ne = {k: e[k] for k in ENTRY_KEYS if e.get(k)}
            if 'images' in ne:
                ne['images'] = ne['images'][:1]
            nb['entries'].append(ne)
        out.append(nb)
    return {'books': out}


if __name__ == '__main__':
    import json, sys
    if sys.argv[1] == '--store':
        data = json.load(open(sys.argv[2], encoding='utf-8'))
        json.dump(store_copy(data['books']), sys.stdout, ensure_ascii=False, separators=(',', ':'))
    else:
        path = sys.argv[1]
        data = json.load(open(path, encoding='utf-8'))
        enrich(data['books'])
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)
