import html
import json
import re
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from enrich_data import apply_image_and_group_fixes, enrich_missing_sources

API_URL = "https://terraria.wiki.gg/api.php"
HEADERS = {"User-Agent": "TerrariaDexBuilder/1.0 (local-static-site)"}
OUT_DIR = Path(__file__).resolve().parent.parent / "data"

STATION_ALIASES = {
    "Iron Anvil": "Iron / Lead Anvil",
    "Lead Anvil": "Iron / Lead Anvil",
    "Mythril Anvil": "Mythril / Orichalcum Anvil",
    "Orichalcum Anvil": "Mythril / Orichalcum Anvil",
    "Demon Altar": "Demon / Crimson Altar",
    "Crimson Altar": "Demon / Crimson Altar",
    "Adamantite Forge": "Adamantite / Titanium Forge",
    "Titanium Forge": "Adamantite / Titanium Forge",
    "Placed Bottle only": "Placed Bottle",
}

ANY_GROUPS = {
    "Any Wood": [
        "Wood", "Boreal Wood", "Rich Mahogany", "Ebonwood", "Shadewood",
        "Pearlwood", "Palm Wood", "Ash Wood", "Spooky Wood", "Dynasty Wood"
    ],
    "Any Iron Bar": ["Iron Bar", "Lead Bar"],
    "Any Copper Bar": ["Copper Bar", "Tin Bar"],
    "Any Silver Bar": ["Silver Bar", "Tungsten Bar"],
    "Any Gold Bar": ["Gold Bar", "Platinum Bar"],
    "Any Evil Bar": ["Demonite Bar", "Crimtane Bar"],
    "Any Cobalt Bar": ["Cobalt Bar", "Palladium Bar"],
    "Any Mythril Bar": ["Mythril Bar", "Orichalcum Bar"],
    "Any Adamantite Bar": ["Adamantite Bar", "Titanium Bar"],
    "Any Torch": [
        "Torch", "Blue Torch", "Red Torch", "Green Torch", "Purple Torch",
        "White Torch", "Yellow Torch", "Demon Torch", "Cursed Torch", "Ichor Torch",
        "Ice Torch", "Orange Torch", "Bone Torch", "Ultrabright Torch", "Coral Torch",
        "Corrupt Torch", "Crimson Torch", "Hallowed Torch", "Jungle Torch",
        "Desert Torch", "Mushroom Torch", "Aether Torch"
    ],
    "Any Fruit": [
        "Apple", "Apricot", "Banana", "Blackcurrant", "Blood Orange", "Cherry",
        "Coconut", "Dragon Fruit", "Elderberry", "Grapefruit", "Lemon", "Mango",
        "Peach", "Pineapple", "Plum", "Pomegranate", "Rambutan", "Spicy Pepper",
        "Star Fruit"
    ],
    "Any Pressure Plate": [
        "Red Pressure Plate", "Green Pressure Plate", "Gray Pressure Plate",
        "Brown Pressure Plate", "Blue Pressure Plate", "Yellow Pressure Plate",
        "Lihzahrd Pressure Plate", "Weighted Pressure Plate (Cyan)",
        "Weighted Pressure Plate (Orange)", "Weighted Pressure Plate (Pink)",
        "Weighted Pressure Plate (Purple)"
    ],
    "Any Sand": ["Sand Block", "Ebonsand Block", "Crimsand Block", "Pearlsand Block"],
    "Any Bird": ["Bird", "Blue Jay", "Cardinal", "Gold Bird"],
    "Any Bug": ["Grubby", "Sluggy", "Buggy"],
    "Any Butterfly": [
        "Monarch Butterfly", "Sulphur Butterfly", "Zebra Swallowtail Butterfly",
        "Ulysses Butterfly", "Julia Butterfly", "Red Admiral Butterfly",
        "Purple Emperor Butterfly", "Tree Nymph Butterfly", "Gold Butterfly"
    ],
    "Any Firefly": ["Firefly", "Lightning Bug"],
    "Any Dragonfly": [
        "Black Dragonfly", "Blue Dragonfly", "Green Dragonfly", "Orange Dragonfly",
        "Red Dragonfly", "Yellow Dragonfly", "Gold Dragonfly"
    ],
    "Any Snail": ["Snail", "Glowing Snail", "Magma Snail"],
    "Any Duck": ["Duck", "Mallard Duck"],
    "Any Scorpion": ["Scorpion", "Black Scorpion"],
    "Any Squirrel": ["Squirrel", "Red Squirrel", "Gold Squirrel"],
    "Any Balloon": ["Shiny Red Balloon", "Balloon Pufferfish"],
    "Any Pylon": [
        "Forest Pylon", "Snow Pylon", "Desert Pylon", "Cavern Pylon",
        "Ocean Pylon", "Jungle Pylon", "Hallow Pylon", "Mushroom Pylon", "Universal Pylon"
    ],
    "Any Shell": ["Seashell", "Starfish", "Lightning Whelk Shell", "Tulip Shell", "Junonia Shell"],
    "Any Snow": ["Snow Block", "Ice Block"],
    "Any Silt": ["Silt Block", "Slush Block", "Desert Fossil"],
}

