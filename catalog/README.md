# Tofa catalog: prompts and how to regenerate

Everything that defines the store's books lives in `catalog.json`: each book's title, story summary, cover subject and photo scene, plus the two house styles (coloured pencil for kids, mid-century for couples) and the homepage photo prompt. Change it there and every image made afterwards stays consistent.

## Change a story, title or picture

1. Edit `catalog.json`: the `story`, `title`, `subject` (what the cover shows) or `scene` (where the book is photographed).
2. Ask Claude to "regenerate the Tofa images from the catalog" (optionally only some books). Claude runs `generate.py`, checks the results, pushes them to this repo and updates Shopify.

## Run it yourself

```
cd catalog
python generate.py prompts                                   # see every prompt, free
python generate.py covers  --key-file "<path to gemini_api_key.txt>"
python generate.py mockups --key-file "<path to gemini_api_key.txt>"
python generate.py hero    --key-file "<path to gemini_api_key.txt>"
python generate.py covers  --only story-of-us --key-file "..."   # one book
```

Costs: Nano Banana 3 at 2K is about $0.05 an image; the homepage photo uses Nano Banana Pro at about $0.13. A full refresh (6 covers, 6 book shots, 1 photo) is about $0.75.

## How images reach the store

Images in this repo are public at `https://raw.githubusercontent.com/rafaykalim/tofa-assets/main/<path>`. Shopify fetches them from there (`fileCreate`), then they are attached to products. Each product shows the hardcover shot first and the flat cover second.

| Folder | What |
| --- | --- |
| `products/*-v2.jpg` | Flat covers |
| `products/*-book.jpg` | Hardcover shots |
| `home/` | Homepage images |
| `logo/` | Header logo |
