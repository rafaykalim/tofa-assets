# The Great {NAME}

**Ages:** 6–9 · **Genre:** Superhero / action · **Personalization:** Very high
**Story in one line:** An ordinary kid discovers superpowers, teams up with friends, and saves Brightvale City from a villain with a ridiculous plan. Told as a full-colour comic.

## Buyer inputs

| Input | Type | Used for |
| --- | --- | --- |
| `{NAME}` | Text, required | Title, story |
| Hero avatar | Superhero avatar builder, required | Every page |
| `{POWER_1}`, `{POWER_2}`: two superpowers | Pick 2 from the power bank, required | Spreads 4–17 |
| Costume | Pick colours, emblem, cape yes/no and mask style, required | Every page in hero form |
| `{ALIAS}`: hero name | Text or pick a suggestion, optional (default: "The Great {NAME}") | Hero scenes |
| Sidekicks | Up to 2 extra hero avatars, each with a name and one power, optional | Spreads 8–17 |
| `{VILLAIN}` | Pick from the villain bank, optional (default: Professor Grumblebot) | Spreads 6–16 |
| Dedication | Short text, optional | Page 3 |
| Final photo | Image upload, optional | Page 38 |

**Alias suggestions:** Captain {NAME} · {NAME} the Mighty · The Incredible {NAME} · Super {NAME} · {NAME}-Bolt · Night{NAME}

## [STYLE]
A custom superhero comic book. Dynamic comic-book illustration with bold ink outlines, halftone dot shading, dramatic angles, speed lines and impact bursts. Bright saturated primaries (red, blue, yellow) plus the hero's costume colours. Expressive faces and exciting, funny action. Classic Saturday-morning-comic energy: big and bold, but kid-friendly, with no blood or weapons and no realistic violence. Villains are silly, not frightening. Speech bubbles and sound-effect words (POW, WHOOSH) are typeset, so the art leaves empty bubbles and burst shapes.

**Comic layout:** most spreads are split into 2–4 comic panels. Each panel is generated separately (wide panels at 16:9, tall at 9:16, square at 1:1) and assembled in layout. Each spread below lists its panels.

## [CAST]
- `{NAME}` (everyday): a {AGE}-year-old child with {SKIN_TONE} skin, {HAIR_COLOUR} {HAIR_STYLE} hair, {EYE_COLOUR} eyes{GLASSES}, in {OUTFIT}.
- `{ALIAS}` (hero form): the same child, with the same face and hair, in a superhero suit: {COSTUME_MAIN} with {COSTUME_ACCENT} trim, a {EMBLEM} emblem on the chest, a {MASK} mask{CAPE}. Boots and gloves in the accent colour.
- `{SIDEKICK_1}` and `{SIDEKICK_2}` (optional): from the builder, each in their own costume.
- **Biscuit:** {NAME}'s scruffy little dog, who gets a tiny cape by the end.
- **The villain:** from the villain bank.

---

## Page 1 · Front cover
**Title (typeset, comic logo style):** The Great {NAME}
**Prompt:** Square comic-book cover. {ALIAS} bursts towards the viewer in a dramatic heroic pose, with {POWER_1} visible (see power bank visuals), the city skyline behind and the villain's silly silhouette looming in the sky. Sidekicks to either side if chosen. Calm band at top for the title logo.

## Page 2 · Inside front cover
**Prompt:** Comic endpaper: a halftone pattern of the hero emblem, lightning bolts and stars in the costume colours.

## Page 3 · Dedication ✎
**Text:** {DEDICATION}. *Default:* "For {NAME}, our real-life superhero."
**Prompt:** A small comic panel of Biscuit the dog wearing a tiny cape, saluting.

---

