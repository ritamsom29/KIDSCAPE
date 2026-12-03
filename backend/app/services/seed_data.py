from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.achievement import Achievement
from app.models.bookmark import Bookmark
from app.models.category import Category
from app.models.character import Character
from app.models.comic import Comic
from app.models.comic_page import ComicPage
from app.models.favourite import Favourite
from app.models.progress import ReadingProgress
from app.models.user import User
from app.services.r2_storage import r2_storage


CHARACTERS_DATA = [
    {
        "slug": "leo",
        "name": "Leo",
        "role_title": "The Curious Explorer",
        "description": "A brave nine-year-old mapmaker who never leaves home without his red scarf, pocket compass, and boundless curiosity.",
        "personality": "Brave, observant, endlessly curious, kind to every creature",
        "character_image": "characters/leo.webp",
        "comic_slugs": "little-explorer",
        "badge_color": "#FFE4D1",
    },
    {
        "slug": "milo",
        "name": "Milo",
        "role_title": "The Clever Forest Fox",
        "description": "A warm-hearted russet fox carrying a sage satchel full of forest herbs, acorn snacks, and clever shortcuts.",
        "personality": "Playful, resourceful, loyal friend, quick thinker",
        "character_image": "characters/milo.webp",
        "comic_slugs": "little-explorer,guardians-of-forest",
        "badge_color": "#FDE68A",
    },
    {
        "slug": "luna",
        "name": "Luna",
        "role_title": "The Starlight Songbird",
        "description": "An iridescent blue-violet songbird whose shimmering feathers glow softly whenever a hidden clue is nearby.",
        "personality": "Gentle, wise, musical, loves solving riddles",
        "character_image": "characters/luna.webp",
        "comic_slugs": "little-explorer,mystery-of-lost-star",
        "badge_color": "#ECE6F9",
    },
    {
        "slug": "mia",
        "name": "Mia",
        "role_title": "The Stargazer Dreamer",
        "description": "An imaginative eight-year-old who carries a brass lantern and follows constellation trails across floating cloud islands.",
        "personality": "Dreamy, compassionate, fearless at night, creative",
        "character_image": "characters/mia.webp",
        "comic_slugs": "mystery-of-lost-star",
        "badge_color": "#E1F1FD",
    },
    {
        "slug": "bolt",
        "name": "Bolt",
        "role_title": "The Sky-Blue Robot",
        "description": "Built to calculate numbers in record time, Bolt discovers that painting sunflowers and sharing laughter matter even more.",
        "personality": "Logical yet sweet, earnest, learning human feelings",
        "character_image": "characters/bolt.webp",
        "comic_slugs": "robot-who-learned-to-smile",
        "badge_color": "#D7F3FF",
    },
    {
        "slug": "tenali",
        "name": "Tenali",
        "role_title": "The Witty Court Scholar",
        "description": "A cheerful problem-solver in the royal court of Vijayanagara who turns tricky puzzles into joyful lessons with humour.",
        "personality": "Sharp-witted, joyful, fair-minded, loves clever riddles",
        "character_image": "characters/tenali.webp",
        "comic_slugs": "magical-adventures-of-tenali",
        "badge_color": "#FFF0C2",
    },
]


