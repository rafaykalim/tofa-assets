// Book preview editor: loads books.json, shows every page of a book with the buyer's details filled in,
// lets the reader swap preloaded lines or edit text, and (in review mode) shows image prompts and keeps review notes.
const STORE_KEY = 'tofa-book-preview-v1';

const DEFAULTS = {
  NAME: 'Mia', NAME_1: 'Sam', NAME_2: 'Alex', PARTNER: 'Sam', BUYER: 'Alex', D1: 'Leo', D2: 'Zara', D3: 'Max',
  GRANDPARENT: 'Nani', AGE: '5', ALIAS: 'The Great Mia', GIANT_WORD: 'Girl', BUYER_SIGNOFF: 'Mom and Dad',
};

const LABELS = {
  NAME: "Child's name", NAME_1: 'Name of the person the book is for', NAME_2: 'Your name', PARTNER: "Partner's name",
  BUYER: 'Your name', D1: 'Dinosaur 1 name', D2: 'Dinosaur 2 name', D3: 'Dinosaur 3 name', GRANDPARENT: 'What they call their grandparent',
  ALIAS: 'Hero name', GIANT_WORD: 'Boy, Girl or One', BUYER_SIGNOFF: 'Sign-off (from)', AGE: 'Age',
};

const PRONOUNS = {
  they: { they: 'they', them: 'them', their: 'their', theirs: 'theirs', "they're": "they're", "they's": "they're", were: 'were', s: '' },
  he: { they: 'he', them: 'him', their: 'his', theirs: 'his', "they're": "he's", "they's": "he's", were: 'was', s: 's' },
  she: { they: 'she', them: 'her', their: 'her', theirs: 'hers', "they're": "she's", "they's": "she's", were: 'was', s: 's' },
};

// Placeholders the reader types in; everything else (scene and bank slots) is filled during production.
const EDITABLE = new Set(Object.keys(LABELS).concat(['DEDICATION']));
const PRONOUN_KEYS = new Set(['they', 'They', 'them', 'Them', 'their', 'Their', 'theirs', 's', 'were', 'was']);

function load() {
  try { return JSON.parse(localStorage.getItem(STORE_KEY)) || {}; } catch { return {}; }
}
function save(state) {
  try { localStorage.setItem(STORE_KEY, JSON.stringify(state)); } catch { /* storage unavailable: edits last for this visit only */ }
}
const cap = (s) => (s ? s[0].toUpperCase() + s.slice(1) : s);

class SBookPreview extends HTMLElement {
  #books = [];
  #book = null;
  #index = 0;
  #state = load();
  #ac = new AbortController();

  async connectedCallback() {
    this.#state.fields ??= {};
    this.#state.edits ??= {};
    this.#state.notes ??= {};
    this.#state.pronoun ??= 'they';
    const params = new URLSearchParams(location.search);
    if (params.has('review')) this.#state.review = params.get('review') !== '0';
    try {
      const res = await fetch(this.dataset.src, { cache: 'no-cache' });
      this.#books = (await res.json()).books;
    } catch {
      this.#q('[data-error]').hidden = false;
      return;
    }
    this.#q('[data-loading]').hidden = true;
    this.#q('[data-app]').hidden = false;
    this.#fillBookSelect();
    const wanted = params.get('book') || this.#state.book;
    this.#selectBook(this.#books.find((b) => b.id === wanted) ? wanted : this.#books[0].id);
    this.#wire();
  }