### Spread 1 · pages 4–5 · Just a normal kid
**Text:** Brightvale City. A normal Tuesday. And {NAME}, a totally normal kid... who tripped over {their} own shoelaces. Again.
**Panels:** (1, wide) A sunny establishing shot of Brightvale City with rooftops, a park and a big clock tower. (2) {NAME} tumbling down school steps, books flying, Biscuit watching. (3) {NAME} sitting up, embarrassed, grinning. Text in caption boxes.

### Spread 2 · pages 6–7 · The storm
**Text:** That night, a strange storm rolled over Brightvale. A glowing bolt zapped through {NAME}'s window. ZZZAP! {NAME} woke up feeling... tingly.
**Panels:** (1, wide) A purple storm swirling over the city at night. (2) A glowing bolt of light zapping a bedroom window. (3, close-up) {NAME} sitting bolt upright in bed, hair sticking up, glowing faintly.

### Spread 3 · pages 8–9 · Powers?!
**Text:** The next morning, {NAME} discovered {POWER_1_DISCOVERY} "WHAT?!" Then {POWER_2_DISCOVERY} "DOUBLE WHAT?!"
**Panels:** (1) {NAME} discovering {POWER_1} by accident (see bank). (2) {NAME} discovering {POWER_2} by accident. (3) {NAME} and Biscuit staring at each other, shocked.

### Spread 4 · pages 10–11 · Practice makes super
**Text:** {NAME} practised every day after school. There were some crashes. Quite a lot of crashes, actually. But slowly, {NAME} got better.
**Panels:** A four-panel training montage: a funny fail with {POWER_1}, a funny fail with {POWER_2}, a mini success, and finally {NAME} getting it right with a big grin.

### Spread 5 · pages 12–13 · A hero is born
**Text:** {NAME} made a costume out of old pyjamas and a lot of glitter glue (later upgraded, obviously). "From now on," {they} said, "I'm {ALIAS}!"
**Panels:** (1) {NAME} at a desk sewing and gluing a costume. (2, tall) The reveal: {ALIAS} in full costume in a heroic pose on the bedroom windowsill at sunset, Biscuit in awe.

### Spread 6 · pages 14–15 · Trouble in Brightvale
**Text:** {VILLAIN_ENTRANCE}
**Panels:** (1, wide) The villain arrives over the city (see villain bank). (2) Citizens pointing and gasping. (3) {NAME} at school, looking out the window, determined.

### Spread 7 · pages 16–17 · The evil plan
**Text:** {VILLAIN_PLAN}
**Panels:** (1, wide) The villain's scheme in action across the city. (2) A news-screen panel (blank screen for text) showing the chaos.

### Spread 8 · pages 18–19 · Not alone
**Text:** {NAME} couldn't do this alone. Luckily, {SIDEKICK_1} and {SIDEKICK_2} had powers too! "Team up?" "Team up!" *(No sidekicks: "{NAME} couldn't do this alone. 'Ready, Biscuit?' 'Woof!' Biscuit had never looked braver.")*
**Panels:** (1) The heroes (or {NAME} and Biscuit) meeting on a rooftop at dusk. (2) A hands-in team huddle (or a paw-and-hand high five).

### Spread 9 · pages 20–21 · First attempt
**Text:** The heroes charged in! {ALIAS} used {POWER_1}... but {VILLAIN} was ready. {VILLAIN_COUNTER} "Uh-oh."
**Panels:** (1, wide) Heroes charging toward the villain's base. (2) {ALIAS} using {POWER_1} dramatically. (3) The villain's silly counter-move foiling it.

### Spread 10 · pages 22–23 · Captured!
**Text:** Before they knew it, the heroes were trapped in {VILLAIN_TRAP}. {VILLAIN} laughed: "Nobody stops me! Mwah-ha-ha... *cough*... ha!"
**Panels:** (1) The heroes stuck in the villain's trap. (2, close-up) The villain laughing so hard {they} choke on it.

