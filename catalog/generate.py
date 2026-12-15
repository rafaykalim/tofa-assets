"""Regenerate Tofa store images from catalog.json with the Gemini API.

Usage (from this folder):
  python generate.py covers                 # flat covers for every product
  python generate.py mockups                # hardcover shots, using each flat cover as reference
  python generate.py hero                   # homepage photo
  python generate.py covers --only story-of-us,three-bears
  python generate.py prompts                # just print every prompt, no API calls

Options: --model (default gemini-nano-banana-3), --size 1K|2K|4K (default 2K), --out folder (default ./out)
The API key is read from GEMINI_API_KEY, or from the file given by --key-file. It is never printed.
Approximate cost per image: Nano Banana 3 at 2K about $0.05, Nano Banana Pro at 2K about $0.13.
"""
import argparse, base64, json, os, pathlib, sys, urllib.request

HERE = pathlib.Path(__file__).parent
CAT = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))


def cover_prompt(p):
    return CAT["cover_template"].format(subject=p["subject"], title=p["title"], style=CAT["styles"][p["line"]])


def mockup_prompt(p):
    return CAT["mockup_template"].format(scene=p["scene"])


def generate(key, model, prompt, aspect, size, out, refs=()):
    parts = [{"inline_data": {"mime_type": "image/png" if str(r).endswith(".png") else "image/jpeg",
                              "data": base64.b64encode(pathlib.Path(r).read_bytes()).decode()}} for r in refs]
    parts.append({"text": prompt})
    body = {"contents": [{"parts": parts}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect, "imageSize": size}}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(), headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.loads(r.read())
    for part in data["candidates"][0]["content"]["parts"]:
        if "inlineData" in part:
            out.write_bytes(base64.b64decode(part["inlineData"]["data"]))
            print("saved", out)
            return
    print("no image returned for", out, file=sys.stderr)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("what", choices=["covers", "mockups", "hero", "prompts"])
    a.add_argument("--only", default="")
    a.add_argument("--model", default="gemini-nano-banana-3")
    a.add_argument("--size", default="2K")
    a.add_argument("--out", default=str(HERE / "out"))
    a.add_argument("--key-file", default="")
    args = a.parse_args()

    only = {h.strip() for h in args.only.split(",") if h.strip()}
    products = [p for p in CAT["products"] if not only or p["handle"] in only]
    out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)

    if args.what == "prompts":
        for p in products:
            print(f"## {p['title']}\nCOVER: {cover_prompt(p)}\nMOCKUP: {mockup_prompt(p)}\n")
        print("## Homepage\n" + CAT["homepage_hero"]["prompt"])
        return

    key = os.environ.get("GEMINI_API_KEY") or (pathlib.Path(args.key_file).read_text().strip() if args.key_file else "")
    if not key:
        sys.exit("Set GEMINI_API_KEY or pass --key-file.")

    if args.what == "covers":
        for p in products:
            generate(key, args.model, cover_prompt(p), "1:1", args.size, out / f"{p['file']}.png")
    elif args.what == "mockups":
        for p in products:
            ref = out / f"{p['file']}.png"
            if not ref.exists():
                print("missing flat cover, run covers first:", ref, file=sys.stderr); continue
            generate(key, args.model, mockup_prompt(p), "1:1", args.size, out / f"{p['file']}-book.png", refs=[ref])
    elif args.what == "hero":
        h = CAT["homepage_hero"]
        generate(key, h["model"], h["prompt"], h["aspect"], h["size"], out / f"{h['file']}.png")


if __name__ == "__main__":
    main()