# 34 Bosses & Major Event Bosses in progression order
BOSS_GUIDE = [
    # Pre-Hardmode (8)
    {
        "name": "King Slime", "tier": "Pre-HM", "order": 1, "hm": 0,
        "biome": "Surface / Outer Thirds / Slime Rain", "time": "Anytime", "prereq": "None",
        "summonItems": ["Slime Crown"],
        "shortSpawn": "Use Slime Crown, or kill 150 slimes during Slime Rain",
        "methods": [
            "Use a Slime Crown anywhere on the Surface.",
            "Slay 150 slimes (75 if already defeated) during a Slime Rain event.",
            "Rarely spawns naturally in the outer sixths of the map on daytime grass."
        ],
    },
    {
        "name": "Eye of Cthulhu", "tier": "Pre-HM", "order": 2, "hm": 0,
        "biome": "Surface / Space", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "None (200+ HP, 10+ DEF, 3+ NPCs for natural spawn)",
        "summonItems": ["Suspicious Looking Eye"],
        "shortSpawn": "Use Suspicious Looking Eye at night, or 1/3 natural night chance (200+ HP)",
        "methods": [
            "Use a Suspicious Looking Eye at night (7:30 PM – 4:30 AM).",
            "Spawns naturally (1/3 chance per night) once a player has ≥200 Max HP, >10 Defense, and ≥3 town NPCs until defeated."
        ],
    },
    {
        "name": "Eater of Worlds", "tier": "Pre-HM", "order": 3, "hm": 0,
        "biome": "The Corruption / Underground Corruption", "time": "Anytime", "prereq": "Corruption world (or artificial Corruption)",
        "summonItems": ["Worm Food"],
        "shortSpawn": "Break 3 Shadow Orbs in Corruption or use Worm Food there",
        "methods": [
            "Smash 3 Shadow Orbs in the Corruption Chasms using a hammer or explosives.",
            "Use Worm Food while inside The Corruption or Underground Corruption."
        ],
    },
    {
        "name": "Brain of Cthulhu", "tier": "Pre-HM", "order": 4, "hm": 0,
        "biome": "The Crimson / Underground Crimson", "time": "Anytime", "prereq": "Crimson world (or artificial Crimson)",
        "summonItems": ["Bloody Spine"],
        "shortSpawn": "Break 3 Crimson Hearts in Crimson or use Bloody Spine there",
        "methods": [
            "Smash 3 Crimson Hearts in the Crimson Caverns using a hammer or explosives.",
            "Use a Bloody Spine while inside The Crimson or Underground Crimson."
        ],
    },
    {
        "name": "Queen Bee", "tier": "Pre-HM", "order": 5, "hm": 0,
        "biome": "Underground Jungle (Bee Hive)", "time": "Anytime", "prereq": "None",
        "summonItems": ["Abeemination"],
        "shortSpawn": "Break a Larva inside an Underground Jungle Bee Hive, or use Abeemination",
        "methods": [
            "Destroy the Queen Bee Larva found inside Bee Hives in the Underground Jungle (watch for stray projectiles!).",
            "Use an Abeemination anywhere in the Jungle or Underground Jungle."
        ],
    },
    {
        "name": "Skeletron", "tier": "Pre-HM", "order": 6, "hm": 0,
        "biome": "Dungeon Entrance", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Must defeat before entering Dungeon safely",
        "summonItems": ["Clothier Voodoo Doll"],
        "shortSpawn": "Talk to Old Man at Dungeon entrance at night ('Curse')",
        "methods": [
            "Talk to the Old Man outside the Dungeon at night and select 'Curse'.",
            "Re-summon later by equipping Clothier Voodoo Doll and killing the Clothier at night."
        ],
    },
    {
        "name": "Deerclops", "tier": "Pre-HM", "order": 7, "hm": 0,
        "biome": "Snow Biome", "time": "Midnight natural spawn / Anytime via summon", "prereq": "200+ HP or 9+ DEF for natural spawn",
        "summonItems": ["Deer Thing"],
        "shortSpawn": "Use Deer Thing in Snow biome, or Blizzard at Midnight",
        "methods": [
            "Use a Deer Thing anytime in the Snow biome.",
            "Spawns naturally at Midnight (12:00 AM) during a Blizzard in the Snow biome if a player has 200+ Max HP or 9+ Defense."
        ],
    },
    {
        "name": "Wall of Flesh", "tier": "Pre-HM", "order": 8, "hm": 0,
        "biome": "The Underworld", "time": "Anytime", "prereq": "Guide NPC must be alive",
        "summonItems": ["Guide Voodoo Doll"],
        "shortSpawn": "Drop Guide Voodoo Doll (or Guide) into Underworld lava",
        "methods": [
            "Drop a Guide Voodoo Doll into lava in The Underworld while the Guide is alive (dropped by Voodoo Demons).",
            "Alternatively, drop the Guide NPC directly into Underworld lava. Defeating it permanently unlocks Hardmode."
        ],
    },
    # Hardmode (10)
    {
        "name": "Queen Slime", "tier": "Hardmode", "order": 9, "hm": 1,
        "biome": "The Hallow", "time": "Anytime", "prereq": "Hardmode",
        "summonItems": ["Gelatin Crystal"],
        "shortSpawn": "Use Gelatin Crystal (mined from Underground Hallow crystals) in Hallow",
        "methods": [
            "Mine a Gelatin Crystal (glowing color-shifting crystal) growing on Pearlstone/Pink Ice in the Underground Hallow.",
            "Use the Gelatin Crystal anywhere inside The Hallow."
        ],
    },
    {
        "name": "The Twins", "tier": "Hardmode", "order": 10, "hm": 1,
        "aliases": ["Retinazer", "Spazmatism"], "npcLookup": "Retinazer",
        "biome": "Surface / Space", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Hardmode (Smash an Altar for natural spawn)",
        "summonItems": ["Mechanical Eye"],
        "shortSpawn": "Use Mechanical Eye at night, or 10% natural chance after smashing Altar",
        "methods": [
            "Use a Mechanical Eye at night (7:30 PM – 4:30 AM).",
            "10% chance to spawn naturally at dusk ('This is going to be a terrible night...') after smashing a Demon/Crimson Altar until defeated."
        ],
    },
    {
        "name": "The Destroyer", "tier": "Hardmode", "order": 11, "hm": 1,
        "biome": "Surface / Space", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Hardmode (Smash an Altar for natural spawn)",
        "summonItems": ["Mechanical Worm"],
        "shortSpawn": "Use Mechanical Worm at night, or 10% natural chance after smashing Altar",
        "methods": [
            "Use a Mechanical Worm at night (7:30 PM – 4:30 AM).",
            "10% chance to spawn naturally at dusk ('You feel vibrations from deep below...') after smashing a Demon/Crimson Altar until defeated."
        ],
    },
    {
        "name": "Skeletron Prime", "tier": "Hardmode", "order": 12, "hm": 1,
        "biome": "Surface / Space", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Hardmode (Smash an Altar for natural spawn)",
        "summonItems": ["Mechanical Skull"],
        "shortSpawn": "Use Mechanical Skull at night, or 10% natural chance after smashing Altar",
        "methods": [
            "Use a Mechanical Skull at night (7:30 PM – 4:30 AM).",
            "10% chance to spawn naturally at dusk ('The air is getting colder around you...') after smashing a Demon/Crimson Altar until defeated."
        ],
    },
    {
        "name": "Plantera", "tier": "Hardmode", "order": 13, "hm": 1,
        "biome": "Underground Jungle", "time": "Anytime", "prereq": "All 3 Mechanical Bosses defeated",
        "summonItems": [],
        "shortSpawn": "Break a glowing pink Plantera's Bulb in Underground Jungle (post-3 Mech bosses)",
        "methods": [
            "Defeat The Twins, The Destroyer, and Skeletron Prime first ('The jungle grows restless...').",
            "Find and break a glowing pink Plantera's Bulb growing in the Underground Jungle (check the map for pink 2×2 squares)."
        ],
    },
    {
        "name": "Golem", "tier": "Hardmode", "order": 14, "hm": 1,
        "biome": "Jungle Temple", "time": "Anytime", "prereq": "Plantera defeated (drops Temple Key)",
        "summonItems": ["Lihzahrd Power Cell", "Temple Key"],
        "shortSpawn": "Unlock Jungle Temple with Temple Key, use Lihzahrd Power Cell at Altar",
        "methods": [
            "Unlock the Jungle Temple door in the Underground Jungle using the Temple Key dropped by Plantera.",
            "Right-click the Lihzahrd Altar in the final chamber while holding a Lihzahrd Power Cell (found in Temple chests and dropped by Lihzahrds/Flying Snakes)."
        ],
    },
    {
        "name": "Duke Fishron", "tier": "Hardmode", "order": 15, "hm": 1,
        "biome": "Ocean", "time": "Anytime", "prereq": "Hardmode",
        "summonItems": ["Truffle Worm"],
        "shortSpawn": "Fish in the Ocean using a Truffle Worm as bait",
        "methods": [
            "Catch a Truffle Worm with a Bug Net in an Underground Glowing Mushroom biome (act fast — it burrows away!).",
            "Fish in either Ocean biome at the map edges with the Truffle Worm as your only/first bait."
        ],
    },
    {
        "name": "Empress of Light", "tier": "Hardmode", "order": 16, "hm": 1,
        "biome": "The Hallow", "time": "Night for Lacewing spawn (7:30 PM – 12:00 AM)", "prereq": "Plantera defeated",
        "summonItems": ["Prismatic Lacewing"],
        "shortSpawn": "Kill a Prismatic Lacewing in Surface Hallow (spawns 7:30 PM – 12 AM, post-Plantera)",
        "methods": [
            "After Plantera is defeated, wait on the Surface Hallow between 7:30 PM and Midnight for a glowing Prismatic Lacewing to spawn.",
            "Kill the Prismatic Lacewing directly, or catch it with a Bug Net and release + kill it anywhere anytime (warning: enraged instant-kill attacks during daytime!)."
        ],
    },
    {
        "name": "Lunatic Cultist", "tier": "Hardmode", "order": 17, "hm": 1,
        "biome": "Dungeon Entrance", "time": "Anytime", "prereq": "Golem & Skeletron defeated",
        "summonItems": [],
        "shortSpawn": "Kill the 4 Cultists at the Dungeon entrance (post-Golem)",
        "methods": [
            "After defeating Golem, visit the Dungeon entrance where 4 Cultists (2 Archers, 2 Devotees) worship the Mysterious Tablet.",
            "Kill all 4 Cultists to summon the Lunatic Cultist; defeating him triggers the Lunar Events (4 Celestial Pillars)."
        ],
    },
    {
        "name": "Moon Lord", "tier": "Hardmode", "order": 18, "hm": 1,
        "biome": "Surface / World-wide", "time": "Anytime", "prereq": "Lunar Events (or Golem defeated for Celestial Sigil)",
        "summonItems": ["Celestial Sigil"],
        "shortSpawn": "Destroy all 4 Celestial Pillars (wait 60s), or use Celestial Sigil",
        "methods": [
            "Destroy all 4 Celestial Pillars (Solar, Vortex, Nebula, Stardust) spawned by the Lunatic Cultist; Moon Lord spawns 60 seconds later.",
            "Or craft and use a Celestial Sigil (12 Solar/Vortex/Nebula/Stardust Fragments @ Ancient Manipulator) to summon after a 12-second delay."
        ],
    },
    # Event & Mini-Bosses (16)
    {
        "name": "Dark Mage", "tier": "Event", "order": 19, "hm": 0,
        "biome": "Old One's Army", "time": "Anytime (open arena)", "prereq": "Eater of Worlds / Brain of Cthulhu defeated",
        "summonItems": ["Eternia Crystal", "Eternia Crystal Stand"],
        "shortSpawn": "Old One's Army Tier 1 (Wave 5) & Tier 3 (Waves 4–6)",
        "methods": [
            "Place an Eternia Crystal on an Eternia Crystal Stand (bought from Tavernkeep) in a flat open area.",
            "Appears on Wave 5 in Tier 1 (Pre-Hardmode) and Waves 4–6 in Tier 3 (post-Golem)."
        ],
    },
    {
        "name": "Ogre", "tier": "Event", "order": 20, "hm": 1,
        "biome": "Old One's Army", "time": "Anytime (open arena)", "prereq": "1+ Mechanical Boss defeated",
        "summonItems": ["Eternia Crystal", "Eternia Crystal Stand"],
        "shortSpawn": "Old One's Army Tier 2 (Wave 7) & Tier 3 (Waves 5–6)",
        "methods": [
            "Start Old One's Army Tier 2 (after 1 Mechanical Boss) or Tier 3 (after Golem) with an Eternia Crystal.",
            "Spawns on Wave 7 in Tier 2 and Waves 5–6 in Tier 3."
        ],
    },
    {
        "name": "Betsy", "tier": "Event", "order": 21, "hm": 1,
        "biome": "Old One's Army", "time": "Anytime (open arena)", "prereq": "Golem defeated",
        "summonItems": ["Eternia Crystal", "Eternia Crystal Stand"],
        "shortSpawn": "Old One's Army Tier 3 final boss (Wave 7, post-Golem)",
        "methods": [
            "After defeating Golem, activate an Eternia Crystal on an Eternia Crystal Stand to start Tier 3.",
            "Survive through Wave 7 — Betsy spawns as the final boss of Tier 3."
        ],
    },
    {
        "name": "Dreadnautilus", "tier": "Event", "order": 22, "hm": 1,
        "biome": "Blood Moon (Fishing)", "time": "Night during Blood Moon", "prereq": "Hardmode",
        "summonItems": ["Bloody Tear"],
        "shortSpawn": "Fish during a Hardmode Blood Moon (10% catch chance; 20% with Chum Caster)",
        "methods": [
            "Wait for a Hardmode Blood Moon or use a Bloody Tear at night.",
            "Fish in any water body — Dreadnautilus has a 10% chance (20% with Chum Caster) to be fished up."
        ],
    },
    {
        "name": "Flying Dutchman", "tier": "Event", "order": 23, "hm": 1,
        "biome": "Pirate Invasion", "time": "Anytime", "prereq": "Hardmode",
        "summonItems": ["Pirate Map"],
        "shortSpawn": "Spawns during Pirate Invasion (post-50% progress) via Pirate Map",
        "methods": [
            "Use a Pirate Map (dropped by enemies near the Ocean in Hardmode) or wait for a random Pirate Invasion.",
            "Appears once the Pirate Invasion progress bar exceeds 50% in open surface space."
        ],
    },
    {
        "name": "Mothron", "tier": "Event", "order": 24, "hm": 1,
        "biome": "Solar Eclipse", "time": "Daytime during Solar Eclipse", "prereq": "All 3 Mechanical Bosses defeated",
        "summonItems": ["Solar Tablet"],
        "shortSpawn": "Spawns during Solar Eclipse after all 3 Mechanical Bosses are defeated",
        "methods": [
            "Defeat all 3 Mechanical Bosses first.",
            "Start a Solar Eclipse using a Solar Tablet (found/crafted from Jungle Temple drops) or wait for a natural Eclipse at dawn."
        ],
    },
    {
        "name": "Mourning Wood", "tier": "Event", "order": 25, "hm": 1,
        "biome": "Pumpkin Moon", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Plantera defeated",
        "summonItems": ["Pumpkin Moon Medallion"],
        "shortSpawn": "Use Pumpkin Moon Medallion at night (Waves 4–15+)",
        "methods": [
            "Use a Pumpkin Moon Medallion at night (crafted with Pumpkins, Ectoplasm, and Hallowed Bars).",
            "Spawns starting on Wave 4 of the Pumpkin Moon."
        ],
    },
    {
        "name": "Pumpking", "tier": "Event", "order": 26, "hm": 1,
        "biome": "Pumpkin Moon", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Plantera defeated",
        "summonItems": ["Pumpkin Moon Medallion"],
        "shortSpawn": "Use Pumpkin Moon Medallion at night (Waves 7–15+)",
        "methods": [
            "Use a Pumpkin Moon Medallion at night to start the Pumpkin Moon.",
            "Spawns starting on Wave 7 (reaching Wave 15 guarantees multiple Pumpkings and maximum drop rates)."
        ],
    },
    {
        "name": "Everscream", "tier": "Event", "order": 27, "hm": 1,
        "biome": "Frost Moon", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Plantera defeated",
        "summonItems": ["Naughty Present"],
        "shortSpawn": "Use Naughty Present at night (Waves 4–20)",
        "methods": [
            "Use a Naughty Present at night (crafted with Silk, Ectoplasm, and Souls of Fright).",
            "Spawns starting on Wave 4 of the Frost Moon."
        ],
    },
    {
        "name": "Santa-NK1", "tier": "Event", "order": 28, "hm": 1,
        "biome": "Frost Moon", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Plantera defeated",
        "summonItems": ["Naughty Present"],
        "shortSpawn": "Use Naughty Present at night (Waves 7–20)",
        "methods": [
            "Use a Naughty Present at night to start the Frost Moon.",
            "Spawns starting on Wave 7 of the Frost Moon."
        ],
    },
    {
        "name": "Ice Queen", "tier": "Event", "order": 29, "hm": 1,
        "biome": "Frost Moon", "time": "Night (7:30 PM – 4:30 AM)", "prereq": "Plantera defeated",
        "summonItems": ["Naughty Present"],
        "shortSpawn": "Use Naughty Present at night (Waves 11–20)",
        "methods": [
            "Use a Naughty Present at night to start the Frost Moon.",
            "Spawns starting on Wave 11 (higher waves yield higher drop chances)."
        ],
    },
    {
        "name": "Martian Saucer", "tier": "Event", "order": 30, "hm": 1,
        "biome": "Martian Madness", "time": "Anytime", "prereq": "Golem defeated",
        "summonItems": [],
        "shortSpawn": "Let a Martian Probe (outer Space/Surface, post-Golem) scan you and escape",
        "methods": [
            "After Golem is defeated, go to the outer thirds of the map (Surface or Space) until a Martian Probe spawns.",
            "Let its green beam turn red and allow the Probe to fly offscreen without destroying it to trigger Martian Madness."
        ],
    },
    {
        "name": "Solar Pillar", "tier": "Lunar", "order": 31, "hm": 1,
        "biome": "Lunar Events", "time": "Anytime", "prereq": "Lunatic Cultist defeated",
        "summonItems": [],
        "shortSpawn": "Spawns automatically after defeating Lunatic Cultist; kill 100–150 Pillar enemies to drop shield",
        "methods": [
            "Automatically spawns in the world when the Lunatic Cultist is defeated.",
            "Defeat 100 Solar enemies (150 in Expert/Master) inside its zone to break its shield, then destroy the Pillar."
        ],
    },
    {
        "name": "Vortex Pillar", "tier": "Lunar", "order": 32, "hm": 1,
        "biome": "Lunar Events", "time": "Anytime", "prereq": "Lunatic Cultist defeated",
        "summonItems": [],
        "shortSpawn": "Spawns automatically after defeating Lunatic Cultist; kill 100–150 Pillar enemies to drop shield",
        "methods": [
            "Automatically spawns in the world when the Lunatic Cultist is defeated.",
            "Defeat 100 Vortex enemies (150 in Expert/Master) inside its zone to break its shield, then destroy the Pillar."
        ],
    },
    {
        "name": "Nebula Pillar", "tier": "Lunar", "order": 33, "hm": 1,
        "biome": "Lunar Events", "time": "Anytime", "prereq": "Lunatic Cultist defeated",
        "summonItems": [],
        "shortSpawn": "Spawns automatically after defeating Lunatic Cultist; kill 100–150 Pillar enemies to drop shield",
        "methods": [
            "Automatically spawns in the world when the Lunatic Cultist is defeated.",
            "Defeat 100 Nebula enemies (150 in Expert/Master) inside its zone to break its shield, then destroy the Pillar."
        ],
    },
    {
        "name": "Stardust Pillar", "tier": "Lunar", "order": 34, "hm": 1,
        "biome": "Lunar Events", "time": "Anytime", "prereq": "Lunatic Cultist defeated",
        "summonItems": [],
        "shortSpawn": "Spawns automatically after defeating Lunatic Cultist; kill 100–150 Pillar enemies to drop shield",
        "methods": [
            "Automatically spawns in the world when the Lunatic Cultist is defeated.",
            "Defeat 100 Stardust enemies (150 in Expert/Master) inside its zone to break its shield, then destroy the Pillar."
        ],
    },
]

