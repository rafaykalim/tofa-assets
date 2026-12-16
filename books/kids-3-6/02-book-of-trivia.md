# {NAME}'s Book of Trivia

**Ages:** 3–6 (read with a grown-up) · **Genre:** Educational / personalized facts · **Personalization:** Very high
**Story in one line:** A personal encyclopedia about one child: their birthday, their age, the year they were born and the things they love, with {NAME} as the guide on every page.

## Buyer inputs

| Input | Type | Used for |
| --- | --- | --- |
| `{NAME}` | Text, required | Everywhere |
| `{BIRTHDAY}` | Date picker, required | Spreads 2–7 and 15 |
| `{I1}`, `{I2}`, `{I3}`: three interests | Pick from 12, required | Spreads 8–14 |
| Child avatar | Avatar builder, required | Every page |
| Dedication | Short text, optional | Page 3 |
| Final photo | Image upload, optional | Page 38 |

**Values worked out automatically from the birthday:** `{AGE}`, `{BIRTH_YEAR}`, `{BIRTH_WEEKDAY}`, `{DAYS_OLD}` (as of the print date), `{STAR_SIGN}`, `{BIRTHSTONE}`, `{BIRTH_FLOWER}`, `{SEASON}` (northern hemisphere unless the buyer chooses otherwise).

## Fact rules (important)
1. **Every fact is checked against a reliable source before printing.** The source is logged in the order file, not printed in the book.
2. Facts must be kind, cheerful and right for a 3–6-year-old: no disasters, wars, deaths or scary news, even if they happened on the birthday.
3. **Researched slots** (marked 🔎) are filled per order. The researcher picks from encyclopedias, NASA, National Geographic, Guinness World Records, museum sites and similar.
4. **Fixed slots** (marked ✔) use the vetted bank at the end of this file. The facts in that bank are well established, but should still be re-checked once before launch.
5. Big numbers use "about" and are rounded (for example "about 2,000 days").

## [STYLE]
A colourful educational picture book. Playful infographics, chunky friendly diagrams, cartoon icons, big bold shapes and lots of white space. Bright primary-pastel palette (tomato red, sunny yellow, sky blue, leaf green and a soft purple), with clean gouache-textured illustrations. {NAME} appears on every page as a cartoon guide: pointing, measuring, holding a magnifying glass or riding the facts. The look is fun and clear, like a children's encyclopedia made just for them. Numbers and words are typeset later, so the art leaves empty labels, bubbles and panels where the text goes.

## [CAST]
- `{NAME}`: a {AGE}-year-old child with {SKIN_TONE} skin, {HAIR_COLOUR} {HAIR_STYLE} hair, {EYE_COLOUR} eyes{GLASSES}, wearing a yellow explorer's vest over {OUTFIT}, with a magnifying glass.
- **Fact the owl:** a small round blue owl with big glasses who sits on {NAME}'s shoulder and gives "Did you know?" facts.

**Page layout:** unlike the story books, most spreads here are **two single pages**, each with its own fact panel, so there are more facts per spread. Each single page is generated at 1:1.

---

## Page 1 · Front cover
**Title (typeset):** {NAME}'s Book of Trivia
**Prompt:** Square. {NAME} stands on a giant open book, holding up a magnifying glass, with Fact the owl on {their} shoulder. Icons for the three chosen interests burst out of the book like fireworks. Calm band at top for the title.

## Page 2 · Inside front cover
**Prompt:** Endpaper of small doodled question marks, lightbulbs, stars, numbers-free dice shapes and tiny icons of the three interests.

## Page 3 · Dedication ✎
**Text:** {DEDICATION}. *Default:* "For {NAME}, the most interesting person in the whole world."
**Prompt:** Fact the owl holding a tiny blank banner, small and centred.

---

### Spread 1 · pages 4–5 · Hello, {NAME}!
**Text:** This book is all about the most interesting person we know: YOU, {NAME}! Let's find out some amazing things about you and the world. Ready? Let's go!
**Prompt:** One spread. {NAME} waves hello from the centre of a big colourful world map (no labels), with Fact the owl flying beside {them} and question marks and stars floating around. Calm area for text.

### Spread 2 · pages 6–7 · Your birthday ✔
**Page 6 text:** You were born on {BIRTHDAY}, a {BIRTH_WEEKDAY}! That was in {SEASON}.
**Page 7 text:** Your birthstone is {BIRTHSTONE}, and your birth flower is {BIRTH_FLOWER}.
**Prompts:** (6) {NAME} beside a giant calendar page with a big blank circle (the date is typeset), plus a {SEASON} scene through a window. (7) {NAME} holding a sparkling {BIRTHSTONE} gem as big as {their} head, with a bunch of {BIRTH_FLOWER}.

