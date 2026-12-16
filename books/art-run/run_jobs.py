"""Run the sample-art jobs with Gemini (Nano Banana 3). Resumable: skips images that already exist.
Usage: python3 run_jobs.py JOBS.json OUT_DIR KEY_FILE [BUDGET_USD]
Writes progress to OUT_DIR/progress.log and stops before the estimated spend passes the budget."""
import base64, json, pathlib, sys, time, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

jobs = json.load(open(sys.argv[1], encoding='utf-8'))
OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
KEY = pathlib.Path(sys.argv[3]).read_text().strip()
BUDGET = float(sys.argv[4]) if len(sys.argv) > 4 else 22.0
MODEL = 'gemini-nano-banana-3'
PRICE = {'1K': 0.034, '2K': 0.05}
spent = 0.0; lock = threading.Lock()
LOG = open(OUT / 'progress.log', 'a', buffering=1)
def log(msg): LOG.write(time.strftime('%H:%M:%S ') + msg + '\n')

def path(book, jid): return OUT / book / f'{jid}.png'

def gen(job):
    global spent
    out = path(job['book'], job['id'])
    if out.exists(): return True
    with lock:
        if spent + PRICE[job['size']] > BUDGET:
            log(f'BUDGET STOP before {job["book"]}/{job["id"]}'); return False
        spent += PRICE[job['size']]
    parts = []
    for r in job['refs']:
        rp = path(job['book'], r)
        if rp.exists(): parts.append({'inline_data': {'mime_type': 'image/png', 'data': base64.b64encode(rp.read_bytes()).decode()}})
    parts.append({'text': job['prompt']})
    body = {'contents': [{'parts': parts}], 'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': job['aspect'], 'imageSize': job['size']}}}
    for attempt in range(3):
        try:
            req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',
                                         data=json.dumps(body).encode(), headers={'x-goog-api-key': KEY, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=240) as r: data = json.loads(r.read())
            for part in data['candidates'][0]['content']['parts']:
                if 'inlineData' in part:
                    out.parent.mkdir(parents=True, exist_ok=True)
                    out.write_bytes(base64.b64decode(part['inlineData']['data']))
                    log(f'ok {job["book"]}/{job["id"]} spent~${spent:.2f}'); return True
            log(f'no image {job["book"]}/{job["id"]} (attempt {attempt+1})')
        except urllib.error.HTTPError as e:
            log(f'http {e.code} {job["book"]}/{job["id"]}: {e.read()[:200]!r}')
            if e.code in (400, 403): return False
            time.sleep(20 * (attempt + 1))
        except Exception as e:
            log(f'error {job["book"]}/{job["id"]}: {type(e).__name__} {e}'); time.sleep(10)
    return False

books = []
for j in jobs:
    if j['book'] not in books: books.append(j['book'])
log(f'start: {len(jobs)} jobs, budget ${BUDGET}')
with ThreadPoolExecutor(4) as pool:
    def run_book(book):
        bj = [j for j in jobs if j['book'] == book]
        first = [j for j in bj if j['id'] == 'sheet'] + [j for j in bj if j['id'] == 'cover']
        for j in first: gen(j)
        rest = [j for j in bj if j['id'] not in ('sheet', 'cover', 'product')]
        list(ThreadPoolExecutor(3).map(gen, rest))
        for j in bj:
            if j['id'] == 'product': gen(j)
        log(f'book done {book}')
    list(pool.map(run_book, books))
log(f'ALL DONE spent~${spent:.2f}')