### Spread 11 · pages 24–25 · Think!
**Text:** {NAME} closed {their} eyes. "Powers aren't everything," {they} whispered. "What do we know about {VILLAIN}?" Then {they} remembered: {VILLAIN_WEAKNESS_HINT}
**Panels:** (1) {NAME} thinking hard, with a thought bubble showing a clue from an earlier spread. (2) A lightbulb moment: eyes wide, grin.

### Spread 12 · pages 26–27 · Teamwork
**Text:** "{SIDEKICK_1}, you do this. {SIDEKICK_2}, you do that. And I'll use {POWER_2}!" The plan was risky. It was silly. It was perfect.
**Panels:** Three panels of the heroes escaping the trap, each using their own power, ending with all of them free.

### Spread 13 · pages 28–29 · The big battle
**Text:** POW! WHOOSH! ZAP! The battle raged across Brightvale. {ALIAS} used {POWER_1} AND {POWER_2} at the same time, something {they}'d never done before!
**Prompt (single dramatic spread):** A huge action scene across both pages: {ALIAS} in mid-air, using both powers at once in a spectacular burst; sidekicks in action; the villain's machine sparking and wobbling. Empty sound-effect bursts. Keep the hero's face clear of the fold.

### Spread 14 · pages 30–31 · Defeated
**Text:** {VILLAIN_DEFEAT}
**Panels:** (1) The villain's plan backfiring in a funny way. (2) The villain sitting in a heap, looking grumpy.

### Spread 15 · pages 32–33 · A second chance
**Text:** {NAME} held out a hand. "{VILLAIN_REDEMPTION}" Even villains deserve a second chance.
**Panels:** (1) {ALIAS} offering a hand to the villain. (2) The villain taking it, sheepishly smiling.

### Spread 16 · pages 34–35 · Hero of Brightvale
**Text:** The whole city cheered! They held a parade, gave {ALIAS} the key to the city, and named a sandwich after {them}. (It was a very good sandwich.)
**Prompt (single spread):** A parade down Brightvale's main street with confetti and balloons; {ALIAS} and the sidekicks wave from the top of a float; Biscuit wears a tiny cape; the reformed villain helps throw confetti.

### Spread 17 · pages 36–37 · Just a normal kid?
**Text:** The next morning, {NAME} tripped over {their} shoelaces. Again. Nobody at school knew {their} secret. But somewhere, a signal flashed in the sky... "Looks like Brightvale needs {ALIAS}," {NAME} grinned. "TO BE CONTINUED!"
**Panels:** (1) {NAME} tripping on the school steps again, smiling this time. (2, wide) The hero's emblem projected on the clouds at dusk, and {ALIAS} leaping off a rooftop towards it.

## Page 38 · Closing photo ✎
**Text:** "Our hero, now and always. — Love, {BUYER_SIGNOFF}"
**Layout:** The buyer's photo framed as a comic panel with a starburst behind it.

## Page 39 · Inside back cover
Same endpaper as page 2.

## Page 40 · Back cover
**Prompt:** Square. The hero emblem glowing on a night sky above Brightvale's skyline. A clean band for the logo.

---

## Power bank
Each power has a discovery line for spread 3 and a visual.

| Power | Discovery line (spread 3) | Visual |
| --- | --- | --- |
| Flight | "...{they} could float! {Their} feet just lifted right off the floor." | Hero flying, trail of light in the costume accent colour |
| Super strength | "...{they} lifted the sofa with one finger. With Grandpa still on it." | Lifting something huge, a crack-burst under the feet |
| Super speed | "...{they} got dressed, ate breakfast and brushed {their} teeth in one second." | Speed lines and a colourful afterimage blur |
| Invisibility | "...{they} looked in the mirror and only saw {their} pyjamas floating." | A dotted outline with a faint shimmer |
| Force fields | "...a glowing bubble popped up around {them} when {they} sneezed." | A glowing hexagon bubble in the accent colour |
| Talk to animals | "...Biscuit said, 'Finally! I've been asking for bacon for YEARS.'" | Animal speech bubbles and sparkles around the animals' heads |
| Ice powers | "...{they} sneezed and froze the goldfish bowl. (The goldfish was fine.)" | Icy blue blasts and snowflakes |
| Electricity | "...{their} hair stood on end and every light in the house flickered on." | Crackling yellow lightning around the hands |
| Shrinking | "...{they} sneezed and was suddenly the size of a mouse." | The hero tiny, beside giant everyday objects |
| Stretchy | "...{they} reached for the cereal from across the room. {Their} arm just kept going." | Rubbery stretching limbs |

