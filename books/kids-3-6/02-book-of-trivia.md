# {NAME}'s Book of Trivia

**Ages:** 3–6 (read with a grown-up), and fun up to about 9 · **Genre:** Educational / personalized facts · **Personalization:** Very high
**Story in one line:** A fact-packed encyclopedia about one child: their birthday, their age in heartbeats and kilometres, the year they were born, and more than 30 jaw-dropping facts about the three things they love, with {NAME} and Fact the owl as guides.

## Buyer inputs

| Input | Type | Used for |
| --- | --- | --- |
| `{NAME}` | Text, required | Everywhere |
| `{BIRTHDAY}` | Date picker, required | Spreads 2–7, 15 and 16 |
| `{I1}`, `{I2}`, `{I3}`: three interests | Pick from 12, required | Spreads 8–14 and 16 |
| Child avatar | Avatar builder, required | Every page |
| Dedication | Short text, optional | Page 3 |
| Final photo | Image upload, optional | Page 38 |

**Values worked out automatically from the birthday** (all rounded and printed with "about"):
- `{AGE}`, `{BIRTH_YEAR}`, `{BIRTH_WEEKDAY}`, `{DAYS_OLD}` (as of the print date), `{STAR_SIGN}`, `{STAR_SYMBOL}`, `{BIRTHSTONE}`, `{BIRTH_FLOWER}`, `{SEASON}` (northern hemisphere unless the buyer chooses otherwise).
- `{WEEKDAY_FACT}`: from the weekday bank at the end of this file.
- `{BIRTHSTONE_FACT}`: from the birthstone bank at the end of this file.
- `{ZODIAC_ANIMAL}`: the Lunar New Year animal for the birthday. Babies born in January or early February belong to the year before, so use the real Lunar New Year date for that year.
- `{WORLD_POP}`: world population in the birth year, from the UN figures (about 7.4 billion in 2015, 7.8 billion in 2020, 8 billion from late 2022, about 8.2 billion in 2025).
- `{HEARTBEATS}`: days old × 144,000 (a young child's heart beats about 100 times a minute). For example, 2,000 days → "about 288 million".
- `{BREATHS}`: days old × 36,000 (about 25 breaths a minute). For example, 2,000 days → "about 72 million".
- `{SUN_KM}`: days old ÷ 365.25 × 940 million km (one trip around the Sun). For example, 5 years → "about 4.7 billion kilometres".
- `{HAIR_CM}`: age in months × 1 cm (hair grows about 1 centimetre a month).

## Fact rules (important)
1. **Every fact is checked against a reliable source before printing.** The source is logged in the order file, not printed in the book.
2. Facts must be kind, cheerful and right for a 3–6-year-old: no disasters, wars, deaths or scary news, even if they happened on the birthday.
3. **Researched slots** (marked 🔎) are filled per order. The researcher picks from encyclopedias, NASA, National Geographic, Guinness World Records, museum sites and similar.
4. **Fixed slots** (marked ✔) use the vetted banks at the end of this file. Every fact in them is well established; re-check each one once before launch.
5. Big numbers use "about" and are rounded (for example "about 2,000 days").
6. **Lots of words is fine in this book.** Each page carries a main fact in big type plus two or three smaller "Did you know?" bubbles from Fact the owl. Leave room for them in the art.

## [STYLE]
A colourful educational picture book. Playful infographics, chunky friendly diagrams, cartoon icons, big bold shapes and lots of white space. Bright primary-pastel palette (tomato red, sunny yellow, sky blue, leaf green and a soft purple), with clean gouache-textured illustrations. {NAME} appears on every page as a cartoon guide: pointing, measuring, holding a magnifying glass or riding the facts. The look is fun and clear, like a children's encyclopedia made just for them. Numbers and words are typeset later, so the art leaves empty labels, bubbles and panels where the text goes.

## [CAST]
- `{NAME}`: a {AGE}-year-old child with {SKIN_TONE} skin, {HAIR_COLOUR} {HAIR_STYLE} hair, {EYE_COLOUR} eyes{GLASSES}, wearing a yellow explorer's vest over {OUTFIT}, with a magnifying glass.
- **Fact the owl:** a small round blue owl with big glasses who sits on {NAME}'s shoulder and pops up in "Did you know?" bubbles. Fact loves facts so much that he sometimes falls off his perch with excitement.

**Page layout:** unlike the story books, most spreads here are **two single pages**, each with its own fact panel, so there are more facts per spread. Each single page is generated at 1:1.

---

## Page 1 · Front cover
**Title (typeset):** {NAME}'s Book of Trivia
**Prompt:** Square. {NAME} stands on a giant open book, holding up a magnifying glass, with Fact the owl on {their} shoulder. Icons for the three chosen interests burst out of the book like fireworks. Calm band at top for the title.

## Page 2 · Inside front cover
**Prompt:** Endpaper of small doodled question marks, lightbulbs, stars, numbers-free dice shapes and tiny icons of the three interests.

## Page 3 · Dedication ✎
**Text:** {DEDICATION}. *Default:* "For {NAME}, who asks the best questions."
**Prompt:** Fact the owl holding a tiny blank banner, small and centred.

---

### Spread 1 · pages 4–5 · Hello, {NAME}!
**Text:** WARNING: this book is full of facts. Big facts, tiny facts, gross facts and facts so amazing your grown-up might not believe them. And the most amazing facts of all are about YOU, {NAME}!

Hoo-hoo! I'm Fact the owl. Whenever you see me, I've got a "Did you know?" for you. Here's the first one: owls can't move their eyes, so they turn their whole heads instead, almost all the way around!

Ready, {NAME}? Turn the page. Let's find out how amazing you are.
**Prompt:** One spread. {NAME} waves hello from the centre of a big colourful world map (no labels), with Fact the owl flying beside {them}, head turned right round backwards, and question marks and stars floating around. Calm area for text.

### Spread 2 · pages 6–7 · Your birthday ✔
**Page 6 text:** You were born on {BIRTHDAY}. It was a {BIRTH_WEEKDAY}, in the middle of {SEASON}! {WEEKDAY_FACT}

Did you know? On the day you were born, about 360,000 other babies were born all around the world. That's about four new babies every single second!
**Page 7 text:** Your birthstone is {BIRTHSTONE}. {BIRTHSTONE_FACT}

Your birth flower is {BIRTH_FLOWER}. Every month has its own stone and its own flower, and these two belong to you.
**Prompts:** (6) {NAME} beside a giant calendar page with a big blank circle (the date is typeset), a {SEASON} scene through a window, and a crowd of tiny cartoon babies in blankets waving from a cloud. (7) {NAME} holding a sparkling {BIRTHSTONE} gem as big as {their} head, with a bunch of {BIRTH_FLOWER}.

### Spread 3 · pages 8–9 · Your star sign ✔
**Page 8 text:** Your star sign is {STAR_SIGN}, and its symbol is {STAR_SYMBOL}! The twelve star signs are named after groups of stars called constellations. People have been joining up the stars into pictures for thousands of years.
**Page 9 text:** Did you know? There are 88 official constellations in the sky. The stars in them look close together, but some are much, much farther away than others.

And here's a big one: some starlight is so old that it left its star before your grandparents were born. When you look at the stars, you are looking back in time!
**Prompts:** (8) {NAME} sitting on a crescent moon beside a big friendly cartoon of the {STAR_SIGN} symbol. (9) {NAME} and a grown-up with a telescope on a hill, a constellation drawn in dots in the sky (stylised, not exact).
*(Keep this to fun facts about the stars and symbol only. No personality predictions.)*

### Spread 4 · pages 10–11 · The year you were born 🔎
**Page 10 text:** You were born in {BIRTH_YEAR}, the Year of the {ZODIAC_ANIMAL}! When you arrived, there were about {WORLD_POP} people on Earth, and now there was one more: you.

That same year... {FACT_YEAR_1}
**Page 11 text:** And in {BIRTH_YEAR}... {FACT_YEAR_2}

Plus... {FACT_YEAR_3}

What a year!
**Researcher brief:** three cheerful, verifiable facts from {BIRTH_YEAR}, such as a new animal species discovered, a space mission or Mars rover milestone, a new world record, a popular new invention, a baby animal born at a famous zoo, or a new dinosaur named. Nothing sad or political.
**Prompts:** (10) {NAME} jumping out of a giant birthday present with "{BIRTH_YEAR}" left blank on the tag, a friendly cartoon {ZODIAC_ANIMAL} peeking from behind it. (11) A three-panel infographic with icons matching the three facts.

### Spread 5 · pages 12–13 · You in numbers ✔
**Page 12 text:** You are {AGE} years old. That's about {DAYS_OLD} days, and about {DAYS_OLD} sleeps!

Every day, the Earth spins around once, so you have been spun around about {DAYS_OLD} times. Every year, the Earth goes all the way around the Sun, so you have already travelled about {SUN_KM} through space. Not bad for someone who hasn't learned to drive!
**Page 13 text:** Your heart has beaten about {HEARTBEATS} times. You have breathed in and out about {BREATHS} times. And if nobody had ever cut your hair, it could be about {HAIR_CM} centimetres long by now!

Did you know? A blue whale's heart beats only about 2 times a minute when it dives. A hummingbird's can beat more than 1,000 times a minute!
**Prompts:** (12) {NAME} standing next to a tall stack of calendar pages taller than {them}, the Earth spinning beside {them} like a top. (13) A friendly cartoon heart with a smile, beating, with {NAME} listening through a toy stethoscope, and a tiny hummingbird zooming past.

### Spread 6 · pages 14–15 · Things that are {AGE} too 🔎 / ✔
**Text:** Do you know what else is {AGE}? {FACT_AGE_1} And {FACT_AGE_2}!

Happy birthday to all of you! Did you know? A giant tortoise named Jonathan has been alive for more than 190 years, so he is about the oldest land animal in the world. He'd need a LOT of candles.
**Researcher brief:** fun things that are the same age as the child (a famous zoo animal born the same year, a children's show, a landmark or bridge opened that year, a robot or space probe launched). Check the Jonathan line on the print date and update his age. Fallback (✔): "A {AGE}-year-old elephant is about as tall as a grown-up!" (use only for ages where true)
**Prompt:** Single spread. {NAME} at a pretend birthday party with the "same age" friends (animal, robot, building) all wearing party hats, and an old tortoise in a party hat looking very pleased.

### Spread 7 · pages 16–17 · Happy birthday, world! 🔎
**Text:** Your birthday, {BIRTH_DAY_MONTH}, is a busy day in history! {FACT_BDAY_1} {FACT_BDAY_2}

Did you know? The "Happy Birthday" song is one of the most-sung songs in the world. People sing it in dozens of languages, so somewhere on Earth, someone is probably singing it right now.
**Researcher brief:** two kid-friendly "on this day" facts for the day and month (any year): an invention, a first flight, a famous book published, a national day celebrated somewhere, or the birthday of a well-known children's author, scientist or athlete.
**Prompt:** {NAME} blowing out candles on a giant cake while little icons of the two facts float in the candle smoke. Calm area for text.

### Spreads 8–13 · pages 18–29 · Your three favourite things ✔
Two spreads per interest, in order: {I1} (spreads 8–9), {I2} (10–11), {I3} (12–13). That's four pages per interest. The first page opens with "You love {I1}, {NAME}! Here are some facts even grown-ups don't know." Each page then carries two or three facts from the bank below, ten facts per interest in all, so there are thirty favourite-thing facts in the book. The fourth page of each interest ends with its **Wow!** fact in big type.

### Spread 14 · pages 30–31 · Record breakers 🔎 / ✔
**Text:** Here's a world record about something you love: {RECORD_1}!

More record breakers:
The tallest animal is the giraffe. A grown-up giraffe can be as tall as a two-storey house.
The loudest animal is the sperm whale. Its clicks are the loudest sound any animal makes.
The fastest bird is the peregrine falcon. When it dives, it can go faster than 300 kilometres an hour.
The oldest known tree is a bristlecone pine in California. It's more than 4,000 years old.

Maybe one day YOU'LL set a record too, {NAME}! What would yours be?
**Researcher brief:** one Guinness World Record or natural record linked to {I1} or {I2}, checked on the Guinness site or an equivalent source. Fallback (✔): the record line from the interest bank.
**Prompt:** {NAME} on a winners' podium holding a gold trophy, with an icon of the record beside {them}, and a giraffe, a whale, a falcon and an old twisty tree cheering in the crowd. Calm area for text.

### Spread 15 · pages 32–33 · Every year of you ✔ / 🔎
**Text:** A timeline of YOU! *(One stone per year, up to {AGE}. The buyer can edit each year's line.)*
Age 0: "Hello, world! You were born with about 300 bones. Grown-ups only have 206, because some of yours join together as you grow!"
Age 1: "You took your first wobbly steps. Babies fall over a lot, and that's how they learn!"
Age 2: "You learned new words almost every day!"
Age 3: "You asked 'Why?' about a million times. That's what scientists do too!"
Age 4: "Your imagination went super-size!"
Age 5: "Big-kid adventures began, and you started losing baby teeth (or soon will)!"
Age 6: "You became a reader! Kids have 20 baby teeth, and grow 32 grown-up ones."
Age 7: "You could run, jump, climb and tell a really good joke."
Age 8: "Your brain was almost as big as a grown-up's!"
**Prompt:** A winding road across both pages with milestone stones (blank labels), and a growing {NAME} walking along it, getting a bit bigger at each stone. Simple, cheerful.

### Spread 16 · pages 34–35 · Quiz time!
**Text:** How much do you remember, {NAME}? Ask a grown-up to read the questions. No peeking!
1. What day of the week were you born on?
2. What is your birthstone?
3. About how many times has your heart beaten?
4. How many hearts does an octopus have?
5. True or false: a day on Venus is longer than its year.
6. Which is the fastest land animal?
7. True or false: birds are living dinosaurs.
8. How many bones does a grown-up have?
9. Name one fact about {I1}!
10. Who is the most amazing person in this book?
*Answers (upside down):* 1. {BIRTH_WEEKDAY} · 2. {BIRTHSTONE} · 3. About {HEARTBEATS} · 4. Three · 5. True! · 6. The cheetah · 7. True! · 8. 206 · 9. Look back at pages 18–21! · 10. YOU!
**Prompt:** {NAME} as a game-show host at a colourful podium, with Fact the owl holding blank answer cards and buzzing a buzzer. Calm panels for quiz text.

### Spread 17 · pages 36–37 · The best fact of all
**Text:** Facts that sound made up, but are TRUE: Bananas are berries, but strawberries aren't. Sea otters hold hands when they sleep. A teaspoon of a star called a neutron star would weigh as much as a mountain.

But the most amazing fact of all is this: in the whole history of the world, there has only ever been ONE {NAME}. And that's YOU!
**Prompt:** {NAME} standing on top of a globe with arms raised, confetti and stars everywhere, Fact the owl cheering, a banana, two sleeping otters and a tiny glowing star floating around the edges. Calm sky for text.

## Page 38 · Closing photo ✎
**Text:** "Fact: we love you, {NAME}. Fact checked. 100% true."
**Layout:** The buyer's photo in a frame shaped like a fact card. Without a photo: Fact the owl holding a heart.

## Page 39 · Inside back cover
Same endpaper as page 2.

## Page 40 · Back cover
**Prompt:** Square. A big question mark made of tiny icons from all twelve interests. A clean band for the logo.

---

## Interest bank (spreads 8–13; ten facts per interest, a Wow! fact and a record fallback)
All facts below are well-established, kid-safe general knowledge. Re-check each one once before launch. The tenth fact is the interest's **Wow!** fact.

**Dinosaurs:** (1) The word "dinosaur" means "terrible lizard," but dinosaurs weren't lizards at all. (2) Lots of dinosaurs had feathers. (3) Some dinosaurs were as small as a chicken! (4) Tyrannosaurus rex had teeth as long as a banana. (5) Stegosaurus was as big as a bus, but its brain was only about the size of a lime. (6) Dinosaur fossils have been found on every continent, even icy Antarctica. (7) Dinosaurs lived on Earth for about 165 million years. People have been around for only about 300,000. (8) Some long-necked dinosaurs had necks longer than a school bus. (9) Tyrannosaurus rex lived closer in time to YOU than to Stegosaurus! (10) Birds ARE dinosaurs. Next time you see a pigeon, say hello to a real live dinosaur! *Record fallback:* Argentinosaurus is one of the biggest land animals ever found, about as long as three school buses.
**Space:** (1) The Sun is a star, the closest one to Earth. (2) More than 1,000 Earths could fit inside Jupiter. (3) A day on Venus is longer than its whole year! (4) Footprints on the Moon could last for millions of years, because there's no wind to blow them away. (5) Saturn is so light for its size that it would float in a bathtub, if you could find one big enough. (6) Mars is red because its dust is full of rust. (7) Astronauts on the International Space Station see about 16 sunrises every day. (8) In space, nobody can hear you shout, because there's no air to carry sound. (9) Sunlight takes about 8 minutes to reach Earth, so the sunshine on your face left the Sun 8 minutes ago. (10) There are more stars in the universe than grains of sand on all the beaches on Earth! *Record fallback:* Olympus Mons on Mars is the tallest volcano we know of, about two and a half times taller than Mount Everest.
**Animals:** (1) An octopus has three hearts and blue blood. (2) A group of flamingos is called a "flamboyance." (3) A giraffe has the same number of neck bones as you: seven! (4) Koalas sleep up to 20 hours a day. (5) Elephants can't jump! (6) Cats can't taste sweet things. (7) Polar bears have black skin under their white fur. (8) Some penguins can swim faster than you can ride a bike. (9) Sloths can hold their breath for up to 40 minutes. (10) A hummingbird's heart can beat more than 1,000 times a minute! *Record fallback:* The cheetah is the fastest land animal. It can run as fast as a car on the highway.
**Sports:** (1) Basketball was invented in 1891 by a Canadian teacher, James Naismith, using peach baskets as hoops. (2) The first modern Olympic Games were held in Athens, Greece, in 1896. (3) A soccer game has 22 players on the field at once. (4) Hockey pucks are frozen before games so they don't bounce so much. (5) An Olympic gold medal is mostly made of silver! (6) A marathon is about 42 kilometres long. (7) In top table tennis games, the ball can fly at more than 100 kilometres an hour. (8) Tennis balls are fuzzy so they fly and bounce just right. (9) Michael Phelps has won 23 Olympic gold medals, more than anyone else. (10) An astronaut once played golf on the Moon! *Record fallback:* Usain Bolt ran 100 metres in 9.58 seconds, the fastest ever.
**Science:** (1) Water can be ice, liquid or steam. (2) Lightning is about five times hotter than the surface of the Sun. (3) A rainbow appears when sunlight shines through raindrops. (4) Sound travels about four times faster through water than through air. (5) The Earth is a giant magnet. That's why a compass points north. (6) Hot air rises, and that's how hot-air balloons fly. (7) Honey never goes bad. Honey found in ancient Egyptian tombs was still good to eat! (8) Bananas are berries, but strawberries aren't! (9) A teaspoon of a neutron star would weigh as much as a mountain. (10) Babies are born with about 300 bones, but grown-ups have only 206! *Record fallback:* Light is the fastest thing in the universe. It could zoom around the Earth about seven times in one second.
**Nature:** (1) Some bamboo can grow almost a metre in a single day. (2) Every snowflake has six sides. (3) Young sunflowers turn to follow the Sun across the sky. (4) Some flowers close up at night, like they're going to sleep. (5) A big fluffy cloud can weigh as much as 100 elephants. (6) An oak tree can drop thousands of acorns in one year. (7) Earthworms breathe through their skin. (8) Lightning flashes somewhere on Earth dozens of times every second. (9) The Amazon rainforest makes lots of its own rain. (10) Some trees are more than 4,000 years old, older than the pyramids! *Record fallback:* The tallest tree in the world is a redwood called Hyperion, taller than a 30-storey building.
**History:** (1) The Great Pyramid of Giza was the tallest building in the world for almost 4,000 years. (2) Ancient Egyptians played a board game called Senet. (3) The first Olympic Games were held in Greece nearly 3,000 years ago. (4) Children in ancient Rome went to school too, and wrote on tablets covered in wax. (5) People have been eating popcorn for thousands of years. (6) A knight's suit of armour could weigh about as much as a 5-year-old! (7) The very first photograph took hours to take, because the camera needed so much light. (8) The Wright brothers' first aeroplane flight in 1903 lasted just 12 seconds. (9) People first flew in a hot-air balloon in 1783, more than 100 years before the first aeroplane. (10) Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid! *Record fallback:* The Great Wall of China is the longest wall ever built, more than 20,000 kilometres long in all.
**Geography:** (1) There are seven continents. (2) About 70 out of every 100 parts of the Earth are covered in water. (3) The Pacific Ocean is bigger than all the land on Earth put together. (4) Canada has more lakes than all the other countries in the world put together. (5) Antarctica is the biggest desert in the world. A desert is any place that gets very little rain or snow. (6) Mount Everest grows a few millimetres taller every year. (7) Russia is so wide it has 11 time zones. (8) The Dead Sea is so salty that you float in it like a cork. (9) Africa has more countries than any other continent: 54. (10) Australia is wider than the Moon! *Record fallback:* Angel Falls in Venezuela is the tallest waterfall in the world, almost a kilometre high.
**Cars and vehicles:** (1) The first cars didn't have steering wheels. Some were steered with a stick called a tiller. (2) The first bicycles had no pedals. Riders pushed along with their feet. (3) A jumbo jet is made of about 6 million parts. (4) Some trains float above the track using magnets! (5) The longest trains are several kilometres long. (6) Fire engines carry their own water to the fire. (7) Some submarines can stay underwater for months. (8) A rocket has to go about 28,000 kilometres an hour to stay up in orbit around the Earth. (9) A racing car pushes down on the road so hard that, going fast enough, it could drive upside down on a ceiling! (10) People were flying in hot-air balloons more than 100 years before the first car! *Record fallback:* A car called ThrustSSC went faster than the speed of sound in 1997.
**Inventions:** (1) The wheel was invented about 5,500 years ago. (2) Velcro was invented after a man noticed burrs sticking to his dog's fur. (3) The popsicle was invented by an 11-year-old boy in 1905. (4) Earmuffs were invented by a 15-year-old. (5) Louis Braille invented a way for blind people to read with their fingers when he was just 15. (6) The microwave oven was invented after a chocolate bar melted in a scientist's pocket. (7) Chocolate chip cookies were invented in the 1930s. (8) The first computers were as big as a room! (9) The printing press, invented about 600 years ago, helped share books with the whole world. (10) Kids invent things too, so YOUR idea could be next! *Record fallback:* The International Space Station is one of the most expensive things ever built.
**Ocean life:** (1) The blue whale is the biggest animal that has ever lived. Its heart is as big as a bumper car! (2) Starfish don't have brains, and they can grow back a lost arm. (3) Some fish make their own light and glow in the dark. (4) Sea otters hold hands while they sleep so they don't float apart. (5) An octopus can change colour in less than a second. (6) Seahorse dads carry the babies until they're born! (7) Jellyfish have been around longer than the dinosaurs. (8) Dolphins sleep with half of their brain at a time. (9) A shrimp's heart is in its head. (10) Most of the deep ocean has never been seen by people. Maybe YOU will explore it! *Record fallback:* The Mariana Trench is the deepest part of the ocean. Mount Everest could fit inside with more than 2 kilometres to spare.
**Art and creativity:** (1) People painted on cave walls tens of thousands of years ago. (2) Mixing blue and yellow paint makes green. (3) The colour orange was named after the fruit! (4) The Mona Lisa has no eyebrows. (5) Vincent van Gogh painted about 900 paintings. (6) Some artists paint with their feet or their mouths. (7) Leonardo da Vinci often wrote backwards, so you need a mirror to read his notes. (8) A red paint called carmine is made from tiny crushed bugs! (9) Pablo Picasso's full name has more than 20 words in it. (10) Every scribble you make is a piece of art that nobody else in the world could make! *Record fallback:* The Mona Lisa is one of the most famous paintings in the world, and it's smaller than you might think: about as big as a poster.

**Prompt pattern for interest pages:** a single page showing {NAME} interacting with the facts in a playful way, for example riding a blue whale, measuring a dinosaur with a tape measure, or holding hands with a sea otter. Big, simple and colourful, with one big fact panel and two or three small owl bubbles.

## Weekday bank (for `{WEEKDAY_FACT}`)
| Weekday | Fact |
| --- | --- |
| Monday | "Monday is named after the Moon: it means Moon's day!" |
| Tuesday | "Tuesday is named after Tyr, a Norse god of the sky." |
| Wednesday | "Wednesday is named after Woden, the king of the old Norse gods." |
| Thursday | "Thursday is named after Thor, the Norse god of thunder. Boom!" |
| Friday | "Friday is named after Frigg, a Norse goddess." |
| Saturday | "Saturday is named after the planet Saturn, the one with the rings!" |
| Sunday | "Sunday is named after the Sun: it means Sun's day!" |

## Birthstone bank (for `{BIRTHSTONE_FACT}`)
| Month | Stone | Fact |
| --- | --- | --- |
| January | garnet | "Garnets can be red, orange, green and even purple!" |
| February | amethyst | "Amethyst is a purple kind of quartz, the same mineral as lots of the sand on the beach." |
| March | aquamarine | "Its name means 'sea water' in Latin, because it's the colour of the sea." |
| April | diamond | "Diamonds are made of carbon, the same stuff as the 'lead' in your pencil!" |
| May | emerald | "Emeralds are one of the oldest-known gems. People wore them thousands of years ago." |
| June | pearl | "Pearls are the only gems made by a living animal: an oyster or a mussel!" |
| July | ruby | "Rubies and sapphires are the same mineral. Only the colour is different!" |
| August | peridot | "Peridot has even been found inside meteorites from space!" |
| September | sapphire | "Sapphires come in almost every colour, not just blue." |
| October | opal | "Opals have tiny drops of water hidden inside them." |
| November | topaz | "Pure topaz has no colour at all. Its colours come from tiny bits of other things." |
| December | turquoise | "Turquoise is one of the first gems people ever mined, thousands of years ago." |