COMICS_DATA = [
    {
        "slug": "little-explorer",
        "title": "The Little Explorer",
        "subtitle": "An Enchanted Map, a Clever Fox & a Hidden Forest Secret",
        "description": "When Leo discovers a glowing brass-latched map inside his grandfather's attic box, he steps into Whispering Woods alongside Milo the fox and Luna the starlight bird to solve ancient riddles and uncover a treasure of friendship.",
        "category": "Adventure",
        "age_group": "6-10",
        "page_count": 18,
        "reading_duration": "12 mins",
        "reading_minutes": 12,
        "popularity_score": 98,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#F27D42",
        "story_beats": [
            ("Cover: The Little Explorer", "Welcome to The Little Explorer! Join Leo, Milo, and Luna on a magical journey."),
            ("Chapter 1: The Dusty Attic Box", "On a rainy Saturday morning, Leo opened an old carved wooden box and found a softly glowing parchment map."),
            ("The Compass Points West", "Leo wrapped his warm red scarf around his neck and followed the golden trail straight into Whispering Woods."),
            ("Meeting Milo the Fox", "Behind a patch of glowing teal ferns popped Milo, a friendly russet fox wearing a neat green satchel."),
            ("A Songbird in the Canopy", "From high above the mossy archway swooped Luna, whose shimmering feathers lit the shadowy trail ahead."),
            ("The Stepping-Stone Brook", "The trio reached a sparkling river where each mossy stone bore a carved animal riddle."),
            ("Solving the First Riddle", "Leo read the riddle aloud while Milo spotted matching paw prints pointing across the water."),
            ("The Whispering Hollow", "Inside a hollow cedar tree, hundreds of fireflies danced around a floating crystal key."),
            ("The Grumpy Bridge Troll's Puzzle", "A sleepy stone guardian blocked the bridge until Luna sang the gentle melody shown on the map."),
            ("Sharing Snacks at Sunset", "Resting beside giant orange mushrooms, Leo shared sweet berries with Milo and Luna."),
            ("The Mirror Lake", "Under twilight skies, the calm lake reflected constellations that matched the hidden lines on Leo's map."),
            ("The Ancient Stone Door", "Three glowing symbols waited on a mossy door. Together, Leo, Milo, and Luna pressed them at once."),
            ("The Hall of Living Stories", "Instead of gold coins, the treasure room held glowing storybooks that kept the entire forest alive."),
            ("A Promise to the Woods", "Leo promised to protect Whispering Woods and return whenever a new map appeared."),
            ("Walking Home Under Starlight", "Luna guided Leo and Milo safely back to the garden gate as warm lantern light welcomed them."),
            ("Grandfather's Smile", "At the kitchen table, Grandfather smiled knowingly as Leo tucked the compass safely away."),
            ("A New Spark on the Map", "Before bedtime, one more tiny golden island began to shimmer on the corner of the parchment."),
            ("The End — Until Next Adventure!", "Thank you for reading The Little Explorer! Great explorers are made of curiosity and kindness."),
        ],
    },
    {
        "slug": "guardians-of-forest",
        "title": "The Guardians of the Forest",
        "subtitle": "Four Woodland Friends Unite to Save the Ancient Heart-Oak",
        "description": "When the crystal stream running beneath the Great Heart-Oak suddenly slows to a trickle, Barnaby the badger, Pip the squirrel, Ollie the owl, and Clover the fawn team up to restore harmony to their woodland home.",
        "category": "Animals",
        "age_group": "5-9",
        "page_count": 18,
        "reading_duration": "11 mins",
        "reading_minutes": 11,
        "popularity_score": 94,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#4CA87A",
        "story_beats": [
            ("Cover: The Guardians of the Forest", "Welcome to The Guardians of the Forest! Meet the brave woodland heroes."),
            ("Morning at the Heart-Oak", "Golden sunbeams warmed the mossy hollow where the woodland animals gathered each morning."),
            ("The Dry Brook Mystery", "Clover the fawn noticed the singing brook had gone quiet, leaving thirsty wildflowers drooping."),
            ("Barnaby Checks His Maps", "Barnaby adjusted his round brass spectacles and unrolled a bark scroll showing the mountain spring."),
            ("Ollie Takes Flight", "Ollie spread his golden wings above the treetops to spot where the water had stopped flowing."),
            ("High Above Pine Ridge", "Far upstream, fallen storm logs and tangled vines had built an accidental dam across the canyon."),
            ("Teamwork Council", "None of the animals could move the heavy logs alone, so they hatched a clever plan together."),
            ("Pip's Acorn Pulley", "Quick-pawed Pip tied strong woven vines around the tallest pine to lift the branches."),
            ("Beaver Neighbours Join In", "Hearing the call, the river beavers arrived with smiles to help clear the smaller twigs."),
            ("Heave-Ho Together!", "With Barnaby guiding, Clover pulling, and Ollie watching from above, the giant log shifted!"),
            ("Water Rushes Back", "Cool silver water splashed joyfully down the valley, bringing the singing brook back to life."),
            ("Thirsty Roots Drink Deep", "Down below, the Great Heart-Oak shimmered with fresh emerald leaves and golden blossoms."),
            ("Cleaning the Riverbank", "Before celebrating, every creature helped pick up stray pebbles and plant new clover seeds."),
            ("A Message for Visitors", "The guardians carved a friendly wooden sign reminding hikers to keep forest streams clean."),
            ("Lanterns in the Canopy", "As dusk arrived, fireflies and owl-song turned the ancient oak into a glowing woodland festival."),
            ("Badges of Acorn & Leaf", "Each guardian received a woven leaf ribbon for proving that small friends can do big things."),
            ("Promise of the Woods", "Looking out over the sparkling valley, the four friends vowed to watch over nature forever."),
            ("The End — Protect Our Green World!", "Thank you for reading The Guardians of the Forest! Teamwork keeps every home thriving."),
        ],
    },
    {
        "slug": "mystery-of-lost-star",
        "title": "The Mystery of the Lost Star",
        "subtitle": "A Moonlit Journey Across Floating Cloud Islands",
        "description": "One clear evening, Mia notices that the brightest wish-star in the Little Dipper has vanished. Armed with her brass lantern and yellow boots, she climbs a staircase of clouds to bring its light back home.",
        "category": "Mystery",
        "age_group": "7-11",
        "page_count": 18,
        "reading_duration": "13 mins",
        "reading_minutes": 13,
        "popularity_score": 96,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#7B68AE",
        "story_beats": [
            ("Cover: The Mystery of the Lost Star", "Welcome to The Mystery of the Lost Star! Step onto the cloud staircase with Mia."),
            ("Window to the Night Sky", "Mia pressed her nose to the attic window and gasped—the northernmost star in her favourite constellation was gone!"),
            ("A Trail of Golden Dust", "Outside on the balcony, a shimmering ribbon of stardust swirled upward into the lavender night."),
            ("The Cloud Staircase", "Holding her glowing brass lantern, Mia stepped bravely onto soft moonlit steps floating in the air."),
            ("Island of Paper Lanterns", "Her first stop was a floating garden where sleepy sky-owls hung paper lanterns on silver branches."),
            ("Clue Number One", "An owl pointed toward the Whispering Observatory, saying a lonely comet had drifted past at dusk."),
            ("The Brass Telescope", "At the observatory dome, Mia peered through giant lenses and spotted a tiny amber flicker hiding in fog."),
            ("Crossing the Rainbow Mist", "Using her lantern light to warm the chilly mist, Mia found glowing stepping clouds across the sky."),
            ("The Shy Little Star", "Tucked inside a fluffy silver cloud sat Pippin, a small star who had lost his sparkle from feeling forgotten."),
            ("Why Stars Shine", "Mia sat beside Pippin and shared warm stories about children who whispered wishes up to him every night."),
            ("Sharing Lantern Warmth", "Touching Mia's lantern gently, Pippin remembered the joy of lighting the dark for travellers below."),
            ("The Sky-Choir Awakens", "Nearby moons and comets hummed softly, encouraging Pippin to glow brighter and brighter."),
            ("Floating Back to Position", "Holding Mia's hand, the joyful little star floated upward to reunite with his constellation family."),
            ("A Shower of Gratitude", "Golden sparkles rained harmlessly across the floating islands like warm summer fireflies."),
            ("Sliding Down a Moonbeam", "With a cheerful wave, Mia rode a gentle silvery moonbeam straight back toward her rooftop."),
            ("Back in Her Cozy Room", "Mia hung her brass lantern by the window just as the clock struck midnight."),
            ("Looking Up Once More", "High in the velvet sky, the Little Dipper sparkled brighter than ever before—and seemed to wink."),
            ("The End — Kindness Lights the Sky!", "Thank you for reading The Mystery of the Lost Star!"),
        ],
    },
    {
        "slug": "robot-who-learned-to-smile",
        "title": "The Robot Who Learned to Smile",
        "subtitle": "Where Equations Meet Sunflowers, Paintbrushes & Friendship",
        "description": "Bolt the sky-blue robot knows ten million math formulas—but he has never understood why humans laugh or smile. Then he meets Maya in a sunlit garden workshop and discovers the magic of feeling.",
        "category": "Science Fiction",
        "age_group": "6-10",
        "page_count": 18,
        "reading_duration": "10 mins",
        "reading_minutes": 10,
        "popularity_score": 92,
        "is_trending": False,
        "is_popular": True,
        "accent_color": "#5BA8E6",
        "story_beats": [
            ("Cover: The Robot Who Learned to Smile", "Welcome to The Robot Who Learned to Smile! Meet Bolt and Maya."),
            ("Beep! Morning Diagnostics", "In a tidy workshop of gears and rulers, Bolt woke up precisely at 7:00 AM ready to count bolts."),
            ("A Curious Question", "Looking out the window at laughing neighbours, Bolt's screen displayed: ERROR — WHAT IS A SMILE?"),
            ("Enter Maya with a Sunflower", "Eight-year-old Maya burst through the greenhouse door carrying paintbrushes and a giant yellow sunflower."),
            ("Observation Mode Activated", "Bolt tried tilting his metal head and blinking his amber eyes, trying to calculate happiness."),
            ("The First Painting Lesson", "Maya handed Bolt a brush. Bolt drew a mathematically perfect circle—but forgot the messy joy!"),
            ("Splash of Orange Paint", "When a drop of orange paint accidentally landed on Bolt's nose, Maya burst into warm giggles."),
            ("A Funny Feeling Inside", "Bolt's cooling fan hummed softly. His sensors recorded something warm that wasn't electricity."),
            ("Watering the Seedlings", "Together they watered thirsty ferns and learned how patience helps little sprouts bloom."),
            ("Baking Honey Cookies", "In the kitchen, Bolt measured flour to the milligram while Maya shaped funny star-shaped cookies."),
            ("Sharing with the Neighbourhood", "When Bolt handed a warm cookie to an elderly neighbour, her bright smile lit up the porch."),
            ("Rainy Afternoon Blues", "Later, Maya accidentally tore her favourite drawing and sat quietly with tears in her eyes."),
            ("Learning Empathy", "Without any formula, Bolt gently folded a paper boat and placed a sunflower beside her."),
            ("A Hug for a Robot", "Maya hugged Bolt's sky-blue chassis. His chest panel glowed soft warm gold."),
            ("Drawing from the Heart", "Picking up the brush again, Bolt painted wildflowers full of swirls, loops, and bright colours."),
            ("The Mirror Moment", "Looking at their painted canvas together, Bolt's mouth curved upward all on its own."),
            ("New Program Installed: Friendship", "Maya cheered as Bolt smiled proudly—no software update needed!"),
            ("The End — Joy Is Shared Together!", "Thank you for reading The Robot Who Learned to Smile!"),
        ],
    },
    {
        "slug": "magical-adventures-of-tenali",
        "title": "The Magical Adventures of Tenali",
        "subtitle": "Clever Riddles, Mango Gardens & Royal Laughter in Vijayanagara",
        "description": "Step into the colourful courts of Vijayanagara where clever Tenali uses quick wit, gentle humour, and big-hearted wisdom to solve the King's trickiest puzzles and help ordinary villagers smile.",
        "category": "Indian Mythology",
        "age_group": "7-13",
        "page_count": 18,
        "reading_duration": "12 mins",
        "reading_minutes": 12,
        "popularity_score": 97,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#E59838",
        "story_beats": [
            ("Cover: The Magical Adventures of Tenali", "Welcome to The Magical Adventures of Tenali! Let the royal riddles begin."),
            ("Sunrise in Vijayanagara", "Peacocks danced beneath carved sandstone arches as the royal bells rang across the sunny courtyard."),
            ("The King's Puzzled Brow", "King Krishnadevaraya held a mysterious riddle scroll sent by a boastful visiting scholar."),
            ("Who Can Weigh an Elephant?", "The visitor challenged the court to weigh a royal elephant without using any giant scale!"),
            ("Courtiers Scratch Their Heads", "Ministers whispered and paced in circles, but nobody knew how to weigh something so enormous."),
            ("Tenali Steps Forward", "With a cheerful namaste and a twinkle in his eye, Tenali asked for just one wooden boat and some stones."),
            ("Down by the Lotus River", "At the sunny river pier, the elephant stepped carefully onto the sturdy barge as water rose up its side."),
            ("Marking the Waterline", "Tenali painted a bright marigold line right where the river touched the wooden hull."),
            ("Stones Replace the Elephant", "After leading the elephant ashore, helpers loaded smooth river stones until the boat sank to the same mark!"),
            ("Counting Bit by Bit", "By weighing the small stones one basket at a time, Tenali gave the exact answer in minutes!"),
            ("Applause Across the Pier", "The visiting scholar bowed in amazement while the King laughed with pride."),
            ("The Second Trick: Invisible Painting", "Next day, a greedy merchant claimed he had painted an invisible masterpiece too fine for foolish eyes."),
            ("Tenali Plays Along", "Everyone pretended to admire the blank frame—until Tenali praised the 'invisible gold coins' he paid with!"),
            ("Laughter Restores Honesty", "Blushing red, the merchant confessed and promised to paint real, honest artwork from then on."),
            ("Mangoes for the Village Kids", "Tenali shared sweet palace mangoes with neighbourhood children gathered under the banyan tree."),
            ("Evening Storytelling", "Under glowing brass oil lamps, Tenali reminded everyone that wisdom shines brightest with kindness."),
            ("A Royal Gold Inkwell", "The King gifted Tenali a carved lotus inkwell for keeping the kingdom joyful and fair."),
            ("The End — Wit & Kindness Win the Day!", "Thank you for reading The Magical Adventures of Tenali!"),
        ],
    },
    {
        "slug": "the-ramayana-the-journey-of-lord-rama",
        "title": "The Ramayana: The Journey of Lord Rama",
        "subtitle": "An Epic Tale of Courage, Devotion, and the Victory of Good",
        "description": "Discover the timeless story of Lord Rama, the prince of Ayodhya, whose journey teaches us the values of courage, truth, loyalty, and devotion. Follow Rama, Sita, Lakshmana, and Hanuman through their adventures, from fourteen years of forest exile to the search for Sita and the great battle against Ravana. Witness Hanuman's extraordinary bravery, the building of Ram Setu, Ravana's defeat, and the joyful return to Ayodhya. A beautifully illustrated retelling of the Ramayana for young readers, celebrating the eternal message that good always triumphs over evil.",
        "category": "Indian Mythology",
        "age_group": "7-13",
        "page_count": 17,
        "reading_duration": "10 mins",
        "reading_minutes": 10,
        "popularity_score": 200,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#E59838",
        "story_beats": [
            ("The Ramayana: The Journey of Lord Rama — Page 1", "Line 1: The Ramayana – The Journey of Lord Rama."),
            ("The Ramayana: The Journey of Lord Rama — Page 2", "Line 2: Prince Rama grew up to be kind, brave, honest, and loved by everyone."),
            ("The Ramayana: The Journey of Lord Rama — Page 3", "Line 3: Rama married Princess Sita after showing extraordinary courage and strength."),
            ("The Ramayana: The Journey of Lord Rama — Page 4", "Line 4: Rama accepted fourteen years of exile in the forest with patience and respect."),
            ("The Ramayana: The Journey of Lord Rama — Page 5", "Line 5: Sita and Lakshmana decided to accompany Rama on his journey into the forest."),
            ("The Ramayana: The Journey of Lord Rama — Page 6", "Line 6: Together, they lived peacefully among the beautiful trees, rivers, and wildlife."),
            ("The Ramayana: The Journey of Lord Rama — Page 7", "Line 7: One day, a mysterious golden deer appeared near their forest home, catching Sita's attention."),
            ("The Ramayana: The Journey of Lord Rama — Page 8", "Line 8: Ravana disguised himself as a sage and abducted Sita, while the brave bird Jatayu tried to save her."),
            ("The Ramayana: The Journey of Lord Rama — Page 9", "Line 9: Rama and Lakshmana began searching for Sita and met the monkey king Sugriva."),
            ("The Ramayana: The Journey of Lord Rama — Page 10", "Line 10: Hanuman travelled across the ocean and discovered Sita in the Ashoka Vatika garden in Lanka."),
            ("The Ramayana: The Journey of Lord Rama — Page 11", "Line 11: Hanuman gave Sita Rama's ring and promised that Rama would soon come to rescue her."),
            ("The Ramayana: The Journey of Lord Rama — Page 12", "Line 12: With the help of Nala, Nila, Hanuman, and the monkey army, Rama's followers built a bridge across the ocean to Lanka."),
            ("The Ramayana: The Journey of Lord Rama — Page 13", "Line 13: A mighty battle began between Rama's army and Ravana's forces, and Hanuman showed extraordinary courage."),
            ("The Ramayana: The Journey of Lord Rama — Page 14", "Line 14: Rama defeated Ravana, rescued Sita, and prepared to return to Ayodhya."),
            ("The Ramayana: The Journey of Lord Rama — Page 15", "Line 15: The Ramayana teaches us the importance of truth, courage, loyalty, kindness, and devotion."),
            ("The Ramayana: The Journey of Lord Rama — Page 16", "Line 16: Rama, Sita, and Lakshmana returned to Ayodhya, where Rama was crowned king."),
            ("The Ramayana: The Journey of Lord Rama — Page 17", "Line 17: Under Rama's leadership, Ayodhya became a peaceful and prosperous kingdom."),
        ],
    },
    {
        "slug": "the-little-lantern-that-never-gave-up",
        "title": "The Little Lantern That Never Gave Up",
        "subtitle": "A Tiny Light, A Big Adventure",
        "description": "Meet Lumi, a little firefly who believes that even the smallest light can make a big difference. While the other fireflies shine brightly, Lumi struggles with a tiny glow and often feels unimportant. But when a terrible storm leaves a nearby village in darkness, a little rabbit named Toby gets lost in the forest. Despite being afraid, Lumi bravely sets out to guide him home. Along the way, they help other animals in trouble and discover the true meaning of courage, kindness, and friendship. Join Lumi on a heartwarming adventure that proves you don't have to be the brightest to make a difference.",
        "category": "Moral Stories",
        "age_group": "5-9",
        "page_count": 10,
        "reading_duration": "6 mins",
        "reading_minutes": 6,
        "popularity_score": 160,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#F27D42",
        "story_beats": [
            ("The Little Lantern That Never Gave Up — Page 1", "**The Little Lantern That Never Gave Up – A Tiny Light, A Big Adventure**"),
            ("The Little Lantern That Never Gave Up — Page 2", "In a beautiful village surrounded by green hills and sparkling rivers, lived a little firefly named Lumi. Unlike the other fireflies, Lumi had a tiny glow and often felt too small to make a difference. The other fireflies teased Lumi, but Lumi never stopped trying to shine brighter."),
            ("The Little Lantern That Never Gave Up — Page 3", "One evening, a terrible storm swept across the village, bringing strong winds, heavy rain, and darkness. A little rabbit named Toby had wandered into the forest and could no longer find his way home. Frightened and alone, Toby began crying beneath a giant tree."),
            ("The Little Lantern That Never Gave Up — Page 4", "Lumi noticed Toby and bravely decided to help him find his way home. Although Lumi's light was tiny, it was bright enough to show Toby the next step. Lumi smiled and said, \"Don't be afraid. I'll help you.\""),
            ("The Little Lantern That Never Gave Up — Page 5", "Together, they travelled through the dark forest, encouraging each other along the way. On their journey, they discovered a family of hedgehogs trapped behind a fallen branch. Lumi and Toby worked together to help the hedgehogs reach a safe place."),
            ("The Little Lantern That Never Gave Up — Page 6", "Further along the path, they found a little bird whose nest had fallen during the storm. With kindness and teamwork, they helped the little bird find shelter. The animals thanked Lumi and Toby for their help."),
            ("The Little Lantern That Never Gave Up — Page 7", "Even though Lumi was tired, the tiny firefly refused to give up. Lumi knew that Toby was depending on that little light, so they continued their journey through"),
            ("The Little Lantern That Never Gave Up — Page 8", ""),
            ("The Little Lantern That Never Gave Up — Page 9", ""),
            ("The Little Lantern That Never Gave Up — Page 10", ""),
        ],
    },
    {
        "slug": "the-tide-tamer-of-rushikonda",
        "title": "The Tide-Tamer of Rushikonda",
        "subtitle": "A Coastal Adventure of Courage, Friendship and Ocean Conservation",
        "description": "Join Rohan and his younger sister Ananya on an exciting coastal adventure along the beautiful shores of Rushikonda!\nWhen the siblings discover a mysterious brass instrument called the Tide-Dial in a hidden tidal pool, they uncover secrets about ocean currents, ancient coastal landmarks and the mysteries of the sea.\nBut their adventure takes an unexpected turn when a powerful storm threatens the shoreline and the homes of precious marine creatures. With the help of their wise grandfather Tata, the siblings must use their knowledge, courage and teamwork to protect the coast.\nCan they overcome the challenge and save their beloved shoreline?\nDiscover a heartwarming adventure filled with mystery, friendship, environmental awareness and an important lesson about protecting nature.\nMoral: True strength comes from understanding nature, working together and protecting the world around us.",
        "category": "Adventure",
        "age_group": "7-13",
        "page_count": 14,
        "reading_duration": "8 mins",
        "reading_minutes": 8,
        "popularity_score": 170,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#F27D42",
        "story_beats": [
            ("The Tide-Tamer of Rushikonda — Page 1", "The Tide-Tamer of Rushikonda"),
            ("The Tide-Tamer of Rushikonda — Page 2", "Where the green hills of Rushikonda meet the sparkling Bay of Bengal, every tide tells a secret."),
            ("The Tide-Tamer of Rushikonda — Page 3", "One beautiful morning, Rohan and his younger sister Ananya explored the rocky shoreline with their grandfather, Tata. While exploring a mysterious tidal pool, Ananya spotted something shining beneath the clear water."),
            ("The Tide-Tamer of Rushikonda — Page 4", "It was an ancient brass instrument called the Tide-Dial!"),
            ("The Tide-Tamer of Rushikonda — Page 5", "The siblings soon discovered that the mysterious instrument could reveal ocean currents, hidden rock formations and safe paths through the changing tides."),
            ("The Tide-Tamer of Rushikonda — Page 6", "During their adventure, they met a little sea turtle whom they named Kora. They wanted to make sure she remained safe near the shoreline."),
            ("The Tide-Tamer of Rushikonda — Page 7", "But their peaceful discovery was interrupted by Captain Vikrant, a treasure hunter searching for ancient objects along the coast."),
            ("The Tide-Tamer of Rushikonda — Page 8", "As the days passed, dark storm clouds gathered over the Bay of Bengal. Tata warned everyone that a powerful storm surge could threaten the shoreline and the nearby turtle nesting grounds."),
            ("The Tide-Tamer of Rushikonda — Page 9", "Using the Tide-Dial and their grandfather's knowledge of the sea, Rohan and Ananya discovered a way to redirect the rushing water using a natural sandbank and a carefully reinforced barrier."),
            ("The Tide-Tamer of Rushikonda — Page 10", "With Tata's help, they gathered driftwood and sand to strengthen the protective ridge."),
            ("The Tide-Tamer of Rushikonda — Page 11", "Meanwhile, Captain Vikrant found himself in danger on the slippery rocks. Despite their disagreement, Rohan and Ananya bravely helped rescue him."),
            ("The Tide-Tamer of Rushikonda — Page 12", "As the powerful waves approached, everyone waited anxiously."),
            ("The Tide-Tamer of Rushikonda — Page 13", "The barrier held!"),
            ("The Tide-Tamer of Rushikonda — Page 14", "The rushing water was redirected, protecting the nesting grounds and the precious shoreline."),
        ],
    },
    {
        "slug": "the-secret-of-the-howrah-clockwork",
        "title": "The Secret of the Howrah Clockwork",
        "subtitle": "A Mystical Adventure Through 1920s Kolkata",
        "description": "Step into the mysterious streets of 1920s Kolkata, where an extraordinary adventure awaits!\n\nAarav, a curious young boy, and his clever friend Riya discover an ancient brass tram token hidden inside their grandfather Dadu's watchmaker workshop. But this is no ordinary token—it is a mysterious compass connected to the legendary Howrah Clockwork, an extraordinary mechanical invention hidden beneath the city.\n\nAlong with their loyal puppy Kaju, the two friends follow a trail of clues, uncover forgotten secrets, and face the dangerous collector Lord Percival Vance, who wants to control the mysterious machine for his own purposes.\n\nAs an unexpected disaster threatens Kolkata, Aarav and Riya must combine their intelligence, courage, and teamwork to save their beloved city.\n\nWill they unlock the secret of the Howrah Clockwork before it is too late?\n\nAn exciting adventure filled with mystery, friendship, history, mechanical wonders, and valuable life lessons.",
        "category": "Mystery",
        "age_group": "7-13",
        "page_count": 14,
        "reading_duration": "8 mins",
        "reading_minutes": 8,
        "popularity_score": 180,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#F27D42",
        "story_beats": [
            ("The Secret of the Howrah Clockwork — Page 1", "In the heart of 1920s Kolkata, Aarav and Riya discover a mysterious brass token in their grandfather Dadu's old watchmaker workshop."),
            ("The Secret of the Howrah Clockwork — Page 2", "The strange token has a tiny moving needle that points towards the mighty Hooghly River."),
            ("The Secret of the Howrah Clockwork — Page 3", "Curious to uncover its secret, the children begin an adventure with their loyal puppy, Kaju."),
            ("The Secret of the Howrah Clockwork — Page 4", "Their journey leads them through the busy streets of Kolkata, where they discover an ancient mystery hidden beneath the city."),
            ("The Secret of the Howrah Clockwork — Page 5", "Meanwhile, a mysterious collector named Lord Percival Vance learns about their discovery and begins following them."),
            ("The Secret of the Howrah Clockwork — Page 6", "The children find an old ledger containing clues about a legendary mechanical invention called the Howrah Clockwork."),
            ("The Secret of the Howrah Clockwork — Page 7", "Inside the ledger, they discover a hidden compartment containing an ancient Bronze Gear-Key and a mysterious blueprint."),
            ("The Secret of the Howrah Clockwork — Page 8", "Following the clues, Aarav, Riya, and Kaju travel towards the riverside in search of the second key."),
            ("The Secret of the Howrah Clockwork — Page 9", "But Lord Vance and his men are determined to stop them from discovering the truth."),
            ("The Secret of the Howrah Clockwork — Page 10", "After a dangerous chase, the children finally reach an abandoned bell tower near the Hooghly River."),
            ("The Secret of the Howrah Clockwork — Page 11", "Inside the tower, they discover a hidden compartment containing the precious Silver Sun-Key."),
            ("The Secret of the Howrah Clockwork — Page 12", "With both keys in their possession, they realise that the secret of the Howrah Clockwork is finally within their reach."),
            ("The Secret of the Howrah Clockwork — Page 13", "However, Lord Vance suddenly appears and steals the Silver Sun-Key."),
            ("The Secret of the Howrah Clockwork — Page 14", "He activates the enormous machine, but something goes terribly wrong."),
        ],
    },
    {
        "slug": "meera-and-the-paintbrush-of-kalighat",
        "title": "Meera and the Paintbrush of Kalighat",
        "subtitle": "A Magical Journey Through the Living Art of Kolkata",
        "description": "When 11-year-old Meera discovers a mysterious bamboo paintbrush in her grandfather Dadu’s heritage art studio in Kolkata, she unlocks a magical world where traditional Kalighat paintings come to life. Alongside Raja, a tiny and boastful Bengal tiger, Meera must stop Kaliya, a shadowy ink-serpent that is draining all the colours from the neighbourhood. Their adventure takes them into a living painted world filled with magical challenges, broken bridges, and hidden wonders. Can Meera master the power of her golden brush and restore colour to Kolkata? A heartwarming story about creativity, courage, patience, and turning mistakes into something beautiful.",
        "category": "Fantasy",
        "age_group": "7-13",
        "page_count": 12,
        "reading_duration": "7 mins",
        "reading_minutes": 7,
        "popularity_score": 190,
        "is_trending": True,
        "is_popular": True,
        "accent_color": "#F27D42",
        "story_beats": [
            ("Meera and the Paintbrush of Kalighat — Page 1", "In the heart of Kolkata, Meera loved visiting her grandfather Dadu’s heritage art studio, where beautiful Kalighat paintings covered the walls. One day, while exploring an old wooden chest, she discovered a mysterious bamboo paintbrush with shining golden bristles."),
            ("Meera and the Paintbrush of Kalighat — Page 2", "The moment Meera touched the brush, its golden bristles began to glow. She made one gentle stroke, and suddenly the painted figures started moving!"),
            ("Meera and the Paintbrush of Kalighat — Page 3", "A tiny Bengal tiger named Raja jumped out of a painting. He was small, proud, and very boastful. He introduced himself as the bravest tiger in all of Bengal."),
            ("Meera and the Paintbrush of Kalighat — Page 4", "But soon, something strange happened. An unfinished scroll began shaking, and a shadowy ink-serpent named Kaliya escaped from it."),
            ("Meera and the Paintbrush of Kalighat — Page 5", "Kaliya slithered through the neighbourhood, draining the colours from everything around him. Bright houses, flowers, and paintings slowly turned dull and grey."),
            ("Meera and the Paintbrush of Kalighat — Page 6", "Meera and Raja followed the trail of ink through Kolkata’s winding lanes. Meera tried to paint quickly, but her hurried brushstrokes only created tangled lines."),
            ("Meera and the Paintbrush of Kalighat — Page 7", "Dadu’s old paintings revealed a secret: to stop Kaliya, Meera had to enter the magical world inside the unfinished scroll."),
            ("Meera and the Paintbrush of Kalighat — Page 8", "With the golden brush in her hand, Meera and Raja stepped into the living painting. They discovered a beautiful world filled with colourful rivers, floating islands, and giant painted flowers."),
            ("Meera and the Paintbrush of Kalighat — Page 9", "But Kaliya had already damaged the magical bridge. A huge gap separated them from the lotus-shaped mountain where the ink-serpent was hiding."),
            ("Meera and the Paintbrush of Kalighat — Page 10", "Meera realised that rushing would not help. She took a deep breath, steadied her hand, and carefully painted a new path across the broken bridge."),
            ("Meera and the Paintbrush of Kalighat — Page 11", "At the top of the lotus peak, Kaliya transformed into a giant storm of swirling black ink. Raja bravely distracted the serpent while Meera searched for a way to stop it."),
            ("Meera and the Paintbrush of Kalighat — Page 12", "Nearby, she discovered a glowing golden pool. Dipping her brush into its light, Meera understood that even the darkest ink could become part of a beautiful painting."),
        ],
    },
]