RE_BR = re.compile(r"<br\s*/?>", re.IGNORECASE)
RE_FILE = re.compile(r"\[\[File:[^\]]*\]\]", re.IGNORECASE)
RE_CAT = re.compile(r"\[\[Category:[^\]]*\]\]", re.IGNORECASE)
RE_WIKILINK_PIPE = re.compile(r"\[\[([^|\]]+)\|([^\]]+)\]\]")
RE_WIKILINK = re.compile(r"\[\[([^\]]+)\]\]")
RE_TAGS = re.compile(r"<[^>]+>")
RE_WS = re.compile(r"\s+")
RE_SORT_VAL = re.compile(r'data-sort-value="(-?\d+)"')
RE_INT = re.compile(r"-?\d+")
RE_FLOAT = re.compile(r"-?\d+(?:\.\d+)?")
RE_FLAVOR_QUOTE = re.compile(r"""^['‘"“].*['’"”]$""")
RE_PLATFORM_NOTE = re.compile(r"\((?:Desktop|Console|Old-gen|Mobile|3DS)[^)]*version[s]?\)", re.IGNORECASE)
RE_SUP = re.compile(r"<sup[^>]*>.*?</sup>", re.S | re.I)
RE_EICO = re.compile(r'<span class="eico[^>]*>.*?</span>', re.S | re.I)
RE_IMG_TAG = re.compile(r"<img[^>]*>", re.I)


