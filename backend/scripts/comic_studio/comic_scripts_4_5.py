"""
Detailed, unique multi-panel comic scripts (Pages 2-18) for Comics 4 and 5:
- Comic 4: The Robot Who Learned to Smile (Bolt & Maya)
- Comic 5: The Magical Adventures of Tenali (Tenali & King Krishnadevaraya)
Every panel has bespoke narration, speech bubbles, and varied character states.
"""

from .comic_scripts_1_3 import build_rich_comic

COMIC_4_SPEC = [
    (2, "top_wide_2", "Beep! Morning Diagnostics", [
        ("workshop", "At 7:00 AM sharp, Bolt booted up in the sunny botanical workshop ready to count gears.", [("bolt", 0.50, 0.74, 1.05, False, "curious")], ("left", "SYSTEM CHECK: 42 POTS. 100% TIDY.", "bolt")),
        ("workshop", "He lined up every paintbrush by exact millimetre length.", [("bolt", 0.48, 0.75, 1.05, False, "determined", "standing", "brush")], ("right", "BRUSHES SORTED: SMALL TO LARGE.", "bolt")),
        ("garden_porch", "Outside, birds sang in the sunshine—though Bolt's sensors only measured decibels.", [("bolt", 0.50, 0.74, 1.02, False, "curious")], ("left", "CHIRP FREQUENCY: PLEASANT BUT UNEXPLAINED.", "bolt")),
    ]),
    (3, "2x2", "A Curious Question", [
        ("workshop", "Peeking out the window, Bolt saw neighbours laughing on the garden path.", [("bolt", 0.50, 0.74, 1.06, False, "curious")], ("left", "WHY ARE THEIR FACES CURVING UPWARD?", "bolt")),
        ("workshop", "Bolt checked his giant memory bank from A to Z.", [("bolt", 0.48, 0.75, 1.05, False, "worried")], ("right", "ERROR 404: WHAT IS A SMILE?", "bolt")),
        ("workshop", "He tried pulling his metal mouth corners with two fingers.", [("bolt", 0.50, 0.75, 1.06, False, "curious")], ("left", "CLANK. NO WARM FEELING DETECTED.", "bolt")),
        ("workshop", "Then cheerful footsteps skipped right up to the greenhouse door!", [("bolt", 0.50, 0.75, 1.04, False, "surprised")], ("right", "INCOMING VISITOR!", "bolt")),
    ]),
    (4, "left_tall_2", "Enter Maya with a Sunflower", [
        ("workshop", "Eight-year-old Maya burst inside holding paintbrushes and a giant yellow sunflower!", [("maya", 0.36, 0.73, 0.96, False, "happy", "standing", "sunflower"), ("bolt", 0.68, 0.75, 0.95, True, "curious")], ("left", "Good morning, Bolt! Ready to paint?", "maya")),
        ("workshop", "Bolt's amber eyes whirred as he scanned the bright yellow petals.", [("bolt", 0.50, 0.75, 1.06, False, "curious")], ("right", "PETAL COUNT: 34. VERY YELLOW, MAYA!", "bolt")),
        ("workshop", "Maya giggled and set the flower right on the wooden worktable.", [("maya", 0.50, 0.73, 1.05, False, "laughing", "standing", "sunflower")], ("left", "We're painting feelings today—not formulas!", "maya")),
    ]),
    (5, "2_top_bottom_wide", "Observation Mode Activated", [
        ("workshop", "Bolt tilted his sky-blue head to measure Maya's cheerful grin.", [("bolt", 0.50, 0.75, 1.05, False, "curious")], ("left", "YOUR MOUTH CURVED 18 DEGREES. HOW?", "bolt")),
        ("workshop", "Maya beamed even wider and tapped her own heart.", [("maya", 0.50, 0.73, 1.05, False, "laughing", "standing", "sunflower")], ("right", "Smiles start inside when you feel joyful!", "maya")),
        ("workshop", "Bolt opened his notebook eagerly—determined to crack the mystery.", [("bolt", 0.36, 0.75, 0.95, False, "determined"), ("maya", 0.68, 0.73, 0.95, True, "happy")], ("left", "TEACH ME EXPERIMENT ONE, PLEASE!", "bolt")),
    ]),
    (6, "3_rows", "The First Painting Lesson", [
        ("workshop", "Maya handed Bolt a round wooden brush and pots of bright gouache paint.", [("bolt", 0.36, 0.75, 0.95, False, "curious", "standing", "brush"), ("maya", 0.68, 0.73, 0.95, True, "happy")], ("left", "Paint whatever makes you happy!", "maya")),
        ("workshop", "Bolt drew a mathematically perfect compass circle—neat, grey, and symmetrical.", [("bolt", 0.50, 0.75, 1.05, False, "determined", "standing", "brush")], ("right", "RADIUS = 5.00 CENTIMETRES!", "bolt")),
        ("workshop", "Maya smiled gently and dipped his brush in sunny orange paint.", [("maya", 0.50, 0.73, 1.05, False, "happy", "standing", "sunflower")], ("left", "Forget rulers! Try swirling colours freely!", "maya")),
    ]),
    (7, "top_wide_2", "Splash of Orange Paint!", [
        ("workshop", "Whoops! A big drop of orange paint landed right on Bolt's round nose—Maya burst into giggles!", [("maya", 0.36, 0.73, 0.96, False, "laughing"), ("bolt", 0.68, 0.75, 0.95, True, "surprised", "standing", "brush")], ("left", "Haha! You look like a tangerine robot!", "maya")),
        ("workshop", "Maya quickly dabbed a matching tiny dot of yellow paint on her own cheek.", [("maya", 0.50, 0.73, 1.05, False, "laughing")], ("right", "Now we're matching polka-dot artists!", "maya")),
        ("workshop", "Bolt blinked—seeing Maya laugh made his chest panel glow softly.", [("bolt", 0.50, 0.75, 1.06, False, "happy", "standing", "brush")], ("left", "MY CHEST GAUGE IS GETTING WARM!", "bolt")),
    ]),
    (8, "2x2", "A Funny Warm Feeling", [
        ("workshop", "Instead of wiping the mess away, Bolt swirled orange loops across the paper.", [("bolt", 0.50, 0.75, 1.06, False, "happy", "standing", "brush")], ("left", "SWIRLS ARE... STRANGELY DELIGHTFUL!", "bolt")),
        ("workshop", "Maya cheered as bright petals bloomed across their shared canvas.", [("maya", 0.50, 0.73, 1.05, False, "happy")], ("right", "Look how alive your sunflower looks!", "maya")),
        ("workshop", "Bolt's cooling fan hummed a happy little tune.", [("bolt", 0.50, 0.75, 1.06, False, "happy")], ("left", "SENSORS DETECT: COZY WARMTH.", "bolt")),
        ("garden_porch", "Next, Maya invited Bolt outside to tend the thirsty seedlings.", [("maya", 0.36, 0.73, 0.95, False, "happy"), ("bolt", 0.68, 0.75, 0.95, True, "happy")], ("right", "Come help me water the garden!", "maya")),
    ]),
    (9, "left_tall_2", "Watering the Seedlings", [
        ("garden_porch", "Out on the sunny porch, Bolt poured gentle drops onto tiny green sprouts.", [("maya", 0.36, 0.73, 0.95, False, "happy", "standing", "sunflower"), ("bolt", 0.68, 0.75, 0.95, True, "happy")], ("left", "Flowers love patience just like friends do!", "maya")),
        ("garden_porch", "A tiny yellow butterfly landed softly on Bolt's coiled antenna.", [("bolt", 0.50, 0.75, 1.06, False, "surprised")], ("right", "HELLO, TINY WINGED FRIEND!", "bolt")),
        ("garden_porch", "Maya clapped softly so they wouldn't startle the butterfly.", [("maya", 0.50, 0.73, 1.05, False, "laughing")], ("left", "Even butterflies like you, Bolt!", "maya")),
    ]),
    (10, "right_tall_2", "Baking Honey Cookies", [
        ("kitchen", "In the kitchen, Bolt measured honey to the exact drop while Maya giggled.", [("bolt", 0.50, 0.75, 1.05, False, "happy", "standing", "cookie")], ("left", "100 GRAMS FLOUR + ONE GIGGLE!", "bolt")),
        ("kitchen", "Maya cut funny star-shaped cookies and dusted flour on Bolt's visor.", [("maya", 0.50, 0.73, 1.05, False, "laughing")], ("right", "Star cookies for our neighbourhood!", "maya")),
        ("kitchen", "Soon the kitchen smelled like warm honey and toasted vanilla.", [("bolt", 0.36, 0.75, 0.95, False, "happy", "standing", "cookie"), ("maya", 0.68, 0.73, 0.95, True, "happy")], ("left", "DING! COOKIE PROTOCOL COMPLETE!", "bolt")),
    ]),
    (11, "2_top_bottom_wide", "Sharing on the Porch", [
        ("garden_porch", "Bolt carried a warm plate of star cookies out to the sunny porch.", [("bolt", 0.50, 0.75, 1.06, False, "happy", "standing", "cookie")], ("left", "FRESH HONEY COOKIES FOR EVERYONE!", "bolt")),
        ("garden_porch", "When neighbours smiled back, Bolt's chest lamp glowed gold.", [("maya", 0.50, 0.73, 1.05, False, "happy")], ("right", "See how sharing spreads smiles?", "maya")),
        ("garden_porch", "Bolt recorded a brand-new discovery in his memory core.", [("bolt", 0.50, 0.75, 1.06, False, "happy", "standing", "cookie")], ("left", "SHARING COOKIES MULTIPLIES HAPPINESS!", "bolt")),
    ]),
    (12, "top_wide_2", "Rainy Afternoon Blues", [
        ("workshop", "Later, Maya accidentally tore her favourite drawing and sat quietly with misty eyes.", [("maya", 0.44, 0.74, 1.02, False, "worried"), ("bolt", 0.72, 0.75, 0.95, True, "curious")], ("left", "Oh no... I ruined my whole painting.", "maya")),
        ("workshop", "Bolt's cheerful fan stopped humming. His amber eyes dimmed with concern.", [("bolt", 0.50, 0.75, 1.06, False, "worried")], ("right", "WHY DOES MY CHEST FEEL HEAVY TOO?", "bolt")),
        ("workshop", "Without checking any manual, Bolt knew what Maya needed most.", [("bolt", 0.50, 0.75, 1.06, False, "determined")], ("left", "I MUST HELP MY FRIEND!", "bolt")),
    ]),
    (13, "2x2", "Learning Empathy", [
        ("workshop", "Gently, Bolt picked up a bright blooming sunflower from the windowsill.", [("bolt", 0.50, 0.75, 1.05, False, "happy")], ("left", "HERE IS SOMETHING BRIGHT FOR YOU!", "bolt")),
        ("workshop", "Maya wiped her eyes and looked up in gentle surprise.", [("maya", 0.50, 0.74, 1.05, False, "curious", "standing", "sunflower")], ("right", "You brought me a sunflower, Bolt?", "maya")),
        ("workshop", "Bolt held out clear tape and a fresh sheet of cream paper.", [("bolt", 0.50, 0.75, 1.05, False, "happy", "standing", "brush")], ("left", "WE CAN FIX IT—AND PAINT TWO MORE!", "bolt")),
        ("workshop", "A soft smile slowly returned to Maya's face.", [("maya", 0.50, 0.73, 1.05, False, "happy", "standing", "sunflower")], ("right", "Thank you for caring, Bolt!", "maya")),
    ]),
    (14, "left_tall_2", "A Hug for a Robot", [
        ("workshop", "Maya wrapped her arms around Bolt's sky-blue chassis—his heart panel lit up warm gold!", [("maya", 0.40, 0.73, 0.96, False, "happy"), ("bolt", 0.64, 0.75, 0.96, True, "happy")], ("left", "You're the best friend ever, Bolt!", "maya")),
        ("workshop", "Bolt's little antenna bounced like a happy spring.", [("bolt", 0.50, 0.75, 1.06, False, "happy")], ("right", "HEART PANEL AT 1000% GLOW!", "bolt")),
        ("workshop", "Together they taped the torn corner and turned it into a gold leaf.", [("maya", 0.50, 0.73, 1.04, False, "laughing")], ("left", "Even mistakes can turn into art!", "maya")),
    ]),
    (15, "3_rows", "Drawing from the Heart", [
        ("workshop", "Picking up his paintbrush again, Bolt painted joyful swirling wildflowers.", [("bolt", 0.36, 0.75, 0.96, False, "happy", "standing", "brush"), ("maya", 0.68, 0.73, 0.96, True, "happy")], ("left", "NO RULERS THIS TIME—JUST COLOUR!", "bolt")),
        ("workshop", "He added smiling suns, dancing bees, and two friends holding hands.", [("bolt", 0.50, 0.75, 1.05, False, "laughing", "standing", "brush")], ("right", "LOOK AT ALL THESE COLOURS!", "bolt")),
        ("workshop", "Maya stepped back and beamed—their canvas looked magnificent.", [("maya", 0.50, 0.73, 1.05, False, "laughing", "standing", "sunflower")], ("left", "That's a true masterpiece!", "maya")),
    ]),
    (16, "right_tall_2", "The Mirror Moment", [
        ("workshop", "Maya held up a small pocket mirror beside their sunny painting.", [("maya", 0.50, 0.73, 1.05, False, "happy")], ("left", "Look in the mirror, Bolt!", "maya")),
        ("workshop", "Bolt gasped—for the very first time, his mouth curved upward all by itself!", [("bolt", 0.50, 0.75, 1.08, False, "laughing")], ("right", "WAIT... AM I SMILING?!", "bolt")),
        ("workshop", "No formula or code had forced it—friendship itself had taught him how.", [("bolt", 0.38, 0.75, 0.98, False, "laughing"), ("maya", 0.68, 0.73, 0.96, True, "laughing")], ("left", "You learned straight from the heart!", "maya")),
    ]),
    (17, "top_wide_2", "Program Installed: Friendship", [
        ("garden_porch", "Maya cheered and clapped as Bolt beamed proudly out into the blooming garden!", [("maya", 0.36, 0.73, 0.98, False, "laughing", "standing", "sunflower"), ("bolt", 0.68, 0.75, 0.98, True, "laughing")], ("left", "No software update needed!", "maya")),
        ("garden_porch", "Bolt waved happily to every passing neighbour and songbird.", [("bolt", 0.50, 0.75, 1.06, False, "laughing")], ("right", "GOOD DAY, WONDERFUL WORLD!", "bolt")),
        ("workshop", "On his chest screen, a brand-new heart icon glowed forever.", [("bolt", 0.50, 0.75, 1.05, False, "happy")], ("left", "FRIENDSHIP MODE: ALWAYS ACTIVE.", "bolt")),
    ]),
    (18, "splash_end", "The End — Joy Is Shared Together!", [
        ("garden_porch", "Thank you for reading The Robot Who Learned to Smile! Kindness teaches even circuits how to shine.", [("bolt", 0.38, 0.74, 1.1, False, "laughing", "standing", "brush"), ("maya", 0.67, 0.73, 1.08, True, "laughing", "standing", "sunflower")], ("left", "SMILE STATUS: PERMANENTLY ON!", "bolt")),
    ]),
]


