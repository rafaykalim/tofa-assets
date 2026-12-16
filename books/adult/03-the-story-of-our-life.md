# {PARTNER}, The Story of Our Life

**Audience:** Adult · **Genre:** Romance / Scrapbook · **Personalization:** Very high
**Story in one line:** A scrapbook of a relationship, from the first time they met to the future still ahead, written to the partner as "you."

## Buyer inputs

| Input | Type | Used for |
| --- | --- | --- |
| `{PARTNER}`, `{BUYER}` | Text, required | Everywhere |
| Both avatars | Avatar builder, required | Every illustrated Polaroid |
| `{MET_PLACE}`: where we first met | Short text, required | Spread 1 |
| `{HOW_MET}`: how we met | Through friends / at school / at work / online / by chance / other, optional | Spread 1 text |
| `{MILESTONES}` | Multi-select, required (at least 2): first date, first trip, moving in, engagement, wedding, new home, first child, a pet, a big move | Spreads 2–12 |
| Favourite shared activities | Multi-select, optional | Spread 8 |
| `{PLACES}` | Multi-select or short text, optional, up to 3 | Spreads 4–5 |
| Children | Names, optional avatars, optional | Postcard spread 11 |
| Pets | Names, optional avatars, optional | Postcard spread 11 |
| Personal photos | Up to 20 uploads, optional | Any Polaroid slot marked 📷 |
| Dedication | Short text, optional | Page 3 |
| Final photo | Image upload, required | Page 38 |

**How photos work:** every Polaroid slot marked 📷 has a default illustration. If the buyer uploads a photo for that moment, the photo replaces the illustration and keeps the same Polaroid frame, tilt, tape and caption. That way the book looks complete with zero photos and better with many.

## [STYLE]
A vintage handmade scrapbook, photographed flat from above. Kraft and cream paper backgrounds, washi tape, paper clips, ticket stubs, pressed flowers, postage stamps, string, doodled hearts and arrows. Every picture is a Polaroid-style print with a white border, slightly tilted, some overlapping, with soft shadows. Illustrations inside the Polaroids are warm, slightly faded hand-painted gouache in a gentle realistic style, like old film photos turned into paintings. The look is personal, imperfect, nostalgic and real. Handwritten captions are typeset later in a handwriting font, so leave blank white Polaroid bottoms and blank paper notes.

## [CAST]
- `{PARTNER}`: an adult with {SKIN_TONE_P} skin, {HAIR_COLOUR_P} {HAIR_STYLE_P} hair, {EYE_COLOUR_P} eyes{GLASSES_P}{FACIAL_HAIR_P}.
- `{BUYER}`: an adult with {SKIN_TONE_B} skin, {HAIR_COLOUR_B} {HAIR_STYLE_B} hair, {EYE_COLOUR_B} eyes{GLASSES_B}{FACIAL_HAIR_B}.
- Outfits change from scene to scene, as in real life. Faces, hair and skin tone stay the same.

**Note on prompts:** each spread is generated as the full scrapbook background with empty Polaroid frames. Each 📷 illustration is generated separately at 1:1 and placed into its frame in the layout step.

---

## Page 1 · Front cover
**Title (typeset on a paper label):** {PARTNER}, The Story of Our Life
**Prompt:** Square. The cover of a worn kraft-paper scrapbook tied with twine. A single Polaroid of the couple laughing (📷 cover) is taped slightly off-centre, with a pressed flower and a ticket stub tucked beside it. Leave a blank cream paper label at the top for the title.

## Page 2 · Inside front cover
**Prompt:** Kraft paper scattered with doodled hearts, stars and small arrows in pencil and red pen, plus two pieces of washi tape. No characters.

## Page 3 · Dedication ✎
**Text:** {DEDICATION}. *Default if left blank:* "This is our story so far. I can't wait to fill the rest of the pages with you. — {BUYER}"
**Prompt:** Cream lined notebook paper torn from a pad and taped at an angle onto kraft paper, blank for handwritten text. A small paper heart clipped to the corner.

