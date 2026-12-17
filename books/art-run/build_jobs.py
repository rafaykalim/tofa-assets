"""Build the image job list for the sample version of every book (cover, pages, option-bank defaults, product photo)."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOKS = json.load(open(ROOT / 'books.json'))['books']
MD = {p.stem[3:]: p.read_text(encoding='utf-8') for p in ROOT.glob('*/*.md') if p.parent.name != 'reference'}

RULES = ("No words, letters or numbers anywhere in the image. Keep the exact centre of the width (the book's fold) free of faces and important details. "
         "Leave a calm, uncluttered area where the scene notes say text goes. Keep every character's face, hair, skin tone and outfit identical to the attached character sheet.")

# Sample cast for each book's sample version (filled into [CAST]); pronoun is used for {they}/{their}.
CAST = {
 'christmas-past-present-future': ('she', {'NAME_1': 'Sam', 'NAME_2': 'Alex'}, "Sam: a woman in her early 30s with warm brown skin, long dark wavy hair and brown eyes, in a cranberry coat, scarf and knit hat. Alex: a man in his early 30s with light olive skin, short black hair, a neat beard and round glasses, in a pine-green coat, scarf and knit hat."),
 'no-one-else-but-you': ('she', {'PARTNER': 'Sam', 'BUYER': 'Alex'}, "Sam: a woman with deep brown skin and a big curly afro, in a mustard dress. Alex: a man with light brown skin, short wavy black hair and a short beard, in a teal shirt."),
 'the-story-of-our-life': ('she', {'PARTNER': 'Sam', 'BUYER': 'Alex', 'MET_PLACE': "a friend's birthday party", 'PLACE_1': 'Paris', 'PLACE_2': 'Banff', 'PLACE_3': 'Lisbon', 'CHILD_NAME': 'Aria', 'PET_NAME': 'Biscuit'}, "Sam: a woman with fair skin, freckles and shoulder-length auburn hair. Alex: a man with medium brown skin, short black hair and a trimmed beard. Their daughter Aria (age 4) has light brown skin and dark curls; their dog Biscuit is a scruffy golden terrier."),
 'goodnight': ('she', {'NAME': 'Mia', 'AGE': '3'}, "Mia: a 3-year-old girl with warm brown skin, curly black hair in two puffs and big brown eyes, wearing pale blue star pyjamas. Teddy: a small worn honey-coloured teddy bear with a blue ribbon."),
 'mighty-o-raptor': ('he', {'D1': 'Leo', 'D2': 'Zara', 'D3': 'Max'}, "Leo-o-Raptor: a small chubby raptor with orange scales, a cream belly, blue stripes, a feather crest and a red scarf. Zara-o-Raptor: a round raptor with purple scales, a pink belly, yellow spots, little horns and round glasses. Max-o-Raptor: a tall raptor with green scales, a yellow belly, zigzags, spikes along the back and a sporty headband. Pip: a tiny pale-mint baby triceratops with pink cheeks. Mama Tops: a big gentle mint triceratops."),
 'beanstalk': ('he', {'NAME': 'Omar', 'AGE': '4'}, "Omar: a 4-year-old boy with light brown skin, short wavy black hair and brown eyes, in a yellow raincoat over a striped T-shirt and red wellies. Buttercup: a cream cow with a bell. Bramble: a huge gentle giant with a round tummy, bushy beard and patched waistcoat. Goldie: a plump golden hen."),
 'journey-through-the-universe': ('she', {'NAME': 'Priya', 'AGE': '5'}, "Priya: a 5-year-old girl with medium brown skin, a long black braid and brown eyes, wearing a bright red-and-white striped jumper, blue trousers, yellow trainers and a small green backpack. Zib: a small swirling purple-and-teal ball of light with two dot eyes and a smile."),
 'book-of-trivia': ('he', {'NAME': 'Noah', 'AGE': '5'}, "Noah: a 5-year-old boy with fair skin, messy blond hair and blue eyes, wearing a yellow explorer's vest over a blue T-shirt, holding a magnifying glass. Fact: a small round blue owl with big glasses."),
 'giant-steps': ('she', {'NAME': 'Amara', 'GIANT_WORD': 'Girl'}, "Amara: a 5-year-old girl with dark brown skin, short coily hair with a yellow headband and brown eyes, in a green dress and bright red wellington boots. The Tinies: tiny round cheerful villagers in colourful hats. Mayor Pim: a Tiny with a tall green hat and a big moustache."),
 'the-great-x': ('he', {'NAME': 'Ethan', 'ALIAS': 'Captain Ethan'}, "Ethan: an 8-year-old boy with light skin, freckles, red hair and green eyes. As Captain Ethan he wears a royal-blue suit with yellow trim, a lightning-bolt chest emblem, a yellow domino mask and a red cape. Ruby: a girl with brown skin and box braids in a purple suit with a star emblem. Kai: a boy with light brown skin and spiky black hair in a green suit. Biscuit: a scruffy little white dog. Professor Grumblebot: a grumpy moustached inventor in a giant wobbly tin robot suit."),
 'academy-of-extraordinary-things': ('she', {'NAME': 'Leila'}, "Leila: a 7-year-old girl with olive skin, long dark hair in a ponytail and hazel eyes, in a deep-red academy blazer with a gold crest, striped tie and grey pinafore. Ottilie: a girl with deep brown skin, a curly hair puff and goggles. Bao: a boy with light brown skin, a black bowl haircut and a small lizard on his shoulder. Professor Amberlock: a tall elderly woman with dark skin, silver hair piled high and a patchwork robe. The Guardian: a great griffin made of glowing starlight."),
 'little-explorer-and-the-secret-world': ('he', {'NAME': 'Yusuf'}, "Yusuf: a 7-year-old boy with medium brown skin, short curly black hair and brown eyes; at home in a grey hoodie, in the secret world in a khaki explorer vest and hat with a small brass lantern on his belt. Tumble: a small fluffy blue-grey creature with big mouse-like ears, a curly glowing-tipped tail and shiny black eyes. Granny Moss: an ancient tortoise with a garden on her shell."),
 'night-the-stars-went-missing': ('she', {'NAME': 'Hana', 'ANIMAL': 'fox', 'SPACE_OBJECT_LINE': 'Saturn, spinning its rings like a hula hoop'}, "Hana: a 7-year-old girl with light skin, straight black hair in a bob and dark eyes, wearing navy pyjamas with gold stars, a long orange scarf and slippers. Luma: a small round friendly moon the size of a beach ball, pale cream with freckle-like craters, rosy cheeks and a little nightcap."),
 'atlas-of-forgotten-worlds': ('he', {'NAME': 'Zayn', 'GRANDPARENT': 'Nani'}, "Zayn: a 10-year-old boy with medium brown skin, short wavy black hair and brown eyes; at home in a jumper and jeans, in the worlds in a field explorer's khaki shirt with a leather satchel, a brass compass on a cord and a green leather atlas on his back. Nani: his grandmother, with the same skin tone, silver hair in a bun, reading glasses and a cardigan with patched elbows. Captain Ffinch: a puffin with a tiny monocle."),
 'guardians-of-the-hidden-kingdom': ('she', {'NAME': 'Maya'}, "Maya: an 11-year-old girl with tan skin, long dark-brown hair in a braid and green eyes, in a ranger cloak over plain brown and cream clothes (later a cream cloak with a star clasp). Ash: a young griffin with a glowing white-gold mark on its forehead. Queen Seraphine: an elderly queen with warm brown skin, a silver circlet and a cloak of feathers. Lord Vane: a tall polished courtier in black and silver."),
 'look-what-i-can-do': ('she', {'NAME': 'Mia', 'AGE': '3', 'GROWNUP': 'Mummy', 'TOY': 'Teddy', 'PET_NAME': 'Biscuit', 'INITIAL': 'M', 'OUTFIT': 'yellow dungarees over a white T-shirt with little red shoes'}, "Mia: a 3-year-old girl with light brown skin, dark brown curly hair in two little puffs and big brown eyes; in the day she wears yellow dungarees over a white T-shirt and little red shoes, at night pale green pyjamas. Teddy: a small, worn, honey-coloured teddy bear with a blue ribbon. Mummy: a relaxed woman with light brown skin and dark curly hair tied up, in a cream jumper, usually shown only partly at the edge of the picture. Pip: a tiny round yellow bird. Biscuit: a fluffy ginger cat."),
 'last-hour-of-tomorrow': ('he', {'NAME': 'Ben', 'ERA': 'the 1920s'}, "Ben: an 11-year-old boy with dark brown skin, short twists and brown eyes, in a canvas jacket with many pockets, jeans and sneakers, with a chunky brass wristwatch. Juno: a tall girl with dark brown skin, short locs and a yellow raincoat with a skateboard. Professor Vey: an elderly clockmaker with pale skin, wild white hair and magnifying spectacles. Tock: a palm-sized round brass robot with one blue eye."),
}

PRODUCT_SETTING = {
 'christmas-past-present-future': 'under a decorated Christmas tree among wrapped presents and fairy lights',
 'no-one-else-but-you': 'on a linen bedspread beside a small bouquet of wildflowers and a handwritten card',
 'the-story-of-our-life': 'on a wooden coffee table next to a few loose printed photos, two mugs and a candle',
 'goodnight': 'on a bedside table beside a small lamp and a teddy bear, warm evening light',
 'mighty-o-raptor': 'on a playroom rug surrounded by toy dinosaurs',
 'beanstalk': 'standing on a child\'s bookshelf next to a small potted plant and a toy cow',
 'journey-through-the-universe': 'on a colourful play mat next to a toy rocket and a magnifying glass',
 'book-of-trivia': 'on a desk next to a globe, coloured pencils and a magnifying glass',
 'giant-steps': 'beside a pair of small red wellington boots on a wooden floor',
 'the-great-x': 'on a kid\'s bedroom floor next to a folded superhero cape and action figures',
 'academy-of-extraordinary-things': 'on an old wooden library table with stacked books and a brass key',
 'little-explorer-and-the-secret-world': 'on mossy grass at the foot of a tree with acorns and a small lantern',
 'night-the-stars-went-missing': 'on a window seat at dusk with glow-in-the-dark stars on the wall',
 'atlas-of-forgotten-worlds': 'on an old desk with an antique map and a brass compass',
 'guardians-of-the-hidden-kingdom': 'on a stone windowsill with a golden feather and morning light',
 'look-what-i-can-do': 'on a low children\'s bookshelf in a sunny playroom beside a teddy bear and a small toy tea set',
 'last-hour-of-tomorrow': 'on a workbench next to a brass pocket watch and small gears',
}

def section(md, start):
    i = md.find(start)
    return md[i:] if i >= 0 else ''

def labelled(md, start, label, n):
    sec = section(md, start)
    return [m.group(1).strip() for m in re.finditer(r'\*{1,2}' + label + r':\*{1,2}\s*(.+)', sec)][:n]

def table_cells(md, start, names, col):
    sec = section(md, start); out = []
    for row in sec.splitlines():
        cells = [c.strip() for c in row.strip().strip('|').split('|')]
        if len(cells) > col and cells[0] in names: out.append(cells[col])
    return out

def bank_scenes(bid, md):
    if bid == 'christmas-past-present-future': return labelled(md, '## Activity bank', 'Prompt', 5)
    if bid == 'goodnight': return table_cells(md, '## Goodnight bank', ['Mommy', 'Daddy', 'Grandma', 'Grandpa', 'Favourite toy (custom name)', 'The dog (custom name)', 'The cat (custom name)'], 2)
    if bid == 'giant-steps': return labelled(md, '## Activity bank', 'Prompt', 6)
    if bid == 'look-what-i-can-do': return labelled(md, '## Habit bank', 'Prompt', 6)
    if bid == 'journey-through-the-universe':
        a = labelled(md, '## World bank', 'Arrival prompt', 5); s = labelled(md, '## World bank', 'Search prompt', 5)
        return [x for pair in zip(a, s) for x in pair]
    if bid in ('atlas-of-forgotten-worlds', 'guardians-of-the-hidden-kingdom'):
        start = '## World bank' if bid.startswith('atlas') else '## Guardian bank'
        a = labelled(md, start, 'Spread prompt', 4); f = labelled(md, start, 'Full-page prompt', 4)
        return [x for pair in zip(a, f) for x in pair]
    if bid == 'last-hour-of-tomorrow': return labelled(md, '## Era bank', 'Spread prompt', 1) + labelled(md, '## Era bank', 'Full-page prompt', 1)
    if bid == 'no-one-else-but-you':
        q = table_cells(md, '## Quality bank', ['Kindness', 'Sense of humour', 'The way you make me feel'], 3)
        q2 = table_cells(md, '## Quality bank', ['Kindness', 'Sense of humour', 'The way you make me feel'], 4)
        e = table_cells(md, '## Element bank', ['How we first met', 'Travelling together', 'Our home', 'Little everyday moments'], 2)
        return [x for pair in zip(q, q2) for x in pair] + e
    if bid == 'the-story-of-our-life':
        return ['A scrapbook spread with three tilted Polaroids of the couple: in front of the Eiffel Tower in Paris, by a turquoise lake in the Banff mountains, and on a yellow tram in Lisbon. Boarding passes and blank postage stamps around them.']
    if bid == 'book-of-trivia':
        return ["Two scenes side by side: Noah counting an octopus's three hearts drawn as little glowing hearts, and Noah meeting a flamboyance of pink flamingos.",
                "Two scenes side by side: Noah between two cows who are clearly best friends, and Noah watching a cheetah zoom past with speed lines.",
                "Two scenes side by side: Noah waving at a big smiling Sun, and Noah beside giant Jupiter with tiny Earths lined up next to it.",
                "Two scenes side by side: Noah on the Moon looking at a footprint in the dust, and Noah on cloudy yellow Venus holding a very long calendar.",
                "Two scenes side by side: Noah measuring a chicken-sized dinosaur with a tape measure, and Noah next to a bird and a dinosaur posing like relatives in a family photo.",
                "Two scenes side by side: Noah comparing a walnut with a Stegosaurus, and Noah in a parka meeting a dinosaur on snowy Antarctica."]
    return []

def fill(text, pron, names):
    P = {'she': ('she', 'her', 'her', "she's", 'was', 's'), 'he': ('he', 'him', 'his', "he's", 'was', 's')}[pron]
    rep = {'they': P[0], 'them': P[1], 'their': P[2], "they're": P[3], 'were': P[4], 's': P[5]}
    text = re.sub(r"\{they\}'s", P[3], text)
    def sub(m):
        k = m.group(1)
        if k.lower() in rep: v = rep[k.lower()]; return v[0].upper() + v[1:] if k[0].isupper() and k != 's' else v
        return names.get(k, m.group(0))
    return re.sub(r"\{([A-Za-z0-9_']+)\}", sub, text)

jobs = []
for b in BOOKS:
    bid = b['id']; pron, names, cast = CAST[bid]
    names = {**b.get('samples', {}), **names}
    names.update({'INITIAL_1': names.get('NAME_1', 'S')[:1], 'INITIAL_2': names.get('NAME_2', 'A')[:1], 'PLACE': 'each place', 'SKIN_TONE': 'warm brown', 'PARENT_SKIN_TONE': 'warm brown', 'OUTFIT': 'a khaki explorer vest and hat', 'COMPANION': 'no companion', 'CREATURE_1': 'a family of snails with tiny flags on their shells', 'CREATURE_2': 'a hundred glowing fireflies', 'CREATURE_3': 'a big friendly frog in a lily-pad hat', 'SPACE_OBJECT': 'Saturn with its rings'})
    style = fill(b['style'], pron, names)
    title = fill(b['title'], pron, names)
    def add(jid, prompt, aspect, size, refs, entry=None):
        jobs.append({'book': bid, 'id': jid, 'aspect': aspect, 'size': size, 'refs': refs, 'entry': entry, 'prompt': prompt})
    add('sheet', f"{style}\n\nCharacter reference sheet on a plain cream background, for an illustrated book. Characters: {cast}\nShow each main character in a front view and a three-quarter view, plus three facial expressions (happy, surprised, sleepy). No text, no labels.", '16:9', '2K', [])
    for i, e in enumerate(b['entries']):
        if not e['prompts']: continue
        scene = fill(' '.join(e['prompts']), pron, names)
        if i == 0:
            add('cover', f"{style}\n\nCharacters: {cast}\n\nThis is the flat front cover of a square picture book, filling the whole image edge to edge. {scene}\nThe title is beautifully hand-lettered in the same style in the calm band and reads exactly: \"{title}\". There is no other text. Same faces as the attached character sheet.", '1:1', '2K', ['sheet'], i)
            continue
        wide = bool(e['pages'] and len(e['pages']) > 1)
        add(f'p{i:02d}', f"{style}\n\nCharacters: {cast}\n\nScene: {scene}\n\n{RULES}", '16:9' if wide else '1:1', '1K', ['sheet', 'cover'], i)
    bank_idx = next((i for i, e in enumerate(b['entries']) if e['kind'] == 'bank'), None)
    for k, scene in enumerate(bank_scenes(bid, MD[bid])):
        add(f'b{k:02d}', f"{style}\n\nCharacters: {cast}\n\nScene: {fill(scene, pron, names)}\n\n{RULES}", '16:9', '1K', ['sheet', 'cover'], bank_idx)
    add('product', f"The attached image is the exact front cover of a square hardcover picture book. Show that exact cover, unchanged (same artwork, same title lettering, same colours), printed on a real 8.5 inch square hardcover book with visible spine thickness and page edges, {PRODUCT_SETTING[bid]}. A real, slightly imperfect phone photo: natural window light, realistic shadows and paper texture, shallow depth of field. No extra text, no watermark, no other readable book titles.", '1:1', '2K', ['cover'])

import sys
OUTF = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / 'jobs.json'
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None
if ONLY: jobs = [j for j in jobs if j['book'] in ONLY]
json.dump(jobs, open(OUTF, 'w'), ensure_ascii=False, indent=1)
cost = sum(0.05 if j['size'] == '2K' else 0.034 for j in jobs)
from collections import Counter
print(len(jobs), 'images, est $%.2f' % cost)
print(Counter(j['book'] for j in jobs))