def api_get(params: dict) -> dict:
    url = f"{API_URL}?{urllib.parse.urlencode(params)}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            if attempt == 3:
                raise RuntimeError(f"Failed API request {params}: {exc}") from exc
            time.sleep(0.8 * (attempt + 1))
    return {}


def cargo_query_all(table: str, fields: str, where: str = "") -> list[dict]:
    rows = []
    offset = 0
    limit = 500
    while True:
        params = {
            "action": "cargoquery",
            "format": "json",
            "tables": table,
            "fields": fields,
            "limit": str(limit),
            "offset": str(offset),
        }
        if where:
            params["where"] = where
        data = api_get(params)
        batch = [entry["title"] for entry in data.get("cargoquery", [])]
        rows.extend(batch)
        print(f"  [{table}] fetched {len(rows)} rows (batch={len(batch)})")
        if len(batch) < limit:
            break
        offset += limit
        time.sleep(0.15)
    return rows


def clean_text(raw: str, sep: str = " · ") -> str:
    if not raw:
        return ""
    s = html.unescape(str(raw))
    s = RE_CAT.sub("", s)
    s = RE_FILE.sub("", s)
    s = RE_BR.sub(sep, s)
    s = s.replace("\n", sep)
    s = RE_WIKILINK_PIPE.sub(r"\2", s)
    s = RE_WIKILINK.sub(r"\1", s)
    s = RE_TAGS.sub("", s)
    s = RE_WS.sub(" ", s).strip()
    s = re.sub(r"(?:\s*·\s*)+", " · ", s).strip(" ·")
    return s