---

### Spread 1 · pages 4–5 · The first time we met ✎ 📷
**Text:** It started at {MET_PLACE}. You probably don't remember what I was wearing. I remember everything about you.
**Alternatives by `{HOW_MET}`:** Through friends: "Our friends introduced us. I owe them forever." · Online: "It started with a message. I'm so glad I sent it." · By chance: "We weren't supposed to meet. I'm so glad we did."
**Note (paper tag):** "Day one ♡"
**Layout:** One big Polaroid on the left; a ticket stub, map pin and note card on the right.
**📷 default:** The couple meeting for the first time at {MET_PLACE}, shaking hands or catching each other's eye, slightly shy, warm faded light.

### Spread 2 · pages 6–7 · Our first date ✎ 📷📷
**Text:** Our first date. I was nervous. You were nervous. The waiter was definitely nervous for us.
**Note:** "I knew right then."
**Layout:** Two overlapping Polaroids, a receipt and a matchbook.
**📷 defaults:** (1) The couple across a small café table, laughing over coffee. (2) Walking side by side down a street at night, close but not yet holding hands.

### Spread 3 · pages 8–9 · Falling for you ✎ 📷📷📷
**Text:** Then came the late-night phone calls, the "just one more episode," and the moment I realised I didn't want to be anywhere you weren't.
**Note:** "3 a.m. phone calls (worth it)"
**Layout:** A strip of three photo-booth pictures, plus a scribbled list.
**📷 default:** A photo-booth strip of the couple: a silly face, a laugh, a kiss on the cheek.

### Spreads 4–5 · pages 10–13 · Places we've been ✎ 📷📷📷
**Text (spread 4):** We've collected places like souvenirs: {PLACE_1}, {PLACE_2}, {PLACE_3}. Every one is better because you were in it.
**Text (spread 5):** My favourite travel memory isn't a view. It's you, falling asleep on my shoulder on the way home.
**Notes:** Postage stamps, boarding passes and a folded map (all blank, with no readable text).
**📷 defaults:** One Polaroid per place: the couple in front of a recognisable landscape or landmark for each `{PLACE}`; if none are given, a beach, a mountain and a city. Spread 5: the couple asleep on a train, leaning together.

### Spread 6 · pages 14–15 · The things we've done ✎ 📷📷
**Text:** We've tried new things together, failed at a few of them, and laughed about all of them.
**Layout:** Two Polaroids from the chosen milestones or activities, plus a checklist on notebook paper (the ticked items are typeset from the activities picked).
**📷 defaults:** The couple doing the first two chosen activities (hiking, cooking, concerts, sports and so on).

### Spread 7 · pages 16–17 · Little things you do ✎
**Text:** The little things you do that I love: [typeset list of 5, chosen from a bank or written by the buyer]. I've noticed every one.
**List bank:** the way you laugh at your own jokes · how you always save me the last bite · your terrible singing in the car · the way you hold my hand without thinking · how you make me tea without asking · how you're grumpy before coffee · the way you look at me when you think I'm not looking
**Layout:** A handwritten list on a large index card, surrounded by small doodles.
**Prompt:** Scrapbook spread with a large blank index card, a pressed flower and a few small hand-drawn doodles: a teacup, a music note and a heart.

### Spread 8 · pages 18–19 · Us, on a regular Tuesday ✎ 📷📷📷📷
**Text:** Not every memory is a big one. Some of my favourites are just us, on a regular Tuesday.
**Layout:** A loose collage of four small Polaroids.
**📷 defaults:** Cooking together, reading on the sofa, grocery shopping, brushing teeth side by side.