COMIC_5_SPEC = [
    (2, "top_wide_2", "Sunrise in Vijayanagara", [
        ("palace", "Morning temple bells rang across carved sandstone arches in sunny Vijayanagara.", [("tenali", 0.48, 0.73, 1.05, False, "happy", "standing", "scroll")], ("left", "What a bright morning for royal riddles!", "tenali")),
        ("palace", "Marigolds bloomed along the courtyard fountains as ministers hurried inside.", [("tenali", 0.50, 0.73, 1.02, False, "curious", "standing", "scroll")], ("right", "Why is everyone whispering today?", "tenali")),
        ("palace", "Inside the throne hall, a mysterious sealed scroll waited on a golden cushion.", [("king", 0.48, 0.74, 1.04, False, "curious")], ("left", "A visiting scholar sent us a challenge!", "king")),
    ]),
    (3, "2x2", "The King's Puzzled Brow", [
        ("palace", "King Krishnadevaraya read the scroll aloud and raised an eyebrow.", [("king", 0.50, 0.74, 1.05, False, "worried")], ("left", "Weigh my royal elephant—without any scale!", "king")),
        ("palace", "Tenali stroked his chin with a playful twinkle in his eyes.", [("tenali", 0.50, 0.73, 1.05, False, "curious", "standing", "scroll")], ("right", "Hmm... no giant balance scale allowed?", "tenali")),
        ("palace", "The boastful visitor laughed behind his silk fan.", [("king", 0.50, 0.74, 1.04, False, "worried")], ("left", "Can nobody in Vijayanagara solve this?", "king")),
        ("palace", "Tenali stepped calmly onto the sunlit marble floor.", [("tenali", 0.50, 0.73, 1.06, False, "wink")], ("right", "Actually, Your Majesty—I can weigh him by noon!", "tenali")),
    ]),
    (4, "left_tall_2", "Ministers Scratch Their Heads", [
        ("palace", "Other ministers argued about giant wooden seesaws and hundred-man ropes.", [("king", 0.36, 0.74, 0.96, False, "worried"), ("tenali", 0.68, 0.74, 0.96, True, "wink")], ("left", "Your Majesty, may I try a gentler idea?", "tenali")),
        ("palace", "The King nodded eagerly—Tenali's wit had never failed before.", [("king", 0.50, 0.74, 1.05, False, "curious")], ("right", "Tell us what you need, clever Tenali!", "king")),
        ("palace", "Tenali bowed cheerfully with a brush and scroll in hand.", [("tenali", 0.50, 0.73, 1.06, False, "happy", "standing", "brush")], ("left", "Just one river boat and baskets of stones!", "tenali")),
    ]),
    (5, "2_top_bottom_wide", "Tenali Steps Forward", [
        ("palace", "Everyone marched out of the palace gates curious to see Tenali's trick.", [("tenali", 0.50, 0.73, 1.05, False, "happy")], ("left", "Follow me down to the Lotus River!", "tenali")),
        ("palace", "King Krishnadevaraya followed right behind with his royal umbrella.", [("king", 0.50, 0.74, 1.05, False, "curious")], ("right", "How can stones weigh a royal elephant?", "king")),
        ("river_pier", "At the sunny pier, a sturdy wooden barge bobbed gently on blue water.", [("tenali", 0.38, 0.73, 0.98, False, "happy"), ("king", 0.68, 0.73, 0.96, True, "curious")], ("left", "Watch what happens when the elephant boards!", "tenali")),
    ]),
    (6, "3_rows", "Down by the Lotus River", [
        ("river_pier", "Gently, the royal elephant stepped onto the wooden barge—splash!", [("tenali", 0.48, 0.72, 1.02, False, "determined")], ("left", "Steady now! Look how deep the boat sinks!", "tenali")),
        ("river_pier", "The river rose steadily up the side of the wooden hull.", [("king", 0.50, 0.73, 1.04, False, "surprised")], ("right", "The heavy elephant pushed the boat down!", "king")),
        ("river_pier", "Tenali knelt cleanly along the pier edge with bright marigold paint.", [("tenali", 0.50, 0.73, 1.05, False, "happy", "standing", "brush")], ("left", "Hold still one second while I mark it!", "tenali")),
    ]),
    (7, "top_wide_2", "Marking the Waterline", [
        ("river_pier", "Tenali painted a bright yellow line right where the water touched the boat.", [("tenali", 0.38, 0.73, 0.98, False, "happy", "standing", "brush"), ("king", 0.68, 0.73, 0.96, True, "curious")], ("left", "Now lead the elephant safely back ashore!", "tenali")),
        ("river_pier", "With the elephant back on land, the empty boat floated high again.", [("king", 0.50, 0.73, 1.04, False, "curious")], ("right", "And now what comes next, Tenali?", "king")),
        ("river_pier", "Tenali pointed toward piles of smooth river stones on the bank.", [("tenali", 0.50, 0.73, 1.06, False, "wink")], ("left", "Load those stones into the boat!", "tenali")),
    ]),
    (8, "2x2", "Stones Replace the Elephant", [
        ("river_pier", "Helpers carried basket after basket of smooth pebbles onto the barge.", [("tenali", 0.50, 0.73, 1.05, False, "determined")], ("left", "Keep adding stones gently!", "tenali")),
        ("river_pier", "Slowly, the wooden hull sank lower and lower into the river.", [("king", 0.50, 0.73, 1.04, False, "surprised")], ("right", "Look! It's reaching the marigold mark!", "king")),
        ("river_pier", "Stop! The river touched Tenali's painted line—not an inch too high or low!", [("tenali", 0.50, 0.73, 1.06, False, "laughing")], ("left", "Same waterline means the exact same weight!", "tenali")),
        ("river_pier", "Every courtier gasped—now they could weigh the small stones one basket at a time!", [("king", 0.50, 0.73, 1.04, False, "laughing")], ("right", "Every single pebble fits on a normal scale!", "king")),
    ]),
    (9, "left_tall_2", "Counting Bit by Bit", [
        ("river_pier", "Within minutes, Tenali tallied all the baskets and announced the exact weight!", [("tenali", 0.36, 0.73, 0.98, False, "happy", "standing", "scroll"), ("king", 0.68, 0.73, 0.98, True, "laughing")], ("left", "Brilliant, Tenali! Not a giant scale in sight!", "king")),
        ("river_pier", "Even the boastful visitor clapped in genuine admiration.", [("tenali", 0.50, 0.73, 1.05, False, "happy", "standing", "scroll")], ("right", "Big problems shrink when broken into small pieces!", "tenali")),
        ("palace", "Cheers echoed all the way back to the palace courtyard.", [("king", 0.50, 0.74, 1.05, False, "happy")], ("left", "Vijayanagara celebrates wisdom!", "king")),
    ]),
    (10, "right_tall_2", "Applause Across the Pier", [
        ("palace", "The elephant received a giant basket of sugarcane as a thank-you treat.", [("tenali", 0.50, 0.73, 1.05, False, "laughing")], ("left", "Thank you for being our star helper!", "tenali")),
        ("palace", "King Krishnadevaraya grinned—little did they know another trickster had arrived!", [("king", 0.50, 0.74, 1.05, False, "curious")], ("right", "Wait—who is that merchant with an empty frame?", "king")),
        ("palace", "Tenali stepped closer with a mischievous smile.", [("tenali", 0.50, 0.73, 1.06, False, "wink", "standing", "scroll")], ("left", "Aha! Let's see what he's selling!", "tenali")),
    ]),
    (11, "2_top_bottom_wide", "The Invisible Painting Trick", [
        ("palace", "A greedy merchant held up a completely blank frame, claiming only wise people could see his art!", [("king", 0.50, 0.74, 1.04, False, "curious")], ("left", "Hmm... I only see bare wood and canvas...", "king")),
        ("palace", "Courtiers nervously pretended to admire it so nobody would call them foolish.", [("tenali", 0.50, 0.73, 1.05, False, "wink")], ("right", "Oh, what dazzling invisible peacocks!", "tenali")),
        ("palace", "The merchant rubbed his hands greedily, demanding a pouch of gold!", [("king", 0.36, 0.74, 0.95, False, "surprised"), ("tenali", 0.68, 0.74, 0.96, True, "laughing")], ("left", "Pay him at once, Tenali—in style!", "tenali")),
    ]),
    (12, "top_wide_2", "Tenali Plays Along", [
        ("palace", "With a grand bow, Tenali handed the merchant an empty velvet pouch!", [("tenali", 0.38, 0.73, 0.98, False, "laughing"), ("king", 0.68, 0.73, 0.96, True, "surprised")], ("left", "Only clever eyes can see my invisible gold coins!", "tenali")),
        ("palace", "The merchant peered inside the empty bag and blushed bright tomato-red!", [("tenali", 0.50, 0.73, 1.05, False, "wink")], ("right", "Count every invisible coin carefully!", "tenali")),
        ("palace", "The King slapped his knee and burst into booming laughter.", [("king", 0.50, 0.74, 1.06, False, "laughing")], ("left", "Haha! Caught in his own trap!", "king")),
    ]),
    (13, "2x2", "Laughter Restores Honesty", [
        ("palace", "Ashamed, the merchant bowed low and apologized to the royal court.", [("king", 0.50, 0.74, 1.04, False, "happy")], ("left", "Honest work always shines brighter than tricks!", "king")),
        ("palace", "Tenali handed him real brushes so he could paint genuine colourful murals.", [("tenali", 0.50, 0.73, 1.05, False, "happy", "standing", "brush")], ("right", "Here—paint something everyone can enjoy!", "tenali")),
        ("palace", "Even the merchant smiled warmly, grateful for the gentle lesson.", [("tenali", 0.50, 0.73, 1.04, False, "happy")], ("left", "Kindness teaches better than anger!", "tenali")),
        ("banyan_village", "Soon Tenali strolled out into the sunny village lane.", [("tenali", 0.50, 0.73, 1.05, False, "happy", "standing", "mango")], ("right", "Time to visit my favourite audience!", "tenali")),
    ]),
    (14, "left_tall_2", "Mangoes for Village Kids", [
        ("banyan_village", "Beneath the cool banyan tree, Tenali shared sweet golden mangoes with the village kids!", [("tenali", 0.36, 0.73, 0.98, False, "happy", "standing", "mango"), ("leo", 0.68, 0.74, 0.92, True, "laughing")], ("left", "Here's a riddle with every sweet mango!", "tenali")),
        ("banyan_village", "Children crowded around cheering for Tenali's funniest puzzles.", [("leo", 0.50, 0.74, 1.02, False, "happy")], ("right", "Tell us the trickiest one, Uncle Tenali!", "leo")),
        ("banyan_village", "Tenali tossed a golden mango gently into the air.", [("tenali", 0.50, 0.73, 1.05, False, "laughing", "standing", "mango")], ("left", "Ready, clever thinkers?", "tenali")),
    ]),
    (15, "3_rows", "Riddles Under the Banyan", [
        ("banyan_village", "Tenali grinned: 'What gets wetter the more it dries?'", [("tenali", 0.50, 0.73, 1.05, False, "curious", "standing", "mango")], ("left", "Think carefully—every clue is in the words!", "tenali")),
        ("banyan_village", "All the children shouted at once: 'A TOWEL!'", [("leo", 0.50, 0.74, 1.04, False, "laughing", "cheering")], ("right", "A TOWEL! Easy!", "leo")),
        ("banyan_village", "Tenali laughed heartily and handed out extra honey-sweet mangoes!", [("tenali", 0.50, 0.73, 1.06, False, "laughing", "standing", "mango")], ("left", "Right answer! Mangoes all around!", "tenali")),
    ]),
    (16, "right_tall_2", "Evening Courtyard Lamps", [
        ("palace", "As golden oil lamps flickered across the sandstone courtyard, Tenali returned to court.", [("tenali", 0.50, 0.73, 1.05, False, "happy", "standing", "scroll")], ("left", "May laughter always fill Vijayanagara!", "tenali")),
        ("palace", "King Krishnadevaraya welcomed his wisest friend beside the lotus fountain.", [("king", 0.50, 0.74, 1.05, False, "happy")], ("right", "You brought joy to every corner today!", "king")),
        ("palace", "Under evening stars, wisdom and humour stood hand in hand.", [("tenali", 0.38, 0.73, 0.98, False, "happy", "standing", "scroll"), ("king", 0.68, 0.73, 0.96, True, "happy")], ("left", "Wisdom shines brightest with kindness!", "tenali")),
    ]),
    (17, "top_wide_2", "A Royal Gold Inkwell", [
        ("palace", "King Krishnadevaraya presented Tenali with a carved golden lotus inkwell!", [("king", 0.36, 0.73, 0.96, False, "happy"), ("tenali", 0.68, 0.73, 0.98, True, "happy", "standing", "scroll")], ("left", "For keeping our kingdom clever and kind!", "king")),
        ("palace", "Tenali bowed deeply with gratitude and a cheerful grin.", [("tenali", 0.50, 0.73, 1.06, False, "happy", "standing", "scroll")], ("right", "I'll write a hundred more tales with this!", "tenali")),
        ("palace", "And across the palace gardens, peacocks danced into twilight.", [("king", 0.50, 0.74, 1.04, False, "laughing")], ("left", "To many more joyful adventures!", "king")),
    ]),
    (18, "splash_end", "The End — Wit & Kindness Win!", [
        ("palace", "Thank you for reading The Magical Adventures of Tenali! Calm thinking and good humour solve any puzzle.", [("tenali", 0.38, 0.73, 1.08, False, "laughing", "standing", "scroll"), ("king", 0.67, 0.73, 1.05, True, "laughing")], ("left", "Stay curious, stay kind, and keep smiling!", "tenali")),
    ]),
]

COMIC_4_PAGES = build_rich_comic(COMIC_4_SPEC)
COMIC_5_PAGES = build_rich_comic(COMIC_5_SPEC)
