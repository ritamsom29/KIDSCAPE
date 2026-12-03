"""
Detailed multi-panel comic scripts (Pages 2-18) for Comics 1, 2, and 3.
Page 1 is each comic's bespoke illustrated cover.
"""

COMIC_1_PAGES = [
    # Page 2
    {
        "page": 2,
        "layout": "top_wide_2",
        "title": "Chapter 1: The Dusty Attic Box",
        "panels": [
            {
                "bg": "attic",
                "narration": "On a quiet rainy morning, Leo found an old carved wooden box tucked behind Grandfather's bookshelf.",
                "chars": [("leo", 0.52, 0.72, 1.05, False, "curious", "standing", "")],
                "bubbles": [("left", "Whoa! What's hiding inside this carved box?", "leo")],
            },
            {
                "bg": "attic",
                "narration": "Inside lay a brass compass and a folded parchment.",
                "chars": [("leo", 0.52, 0.74, 1.15, False, "surprised", "standing", "map")],
                "bubbles": [("right", "A glowing map of Whispering Woods!", "leo")],
            },
            {
                "bg": "attic",
                "narration": "Tiny golden ink lines shimmered to life.",
                "chars": [("leo", 0.48, 0.74, 1.15, False, "determined", "pointing", "compass")],
                "bubbles": [("left", "I have to see where this leads!", "leo")],
            },
        ],
    },
    # Page 3
    {
        "page": 3,
        "layout": "2_top_bottom_wide",
        "title": "The Compass Points West",
        "panels": [
            {
                "bg": "forest_arch",
                "narration": "Leo wrapped his warm red scarf tight and stepped out into crisp morning air.",
                "chars": [("leo", 0.45, 0.74, 1.0, False, "happy", "walking", "compass")],
                "bubbles": [("right", "The needle points straight past the garden gate!", "leo")],
            },
            {
                "bg": "forest_arch",
                "narration": "Ancient mossy stone arches welcomed him.",
                "chars": [("leo", 0.55, 0.74, 1.0, True, "curious", "standing", "map")],
                "bubbles": [("left", "Look at those glowing teal ferns!", "leo")],
            },
            {
                "bg": "forest",
                "narration": "Sunlight poured through giant oak branches as Whispering Woods awakened.",
                "chars": [("leo", 0.42, 0.72, 1.05, False, "happy", "pointing", "map")],
                "bubbles": [("right", "Hello? Is anyone else out here?", "leo")],
            },
        ],
    },
    # Page 4
    {
        "page": 4,
        "layout": "left_tall_2",
        "title": "Meeting Milo the Fox",
        "panels": [
            {
                "bg": "forest",
                "narration": "A rustle echoed behind a mossy fern—out hopped a russet fox wearing a neat green satchel!",
                "chars": [
                    ("leo", 0.32, 0.73, 0.95, False, "surprised", "standing", "map"),
                    ("milo", 0.70, 0.77, 0.95, True, "happy", "standing", ""),
                ],
                "bubbles": [
                    ("left", "Oh! A friendly fox!", "leo"),
                    ("right", "I'm Milo! Is that the Starwood Map?", "milo"),
                ],
            },
            {
                "bg": "forest",
                "narration": "Milo peered eagerly over Leo's shoulder.",
                "chars": [
                    ("leo", 0.36, 0.74, 0.98, False, "happy", "standing", "map"),
                    ("milo", 0.68, 0.77, 0.95, True, "curious", "standing", ""),
                ],
                "bubbles": [("right", "I know every shortcut in these woods!", "milo")],
            },
            {
                "bg": "forest",
                "narration": "From that moment, Leo had his first guide.",
                "chars": [
                    ("leo", 0.38, 0.74, 0.98, False, "laughing", "cheering", ""),
                    ("milo", 0.66, 0.77, 0.95, True, "laughing", "standing", ""),
                ],
                "bubbles": [("left", "Come on, Milo—let's explore together!", "leo")],
            },
        ],
    },
    # Page 5
    {
        "page": 5,
        "layout": "2x2",
        "title": "A Songbird in the Canopy",
        "panels": [
            {
                "bg": "forest",
                "narration": "High above, musical chimes floated through the leaves.",
                "chars": [("luna", 0.55, 0.45, 1.35, False, "happy", "flying", "")],
                "bubbles": [("left", "Chirp-chirp! Follow the starlight!", "luna")],
            },
            {
                "bg": "forest",
                "narration": "Luna swooped down with shimmering blue-violet feathers.",
                "chars": [
                    ("leo", 0.35, 0.75, 0.92, False, "surprised", "pointing", ""),
                    ("luna", 0.66, 0.40, 1.15, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Look, Milo! She's glowing!", "leo")],
            },
            {
                "bg": "forest_arch",
                "narration": "Milo tipped his satchel politely.",
                "chars": [
                    ("milo", 0.38, 0.76, 0.95, False, "happy", "standing", ""),
                    ("luna", 0.68, 0.42, 1.15, False, "happy", "flying", ""),
                ],
                "bubbles": [("right", "I'm Luna! I read ancient forest riddles!", "luna")],
            },
            {
                "bg": "forest_arch",
                "narration": "Now the team was complete: Leo, Milo, and Luna!",
                "chars": [
                    ("leo", 0.30, 0.75, 0.9, False, "happy", "standing", "map"),
                    ("milo", 0.68, 0.78, 0.9, True, "happy", "standing", ""),
                    ("luna", 0.52, 0.35, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Next stop: Stepping-Stone Brook!", "leo")],
            },
        ],
    },
    # Page 6
    {
        "page": 6,
        "layout": "right_tall_2",
        "title": "The Stepping-Stone Brook",
        "panels": [
            {
                "bg": "brook",
                "narration": "A sparkling blue stream blocked the path—only carved mossy stones led across.",
                "chars": [
                    ("leo", 0.32, 0.73, 0.95, False, "curious", "standing", "map"),
                    ("milo", 0.68, 0.76, 0.92, True, "curious", "standing", ""),
                ],
                "bubbles": [("left", "Each stone has an animal symbol carved on it!", "leo")],
            },
            {
                "bg": "brook",
                "narration": "Luna fluttered over the rushing water to read the marks.",
                "chars": [
                    ("luna", 0.50, 0.42, 1.25, False, "curious", "flying", ""),
                ],
                "bubbles": [("right", "Step only on friends who share the woods!", "luna")],
            },
            {
                "bg": "brook",
                "narration": "Carefully, Leo hopped from fox stone to owl stone, with Milo leaping close behind.",
                "chars": [
                    ("leo", 0.38, 0.72, 0.92, False, "determined", "walking", ""),
                    ("milo", 0.70, 0.74, 0.90, True, "happy", "standing", ""),
                    ("luna", 0.54, 0.32, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("right", "Nice balance, Leo! Almost across!", "milo")],
            },
        ],
    },
    # Page 7
    {
        "page": 7,
        "layout": "2_top_bottom_wide",
        "title": "Solving the First Riddle",
        "panels": [
            {
                "bg": "brook",
                "narration": "On the far bank, a mossy stone pillar asked a second question.",
                "chars": [
                    ("leo", 0.45, 0.74, 1.0, False, "curious", "standing", "compass"),
                ],
                "bubbles": [("right", "What shines brightest when shared with friends?", "leo")],
            },
            {
                "bg": "brook",
                "narration": "Milo wagged his bushy tail with a bright grin.",
                "chars": [
                    ("milo", 0.45, 0.76, 1.05, False, "laughing", "standing", ""),
                    ("luna", 0.70, 0.38, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Kindness! And a smile!", "milo")],
            },
            {
                "bg": "forest",
                "narration": "Click! A hidden stone lantern lit the trail into a glowing cedar hollow.",
                "chars": [
                    ("leo", 0.35, 0.74, 0.95, False, "happy", "cheering", ""),
                    ("milo", 0.65, 0.77, 0.92, True, "happy", "standing", ""),
                    ("luna", 0.50, 0.34, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Look! The trail opened right up!", "leo")],
            },
        ],
    },
    # Page 8
    {
        "page": 8,
        "layout": "top_wide_2",
        "title": "The Whispering Hollow",
        "panels": [
            {
                "bg": "hollow",
                "narration": "Inside the cedar hollow, golden fireflies swirled around a floating crystal key.",
                "chars": [
                    ("leo", 0.34, 0.73, 0.94, False, "surprised", "standing", "key"),
                    ("milo", 0.68, 0.76, 0.92, True, "surprised", "standing", ""),
                    ("luna", 0.50, 0.32, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "It's a crystal key made of pure starlight!", "leo")],
            },
            {
                "bg": "hollow",
                "narration": "Luna nudged the key gently into Leo's palm.",
                "chars": [
                    ("leo", 0.45, 0.75, 1.05, False, "happy", "standing", "key"),
                    ("luna", 0.70, 0.42, 1.05, False, "happy", "flying", ""),
                ],
                "bubbles": [("right", "Keep it safe for the Ancient Door!", "luna")],
            },
            {
                "bg": "hollow",
                "narration": "Milo tucked extra glowing berries into his satchel.",
                "chars": [("milo", 0.50, 0.76, 1.1, False, "wink", "standing", "")],
                "bubbles": [("left", "Never explore on an empty tummy!", "milo")],
            },
        ],
    },
    # Page 9
    {
        "page": 9,
        "layout": "3_rows",
        "title": "The Sleepy Bridge Guardian",
        "panels": [
            {
                "bg": "bridge",
                "narration": "Ahead, a giant mossy bridge gate yawned sleepily and refused to budge.",
                "chars": [
                    ("leo", 0.35, 0.74, 0.95, False, "worried", "standing", "map"),
                    ("milo", 0.66, 0.77, 0.92, True, "worried", "standing", ""),
                ],
                "bubbles": [("left", "Oh no, the gate is locked tight!", "leo")],
            },
            {
                "bg": "bridge",
                "narration": "Luna spotted musical notes painted along the map's border.",
                "chars": [
                    ("luna", 0.45, 0.44, 1.2, False, "happy", "flying", ""),
                    ("leo", 0.70, 0.74, 0.92, False, "curious", "standing", "map"),
                ],
                "bubbles": [("left", "Listen closely—I'll sing the gate's lullaby!", "luna")],
            },
            {
                "bg": "bridge",
                "narration": "With a gentle rumble, the bridge arches unfolded smoothly across the stream.",
                "chars": [
                    ("leo", 0.32, 0.74, 0.95, False, "laughing", "cheering", ""),
                    ("milo", 0.66, 0.76, 0.92, True, "laughing", "standing", ""),
                    ("luna", 0.50, 0.34, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("right", "Bravo, Luna! Way to sing!", "milo")],
            },
        ],
    },
    # Page 10
    {
        "page": 10,
        "layout": "2x2",
        "title": "Sharing Snacks at Sunset",
        "panels": [
            {
                "bg": "mushrooms",
                "narration": "Warm orange sunset light painted a meadow of giant spotted mushrooms.",
                "chars": [
                    ("leo", 0.36, 0.74, 0.95, False, "happy", "standing", ""),
                    ("milo", 0.68, 0.77, 0.92, True, "happy", "standing", ""),
                ],
                "bubbles": [("right", "Snack time! Sweet woodland berries!", "milo")],
            },
            {
                "bg": "mushrooms",
                "narration": "Leo passed half his apple slices to Milo and crumbs to Luna.",
                "chars": [
                    ("leo", 0.42, 0.74, 1.0, False, "happy", "standing", ""),
                    ("luna", 0.70, 0.42, 1.1, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Here you go, friends!", "leo")],
            },
            {
                "bg": "mushrooms",
                "narration": "Milo laughed so hard his fluffy tail bounced.",
                "chars": [("milo", 0.50, 0.75, 1.1, False, "laughing", "standing", "")],
                "bubbles": [("right", "Best picnic in the whole forest!", "milo")],
            },
            {
                "bg": "mushrooms",
                "narration": "Fireflies blinked hello as twilight settled in.",
                "chars": [
                    ("leo", 0.35, 0.74, 0.92, False, "curious", "pointing", "compass"),
                    ("luna", 0.65, 0.38, 1.05, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Look! The Mirror Lake is right ahead!", "leo")],
            },
        ],
    },
    # Page 11
    {
        "page": 11,
        "layout": "top_wide_2",
        "title": "The Mirror Lake",
        "panels": [
            {
                "bg": "mirror_lake",
                "narration": "Beneath a velvet sky, the still water reflected a golden star trail.",
                "chars": [
                    ("leo", 0.34, 0.73, 0.94, False, "surprised", "standing", "map"),
                    ("milo", 0.68, 0.76, 0.92, True, "curious", "standing", ""),
                    ("luna", 0.50, 0.32, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "The stars in the water match our map!", "leo")],
            },
            {
                "bg": "mirror_lake",
                "narration": "Luna flew across the reflection, tracing the hidden constellation.",
                "chars": [("luna", 0.52, 0.46, 1.25, False, "determined", "flying", "")],
                "bubbles": [("right", "Follow the three brightest stars!", "luna")],
            },
            {
                "bg": "mirror_lake",
                "narration": "A shimmering staircase of mossy stones appeared at the lake's edge.",
                "chars": [
                    ("leo", 0.40, 0.74, 0.98, False, "happy", "walking", "key"),
                    ("milo", 0.70, 0.77, 0.92, True, "happy", "standing", ""),
                ],
                "bubbles": [("right", "I see the Ancient Stone Door!", "milo")],
            },
        ],
    },
    # Page 12
    {
        "page": 12,
        "layout": "left_tall_2",
        "title": "The Ancient Stone Door",
        "panels": [
            {
                "bg": "forest_arch",
                "narration": "Three glowing emblems waited inside a grand stone archway.",
                "chars": [
                    ("leo", 0.33, 0.73, 0.95, False, "determined", "standing", "key"),
                    ("milo", 0.69, 0.76, 0.92, True, "determined", "standing", ""),
                    ("luna", 0.52, 0.32, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "We each unlock one symbol together!", "leo")],
            },
            {
                "bg": "forest_arch",
                "narration": "Leo turned the crystal key while Milo pressed the fox crest.",
                "chars": [
                    ("leo", 0.38, 0.74, 0.98, False, "happy", "pointing", "key"),
                    ("milo", 0.68, 0.77, 0.95, True, "happy", "standing", ""),
                ],
                "bubbles": [("right", "One, two, three—PRESS!", "milo")],
            },
            {
                "bg": "hollow",
                "narration": "Warm golden light spilled out as the great door swung wide open!",
                "chars": [
                    ("leo", 0.36, 0.74, 0.95, False, "surprised", "cheering", ""),
                    ("luna", 0.65, 0.40, 1.1, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Whoa! Look inside!", "leo")],
            },
        ],
    },
    # Page 13
    {
        "page": 13,
        "layout": "2_top_bottom_wide",
        "title": "The Hall of Living Stories",
        "panels": [
            {
                "bg": "hollow",
                "narration": "There were no piles of gold—instead, hundreds of glowing storybooks floated gently!",
                "chars": [
                    ("leo", 0.44, 0.73, 1.0, False, "surprised", "standing", ""),
                    ("luna", 0.72, 0.36, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "A library of living forest stories!", "leo")],
            },
            {
                "bg": "hollow",
                "narration": "Milo sniffed a volume bursting with leaf-scented pages.",
                "chars": [("milo", 0.50, 0.76, 1.08, False, "happy", "standing", "")],
                "bubbles": [("right", "Stories keep the forest magic alive!", "milo")],
            },
            {
                "bg": "hollow",
                "narration": "Each book remembered a kindness shown by explorers of the past.",
                "chars": [
                    ("leo", 0.35, 0.74, 0.95, False, "happy", "standing", "map"),
                    ("milo", 0.67, 0.77, 0.92, True, "happy", "standing", ""),
                    ("luna", 0.52, 0.32, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "And now our adventure is part of it too!", "leo")],
            },
        ],
    },
    # Page 14
    {
        "page": 14,
        "layout": "2x2",
        "title": "A Promise to the Woods",
        "panels": [
            {
                "bg": "hollow",
                "narration": "Leo placed the brass compass softly beside the central pedestal.",
                "chars": [("leo", 0.48, 0.74, 1.05, False, "happy", "standing", "compass")],
                "bubbles": [("left", "We promise to protect Whispering Woods!", "leo")],
            },
            {
                "bg": "hollow",
                "narration": "Luna sang a joyful thank-you note that echoed softly.",
                "chars": [("luna", 0.50, 0.44, 1.25, False, "happy", "flying", "")],
                "bubbles": [("right", "You will always be welcome, Leo!", "luna")],
            },
            {
                "bg": "forest",
                "narration": "Outside, a gentle moonlit breeze guided the friends homeward.",
                "chars": [
                    ("leo", 0.38, 0.74, 0.95, False, "happy", "walking", ""),
                    ("milo", 0.66, 0.77, 0.92, True, "happy", "standing", ""),
                ],
                "bubbles": [("right", "Race you back to the mossy arch!", "milo")],
            },
            {
                "bg": "forest_arch",
                "narration": "At the edge of the garden, Milo paused with a warm smile.",
                "chars": [
                    ("leo", 0.35, 0.74, 0.95, False, "happy", "standing", ""),
                    ("milo", 0.68, 0.77, 0.92, True, "wink", "standing", ""),
                ],
                "bubbles": [("right", "Same time next Saturday, explorer?", "milo")],
            },
        ],
    },
    # Page 15
    {
        "page": 15,
        "layout": "right_tall_2",
        "title": "Walking Home Under Starlight",
        "panels": [
            {
                "bg": "night_sky",
                "narration": "Luna escorted Leo right up to his cosy bedroom window.",
                "chars": [
                    ("leo", 0.36, 0.74, 0.95, False, "happy", "standing", ""),
                    ("luna", 0.68, 0.40, 1.15, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Goodnight, Luna! Thank you!", "leo")],
            },
            {
                "bg": "night_sky",
                "narration": "With a final twinkle of blue feathers, she soared into the stars.",
                "chars": [("luna", 0.50, 0.42, 1.3, False, "happy", "flying", "")],
                "bubbles": [("right", "Keep dreaming big, little explorer!", "luna")],
            },
            {
                "bg": "attic",
                "narration": "Back indoors, the warm kitchen smelled of cinnamon tea.",
                "chars": [("leo", 0.50, 0.73, 1.05, False, "happy", "standing", "map")],
                "bubbles": [("left", "Wait until I tell Grandfather!", "leo")],
            },
        ],
    },
    # Page 16
    {
        "page": 16,
        "layout": "top_wide_2",
        "title": "Grandfather's Knowing Smile",
        "panels": [
            {
                "bg": "attic",
                "narration": "Leo laid the glowing map and brass compass neatly back inside the carved box.",
                "chars": [("leo", 0.50, 0.72, 1.05, False, "happy", "standing", "compass")],
                "bubbles": [("left", "I met a fox, a glowing bird, and a library!", "leo")],
            },
            {
                "bg": "attic",
                "narration": "Outside the window, a familiar orange tail waved once from the bushes.",
                "chars": [("milo", 0.52, 0.76, 1.08, False, "wink", "standing", "")],
                "bubbles": [("right", "See you soon, partner!", "milo")],
            },
            {
                "bg": "attic",
                "narration": "Leo grinned from ear to ear.",
                "chars": [("leo", 0.50, 0.74, 1.1, False, "laughing", "cheering", "")],
                "bubbles": [("left", "Best Saturday ever!", "leo")],
            },
        ],
    },
    # Page 17
    {
        "page": 17,
        "layout": "2_top_bottom_wide",
        "title": "A New Spark on the Map",
        "panels": [
            {
                "bg": "attic",
                "narration": "Before bedtime, Leo opened the wooden box one last time.",
                "chars": [("leo", 0.50, 0.74, 1.05, False, "curious", "standing", "map")],
                "bubbles": [("left", "Wait a second... what's that?", "leo")],
            },
            {
                "bg": "attic",
                "narration": "On the corner of the parchment, a new golden island began to shimmer!",
                "chars": [("leo", 0.50, 0.74, 1.12, False, "surprised", "standing", "map")],
                "bubbles": [("right", "Another mystery waiting to be explored!", "leo")],
            },
            {
                "bg": "night_sky",
                "narration": "Under gentle starlight, Whispering Woods whispered back: adventure never ends.",
                "chars": [
                    ("leo", 0.34, 0.74, 0.92, False, "happy", "standing", "compass"),
                    ("milo", 0.67, 0.76, 0.92, True, "happy", "standing", ""),
                    ("luna", 0.52, 0.32, 1.0, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Next adventure, here we come!", "leo")],
            },
        ],
    },
    # Page 18
    {
        "page": 18,
        "layout": "splash_end",
        "title": "The End — Until Next Adventure!",
        "panels": [
            {
                "bg": "forest_arch",
                "narration": "Great explorers aren't afraid of the unknown—they bring curiosity, courage, and kindness wherever they go.",
                "chars": [
                    ("leo", 0.33, 0.72, 1.08, False, "laughing", "cheering", "map"),
                    ("milo", 0.69, 0.75, 1.05, True, "happy", "standing", ""),
                    ("luna", 0.52, 0.28, 1.15, False, "happy", "flying", ""),
                ],
                "bubbles": [("left", "Thank you for exploring with us!", "leo")],
            },
        ],
    },
]


COMIC_2_PAGES = [
    {
        "page": 2,
        "layout": "top_wide_2",
        "title": "Morning at the Heart-Oak",
        "panels": [
            {
                "bg": "heart_oak",
                "narration": "Golden sunbeams warmed the ancient Great Heart-Oak where four woodland friends met every morning.",
                "chars": [
                    ("barnaby", 0.24, 0.74, 0.88, False, "happy", "standing", ""),
                    ("ollie", 0.50, 0.42, 0.88, False, "happy", "standing", ""),
                    ("clover", 0.76, 0.74, 0.88, True, "happy", "standing", ""),
                ],
                "bubbles": [("left", "Good morning, Guardians!", "barnaby")],
            },
            {
                "bg": "heart_oak",
                "narration": "Pip scampered down a mossy branch holding fresh acorns.",
                "chars": [("pip", 0.50, 0.74, 1.15, False, "happy", "standing", "")],
                "bubbles": [("right", "Wait—something's missing!", "pip")],
            },
            {
                "bg": "brook",
                "narration": "Clover trotted to the brook and gasped—the singing stream had slowed to a trickle!",
                "chars": [("clover", 0.50, 0.74, 1.05, False, "worried", "standing", "")],
                "bubbles": [("left", "Oh no! All the flowers are thirsty!", "clover")],
            },
        ],
    },
    {
        "page": 3,
        "layout": "2x2",
        "title": "The Dry Brook Mystery",
        "panels": [
            {
                "bg": "heart_oak",
                "narration": "Barnaby adjusted his brass spectacles and unrolled his valley map.",
                "chars": [("barnaby", 0.48, 0.74, 1.05, False, "curious", "standing", "")],
                "bubbles": [("left", "The mountain spring feeds our brook from Pine Ridge!", "barnaby")],
            },
            {
                "bg": "heart_oak",
                "narration": "Pip climbed onto Barnaby's shoulder to peek at the map.",
                "chars": [
                    ("barnaby", 0.36, 0.75, 0.92, False, "curious", "standing", ""),
                    ("pip", 0.68, 0.77, 1.0, True, "curious", "standing", ""),
                ],
                "bubbles": [("right", "Could last night's storm have blocked it?", "pip")],
            },
            {
                "bg": "heart_oak",
                "narration": "Ollie flapped his strong golden wings upward.",
                "chars": [("ollie", 0.52, 0.52, 1.15, False, "determined", "flying", "")],
                "bubbles": [("left", "I'll scout from above the treetops!", "ollie")],
            },
            {
                "bg": "brook",
                "narration": "Clover cheered Ollie on from the quiet riverbank.",
                "chars": [("clover", 0.50, 0.74, 1.05, False, "determined", "standing", "")],
                "bubbles": [("right", "Hurry back with news, Ollie!", "clover")],
            },
        ],
    },
    {
        "page": 4,
        "layout": "left_tall_2",
        "title": "Ollie Takes Flight",
        "panels": [
            {
                "bg": "canyon_dam",
                "narration": "High over Pine Ridge Canyon, Ollie spotted a tangle of fallen storm logs blocking the river!",
                "chars": [("ollie", 0.52, 0.36, 1.15, False, "surprised", "flying", "")],
                "bubbles": [("left", "Hoo-hoo! A giant storm dam!", "ollie")],
            },
            {
                "bg": "heart_oak",
                "narration": "Ollie swooped back to tell the team.",
                "chars": [
                    ("ollie", 0.36, 0.52, 1.0, False, "determined", "flying", ""),
                    ("barnaby", 0.68, 0.75, 0.95, True, "curious", "standing", ""),
                ],
                "bubbles": [("right", "We need every friend to clear it!", "barnaby")],
            },
            {
                "bg": "heart_oak",
                "narration": "Together, the four guardians marched toward Pine Ridge.",
                "chars": [
                    ("barnaby", 0.28, 0.75, 0.88, False, "determined", "standing", ""),
                    ("clover", 0.55, 0.75, 0.88, False, "determined", "standing", ""),
                    ("pip", 0.78, 0.78, 0.92, True, "determined", "standing", ""),
                ],
                "bubbles": [("left", "Teamwork will save the Heart-Oak!", "clover")],
            },
        ],
    },
    {
        "page": 5,
        "layout": "2_top_bottom_wide",
        "title": "High Above Pine Ridge",
        "panels": [
            {
                "bg": "canyon_dam",
                "narration": "The storm logs were jammed tightly between two mossy boulders.",
                "chars": [
                    ("barnaby", 0.34, 0.75, 0.92, False, "worried", "standing", ""),
                    ("pip", 0.68, 0.78, 0.95, True, "worried", "standing", ""),
                ],
                "bubbles": [("left", "That main trunk is huge!", "barnaby")],
            },
            {
                "bg": "canyon_dam",
                "narration": "Clover nudged a smaller branch carefully.",
                "chars": [("clover", 0.50, 0.75, 1.0, False, "curious", "standing", "")],
                "bubbles": [("right", "I can't push it alone—but I have an idea!", "clover")],
            },
            {
                "bg": "canyon_dam",
                "narration": "Barnaby smiled—every guardian had a special talent to share.",
                "chars": [
                    ("barnaby", 0.28, 0.75, 0.9, False, "happy", "standing", ""),
                    ("ollie", 0.50, 0.40, 0.9, False, "happy", "flying", ""),
                    ("pip", 0.72, 0.77, 0.95, True, "happy", "standing", ""),
                ],
                "bubbles": [("left", "Pip weaves vines, Ollie guides, Clover pulls!", "barnaby")],
            },
        ],
    },
    {
        "page": 6,
        "layout": "3_rows",
        "title": "Pip's Vine Pulley",
        "panels": [
            {
                "bg": "canyon_dam",
                "narration": "Quick-pawed Pip zipped up a tall pine tree carrying sturdy forest vines.",
                "chars": [("pip", 0.50, 0.74, 1.15, False, "determined", "standing", "")],
                "bubbles": [("left", "Watch this double-knot pulley trick!", "pip")],
            },
            {
                "bg": "canyon_dam",
                "narration": "Ollie glided from branch to branch guiding the vine safely.",
                "chars": [("ollie", 0.52, 0.45, 1.2, False, "happy", "flying", "")],
                "bubbles": [("right", "Steady to the left! Got it!", "ollie")],
            },
            {
                "bg": "canyon_dam",
                "narration": "Clover and Barnaby braced their paws firmly on the mossy rock.",
                "chars": [
                    ("barnaby", 0.35, 0.75, 0.95, False, "determined", "standing", ""),
                    ("clover", 0.68, 0.75, 0.95, True, "determined", "standing", ""),
                ],
                "bubbles": [("left", "On three, everybody pull!", "barnaby")],
            },
        ],
    },
    {
        "page": 7,
        "layout": "top_wide_2",
        "title": "Heave-Ho Together!",
        "panels": [
            {
                "bg": "canyon_dam",
                "narration": "All four friends pulled in rhythm—even the little creek frogs cheered them on!",
                "chars": [
                    ("barnaby", 0.26, 0.75, 0.88, False, "determined", "standing", ""),
                    ("clover", 0.52, 0.75, 0.9, False, "determined", "standing", ""),
                    ("pip", 0.77, 0.78, 0.92, True, "determined", "standing", ""),
                ],
                "bubbles": [("left", "HEAVE... HO! Almost there!", "barnaby")],
            },
            {
                "bg": "canyon_dam",
                "narration": "Creak! Slowly, the giant log rolled clear of the boulders.",
                "chars": [("ollie", 0.50, 0.46, 1.2, False, "surprised", "flying", "")],
                "bubbles": [("right", "It's moving! Watch out below!", "ollie")],
            },
            {
                "bg": "brook",
                "narration": "Splash! Cool silver water rushed joyfully down the rocky channel!",
                "chars": [
                    ("pip", 0.36, 0.78, 0.98, False, "laughing", "standing", ""),
                    ("clover", 0.66, 0.75, 0.95, True, "laughing", "standing", ""),
                ],
                "bubbles": [("left", "We did it! The water is back!", "clover")],
            },
        ],
    },
    {
        "page": 8,
        "layout": "2x2",
        "title": "Thirsty Roots Drink Deep",
        "panels": [
            {
                "bg": "brook",
                "narration": "The sparkling current raced all the way back to the valley floor.",
                "chars": [("clover", 0.50, 0.74, 1.05, False, "happy", "standing", "")],
                "bubbles": [("left", "Listen to the brook sing again!", "clover")],
            },
            {
                "bg": "heart_oak",
                "narration": "Thirsty ferns uncurled and wildflowers popped open in bright colours.",
                "chars": [("barnaby", 0.50, 0.74, 1.05, False, "happy", "standing", "")],
                "bubbles": [("right", "Look at the Great Heart-Oak glow!", "barnaby")],
            },
            {
                "bg": "heart_oak",
                "narration": "Ollie perched high among fresh emerald leaves.",
                "chars": [("ollie", 0.50, 0.50, 1.2, False, "happy", "standing", "")],
                "bubbles": [("left", "Every nest is cool and shaded again!", "ollie")],
            },
            {
                "bg": "heart_oak",
                "narration": "Pip did a celebratory somersault over a mossy root.",
                "chars": [("pip", 0.50, 0.75, 1.15, False, "laughing", "standing", "")],
                "bubbles": [("right", "Hooray for teamwork!", "pip")],
            },
        ],
    },
    {
        "page": 9,
        "layout": "left_tall_2",
        "title": "Caring for the Riverbank",
        "panels": [
            {
                "bg": "brook",
                "narration": "Before resting, the guardians checked the whole riverbank for stray twigs and pebbles.",
                "chars": [
                    ("barnaby", 0.35, 0.74, 0.94, False, "happy", "standing", ""),
                    ("clover", 0.68, 0.74, 0.94, True, "happy", "standing", ""),
                ],
                "bubbles": [("left", "Let's plant new clover seeds along the bank!", "clover")],
            },
            {
                "bg": "brook",
                "narration": "Pip tucked acorns safely into sunny soil patches.",
                "chars": [("pip", 0.50, 0.76, 1.1, False, "happy", "standing", "")],
                "bubbles": [("right", "Future baby oak trees!", "pip")],
            },
            {
                "bg": "heart_oak",
                "narration": "Barnaby painted a cheerful wooden welcome sign for forest visitors.",
                "chars": [("barnaby", 0.50, 0.74, 1.05, False, "wink", "standing", "")],
                "bubbles": [("left", "Keep our streams clean and wild!", "barnaby")],
            },
        ],
    },
    {
        "page": 10,
        "layout": "2_top_bottom_wide",
        "title": "Lanterns in the Canopy",
        "panels": [
            {
                "bg": "forest_festival",
                "narration": "As dusk arrived, fireflies lit warm amber lanterns all around the Heart-Oak.",
                "chars": [
                    ("ollie", 0.35, 0.44, 1.0, False, "happy", "flying", ""),
                    ("pip", 0.68, 0.77, 0.98, True, "happy", "standing", ""),
                ],
                "bubbles": [("left", "What a glowing woodland celebration!", "ollie")],
            },
            {
                "bg": "forest_festival",
                "narration": "Clover wore a garland of daisies woven by Pip.",
                "chars": [("clover", 0.50, 0.74, 1.05, False, "laughing", "standing", "")],
                "bubbles": [("right", "Thank you for the flower crown!", "clover")],
            },
            {
                "bg": "forest_festival",
                "narration": "Under gentle starlight, the four guardians promised to protect every tree and stream.",
                "chars": [
                    ("barnaby", 0.24, 0.75, 0.88, False, "happy", "standing", ""),
                    ("ollie", 0.45, 0.42, 0.88, False, "happy", "standing", ""),
                    ("pip", 0.63, 0.78, 0.9, False, "happy", "standing", ""),
                    ("clover", 0.80, 0.75, 0.88, True, "happy", "standing", ""),
                ],
                "bubbles": [("left", "Guardians of the Forest forever!", "barnaby")],
            },
        ],
    },
]

# Expand Comic 2 cleanly to 18 pages (Pages 11-18 with distinct seasonal & nature-stewardship adventures!)
COMIC_2_EXTRA = [
    (11, "2x2", "Sharing the Valley Harvest", "heart_oak", [
        ("Next morning, grateful forest neighbours brought sweet berries to the Heart-Oak.", [("barnaby", 0.35, 0.75, 0.95, False, "happy"), ("pip", 0.68, 0.78, 0.95, True, "happy")], ("left", "We grew stronger by helping each other!", "barnaby")),
        ("Pip stacked glowing acorns into neat gift baskets.", [("pip", 0.50, 0.76, 1.08, False, "laughing")], ("right", "Extra crunchy acorns for the river beavers!", "pip")),
        ("Ollie flew baskets gently down to the mossy riverbank.", [("ollie", 0.50, 0.48, 1.12, False, "happy", "flying")], ("left", "Delivery from the sky patrol!", "ollie")),
        ("Clover twirled happily among fresh meadow clover.", [("clover", 0.50, 0.74, 1.05, False, "laughing")], ("right", "Thank you, everyone!", "clover")),
    ]),
    (12, "top_wide_2", "Teaching the Little Hikers", "brook", [
        ("Two hikers stopped by the brook and admired Barnaby's tidy wooden sign.", [("clover", 0.35, 0.74, 0.95, False, "curious"), ("ollie", 0.65, 0.42, 1.0, False, "happy", "flying")], ("left", "Look—the hikers are reading our clean-stream sign!", "clover")),
        ("Barnaby adjusted his brass spectacles proudly from behind a fern.", [("barnaby", 0.50, 0.75, 1.05, False, "wink")], ("right", "Good manners keep our forest sparkling!", "barnaby")),
        ("Ollie hooted cheerfully as the hikers picked up a stray wrapper.", [("ollie", 0.50, 0.48, 1.15, False, "happy", "flying")], ("left", "Hoo-hoo! True friends of the woods!", "ollie")),
    ]),
    (13, "right_tall_2", "A Lost Baby Hedgehog", "forest", [
        ("Near a fern patch, Pip heard tiny sniffles in the tall grass.", [("pip", 0.50, 0.76, 1.08, False, "curious")], ("left", "Who's crying behind that fern?", "pip")),
        ("Barnaby knelt beside a lost baby hedgehog who couldn't find his burrow.", [("barnaby", 0.50, 0.75, 1.05, False, "happy")], ("right", "Don't worry, little one—we'll guide you home!", "barnaby")),
        ("Together, the Guardians promised to follow the scent trail back to his family.", [("pip", 0.36, 0.77, 0.98, False, "determined"), ("barnaby", 0.68, 0.75, 0.95, True, "happy")], ("left", "Guardians never leave a friend behind!", "pip")),
    ]),
    (14, "left_tall_2", "Following Soft Paw Prints", "mushrooms", [
        ("Ollie scanned the mushroom meadow while Clover spotted tiny round footprints!", [("ollie", 0.36, 0.44, 1.05, False, "determined", "flying"), ("clover", 0.68, 0.75, 0.95, True, "happy")], ("left", "Follow the glowing mushroom trail!", "ollie")),
        ("Pip hopped lightly from mushroom cap to mushroom cap.", [("pip", 0.50, 0.76, 1.08, False, "happy")], ("right", "The tracks lead straight toward Cedar Hollow!", "pip")),
        ("Barnaby checked his compass to confirm the direction.", [("barnaby", 0.50, 0.75, 1.05, False, "curious")], ("left", "Just past the old mossy root!", "barnaby")),
    ]),
    (15, "2_top_bottom_wide", "Safe Back in the Burrow", "hollow", [
        ("Mother Hedgehog cheered warmly at the cedar hollow door!", [("barnaby", 0.50, 0.75, 1.05, False, "happy")], ("left", "Look who we found by the ferns!", "barnaby")),
        ("Pip tossed celebratory pine cones into the air.", [("pip", 0.50, 0.77, 1.08, False, "laughing")], ("right", "Home sweet cozy burrow!", "pip")),
        ("Every small creature in Whispering Woods knew the Guardians had their backs.", [("barnaby", 0.34, 0.75, 0.92, False, "happy"), ("clover", 0.68, 0.75, 0.95, True, "happy")], ("left", "Every life in our woods matters!", "clover")),
    ]),
    (16, "3_rows", "Badges of Acorn & Leaf", "heart_oak", [
        ("At the Heart-Oak council, woven green leaf badges shimmered in the sun.", [("clover", 0.35, 0.74, 0.95, False, "happy"), ("pip", 0.68, 0.77, 0.95, True, "happy")], ("left", "Wear your leaf badge with pride!", "clover")),
        ("Barnaby pinned a golden acorn crest onto Ollie's chest feathers.", [("barnaby", 0.36, 0.75, 0.95, False, "happy"), ("ollie", 0.68, 0.48, 1.0, False, "laughing")], ("right", "For keen eyes high above the valley!", "barnaby")),
        ("Pip gave a dramatic bow that made everyone giggle.", [("pip", 0.50, 0.77, 1.12, False, "wink")], ("left", "Ready for our next woodland mission!", "pip")),
    ]),
    (17, "top_wide_2", "Watching Over the Valley", "heart_oak", [
        ("From Pine Ridge to the singing brook, the forest shone healthier and greener than ever.", [("barnaby", 0.26, 0.75, 0.9, False, "happy"), ("ollie", 0.50, 0.40, 0.95, False, "happy", "flying"), ("clover", 0.75, 0.75, 0.9, True, "happy")], ("left", "Nature smiles when we care for it together!", "barnaby")),
        ("Cool water bubbled joyfully past blooming clover.", [("clover", 0.50, 0.74, 1.05, False, "happy")], ("right", "Listen to the happy river song!", "clover")),
        ("Ollie kept watch from the highest sunlit oak bough.", [("ollie", 0.50, 0.48, 1.15, False, "happy")], ("left", "All clear across the valley!", "ollie")),
    ]),
    (18, "splash_end", "The End — Protect Our Green World!", "forest_festival", [
        ("Thank you for reading The Guardians of the Forest! Kindness and teamwork keep our planet blooming.", [("barnaby", 0.25, 0.74, 0.95, False, "laughing"), ("ollie", 0.47, 0.36, 0.98, False, "happy", "flying"), ("pip", 0.65, 0.77, 0.95, False, "laughing"), ("clover", 0.80, 0.74, 0.95, True, "happy")], ("left", "Take care of nature and nature takes care of us!", "barnaby")),
    ]),
]

for pg, layout, title, bg, panel_specs in COMIC_2_EXTRA:
    panels = [{"bg": bg, "narration": nar, "chars": chars, "bubbles": [bub]} for nar, chars, bub in panel_specs]
    COMIC_2_PAGES.append({"page": pg, "layout": layout, "title": title, "panels": panels})


def build_rich_comic(rows):
    """Build pages from detailed per-panel specs: (page, layout, title, [(bg, nar, chars, bub), ...])."""
    pages = []
    for pg, layout, title, panel_list in rows:
        panels = []
        for bg, nar, chars, bub in panel_list:
            panels.append({"bg": bg, "narration": nar, "chars": chars, "bubbles": [bub]})
        pages.append({"page": pg, "layout": layout, "title": title, "panels": panels})
    return pages


COMIC_3_SPEC = [
    (2, "top_wide_2", "Window to the Night Sky", [
        ("night_sky", "Mia pressed her nose to the attic window and gasped—a bright star had vanished!", [("mia", 0.48, 0.73, 1.05, False, "surprised", "standing", "lantern")], ("left", "Hey! Where did the wish-star go?", "mia")),
        ("attic", "She grabbed her cosy star-hoodie and yellow boots at once.", [("mia", 0.50, 0.74, 1.05, False, "determined", "standing", "lantern")], ("right", "I have to find out what happened!", "mia")),
        ("night_sky", "Outside, a glowing ribbon of golden stardust curled into the sky.", [("mia", 0.50, 0.74, 1.02, False, "curious", "standing", "lantern")], ("left", "Look! A secret trail of starlight!", "mia")),
    ]),
    (3, "2x2", "A Trail of Golden Dust", [
        ("night_sky", "Mia lit her brass lantern and held it high against the twilight.", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("left", "My lantern will guide me!", "mia")),
        ("cloud_stairs", "Moonlit puffs gathered beside the roof like soft stepping stones.", [("mia", 0.48, 0.74, 1.0, False, "surprised", "standing", "lantern")], ("right", "Are those stairs made of clouds?!", "mia")),
        ("cloud_stairs", "One yellow boot tested the first fluffy step—it held gently!", [("mia", 0.52, 0.74, 1.05, False, "laughing", "standing", "lantern")], ("left", "Whoa, it's bouncy and warm!", "mia")),
        ("night_sky", "Up she climbed into the twinkling lavender night.", [("mia", 0.50, 0.74, 1.02, False, "determined", "standing", "lantern")], ("right", "Next stop: the floating islands!", "mia")),
    ]),
    (4, "left_tall_2", "The Cloud Staircase", [
        ("cloud_stairs", "Higher and higher Mia climbed above sleepy rooftops and sparkling rivers.", [("mia", 0.50, 0.72, 1.05, False, "happy", "standing", "lantern")], ("left", "The whole town looks like a toy box!", "mia")),
        ("night_sky", "A friendly comet zipped past, leaving silver dust behind.", [("mia", 0.50, 0.74, 1.0, False, "surprised", "standing", "lantern")], ("right", "Whoa! Excuse me, Mr. Comet!", "mia")),
        ("lantern_island", "Soon a floating garden glowing with paper lanterns drifted into view.", [("mia", 0.50, 0.74, 1.02, False, "curious", "standing", "lantern")], ("left", "Someone lives up here in the clouds!", "mia")),
    ]),
    (5, "2_top_bottom_wide", "Island of Paper Lanterns", [
        ("lantern_island", "Mia stepped onto soft moss where sky-owls tended warm lanterns.", [("mia", 0.36, 0.74, 0.96, False, "happy", "standing", "lantern"), ("ollie", 0.68, 0.44, 1.0, False, "curious")], ("left", "Excuse me, Mr. Owl—seen a lost star?", "mia")),
        ("lantern_island", "The owl adjusted his feathers and pointed across the silver mist.", [("ollie", 0.50, 0.48, 1.15, False, "curious")], ("right", "A tiny star drifted past at dusk!", "ollie")),
        ("observatory", "He showed Mia the gleaming dome of the Whispering Observatory.", [("mia", 0.38, 0.74, 0.96, False, "determined", "standing", "lantern"), ("ollie", 0.68, 0.46, 1.0, False, "happy", "flying")], ("left", "Thank you! I'll check the observatory!", "mia")),
    ]),
    (6, "3_rows", "Clue Number One", [
        ("lantern_island", "The wise owl handed Mia a tiny silver feather for good luck.", [("ollie", 0.38, 0.45, 1.05, False, "happy", "flying"), ("mia", 0.68, 0.74, 0.95, True, "happy", "standing", "lantern")], ("left", "Keep your lantern bright in the fog!", "ollie")),
        ("cloud_stairs", "Mia hopped across glowing cloud bridges humming a tune.", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("right", "Left foot, right foot, steady as can be!", "mia")),
        ("observatory", "Ahead rose the starry dome of the Whispering Observatory.", [("mia", 0.50, 0.74, 1.05, False, "curious", "standing", "lantern")], ("left", "Let's see what's hiding inside!", "mia")),
    ]),
    (7, "top_wide_2", "The Brass Telescope", [
        ("observatory", "Inside, Mia peered through a giant brass telescope aimed at the northern mist.", [("mia", 0.50, 0.74, 1.08, False, "surprised", "standing", "lantern")], ("left", "Aha! A tiny amber flicker behind that cloud!", "mia")),
        ("observatory", "She adjusted the polished brass dial to zoom closer.", [("mia", 0.48, 0.74, 1.02, False, "curious", "standing", "lantern")], ("right", "He looks lonely and shivering...", "mia")),
        ("cloud_stairs", "Mia hurried back outside toward the silver fog bank.", [("mia", 0.50, 0.74, 1.05, False, "determined", "standing", "lantern")], ("left", "Hang on, little star—I'm coming!", "mia")),
    ]),
    (8, "2x2", "Crossing the Rainbow Mist", [
        ("cloud_stairs", "Chilly fog swirled thickly across the stepping clouds.", [("mia", 0.50, 0.74, 1.05, False, "worried", "standing", "lantern")], ("left", "Brrr! It's hard to see ahead!", "mia")),
        ("cloud_stairs", "Mia swung her warm brass lantern in wide golden arcs.", [("mia", 0.50, 0.74, 1.05, False, "determined", "standing", "lantern")], ("right", "Warm lantern light, clear the path!", "mia")),
        ("night_sky", "The mist blushed pink and gold, revealing a glowing cloud-nest.", [("mia", 0.48, 0.74, 1.0, False, "happy", "standing", "lantern")], ("left", "Oh! I hear tiny sniffles!", "mia")),
        ("night_sky", "Curled inside the nest sat a tiny faded star!", [("pippin", 0.52, 0.52, 1.2, False, "worried")], ("right", "Wh-who's there?", "pippin")),
    ]),
    (9, "left_tall_2", "The Shy Little Star", [
        ("night_sky", "Tucked inside the silver cloud sat Pippin, glowing only faintly.", [("mia", 0.35, 0.74, 0.96, False, "curious", "standing", "lantern"), ("pippin", 0.68, 0.52, 1.15, False, "worried")], ("left", "Hello, little star! Why are you hiding?", "mia")),
        ("night_sky", "Pippin hid behind his star-points shyly.", [("pippin", 0.50, 0.52, 1.2, False, "worried")], ("right", "I'm too small... nobody notices me.", "pippin")),
        ("night_sky", "Mia knelt gently beside him with a warm smile.", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("left", "That's not true at all, Pippin!", "mia")),
    ]),
    (10, "right_tall_2", "Why Stars Shine", [
        ("night_sky", "Pippin blinked in surprise as Mia sat beside him on the cloud.", [("pippin", 0.50, 0.52, 1.15, False, "curious")], ("left", "You mean someone down on Earth knows me?", "pippin")),
        ("night_sky", "Mia pointed toward her distant blue planet below.", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("right", "I count you every single night!", "mia")),
        ("night_sky", "She told Pippin how children whispered dreams and bedtime wishes up to him.", [("pippin", 0.36, 0.52, 1.1, False, "happy"), ("mia", 0.68, 0.74, 0.95, True, "happy", "standing", "lantern")], ("left", "You light up our whole night sky!", "mia")),
    ]),
    (11, "2_top_bottom_wide", "Sharing Lantern Warmth", [
        ("night_sky", "Mia touched her warm lantern gently to Pippin's golden hand.", [("mia", 0.38, 0.74, 0.96, False, "happy", "standing", "lantern"), ("pippin", 0.68, 0.48, 1.2, False, "surprised")], ("left", "Share a spark of warmth with me!", "mia")),
        ("night_sky", "Whoa! A warm tingle rushed right through Pippin!", [("pippin", 0.50, 0.50, 1.25, False, "happy")], ("right", "I feel warm and bright again!", "pippin")),
        ("night_sky", "Suddenly Pippin glowed as brightly as a golden sunflower!", [("mia", 0.36, 0.74, 0.95, False, "laughing", "standing", "lantern"), ("pippin", 0.68, 0.48, 1.25, False, "laughing")], ("left", "Look at you shine, Pippin!", "mia")),
    ]),
    (12, "top_wide_2", "The Sky-Choir Awakens", [
        ("night_sky", "Comets and crescent moons hummed a joyful melody across the cosmos!", [("pippin", 0.55, 0.48, 1.28, False, "laughing"), ("mia", 0.28, 0.74, 0.92, False, "happy", "standing", "lantern")], ("left", "Ready to go home to your constellation?", "mia")),
        ("night_sky", "Pippin spun happily in the lavender sky.", [("pippin", 0.50, 0.50, 1.25, False, "laughing")], ("right", "Yes! Let's fly together!", "pippin")),
        ("cloud_stairs", "Holding Mia's hand, Pippin floated gracefully toward the Little Dipper.", [("mia", 0.48, 0.74, 1.0, False, "happy", "standing", "lantern")], ("left", "Up we go—higher than the clouds!", "mia")),
    ]),
    (13, "2x2", "Floating Back Home", [
        ("night_sky", "Pippin clicked neatly back into the tip of his constellation!", [("pippin", 0.52, 0.48, 1.25, False, "laughing")], ("left", "Home at last!", "pippin")),
        ("night_sky", "Every neighbour star twinkled to welcome him back.", [("mia", 0.50, 0.74, 1.02, False, "happy", "standing", "lantern")], ("right", "The Little Dipper is complete again!", "mia")),
        ("lantern_island", "Below, the paper-lantern owls hooted in applause.", [("ollie", 0.50, 0.48, 1.15, False, "happy", "flying")], ("left", "Hooray for Mia and Pippin!", "ollie")),
        ("night_sky", "Pippin waved goodbye with a bright golden wink.", [("pippin", 0.50, 0.50, 1.22, False, "wink")], ("right", "Thank you for reminding me why I shine!", "pippin")),
    ]),
    (14, "3_rows", "A Shower of Gratitude", [
        ("lantern_island", "Golden stardust drifted gently past Luna and Mia like warm fireflies.", [("luna", 0.35, 0.44, 1.1, False, "happy", "flying"), ("mia", 0.68, 0.74, 0.95, True, "laughing", "standing", "lantern")], ("left", "What a magical golden snowstorm!", "mia")),
        ("cloud_stairs", "A shimmering silver moonbeam curved right down to Mia's boots.", [("mia", 0.50, 0.74, 1.02, False, "surprised", "standing", "lantern")], ("right", "Look—a moonbeam slide home!", "mia")),
        ("night_sky", "Mia waved one last time before stepping onto the beam.", [("mia", 0.50, 0.74, 1.02, False, "happy", "standing", "lantern")], ("left", "See you tomorrow night, stars!", "mia")),
    ]),
    (15, "right_tall_2", "Sliding Down a Moonbeam", [
        ("cloud_stairs", "Whoosh! Mia glided smoothly down the glowing silver arc.", [("mia", 0.50, 0.72, 1.05, False, "laughing", "standing", "lantern")], ("left", "Wheee! Faster than a sled!", "mia")),
        ("lantern_island", "Past the sleepy lantern owls she waved goodnight.", [("ollie", 0.50, 0.48, 1.12, False, "happy")], ("right", "Sweet dreams, little stargazer!", "ollie")),
        ("attic", "Softly, her yellow boots landed right back on her attic balcony!", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("left", "Safe and sound back home!", "mia")),
    ]),
    (16, "top_wide_2", "Back in Her Cozy Room", [
        ("attic", "Mia hung her brass lantern carefully beside the window as midnight chimed.", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("left", "Time for warm blankets and sweet dreams.", "mia")),
        ("attic", "She pulled off her yellow boots and tucked them neatly by the chest.", [("mia", 0.50, 0.74, 1.02, False, "happy", "standing", "")], ("right", "What an unforgettable night!", "mia")),
        ("night_sky", "Through the glass, the whole sky glowed with peaceful starlight.", [("pippin", 0.50, 0.48, 1.25, False, "happy")], ("left", "Goodnight, Mia!", "pippin")),
    ]),
    (17, "2_top_bottom_wide", "Looking Up Once More", [
        ("night_sky", "Mia leaned on the sill and smiled up at her constellation.", [("mia", 0.50, 0.74, 1.05, False, "happy", "standing", "lantern")], ("left", "There you are, Pippin!", "mia")),
        ("night_sky", "High above, the little star gave one unmistakable golden wink.", [("pippin", 0.50, 0.50, 1.25, False, "wink")], ("right", "Shine bright, friend!", "pippin")),
        ("attic", "With a happy sigh, Mia whispered a bedtime wish for every lonely heart.", [("mia", 0.50, 0.74, 1.05, False, "laughing", "standing", "lantern")], ("left", "Kindness always finds the light!", "mia")),
    ]),
    (18, "splash_end", "The End — Kindness Lights the Sky!", [
        ("night_sky", "Thank you for reading The Mystery of the Lost Star! Even one kind word can help someone shine.", [("mia", 0.38, 0.73, 1.08, False, "laughing", "standing", "lantern"), ("pippin", 0.68, 0.36, 1.25, False, "happy")], ("left", "Kindness makes the whole sky brighter!", "mia")),
    ]),
]

COMIC_3_BUILT = build_rich_comic(COMIC_3_SPEC)