def parse_int(raw: str, default: int | None = None) -> int | None:
    txt = clean_text(raw, " ")
    if not txt:
        return default
    m = RE_INT.search(txt)
    if not m:
        return default
    try:
        return int(m.group(0))
    except ValueError:
        return default


def parse_num(raw: str) -> float | int | None:
    txt = clean_text(raw, " ")
    if not txt:
        return None
    m = RE_FLOAT.search(txt)
    if not m:
        return None
    try:
        val = float(m.group(0))
        return int(val) if val.is_integer() else round(val, 2)
    except ValueError:
        return None


def extract_first_gametext(raw_html: str) -> str:
    marker = '<span class="gameText">'
    idx = raw_html.find(marker)
    if idx == -1:
        return raw_html
    pos = idx + len(marker)
    depth = 1
    while pos < len(raw_html) and depth > 0:
        next_open = raw_html.find("<span", pos)
        next_close = raw_html.find("</span>", pos)
        if next_close == -1:
            return raw_html[idx + len(marker):]
        if next_open != -1 and next_open < next_close:
            depth += 1
            pos = next_open + 5
        else:
            depth -= 1
            if depth == 0:
                return raw_html[idx + len(marker):next_close]
            pos = next_close + 7
    return raw_html[idx + len(marker):]


def clean_tooltip(raw_html: str) -> list[str]:
    if not raw_html:
        return []
    block = extract_first_gametext(str(raw_html))
    block = RE_BR.sub("\n", block)
    lines = []
    skip_exact = {"can be placed", "equipable", "material", "consumable"}

    for raw_line in block.splitlines():
        s = html.unescape(raw_line)
        s = RE_CAT.sub("", s)
        s = RE_FILE.sub("", s)
        s = RE_WIKILINK_PIPE.sub(r"\2", s)
        s = RE_WIKILINK.sub(r"\1", s)
        s = RE_TAGS.sub("", s)
        s = RE_PLATFORM_NOTE.sub("", s)
        s = RE_WS.sub(" ", s).strip()
        if not s:
            continue
        if RE_FLAVOR_QUOTE.match(s):
            continue
        if s.lower() in skip_exact:
            continue
        if lines and (lines[-1].endswith(",") or (s[0].isascii() and s[0].islower())):
            lines[-1] = f"{lines[-1]} {s}"
        else:
            lines.append(s)

    return lines


def format_coins(copper: int) -> str:
    if copper <= 0:
        return ""
    p, rem = divmod(copper, 1_000_000)
    g, rem = divmod(rem, 10_000)
    s, c = divmod(rem, 100)
    parts = []
    if p:
        parts.append(f"{p}p")
    if g:
        parts.append(f"{g}g")
    if s:
        parts.append(f"{s}s")
    if c:
        parts.append(f"{c}c")
    return " ".join(parts)


def classify_item(row: dict, dmg: int | None, dtype: str,
                  pick: str, axe: str, hammer: str, fishing: str,
                  hheal: int | None, mheal: int | None, bait: str) -> str:
    types = {t.strip().lower() for t in (row.get("type") or "").split("^") if t.strip()}
    listcats = {c.strip().lower() for c in (row.get("listcat") or "").split("^") if c.strip()}

    if "vanity" in types and "armor" not in types:
        return "vanity"
    if "dye" in types:
        return "vanity"
    if "armor" in types:
        return "armor"
    if types & {"accessory", "shield", "boots", "wings"}:
        return "accessories"
    if types & {"ammunition", "bait"} or bait:
        return "ammo"
    if types & {"potion", "food"} or hheal or mheal:
        return "potions"
    if "crafting station" in types:
        return "stations"
    if types & {"pet summon", "mount summon", "boss summon", "event summon", "light pet"} or "summoning items" in listcats:
        return "summons"
    if "tool" in types or any([pick, axe, hammer, fishing]):
        return "tools"
    if "weapon" in types or (dmg and dmg > 0 and dtype):
        return "weapons"
    if "crafting material" in types:
        return "materials"
    if types & {"block", "brick", "wall", "furniture", "light source", "mechanism", "storage", "platform"}:
        return "blocks"
    if "vanity" in types:
        return "vanity"
    return "misc"


def clean_drop_rate(raw: str) -> str:
    if not raw:
        return ""
    if "m-normal" in raw and "m-expert-master" in raw:
        m_norm = re.search(r'<span class="m-normal[^"]*">(.*?)</span>(?=<span class="m-expert)', raw, re.S)
        m_exp = re.search(r'<span class="m-expert-master[^"]*">(.*?)</span>\s*</span>\s*$', raw, re.S)
        if not m_exp:
            m_exp = re.search(r'<span class="m-expert-master[^"]*">(.*)', raw, re.S)
        norm_txt = clean_text(m_norm.group(1), " ") if m_norm else ""
        exp_txt = clean_text(m_exp.group(1), " ") if m_exp else ""
        if norm_txt and exp_txt:
            return f"{norm_txt} / {exp_txt} Exp"
    return clean_text(raw, " · ")


def extract_note(name_html: str) -> str:
    if not name_html:
        return ""
    notes = re.findall(r'<div class="note-text[^"]*">(.*?)</div>|<span class="note-text[^"]*">(.*?)</span>', name_html, re.S)
    out = []
    for a, b in notes:
        t = clean_text(a or b, " ").strip("()")
        if t:
            out.append(t)
    return "; ".join(out)


def clean_html_cell(raw_html: str) -> str:
    s = html.unescape(raw_html or "")
    s = RE_SUP.sub("", s)
    s = RE_EICO.sub("", s)
    s = RE_IMG_TAG.sub("", s)
    s = RE_FILE.sub("", s)
    s = RE_BR.sub(" · ", s)
    s = RE_TAGS.sub(" ", s)
    s = RE_PLATFORM_NOTE.sub("", s)
    s = re.sub(r";\s*see\s+[^)]+", "", s, flags=re.I)
    s = RE_WS.sub(" ", s).strip(" ·")
    return re.sub(r"(?:\s*·\s*)+", " · ", s).strip(" ·")