### Spread 3 · pages 8–9 · Your star sign ✔
**Page 8 text:** Your star sign is {STAR_SIGN}! Its symbol is {STAR_SYMBOL}.
**Page 9 text:** People have been looking at the {STAR_SIGN} stars for thousands of years. On a clear night, you could look for them too!
**Prompts:** (8) {NAME} sitting on a crescent moon beside a big friendly cartoon of the {STAR_SIGN} symbol. (9) {NAME} and a grown-up with a telescope on a hill, a constellation drawn in dots in the sky (stylised, not exact).
*(Keep this to fun facts about the stars and symbol only. No personality predictions.)*

### Spread 4 · pages 10–11 · The year you were born 🔎
**Page 10 text:** You were born in {BIRTH_YEAR}! That same year... {FACT_YEAR_1}
**Page 11 text:** And... {FACT_YEAR_2} Plus... {FACT_YEAR_3}
**Researcher brief:** three cheerful, verifiable facts from {BIRTH_YEAR}, such as a new animal species discovered, a space mission or Mars rover milestone, a new record, a popular new invention, or a Lunar New Year animal (fixed: Year of the ...). Nothing sad or political.
**Prompts:** (10) {NAME} jumping out of a giant birthday present with "{BIRTH_YEAR}" left blank on the tag. (11) A three-panel infographic with icons matching the three facts.

### Spread 5 · pages 12–13 · You in numbers ✔
**Page 12 text:** You are {AGE} years old. That's about {DAYS_OLD} days!
**Page 13 text:** Your heart beats about 100 times every minute. That's about 144,000 times a day! *(the child figures are fixed approximations for this age range)*
**Prompts:** (12) {NAME} standing next to a tall stack of calendar pages taller than {them}. (13) A friendly cartoon heart with a smile, beating, with {NAME} listening through a toy stethoscope.

