# Tofa book catalogue: stories and image prompts

There are 16 books, each with its own Markdown file. Each file holds:
- the story text for every page
- the prompt for every illustration
- the cover and back cover
- the inputs the buyer fills in

Review the files first, then batch-generate the art and PDFs from them.

| Folder | Books |
| --- | --- |
| `adult/` | Christmas Past, Present and Future · No One Else But You · The Story of Our Life |
| `kids-0-3/` | Goodnight · The Mighty X-o-Raptor · X and the Beanstalk |
| `kids-3-6/` | Journey Through the Universe · Book of Trivia · Giant Steps |
| `kids-6-9/` | The Great X · The Academy of Extraordinary Things · The Little Explorer · The Night the Stars Went Missing |
| `kids-9-12/` | The Atlas of Forgotten Worlds · The Guardians of the Hidden Kingdom · The Last Hour of Tomorrow |

## Page layout used by every book (40 pages)

| Pages | What goes there |
| --- | --- |
| 1 | Front cover |
| 2 | Inside front cover (endpaper pattern) |
| 3 | Title page and dedication |
| 4–37 | 17 two-page spreads (the story) |
| 38 | Closing message and the buyer's photo |
| 39 | Inside back cover (same endpaper as page 2) |
| 40 | Back cover |

Each spread is one wide illustration across two square pages, with the text set on top in a calm area of the picture. A few books swap individual spreads for single pages where the format needs it; those are marked in the file.

## How a prompt is built

Each book file defines three blocks once, and every page prompt is assembled from them:

`[STYLE]` + `[CAST]` + the page's scene + `[RULES]`

- **[STYLE]** is the book's art style. It is written out at the top of each file.
- **[CAST]** describes each character from the buyer's avatar. The builder fills in the slots below.
- **[RULES]** is the same for every book:
  > No words, letters or numbers anywhere in the image. Keep the centre 6% of the width (the book's fold) free of faces and important details. Leave a calm, uncluttered area for text where the page notes say. Same character faces, hair, skin tone and outfits as the reference sheet.

### Avatar slots (filled by the avatar builder)

`{NAME}`, `{AGE}`, `{SKIN_TONE}`, `{HAIR_COLOUR}`, `{HAIR_STYLE}`, `{EYE_COLOUR}`, `{GLASSES}`, `{FACIAL_HAIR}`, `{OUTFIT}`, `{ACCESSORY}`

A character line is written like this:
`{NAME}: a {AGE}-year-old child with {SKIN_TONE} skin, {HAIR_COLOUR} {HAIR_STYLE} hair, {EYE_COLOUR} eyes{GLASSES}, wearing {OUTFIT}{ACCESSORY}.`

Pronouns in the story are written `{they}`, `{them}`, `{their}` and `{they're}`. The builder swaps them for he/him/his or she/her/hers when the buyer picks one; otherwise they stay as they/them.

## Production notes

1. **Character sheet first.** For each order, generate one character sheet per avatar: front view, side view and three expressions on a plain background. Pass that sheet as the reference image with every page prompt. This is what keeps faces consistent across 40 pages.
2. **Aspect ratios.**
   - Spreads are 2:1. Generate them at 21:9 and crop the sides, or at 16:9 and extend the top and bottom.
   - Covers and single pages are 1:1.
   - All art is made at 2K and upscaled for print.
3. **Text is typeset, not drawn.** Covers leave a clear band for the title; the title and story text are laid over the art in the PDF step. This keeps names spelled correctly every time.
4. **Story text is a starting point.** Every page marked ✎ can be changed by the buyer, either by picking one of the listed alternatives or by typing a short custom line.
5. **Print size.** These files are written for 40 pages. The store currently says 8.5 × 8.5 in and 32 pages, so the product details need updating once the new books launch.