def parse_armor_set_bonuses(cell_html: str) -> list[str]:
    s = html.unescape(cell_html or "")
    s = RE_SUP.sub("", s)
    s = RE_EICO.sub("", s)
    s = RE_IMG_TAG.sub("", s)
    s = RE_FILE.sub("", s)

    bonuses = []
    # Check nested variant lists (e.g., <li><b>Hallowed Hood:</b> ... <ul><li><b>Set Bonus:</b> ...</li></ul></li>)
    top_lis = re.findall(r"<li>(.*?)(?=<li>|</ul>)", s, re.S)
    # Better: handle nested <ul> explicitly before flat matching
    nested_pattern = re.compile(r"<li>\s*<b>([^<:]+):</b>[^<]*<ul>(.*?)</ul>\s*</li>", re.S)
    consumed_spans = []
    for m in nested_pattern.finditer(s):
        variant = clean_html_cell(m.group(1))
        inner_lis = re.findall(r"<li>(.*?)</li>", m.group(2), re.S)
        for ili in inner_lis:
            txt = clean_html_cell(ili)
            if "Set Bonus:" in txt:
                val = txt.split("Set Bonus:", 1)[1].strip()
                if val:
                    bonuses.append(f"{variant}: {val}")
        consumed_spans.append(m.span())

    # Remove nested blocks so remaining top-level <li> Set Bonus entries are clean
    rem = s
    for start, end in reversed(consumed_spans):
        rem = rem[:start] + rem[end:]

    for li in re.findall(r"<li>(.*?)</li>", rem, re.S):
        txt = clean_html_cell(li)
        if "Set Bonus:" in txt:
            val = txt.split("Set Bonus:", 1)[1].strip()
            if val and val not in bonuses:
                bonuses.append(val)

    return bonuses


def scrape_armor_sets() -> dict[str, dict]:
    print("Fetching Armor set bonuses from terraria.wiki.gg...")
    data = api_get({"action": "parse", "format": "json", "page": "Armor", "prop": "text"})
    html_txt = data.get("parse", {}).get("text", {}).get("*", "")
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", html_txt, re.S)
    armor_sets: dict[str, dict] = {}

    for row in rows:
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        if len(cells) != 8:
            continue
        set_name = clean_html_cell(cells[1])
        if not set_name or not ("armor" in set_name.lower() or "set" in set_name.lower()):
            continue

        total_def = clean_html_cell(cells[5])
        # Clean inline "(2+1)" breakdown noise if needed, keep variant totals like "Summon: 27 · Magic: 31..."
        total_def = re.sub(r"\s*\(\d+\+\d+\)", "", total_def).strip()
        bonuses = parse_armor_set_bonuses(cells[6])

        armor_sets[set_name] = {
            "def": total_def,
            "bonus": bonuses,
            "pieces": [],
        }

    print(f"  Parsed {len(armor_sets)} armor sets")
    return armor_sets