def seed_database(db: Session) -> None:
    """Populate initial demo users, characters, and comics idempotently."""
    # 1. Users
    demo_child = db.query(User).filter(User.email == "leo.reader@kidscape.app").first()
    if not demo_child:
        demo_child = User(
            name="Leo",
            email="leo.reader@kidscape.app",
            password_hash=hash_password("kidscape123"),
            role="child",
            child_name="Leo",
            daily_goal_minutes=20,
            narration_enabled=True,
            safe_mode_only=True,
        )
        db.add(demo_child)

    demo_parent = db.query(User).filter(User.email == "parent@kidscape.app").first()
    if not demo_parent:
        demo_parent = User(
            name="Meera (Parent)",
            email="parent@kidscape.app",
            password_hash=hash_password("parent123"),
            role="parent",
            child_name="Leo",
            daily_goal_minutes=25,
            narration_enabled=True,
            safe_mode_only=True,
        )
        db.add(demo_parent)

    from app.core.config import get_settings
    settings = get_settings()

    demo_admin = db.query(User).filter(User.email == settings.ADMIN_EMAIL).first()
    if not demo_admin:
        demo_admin = User(
            name="KIDSCAPE Admin",
            email=settings.ADMIN_EMAIL,
            password_hash=hash_password(settings.ADMIN_PASSWORD),
            role="admin",
            child_name="All Readers",
            daily_goal_minutes=30,
            narration_enabled=True,
            safe_mode_only=True,
        )
        db.add(demo_admin)

    db.commit()
    db.refresh(demo_child)

    # 1b. Categories
    initial_categories = [
        ("Adventure", "adventure", "Maps, treasure hunts, and brave journeys into enchanted worlds.", "#FFE4D1"),
        ("Fantasy", "fantasy", "Magical skies, glowing lanterns, and enchanting worlds of wonder.", "#ECE6F9"),
        ("Mystery", "mystery", "Clever clues, secret riddles, and starry midnight investigations.", "#E1F1FD"),
        ("Animals", "animals", "Woodland friendships, nature guardians, and heartwarming teamwork.", "#DCF5E8"),
        ("Superheroes", "superheroes", "Everyday courage, kindness superpowers, and standing up for friends.", "#FFF0C2"),
        ("Science Fiction", "science-fiction", "Curious robots, sunny workshops, and gentle futuristic inventions.", "#D7F3FF"),
        ("Moral Stories", "moral-stories", "Meaningful fables celebrating honesty, empathy, and generosity.", "#FCE4EC"),
        ("Indian Mythology", "indian-mythology", "Vibrant heritage tales filled with clever wit, palaces, and wisdom.", "#FDE68A"),
    ]
    for cname, cslug, cdesc, ccol in initial_categories:
        if not db.query(Category).filter(Category.slug == cslug).first():
            db.add(Category(name=cname, slug=cslug, description=cdesc, color=ccol))
    db.commit()

    # 2. Characters
    for char_info in CHARACTERS_DATA:
        existing_char = (
            db.query(Character).filter(Character.slug == char_info["slug"]).first()
        )
        img_url = r2_storage.get_public_url(char_info["character_image"])
        if not existing_char:
            db.add(
                Character(
                    slug=char_info["slug"],
                    name=char_info["name"],
                    role_title=char_info["role_title"],
                    description=char_info["description"],
                    personality=char_info["personality"],
                    character_image=img_url,
                    comic_slugs=char_info["comic_slugs"],
                    badge_color=char_info["badge_color"],
                )
            )
        else:
            existing_char.character_image = img_url

    db.commit()

    # 3. Comics & Pages
    seeded_comics = {}
    for comic_info in COMICS_DATA:
        slug = comic_info["slug"]
        cover_url = r2_storage.get_public_url(f"comics/{slug}/cover.webp")
        pdf_url = r2_storage.get_public_url(f"comics/{slug}/comic.pdf")

        comic = db.query(Comic).filter(Comic.slug == slug).first()
        if not comic:
            comic = Comic(
                slug=slug,
                title=comic_info["title"],
                subtitle=comic_info["subtitle"],
                description=comic_info["description"],
                cover_url=cover_url,
                pdf_url=pdf_url,
                category=comic_info["category"],
                age_group=comic_info["age_group"],
                page_count=len(comic_info["story_beats"]),
                reading_duration=comic_info["reading_duration"],
                reading_minutes=comic_info["reading_minutes"],
                popularity_score=comic_info["popularity_score"],
                is_trending=comic_info["is_trending"],
                is_popular=comic_info["is_popular"],
                accent_color=comic_info["accent_color"],
            )
            db.add(comic)
            db.commit()
            db.refresh(comic)
        else:
            comic.cover_url = cover_url
            comic.pdf_url = pdf_url
            comic.page_count = len(comic_info["story_beats"])
            db.commit()

        seeded_comics[slug] = comic

        existing_pages = (
            db.query(ComicPage).filter(ComicPage.comic_id == comic.id).count()
        )
        if existing_pages == 0:
            for idx, (caption, narration) in enumerate(
                comic_info["story_beats"], start=1
            ):
                page_url = r2_storage.get_public_url(
                    f"comics/{slug}/pages/page-{idx:02d}.webp"
                )
                db.add(
                    ComicPage(
                        comic_id=comic.id,
                        page_number=idx,
                        image_url=page_url,
                        panel_caption=caption,
                        narration_text=narration,
                    )
                )
            db.commit()
        else:
            existing_page_rows = (
                db.query(ComicPage)
                .filter(ComicPage.comic_id == comic.id)
                .order_by(ComicPage.page_number.asc())
                .all()
            )
            changed = False
            for page_row in existing_page_rows:
                expected_url = r2_storage.get_public_url(
                    f"comics/{slug}/pages/page-{page_row.page_number:02d}.webp"
                )
                if page_row.image_url != expected_url:
                    page_row.image_url = expected_url
                    changed = True
            if changed:
                db.commit()

    # 4. Starter sample progress & favourite for demo child so Continue Reading / My Library work immediately
    has_progress = (
        db.query(ReadingProgress)
        .filter(ReadingProgress.user_id == demo_child.id)
        .count()
    )
    if has_progress == 0 and "little-explorer" in seeded_comics:
        le_comic = seeded_comics["little-explorer"]
        tenali_comic = seeded_comics["magical-adventures-of-tenali"]
        star_comic = seeded_comics["mystery-of-lost-star"]

        db.add(
            ReadingProgress(
                user_id=demo_child.id,
                comic_id=le_comic.id,
                current_page=6,
                completed=False,
                minutes_read=8,
            )
        )
        db.add(
            ReadingProgress(
                user_id=demo_child.id,
                comic_id=tenali_comic.id,
                current_page=18,
                completed=True,
                minutes_read=14,
            )
        )
        db.add(Favourite(user_id=demo_child.id, comic_id=le_comic.id))
        db.add(Favourite(user_id=demo_child.id, comic_id=star_comic.id))
        db.add(
            Bookmark(
                user_id=demo_child.id,
                comic_id=le_comic.id,
                page_number=6,
                note="The Stepping-Stone Brook riddle!",
            )
        )
        db.add(
            Achievement(
                user_id=demo_child.id,
                achievement_code="first_story",
                achievement_name="First Story",
                description="Completed your very first comic adventure!",
                badge_icon="Sparkles",
            )
        )
        db.add(
            Achievement(
                user_id=demo_child.id,
                achievement_code="bookmark_buddy",
                achievement_name="Bookmark Buddy",
                description="Saved a favourite moment with a page bookmark.",
                badge_icon="BookmarkCheck",
            )
        )
        db.commit()