  disconnectedCallback() { this.#ac.abort(); }

  #q(sel) { return this.querySelector(sel); }
  #tpl(name) { return this.querySelector(`template[data-tpl="${name}"]`).content.firstElementChild.cloneNode(true); }

  #fillBookSelect() {
    const select = this.#q('[data-book-select]');
    const groups = {};
    for (const b of this.#books) (groups[b.group] ??= []).push(b);
    for (const [group, books] of Object.entries(groups)) {
      const og = document.createElement('optgroup');
      og.label = group === 'adult' ? 'Adults' : `Ages ${group.replace('kids-', '').replace('-', '–')}`;
      for (const b of books) og.append(new Option(b.title.replace(/\{[A-Z_0-9]+\}/g, 'X'), b.id));
      select.append(og);
    }
  }

  #wire() {
    const sig = { signal: this.#ac.signal };
    this.#q('[data-book-select]').addEventListener('change', (e) => this.#selectBook(e.target.value), sig);
    this.#q('[data-prev]').addEventListener('click', () => this.#go(this.#index - 1), sig);
    this.#q('[data-next]').addEventListener('click', () => this.#go(this.#index + 1), sig);
    this.#q('[data-pronoun]').addEventListener('change', (e) => { this.#state.pronoun = e.target.value; this.#persist(); this.#renderPage(); }, sig);
    const review = this.#q('[data-review-toggle]');
    review.checked = !!this.#state.review;
    review.addEventListener('change', () => { this.#state.review = review.checked; this.#persist(); this.#renderPage(); }, sig);
    this.#q('[data-text]').addEventListener('input', (e) => {
      const edits = (this.#state.edits[this.#book.id] ??= {});
      edits[this.#index] = e.target.value;
      this.#persist();
      this.#renderOverlay(e.target.value);
      this.#q('[data-edited]').hidden = false;
    }, sig);
    this.#q('[data-reset-page]').addEventListener('click', () => {
      delete this.#state.edits[this.#book.id]?.[this.#index];
      this.#persist();
      this.#renderPage();
    }, sig);
    this.#q('[data-note]').addEventListener('input', (e) => {
      const notes = (this.#state.notes[this.#book.id] ??= {});
      if (e.target.value.trim()) notes[this.#index] = e.target.value; else delete notes[this.#index];
      this.#persist();
      this.#renderThumbs();
    }, sig);
    this.#q('[data-download]').addEventListener('click', () => this.#download(), sig);
    document.addEventListener('keydown', (e) => {
      if (e.target.closest('input, textarea, select')) return;
      if (e.key === 'ArrowRight') this.#go(this.#index + 1);
      if (e.key === 'ArrowLeft') this.#go(this.#index - 1);
    }, sig);
  }

  #persist() { save(this.#state); }

  #selectBook(id) {
    this.#book = this.#books.find((b) => b.id === id);
    this.#state.book = id;
    this.#persist();
    this.#q('[data-book-select]').value = id;
    this.#q('[data-book-title]').textContent = this.#fill(this.#book.title);
    this.#q('[data-book-meta]').textContent = this.#book.meta;
    this.#q('[data-book-summary]').textContent = this.#fill(this.#book.summary);
    this.#q('[data-style]').textContent = this.#book.style;
    const cast = this.#q('[data-cast]');
    cast.replaceChildren(...this.#book.cast.map((c) => Object.assign(document.createElement('li'), { textContent: c })));
    const banks = this.#q('[data-banks]');
    banks.replaceChildren();
    for (const section of this.#book.appendix) {
      const item = this.#tpl('bank');
      item.querySelector('[data-bank-title]').textContent = section.title;
      item.querySelector('[data-bank-body]').textContent = section.lines.join('\n');
      banks.append(item);
    }
    this.#q('[data-banks-wrap]').hidden = !this.#book.appendix.length;
    this.#renderFields();
    this.#go(0);
  }

  #renderFields() {
    const wrap = this.#q('[data-fields]');
    wrap.replaceChildren();
    const keys = this.#book.placeholders.filter((k) => EDITABLE.has(k) && k !== 'DEDICATION');
    for (const key of keys) {
      const field = this.#tpl('field');
      const input = field.querySelector('input');
      const id = `bp-${key}`;
      field.querySelector('label').textContent = LABELS[key] || key;
      field.querySelector('label').htmlFor = id;
      input.id = id;
      input.value = this.#state.fields[key] ?? DEFAULTS[key] ?? '';
      input.addEventListener('input', () => {
        this.#state.fields[key] = input.value;
        this.#persist();
        this.#q('[data-book-title]').textContent = this.#fill(this.#book.title);
        this.#renderPage();
      }, { signal: this.#ac.signal });
      wrap.append(field);
    }
    const hasPronouns = this.#book.placeholders.some((k) => PRONOUN_KEYS.has(k));
    this.#q('[data-pronoun-wrap]').hidden = !hasPronouns;
    this.#q('[data-pronoun]').value = this.#state.pronoun;
    const ded = this.#q('[data-dedication]');
    ded.value = this.#state.fields.DEDICATION ?? '';
    ded.oninput = () => { this.#state.fields.DEDICATION = ded.value; this.#persist(); this.#renderPage(); };
  }

  #value(key) {
    const v = this.#state.fields[key];
    return v != null && v !== '' ? v : (this.#book?.samples?.[key] ?? DEFAULTS[key]);
  }

  #fill(text, depth = 0) {
    if (!text) return '';
    const p = PRONOUNS[this.#state.pronoun] || PRONOUNS.they;
    let out = text.replace(/\{DEDICATION\}\.?\s*Default(?: if left blank)?:\s*"([^"]*)"/, (_, def) => this.#value('DEDICATION') || def);
    out = out.replace(/\{they\}'s/g, p["they's"]).replace(/\{They\}'s/g, cap(p["they's"]));
    out = out.replace(/\{([A-Za-z0-9_']+)\}/g, (m, key) => {
      const lower = key.toLowerCase();
      if (lower in p) return key[0] === key[0].toUpperCase() && key !== 's' ? cap(p[lower]) : p[lower];
      const v = this.#value(key);
      return v != null ? v : `[${key}]`;
    });
    return depth < 1 && /\{[A-Za-z]/.test(out) ? this.#fill(out, depth + 1) : out;
  }

  #go(i) {
    const n = this.#book.entries.length;
    this.#index = Math.max(0, Math.min(n - 1, i));
    this.#renderPage();
    this.#renderThumbs();
  }

  #renderOverlay(text) {
    const overlay = this.#q('[data-overlay]');
    overlay.textContent = text;
    overlay.hidden = !text.trim();
  }

  #renderPage() {
    const e = this.#book.entries[this.#index];
    const review = !!this.#state.review;
    this.#q('[data-position]').textContent = `${this.#index + 1} / ${this.#book.entries.length}`;
    this.#q('[data-entry-label]').textContent = this.#fill(e.label);
    this.#q('[data-pages]').textContent = e.pages ? `Page${e.pages.length > 1 ? 's' : ''} ${e.pages.join('–')}` : '';
    this.#q('[data-prev]').disabled = this.#index === 0;
    this.#q('[data-next]').disabled = this.#index === this.#book.entries.length - 1;

    const wide = e.pages ? e.pages.length > 1 : /spread/i.test(e.label);
    this.#q('[data-art]').style.aspectRatio = wide ? '2 / 1' : '1 / 1';
    this.#q('[data-art-kind]').textContent = wide ? this.dataset.labelSpread : this.dataset.labelPage;
    const base = this.dataset.src.replace(/[^/]*$/, '');
    const img = this.#q('[data-art-img]');
    const mainImage = e.image || e.images?.[0];
    if (mainImage) {
      img.src = base + mainImage;
      img.alt = `${this.#fill(e.label)}: ${this.dataset.labelSample}`;
      img.hidden = false;
    } else {
      img.removeAttribute('src');
      img.hidden = true;
    }
    const promptText = e.prompts.map((p) => this.#fill(p)).join('\n\n');
    const prompt = this.#q('[data-prompt]');
    prompt.textContent = promptText;
    prompt.hidden = !review || !e.prompts.length || !!mainImage;
    const below = this.#q('[data-prompt-below]');
    below.textContent = promptText;
    below.hidden = !review || !e.prompts.length || !mainImage;
    const gallery = this.#q('[data-gallery]');
    gallery.replaceChildren(...(e.images || []).map((src, k) => Object.assign(document.createElement('img'), {
      src: base + src, alt: `${this.#fill(e.label)}: ${this.dataset.labelOption} ${k + 1}`, loading: 'lazy', className: this.dataset.galleryClass,
    })));
    gallery.hidden = !(e.images && e.images.length);

    const edited = this.#state.edits[this.#book.id]?.[this.#index];
    const text = edited ?? this.#fill(e.text);
    const ta = this.#q('[data-text]');
    ta.value = text;
    this.#q('[data-text-wrap]').hidden = !e.text && edited == null;
    this.#q('[data-edited]').hidden = edited == null;
    this.#renderOverlay(text);

    const alts = this.#q('[data-alts]');
    alts.replaceChildren();
    for (const alt of e.alts) {
      const btn = this.#tpl('alt');
      const line = this.#fill(alt.replace(/^[^:]{1,40}:\s*/, '').replace(/^"|"$/g, ''));
      btn.querySelector('[data-alt-tag]').textContent = (alt.match(/^([^:]{1,40}):/) || [])[1] || '';
      btn.querySelector('[data-alt-line]').textContent = line;
      btn.addEventListener('click', () => {
        (this.#state.edits[this.#book.id] ??= {})[this.#index] = line;
        this.#persist();
        this.#renderPage();
      });
      alts.append(btn);
    }
    this.#q('[data-alts-wrap]').hidden = !e.alts.length;

    const notes = this.#q('[data-notes]');
    notes.textContent = e.notes.map((n) => this.#fill(n)).join('\n');
    notes.hidden = !e.notes.length || (!review && e.kind !== 'bank');
    this.#q('[data-review]').hidden = !review;
    this.#q('[data-note]').value = this.#state.notes[this.#book.id]?.[this.#index] ?? '';
  }

  #renderThumbs() {
    const list = this.#q('[data-thumbs]');
    list.replaceChildren();
    this.#book.entries.forEach((e, i) => {
      const li = this.#tpl('thumb');
      const btn = li.querySelector('button');
      btn.querySelector('[data-thumb-label]').textContent = this.#fill(e.label);
      if (i === this.#index) btn.setAttribute('aria-current', 'page');
      li.querySelector('[data-thumb-flag]').hidden = !(this.#state.notes[this.#book.id]?.[i] || this.#state.edits[this.#book.id]?.[i] != null);
      btn.addEventListener('click', () => this.#go(i));
      list.append(li);
    });
  }

  #download() {
    const lines = [`# Tofa book review notes`, '', `Exported ${new Date().toISOString().slice(0, 10)}`, ''];
    for (const b of this.#books) {
      const notes = this.#state.notes[b.id] || {};
      const edits = this.#state.edits[b.id] || {};
      const idx = [...new Set([...Object.keys(notes), ...Object.keys(edits)])].map(Number).sort((a, c) => a - c);
      if (!idx.length) continue;
      lines.push(`## ${b.title} (${b.group}/${b.id})`, '');
      for (const i of idx) {
        const e = b.entries[i];
        if (!e) continue;
        lines.push(`### ${e.label}`);
        if (notes[i]) lines.push(`- **Note:** ${notes[i].replace(/\n/g, ' ')}`);
        if (edits[i] != null) lines.push(`- **New text:** ${edits[i].replace(/\n+/g, ' / ')}`);
        lines.push('');
      }
    }
    if (lines.length <= 4) lines.push('_No notes or edits yet._');
    const blob = new Blob([lines.join('\n')], { type: 'text/markdown' });
    const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: 'Tofa book review notes.md' });
    document.body.append(a);
    a.click();
    a.remove();
  }
}

if (!customElements.get('s-book-preview')) customElements.define('s-book-preview', SBookPreview);