def norm_armor_stem(name: str) -> str:
    s = name.lower()
    s = re.sub(r"\s+(?:armor|set)$", "", s)
    s = s.replace("'s", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def parse_npc_stat(raw: str) -> str:
    if not raw:
        return ""
    s = str(raw)
    s = RE_CAT.sub("", s)
    # Take primary value before <br if multi-attack
    if "<br" in s.lower():
        s = re.split(r"<br\s*/?>", s, maxsplit=1, flags=re.I)[0]

    # Try Normal / Expert / Master extraction
    m_all = re.search(r'<span class="m-all">(.*?)</span>', s, re.S)
    if m_all:
        val = clean_text(m_all.group(1), " ")
        m_num = RE_INT.search(val)
        return f"{int(m_num.group(0)):,}" if m_num else val

    m_norm = re.search(r'<span class="m-normal[^"]*">(.*?)</span>', s, re.S)
    m_exp = re.search(r'<span class="m-expert(?!-)[^"]*">(.*?)</span>', s, re.S)
    m_mast = re.search(r'<span class="m-master[^"]*">(.*?)</span>', s, re.S)
    if m_norm and (m_exp or m_mast):
        parts = []
        for grp in (m_norm, m_exp, m_mast):
            if grp:
                t = clean_text(grp.group(1), " ")
                m_num = RE_INT.search(t)
                parts.append(f"{int(m_num.group(0)):,}" if m_num else t)
        if parts and all(p == parts[0] for p in parts):
            return parts[0]
        return " / ".join(parts)

    txt = clean_text(s, " ")
    # Strip trailing parenthetical like (contact)
    txt = re.sub(r"\s*\([^)]*\)\s*$", "", txt).strip()
    m_num = RE_INT.fullmatch(txt)
    if m_num:
        return f"{int(txt):,}"
    return txt


def build_bosses(raw_npcs: list[dict], items_by_name: dict[str, dict]) -> list[dict]:
    npc_by_name: dict[str, dict] = {}
    for row in raw_npcs:
        n = clean_text(row.get("nameraw") or row.get("name") or "", " ")
        if not n:
            continue
        # Prefer rows tagged as boss
        is_boss = "boss" in (row.get("type") or "").lower()
        if n not in npc_by_name or (is_boss and "boss" not in (npc_by_name[n].get("type") or "").lower()):
            npc_by_name[n] = row

    bosses = []
    for entry in BOSS_GUIDE:
        lookup = entry.get("npcLookup") or entry["name"]
        npc = npc_by_name.get(lookup, {})

        img_raw = npc.get("image") or ""
        m_img = re.search(r"\[\[File:([^|\]]+)", img_raw, re.I)
        img = m_img.group(1).strip().replace(" ", "_") if m_img else f"{entry['name'].replace(' ', '_')}.png"

        hp = parse_npc_stat(npc.get("life") or "")
        dmg = parse_npc_stat(npc.get("damage") or "")
        defn = parse_npc_stat(npc.get("defense") or "")

        bag_name = f"Treasure Bag ({entry['name']})"
        bag = bag_name if bag_name in items_by_name else ""

        b_obj = {
            "name": entry["name"],
            "tier": entry["tier"],
            "order": entry["order"],
            "hm": entry["hm"],
            "img": img,
            "hp": hp,
            "dmg": dmg,
            "def": defn,
            "biome": entry["biome"],
            "time": entry["time"],
            "prereq": entry["prereq"],
            "summonItems": entry["summonItems"],
            "shortSpawn": entry["shortSpawn"],
            "methods": entry["methods"],
        }
        if entry.get("aliases"):
            b_obj["aliases"] = entry["aliases"]
        if bag:
            b_obj["bag"] = bag
        bosses.append(b_obj)

    # Resolve any File: redirects on boss sprites (e.g., Animated Betsy.gif -> Betsy.gif)
    file_titles = [f"File:{b['img'].replace('_', ' ')}" for b in bosses if b.get("img")]
    if file_titles:
        q = api_get({
            "action": "query",
            "format": "json",
            "titles": "|".join(file_titles),
            "redirects": "1",
        })
        redir_map = {}
        for r in q.get("query", {}).get("redirects", []):
            from_t = r["from"].replace("File:", "", 1).replace(" ", "_")
            to_t = r["to"].replace("File:", "", 1).replace(" ", "_")
            redir_map[from_t] = to_t
        for b in bosses:
            if b["img"] in redir_map:
                b["img"] = redir_map[b["img"]]

    return bosses


def main() -> None:
    print("Fetching Cargo tables from terraria.wiki.gg...")
    raw_items = cargo_query_all(
        "Items",
        "itemid,name,imagefile,type,listcat,tag,damage,damagetype,defense,knockback,usetime,autoswing,velocity,critical,rare,buy,pick,axe,hammer,fishing,bait,hheal,mheal,mana,hardmode,unobtainable,bodyslot,toolspeed,bonus,buffs,debuffs,tooltip",
    )
    raw_recipes = cargo_query_all(
        "Recipes",
        "result,resultid,amount,station,args,version",
        where='legacy="0"',
    )
    raw_drops = cargo_query_all(
        "Drops",
        "nameraw,name,item,quantity,rate,isfromnpc,normal,expert,master",
    )
    raw_weapon_src = cargo_query_all(
        "Weapon_source",
        "weapon,source",
        where='lang="en"',
    )
    raw_npcs = cargo_query_all(
        "NPCs",
        "name,nameraw,image,environment,type,life,damage,defense",
    )
    armor_sets = scrape_armor_sets()

    # 1. Build NPC environment lookup
    npc_env: dict[str, str] = {}
    for row in raw_npcs:
        key = clean_text(row.get("nameraw") or row.get("name") or "", " ")
        env_raw = row.get("environment") or ""
        if key and env_raw:
            parts = [clean_text(p, " ") for p in env_raw.split("^")]
            parts = [p for p in parts if p]
            if parts and key not in npc_env:
                npc_env[key] = ", ".join(dict.fromkeys(parts))

    # 2. Clean & deduplicate Items
    items_by_name: dict[str, dict] = {}
    slot_map = {"helmet": "Head", "shirt": "Body", "pants": "Legs"}

    for row in raw_items:
        if (row.get("unobtainable") or "").strip() == "1":
            continue
        id_raw = (row.get("itemid") or "").strip()
        if not id_raw.isdigit():
            continue
        itemid = int(id_raw)
        name = clean_text(row.get("name") or "", " ")
        if not name:
            continue

        if name in items_by_name and items_by_name[name]["id"] <= itemid:
            continue

        dmg = parse_int(row.get("damage") or "")
        dtype = clean_text(row.get("damagetype") or "", " ")
        defense = parse_int(row.get("defense") or "")
        crit = parse_int(row.get("critical") or "")
        mana = parse_int(row.get("mana") or "")
        spd = parse_int(row.get("usetime") or "")
        kb = parse_num(row.get("knockback") or "")
        vel = parse_num(row.get("velocity") or "")
        tspd = parse_int(row.get("toolspeed") or "")
        rng = parse_int(row.get("bonus") or "")
        auto = (row.get("autoswing") or "").strip() == "1"
        pick = clean_text(row.get("pick") or "", " ")
        axe = clean_text(row.get("axe") or "", " ")
        hammer = clean_text(row.get("hammer") or "", " ")
        fishing = clean_text(row.get("fishing") or "", " ")
        bait = clean_text(row.get("bait") or "", " ")
        hheal = parse_int(row.get("hheal") or "")
        mheal = parse_int(row.get("mheal") or "")
        rare = parse_int(row.get("rare") or "", 0)
        bodyslot = (row.get("bodyslot") or "").strip().lower()
        tags = [t.strip() for t in (row.get("tag") or "").split("^") if t.strip()]
        tags_lower = {t.lower() for t in tags}

        buff_list = [clean_text(b, " ") for b in (row.get("buffs") or "").split("^") if clean_text(b, " ")]
        debuff_list = [clean_text(d, " ") for d in (row.get("debuffs") or "").split("^") if clean_text(d, " ")]

        cat = classify_item(row, dmg, dtype, pick, axe, hammer, fishing, hheal, mheal, bait)

        # Relevant-only expanded stats
        st: dict = {}
        if cat == "weapons":
            if dmg and dmg > 0:
                st["dmg"] = dmg
            if dtype:
                st["cls"] = dtype
            if crit is not None and crit >= 0:
                st["crit"] = crit
            if spd and spd > 0:
                st["spd"] = spd
            if kb is not None:
                st["kb"] = kb
            if auto:
                st["auto"] = 1
            if mana and mana > 0:
                st["mana"] = mana
            if vel and vel > 0:
                st["vel"] = vel
            if debuff_list:
                st["debuffs"] = debuff_list
            if buff_list:
                st["buffs"] = buff_list
        elif cat == "armor":
            if defense is not None and defense >= 0:
                st["def"] = defense
            if bodyslot in slot_map:
                st["slot"] = slot_map[bodyslot]
        elif cat == "accessories":
            if defense and defense > 0:
                st["def"] = defense
            if buff_list:
                st["buffs"] = buff_list
        elif cat == "tools":
            if pick:
                st["pick"] = pick
            if axe:
                st["axe"] = axe
            if hammer:
                st["hammer"] = hammer
            if fishing:
                st["fish"] = fishing
            if tspd and tspd > 0:
                st["tspd"] = tspd
            if rng and rng != 0:
                st["rng"] = rng
            if not tspd and spd and spd > 0:
                st["spd"] = spd
            if auto:
                st["auto"] = 1
            if not any(k in st for k in ("pick", "axe", "hammer", "fish")):
                if dmg and dmg > 0:
                    st["dmg"] = dmg
                if dtype:
                    st["cls"] = dtype
        elif cat == "potions":
            if hheal and hheal > 0:
                st["hp"] = hheal
            if mheal and mheal > 0:
                st["mp"] = mheal
            if buff_list:
                st["buffs"] = buff_list
        elif cat == "ammo":
            if dmg and dmg > 0:
                st["dmg"] = dmg
            if kb is not None and kb > 0:
                st["kb"] = kb
            if vel and vel > 0:
                st["vel"] = vel
            if bait:
                st["bait"] = bait

        # Functional tooltip -> fx
        fx = clean_tooltip(row.get("tooltip") or "")

        imgfile = (row.get("imagefile") or "").strip()
        if imgfile.lower().startswith("file:"):
            imgfile = imgfile[5:]
        img = imgfile.replace(" ", "_")

        vendors = []
        for t in tags:
            if t.lower().startswith("vendor:"):
                v = t.split(":", 1)[1].strip()
                if v and v not in vendors:
                    vendors.append(v)
        copper = 0
        buy_html = row.get("buy") or ""
        m_sort = RE_SORT_VAL.search(buy_html)
        if m_sort:
            try:
                copper = max(0, int(m_sort.group(1)))
            except ValueError:
                copper = 0
        cost_str = format_coins(copper)
        buy_obj = None
        if vendors or cost_str:
            buy_obj = {}
            if cost_str:
                buy_obj["cost"] = cost_str
                buy_obj["copper"] = copper
            if vendors:
                buy_obj["npcs"] = vendors

        item_obj = {
            "id": itemid,
            "name": name,
            "img": img,
            "cat": cat,
            "r": rare if rare is not None else 0,
        }
        if (row.get("hardmode") or "").strip() == "1" or "hardmode" in tags_lower:
            item_obj["hm"] = 1
        if st:
            item_obj["st"] = st
        if fx:
            item_obj["fx"] = fx
        if buy_obj:
            item_obj["buy"] = buy_obj

        item_obj["_tags"] = tags_lower
        item_obj["_listcats"] = {c.strip().lower() for c in (row.get("listcat") or "").split("^") if c.strip()}
        items_by_name[name] = item_obj

    # Link armor items to armorSets via longest normalized prefix match
    sorted_sets = sorted(
        [(set_name, norm_armor_stem(set_name)) for set_name in armor_sets.keys()],
        key=lambda pair: len(pair[1]),
        reverse=True,
    )
    slot_rank = {"Head": 0, "Body": 1, "Legs": 2}
    for item in items_by_name.values():
        if item["cat"] != "armor":
            continue
        item_norm = item["name"].lower().replace("'s", "")
        item_norm = re.sub(r"\s+", " ", item_norm).strip()
        for set_name, stem in sorted_sets:
            if not stem:
                continue
            if item_norm == stem or item_norm.startswith(stem + " "):
                item["set"] = set_name
                armor_sets[set_name]["pieces"].append(item["name"])
                break

    for set_name, sdata in armor_sets.items():
        sdata["pieces"].sort(
            key=lambda n: (
                slot_rank.get((items_by_name[n].get("st") or {}).get("slot", ""), 9),
                n,
            )
        )

    items_by_id = {obj["id"]: obj for obj in items_by_name.values()}
    items_by_lower = {name.lower(): obj for name, obj in items_by_name.items()}

    def find_item(name_str: str = "", id_str: str = "") -> dict | None:
        if id_str and id_str.strip().isdigit():
            found = items_by_id.get(int(id_str.strip()))
            if found:
                return found
        cname = clean_text(name_str, " ")
        if not cname:
            return None
        return items_by_name.get(cname) or items_by_lower.get(cname.lower())

    # 3. Attach Recipes
    seen_recipes: dict[int, set] = {}
    total_recipes = 0
    for row in raw_recipes:
        target = find_item(row.get("result") or "", row.get("resultid") or "")
        if not target:
            continue
        station_raw = clean_text(row.get("station") or "", " ") or "By Hand"
        station = STATION_ALIASES.get(station_raw, station_raw)
        amount = parse_int(row.get("amount") or "", 1) or 1

        ings = []
        for entry in (row.get("args") or "").split("^"):
            entry = entry.strip()
            if not entry:
                continue
            if "¦" in entry:
                ing_name, qty_raw = entry.split("¦", 1)
                ing_qty = parse_int(qty_raw, 1) or 1
            else:
                ing_name, ing_qty = entry, 1
            ing_name = clean_text(ing_name, " ")
            if ing_name:
                ings.append([ing_name, ing_qty])
        if not ings:
            continue

        sig = (station, amount, tuple((n, q) for n, q in ings))
        bucket = seen_recipes.setdefault(target["id"], set())
        if sig in bucket:
            continue
        bucket.add(sig)

        rec_obj = {"st": station, "amt": amount, "ings": ings}
        if station == "Shimmer":
            rec_obj["sh"] = 1
        target.setdefault("rec", []).append(rec_obj)
        total_recipes += 1

    # 4. Attach Drops & Loot
    seen_drops: dict[int, set] = {}
    total_drops = 0
    for row in raw_drops:
        target = find_item(row.get("item") or "")
        if not target:
            continue
        src = clean_text(row.get("nameraw") or row.get("name") or "", " ")
        if not src:
            continue
        rate = clean_drop_rate(row.get("rate") or "")
        qty = clean_text(row.get("quantity") or "", " ") or "1"
        note = extract_note(row.get("name") or "")
        is_npc = (row.get("isfromnpc") or "").strip() == "1"
        env = npc_env.get(src, "") if is_npc else ""

        sig = (is_npc, src, rate, qty, note)
        bucket = seen_drops.setdefault(target["id"], set())
        if sig in bucket:
            continue
        bucket.add(sig)

        entry = {"src": src, "rate": rate, "qty": qty}
        if env:
            entry["env"] = env
        if note:
            entry["note"] = note

        if is_npc:
            target.setdefault("drops", []).append(entry)
        else:
            target.setdefault("loot", []).append(entry)
        total_drops += 1

    # 5. Attach Weapon_source (skip Crafted: if rec exists, and skip Purchased from if buy exists)
    for row in raw_weapon_src:
        target = find_item(row.get("weapon") or "")
        if not target:
            continue
        raw_src = (row.get("source") or "").strip()
        if not raw_src:
            continue
        if raw_src.lower().startswith("crafted:") and target.get("rec"):
            continue
        cleaned = clean_text(raw_src, " · ")
        if not cleaned or cleaned.lower().startswith("crafted:"):
            continue
        if cleaned.lower().startswith("purchased from") and target.get("buy"):
            continue
        srcs = target.setdefault("src", [])
        if cleaned not in srcs:
            srcs.append(cleaned)

    # 6. Synthesize concise fallback sources where empty
    fallback_rules = [
        ("quest rewards", "Angler Quest Reward"),
        ("fished", "Fishing"),
        ("treasure bag loot", "Boss Treasure Bag (Expert+)"),
        ("bag loot", "Grab Bag / Crate Loot"),
        ("enemy banner", "Enemy Drop (every 50th kill)"),
        ("plunder", "World / Chest Loot"),
        ("loot", "World / Chest Loot"),
        ("drop", "Enemy Drop"),
        ("vendor", "Purchased from NPC"),
    ]
    for item in items_by_name.values():
        tags_lower = item.pop("_tags", set())
        listcats = item.pop("_listcats", set())
        has_any_source = any(k in item for k in ("rec", "buy", "drops", "loot", "src"))
        if not has_any_source:
            combined = tags_lower | listcats
            found_src = []
            for key, label in fallback_rules:
                if key in combined and label not in found_src:
                    found_src.append(label)
            if found_src:
                item["src"] = found_src[:2]

    # Fill remaining source-less items (music boxes, quest fish, critters, tombstones, etc.)
    enrich_missing_sources(list(items_by_name.values()))

    # 7. Build Bosses catalog
    bosses_list = build_bosses(raw_npcs, items_by_name)

    items_list = sorted(items_by_name.values(), key=lambda x: x["name"].lower())

    payload = {
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "stats": {
            "items": len(items_list),
            "recipes": total_recipes,
            "drops": total_drops,
            "bosses": len(bosses_list),
            "armorSets": len(armor_sets),
        },
        "anyGroups": ANY_GROUPS,
        "armorSets": armor_sets,
        "bosses": bosses_list,
        "items": items_list,
    }
    apply_image_and_group_fixes(payload)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    json_str = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    (OUT_DIR / "terraria-data.json").write_text(json_str, encoding="utf-8")
    (OUT_DIR / "terraria-data.js").write_text(f"window.TERRARIA_DATA={json_str};", encoding="utf-8")

    print(
        f"Done! Items={len(items_list)}, Recipes={total_recipes}, Drops={total_drops}, "
        f"Bosses={len(bosses_list)}, ArmorSets={len(armor_sets)}"
    )
    print(f"JSON size: {len(json_str) / (1024 * 1024):.2f} MB")


if __name__ == "__main__":
    main()