## Villain bank
The default is Professor Grumblebot.

**Professor Grumblebot** (a grumpy inventor in a giant wobbly robot suit with a moustache)
- *Entrance:* "Suddenly, a giant robot stomped into town. Inside was Professor Grumblebot, the grumpiest man in Brightvale."
- *Plan:* "'Fun is ANNOYING!' he bellowed, and began sucking up every toy, ball and kite in the city with his Vacuum-o-Tron 3000."
- *Counter:* "The Vacuum-o-Tron sucked the heroes' powers right off course!"
- *Trap:* "a giant toy box with a super-sticky lid"
- *Weakness hint:* "Grumblebot's robot only works when he's grumpy. What if he laughed?"
- *Defeat:* "The heroes told Grumblebot the funniest joke in the world. He giggled. He chuckled. He LAUGHED, and his robot fell apart into a pile of springs. Every toy came raining back down!"
- *Redemption:* "Maybe you just need someone to play with."

**Captain Drizzle** (a sulky weather wizard on a storm cloud)
- *Entrance:* "A dark cloud rolled in, and on top sat Captain Drizzle, holding an umbrella the size of a house."
- *Plan:* "'If I can't have a sunny day, NOBODY CAN!' Captain Drizzle made it rain on every playground, birthday party and picnic in Brightvale."
- *Counter:* "A burst of rain soaked the heroes and spun them like washing in a machine."
- *Trap:* "a giant floating raindrop"
- *Weakness hint:* "Captain Drizzle's clouds disappear when someone is kind to him."
- *Defeat:* "Instead of fighting, the heroes invited Captain Drizzle to their picnic. He was so surprised that his clouds melted away into a rainbow."
- *Redemption:* "Next time you're sad, just tell someone."

**The Sock Bandit** (a sneaky raccoon-masked thief with a sack of socks)
- *Entrance:* "One morning, everyone in Brightvale woke up with ONE sock missing."
- *Plan:* "The Sock Bandit was stealing every left sock in the city to build the world's biggest sock tower. Total sock chaos!"
- *Counter:* "The Sock Bandit tossed a sock cloud that made everyone sneeze uncontrollably."
- *Trap:* "a giant laundry basket"
- *Weakness hint:* "The Sock Bandit can't resist a mystery: what if we left a trail of clues?"
- *Defeat:* "The heroes left a trail of odd socks leading straight into a laundry machine. The Sock Bandit followed it, and came out squeaky clean and very dizzy."
- *Redemption:* "Your sock tower was actually pretty cool. Want to build something together, with your OWN socks?"

**Doctor Snooze** (a sleepy villain in a nightcap with a giant yawning machine)
- *Entrance:* "A huge yawning sound echoed across Brightvale. YAAAAWN. Doctor Snooze had arrived."
- *Plan:* "Doctor Snooze's Yawn-Ray was making the whole city fall asleep, so he could finally get some peace and quiet."
- *Counter:* "The Yawn-Ray hit the heroes, and their eyelids got very, very heavy."
- *Trap:* "a giant fluffy pillow fort with no exits"
- *Weakness hint:* "Doctor Snooze is just tired. Really, really tired."
- *Defeat:* "{ALIAS} turned the Yawn-Ray around and zapped Doctor Snooze with it. He fell asleep instantly, and the whole city woke up."
- *Redemption:* "When you wake up, how about a good night's sleep in an actual bed?"