### Spread 6 · pages 14–15 · Things that are {AGE} too 🔎 / ✔
**Text:** Do you know what else is {AGE}? {FACT_AGE_1} And {FACT_AGE_2}!
**Researcher brief:** fun things that are the same age as the child (a famous zoo animal born the same year, a children's show, a landmark or bridge opened that year, a robot launched). Fallback (✔): "A {AGE}-year-old elephant is about as tall as a grown-up!" (use only for ages where true)
**Prompt:** Single spread. {NAME} at a pretend birthday party with the "same age" friends (animal, robot, building) all wearing party hats.

### Spread 7 · pages 16–17 · Happy birthday, world! 🔎
**Text:** On your birthday, {BIRTH_DAY_MONTH}, lots of other wonderful things happened too! {FACT_BDAY_1} {FACT_BDAY_2}
**Researcher brief:** two kid-friendly "on this day" facts for the day and month (any year): an invention, a first flight, a famous book published, a national day celebrated somewhere, or the birthday of a well-known children's author or scientist.
**Prompt:** {NAME} blowing out candles on a giant cake while little icons of the two facts float in the candle smoke. Calm area for text.

### Spreads 8–13 · pages 18–29 · Your three favourite things ✔
Two spreads per interest, in order: {I1} (spreads 8–9), {I2} (10–11), {I3} (12–13). Each spread is two single pages with one fact each, so there are four facts per interest. Text and prompts come from the interest bank below.

### Spread 14 · pages 30–31 · Record breakers 🔎 / ✔
**Text:** Here's a world record about something you love: {RECORD_1}. Maybe one day YOU'LL set a record too!
**Researcher brief:** one Guinness World Record or natural record linked to {I1} or {I2}, checked on the Guinness site or an equivalent source. Fallback (✔): the record line from the interest bank.
**Prompt:** {NAME} on a winners' podium holding a gold trophy, with an icon of the record beside {them}. Calm area for text.

### Spread 15 · pages 32–33 · Every year of you ✔ / 🔎
**Text:** A timeline of you! Age 0: Hello, world! · Age 1: First steps (probably wobbly!) · Age 2: ... up to {AGE}. *(The buyer can edit each year's line.)* Default lines: 0 "You were born!" · 1 "You learned to walk!" · 2 "You learned lots of new words!" · 3 "You asked 'why?' about a million times!" · 4 "You got super creative!" · 5 "You were ready for big adventures!" · 6 "You became a reader!"
**Prompt:** A winding road across both pages with milestone stones (blank labels), and a growing {NAME} walking along it, getting a bit bigger at each stone. Simple, cheerful.

### Spread 16 · pages 34–35 · Quiz time!
**Text:** Can you remember? 1. What day of the week were you born on? 2. What is your birthstone? 3. Name one fact about {I1}! 4. How old are you in days? *(Answers upside down at the bottom.)*
**Prompt:** {NAME} as a game-show host at a colourful podium, with Fact the owl holding blank answer cards. Calm panels for quiz text.

### Spread 17 · pages 36–37 · The best fact of all
**Text:** There are billions of amazing facts in the world. But the most amazing fact of all is this: there's only ONE {NAME}, and that's YOU!
**Prompt:** {NAME} standing on top of a globe with arms raised, confetti and stars everywhere, Fact the owl cheering. Calm sky for text.

## Page 38 · Closing photo ✎
**Text:** "Fact: we love you, {NAME}."
**Layout:** The buyer's photo in a frame shaped like a fact card. Without a photo: Fact the owl holding a heart.

## Page 39 · Inside back cover
Same endpaper as page 2.

## Page 40 · Back cover
**Prompt:** Square. A big question mark made of tiny icons from all twelve interests. A clean band for the logo.

---

## Interest bank (spreads 8–13; four facts per interest plus a record fallback)
All facts below are well-established, kid-safe general knowledge. Re-check each one once before launch.

**Dinosaurs:** (1) Some dinosaurs were as small as a chicken! (2) Birds are living relatives of dinosaurs. (3) Stegosaurus had a brain about the size of a walnut... or maybe a lime! (4) Dinosaurs lived on every continent, even Antarctica. *Record fallback:* Argentinosaurus is one of the biggest land animals ever found.
**Space:** (1) The Sun is a star! (2) Over a thousand Earths could fit inside Jupiter. (3) A day on Venus is longer than its year. (4) Footprints on the Moon can last a very long time because there's no wind to blow them away. *Record fallback:* Olympus Mons on Mars is the tallest volcano we know of in the solar system.
**Animals:** (1) An octopus has three hearts. (2) Cows have best friends. (3) A group of flamingos is called a "flamboyance." (4) Sloths can hold their breath longer than dolphins. *Record fallback:* The cheetah is the fastest land animal.
**Sports:** (1) A football (soccer) game has 22 players on the field at once. (2) The first modern Olympics were held in 1896. (3) Basketball was invented using a peach basket! (4) A tennis ball is fuzzy so it flies through the air better. *Record fallback:* A marathon is about 42 kilometres long.
**Science:** (1) Water can be ice, liquid or steam. (2) Lightning is hotter than the surface of the Sun. (3) A rainbow happens when sunlight passes through raindrops. (4) Your bones are always growing and changing. *Record fallback:* Light is the fastest thing in the universe.
**Nature:** (1) Trees can talk to each other through their roots and fungi. (2) Bamboo is one of the fastest-growing plants on Earth. (3) Every snowflake has six sides. (4) Some flowers close up at night. *Record fallback:* The tallest trees in the world are redwoods.
**History:** (1) The ancient Egyptians built the pyramids thousands of years ago. (2) People have been baking bread for thousands of years. (3) The first people to fly an aeroplane were the Wright brothers in 1903. (4) Knights wore armour that could weigh as much as a big dog. *Record fallback:* The Great Wall of China is the longest wall ever built.
**Geography:** (1) There are seven continents. (2) The Pacific is the biggest ocean. (3) Mount Everest is the tallest mountain above sea level. (4) Some deserts are cold! *Record fallback:* The Nile and the Amazon are the two longest rivers in the world.
**Cars and vehicles:** (1) The first cars didn't have steering wheels; some had a stick called a tiller. (2) Trains can be longer than a whole street. (3) Fire engines carry their own water. (4) Some planes can fly higher than the clouds. *Record fallback:* Rocket-powered cars have gone faster than the speed of sound.
**Inventions:** (1) The light bulb lets us read at night. (2) The wheel is one of the oldest inventions in the world. (3) Velcro was inspired by burrs sticking to a dog's fur. (4) The first computers were as big as a room! *Record fallback:* The printing press helped share books with the whole world.
**Ocean life:** (1) The blue whale is the biggest animal that has ever lived. (2) Starfish don't have brains. (3) Some fish can glow in the dark. (4) Sea otters hold hands while they sleep. *Record fallback:* The Mariana Trench is the deepest part of the ocean.
**Art and creativity:** (1) People painted on cave walls tens of thousands of years ago. (2) Mixing blue and yellow paint makes green. (3) Some artists paint with their feet or mouths. (4) The colour orange was named after the fruit! *Record fallback:* The Mona Lisa is one of the most famous paintings in the world.

**Prompt pattern for interest pages:** a single page showing {NAME} interacting with the fact in a playful way, for example riding a blue whale, measuring a dinosaur with a tape measure, or holding hands with a sea otter. Big, simple and colourful, with a blank fact panel at the top or bottom.