### Spread 9 · pages 20–21 · Our home ✎ 📷
**Text:** Then we made a home. The furniture didn't match and the boxes took months to unpack, but it was ours.
*(Shown if "moving in" or "new home" is chosen. Otherwise use the "Us against the world" alternative: "Wherever we are, home is wherever you are.")*
**📷 default:** The couple sitting on the floor of an empty room surrounded by moving boxes, eating pizza from the box.

### Spread 10 · pages 22–23 · Big days ✎ 📷📷
**Text:** And then the big days: the ones we'll be telling stories about for the rest of our lives.
**Layout:** Two Polaroids for the biggest chosen milestones (engagement, wedding, first child). If none are chosen, use "a day we'll never forget": the couple dancing at a party.
**📷 defaults:** An engagement (one kneeling, the other covering their mouth in surprise); a wedding (the couple under a floral arch); a first child (the couple holding a newborn wrapped in a blanket).

### Spread 11 · pages 24–25 · Postcards from the family ✎ 📷
**Text:** Shown as two vintage postcards, written in the voice of the couple's children and/or pets.
- **From a child:** "Dear {PARTNER}, thank you for the bedtime stories and pancakes. You're the best. Love, {CHILD_NAME}"
- **From a pet:** "Dear {PARTNER}, I love you most when you drop food. Woof (or meow). Love, {PET_NAME}"
- If there are neither children nor pets, swap in "Postcards from our friends": "Dear {PARTNER}, thank you for making our {BUYER} so happy. — Everyone who loves you both"
**Layout:** Two postcards with blank stamps, one showing illustrated art on its front.
**📷 default:** The family together: the couple with their children (child avatars) and/or pet on a sofa.

### Spread 12 · pages 26–27 · The hard days too ✎
**Text:** We've had hard days too. I wouldn't trade a single one, because I got to have them with you.
**Prompt:** A quieter scrapbook spread: a single Polaroid of the couple holding hands under an umbrella in the rain (📷 default), one dried leaf and a folded note.

### Spread 13 · pages 28–29 · Notes to you ✎
**Text:** A few notes I've been saving:
"You make the best coffee." · "I love your laugh." · "Thank you for everything." · "Still my favourite person." (four tickets, editable)
**Prompt:** Four blank sticky notes and folded paper notes taped across kraft paper, each a different colour, with a doodled heart here and there.

### Spread 14 · pages 30–31 · Right now ✎ 📷
**Text:** And here we are now, right in the middle of our story. It's my favourite chapter so far.
**📷 default:** A recent-feeling portrait: the couple close together, smiling at the camera, in casual clothes at home.

### Spread 15 · pages 32–33 · Still to come ✎
**Text:** There are so many pages still to fill: places we haven't been, things we haven't tried, mornings we haven't woken up to yet.
**Layout:** Three empty Polaroid frames with typeset captions: "next trip," "someday" and "when we're old."
**Prompt:** A scrapbook spread with three empty white Polaroid frames held by washi tape, a pencil and a fresh roll of film.

### Spread 16 · pages 34–35 · Someday ✎ 📷
**Text:** Someday, when we're grey and slow, I hope we're still sitting on a porch somewhere, flipping through this book.
**📷 default:** The same couple, elderly (grey hair, same faces and skin tone), on a porch swing reading a scrapbook together.

### Spread 17 · pages 36–37 · The best part ✎
**Text:** Of all the pages in this book, my favourite part is the same on every one: you. I love you, {PARTNER}.
**Prompt:** Big closing spread: dozens of small Polaroids (miniatures of earlier spreads) arranged in a heart shape across kraft paper, with twine connecting them, keeping the fold clear.

## Page 38 · Final photo (required) 📷
**Text:** "To be continued... — {BUYER} ♡"
**Layout:** The buyer's final photo as a large Polaroid taped at the centre.

## Page 39 · Inside back cover
Kraft paper with a few doodles and a pocket made of paper. Blank.

## Page 40 · Back cover
**Prompt:** The back of the worn scrapbook with twine, a small stamp-style heart and a blank band at the bottom for the logo.
