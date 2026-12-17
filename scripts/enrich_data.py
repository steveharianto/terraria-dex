import json
import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

QUEST_FISH = {
    "Amanita Fungifin", "Angelfish", "Batfish", "Bloody Manowar", "Bonefish",
    "Bumblebee Tuna", "Bunnyfish", "Cap'n Tunabeard", "Catfish", "Cloudfish",
    "Clownfish", "Cursedfish", "Demonic Hellfish", "Derpfish", "Dirtfish",
    "Dynamite Fish", "Eater of Plankton", "Fallen Starfish", "Fishotron",
    "Fishron", "Guide Voodoo Fish", "Harpyfish", "Hungerfish", "Ichorfish",
    "Infected Scabbardfish", "Jewelfish", "Mirage Fish", "Mudfish",
    "Mutant Flinxfin", "Pengfish", "Pixiefish", "Scarab Fish", "Scorpio Fish",
    "Slimefish", "Spiderfish", "The Fish of Cthulhu", "Tropical Barracuda",
    "Tundra Trout", "Unicorn Fish", "Wyverntail", "Zombie Fish",
}

BIOME_KEYS = {
    "Corruption Key", "Crimson Key", "Desert Key",
    "Frozen Key", "Hallowed Key", "Jungle Key",
}

NEBULA_BOOSTERS = {"Damage Booster", "Life Booster", "Mana Booster"}

TEAM_PLATFORMS = {
    "Blue Team Platform", "Green Team Platform", "Pink Team Platform",
    "Red Team Platform", "White Team Platform", "Yellow Team Platform",
}

UNDERWORLD_CRITTERS = {"Hell Butterfly", "Lavafly", "Magma Snail"}

FAIRIES = {"Blue Fairy", "Green Fairy", "Pink Fairy"}

GEM_CRITTERS = {
    f"{gem} {kind}"
    for gem in ("Amber", "Amethyst", "Diamond", "Emerald", "Ruby", "Sapphire", "Topaz")
    for kind in ("Bunny", "Squirrel")
}

WILD_CRITTERS = {
    "Bird", "Blue Jay", "Buggy", "Bunny", "Cardinal", "Duck", "Firefly",
    "Frog", "Glowing Snail", "Gold Bird", "Gold Bunny", "Gold Frog",
    "Gold Goldfish", "Gold Grasshopper", "Gold Ladybug", "Gold Mouse",
    "Gold Seahorse", "Gold Squirrel", "Gold Water Strider", "Goldfish",
    "Grasshopper", "Gray Cockatiel", "Grebe", "Grubby", "Jungle Turtle",
    "Ladybug", "Lightning Bug", "Maggot", "Mallard Duck", "Mouse", "Owl",
    "Penguin", "Pufferfish", "Pupfish", "Rat", "Red Squirrel", "Scarlet Macaw", "Blue Macaw",
    "Scorpion", "Black Scorpion", "Seagull", "Seahorse", "Sluggy", "Snail",
    "Squirrel", "Stinkbug", "Toucan", "Turtle", "Water Strider",
    "Yellow Cockatiel",
}

GOLDEN_GRAVES = {
    "Golden Cross Grave Marker", "Golden Grave Marker", "Golden Gravestone",
    "Golden Headstone", "Golden Tombstone",
}

STANDARD_GRAVES = {
    "Cross Grave Marker", "Grave Marker", "Gravestone",
    "Headstone", "Obelisk", "Tombstone",
}

EXACT_SOURCES = {
    "Truffle Worm": ["Caught with a Bug Net in an Underground Glowing Mushroom biome (Hardmode)."],
    "Prismatic Lacewing": ["Caught with a Bug Net (or slain) on Surface Hallow between 7:30 PM – 12:00 AM (post-Plantera)."],
    "Fallen Star": ["Falls naturally from the sky across the Surface at night (collect before 4:30 AM)."],
    "Blue Jellyfish": ["Caught by fishing in Pre-Hardmode Underground / Cavern water."],
    "Green Jellyfish": ["Caught by fishing in Hardmode Underground / Cavern water."],
    "Pink Jellyfish": ["Caught by fishing in the Ocean."],
    "Faeling": ["Throw a Fallen Star into Shimmer (or catch near Shimmer with a Bug Net)."],
    "Blue Dungeon Work Bench": ["Found naturally placed inside the Dungeon (mine with a pickaxe)."],
    "Green Dungeon Work Bench": ["Found naturally placed inside the Dungeon (mine with a pickaxe)."],
    "Pink Dungeon Work Bench": ["Found naturally placed inside the Dungeon (mine with a pickaxe)."],
    "Obsidian Work Bench": ["Found naturally placed in Ruined Houses in The Underworld (mine with a pickaxe)."],
    "Golden Work Bench": ["Dropped by Pirate Invasion enemies and Flying Dutchman."],
    "Golden Sink": ["Dropped by Pirate Invasion enemies and Flying Dutchman."],
    "Bone Block": ["Placed using a Bone Wand (consumes Bone), then mined with a pickaxe."],
    "Detonator": ["Found naturally in Underground / Cavern explosives traps (mine to collect)."],
    "Garden Gnome": ["Lure a Gnome (found around Living Trees) into direct daytime sunlight to petrify it."],
    "Slice of Cake": ["Given for free by the Party Girl when talking to her during a Party."],
    "Nature's Gift": ["Harvested by cutting a rare glowing blue flower on Underground Jungle grass."],
    "Fin Wings": ["Angler fishing quest reward (Hardmode, after 10+ completed quests)."],
    "Honey Absorbant Sponge": ["Angler fishing quest reward."],
    "Lava Absorbant Sponge": ["Fished up from Lava (or found in Obsidian / Hellstone Crates)."],
    "Pirate Map": ["1% Hardmode drop from any enemy killed in the Ocean biome."],
    "Mechanical Cart": ["Crafted in Expert/Master Mode from Mechanical Wheel, Wagon, and Battery Pieces (Mechanical Boss Treasure Bags)."],
    "Stardrop": ["Give a Joja Cola (fished up as trash) to the Dryad using the Purify option."],
    "Carrot": ["Starting pet item (Terraria Collector's Edition / bonus character item)."],
    "Cooked Marshmallow": ["Hold a Marshmallow on a Stick near a placed Campfire until cooked."],
    "Candy Apple": ["Instant +20 HP pickup dropped by enemies during Halloween."],
    "Soul Cake": ["Instant +100 MP pickup dropped by enemies during Halloween."],
    "Sugar Plum": ["Instant +100 MP pickup dropped by enemies during Christmas."],
    "Star": ["Instant +100 MP pickup dropped by enemies when below max mana."],
    "Mana Cloak Star": ["Instant +50 MP star spawned when taking damage with the Mana Cloak equipped."],
    "Closed Void Bag": ["Right-click Void Bag in inventory to toggle to this closed form."],
    "Shellphone (Home)": ["Right-click Shellphone in inventory to switch destination mode."],
    "Shellphone (Ocean)": ["Right-click Shellphone in inventory to switch destination mode."],
    "Shellphone (Spawn)": ["Right-click Shellphone in inventory to switch destination mode."],
    "Shellphone (Underworld)": ["Right-click Shellphone in inventory to switch destination mode."],
    "Uncumbering Stone": ["Right-click Encumbering Stone in inventory to toggle to this unlocked form."],
    "Guide to Peaceful Coexistence (Inactive)": ["Right-click Guide to Peaceful Coexistence in inventory to toggle active/inactive."],
    "Guide to Old World Parkour (Inactive)": ["Right-click Guide to Old World Parkour in inventory to toggle active/inactive."],
    "Capricorn Hooves": ["Right-click Capricorn Tail in inventory to transform into hooves."],
    "Chaos Cylinder (Full)": ["Right-click Chaos Cylinder in inventory to cycle ammo usage mode."],
    "Chaos Cylinder (Random)": ["Right-click Chaos Cylinder in inventory to cycle ammo usage mode."],
    "Chaos Cylinder (Simple)": ["Right-click Chaos Cylinder in inventory to cycle ammo usage mode."],
    "Heroicis' Hat": ["Developer vanity set from Hardmode Boss Treasure Bags (Expert/Master Mode)."],
    "Heroicis' Coat": ["Developer vanity set from Hardmode Boss Treasure Bags (Expert/Master Mode)."],
    "Heroicis' Pants": ["Developer vanity set from Hardmode Boss Treasure Bags (Expert/Master Mode)."],
    "Heroicis' Wings (Inactive)": ["Developer vanity set from Hardmode Boss Treasure Bags (Expert/Master Mode)."],
}


def enrich_missing_sources(items: list[dict]) -> int:
    filled = 0
    for item in items:
        if any(k in item for k in ("rec", "buy", "drops", "loot", "src")):
            continue
        name = item["name"]

        if name.startswith("Otherworldly Music Box ("):
            item["src"] = [
                "Equip an empty Music Box (Wizard, 10g) while this Otherworldly track plays (enable Otherworldly music via Party Girl)."
            ]
        elif name.startswith("Music Box ("):
            item["src"] = [
                "Equip an empty Music Box (bought from Wizard for 10g) as an accessory while this track plays to record it."
            ]
        elif name in QUEST_FISH:
            item["src"] = [
                "Caught by fishing in the biome requested by the Angler's active daily quest."
            ]
        elif name in BIOME_KEYS:
            item["src"] = [
                "0.04% (1/2500) Hardmode drop from any enemy killed in the matching biome (unlocks Biome Chest in Dungeon post-Plantera)."
            ]
        elif name in NEBULA_BOOSTERS:
            item["src"] = [
                "Temporary pickup dropped on enemy hit while wearing the full Nebula armor set."
            ]
        elif name in TEAM_PLATFORMS:
            item["src"] = [
                "Purchased from the Traveling Merchant for 1s (Multiplayer)."
            ]
        elif name in EXACT_SOURCES:
            item["src"] = list(EXACT_SOURCES[name])
        elif name in UNDERWORLD_CRITTERS:
            item["src"] = [
                "Caught in The Underworld with a Lavaproof Bug Net or Golden Bug Net."
            ]
        elif name in FAIRIES:
            item["src"] = [
                "Caught with a Bug Net underground or near Fallen Logs on the Surface at night."
            ]
        elif name in GEM_CRITTERS:
            item["src"] = [
                "Caught with a Bug Net in the Cavern layer near town NPCs."
            ]
        elif (
            name in WILD_CRITTERS
            or "Butterfly" in name
            or "Dragonfly" in name
        ):
            item["src"] = ["Caught in the wild using a Bug Net."]
        elif name in GOLDEN_GRAVES:
            item["src"] = [
                "Automatically dropped when a player dies while carrying 10+ Gold."
            ]
        elif name in STANDARD_GRAVES:
            item["src"] = ["Automatically dropped when a player dies."]
        else:
            item["src"] = ["Special / world item (check Wiki ↗ for exact acquisition details)."]

        filled += 1
    return filled


IMAGE_OVERRIDES = {
    "Bee Hive": "Bee_Hive_(item).png",
    "Fish": "Fish_(item).png",
    "Helium Moss": "Helium_Moss.gif",
    "Helium Moss Brick": "Helium_Moss_Brick.gif",
    "Helium Moss Brick Wall": "Helium_Moss_Brick_Wall.gif",
    "Helium Moss Fishing Bobber": "Helium_Moss_Fishing_Bobber.gif",
    "Rainbow Brick": "Rainbow_Brick.gif",
    "Rainbow Brick Wall": "Rainbow_Brick_Wall.gif",
    "Darkness": "Darkness_(item).png",
    "Graveyard": "Graveyard_(item).png",
    "Jack 'O Lantern Mask": "Jack_O'_Lantern_Mask.png",
    "r/Terraria": "R_Terraria.png",
    "r/Terraria 2023": "R_Terraria_2023.png",
    "Stone Accent Slab": "Stone_Slab.png",
    "The Dirtiest Block": "Dirt_Block.png",
    "Trusty Cattiva": "Cattiva.png",
    "Trusty Chillet": "Chillet.png",
    "Trusty Chillet Ignis": "Chillet_Ignis.png",
    "Trusty Digtoise": "Digtoise.png",
    "Trusty Foxparks": "Foxparks.png",
}

BOSS_IMAGE_OVERRIDES = {
    "Skeletron": "Skeletron_Head.png",
}

EXTRA_ANY_GROUPS = {
    "Any Blizzard Balloon": ["Blizzard in a Balloon", "White Horseshoe Balloon"],
    "Any Sandstorm Balloon": ["Sandstorm in a Balloon", "Yellow Horseshoe Balloon"],
    "Any Cloud Balloon": ["Cloud in a Balloon", "Blue Horseshoe Balloon"],
    "Any Sand Block": ["Sand Block", "Ebonsand Block", "Crimsand Block", "Pearlsand Block"],
    "Any Stone Block": ["Stone Block", "Ebonstone Block", "Crimstone Block", "Pearlstone Block"],
    "Any Jungle Bug": ["Grubby", "Sluggy", "Buggy"],
    "Any Cockatiel": ["Gray Cockatiel", "Yellow Cockatiel"],
    "Any Macaw": ["Blue Macaw", "Scarlet Macaw"],
    "Any Turtle": ["Turtle", "Jungle Turtle"],
    "Any Gem Critter": [
        "Amber Bunny", "Amethyst Bunny", "Diamond Bunny", "Emerald Bunny",
        "Ruby Bunny", "Sapphire Bunny", "Topaz Bunny",
        "Amber Squirrel", "Amethyst Squirrel", "Diamond Squirrel", "Emerald Squirrel",
        "Ruby Squirrel", "Sapphire Squirrel", "Topaz Squirrel",
    ],
    "Any Magic Mirror": ["Magic Mirror", "Ice Mirror"],
    "Any Seashell or Starfish": ["Seashell", "Starfish", "Lightning Whelk Shell", "Tulip Shell", "Junonia Shell"],
    "Any Guide to Critter Companionship": [
        "Guide to Critter Companionship",
        "Guide to Critter Companionship (Inactive)",
    ],
    "Any Guide to Environmental Preservation": [
        "Guide to Environmental Preservation",
        "Guide to Environmental Preservation (Inactive)",
    ],
    "Recorded Music Boxes": [
        "Music Box (Overworld Day)", "Music Box (Night)", "Music Box (Boss 1)",
        "Music Box (Jungle)", "Music Box (Plantera)",
    ],
}

WEAPON_CLASS_OVERRIDES = {
    "Coin Gun": "Ranged",
}

NPC_NAME_NORMALIZE = {
    "Travelling Merchant": "Traveling Merchant",
}

NPCS = [
    # Pre-Hardmode Town NPCs (18)
    {
        "name": "Guide", "order": 1, "tier": "Pre-Hardmode", "hm": 0, "img": "Guide.png",
        "role": "Crafting recipe checker & early-game advisor",
        "shortUnlock": "Spawns automatically when creating a new world",
        "unlock": ["Spawns automatically with every new world.", "Respawns during the day if a vacant house is available (also sacrificed via Guide Voodoo Doll to summon Wall of Flesh)."],
        "services": ["Shows all recipes using any Material item placed in his Crafting slot", "Gives progression hints"],
        "prefs": {"biome": {"love": [], "like": ["Forest"], "dislike": ["Ocean"], "hate": []}, "npc": {"love": [], "like": ["Clothier", "Zoologist"], "dislike": ["Steampunker"], "hate": ["Painter"]}},
        "bestSetup": "Forest with Zoologist + Golfer (or Clothier early on)",
    },
    {
        "name": "Merchant", "order": 2, "tier": "Pre-Hardmode", "hm": 0, "img": "Merchant.png",
        "role": "Basic supplies, Piggy Bank, Bug Net & Anvil vendor",
        "shortUnlock": "Carry > 50 Silver coins in inventory with a vacant house",
        "unlock": ["Have more than 50 Silver coins in your inventory (coins in chests/Piggy Bank do not count).", "Have a vacant valid house."],
        "services": ["Sells Piggy Bank, Bug Net, Iron Anvil, Torches, Rope, and early potions"],
        "prefs": {"biome": {"love": [], "like": ["Forest"], "dislike": ["Desert"], "hate": []}, "npc": {"love": [], "like": ["Golfer", "Nurse"], "dislike": ["Tax Collector"], "hate": ["Angler"]}},
        "bestSetup": "Forest with Nurse or Golfer (Forest Pylon)",
    },
    {
        "name": "Nurse", "order": 3, "tier": "Pre-Hardmode", "hm": 0, "img": "Nurse.png",
        "role": "Instant full healing & debuff removal",
        "shortUnlock": "Reach > 100 max HP (use a Life Crystal) with Merchant present",
        "unlock": ["Increase maximum health above 100 HP using a Life Crystal.", "Have the Merchant present and a vacant valid house."],
        "services": ["Instantly restores full HP and clears most debuffs for coins (scales with progression)"],
        "prefs": {"biome": {"love": [], "like": ["Hallow"], "dislike": ["Snow"], "hate": []}, "npc": {"love": ["Arms Dealer"], "like": ["Wizard"], "dislike": ["Dryad", "Party Girl"], "hate": ["Zoologist"]}},
        "bestSetup": "Hallow with Arms Dealer (or Desert with Arms Dealer for Desert Pylon)",
    },
    {
        "name": "Demolitionist", "order": 4, "tier": "Pre-Hardmode", "hm": 0, "img": "Demolitionist.png",
        "role": "Explosives vendor (Bombs, Dynamite, Grenades)",
        "shortUnlock": "Carry an explosive item (Bomb/Grenade/Dynamite) with Merchant present",
        "unlock": ["Carry any explosive (Bomb, Dynamite, Grenade, etc.) in your inventory.", "Have the Merchant present and a vacant valid house."],
        "services": ["Sells Bombs, Dynamite, Grenades, and Hellfire Arrows (Hardmode)"],
        "prefs": {"biome": {"love": [], "like": ["Underground"], "dislike": ["Ocean"], "hate": []}, "npc": {"love": ["Tavernkeep"], "like": ["Mechanic"], "dislike": ["Arms Dealer", "Goblin Tinkerer"], "hate": []}},
        "bestSetup": "Underground with Tavernkeep (Cavern Pylon)",
    },
    {
        "name": "Dye Trader", "order": 5, "tier": "Pre-Hardmode", "hm": 0, "img": "Dye_Trader.png",
        "role": "Dye Vat vendor & Strange Plant rewards",
        "shortUnlock": "Carry a Dye or Dye material with 4+ other Town NPCs (or defeat a boss)",
        "unlock": ["Have a Dye item or Dye plant in your inventory.", "Have at least 4 other Town NPCs housed (or defeat a Pre-Hardmode boss) and a vacant house."],
        "services": ["Sells Dye Vat and Silver Dye", "Trades Strange Plants for special animated dyes (Hardmode)"],
        "prefs": {"biome": {"love": [], "like": ["Desert"], "dislike": ["Forest"], "hate": []}, "npc": {"love": [], "like": ["Arms Dealer", "Painter"], "dislike": ["Steampunker"], "hate": ["Pirate"]}},
        "bestSetup": "Desert with Arms Dealer or Stylist",
    },
    {
        "name": "Angler", "order": 6, "tier": "Pre-Hardmode", "hm": 0, "img": "Angler.png",
        "role": "Daily fishing quests & Cell Phone / fishing gear rewards",
        "shortUnlock": "Find and talk to him sleeping at either Ocean biome",
        "unlock": ["Travel to the far left or far right Ocean biome.", "Find the Sleeping Angler on the sand or floating in the water and talk to him.", "Requires a vacant valid house to move in."],
        "services": ["Gives 1 daily Quest Fish assignment (resets at 4:30 AM)", "Rewards Fisherman's Pocket Guide, Weather Radio, Sextant, Golden Fishing Rod, and Hotline Fishing Hook"],
        "prefs": {"biome": {"love": [], "like": ["Ocean"], "dislike": ["Desert"], "hate": []}, "npc": {"love": [], "like": ["Demolitionist", "Party Girl", "Tax Collector"], "dislike": [], "hate": ["Tavernkeep"]}},
        "bestSetup": "Ocean with Pirate (and/or Stylist) for Ocean Pylon",
    },
    {
        "name": "Zoologist", "order": 7, "tier": "Pre-Hardmode", "hm": 0, "img": "Zoologist.png",
        "role": "Bestiary rewards, Whips, Mounts & Town Pet Licenses",
        "shortUnlock": "Fill at least 10% of the Bestiary (~54 entries) with a vacant house",
        "unlock": ["Unlock at least 10% of the Bestiary by encountering/defeating enemies, critters, and NPCs.", "Have a vacant valid house."],
        "services": ["Sells Town Pet Licenses (Cat, Dog, Bunny), Leather Whip, mounts, critter accessories, and Universal Pylon (100% Bestiary)"],
        "prefs": {"biome": {"love": [], "like": ["Forest"], "dislike": ["Desert"], "hate": []}, "npc": {"love": ["Witch Doctor"], "like": ["Golfer"], "dislike": ["Angler"], "hate": ["Arms Dealer"]}},
        "bestSetup": "Forest with Golfer (Forest Pylon)",
    },
    {
        "name": "Dryad", "order": 8, "tier": "Pre-Hardmode", "hm": 0, "img": "Dryad.png",
        "role": "World evil status, Purification Powder, Planter Boxes & seeds",
        "shortUnlock": "Defeat Eye of Cthulhu, Eater of Worlds, Brain of Cthulhu, or Skeletron",
        "unlock": ["Defeat any of: Eye of Cthulhu, Eater of Worlds, Brain of Cthulhu, or Skeletron.", "Have a vacant valid house."],
        "services": ["Reports Corruption / Crimson / Hallow world percentages", "Sells Purification Powder, Planter Boxes, seeds, and Dryad's Blessing buff in combat"],
        "prefs": {"biome": {"love": [], "like": ["Jungle"], "dislike": ["Desert"], "hate": []}, "npc": {"love": [], "like": ["Witch Doctor", "Truffle"], "dislike": ["Angler"], "hate": ["Golfer"]}},
        "bestSetup": "Jungle with Witch Doctor (+ Painter) for Jungle Pylon",
    },
    {
        "name": "Painter", "order": 9, "tier": "Pre-Hardmode", "hm": 0, "img": "Painter.png",
        "role": "Paints, coatings, painting tools & biome paintings",
        "shortUnlock": "Have at least 8 other Town NPCs moved into the world",
        "unlock": ["Have 8 other Town NPCs living in the world (including Old Man/Town Pets).", "Have a vacant valid house."],
        "services": ["Sells all standard Paints, Echo Coating, Illuminant Coating, Paintbrush/Roller/Scraper, and biome-specific paintings"],
        "prefs": {"biome": {"love": [], "like": ["Jungle"], "dislike": ["Forest"], "hate": []}, "npc": {"love": ["Dryad"], "like": ["Party Girl"], "dislike": ["Truffle", "Cyborg"], "hate": []}},
        "bestSetup": "Jungle with Dryad (and Witch Doctor)",
    },
    {
        "name": "Golfer", "order": 10, "tier": "Pre-Hardmode", "hm": 0, "img": "Golfer.png",
        "role": "Golf gear, Golf Cart mount & Lawn Mower vendor",
        "shortUnlock": "Find and talk to him in the Underground Desert",
        "unlock": ["Explore the Underground Desert biome.", "Find the stranded Golfer and talk to him to free him.", "Requires a vacant valid house."],
        "services": ["Sells Golf Clubs, Golf Balls, Golf Cart Keys (2,000+ Golf Score), and Lawn Mower"],
        "prefs": {"biome": {"love": [], "like": ["Forest"], "dislike": ["Underground"], "hate": []}, "npc": {"love": ["Angler"], "like": ["Painter", "Zoologist"], "dislike": ["Pirate"], "hate": ["Merchant"]}},
        "bestSetup": "Forest with Zoologist (Forest Pylon)",
    },
    {
        "name": "Arms Dealer", "order": 11, "tier": "Pre-Hardmode", "hm": 0, "img": "Arms_Dealer.png",
        "role": "Guns, ammo, Minishark & Illegal Gun Parts vendor",
        "shortUnlock": "Carry any gun or bullet in your inventory",
        "unlock": ["Have at least one bullet or gun (e.g. Musket or Undertaker from a Shadow Orb / Crimson Heart) in your inventory.", "Have a vacant valid house."],
        "services": ["Sells Minishark, Flintlock Pistol, Illegal Gun Parts (at night), Musket Balls, Silver/Tungsten Bullets, and Empty Bullets"],
        "prefs": {"biome": {"love": [], "like": ["Desert"], "dislike": ["Snow"], "hate": []}, "npc": {"love": ["Nurse"], "like": ["Steampunker"], "dislike": ["Golfer"], "hate": ["Demolitionist"]}},
        "bestSetup": "Desert with Nurse (Desert Pylon + max Arms Dealer discount)",
    },
    {
        "name": "Tavernkeep", "order": 12, "tier": "Pre-Hardmode", "hm": 0, "img": "Tavernkeep.png",
        "role": "Old One's Army event host, sentries & Defender Medal armor",
        "shortUnlock": "Find the Unconscious Man anywhere in the world after EoW or BoC",
        "unlock": ["Defeat Eater of Worlds or Brain of Cthulhu.", "Find the Unconscious Man randomly on any layer and talk to him.", "Requires a vacant valid house."],
        "services": ["Sells Eternia Crystal & Stand to start Old One's Army", "Exchanges Defender Medals for Sentry staves and hybrid armor sets"],
        "prefs": {"biome": {"love": [], "like": ["Hallow"], "dislike": ["Snow"], "hate": []}, "npc": {"love": ["Demolitionist"], "like": ["Goblin Tinkerer"], "dislike": ["Guide"], "hate": ["Dye Trader"]}},
        "bestSetup": "Hallow or Underground with Demolitionist",
    },
    {
        "name": "Stylist", "order": 13, "tier": "Pre-Hardmode", "hm": 0, "img": "Stylist.png",
        "role": "Hairstyles & Hair Dyes",
        "shortUnlock": "Find and rescue the Webbed Stylist inside a Spider Nest",
        "unlock": ["Locate an Underground/Cavern Spider Nest mini-biome.", "Talk to the Webbed Stylist to free her.", "Requires a vacant valid house."],
        "services": ["Changes player hairstyle/hair color", "Sells special Hair Dyes (Life, Mana, Depth, Money, Biome, Rainbow)"],
        "prefs": {"biome": {"love": [], "like": ["Ocean"], "dislike": ["Snow"], "hate": []}, "npc": {"love": ["Dye Trader"], "like": ["Pirate"], "dislike": ["Tavernkeep"], "hate": ["Goblin Tinkerer"]}},
        "bestSetup": "Ocean with Dye Trader or Pirate (Ocean Pylon)",
    },
    {
        "name": "Goblin Tinkerer", "order": 14, "tier": "Pre-Hardmode", "hm": 0, "img": "Goblin_Tinkerer.png",
        "role": "Item Reforging, Tinkerer's Workshop & Rocket Boots vendor",
        "shortUnlock": "Find the Bound Goblin in the Cavern layer after defeating a Goblin Army",
        "unlock": ["Defeat a Goblin Army invasion first.", "Explore the Cavern layer (or Dungeon) and talk to the Bound Goblin to free him.", "Requires a vacant valid house."],
        "services": ["Reforges weapons and accessories for modifiers (Legendary, Unreal, Mythical, Warding, Menacing)", "Sells Tinkerer's Workshop, Rocket Boots, and Ruler"],
        "prefs": {"biome": {"love": [], "like": ["Underground"], "dislike": ["Jungle"], "hate": []}, "npc": {"love": ["Mechanic"], "like": ["Dye Trader"], "dislike": ["Clothier"], "hate": ["Stylist"]}},
        "bestSetup": "Underground Snow with Mechanic (max 75% reforge discount + Snow/Cavern Pylon)",
    },
    {
        "name": "Witch Doctor", "order": 15, "tier": "Pre-Hardmode", "hm": 0, "img": "Witch_Doctor.png",
        "role": "Imbuing Station, Summoner accessories & Leaf Wings vendor",
        "shortUnlock": "Defeat Queen Bee with a vacant house",
        "unlock": ["Defeat Queen Bee in the Underground Jungle.", "Have a vacant valid house."],
        "services": ["Sells Imbuing Station (for Flasks), Pygmy Necklace, Hercules Beetle, Tiki Armor (post-Plantera), and Leaf Wings (Hardmode Jungle at night)"],
        "prefs": {"biome": {"love": [], "like": ["Jungle"], "dislike": ["Hallow"], "hate": []}, "npc": {"love": [], "like": ["Dryad", "Guide"], "dislike": ["Nurse"], "hate": ["Truffle"]}},
        "bestSetup": "Jungle with Dryad (unlocks Jungle-exclusive stock + Jungle Pylon)",
    },
    {
        "name": "Clothier", "order": 16, "tier": "Pre-Hardmode", "hm": 0, "img": "Clothier.png",
        "role": "Vanity outfits & Thread vendor",
        "shortUnlock": "Defeat Skeletron at the Dungeon entrance",
        "unlock": ["Defeat Skeletron by speaking to the Old Man at the Dungeon entrance at night.", "Have a vacant valid house."],
        "services": ["Sells Black/Pink Thread, vanity outfits, and seasonal/biome vanity items"],
        "prefs": {"biome": {"love": [], "like": ["Underground"], "dislike": ["Hallow"], "hate": []}, "npc": {"love": ["Truffle"], "like": ["Tax Collector"], "dislike": ["Nurse"], "hate": ["Mechanic"]}},
        "bestSetup": "Underground with Tax Collector (or Glowing Mushroom with Truffle)",
    },
    {
        "name": "Mechanic", "order": 17, "tier": "Pre-Hardmode", "hm": 0, "img": "Mechanic.png",
        "role": "Wiring tools, Actuators, Teleporters & Rod of Discord-free wiring",
        "shortUnlock": "Find and rescue the Bound Mechanic inside the Dungeon (post-Skeletron)",
        "unlock": ["Defeat Skeletron to safely enter the Dungeon.", "Find and talk to the Bound Mechanic inside the Dungeon.", "Requires a vacant valid house."],
        "services": ["Sells Wrench, Wire, Wire Cutter, Actuators, Timers, Logic Gates, and Mechanic's Rod"],
        "prefs": {"biome": {"love": [], "like": ["Snow"], "dislike": ["Underground"], "hate": []}, "npc": {"love": ["Goblin Tinkerer"], "like": ["Cyborg"], "dislike": ["Arms Dealer"], "hate": ["Clothier"]}},
        "bestSetup": "Snow with Goblin Tinkerer (+ Cyborg) for Snow Pylon",
    },
    {
        "name": "Party Girl", "order": 18, "tier": "Pre-Hardmode", "hm": 0, "img": "Party_Girl.png",
        "role": "Party supplies, Bubble Blocks, Confetti & Pigronata vendor",
        "shortUnlock": "2.5% chance each dawn once 14+ other Town NPCs are housed",
        "unlock": ["Have at least 14 other Town NPCs living in the world.", "Has a 2.5% chance to spawn each morning/afternoon into a vacant valid house."],
        "services": ["Sells Bubble Blocks (holds liquids while letting players pass), Party Center, Pigronata, and gives Slice of Cake during Parties"],
        "prefs": {"biome": {"love": [], "like": ["Hallow"], "dislike": ["Underground"], "hate": []}, "npc": {"love": ["Wizard", "Zoologist"], "like": ["Stylist"], "dislike": ["Merchant"], "hate": ["Tax Collector"]}},
        "bestSetup": "Hallow with Wizard (Hallow Pylon)",
    },
    # Hardmode Town NPCs (8)
    {
        "name": "Wizard", "order": 19, "tier": "Hardmode", "hm": 1, "img": "Wizard.png",
        "role": "Magic crafting materials, Crystal Ball & Greater Mana Potions",
        "shortUnlock": "Find the Bound Wizard in the Cavern layer in Hardmode",
        "unlock": ["Enter Hardmode (defeat Wall of Flesh).", "Find and talk to the Bound Wizard in the Cavern layer.", "Requires a vacant valid house."],
        "services": ["Sells Crystal Ball, Spell Tome, Music Box, Greater Mana Potions, and Ice Rod"],
        "prefs": {"biome": {"love": [], "like": ["Hallow"], "dislike": ["Ocean"], "hate": []}, "npc": {"love": ["Golfer"], "like": ["Merchant"], "dislike": ["Witch Doctor"], "hate": ["Cyborg"]}},
        "bestSetup": "Hallow with Party Girl (Hallow Pylon)",
    },
    {
        "name": "Tax Collector", "order": 20, "tier": "Hardmode", "hm": 1, "img": "Tax_Collector.png",
        "role": "Passively collects taxes from housed Town NPCs",
        "shortUnlock": "Use Purification Powder on a Tortured Soul in The Underworld (Hardmode)",
        "unlock": ["Enter Hardmode and buy Purification Powder from the Dryad.", "Find a Tortured Soul enemy in The Underworld and throw Purification Powder on it.", "Requires a vacant valid house."],
        "services": ["Passively collects 50 Copper per housed NPC every in-game minute (up to 25 Gold cap)"],
        "prefs": {"biome": {"love": [], "like": ["Snow"], "dislike": ["Hallow"], "hate": []}, "npc": {"love": ["Merchant"], "like": ["Party Girl"], "dislike": ["Demolitionist", "Mechanic"], "hate": ["Santa Claus"]}},
        "bestSetup": "Snow with Merchant or Clothier",
    },
    {
        "name": "Truffle", "order": 21, "tier": "Hardmode", "hm": 1, "img": "Truffle.png",
        "role": "Autohammer (Shroomite Bars), Mushroom Spear & Dark Blue Solution",
        "shortUnlock": "Build a valid house in a Surface Glowing Mushroom biome (Hardmode)",
        "unlock": ["Enter Hardmode.", "Create a Surface Glowing Mushroom biome (100+ Mushroom Grass/plants above 0 ft depth) and build a valid house in it."],
        "services": ["Sells Autohammer (post-Plantera, required for Shroomite Bars), Mushroom Spear, Hammush, and Mushroom Pylon"],
        "prefs": {"biome": {"love": [], "like": ["Glowing Mushroom"], "dislike": [], "hate": []}, "npc": {"love": ["Guide"], "like": ["Dryad"], "dislike": ["Clothier"], "hate": ["Witch Doctor"]}},
        "bestSetup": "Surface Glowing Mushroom with Guide or Dryad (Mushroom Pylon)",
    },
    {
        "name": "Pirate", "order": 22, "tier": "Hardmode", "hm": 1, "img": "Pirate.png",
        "role": "Cannons, Cannonballs, Bunny Cannon & Parrot Cracker vendor",
        "shortUnlock": "Defeat a Pirate Invasion in Hardmode",
        "unlock": ["Defeat a Pirate Invasion (spawns naturally in Hardmode or via Pirate Map).", "Have a vacant valid house."],
        "services": ["Sells Cannon, Cannonballs, Bunny Cannon, and Parrot Cracker (when housed in Ocean)"],
        "prefs": {"biome": {"love": [], "like": ["Ocean"], "dislike": ["Underground"], "hate": []}, "npc": {"love": ["Angler"], "like": ["Tavernkeep"], "dislike": ["Stylist"], "hate": ["Guide"]}},
        "bestSetup": "Ocean with Angler (Ocean Pylon)",
    },
    {
        "name": "Steampunker", "order": 23, "tier": "Hardmode", "hm": 1, "img": "Steampunker.png",
        "role": "Clentaminator, Biome Solutions, Teleporters & Blend-O-Matic",
        "shortUnlock": "Defeat any Mechanical Boss (Twins, Destroyer, or Skeletron Prime)",
        "unlock": ["Defeat at least one Mechanical Boss (The Twins, The Destroyer, or Skeletron Prime).", "Have a vacant valid house."],
        "services": ["Sells Clentaminator, Green/Blue/Purple/Red Solutions, Teleporters, Jetpack, and Steampunk Wings (post-Golem)"],
        "prefs": {"biome": {"love": [], "like": ["Desert"], "dislike": ["Jungle"], "hate": []}, "npc": {"love": ["Cyborg"], "like": ["Painter"], "dislike": ["Dryad", "Wizard", "Party Girl"], "hate": []}},
        "bestSetup": "Desert with Cyborg (max discount on Clentaminator & Solutions)",
    },
    {
        "name": "Cyborg", "order": 24, "tier": "Hardmode", "hm": 1, "img": "Cyborg.png",
        "role": "Rockets (I–IV), Proximity Mine Launcher & Nanites vendor",
        "shortUnlock": "Defeat Plantera in Hardmode",
        "unlock": ["Defeat Plantera in the Underground Jungle.", "Have a vacant valid house."],
        "services": ["Sells Rocket I–IV (Rockets II & IV during Blood Moon/Solar Eclipse), Nanites, and Echo Chamber"],
        "prefs": {"biome": {"love": [], "like": ["Snow"], "dislike": ["Jungle"], "hate": []}, "npc": {"love": [], "like": ["Steampunker", "Pirate", "Stylist"], "dislike": ["Zoologist"], "hate": ["Wizard"]}},
        "bestSetup": "Snow with Steampunker (or Mechanic)",
    },
    {
        "name": "Santa Claus", "order": 25, "tier": "Hardmode", "hm": 1, "img": "Santa_Claus.png",
        "role": "Seasonal Christmas decorations & Santa vanity vendor",
        "shortUnlock": "Defeat Frost Legion during Christmas (Dec 15–31 or post-Frost Moon day)",
        "unlock": ["Defeat the Frost Legion invasion (summoned with Snow Globe in Hardmode).", "Only moves in during the Christmas seasonal event (Dec 15–31, or for 1 in-game day after reaching Wave 15 of Frost Moon)."],
        "services": ["Sells Christmas Tree, ornaments, colored lights, and Santa outfit"],
        "prefs": {"biome": {"love": ["Snow"], "like": [], "dislike": [], "hate": ["Desert"]}, "npc": {"love": [], "like": [], "dislike": [], "hate": ["Tax Collector"]}},
        "bestSetup": "Snow biome away from Tax Collector",
    },
    {
        "name": "Princess", "order": 26, "tier": "Hardmode", "hm": 1, "img": "Princess.png",
        "role": "Royal vanity, Music Box & universal Happiness booster",
        "shortUnlock": "Have all other 24 permanent Town NPCs moved in (excluding Santa)",
        "unlock": ["Have every other non-seasonal Town NPC currently alive and housed in the world (Guide through Cyborg).", "Have a vacant valid house."],
        "services": ["Loves up to 3 nearby NPCs — boosts happiness of any town she lives in", "Sells Royal outfits, Glass Slipper, and Slime Staff (Celebrationmk10 / Get fixed boi)"],
        "prefs": {"biome": {"love": [], "like": ["Any Biome"], "dislike": [], "hate": []}, "npc": {"love": ["All NPCs (up to 3 neighbors)"], "like": [], "dislike": [], "hate": []}},
        "bestSetup": "Pair with any 2 NPCs in any biome to boost happiness & discounts",
    },
    # Wandering Vendors (2)
    {
        "name": "Traveling Merchant", "order": 27, "tier": "Wandering", "hm": 0, "img": "Traveling_Merchant.png",
        "role": "Rotating rare stock (Cell Phone parts, weapons, accessories, vanity)",
        "shortUnlock": "22.12% chance each morning (4:30 AM–12:00 PM) with 2+ housed NPCs",
        "unlock": ["Have at least 2 housed Town NPCs in the world.", "Randomly arrives between 4:30 AM and 12:00 PM with 4–11 rotating items, and leaves at 6:00 PM when off-screen.", "Does not occupy a house."],
        "services": ["Sells Stopwatch, Lifeform Analyzer, DPS Meter, Brick Layer, Extendo Grip, Paint Sprayer, Portable Cement Mixer, Gatligator, Pulse Bow, and Dynasty Wood"],
        "prefs": None,
        "bestSetup": "Wandering vendor (no house or happiness — check every morning)",
    },
    {
        "name": "Skeleton Merchant", "order": 28, "tier": "Wandering", "hm": 0, "img": "Skeleton_Merchant.png",
        "role": "Underground Yo-yo accessories, Spelunker Glowsticks & Magic Lantern",
        "shortUnlock": "Spawns randomly in the Cavern layer (inventory rotates by Moon Phase)",
        "unlock": ["Explore the Cavern layer — spawns randomly like a rare enemy (detectable with Lifeform Analyzer).", "Does not move into a house; stock changes with the current Moon Phase."],
        "services": ["Sells Counterweights, Yo-yo Glove (Hardmode), Magic Lantern, Spelunker Glowsticks, Slap Hand, and Artisan Loaf"],
        "prefs": None,
        "bestSetup": "Wandering underground vendor (use Lifeform Analyzer in Cavern layer)",
    },
    # Town Pets (3)
    {
        "name": "Town Cat", "order": 29, "tier": "Town Pet", "hm": 0, "img": "Siamese_Cat.png",
        "role": "Town Pet (shares housing & counts toward Pylons)",
        "shortUnlock": "Use a Cat License purchased from the Zoologist (5 Gold)",
        "unlock": ["Buy a Cat License from the Zoologist for 5 Gold.", "Use the license to summon a Town Cat into any valid house (can share a house with a human NPC)."],
        "services": ["Counts as a resident for Pylon activation without triggering NPC crowding penalties"],
        "prefs": None,
        "bestSetup": "Share a house in any biome town to help keep a Pylon active",
    },
    {
        "name": "Town Dog", "order": 30, "tier": "Town Pet", "hm": 0, "img": "Labrador.png",
        "role": "Town Pet (shares housing & counts toward Pylons)",
        "shortUnlock": "Use a Dog License purchased from the Zoologist (25% Bestiary, 5 Gold)",
        "unlock": ["Reach 25% Bestiary completion and buy a Dog License from the Zoologist for 5 Gold.", "Use the license to summon a Town Dog (can share a house with a human NPC)."],
        "services": ["Counts as a resident for Pylon activation without triggering NPC crowding penalties"],
        "prefs": None,
        "bestSetup": "Share a house in any biome town to help keep a Pylon active",
    },
    {
        "name": "Town Bunny", "order": 31, "tier": "Town Pet", "hm": 0, "img": "White_Bunny.png",
        "role": "Town Pet (shares housing & counts toward Pylons)",
        "shortUnlock": "Use a Bunny License purchased from the Zoologist (45% Bestiary, 5 Gold)",
        "unlock": ["Reach 45% Bestiary completion and buy a Bunny License from the Zoologist for 5 Gold.", "Use the license to summon a Town Bunny (can share a house with a human NPC)."],
        "services": ["Counts as a resident for Pylon activation without triggering NPC crowding penalties"],
        "prefs": None,
        "bestSetup": "Share a house in any biome town to help keep a Pylon active",
    },
    # Town Slimes (8)
    {
        "name": "Nerdy Slime", "order": 32, "tier": "Town Slime", "hm": 0, "img": "Nerdy_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Defeat King Slime with a valid house available",
        "unlock": ["Defeat King Slime.", "Moves into any valid house (can share a house with a human NPC)."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Cool Slime", "order": 33, "tier": "Town Slime", "hm": 0, "img": "Cool_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Moves in automatically during a natural Party event",
        "unlock": ["Wait for a naturally occurring Party (or have Party Girl trigger one).", "Cool Slime spawns and moves into an available house."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Elder Slime", "order": 34, "tier": "Town Slime", "hm": 0, "img": "Elder_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Unlock a bouncing Old Shaking Chest in the Cavern layer with a Golden Key",
        "unlock": ["Obtain a Golden Key from the Dungeon.", "Find a rare bouncing Old Shaking Chest in the Cavern layer and right-click it with the Golden Key."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Clumsy Slime", "order": 35, "tier": "Town Slime", "hm": 0, "img": "Clumsy_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Pop the balloon of a Clumsy Balloon Slime floating in Space",
        "unlock": ["Fly up to the Space layer (detectable with Lifeform Analyzer).", "Pop the purple balloon carrying the Clumsy Balloon Slime to free it."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Diva Slime", "order": 36, "tier": "Town Slime", "hm": 1, "img": "Diva_Slime.gif",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Throw a Sparkle Slime Balloon (from Queen Slime) into Shimmer",
        "unlock": ["Defeat Queen Slime in Hardmode to get a Sparkle Slime Balloon.", "Drop the Sparkle Slime Balloon into a pool of Shimmer in The Aether."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Surly Slime", "order": 37, "tier": "Town Slime", "hm": 0, "img": "Surly_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Fish it up during a Blood Moon (any biome)",
        "unlock": ["Fish in any body of water during a Blood Moon.", "Reel in Surly Slime directly (it will not attack you)."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Mystic Slime", "order": 38, "tier": "Town Slime", "hm": 0, "img": "Mystic_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Use Purification Powder on a Mystic Frog in the Jungle",
        "unlock": ["Buy Purification Powder from the Dryad.", "Find a rare Mystic Frog critter in the Surface Jungle and throw Purification Powder on it."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
    {
        "name": "Squire Slime", "order": 39, "tier": "Town Slime", "hm": 0, "img": "Squire_Slime.png",
        "role": "Town Slime (shares housing & counts toward Pylons)",
        "shortUnlock": "Drop a Copper Helmet or Copper Shortsword next to any regular Slime",
        "unlock": ["Drop a Copper Helmet or Copper Shortsword on the ground near a regular Slime (Green, Blue, Red, etc.).", "The slime touches the item and transforms into Squire Slime."],
        "services": ["Counts toward Pylon networks without affecting NPC happiness/crowding"],
        "prefs": None,
        "bestSetup": "Can share any NPC house to help power Pylons",
    },
]

EVENTS = [
    # Pre-Hardmode Combat & Mini-Events (6)
    {
        "name": "Slime Rain", "order": 1, "tier": "Pre-Hardmode", "hm": 0, "img": "Slime_Crown.png",
        "shortTrigger": "Random daytime event (4.9% Pre-HM / 3.3% HM); kill 150 slimes to spawn King Slime",
        "time": "Daytime (random start)",
        "prereq": "Player with > 140 max HP & > 8 defense (otherwise rarer)",
        "duration": "9–15 in-game hours (or ends after defeating King Slime)",
        "summonItems": [],
        "bosses": ["King Slime"],
        "envKeywords": ["slime rain"],
        "extraLootItems": ["Pink Gel"],
        "triggers": [
            "Occurs randomly during daytime (~4.9% chance per day in Pre-Hardmode, ~3.3% in Hardmode).",
            "Green, Blue, Purple, and Pinky slimes fall continuously from the sky.",
            "Defeat 150 slimes (75 if King Slime was already defeated) during the rain to summon King Slime."
        ],
        "waves": [],
    },
    {
        "name": "Blood Moon", "order": 2, "tier": "Pre-Hardmode", "hm": 0, "img": "Bloody_Tear.png",
        "shortTrigger": "11.1% chance at dusk (non-New Moon) with >120 HP, or use Bloody Tear",
        "time": "Night (7:30 PM – 4:30 AM)",
        "prereq": "Player with > 120 max HP (natural); anytime at night with Bloody Tear",
        "duration": "1 full night (until 4:30 AM)",
        "summonItems": ["Bloody Tear"],
        "bosses": ["Dreadnautilus"],
        "envKeywords": ["blood moon"],
        "extraLootItems": ["Money Trough", "Shark Tooth Necklace", "Chum Bucket", "Vampire Frog Staff", "Sanguine Staff", "Drippler Crippler", "Bananarang", "KO Cannon"],
        "triggers": [
            "11.1% (1/9) chance at dusk (7:30 PM) on any night except a New Moon once a player has > 120 max HP.",
            "Manually summon at night using a Bloody Tear (dropped by Blood Moon enemies/fishing).",
            "Greatly increases enemy spawns, lets zombies open doors, and unlocks Blood Moon fishing enemies (Wandering Eye Fish, Zombie Merman, Blood Eel, Hemogoblin Shark, Dreadnautilus)."
        ],
        "waves": [
            "Pre-Hardmode Fishing: Wandering Eye Fish, Zombie Merman (Vampire Frog Staff, Chum Bucket, Bloody Tear).",
            "Hardmode Fishing: Blood Eel, Hemogoblin Shark, and Dreadnautilus (Sanguine Staff, Drippler Crippler, Haemorrhaxe)."
        ],
    },
    {
        "name": "Goblin Army", "order": 3, "tier": "Pre-Hardmode", "hm": 0, "img": "Goblin_Battle_Standard.png",
        "shortTrigger": "Random at dawn after breaking a Shadow Orb/Crimson Heart, or use Goblin Battle Standard",
        "time": "Anytime (natural at 4:30 AM)",
        "prereq": "200+ max HP & 1+ Shadow Orb / Crimson Heart smashed",
        "duration": "Until 100% cleared (80 + 40 per player with 200+ HP)",
        "summonItems": ["Goblin Battle Standard"],
        "bosses": [],
        "envKeywords": ["goblin army"],
        "extraLootItems": ["Harpoon", "Spiky Ball", "Shadowflame Knife", "Shadowflame Bow", "Shadowflame Hex Doll"],
        "triggers": [
            "33% chance each dawn until defeated once (then ~3.3% Pre-HM / ~1.67% HM) after smashing a Shadow Orb/Crimson Heart and reaching 200+ max HP.",
            "Manually summon anytime using a Goblin Battle Standard (crafted from 10 Tattered Cloth + 5 Wood at a Loom).",
            "Defeating it once unlocks the Bound Goblin Tinkerer in the Cavern layer."
        ],
        "waves": [
            "Pre-Hardmode: Goblin Peon, Thief, Warrior, Archer, Sorcerer (drops Spiky Balls & Harpoon).",
            "Hardmode: Adds Goblin Warlock mini-boss (drops Shadowflame Knife, Shadowflame Bow, Shadowflame Hex Doll)."
        ],
    },
    {
        "name": "Old One's Army", "order": 4, "tier": "Pre-Hardmode", "hm": 0, "img": "Eternia_Crystal.png",
        "shortTrigger": "Place an Eternia Crystal onto an Eternia Crystal Stand (from Tavernkeep)",
        "time": "Anytime",
        "prereq": "Rescue Tavernkeep (post-EoW/BoC) & build a flat 61+ tile arena each side",
        "duration": "5 waves (Tier 1) or 7 waves (Tiers 2 & 3)",
        "summonItems": ["Eternia Crystal", "Eternia Crystal Stand"],
        "bosses": ["Dark Mage", "Ogre", "Betsy"],
        "envKeywords": ["old one's army"],
        "extraLootItems": ["Defender Medal"],
        "triggers": [
            "Buy an Eternia Crystal Stand and Eternia Crystal from the Tavernkeep.",
            "Place the Stand on a flat surface with at least 61 clear tiles on both left and right sides and 10+ tiles overhead.",
            "Right-click the Stand with the Eternia Crystal to begin; protect the Crystal to earn Defender Medals."
        ],
        "waves": [
            "Tier 1 (Pre-Mech): 5 waves, ends with Dark Mage (5 Defender Medals total).",
            "Tier 2 (Post-1 Mech Boss): 7 waves, adds Ogre mini-boss (25 Defender Medals total).",
            "Tier 3 (Post-Golem): 7 waves, ends with Betsy boss (100 Defender Medals total)."
        ],
    },
    {
        "name": "The Torch God", "order": 5, "tier": "Pre-Hardmode", "hm": 0, "img": "Torch_God's_Favor.png",
        "shortTrigger": "Place 101+ Torches close together in Underground or Cavern layer",
        "time": "Anytime (Underground / Cavern)",
        "prereq": "Haven't used Torch God's Favor on this character",
        "duration": "~1 minute (until all ~100 torches fire & extinguish)",
        "summonItems": ["Torch"],
        "bosses": [],
        "envKeywords": ["torch god"],
        "extraLootItems": ["Torch God's Favor"],
        "triggers": [
            "Go below the Surface (Underground or Cavern layer) and place at least 101 Torches within a small area.",
            "The torches fire targeted fireballs one by one and extinguish; dodge until every torch has fired.",
            "Surviving awards Torch God's Favor (permanently converts placed normal torches into matching biome torches for Torch Luck)."
        ],
        "waves": [],
    },
    {
        "name": "Party", "order": 6, "tier": "Pre-Hardmode", "hm": 0, "img": "Party_Center.png",
        "shortTrigger": "10% chance each dawn with 5+ Town NPCs, or activate a Party Center",
        "time": "Daytime (4:30 AM – 7:30 PM)",
        "prereq": "At least 5 Town NPCs (or buy Party Center from Party Girl)",
        "duration": "Until 7:30 PM",
        "summonItems": ["Party Center"],
        "bosses": [],
        "envKeywords": ["party"],
        "extraLootItems": ["Slice of Cake", "Bundled Party Balloons", "Pigronata", "Silly Sunflower Petals"],
        "triggers": [
            "10% chance at dawn (4:30 AM) once 5+ Town NPCs are housed, or trigger manually via a Party Center.",
            "Talk to Party Girl during a Party for a free Slice of Cake (+20% movement & mining speed buff station).",
            "Natural Parties also unlock the Cool Slime Town Slime."
        ],
        "waves": [],
    },
    # Weather & Environmental Events (4)
    {
        "name": "Rain & Blizzard", "order": 7, "tier": "Weather", "hm": 0, "img": "Rain_Cloud.png",
        "shortTrigger": "Occurs randomly on the Surface (becomes a Blizzard in Snow biome)",
        "time": "Anytime (natural weather)",
        "prereq": "None (Ice Golem & Angry Nimbus require Hardmode)",
        "duration": "~24 in-game hours",
        "summonItems": [],
        "bosses": ["Deerclops"],
        "envKeywords": ["rain", "blizzard"],
        "extraLootItems": ["Umbrella Hat", "Rain Hat", "Rain Coat", "Nimbus Rod", "Frost Core", "Frost Feather"],
        "triggers": [
            "Starts randomly on the Surface; in the Snow biome, Rain becomes a Blizzard.",
            "Increases fishing power by +20% and spawns Rain/Blizzard-exclusive enemies.",
            "In Hardmode, Angry Nimbus drops the Nimbus Rod and Blizzards spawn Ice Golems (Frost Core for Frost Armor)."
        ],
        "waves": [
            "Pre-Hardmode: Umbrella Slime, Flying Fish, Raincoat Zombie; Deerclops can spawn naturally during a midnight Blizzard.",
            "Hardmode: Angry Nimbus (Nimbus Rod), Rainbow Slime (Hallow Rain), Ice Golem (Frost Core & Frost Feather)."
        ],
    },
    {
        "name": "Windy Day", "order": 8, "tier": "Weather", "hm": 0, "img": "Pin_Wheel.png",
        "shortTrigger": "Occurs naturally during daytime when Surface wind exceeds 20 mph",
        "time": "Daytime (wind > 20 mph)",
        "prereq": "None",
        "duration": "While wind remains above 20 mph during daytime",
        "summonItems": [],
        "bosses": [],
        "envKeywords": ["windy day"],
        "extraLootItems": ["Paper Airplane", "White Paper Airplane"],
        "triggers": [
            "Happens naturally during daytime whenever Surface wind speed exceeds 20 mph (check with Weather Radio).",
            "Spawns Windy Balloons (carrying slimes), Angry Dandelions, and collectible Kites dropped by enemies.",
            "Zoologist sells extra kites during a Windy Day."
        ],
        "waves": [],
    },
    {
        "name": "Sandstorm", "order": 9, "tier": "Weather", "hm": 0, "img": "Forbidden_Fragment.png",
        "shortTrigger": "Occurs randomly in Desert biomes (spawns Sand Elementals in Hardmode)",
        "time": "Anytime (Desert weather)",
        "prereq": "None (Sand Elemental & Forbidden Fragment require Hardmode)",
        "duration": "8–24 in-game hours",
        "summonItems": [],
        "bosses": [],
        "envKeywords": ["sandstorm"],
        "extraLootItems": ["Forbidden Fragment", "Mandible Blade", "Ancient Horn"],
        "triggers": [
            "Occurs naturally at random in Surface Desert biomes, blowing sand and pushing players sideways.",
            "Spawns Angry Tumblers (Pre-HM) and Sand Sharks, Crystal Threshers, and Sand Elementals (Hardmode).",
            "Hardmode Sand Elementals drop Forbidden Fragments (used to craft Forbidden Armor and Spirit Flame)."
        ],
        "waves": [],
    },
    {
        "name": "Lantern Night", "order": 10, "tier": "Weather", "hm": 0, "img": "Release_Lantern.png",
        "shortTrigger": "Occurs the night after defeating any new Boss or Invasion for the first time",
        "time": "Night (7:30 PM – 4:30 AM)",
        "prereq": "Defeat any boss/invasion (also occurs randomly after Moon Lord)",
        "duration": "1 night",
        "summonItems": [],
        "bosses": [],
        "envKeywords": ["lantern night"],
        "extraLootItems": ["Release Lantern"],
        "triggers": [
            "Automatically triggers at dusk (7:30 PM) after defeating any boss or invasion for the first time.",
            "Grants a +0.3 global Luck bonus all night (better drop rates, fishing catches, and damage rolls).",
            "Party Girl sells Release Lanterns during Lantern Nights."
        ],
        "waves": [],
    },
    # Hardmode Invasions & Moon Events (7)
    {
        "name": "Pirate Invasion", "order": 11, "tier": "Hardmode", "hm": 1, "img": "Pirate_Map.png",
        "shortTrigger": "Random at dawn in Hardmode (post-Altar), or use a Pirate Map",
        "time": "Anytime (natural at 4:30 AM)",
        "prereq": "Hardmode + 200+ max HP & 1+ Demon/Crimson Altar smashed",
        "duration": "Until 100% cleared (120 + 60 per player)",
        "summonItems": ["Pirate Map"],
        "bosses": ["Flying Dutchman"],
        "envKeywords": ["pirate invasion"],
        "extraLootItems": ["Coin Gun", "Lucky Coin", "Discount Card", "Gold Ring", "Cutlass", "The Black Spot"],
        "triggers": [
            "Occurs randomly at dawn in Hardmode (~3.3% before first defeat, ~1.9% after) once an Altar has been smashed.",
            "Manually summon anytime using a Pirate Map (1% drop from any enemy killed in the Ocean biome in Hardmode).",
            "Defeating it once unlocks the Pirate NPC; drops key money-farming accessories (Lucky Coin, Discount Card, Gold Ring) and Coin Gun."
        ],
        "waves": [],
    },
    {
        "name": "Frost Legion", "order": 12, "tier": "Hardmode", "hm": 1, "img": "Snow_Globe.png",
        "shortTrigger": "Summoned exclusively with a Snow Globe (from Christmas Presents in Hardmode)",
        "time": "Anytime",
        "prereq": "Hardmode (Snow Globe drops from Presents opened in Hardmode)",
        "duration": "Until 100% cleared (120 + 60 per player)",
        "summonItems": ["Snow Globe"],
        "bosses": [],
        "envKeywords": ["frost legion"],
        "extraLootItems": ["Snow Block"],
        "triggers": [
            "Open Presents (dropped during Christmas Dec 15–31 or post-Wave 15 Frost Moon) in a Hardmode world for a Snow Globe (6.7% chance).",
            "Use the Snow Globe to summon Mister Stabby, Snow Balla, and Snowman Gangsta.",
            "Defeating the Frost Legion allows Santa Claus to move in during the Christmas season."
        ],
        "waves": [],
    },
    {
        "name": "Solar Eclipse", "order": 13, "tier": "Hardmode", "hm": 1, "img": "Solar_Tablet.png",
        "shortTrigger": "5% chance each dawn post-Mech Boss, or use a Solar Tablet",
        "time": "Day (4:30 AM – 7:30 PM)",
        "prereq": "Any Mechanical Boss defeated (Mothron requires all 3 Mech Bosses)",
        "duration": "1 full day (until 7:30 PM)",
        "summonItems": ["Solar Tablet"],
        "bosses": ["Mothron"],
        "envKeywords": ["solar eclipse"],
        "extraLootItems": ["Broken Hero Sword", "Death Sickle", "Moon Stone", "Neptune's Shell", "The Eye of Cthulhu", "Terra Toilet"],
        "triggers": [
            "5% (1/20) chance to occur naturally at dawn (4:30 AM) after defeating at least one Mechanical Boss.",
            "Manually summon during daytime with a Solar Tablet (crafted from 8 Solar Tablet Fragments from Jungle Temple).",
            "Essential for Broken Hero Swords (Terra Blade & True Night's Edge/Excalibur progression) and Celestial Shell materials."
        ],
        "waves": [
            "Post-1 Mech Boss: Vampire (Moon Stone), Creature from the Deep (Neptune's Shell), Reaper (Death Sickle), Frankenstein, Swamp Thing.",
            "Post-All 3 Mech Bosses: Mothron spawns (Broken Hero Sword, Mothron Wings, The Eye of Cthulhu yoyo).",
            "Post-Plantera: Psycho (Psycho Knife), Butcher (Butcher's Chainsaw), Deadly Sphere (Deadly Sphere Staff), Nailhead (Nail Gun), Dr. Man Fly (Toxic Flask)."
        ],
    },
    {
        "name": "Pumpkin Moon", "order": 14, "tier": "Hardmode", "hm": 1, "img": "Pumpkin_Moon_Medallion.png",
        "shortTrigger": "Use a Pumpkin Moon Medallion at night (crafted post-Plantera)",
        "time": "Night (7:30 PM – 4:30 AM)",
        "prereq": "Post-Plantera (requires Ectoplasm from Hardmode Dungeon)",
        "duration": "1 night (15 waves + endless Wave 15+)",
        "summonItems": ["Pumpkin Moon Medallion"],
        "bosses": ["Mourning Wood", "Pumpking"],
        "envKeywords": ["pumpkin moon"],
        "extraLootItems": ["The Horseman's Blade", "Spooky Wood", "Witch's Broom", "Raven Staff", "Dark Harvest", "Necromantic Scroll"],
        "triggers": [
            "Craft a Pumpkin Moon Medallion (30 Pumpkin + 5 Ectoplasm + 10 Hallowed Bar at Mythril/Orichalcum Anvil).",
            "Use it at night (7:30 PM or later); clear waves quickly to reach Wave 15 where boss drop rates hit 100%.",
            "Reaching Wave 15 triggers 1 full in-game day of the Halloween seasonal event the next morning."
        ],
        "waves": [
            "Waves 1–3: Scarecrow, Splinterling, Hellhound, Poltergeist.",
            "Waves 4–6: Mourning Wood spawns (Spooky Wood, Necromantic Scroll, Hexxed Branch, Witch's Broom in Expert).",
            "Waves 7–15+: Pumpking spawns (The Horseman's Blade for Zenith, Raven Staff, Dark Harvest, Candy Corn Rifle)."
        ],
    },
    {
        "name": "Frost Moon", "order": 15, "tier": "Hardmode", "hm": 1, "img": "Naughty_Present.png",
        "shortTrigger": "Use a Naughty Present at night (crafted post-Plantera)",
        "time": "Night (7:30 PM – 4:30 AM)",
        "prereq": "Post-Plantera (requires Ectoplasm from Hardmode Dungeon)",
        "duration": "1 night (20 waves + endless Wave 20+)",
        "summonItems": ["Naughty Present"],
        "bosses": ["Everscream", "Santa-NK1", "Ice Queen"],
        "envKeywords": ["frost moon"],
        "extraLootItems": ["Razorpine", "Blizzard Staff", "Chain Gun", "North Pole", "Snowman Cannon", "Festive Wings"],
        "triggers": [
            "Craft a Naughty Present (20 Silk + 5 Ectoplasm + 5 Soul of Fright at Mythril/Orichalcum Anvil).",
            "Use it at night (7:30 PM or later); higher waves dramatically raise boss drop rates.",
            "Reaching Wave 15 triggers 1 full in-game day of the Christmas seasonal event the next morning."
        ],
        "waves": [
            "Waves 1–3: Present Mimic, Flocko, Gingerbread Man, Zombie Elf, Elf Archer.",
            "Waves 4–6: Everscream spawns (Razorpine, Christmas Tree Sword, Festive Wings).",
            "Waves 7–10: Santa-NK1 spawns (Chain Gun, Elf Melter).",
            "Waves 11–20+: Ice Queen spawns (Blizzard Staff, North Pole, Snowman Cannon, Baby Grinch's Mischief Whistle)."
        ],
    },
    {
        "name": "Martian Madness", "order": 16, "tier": "Hardmode", "hm": 1, "img": "Cosmic_Car_Key.png",
        "shortTrigger": "Let a Martian Probe scan you and escape in the outer thirds (post-Golem)",
        "time": "Anytime",
        "prereq": "Golem defeated",
        "duration": "Until 100% cleared",
        "summonItems": [],
        "bosses": ["Martian Saucer"],
        "envKeywords": ["martian madness"],
        "extraLootItems": ["Influx Waver", "Cosmic Car Key", "Xeno Staff", "Xenopopper", "Electrosphere Launcher", "Laser Machinegun", "Anti-Gravity Hook"],
        "triggers": [
            "Defeat Golem first, then travel to the outer left or right thirds of the world (Surface or Space — use a Water Candle & Battle Potion).",
            "Wait for a Martian Probe to appear, step into its green scan beam until it turns red, and let it fly off-screen without killing it.",
            "Return to your town/arena to fight Martian Saucer for Influx Waver (Zenith ingredient), Cosmic Car Key mount, and Xeno Staff."
        ],
        "waves": [],
    },
    {
        "name": "Lunar Events", "order": 17, "tier": "Hardmode", "hm": 1, "img": "Celestial_Sigil.png",
        "shortTrigger": "Starts immediately upon defeating Lunatic Cultist at the Dungeon",
        "time": "Anytime (world-wide until all 4 Pillars fall)",
        "prereq": "Defeat Golem, then defeat Lunatic Cultist",
        "duration": "Until all 4 Celestial Pillars are destroyed (spawns Moon Lord 1 min later)",
        "summonItems": [],
        "bosses": ["Lunatic Cultist", "Solar Pillar", "Vortex Pillar", "Nebula Pillar", "Stardust Pillar", "Moon Lord"],
        "envKeywords": ["lunar events"],
        "extraLootItems": ["Solar Fragment", "Vortex Fragment", "Nebula Fragment", "Stardust Fragment"],
        "triggers": [
            "Defeat the Lunatic Cultist outside the Dungeon entrance (post-Golem).",
            "Four Celestial Pillars (Solar, Vortex, Nebula, Stardust) spawn across the Surface, each protected by a shield.",
            "Defeat 100 enemies (150 in Expert/Master) inside each Pillar's zone to drop its shield, destroy the Pillar for Fragments, and trigger Moon Lord after the 4th Pillar falls."
        ],
        "waves": [
            "Solar Pillar → Solar Fragments (Solar Eruption, Daybreak, Solar Flare Armor).",
            "Vortex Pillar → Vortex Fragments (Vortex Beater, Phantasm, Vortex Armor).",
            "Nebula Pillar → Nebula Fragments (Nebula Arcanum, Nebula Blaze, Nebula Armor).",
            "Stardust Pillar → Stardust Fragments (Stardust Dragon Staff, Stardust Cell Staff, Stardust Armor)."
        ],
    },
    # Seasonal Events (2)
    {
        "name": "Halloween", "order": 18, "tier": "Seasonal", "hm": 0, "img": "Goodie_Bag.png",
        "shortTrigger": "Active Oct 20 – Nov 3, or for 1 in-game day after Wave 15 of Pumpkin Moon",
        "time": "All day (Oct 20 – Nov 3 or post-Pumpkin Moon Wave 15)",
        "prereq": "None (seasonal date or Pumpkin Moon Wave 15)",
        "duration": "Seasonal window (or 1 in-game day)",
        "summonItems": ["Pumpkin Moon Medallion"],
        "bosses": [],
        "envKeywords": ["halloween"],
        "extraLootItems": ["Goodie Bag", "Bloody Machete", "Bladed Glove", "Pumpkin"],
        "triggers": [
            "Automatically active between October 20 and November 3 based on your device clock.",
            "Can be triggered anytime for 1 in-game day by reaching Wave 15 of the Pumpkin Moon.",
            "All enemies have a 1.25% chance to drop Goodie Bags (vanity & pets); Pumpkins grow naturally on grass; NPCs sell Halloween costumes."
        ],
        "waves": [],
    },
    {
        "name": "Christmas", "order": 19, "tier": "Seasonal", "hm": 0, "img": "Present.png",
        "shortTrigger": "Active Dec 15 – Dec 31, or for 1 in-game day after Wave 15 of Frost Moon",
        "time": "All day (Dec 15 – Dec 31 or post-Frost Moon Wave 15)",
        "prereq": "None (seasonal date or Frost Moon Wave 15)",
        "duration": "Seasonal window (or 1 in-game day)",
        "summonItems": ["Naughty Present"],
        "bosses": [],
        "envKeywords": ["christmas"],
        "extraLootItems": ["Present", "Snow Globe", "Candy Cane Sword", "Fruitcake Chakram", "Hand Warmer", "Red Ryder"],
        "triggers": [
            "Automatically active between December 15 and December 31 based on your device clock.",
            "Can be triggered anytime for 1 in-game day by reaching Wave 15 of the Frost Moon.",
            "All enemies have a 7.69% (1/13) chance to drop Presents (contains Snow Globe in Hardmode, weapons, and vanity); unlocks Santa Claus after Frost Legion."
        ],
        "waves": [],
    },
]

BEST_MODIFIERS = [
    {
        "id": "melee", "label": "Melee (Swords & Whips)", "pool": "melee", "accent": "var(--c-melee)",
        "best": "Legendary", "alt": "Godly",
        "summary": "+15% DMG · +10% Spd · +5% Crit · +10% Size · +15% KB",
        "note": "Best for broadswords, shortswords, whips, and Terrarian. Weapons without size (yo-yos, spears, boomerangs, flails) max out at Godly or Demonic."
    },
    {
        "id": "ranged", "label": "Ranged (Bows & Guns)", "pool": "ranged", "accent": "var(--c-ranged)",
        "best": "Unreal", "alt": "Demonic / Rapid",
        "summary": "+15% DMG · +10% Spd · +5% Crit · +10% Vel · +15% KB",
        "note": "Best for almost all bows, guns, and launchers. Weapons with zero knockback (e.g. Dart Pistol, Chain Gun) use Demonic or Rapid instead."
    },
    {
        "id": "magic", "label": "Magic Weapons", "pool": "magic", "accent": "var(--c-magic)",
        "best": "Mythical", "alt": "Demonic / Masterful",
        "summary": "+15% DMG · +10% Spd · +5% Crit · -10% Mana · +15% KB",
        "note": "Best for staves, spell tomes, and magic guns. Zero-knockback channeled weapons (e.g. Last Prism) max out at Demonic or Mystic."
    },
    {
        "id": "summon", "label": "Summon (Minions & Sentries)", "pool": "universal", "accent": "var(--c-summon)",
        "best": "Ruthless", "alt": "Mythical",
        "summary": "+18% DMG · -10% KB (highest raw minion DPS)",
        "note": "Minions cannot crit and ignore weapon use speed, making Ruthless (+18% DMG) pure BiS. Use Legendary on Whips."
    },
    {
        "id": "tools", "label": "Pickaxes, Axes & Hammers", "pool": "melee", "accent": "var(--green)",
        "best": "Light", "alt": "Legendary",
        "summary": "+15% Speed · -10% Size (fastest mining speed)",
        "note": "Mining speed scales with Speed (not melee speed). Light is fastest for digging; drills & chainsaws cannot get speed modifiers (use Godly/Demonic)."
    },
    {
        "id": "accessory", "label": "Accessories (All Classes)", "pool": "accessory", "accent": "var(--c-acc)",
        "best": "Warding / Menacing", "alt": "Lucky / Violent / Quick",
        "summary": "+4 DEF (Warding) · +4% DMG (Menacing) · +4% Crit (Lucky)",
        "note": "Warding dominates Master/Expert survivability (+24–28 DEF across 6–7 slots). Menacing is universal DPS; Lucky excels with high crit; Violent for melee/whips."
    },
]

MODIFIERS = [
    # Accessory (19)
    {"name": "Warding", "pool": "accessory", "tier": 2, "val": "+44%", "bis": 1, "stats": {"def": 4}},
    {"name": "Armored", "pool": "accessory", "tier": 1, "val": "+32.25%", "stats": {"def": 3}},
    {"name": "Guarding", "pool": "accessory", "tier": 1, "val": "+21%", "stats": {"def": 2}},
    {"name": "Hard", "pool": "accessory", "tier": 1, "val": "+10.25%", "stats": {"def": 1}},
    {"name": "Menacing", "pool": "accessory", "tier": 2, "val": "+44%", "bis": 1, "stats": {"dmg": 4}},
    {"name": "Angry", "pool": "accessory", "tier": 1, "val": "+32.25%", "stats": {"dmg": 3}},
    {"name": "Spiked", "pool": "accessory", "tier": 1, "val": "+21%", "stats": {"dmg": 2}},
    {"name": "Jagged", "pool": "accessory", "tier": 1, "val": "+10.25%", "stats": {"dmg": 1}},
    {"name": "Lucky", "pool": "accessory", "tier": 2, "val": "+44%", "bis": 1, "stats": {"crit": 4}},
    {"name": "Precise", "pool": "accessory", "tier": 1, "val": "+21%", "stats": {"crit": 2}},
    {"name": "Violent", "pool": "accessory", "tier": 2, "val": "+44%", "bis": 1, "stats": {"aspd": 4}},
    {"name": "Intrepid", "pool": "accessory", "tier": 1, "val": "+32.25%", "stats": {"aspd": 3}},
    {"name": "Rash", "pool": "accessory", "tier": 1, "val": "+21%", "stats": {"aspd": 2}},
    {"name": "Wild", "pool": "accessory", "tier": 1, "val": "+10.25%", "stats": {"aspd": 1}},
    {"name": "Quick", "pool": "accessory", "tier": 2, "val": "+44%", "bis": 1, "stats": {"mspd": 4}},
    {"name": "Hasty", "pool": "accessory", "tier": 1, "val": "+32.25%", "stats": {"mspd": 3}},
    {"name": "Fleeting", "pool": "accessory", "tier": 1, "val": "+21%", "stats": {"mspd": 2}},
    {"name": "Brisk", "pool": "accessory", "tier": 1, "val": "+10.25%", "stats": {"mspd": 1}},
    {"name": "Arcane", "pool": "accessory", "tier": 1, "val": "+32.25%", "stats": {"maxMana": 20}},
    # Melee & Tools (16)
    {"name": "Legendary", "pool": "melee", "tier": 2, "val": "+209.85%", "bis": 1, "stats": {"dmg": 15, "spd": 10, "crit": 5, "size": 10, "kb": 15}},
    {"name": "Light", "pool": "melee", "tier": 0, "val": "+7.22%", "bis": 1, "stats": {"spd": 15, "size": -10}},
    {"name": "Savage", "pool": "melee", "tier": 2, "val": "+77.16%", "stats": {"dmg": 10, "size": 10, "kb": 10}},
    {"name": "Massive", "pool": "melee", "tier": 1, "val": "+39.24%", "stats": {"size": 18}},
    {"name": "Sharp", "pool": "melee", "tier": 1, "val": "+32.25%", "stats": {"dmg": 15}},
    {"name": "Dangerous", "pool": "melee", "tier": 1, "val": "+31.47%", "stats": {"dmg": 5, "crit": 2, "size": 5}},
    {"name": "Large", "pool": "melee", "tier": 1, "val": "+25.44%", "stats": {"size": 12}},
    {"name": "Pointy", "pool": "melee", "tier": 1, "val": "+21%", "stats": {"dmg": 10}},
    {"name": "Bulky", "pool": "melee", "tier": 1, "val": "+16.62%", "stats": {"dmg": 5, "spd": -15, "size": 10, "kb": 10}},
    {"name": "Heavy", "pool": "melee", "tier": 0, "val": "+7.16%", "stats": {"spd": -10, "kb": 15}},
    {"name": "Small", "pool": "melee", "tier": -1, "val": "-19%", "stats": {"size": -10}},
    {"name": "Dull", "pool": "melee", "tier": -1, "val": "-27.75%", "stats": {"dmg": -15}},
    {"name": "Tiny", "pool": "melee", "tier": -1, "val": "-32.76%", "stats": {"size": -18}},
    {"name": "Shameful", "pool": "melee", "tier": -2, "val": "-37.27%", "stats": {"dmg": -10, "size": 10, "kb": -20}},
    {"name": "Unhappy", "pool": "melee", "tier": -2, "val": "-46.86%", "stats": {"spd": -10, "size": -10, "kb": -10}},
    {"name": "Terrible", "pool": "melee", "tier": -2, "val": "-60.49%", "stats": {"dmg": -15, "size": -14, "kb": -15}},
    # Ranged (12)
    {"name": "Unreal", "pool": "ranged", "tier": 2, "val": "+209.85%", "bis": 1, "stats": {"dmg": 15, "spd": 10, "crit": 5, "vel": 10, "kb": 15}},
    {"name": "Deadly", "pool": "ranged", "tier": 2, "val": "+75.38%", "stats": {"dmg": 10, "spd": 5, "crit": 2, "vel": 5, "kb": 5}},
    {"name": "Rapid", "pool": "ranged", "tier": 2, "val": "+60.02%", "stats": {"spd": 15, "vel": 10}},
    {"name": "Hasty", "pool": "ranged", "tier": 2, "val": "+60.02%", "stats": {"spd": 10, "vel": 15}},
    {"name": "Staunch", "pool": "ranged", "tier": 2, "val": "+60.02%", "stats": {"dmg": 10, "kb": 15}},
    {"name": "Intimidating", "pool": "ranged", "tier": 2, "val": "+45.81%", "stats": {"vel": 5, "kb": 15}},
    {"name": "Sighted", "pool": "ranged", "tier": 1, "val": "+35.96%", "stats": {"dmg": 10, "crit": 3}},
    {"name": "Powerful", "pool": "ranged", "tier": 1, "val": "+11.45%", "stats": {"dmg": 15, "spd": -10, "crit": 1}},
    {"name": "Frenzying", "pool": "ranged", "tier": 0, "val": "-4.45%", "stats": {"dmg": -15, "spd": 15}},
    {"name": "Lethargic", "pool": "ranged", "tier": -2, "val": "-41.47%", "stats": {"spd": -15, "vel": -10}},
    {"name": "Awkward", "pool": "ranged", "tier": -2, "val": "-48.16%", "stats": {"spd": -10, "kb": -20}},
    {"name": "Awful", "pool": "ranged", "tier": -2, "val": "-52.60%", "stats": {"dmg": -15, "vel": -10, "kb": -10}},
    # Magic & Summon (12)
    {"name": "Mythical", "pool": "magic", "tier": 2, "val": "+209.85%", "bis": 1, "stats": {"dmg": 15, "spd": 10, "crit": 5, "mana": -10, "kb": 15}},
    {"name": "Masterful", "pool": "magic", "tier": 2, "val": "+92.63%", "stats": {"dmg": 15, "mana": -20, "kb": 5}},
    {"name": "Mystic", "pool": "magic", "tier": 2, "val": "+60.02%", "stats": {"dmg": 10, "mana": -15}},
    {"name": "Celestial", "pool": "magic", "tier": 1, "val": "+43.50%", "stats": {"dmg": 10, "spd": -10, "mana": -10, "kb": 10}},
    {"name": "Adept", "pool": "magic", "tier": 1, "val": "+32.25%", "stats": {"mana": -15}},
    {"name": "Taboo", "pool": "magic", "tier": 1, "val": "+18.59%", "stats": {"spd": 10, "mana": 10, "kb": 10}},
    {"name": "Manic", "pool": "magic", "tier": 1, "val": "+18.59%", "stats": {"dmg": -10, "spd": 10, "mana": -10}},
    {"name": "Furious", "pool": "magic", "tier": 1, "val": "+11.94%", "stats": {"dmg": 15, "mana": 20, "kb": 15}},
    {"name": "Intense", "pool": "magic", "tier": -1, "val": "-12.58%", "stats": {"dmg": 10, "mana": 15}},
    {"name": "Inept", "pool": "magic", "tier": -1, "val": "-19%", "stats": {"mana": 10}},
    {"name": "Deranged", "pool": "magic", "tier": -1, "val": "-34.39%", "stats": {"dmg": -10, "kb": -10}},
    {"name": "Ignorant", "pool": "magic", "tier": -2, "val": "-48.16%", "stats": {"dmg": -10, "mana": 20}},
    # Universal — All Weapons (14)
    {"name": "Ruthless", "pool": "universal", "tier": 1, "val": "+12.78%", "bis": 1, "stats": {"dmg": 18, "kb": -10}},
    {"name": "Godly", "pool": "universal", "tier": 2, "val": "+111.63%", "bis": 1, "stats": {"dmg": 15, "crit": 5, "kb": 15}},
    {"name": "Superior", "pool": "universal", "tier": 2, "val": "+64.51%", "stats": {"dmg": 10, "crit": 3, "kb": 10}},
    {"name": "Demonic", "pool": "universal", "tier": 2, "val": "+60.02%", "bis": 1, "stats": {"dmg": 15, "crit": 5}},
    {"name": "Unpleasant", "pool": "universal", "tier": 2, "val": "+45.81%", "stats": {"dmg": 5, "kb": 15}},
    {"name": "Forceful", "pool": "universal", "tier": 1, "val": "+32.25%", "stats": {"kb": 15}},
    {"name": "Strong", "pool": "universal", "tier": 1, "val": "+32.25%", "stats": {"kb": 15}},
    {"name": "Hurtful", "pool": "universal", "tier": 1, "val": "+21%", "stats": {"dmg": 10}},
    {"name": "Zealous", "pool": "universal", "tier": 1, "val": "+21%", "stats": {"crit": 5}},
    {"name": "Keen", "pool": "universal", "tier": 1, "val": "+12.36%", "stats": {"crit": 3}},
    {"name": "Damaged", "pool": "universal", "tier": -1, "val": "-27.75%", "stats": {"dmg": -15}},
    {"name": "Weak", "pool": "universal", "tier": -2, "val": "-36%", "stats": {"kb": -20}},
    {"name": "Shoddy", "pool": "universal", "tier": -2, "val": "-41.47%", "stats": {"dmg": -10, "kb": -15}},
    {"name": "Broken", "pool": "universal", "tier": -2, "val": "-68.64%", "stats": {"dmg": -30, "kb": -20}},
    # Common — Melee, Ranged, Magic & Tools (10)
    {"name": "Deadly", "pool": "common", "tier": 2, "val": "+46.41%", "stats": {"dmg": 10, "spd": 10}},
    {"name": "Murderous", "pool": "common", "tier": 2, "val": "+44.54%", "stats": {"dmg": 7, "spd": 6, "crit": 3}},
    {"name": "Agile", "pool": "common", "tier": 1, "val": "+35.96%", "stats": {"spd": 10, "crit": 3}},
    {"name": "Quick", "pool": "common", "tier": 1, "val": "+21%", "stats": {"spd": 10}},
    {"name": "Nasty", "pool": "common", "tier": 1, "val": "+16.87%", "stats": {"dmg": 5, "spd": 10, "crit": 2, "kb": -10}},
    {"name": "Nimble", "pool": "common", "tier": 1, "val": "+10.25%", "stats": {"spd": 5}},
    {"name": "Lazy", "pool": "common", "tier": -1, "val": "-15.36%", "stats": {"spd": -8}},
    {"name": "Slow", "pool": "common", "tier": -1, "val": "-27.75%", "stats": {"spd": -15}},
    {"name": "Sluggish", "pool": "common", "tier": -2, "val": "-36%", "stats": {"spd": -20}},
    {"name": "Annoying", "pool": "common", "tier": -2, "val": "-53.76%", "stats": {"dmg": -20, "spd": -15}},
]

# Curated Buffs, Debuffs, Flask Imbues & Arena Station Buffs
# Every sprite reuses a verified item sprite from data/terraria-data.js for 100% HTTP 200 reliability.
BUFFS = [
    # --- Combat Debuffs (24) ---
    {
        "name": "Ichor", "order": 1, "kind": "Debuff", "hm": 1, "img": "Ichor.png",
        "shortEffect": "-15 Defense on affected targets",
        "effect": "Reduces target Defense by 15 (adds +7–8 damage per hit to every weapon, minion, and projectile).",
        "duration": "10–20 sec (varies by source)",
        "stacking": "Stacks with Betsy's Curse (-40 DEF) for -55 total Defense.",
        "bossImmunities": ["The Destroyer"],
        "extraItems": ["Golden Shower", "Bladetongue", "Ichor Arrow", "Ichor Bullet", "Ichor Dart", "Flask of Ichor"],
    },
    {
        "name": "Betsy's Curse", "order": 2, "kind": "Debuff", "hm": 1, "img": "Betsy's_Wrath.png",
        "shortEffect": "-40 Defense on affected targets (strongest defense shred)",
        "effect": "Reduces target Defense by 40 (adds +20 damage per hit). Strongest single defense reduction in Terraria.",
        "duration": "10 sec",
        "stacking": "Stacks with Ichor (-15 DEF) for -55 total Defense.",
        "bossImmunities": ["The Destroyer"],
        "extraItems": ["Betsy's Wrath"],
    },
    {
        "name": "Daybroken", "order": 3, "kind": "Debuff", "hm": 1, "img": "Daybreak.png",
        "shortEffect": "25 DPS per spear stuck (up to 8 stacks = 200 DPS)",
        "effect": "Deals 25 damage per second per stack on enemies (Daybreak stacks up to 8 spears = 200 DPS; Solar Eruption deals 100 DPS).",
        "duration": "5 sec",
        "stacking": "Stacks with all fire, poison, and defense debuffs.",
        "bossImmunities": ["The Destroyer"],
        "extraItems": ["Daybreak", "Solar Eruption"],
    },
    {
        "name": "Acid Venom", "order": 4, "kind": "Debuff", "hm": 1, "img": "Vial_of_Venom.png",
        "shortEffect": "30 DPS on enemies (blocks health regen)",
        "effect": "Deals 30 damage per second to enemies (15 DPS to players) and halts natural life regeneration.",
        "duration": "5–30 sec",
        "stacking": "Stacks with On Fire!, Hellfire, Frostbite, Cursed Inferno, and Shadowflame.",
        "bossImmunities": ["The Destroyer", "Skeletron Prime", "Queen Slime"],
        "extraItems": ["Flask of Venom", "Venom Arrow", "Venom Bullet", "Venom Staff", "Spider Staff", "Queen Spider Staff"],
    },
    {
        "name": "Cursed Inferno", "order": 5, "kind": "Debuff", "hm": 1, "img": "Cursed_Flame.png",
        "shortEffect": "24 DPS on enemies (works underwater)",
        "effect": "Deals 24 damage per second to enemies (12 DPS to players) and cannot be extinguished by water.",
        "duration": "7–20 sec",
        "stacking": "Stacks with Ichor, Acid Venom, Frostbite, and Shadowflame.",
        "bossImmunities": ["The Destroyer", "Spazmatism"],
        "extraItems": ["Cursed Flames", "Clinger Staff", "Cursed Arrow", "Cursed Bullet", "Cursed Dart", "Flask of Cursed Flames"],
    },
    {
        "name": "Frostbite", "order": 6, "kind": "Debuff", "hm": 1, "img": "Frost_Core.png",
        "shortEffect": "25 DPS on enemies (Hardmode upgrade to Frostburn)",
        "effect": "Deals 25 damage per second to enemies; inflicted by Frost Armor and Hardmode ice weapons.",
        "duration": "5–15 sec",
        "stacking": "Stacks with On Fire!, Hellfire, Cursed Inferno, Acid Venom, and Shadowflame.",
        "bossImmunities": ["The Destroyer", "Ice Queen", "Deerclops"],
        "extraItems": ["Amarok", "Cool Whip", "Elf Melter", "Frost Breastplate", "Flower of Frost"],
    },
    {
        "name": "Hellfire", "order": 7, "kind": "Debuff", "hm": 0, "img": "Hellstone_Bar.png",
        "shortEffect": "15 DPS on enemies (upgraded On Fire!)",
        "effect": "Deals 15 damage per second to enemies (nearly 4× stronger than On Fire!).",
        "duration": "4–10 sec",
        "stacking": "Stacks with Frostburn, Frostbite, Poisoned, Acid Venom, and Shadowflame.",
        "bossImmunities": ["Wall of Flesh", "The Destroyer", "Betsy"],
        "extraItems": ["Firecracker", "Volcano", "Molten Fury", "Brand of the Inferno", "Flameburst Cane"],
    },
    {
        "name": "Shadowflame", "order": 8, "kind": "Debuff", "hm": 1, "img": "Shadowflame_Knife.png",
        "shortEffect": "15 DPS on enemies",
        "effect": "Deals 15 damage per second to enemies with dark purple flames.",
        "duration": "3–10 sec",
        "stacking": "Stacks with all fire, frost, venom, and defense debuffs.",
        "bossImmunities": ["The Destroyer"],
        "extraItems": ["Shadowflame Knife", "Shadowflame Bow", "Shadowflame Hex Doll", "Dark Lance"],
    },
    {
        "name": "Frostburn", "order": 9, "kind": "Debuff", "hm": 0, "img": "Ice_Torch.png",
        "shortEffect": "8 DPS on enemies (Pre-HM frost DoT)",
        "effect": "Deals 8 damage per second to enemies (twice as strong as On Fire!).",
        "duration": "4–10 sec",
        "stacking": "Stacks with On Fire! and Poisoned in Pre-Hardmode.",
        "bossImmunities": ["The Destroyer", "Deerclops", "Ice Queen"],
        "extraItems": ["Ice Boomerang", "Wand of Frosting", "Frostburn Arrow", "Ice Blade"],
    },
    {
        "name": "Poisoned", "order": 10, "kind": "Debuff", "hm": 0, "img": "Stinger.png",
        "shortEffect": "6 DPS on enemies (blocks health regen)",
        "effect": "Deals 6 damage per second to enemies (2 DPS to players) and stops health regeneration.",
        "duration": "5–15 sec",
        "stacking": "Stacks with On Fire!, Frostburn, and Hellfire.",
        "bossImmunities": ["Queen Bee", "Plantera", "The Destroyer", "Skeletron Prime", "Golem"],
        "extraItems": ["Blade of Grass", "Hornet Staff", "Flask of Poison", "Poisoned Knife", "Thorn Chakram"],
    },
    {
        "name": "On Fire!", "order": 11, "kind": "Debuff", "hm": 0, "img": "Torch.png",
        "shortEffect": "4 DPS on enemies",
        "effect": "Deals 4 damage per second to enemies and prevents natural life regeneration.",
        "duration": "3–10 sec",
        "stacking": "Stacks with Frostburn, Poisoned, and Shadowflame.",
        "bossImmunities": ["Wall of Flesh", "The Destroyer", "Betsy"],
        "extraItems": ["Flaming Arrow", "Wand of Sparking", "Flask of Fire", "Cascade", "Flamarang"],
    },
    {
        "name": "Blood Butchered", "order": 12, "kind": "Debuff", "hm": 0, "img": "Blood_Butcherer.png",
        "shortEffect": "4 DPS per stack (up to 5 stacks = 20 DPS)",
        "effect": "Inflicted by Blood Butcherer; deals 4 damage per second per stack, stacking up to 5 times for 20 DPS.",
        "duration": "9 sec",
        "stacking": "Stacks up to 5× with itself and alongside other DoTs.",
        "bossImmunities": ["The Destroyer"],
        "extraItems": ["Blood Butcherer"],
    },
    {
        "name": "Celled", "order": 13, "kind": "Debuff", "hm": 1, "img": "Stardust_Cell_Staff.png",
        "shortEffect": "10 DPS per mini-cell (up to 10 stacks = 100 DPS)",
        "effect": "Mini Stardust Cells latch onto enemies and deal 10 damage per second each, stacking up to 10 times (100 DPS).",
        "duration": "5 sec",
        "stacking": "Stacks up to 10× with itself and with all other debuffs.",
        "bossImmunities": [],
        "extraItems": ["Stardust Cell Staff"],
    },
    {
        "name": "Penetrated", "order": 14, "kind": "Debuff", "hm": 0, "img": "Bone_Javelin.png",
        "shortEffect": "3 DPS per javelin stuck (up to 6 stacks = 18 DPS)",
        "effect": "Bone Javelins stick into enemies and deal 3 damage per second each, up to 6 stacks (18 DPS).",
        "duration": "15 sec",
        "stacking": "Stacks up to 6×.",
        "bossImmunities": ["The Destroyer"],
        "extraItems": ["Bone Javelin"],
    },
    {
        "name": "Confused", "order": 15, "kind": "Debuff", "hm": 0, "img": "Brain_of_Confusion.png",
        "shortEffect": "Reverses enemy movement direction (makes enemies flee)",
        "effect": "Causes non-immune enemies to reverse direction and run away from the player.",
        "duration": "2–5 sec",
        "stacking": "Pure crowd-control; most bosses are immune.",
        "bossImmunities": ["Eye of Cthulhu", "Eater of Worlds", "Wall of Flesh", "The Destroyer", "Plantera", "Golem", "Moon Lord"],
        "extraItems": ["Brain of Confusion", "Flask of Nanites", "Bee Keeper", "Nano Bullet"],
    },
    {
        "name": "Midas", "order": 16, "kind": "Debuff", "hm": 1, "img": "Flask_of_Gold.png",
        "shortEffect": "+10% to +49% more coins dropped on kill",
        "effect": "Affected enemies sparkle gold and drop 10%–49% more coins upon death.",
        "duration": "2 sec",
        "stacking": "Stacks with Lucky Coin / Greedy Ring coin drops.",
        "bossImmunities": [],
        "extraItems": ["Flask of Gold", "Golden Bullet"],
    },
    {
        "name": "Bleeding", "order": 17, "kind": "Debuff", "hm": 0, "img": "Adhesive_Bandage.png",
        "shortEffect": "Prevents natural life regeneration",
        "effect": "Stops natural health regeneration on players; negated by Adhesive Bandage / Medicated Bandage / Ankh Shield.",
        "duration": "10–30 sec",
        "stacking": "Standard enemy-inflicted status.",
        "bossImmunities": [],
        "extraItems": ["Bloody Machete", "Harpoon"],
    },
    {
        "name": "Broken Armor", "order": 18, "kind": "Debuff", "hm": 0, "img": "Armor_Polish.png",
        "shortEffect": "Halves Defense (-50% DEF) on players",
        "effect": "Cuts Defense in half on affected players; negated by Armor Polish / Armor Bracing / Ankh Shield.",
        "duration": "2 min (on players)",
        "stacking": "Negated by Ankh Shield.",
        "bossImmunities": [],
        "extraItems": ["Paladin's Hammer"],
    },
    {
        "name": "Hemorrhage", "order": 19, "kind": "Debuff", "hm": 1, "img": "Piranha_Gun.png",
        "shortEffect": "Heavy bleeding DoT from latching/bleed hits",
        "effect": "Deals continuous bleed damage over time to struck targets.",
        "duration": "5 sec",
        "stacking": "Stacks with standard DoT debuffs.",
        "bossImmunities": [],
        "extraItems": ["Piranha Gun", "Possessed Hatchet"],
    },
    {
        "name": "Slime", "order": 20, "kind": "Debuff", "hm": 0, "img": "Slime_Gun.png",
        "shortEffect": "Coats target in cosmetic blue slime",
        "effect": "Cosmetic debuff that drips blue slime particles; deals no damage.",
        "duration": "30 sec",
        "stacking": "Cosmetic only.",
        "bossImmunities": [],
        "extraItems": ["Slime Gun"],
    },
    {
        "name": "Spored", "order": 21, "kind": "Debuff", "hm": 1, "img": "Chlorophyte_Saber.png",
        "shortEffect": "Spore damage over time",
        "effect": "Applies toxic jungle spore damage over time to struck enemies.",
        "duration": "4 sec",
        "stacking": "Stacks with Poisoned and Acid Venom.",
        "bossImmunities": [],
        "extraItems": ["Chlorophyte Saber"],
    },
    {
        "name": "Stinky", "order": 22, "kind": "Debuff", "hm": 0, "img": "Stink_Potion.png",
        "shortEffect": "Green stink cloud (cosmetic)",
        "effect": "Cosmetic green odor particles around the target; deals no damage.",
        "duration": "30 sec",
        "stacking": "Cosmetic only.",
        "bossImmunities": [],
        "extraItems": ["Flymeal", "Stink Potion"],
    },
    {
        "name": "Tipsy", "order": 23, "kind": "Debuff", "hm": 0, "img": "Ale.png",
        "shortEffect": "+10% Melee DMG, +10% Melee Spd, +2% Melee Crit, -4 DEF",
        "effect": "Granted by Ale or Sake: +10% melee damage, +10% melee speed, +2% melee crit chance, and -4 Defense.",
        "duration": "2–4 min",
        "stacking": "Counts as a debuff so it cannot be right-click canceled, but is a huge melee DPS buff.",
        "bossImmunities": [],
        "extraItems": ["Ale", "Sake", "Ale Tosser"],
    },
    {
        "name": "Zapped", "order": 24, "kind": "Debuff", "hm": 1, "img": "Electrosphere_Launcher.png",
        "shortEffect": "Electric shock DoT on enemies",
        "effect": "Deals electric shock damage over time to struck targets.",
        "duration": "4 sec",
        "stacking": "Stacks with fire and defense debuffs.",
        "bossImmunities": [],
        "extraItems": [],
    },
    # --- Weapon Imbue Flasks (8) ---
    {
        "name": "Weapon Imbue: Ichor", "order": 25, "kind": "Flask", "hm": 1, "img": "Flask_of_Ichor.png",
        "shortEffect": "Melee & Whips inflict Ichor (-15 DEF) for 20 min",
        "effect": "All Melee weapons and Whips inflict the Ichor debuff (-15 Defense) on hit. Persists through death.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time. Best general Flask for Melee and Summoner (Whips).",
        "bossImmunities": [],
        "extraItems": ["Flask of Ichor"],
    },
    {
        "name": "Weapon Imbue: Cursed Flames", "order": 26, "kind": "Flask", "hm": 1, "img": "Flask_of_Cursed_Flames.png",
        "shortEffect": "Melee & Whips inflict Cursed Inferno (24 DPS) for 20 min",
        "effect": "All Melee weapons and Whips inflict Cursed Inferno (24 DPS, works underwater). Persists through death.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time. Strong Corruption alternative to Ichor.",
        "bossImmunities": [],
        "extraItems": ["Flask of Cursed Flames"],
    },
    {
        "name": "Weapon Imbue: Potent Venom", "order": 27, "kind": "Flask", "hm": 1, "img": "Flask_of_Venom.png",
        "shortEffect": "Melee & Whips inflict Acid Venom (30 DPS) for 20 min",
        "effect": "All Melee weapons and Whips inflict Acid Venom (30 DPS). Unlocked post-Plantera via Witch Doctor.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time. Highest raw DoT flask.",
        "bossImmunities": [],
        "extraItems": ["Flask of Venom"],
    },
    {
        "name": "Weapon Imbue: Fire", "order": 28, "kind": "Flask", "hm": 0, "img": "Flask_of_Fire.png",
        "shortEffect": "Melee & Whips inflict On Fire! (4 DPS) for 20 min",
        "effect": "All Melee weapons and Whips inflict On Fire! (4 DPS) and emit light particles. Available Pre-Hardmode.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time.",
        "bossImmunities": [],
        "extraItems": ["Flask of Fire"],
    },
    {
        "name": "Weapon Imbue: Poison", "order": 29, "kind": "Flask", "hm": 0, "img": "Flask_of_Poison.png",
        "shortEffect": "Melee & Whips inflict Poisoned (6 DPS) for 20 min",
        "effect": "All Melee weapons and Whips inflict Poisoned (6 DPS). Strongest Pre-Hardmode damage flask.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time.",
        "bossImmunities": [],
        "extraItems": ["Flask of Poison"],
    },
    {
        "name": "Weapon Imbue: Gold", "order": 30, "kind": "Flask", "hm": 1, "img": "Flask_of_Gold.png",
        "shortEffect": "Melee & Whips inflict Midas (+10–49% coins) for 20 min",
        "effect": "All Melee weapons and Whips inflict Midas, making killed enemies drop 10%–49% more coins.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time. Best for AFK money farms.",
        "bossImmunities": [],
        "extraItems": ["Flask of Gold"],
    },
    {
        "name": "Weapon Imbue: Nanites", "order": 31, "kind": "Flask", "hm": 1, "img": "Flask_of_Nanites.png",
        "shortEffect": "Melee & Whips confuse enemies for 20 min",
        "effect": "All Melee weapons and Whips inflict Confused on non-immune enemies.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time.",
        "bossImmunities": [],
        "extraItems": ["Flask of Nanites"],
    },
    {
        "name": "Weapon Imbue: Confetti", "order": 32, "kind": "Flask", "hm": 0, "img": "Flask_of_Party.png",
        "shortEffect": "Melee & Whips burst with confetti (cosmetic)",
        "effect": "Cosmetic burst of colorful confetti on every Melee or Whip hit.",
        "duration": "20 min (persists on death)",
        "stacking": "Only 1 Weapon Imbue active at a time.",
        "bossImmunities": [],
        "extraItems": ["Flask of Party"],
    },
    # --- Food & Core Combat Potion Buffs (33) ---
    {
        "name": "Exquisitely Stuffed", "order": 33, "kind": "Buff", "hm": 0, "img": "Golden_Delight.png",
        "shortEffect": "+4 DEF, +10% DMG, +4% Crit, +10% Melee Spd, +40% Move Spd, +15% Mining Spd",
        "effect": "Tier 3 Food buff: +4 Defense, +10% all damage, +4% crit chance, +10% melee speed, +40% movement speed, +15% mining speed, +1.0 minion knockback, and restores full Expert/Master life regen.",
        "duration": "4–48 min (varies by food)",
        "stacking": "Replaces Well Fed and Plenty Satisfied. Mandatory in Expert/Master Mode.",
        "bossImmunities": [],
        "extraItems": ["Golden Delight", "Apple Pie", "Bacon", "Burger", "Pizza", "Steak"],
    },
    {
        "name": "Plenty Satisfied", "order": 34, "kind": "Buff", "hm": 0, "img": "Pumpkin_Pie.png",
        "shortEffect": "+3 DEF, +7.5% DMG, +3% Crit, +7.5% Melee Spd, +30% Move Spd, +10% Mining Spd",
        "effect": "Tier 2 Food buff: +3 Defense, +7.5% all damage, +3% crit chance, +7.5% melee speed, +30% movement speed, +10% mining speed, +0.75 minion knockback.",
        "duration": "5–10 min",
        "stacking": "Pumpkin Pie is the easiest infinite source (10 Pumpkins at Furnace).",
        "bossImmunities": [],
        "extraItems": ["Pumpkin Pie", "Bowl of Soup", "Sashimi", "Banana Split"],
    },
    {
        "name": "Well Fed", "order": 35, "kind": "Buff", "hm": 0, "img": "Cooked_Fish.png",
        "shortEffect": "+2 DEF, +5% DMG, +2% Crit, +5% Melee Spd, +20% Move Spd, +5% Mining Spd",
        "effect": "Tier 1 Food buff: +2 Defense, +5% all damage, +2% crit chance, +5% melee speed, +20% movement speed, +5% mining speed, +0.5 minion knockback.",
        "duration": "4–10 min",
        "stacking": "Upgraded by Plenty Satisfied and Exquisitely Stuffed.",
        "bossImmunities": [],
        "extraItems": ["Cooked Fish", "Apple", "Marshmallow", "Cooked Marshmallow"],
    },
    {
        "name": "Ironskin", "order": 36, "kind": "Buff", "hm": 0, "img": "Ironskin_Potion.png",
        "shortEffect": "+8 Defense for 8 min",
        "effect": "Increases Defense by 8 for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Endurance, Bast Defense, Food, and armor.",
        "bossImmunities": [],
        "extraItems": ["Ironskin Potion"],
    },
    {
        "name": "Regeneration", "order": 37, "kind": "Buff", "hm": 0, "img": "Regeneration_Potion.png",
        "shortEffect": "+2 HP/sec life regeneration for 8 min",
        "effect": "Increases life regeneration by +2 HP per second for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Cozy Fire, Heart Lamp, Honey, and Band of Regeneration.",
        "bossImmunities": [],
        "extraItems": ["Regeneration Potion"],
    },
    {
        "name": "Swiftness", "order": 38, "kind": "Buff", "hm": 0, "img": "Swiftness_Potion.png",
        "shortEffect": "+25% movement speed for 8 min",
        "effect": "Increases movement speed by 25% for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Hermes/Terraspark Boots, Food, and Happy!.",
        "bossImmunities": [],
        "extraItems": ["Swiftness Potion"],
    },
    {
        "name": "Endurance", "order": 39, "kind": "Buff", "hm": 0, "img": "Endurance_Potion.png",
        "shortEffect": "-10% damage taken for 4 min",
        "effect": "Reduces all incoming damage by 10% after defense calculation.",
        "duration": "4 min",
        "stacking": "Stacks with Worm Scarf (-17%) and Frozen Shield (-25%).",
        "bossImmunities": [],
        "extraItems": ["Endurance Potion"],
    },
    {
        "name": "Lifeforce", "order": 40, "kind": "Buff", "hm": 1, "img": "Lifeforce_Potion.png",
        "shortEffect": "+20% Max Health (up to 600 HP) for 8 min",
        "effect": "Increases maximum health by 20% (400 → 480 HP, 500 → 600 HP) for 8 minutes.",
        "duration": "8 min",
        "stacking": "Essential for late-Hardmode bosses (Plantera through Moon Lord).",
        "bossImmunities": [],
        "extraItems": ["Lifeforce Potion"],
    },
    {
        "name": "Wrath", "order": 41, "kind": "Buff", "hm": 0, "img": "Wrath_Potion.png",
        "shortEffect": "+10% all damage for 4 min",
        "effect": "Increases all damage (Melee, Ranged, Magic, Summon) by 10% for 4 minutes.",
        "duration": "4 min",
        "stacking": "Stacks with Rage Potion (+10% Crit) and Food.",
        "bossImmunities": [],
        "extraItems": ["Wrath Potion"],
    },
    {
        "name": "Rage", "order": 42, "kind": "Buff", "hm": 0, "img": "Rage_Potion.png",
        "shortEffect": "+10% critical strike chance for 4 min",
        "effect": "Increases critical strike chance by 10% for 4 minutes.",
        "duration": "4 min",
        "stacking": "Stacks with Wrath Potion (+10% DMG) and Food.",
        "bossImmunities": [],
        "extraItems": ["Rage Potion"],
    },
    {
        "name": "Summoning", "order": 43, "kind": "Buff", "hm": 0, "img": "Summoning_Potion.png",
        "shortEffect": "+1 max minion slot for 8 min",
        "effect": "Increases your maximum number of active minions by 1 for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Bewitched (+1) and Summoner armor/accessories.",
        "bossImmunities": [],
        "extraItems": ["Summoning Potion"],
    },
    {
        "name": "Archery", "order": 44, "kind": "Buff", "hm": 0, "img": "Archery_Potion.png",
        "shortEffect": "+10% arrow damage & +20% arrow velocity for 8 min",
        "effect": "Increases arrow damage by 10% (multiplicative) and arrow speed by 20% for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Magic Quiver and Stalker's Quiver.",
        "bossImmunities": [],
        "extraItems": ["Archery Potion"],
    },
    {
        "name": "Ammo Reservation", "order": 45, "kind": "Buff", "hm": 0, "img": "Ammo_Reservation_Potion.png",
        "shortEffect": "20% chance to not consume ammo for 7 min",
        "effect": "Grants a 20% chance to not consume ammunition for 7 minutes.",
        "duration": "7 min",
        "stacking": "Stacks multiplicatively with Ammo Box (20%) and ranger armor.",
        "bossImmunities": [],
        "extraItems": ["Ammo Reservation Potion"],
    },
    {
        "name": "Magic Power", "order": 46, "kind": "Buff", "hm": 0, "img": "Magic_Power_Potion.png",
        "shortEffect": "+20% magic damage for 4 min",
        "effect": "Increases magic weapon damage by 20% for 4 minutes.",
        "duration": "4 min",
        "stacking": "Stacks with Wrath (+10% DMG) and Clairvoyance (+5% Magic DMG).",
        "bossImmunities": [],
        "extraItems": ["Magic Power Potion"],
    },
    {
        "name": "Mana Regeneration", "order": 47, "kind": "Buff", "hm": 0, "img": "Mana_Regeneration_Potion.png",
        "shortEffect": "Rapid mana regen even while moving for 8 min",
        "effect": "Greatly boosts mana regeneration rate and removes the standing-still requirement for 8 minutes.",
        "duration": "8 min",
        "stacking": "Best mage sustain potion — avoids Mana Sickness from Mana Potions.",
        "bossImmunities": [],
        "extraItems": ["Mana Regeneration Potion"],
    },
    {
        "name": "Inferno", "order": 48, "kind": "Buff", "hm": 0, "img": "Inferno_Potion.png",
        "shortEffect": "Ring of fire around player (20 DMG + On Fire!) for 4 min",
        "effect": "Surrounds the player with a ring of fire that damages nearby enemies (20 DMG) and inflicts On Fire!.",
        "duration": "4 min",
        "stacking": "Great for clearing small boss projectiles/minions.",
        "bossImmunities": [],
        "extraItems": ["Inferno Potion"],
    },
    {
        "name": "Thorns", "order": 49, "kind": "Buff", "hm": 0, "img": "Thorns_Potion.png",
        "shortEffect": "Reflects 100% contact damage back to attackers for 8 min",
        "effect": "Attackers take 100% of the contact damage they deal to you (before defense/DR).",
        "duration": "8 min",
        "stacking": "Stacks with Turtle Armor thorns.",
        "bossImmunities": [],
        "extraItems": ["Thorns Potion"],
    },
    {
        "name": "Heartreach", "order": 50, "kind": "Buff", "hm": 0, "img": "Heartreach_Potion.png",
        "shortEffect": "Greatly increases Heart pickup range for 8 min",
        "effect": "Pulls dropped Hearts toward the player from up to ~19 tiles away.",
        "duration": "8 min",
        "stacking": "Pairs with Heart Statues in boss arenas.",
        "bossImmunities": [],
        "extraItems": ["Heartreach Potion"],
    },
    {
        "name": "Warmth", "order": 51, "kind": "Buff", "hm": 0, "img": "Warmth_Potion.png",
        "shortEffect": "-30% damage from cold/ice sources for 15 min",
        "effect": "Reduces damage taken from cold-themed enemies and bosses (Deerclops, Frost Moon) by 30%.",
        "duration": "15 min",
        "stacking": "Huge survivability boost vs Deerclops and Ice Queen.",
        "bossImmunities": [],
        "extraItems": ["Warmth Potion"],
    },
    {
        "name": "Obsidian Skin", "order": 52, "kind": "Buff", "hm": 0, "img": "Obsidian_Skin_Potion.png",
        "shortEffect": "Complete immunity to Lava, Hellstone & Meteorite for 6 min",
        "effect": "Grants total immunity to Lava damage and burning blocks (Hellstone, Meteorite) for 6 minutes.",
        "duration": "6 min",
        "stacking": "Essential for mining Hellstone and fighting Wall of Flesh.",
        "bossImmunities": [],
        "extraItems": ["Obsidian Skin Potion"],
    },
    {
        "name": "Titan", "order": 53, "kind": "Buff", "hm": 0, "img": "Titan_Potion.png",
        "shortEffect": "+50% knockback for 8 min",
        "effect": "Increases weapon knockback by 50% for 8 minutes.",
        "duration": "8 min",
        "stacking": "Great for invasions and crowd control.",
        "bossImmunities": [],
        "extraItems": ["Titan Potion"],
    },
    {
        "name": "Featherfall", "order": 54, "kind": "Buff", "hm": 0, "img": "Featherfall_Potion.png",
        "shortEffect": "Slow descent & fall damage immunity (hold Up/Down) for 10 min",
        "effect": "Slows falling speed and prevents fall damage; hold Up to fall slower or Down to fall at normal speed.",
        "duration": "10 min",
        "stacking": "Budget wings alternative in Pre-Hardmode.",
        "bossImmunities": [],
        "extraItems": ["Featherfall Potion"],
    },
    {
        "name": "Gravitation", "order": 55, "kind": "Buff", "hm": 0, "img": "Gravitation_Potion.png",
        "shortEffect": "Press Up to flip gravity (3 min)",
        "effect": "Allows flipping gravity by pressing Up to explore Floating Islands or dodge boss attacks.",
        "duration": "3 min",
        "stacking": "Best early-game way to find Skyware Chests and Starfury.",
        "bossImmunities": [],
        "extraItems": ["Gravitation Potion"],
    },
    {
        "name": "Spelunker", "order": 56, "kind": "Buff", "hm": 0, "img": "Spelunker_Potion.png",
        "shortEffect": "Highlights all ores, chests, Life Crystals & Pots for 5 min",
        "effect": "Makes all ores, gems, chests, Life Crystals, Life Fruit, and pots glow brightly through solid blocks.",
        "duration": "5 min",
        "stacking": "Essential for mining Hardmode ores and Chlorophyte.",
        "bossImmunities": [],
        "extraItems": ["Spelunker Potion"],
    },
    {
        "name": "Hunter", "order": 57, "kind": "Buff", "hm": 0, "img": "Hunter_Potion.png",
        "shortEffect": "Highlights all enemies & NPCs through walls for 8 min",
        "effect": "Renders enemies in bright red and friendly NPCs/critters in green even in darkness or through blocks.",
        "duration": "8 min",
        "stacking": "Spots Mimics and bound NPCs instantly.",
        "bossImmunities": [],
        "extraItems": ["Hunter Potion"],
    },
    {
        "name": "Dangersense", "order": 58, "kind": "Buff", "hm": 0, "img": "Dangersense_Potion.png",
        "shortEffect": "Highlights traps, wires, boulders, spikes & thin ice for 10 min",
        "effect": "Highlights pressure plates, Dart Traps, Explosives, Boulders, Cobwebs, and Cracked Dungeon Bricks in red.",
        "duration": "10 min",
        "stacking": "Lifesaver in Underground caves, Dungeon, and Jungle Temple.",
        "bossImmunities": [],
        "extraItems": ["Dangersense Potion"],
    },
    {
        "name": "Mining", "order": 59, "kind": "Buff", "hm": 0, "img": "Mining_Potion.png",
        "shortEffect": "+25% mining speed for 10 min",
        "effect": "Increases pickaxe mining speed by 25% for 10 minutes.",
        "duration": "10 min",
        "stacking": "Stacks with Ancient Chisel (+25%), Mining Armor (+30%), and Food (cap 70%).",
        "bossImmunities": [],
        "extraItems": ["Mining Potion"],
    },
    {
        "name": "Builder", "order": 60, "kind": "Buff", "hm": 0, "img": "Builder_Potion.png",
        "shortEffect": "+25% placement speed & +1 block reach for 45 min",
        "effect": "Increases tile and wall placement speed by 25% and extends placement reach by +1 tile for 45 minutes.",
        "duration": "45 min",
        "stacking": "Stacks with Brick Layer and Hand of Creation.",
        "bossImmunities": [],
        "extraItems": ["Builder Potion"],
    },
    {
        "name": "Battle", "order": 61, "kind": "Buff", "hm": 0, "img": "Battle_Potion.png",
        "shortEffect": "+100% enemy spawn rate & max spawns for 7 min",
        "effect": "Doubles enemy spawn rate and maximum nearby enemies for 7 minutes.",
        "duration": "7 min",
        "stacking": "Stacks with Water Candle for rare drop farming (Rod of Discord, Biome Keys).",
        "bossImmunities": [],
        "extraItems": ["Battle Potion"],
    },
    {
        "name": "Calm", "order": 62, "kind": "Buff", "hm": 0, "img": "Calming_Potion.png",
        "shortEffect": "-17% enemy spawn rate & -20% max spawns for 8 min",
        "effect": "Reduces enemy spawn rates by 17% and max spawns by 20% for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Peace Candle and Sunflowers while building or fishing.",
        "bossImmunities": [],
        "extraItems": ["Calming Potion"],
    },
    {
        "name": "Fishing", "order": 63, "kind": "Buff", "hm": 0, "img": "Fishing_Potion.png",
        "shortEffect": "+15 Fishing Power for 8 min",
        "effect": "Increases Fishing Power by +15 for 8 minutes.",
        "duration": "8 min",
        "stacking": "Stacks with Angler Armor, Lavaproof Tackle Bag, and Crate/Sonar potions.",
        "bossImmunities": [],
        "extraItems": ["Fishing Potion"],
    },
    {
        "name": "Crate", "order": 64, "kind": "Buff", "hm": 0, "img": "Crate_Potion.png",
        "shortEffect": "Doubles Crate catch chance (10% → 25%) for 4 min",
        "effect": "Increases the base chance to reel in a Crate from 10% to 25% for 4 minutes.",
        "duration": "4 min",
        "stacking": "Essential for Biome Crate and Hardmode Ore farming.",
        "bossImmunities": [],
        "extraItems": ["Crate Potion"],
    },
    {
        "name": "Sonar", "order": 65, "kind": "Buff", "hm": 0, "img": "Sonar_Potion.png",
        "shortEffect": "Shows exact catch name above bobber before reeling (8 min)",
        "effect": "Displays the name of the hooked fish, crate, or item above your bobber so you can skip junk without wasting bait.",
        "duration": "8 min",
        "stacking": "Pairs with Crate Potion and Fishing Potion.",
        "bossImmunities": [],
        "extraItems": ["Sonar Potion"],
    },
    {
        "name": "Lucky", "order": 66, "kind": "Buff", "hm": 0, "img": "Greater_Luck_Potion.png",
        "shortEffect": "+0.1 / +0.2 / +0.3 Luck (improves drop rates & damage rolls)",
        "effect": "Increases player Luck (+0.1 Lesser, +0.2 Standard, +0.3 Greater), boosting rare drop chances and damage/crit rolls.",
        "duration": "5–15 min",
        "stacking": "Stacks with Garden Gnome, Biome Torches, and Coin Luck.",
        "bossImmunities": [],
        "extraItems": ["Lesser Luck Potion", "Luck Potion", "Greater Luck Potion"],
    },
    {
        "name": "Biome Sight", "order": 67, "kind": "Buff", "hm": 0, "img": "Biome_Sight_Potion.png",
        "shortEffect": "Highlights Corruption, Crimson & Hallow blocks for 5 min",
        "effect": "Glows all infected blocks (Purple = Corruption, Red = Crimson, Pink = Hallow) through darkness for 5 minutes.",
        "duration": "5 min",
        "stacking": "Best tool for 100% world purification with the Clentaminator.",
        "bossImmunities": [],
        "extraItems": ["Biome Sight Potion"],
    },
    # --- Combat / Whip / Accessory Procs (8) ---
    {
        "name": "Honey", "order": 68, "kind": "Buff", "hm": 0, "img": "Honey_Bucket.png",
        "shortEffect": "+1 HP/sec life regen & reduces DoT damage for 30 sec",
        "effect": "Standing in Honey grants +1 HP/sec life regeneration and cuts damage-over-time debuffs by 2 HP/sec for 30 seconds after leaving.",
        "duration": "30 sec after leaving Honey",
        "stacking": "Stacks with Regeneration Potion, Cozy Fire, and Heart Lamp.",
        "bossImmunities": [],
        "extraItems": ["Honey Bucket", "Honeycomb", "Sweetheart Necklace", "Bee Cloak"],
    },
    {
        "name": "Ice Barrier", "order": 69, "kind": "Buff", "hm": 1, "img": "Frozen_Shield.png",
        "shortEffect": "-25% damage taken when below 50% HP",
        "effect": "Automatically activates below 50% life when wearing Frozen Turtle Shell or Frozen Shield, reducing incoming damage by 25%.",
        "duration": "While below 50% HP",
        "stacking": "Stacks with Endurance Potion (-10%) and Worm Scarf (-17%).",
        "bossImmunities": [],
        "extraItems": ["Frozen Shield", "Frozen Turtle Shell"],
    },
    {
        "name": "Panic!", "order": 70, "kind": "Buff", "hm": 0, "img": "Panic_Necklace.png",
        "shortEffect": "+100% movement speed for 8 sec after taking damage",
        "effect": "Doubles movement speed for 8 seconds whenever you take damage.",
        "duration": "8 sec",
        "stacking": "Triggered by Panic Necklace / Sweetheart Necklace.",
        "bossImmunities": [],
        "extraItems": ["Panic Necklace", "Sweetheart Necklace"],
    },
    {
        "name": "Jungle's Fury", "order": 71, "kind": "Buff", "hm": 0, "img": "Snapthorn.png",
        "shortEffect": "+12% melee/whip attack speed for 3 sec (Snapthorn)",
        "effect": "Granted on Snapthorn hits: +12% melee/whip speed for 3 seconds. Used for whip-stacking.",
        "duration": "3 sec",
        "stacking": "Stacks with Durendal's Blessing (+25%) and Harvest Time (+35%).",
        "bossImmunities": [],
        "extraItems": ["Snapthorn"],
    },
    {
        "name": "Durendal's Blessing", "order": 72, "kind": "Buff", "hm": 1, "img": "Durendal.png",
        "shortEffect": "+25% melee/whip attack speed for 3 sec (Durendal)",
        "effect": "Granted on Durendal hits: +25% melee/whip speed for 3 seconds. Core mid-Hardmode whip-stack buff.",
        "duration": "3 sec",
        "stacking": "Stacks with Harvest Time (+35%) and Jungle's Fury (+12%).",
        "bossImmunities": [],
        "extraItems": ["Durendal"],
    },
    {
        "name": "Harvest Time", "order": 73, "kind": "Buff", "hm": 1, "img": "Dark_Harvest.png",
        "shortEffect": "+35% melee/whip attack speed for 3 sec (Dark Harvest)",
        "effect": "Granted on Dark Harvest hits: +35% melee/whip speed for 3 seconds. Fastest whip-stacking buff.",
        "duration": "3 sec",
        "stacking": "Stacks with Durendal's Blessing (+25%) and Kaleidoscope tag.",
        "bossImmunities": [],
        "extraItems": ["Dark Harvest"],
    },
    {
        "name": "Striking Moment", "order": 74, "kind": "Buff", "hm": 1, "img": "Brand_of_the_Inferno.png",
        "shortEffect": "+400% damage on next melee hit after shield parry",
        "effect": "Parrying an attack with Brand of the Inferno or Sergeant United Shield grants +400% (5×) damage on your next melee strike.",
        "duration": "5 sec (or next melee hit)",
        "stacking": "Works with any melee weapon swap.",
        "bossImmunities": [],
        "extraItems": ["Brand of the Inferno", "Sergeant United Shield"],
    },
    {
        "name": "Werewolf", "order": 75, "kind": "Buff", "hm": 1, "img": "Celestial_Shell.png",
        "shortEffect": "Nighttime: +2% Crit, +5.1% Melee DMG/Spd, +3 DEF, +0.5 HP/s regen",
        "effect": "Active at night with Moon Charm / Moon Shell / Celestial Shell: +2% crit, +5.1% melee damage & speed, +3 DEF, +0.5 HP/s regen, +5% move speed & jump.",
        "duration": "All Night (7:30 PM – 4:30 AM)",
        "stacking": "Stacks with Celestial Stone's passive +10% all-stat bonus inside Celestial Shell.",
        "bossImmunities": [],
        "extraItems": ["Moon Charm", "Moon Shell", "Celestial Shell"],
    },
    # --- Arena Station Buffs (10) ---
    {
        "name": "Sharpened", "order": 76, "kind": "Station", "hm": 0, "img": "Sharpening_Station.png",
        "shortEffect": "+12 Armor Penetration for all Melee weapons",
        "effect": "Right-click a Sharpening Station: Melee attacks ignore 12 points of enemy Defense (+6 damage per hit). Lasts until death.",
        "duration": "Until death",
        "stacking": "Stacks with Ichor (-15 DEF), Betsy's Curse (-40 DEF), and Shark Tooth Necklace (+5 AP).",
        "bossImmunities": [],
        "extraItems": ["Sharpening Station"],
    },
    {
        "name": "Ammo Box", "order": 77, "kind": "Station", "hm": 0, "img": "Ammo_Box.png",
        "shortEffect": "20% chance to not consume ammo",
        "effect": "Right-click an Ammo Box (sold by Arms Dealer in Hardmode / Traveling Merchant): 20% chance to save ammo. Lasts until death.",
        "duration": "Until death",
        "stacking": "Stacks multiplicatively with Ammo Reservation Potion (20%).",
        "bossImmunities": [],
        "extraItems": ["Ammo Box"],
    },
    {
        "name": "Clairvoyance", "order": 78, "kind": "Station", "hm": 1, "img": "Crystal_Ball.png",
        "shortEffect": "+5% Magic DMG, +2% Magic Crit, +20 Max Mana, -2% Mana Cost",
        "effect": "Right-click a Crystal Ball (sold by Wizard): +5% magic damage, +2% magic crit, +20 max mana, -2% mana cost. Lasts until death.",
        "duration": "Until death",
        "stacking": "Stacks with Magic Power Potion and Mana Regeneration Potion.",
        "bossImmunities": [],
        "extraItems": ["Crystal Ball"],
    },
    {
        "name": "Bewitched", "order": 79, "kind": "Station", "hm": 0, "img": "Bewitching_Table.png",
        "shortEffect": "+1 max minion slot",
        "effect": "Right-click a Bewitching Table (found in Dungeon / sold by Witch Doctor): +1 maximum minion slot. Lasts until death.",
        "duration": "Until death",
        "stacking": "Stacks with Summoning Potion (+1) for +2 free minions on any class.",
        "bossImmunities": [],
        "extraItems": ["Bewitching Table"],
    },
    {
        "name": "Strategist", "order": 80, "kind": "Station", "hm": 0, "img": "War_Table.png",
        "shortEffect": "+1 max sentry slot",
        "effect": "Right-click a War Table (dropped by Dark Mage in Old One's Army): +1 maximum sentry slot. Lasts until death.",
        "duration": "Until death",
        "stacking": "Stacks with Old One's Army armor and sentry accessories.",
        "bossImmunities": [],
        "extraItems": ["War Table"],
    },
    {
        "name": "Cozy Fire", "order": 81, "kind": "Station", "hm": 0, "img": "Campfire.png",
        "shortEffect": "+0.5 HP/sec & +10% life regen aura (85-tile radius)",
        "effect": "Standing within ~85 tiles of a lit Campfire grants +0.5 HP/sec flat regen and +10% base life regeneration.",
        "duration": "While in range",
        "stacking": "Stacks with Heart Lamp, Honey, and Regeneration Potion.",
        "bossImmunities": [],
        "extraItems": ["Campfire"],
    },
    {
        "name": "Heart Lamp", "order": 82, "kind": "Station", "hm": 0, "img": "Heart_Lantern.png",
        "shortEffect": "+1 HP/sec life regen aura (85-tile radius)",
        "effect": "Standing within ~85 tiles of a placed Heart Lantern grants +1 HP/sec life regeneration.",
        "duration": "While in range",
        "stacking": "Stacks with Cozy Fire, Honey, and Regeneration Potion.",
        "bossImmunities": [],
        "extraItems": ["Heart Lantern"],
    },
    {
        "name": "Star in a Bottle", "order": 83, "kind": "Station", "hm": 0, "img": "Star_in_a_Bottle.png",
        "shortEffect": "+1.67 Mana/sec regen aura (85-tile radius)",
        "effect": "Standing within ~85 tiles of a placed Star in a Bottle boosts mana regeneration rate.",
        "duration": "While in range",
        "stacking": "Stacks with Mana Regeneration Potion and Clairvoyance.",
        "bossImmunities": [],
        "extraItems": ["Star in a Bottle"],
    },
    {
        "name": "Bast Defense", "order": 84, "kind": "Station", "hm": 0, "img": "Bast_Statue.png",
        "shortEffect": "+5 Defense aura (85-tile radius)",
        "effect": "Standing within ~85 tiles of a placed Bast Statue (Underground Desert / Oasis Crates) grants +5 Defense.",
        "duration": "While in range",
        "stacking": "Stacks with Ironskin Potion (+8 DEF) and Food (+2 to +4 DEF).",
        "bossImmunities": [],
        "extraItems": ["Bast Statue"],
    },
    {
        "name": "Happy!", "order": 85, "kind": "Station", "hm": 0, "img": "Sunflower.png",
        "shortEffect": "+10% movement speed & -17% enemy spawn rate aura",
        "effect": "Standing near a placed Sunflower grants +10% movement speed (17% top speed) and reduces enemy spawn rate by 17%.",
        "duration": "While in range",
        "stacking": "Free boss arena speed boost from day 1.",
        "bossImmunities": [],
        "extraItems": ["Sunflower"],
    },
]

# Fishing Power Formula, Crate Pairs & Angler Milestones
FISHING_GUIDE = {
    "powerFactors": [
        {"factor": "Water Pool Size", "effect": "Needs 300+ connected water tiles (200+ for Honey). Below 300 tiles applies a heavy penalty and causes junk catches."},
        {"factor": "Time of Day", "effect": "+30% Fishing Power at Dawn (4:30–6:00 AM) and Dusk (6:00–7:30 PM); -20% at Midday (9:00 AM–3:00 PM) and Midnight (9:18 PM–2:18 AM)."},
        {"factor": "Weather", "effect": "+20% during Rain; +10% when Overcast / Cloudy."},
        {"factor": "Moon Phase", "effect": "+10% Full Moon · +5% Gibbous · 0% Quarter · -5% Crescent · -10% New Moon."},
        {"factor": "Lava Fishing", "effect": "Requires Hotline Fishing Hook, Lavaproof Fishing Hook, or Underworld Critter bait (2+ of these greatly speed up bites)."},
        {"factor": "Potions & Gear", "effect": "Fishing Potion (+15), Crate Potion (10% → 25% crates), Sonar Potion (preview catch), Angler Armor (+15), Lavaproof Tackle Bag (+10), Golden Fishing Rod (50% power)."},
    ],
    "cratePairs": [
        {"biome": "Any Biome", "pre": "Wooden Crate", "hm": "Pearlwood Crate", "highlights": "Aglet, Radar, Sailfish Boots, Tsunami in a Bottle, Enchanted Sundial (HM)"},
        {"biome": "Any Biome", "pre": "Iron Crate", "hm": "Mythril Crate", "highlights": "Ginger Beard, Tartar Sauce, Falcon Blade, Hardmode Bars & Ores (HM)"},
        {"biome": "Any Biome", "pre": "Golden Crate", "hm": "Titanium Crate", "highlights": "Hardy Saddle, High-tier Hardmode Bars, Master Bait, Life Crystal"},
        {"biome": "Jungle", "pre": "Jungle Crate", "hm": "Bramble Crate", "highlights": "Anklet of the Wind, Feral Claws, Boomstick, Fiberglass Fishing Pole, Staff of Regrowth"},
        {"biome": "Floating Island (Sky)", "pre": "Sky Crate", "hm": "Azure Crate", "highlights": "Starfury, Shiny Red Balloon, Lucky Horseshoe, Celestial Magnet, Fledgling Wings"},
        {"biome": "Corruption", "pre": "Corrupt Crate", "hm": "Defiled Crate", "highlights": "Musket, Shadow Orb, Vilethorn, Ball O' Hurt, Band of Starpower, Cursed Flames (HM)"},
        {"biome": "Crimson", "pre": "Crimson Crate", "hm": "Hematic Crate", "highlights": "The Undertaker, Crimson Heart, Panic Necklace, Crimson Rod, Ichor & Soul of Night (HM)"},
        {"biome": "Hallow", "pre": "Hallowed Crate", "hm": "Divine Crate", "highlights": "Crystal Shards, Soul of Light, Hardmode Bars, Pearls"},
        {"biome": "Dungeon", "pre": "Dungeon Crate", "hm": "Stockade Crate", "highlights": "Golden Lock Box (Muramasa, Cobalt Shield, Handgun, Magic Missile, Shadow Key)"},
        {"biome": "Snow & Ice", "pre": "Frozen Crate", "hm": "Boreal Crate", "highlights": "Ice Skates, Blizzard in a Bottle, Flurry Boots, Ice Blade, Ice Boomerang"},
        {"biome": "Desert", "pre": "Oasis Crate", "hm": "Mirage Crate", "highlights": "Bast Statue, Ancient Chisel, Dunerider Boots, Magic Conch, Sandstorm in a Bottle"},
        {"biome": "Underworld", "pre": "Obsidian Crate", "hm": "Hellstone Crate", "highlights": "Obsidian Lock Box (Sunfury, Flower of Fire, Dark Lance, Hellwing Bow), Lava Charm, Demon Conch"},
        {"biome": "Ocean", "pre": "Ocean Crate", "hm": "Seaside Crate", "highlights": "Water Walking Boots, Shark Bait, Diving Helmet, Breathing Reed, Flipper"},
    ],
    "anglerMilestones": [
        {"quests": "5th Quest", "reward": "Fuzzy Carrot", "note": "Bunny mount"},
        {"quests": "10th Quest", "reward": "Angler Hat", "note": "+5 Fishing Power"},
        {"quests": "15th Quest", "reward": "Angler Vest", "note": "+5 Fishing Power"},
        {"quests": "20th Quest", "reward": "Angler Pants", "note": "+5 Fishing Power"},
        {"quests": "25th Quest", "reward": "Bottomless Water Bucket", "note": "Infinite water source"},
        {"quests": "30th Quest", "reward": "Golden Fishing Rod", "note": "50% Fishing Power (best rod)"},
        {"quests": "Any Quest (RNG)", "reward": "High Test Fishing Line", "note": "Plus Angler Earring, Tackle Box, Fish Finder parts, Golden Bug Net"},
    ],
}

# 18 Core Biomes + Fishing & Crates Hub (19 total)
BIOMES = [
    {
        "name": "Fishing & Crates", "order": 0, "tier": "Guide", "hm": 0, "img": "Golden_Fishing_Rod.png",
        "isFishingHub": 1,
        "shortDesc": "Fishing Power formula, all 26 Pre-HM & Hardmode Crates, Angler milestones & 41 Quest Fish",
        "npcBiome": [], "envKeywords": [],
    },
    {
        "name": "Forest", "order": 1, "tier": "Surface", "hm": 0, "img": "Forest_Pylon.png",
        "shortDesc": "Starting surface biome — Wooden Chests, Sunflowers, Living Trees & Daybloom",
        "pylon": "Forest Pylon", "npcBiome": ["Forest"], "envKeywords": ["forest"],
        "ores": ["Copper Ore", "Tin Ore", "Iron Ore", "Lead Ore"],
        "chests": ["Wooden Chest — Hermes Boots, Radar, Aglet, Climbing Claws, Wand of Sparking, Finch Staff (Living Tree)"],
        "crates": ["Wooden Crate", "Iron Crate", "Golden Crate", "Pearlwood Crate", "Mythril Crate", "Titanium Crate"],
        "catches": ["Bass", "Wooden Crate", "Iron Crate", "Golden Crate"],
        "bosses": ["King Slime", "Eye of Cthulhu"],
        "notes": "Default world spawn biome. Plant Sunflowers for Happy! (+10% speed) and build your main arena here.",
    },
    {
        "name": "Snow & Ice", "order": 2, "tier": "Surface / UG", "hm": 0, "img": "Snow_Pylon.png",
        "shortDesc": "Frozen Chests (Ice Skates, Blizzard in a Bottle), Deerclops, Frost Cores & Frozen Key",
        "pylon": "Snow Pylon", "npcBiome": ["Snow"], "envKeywords": ["ice biome", "snow", "blizzard"],
        "biomeKey": "Frozen Key", "biomeWeapon": "Staff of the Frost Hydra",
        "ores": ["Iron Ore", "Lead Ore", "Silver Ore", "Tungsten Ore"],
        "chests": ["Frozen Chest — Ice Skates (Terraspark), Blizzard in a Bottle, Flurry Boots, Ice Blade, Ice Boomerang, Snowball Cannon"],
        "crates": ["Frozen Crate", "Boreal Crate"],
        "catches": ["Atlantic Cod", "Frost Minnow", "Frost Daggerfish", "Frozen Crate", "Boreal Crate"],
        "bosses": ["Deerclops"],
        "notes": "Requires 1,500+ Snow/Ice blocks. Underground Ice drops Amarok (HM), Frost Cores (Blizzard Ice Golem), and Frozen Turtle Shell.",
    },
    {
        "name": "Desert", "order": 3, "tier": "Surface / UG", "hm": 0, "img": "Desert_Pylon.png",
        "shortDesc": "Sandstone Chests (Bast Statue, Ancient Chisel, Magic Conch), Sandstorms & Desert Key",
        "pylon": "Desert Pylon", "npcBiome": ["Desert"], "envKeywords": ["desert", "sandstorm"],
        "biomeKey": "Desert Key", "biomeWeapon": "Desert Tiger Staff",
        "ores": ["Desert Fossil", "Amber"],
        "chests": ["Sandstone Chest — Bast Statue, Ancient Chisel, Dunerider Boots, Magic Conch, Storm Spear, Thunder Zapper"],
        "crates": ["Oasis Crate", "Mirage Crate"],
        "catches": ["Flounder", "Rock Lobster", "Oyster", "Oasis Crate", "Mirage Crate"],
        "bosses": [],
        "notes": "Requires 1,500+ Sand/Sandstone blocks. Hardmode Sandstorms spawn Sand Elementals (Forbidden Fragments); Underground Desert holds Golfer NPC.",
    },
    {
        "name": "Jungle", "order": 4, "tier": "Surface / UG", "hm": 0, "img": "Jungle_Pylon.png",
        "shortDesc": "Ivy Chests (Anklet of the Wind, Feral Claws), Chlorophyte, Life Fruit, Queen Bee & Plantera",
        "pylon": "Jungle Pylon", "npcBiome": ["Jungle"], "envKeywords": ["jungle"],
        "biomeKey": "Jungle Key", "biomeWeapon": "Piranha Gun",
        "ores": ["Chlorophyte Ore"],
        "chests": ["Ivy Chest — Anklet of the Wind (Terraspark), Feral Claws, Boomstick, Staff of Regrowth, Seaweed, Fiberglass Fishing Pole"],
        "crates": ["Jungle Crate", "Bramble Crate"],
        "catches": ["Neon Tetra", "Variegated Lardfish", "Double Cod", "Honeyfin", "Jungle Crate", "Bramble Crate"],
        "bosses": ["Queen Bee", "Plantera"],
        "notes": "Requires 140+ Jungle Grass/Lihzahrd blocks. In Hardmode post-Mechs, Chlorophyte Ore and Life Fruit (+5 max HP up to 500) grow in Underground Jungle.",
    },
    {
        "name": "Ocean", "order": 5, "tier": "Surface", "hm": 0, "img": "Ocean_Pylon.png",
        "shortDesc": "Water Chests (Water Walking Boots), Angler NPC, Duke Fishron & Seaside Crates",
        "pylon": "Ocean Pylon", "npcBiome": ["Ocean"], "envKeywords": ["ocean"],
        "ores": [],
        "chests": ["Water Chest — Water Walking Boots (Terraspark), Flipper, Breathing Reed, Trident, Floating Tube"],
        "crates": ["Ocean Crate", "Seaside Crate"],
        "catches": ["Red Snapper", "Shrimp", "Trout", "Tuna", "Reaver Shark", "Sawtooth Shark", "Swordfish", "Pink Jellyfish", "Ocean Crate", "Seaside Crate"],
        "bosses": ["Duke Fishron"],
        "notes": "Located at the far left and right edges of the world. Fish with a Truffle Worm in Hardmode to summon Duke Fishron; find the Sleeping Angler on the shore.",
    },
    {
        "name": "Corruption", "order": 6, "tier": "Evil", "hm": 0, "img": "Corrupt_Crate.png",
        "shortDesc": "Shadow Orbs, Eater of Worlds, Cursed Flames, Soul of Night & Corruption Key",
        "pylon": "", "npcBiome": [], "envKeywords": ["corruption", "corrupt"],
        "biomeKey": "Corruption Key", "biomeWeapon": "Scourge of the Corruptor",
        "ores": ["Demonite Ore"],
        "chests": ["Shadow Orbs — Musket, Vilethorn, Ball O' Hurt, Band of Starpower, Shadow Orb (light pet)"],
        "crates": ["Corrupt Crate", "Defiled Crate"],
        "catches": ["Ebonkoi", "Purple Clubberfish", "Corrupt Crate", "Defiled Crate"],
        "bosses": ["Eater of Worlds"],
        "notes": "Requires 300+ Corrupt blocks. Underground Corruption in Hardmode drops Souls of Night, Cursed Flames, and spawns Corrupt Mimics (Dart Rifle, Clinger Staff, Putrid Scent).",
    },
    {
        "name": "Crimson", "order": 7, "tier": "Evil", "hm": 0, "img": "Crimson_Crate.png",
        "shortDesc": "Crimson Hearts, Brain of Cthulhu, Ichor, Soul of Night & Crimson Key",
        "pylon": "", "npcBiome": [], "envKeywords": ["crimson"],
        "biomeKey": "Crimson Key", "biomeWeapon": "Vampire Knives",
        "ores": ["Crimtane Ore"],
        "chests": ["Crimson Hearts — The Undertaker, The Rotted Fork, Crimson Rod, Panic Necklace, Crimson Heart (light pet)"],
        "crates": ["Crimson Crate", "Hematic Crate"],
        "catches": ["Crimson Tigerfish", "Hemopiranha", "Bladetongue", "Crimson Crate", "Hematic Crate"],
        "bosses": ["Brain of Cthulhu"],
        "notes": "Requires 300+ Crimson blocks. Underground Crimson in Hardmode drops Souls of Night, Ichor, and spawns Crimson Mimics (Fetid Baghnakhs, Flesh Knuckles, Dart Pistol).",
    },
    {
        "name": "Hallow", "order": 8, "tier": "Hardmode", "hm": 1, "img": "Hallow_Pylon.png",
        "shortDesc": "Crystal Shards, Soul of Light, Rod of Discord, Queen Slime, Empress of Light & Hallowed Key",
        "pylon": "Hallow Pylon", "npcBiome": ["Hallow"], "envKeywords": ["hallow"],
        "biomeKey": "Hallowed Key", "biomeWeapon": "Rainbow Gun",
        "ores": ["Crystal Shard"],
        "chests": ["Hallowed Mimics (crafted with Key of Light) — Daedalus Stormbow, Flying Knife, Crystal Vile Shard, Illuminant Hook"],
        "crates": ["Hallowed Crate", "Divine Crate"],
        "catches": ["Prismite", "Princess Fish", "Crystal Serpent", "Chaos Fish", "Hallowed Crate", "Divine Crate"],
        "bosses": ["Queen Slime", "Empress of Light"],
        "notes": "Spawns automatically upon defeating Wall of Flesh. Underground Hallow drops Souls of Light, Gelatin Crystals (Queen Slime), and Rod of Discord (Chaos Elemental).",
    },
    {
        "name": "Underground & Cavern", "order": 9, "tier": "Underground", "hm": 0, "img": "Cavern_Pylon.png",
        "shortDesc": "Gold Chests (Hermes Boots, Cloud in a Bottle, Magic Mirror), Life Crystals & Hardmode Ores",
        "pylon": "Cavern Pylon", "npcBiome": ["Underground"], "envKeywords": ["underground", "cavern"],
        "ores": ["Gold Ore", "Platinum Ore", "Cobalt Ore", "Palladium Ore", "Mythril Ore", "Orichalcum Ore", "Adamantite Ore", "Titanium Ore"],
        "chests": ["Gold Chest — Hermes Boots, Cloud in a Bottle, Magic Mirror, Band of Regeneration, Shoe Spikes, Lava Charm (deep Cavern)"],
        "crates": ["Wooden Crate", "Iron Crate", "Golden Crate", "Pearlwood Crate", "Mythril Crate", "Titanium Crate"],
        "catches": ["Armored Cavefish", "Specular Fish", "Stinkfish", "Golden Carp"],
        "bosses": [],
        "notes": "Home to Goblin Tinkerer (bound), Wizard (HM), Skeleton Merchant, Mimics, and all 6 Hardmode Altar ores.",
    },
    {
        "name": "Glowing Mushroom", "order": 10, "tier": "Underground / Surface", "hm": 0, "img": "Mushroom_Pylon.png",
        "shortDesc": "Glowing Mushrooms, Shroomite crafting, Truffle NPC (surface) & Truffle Worms (underground)",
        "pylon": "Mushroom Pylon", "npcBiome": ["Glowing Mushroom"], "envKeywords": ["glowing mushroom", "mushroom"],
        "ores": ["Glowing Mushroom"],
        "chests": ["Mushroom Chest — Shroom Minecart, Mushroom Vanity set, standard Gold Chest loot"],
        "crates": ["Wooden Crate", "Iron Crate", "Golden Crate"],
        "catches": ["Amanita Fungifin"],
        "bosses": [],
        "notes": "Requires 100+ Mushroom Grass blocks (200+ for full background). Build a Surface Mushroom biome in Hardmode to move in the Truffle NPC; catch Truffle Worms underground for Duke Fishron.",
    },
    {
        "name": "Underworld", "order": 11, "tier": "Underground", "hm": 0, "img": "Underworld_Pylon.png",
        "shortDesc": "Hellstone, Shadow Chests, Lava Fishing (Obsidian Crates) & Wall of Flesh",
        "pylon": "Underworld Pylon", "npcBiome": [], "envKeywords": ["underworld", "hell"],
        "ores": ["Hellstone"],
        "chests": ["Shadow Chest (requires Shadow Key) — Sunfury, Flower of Fire, Dark Lance, Hellwing Bow, Flamelash, Treasure Magnet"],
        "crates": ["Obsidian Crate", "Hellstone Crate"],
        "catches": ["Flarefin Koi", "Obsidifish", "Obsidian Swordfish", "Obsidian Crate", "Hellstone Crate"],
        "bosses": ["Wall of Flesh"],
        "notes": "Bottom layer of the world. Mine Hellstone with a Nightmare/Deathbringer Pickaxe + Obsidian Skin Potion; drop a Guide Voodoo Doll in Lava to enter Hardmode.",
    },
    {
        "name": "Floating Island (Sky)", "order": 12, "tier": "Space", "hm": 0, "img": "Sky_Crate.png",
        "shortDesc": "Skyware Chests (Starfury, Shiny Red Balloon, Lucky Horseshoe), Sky Mill & Wyverns (HM)",
        "pylon": "", "npcBiome": [], "envKeywords": ["space", "sky", "floating island"],
        "ores": [],
        "chests": ["Skyware Chest — Starfury (Zenith), Shiny Red Balloon, Lucky Horseshoe, Celestial Magnet, Fledgling Wings, Sky Mill"],
        "crates": ["Sky Crate", "Azure Crate"],
        "catches": ["Damselfish", "Sky Crate", "Azure Crate"],
        "bosses": [],
        "notes": "Explore early with a Gravitation Potion. In Hardmode, Wyverns spawn here and drop Souls of Flight (required for nearly all Wings).",
    },
    {
        "name": "Dungeon", "order": 13, "tier": "Structure", "hm": 0, "img": "Dungeon_Crate.png",
        "shortDesc": "Locked Gold Chests, Biome Chests (post-Plantera), Ectoplasm, Skeletron & Lunatic Cultist",
        "pylon": "", "npcBiome": [], "envKeywords": ["dungeon"],
        "ores": [],
        "chests": ["Locked Gold Chest — Muramasa (Night's Edge), Cobalt Shield, Handgun, Magic Missile, Shadow Key, Valor", "Biome Chests (post-Plantera) — Vampire Knives, Scourge of the Corruptor, Piranha Gun, Rainbow Gun, Staff of the Frost Hydra, Desert Tiger Staff"],
        "crates": ["Dungeon Crate", "Stockade Crate"],
        "catches": ["Dungeon Crate", "Stockade Crate"],
        "bosses": ["Skeletron", "Lunatic Cultist"],
        "notes": "Defeat Skeletron at night to enter safely. Post-Plantera, Dungeon enemies upgrade and drop Ectoplasm, Paladin's Shield, Tactical Shotgun, Sniper Rifle, and Spectre Staff.",
    },
    {
        "name": "Jungle Temple", "order": 14, "tier": "Hardmode Structure", "hm": 1, "img": "Lihzahrd_Power_Cell.png",
        "shortDesc": "Unlocked with Temple Key (Plantera) — Solar Tablet Fragments, Lihzahrd Altar & Golem",
        "pylon": "", "npcBiome": [], "envKeywords": ["jungle temple", "lihzahrd"],
        "ores": [],
        "chests": ["Lihzahrd Chest — Lihzahrd Power Cell, Solar Tablet, Solar Tablet Fragment, Lihzahrd Furnace"],
        "crates": [],
        "catches": [],
        "bosses": ["Golem"],
        "notes": "Located in Underground Jungle; requires Temple Key from Plantera. Farm Lihzahrds & Flying Snakes for Power Cells and Solar Tablet Fragments.",
    },
    {
        "name": "Aether (Shimmer)", "order": 15, "tier": "Special", "hm": 0, "img": "Aether_Pylon.png",
        "shortDesc": "Outer Cavern on the Jungle side — Shimmer pool for permanent upgrades & decrafting",
        "pylon": "Aether Pylon", "npcBiome": [], "envKeywords": ["aether", "shimmer"],
        "ores": [],
        "chests": ["Permanent Shimmer Upgrades — Vital Crystal (Life Crystal), Arcane Crystal (Mana Crystal), Aegis Fruit (Life Fruit), Ambrosia (Fruit), Gummy Worm (Gold Worm), Galaxy Pearl (Pink Pearl)"],
        "crates": [],
        "catches": [],
        "bosses": [],
        "notes": "Generates once per world in the Cavern layer on the same side as the Jungle. Drop items in Shimmer to transmute, decraft, or unlock permanent stat upgrades.",
    },
    {
        "name": "Graveyard", "order": 16, "tier": "Special", "hm": 0, "img": "Gravestone.png",
        "shortDesc": "Created by 7+ Tombstones — unlocks Ecto Mist crafting & special NPC shop stock",
        "pylon": "", "npcBiome": [], "envKeywords": ["graveyard", "ecto mist"],
        "ores": [],
        "chests": ["Ecto Mist Crafting — Gravedigger's Shovel, Quad-Barrel Shotgun (Arms Dealer), Coffin Minecart, unique decorative walls & blocks"],
        "crates": [],
        "catches": [],
        "bosses": [],
        "notes": "Place 7+ Tombstones nearby to spawn Ecto Mist fog. Unlocks special Graveyard vendor items (Arms Dealer, Dryad, Cyborg, Painter, Clothier) and Ecto Mist recipes.",
    },
    {
        "name": "Granite Cave", "order": 17, "tier": "Mini-Biome", "hm": 0, "img": "Granite_Block.png",
        "shortDesc": "Cavern mini-biome — Granite Golems (Night Vision Helmet, Geode) & Granite Chests",
        "pylon": "", "npcBiome": [], "envKeywords": ["granite"],
        "ores": ["Granite Block"],
        "chests": ["Granite Chest — standard Gold Chest loot + Night Vision Helmet (from Granite Golems)"],
        "crates": [],
        "catches": [],
        "bosses": [],
        "notes": "Cavern mini-biome with Granite Elementals and Granite Golems (useful for early Geodes and Night Vision Helmet).",
    },
    {
        "name": "Marble Cave", "order": 18, "tier": "Mini-Biome", "hm": 0, "img": "Marble_Block.png",
        "shortDesc": "Cavern mini-biome — Hoplites (Gladiator Armor, Javelins) & Medusa (Pocket Mirror in HM)",
        "pylon": "", "npcBiome": [], "envKeywords": ["marble"],
        "ores": ["Marble Block"],
        "chests": ["Marble Chest — standard Gold Chest loot + Gladiator Armor (Hoplites), Medusa Head & Pocket Mirror (HM Medusa)"],
        "crates": [],
        "catches": [],
        "bosses": [],
        "notes": "Cavern mini-biome; in Hardmode, Medusa spawns here and drops the Pocket Mirror (Ankh Shield component) and Medusa Head.",
    },
]

# Wings (44), Grappling Hooks (27) & Mounts (28) exact Terraria 1.4.4 comparison stats
MOBILITY = {
    "wings": [
        # Endgame / Post-Moon Lord
        {"name": "Celestial Starboard", "tier": "Endgame", "hm": 1, "time": 3.0, "height": 151, "hSpeed": 56, "vMult": "2.5×", "hover": 1, "special": "Hover (56 mph) · Fast ascent · Best wings in game (Expert Moon Lord)"},
        {"name": "Solar Wings", "tier": "Endgame", "hm": 1, "time": 3.0, "height": 167, "hSpeed": 46, "vMult": "2.5×", "hover": 0, "special": "Highest vertical flight height among non-hover wings"},
        {"name": "Stardust Wings", "tier": "Endgame", "hm": 1, "time": 3.0, "height": 167, "hSpeed": 46, "vMult": "2.5×", "hover": 0, "special": "Identical flight stats to Solar Wings"},
        {"name": "Vortex Booster", "tier": "Endgame", "hm": 1, "time": 2.67, "height": 143, "hSpeed": 33, "vMult": "2.0×", "hover": 1, "special": "Hover (49 mph horizontal boost with Down + Jump)"},
        {"name": "Nebula Mantle", "tier": "Endgame", "hm": 1, "time": 2.67, "height": 143, "hSpeed": 33, "vMult": "2.0×", "hover": 1, "special": "Hover (49 mph horizontal boost with Down + Jump)"},
        # Post-Plantera / Post-Golem
        {"name": "Empress Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.5, "height": 128, "hSpeed": 41, "vMult": "3.0×", "hover": 0, "special": "Hold Up for 3× rapid vertical ascent (Empress of Light)"},
        {"name": "Fishron Wings", "tier": "Post-Plantera", "hm": 1, "time": 3.0, "height": 143, "hSpeed": 41, "vMult": "2.0×", "hover": 0, "special": "Full flight speed underwater & in liquids (Duke Fishron)"},
        {"name": "Betsy's Wings", "tier": "Post-Golem", "hm": 1, "time": 2.5, "height": 119, "hSpeed": 36, "vMult": "2.0×", "hover": 1, "special": "Hover (51 mph — fastest pre-Moon Lord hover)"},
        {"name": "Spooky Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.5, "height": 107, "hSpeed": 38, "vMult": "1.75×", "hover": 0, "special": "High horizontal speed (Pumpkin Moon)"},
        {"name": "Tattered Fairy Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.5, "height": 107, "hSpeed": 38, "vMult": "1.75×", "hover": 0, "special": "Identical stats to Spooky Wings (Pumpkin Moon)"},
        {"name": "Festive Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.5, "height": 107, "hSpeed": 38, "vMult": "1.75×", "hover": 0, "special": "Identical stats to Spooky Wings (Frost Moon)"},
        {"name": "Steampunk Wings", "tier": "Post-Golem", "hm": 1, "time": 3.0, "height": 107, "hSpeed": 38, "vMult": "1.75×", "hover": 0, "special": "Sold by Steampunker post-Golem for 3 Platinum"},
        {"name": "Hoverboard", "tier": "Post-Plantera", "hm": 1, "time": 2.83, "height": 94, "hSpeed": 33, "vMult": "1.5×", "hover": 1, "special": "Hover (46 mph horizontal speed with Down + Jump)"},
        {"name": "Beetle Wings", "tier": "Post-Golem", "hm": 1, "time": 2.67, "height": 91, "hSpeed": 33, "vMult": "1.5×", "hover": 0, "special": "Crafted from Beetle Husks (Golem)"},
        {"name": "Bone Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.67, "height": 91, "hSpeed": 33, "vMult": "1.5×", "hover": 0, "special": "Crafted from Bone Feather (Hardmode Dungeon)"},
        {"name": "Mothron Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.67, "height": 91, "hSpeed": 33, "vMult": "1.5×", "hover": 0, "special": "Dropped by Mothron (post-Plantera Solar Eclipse)"},
        {"name": "Spectre Wings", "tier": "Post-Plantera", "hm": 1, "time": 2.67, "height": 91, "hSpeed": 33, "vMult": "1.5×", "hover": 0, "special": "Crafted from Spectre Bars"},
        # Mid-Hardmode (Post-Mech / Early-Mid HM)
        {"name": "Flame Wings", "tier": "Early HM", "hm": 1, "time": 2.67, "height": 81, "hSpeed": 38, "vMult": "1.5×", "hover": 0, "special": "Emits light; crafted from Fire Feather (Red Devil)"},
        {"name": "Frozen Wings", "tier": "Early HM", "hm": 1, "time": 2.67, "height": 81, "hSpeed": 38, "vMult": "1.5×", "hover": 0, "special": "Best easy Early HM wings (Ice Feather from Ice Golem)"},
        {"name": "Harpy Wings", "tier": "Early HM", "hm": 1, "time": 2.67, "height": 81, "hSpeed": 38, "vMult": "1.5×", "hover": 0, "special": "Giant Harpy Feather can be farmed Pre-HM"},
        {"name": "Butterfly Wings", "tier": "Early HM", "hm": 1, "time": 2.67, "height": 81, "hSpeed": 38, "vMult": "1.5×", "hover": 0, "special": "Crafted from Butterfly Dust (HM Jungle Moth)"},
        {"name": "Bat Wings", "tier": "Early HM", "hm": 1, "time": 2.67, "height": 81, "hSpeed": 38, "vMult": "1.5×", "hover": 0, "special": "Crafted from Broken Bat Wing (Vampire)"},
        {"name": "Bee Wings", "tier": "Early HM", "hm": 1, "time": 2.67, "height": 81, "hSpeed": 38, "vMult": "1.5×", "hover": 0, "special": "Crafted from Tattered Bee Wing (Moss Hornet)"},
        {"name": "Jetpack", "tier": "Early HM", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 33, "vMult": "2.0×", "hover": 0, "special": "Hold Up for faster ascent; sold by Steampunker"},
        {"name": "Fairy Wings", "tier": "Early HM", "hm": 1, "time": 2.17, "height": 67, "hSpeed": 34, "vMult": "1.3×", "hover": 0, "special": "Easy Early HM craft (99 Pixie Dust + 20 Souls of Flight)"},
        {"name": "Fin Wings", "tier": "Early HM", "hm": 1, "time": 2.17, "height": 67, "hSpeed": 34, "vMult": "1.3×", "hover": 0, "special": "Angler Hardmode quest reward"},
        {"name": "Leaf Wings", "tier": "Early HM", "hm": 1, "time": 1.67, "height": 53, "hSpeed": 32, "vMult": "1.2×", "hover": 0, "special": "Bought from Witch Doctor in Jungle at night (post-Plantera in 1.4.4)"},
        {"name": "Angel Wings", "tier": "Early HM", "hm": 1, "time": 1.67, "height": 53, "hSpeed": 32, "vMult": "1.2×", "hover": 0, "special": "Entry Hardmode wings (Souls of Light + Flight)"},
        {"name": "Demon Wings", "tier": "Early HM", "hm": 1, "time": 1.67, "height": 53, "hSpeed": 32, "vMult": "1.2×", "hover": 0, "special": "Entry Hardmode wings (Souls of Night + Flight)"},
        # Pre-Hardmode
        {"name": "Fledgling Wings", "tier": "Pre-HM", "hm": 0, "time": 0.42, "height": 18, "hSpeed": 23, "vMult": "1.0×", "hover": 0, "special": "Only Pre-HM wings · Negates fall damage (Skyware Chests / Sky Crates)"},
        # Developer Wings (Hardmode Boss Treasure Bags)
        {"name": "Arkhalis' Lightwings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Cenx's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Chicken Bones' Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Crowno's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "D-Town's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "FoodBarbarian's Tattered Dragon Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Grox The Great's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Heroicis' Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Jim's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Kazzymodus' Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Loki's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Luna's Runic Pixie Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Red's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
        {"name": "Will's Wings", "tier": "Developer", "hm": 1, "time": 2.5, "height": 77, "hSpeed": 36, "vMult": "1.5×", "hover": 0, "special": "Developer set (Hardmode Boss Treasure Bags)"},
    ],
    "hooks": [
        # Hardmode Top Hooks
        {"name": "Static Hook", "tier": "Hardmode", "hm": 1, "reach": 37.5, "hooks": 2, "mode": "Individual", "vel": 16, "special": "Longest reach (37.5 tiles) · Hold Up/Down to winch & stop anywhere in midair"},
        {"name": "Lunar Hook", "tier": "Endgame", "hm": 1, "reach": 34.4, "hooks": 4, "mode": "Simultaneous", "vel": 18, "special": "4 simultaneous hooks · 34.4-tile reach · Emits Pillar light"},
        {"name": "Spooky Hook", "tier": "Hardmode", "hm": 1, "reach": 34.4, "hooks": 3, "mode": "Simultaneous", "vel": 15.5, "special": "3 simultaneous hooks · 34.4-tile reach (Mourning Wood)"},
        {"name": "Christmas Hook", "tier": "Hardmode", "hm": 1, "reach": 34.4, "hooks": 3, "mode": "Simultaneous", "vel": 15.5, "special": "3 simultaneous hooks · Emits warm light (Everscream)"},
        {"name": "Anti-Gravity Hook", "tier": "Hardmode", "hm": 1, "reach": 31.25, "hooks": 3, "mode": "Simultaneous", "vel": 14, "special": "Lets you orbit 360° around the latched tile (Martian Madness)"},
        {"name": "Bat Hook", "tier": "Pre-HM", "hm": 0, "reach": 31.25, "hooks": 1, "mode": "Single", "vel": 15.5, "special": "Fastest single-hook reel-in (Halloween Goodie Bags)"},
        {"name": "Hook of Dissonance", "tier": "Hardmode", "hm": 1, "reach": 30.0, "hooks": 1, "mode": "Single", "vel": 16, "special": "Instantly teleports you to the hooked tile (Queen Slime)"},
        {"name": "Thorn Hook", "tier": "Hardmode", "hm": 1, "reach": 30.0, "hooks": 3, "mode": "Simultaneous", "vel": 16, "special": "Fast 3-hook grapple (Plantera)"},
        {"name": "Illuminant Hook", "tier": "Hardmode", "hm": 1, "reach": 30.0, "hooks": 3, "mode": "Simultaneous", "vel": 15, "special": "3 simultaneous hooks (Hallowed Mimic)"},
        {"name": "Worm Hook", "tier": "Hardmode", "hm": 1, "reach": 30.0, "hooks": 3, "mode": "Simultaneous", "vel": 15, "special": "3 simultaneous hooks (Corrupt Mimic)"},
        {"name": "Tendon Hook", "tier": "Hardmode", "hm": 1, "reach": 30.0, "hooks": 3, "mode": "Simultaneous", "vel": 15, "special": "3 simultaneous hooks (Crimson Mimic)"},
        {"name": "Dual Hook", "tier": "Hardmode", "hm": 1, "reach": 27.5, "hooks": 2, "mode": "Individual", "vel": 14, "special": "Alternates 2 hooks (Mimic)"},
        # Pre-Hardmode Hooks
        {"name": "Diamond Hook", "tier": "Pre-HM", "hm": 0, "reach": 29.1, "hooks": 1, "mode": "Single", "vel": 12.5, "special": "Longest Pre-HM gem hook (15 Diamonds)"},
        {"name": "Amber Hook", "tier": "Pre-HM", "hm": 0, "reach": 26.25, "hooks": 1, "mode": "Single", "vel": 12.5, "special": "15 Amber"},
        {"name": "Ruby Hook", "tier": "Pre-HM", "hm": 0, "reach": 26.25, "hooks": 1, "mode": "Single", "vel": 12.5, "special": "15 Rubies"},
        {"name": "Fish Hook", "tier": "Pre-HM", "hm": 0, "reach": 25.0, "hooks": 2, "mode": "Simultaneous", "vel": 13, "special": "2 simultaneous hooks (Angler quest reward)"},
        {"name": "Ivy Whip", "tier": "Pre-HM", "hm": 0, "reach": 24.4, "hooks": 3, "mode": "Simultaneous", "vel": 13, "special": "Best easy Pre-HM 3-hook grapple (Jungle Spores + Vines)"},
        {"name": "Candy Cane Hook", "tier": "Pre-HM", "hm": 0, "reach": 24.4, "hooks": 1, "mode": "Single", "vel": 11.5, "special": "Christmas Presents"},
        {"name": "Emerald Hook", "tier": "Pre-HM", "hm": 0, "reach": 23.4, "hooks": 1, "mode": "Single", "vel": 11.5, "special": "15 Emeralds"},
        {"name": "Web Slinger", "tier": "Pre-HM", "hm": 0, "reach": 22.6, "hooks": 8, "mode": "Simultaneous", "vel": 10, "special": "8 simultaneous hooks (most hooks in game · Web Covered Chests)"},
        {"name": "Skeletron Hand", "tier": "Pre-HM", "hm": 0, "reach": 21.9, "hooks": 2, "mode": "Simultaneous", "vel": 15, "special": "Very fast Pre-HM velocity (Skeletron)"},
        {"name": "Sapphire Hook", "tier": "Pre-HM", "hm": 0, "reach": 20.6, "hooks": 1, "mode": "Single", "vel": 11, "special": "15 Sapphires"},
        {"name": "Slime Hook", "tier": "Pre-HM", "hm": 0, "reach": 18.75, "hooks": 3, "mode": "Simultaneous", "vel": 11.5, "special": "3 simultaneous hooks (King Slime)"},
        {"name": "Grappling Hook", "tier": "Pre-HM", "hm": 0, "reach": 18.75, "hooks": 1, "mode": "Single", "vel": 11.5, "special": "Classic craft (Hook + 3 Chains)"},
        {"name": "Squirrel Hook", "tier": "Pre-HM", "hm": 0, "reach": 19.0, "hooks": 1, "mode": "Single", "vel": 11.5, "special": "Can latch onto trees (Zoologist for 2 Gold)"},
        {"name": "Topaz Hook", "tier": "Pre-HM", "hm": 0, "reach": 17.8, "hooks": 1, "mode": "Single", "vel": 10.5, "special": "15 Topaz"},
        {"name": "Amethyst Hook", "tier": "Pre-HM", "hm": 0, "reach": 15.0, "hooks": 1, "mode": "Single", "vel": 10, "special": "Entry gem hook (15 Amethyst)"},
    ],
    "mounts": [
        # Infinite Flight / Endgame Mounts
        {"name": "Witch's Broom", "tier": "Expert / Master", "hm": 1, "speed": 46, "flight": "Infinite", "special": "Infinite flight · Fits through 2×3 doors · Works in water · Best combat mount (Expert Mourning Wood)"},
        {"name": "Shrimpy Truffle", "tier": "Expert / Master", "hm": 1, "speed": 82, "flight": "Infinite", "special": "Infinite flight · 82 mph & +15% DMG in water/rain or <50% HP (Expert Duke Fishron)"},
        {"name": "Cosmic Car Key", "tier": "Hardmode", "hm": 1, "speed": 41, "flight": "Infinite", "special": "Infinite flight UFO · Dismounts in water (Martian Saucer)"},
        {"name": "The Black Spot", "tier": "Master", "hm": 1, "speed": 36, "flight": "Infinite", "special": "Infinite flight Pirate Ship · Available Early HM (Master Flying Dutchman)"},
        {"name": "Drill Containment Unit", "tier": "Endgame", "hm": 1, "speed": 41, "flight": "Infinite", "special": "Infinite flight + fastest block-mining laser in Terraria"},
        # Fast Ground / Hybrid Combat Mounts
        {"name": "Hexxed Branch", "tier": "Master", "hm": 1, "speed": 81, "flight": "None", "special": "Fastest ground running mount (81 mph · Master Mourning Wood)"},
        {"name": "Blessed Apple", "tier": "Hardmode", "hm": 1, "speed": 61, "flight": "None", "special": "61 mph Unicorn · Double jump + ramming dash damage (Hallow Unicorns)"},
        {"name": "Goat Skull", "tier": "Master", "hm": 0, "speed": 61, "flight": "None", "special": "61 mph Goat · Identical speed/charge to Unicorn (Master Wall of Flesh)"},
        {"name": "Lilith's Necklace", "tier": "Hardmode", "hm": 1, "speed": 46, "flight": "None", "special": "Transforms player into a Wolf (keeps 2×3 hitbox · Wolves in Snow)"},
        {"name": "Gelatinous Pillion", "tier": "Hardmode", "hm": 1, "speed": 41, "flight": "Limited", "special": "Short wing flight + ultra-fast vertical fall + bounce on bosses (Queen Slime)"},
        {"name": "Reindeer Bells", "tier": "Hardmode", "hm": 1, "speed": 61, "flight": "Limited", "special": "61 mph sprint + ~2.5s flight (Ice Queen)"},
        {"name": "Scaly Truffle", "tier": "Hardmode", "hm": 1, "speed": 41, "flight": "Limited", "special": "Pigron mount — short flight & glide (Fished in Underground Evil/Hallow Ice)"},
        {"name": "Dark Mage's Tome", "tier": "Master", "hm": 0, "speed": 41, "flight": "Hover", "special": "Hovers above ground & water (Master Dark Mage)"},
        {"name": "Toy Tank", "tier": "Master", "hm": 1, "speed": 31, "flight": "None", "special": "Fires explosive rockets automatically (Master Santa-NK1)"},
        {"name": "Brain Scrambler", "tier": "Hardmode", "hm": 1, "speed": 41, "flight": "None", "special": "Scutlix mount — fires auto-aiming lasers (Martian Madness)"},
        {"name": "Ancient Horn", "tier": "Hardmode", "hm": 1, "speed": 56, "flight": "None", "special": "Basilisk mount — ramming charge + 56 mph (HM Underground Desert)"},
        # Pre-Hardmode Utility & Combat Mounts
        {"name": "Slimy Saddle", "tier": "Pre-HM", "hm": 0, "speed": 21, "flight": "None", "special": "Ultra-fast fall speed + bounces on enemies/bosses + floats in water (King Slime)"},
        {"name": "Superheated Blood", "tier": "Pre-HM", "hm": 0, "speed": 46, "flight": "Swim", "special": "Complete Lava immunity + swims fast in Lava (Lava Fishing)"},
        {"name": "Honeyed Goggles", "tier": "Pre-HM", "hm": 0, "speed": 34, "flight": "Limited", "special": "Early Pre-HM Bee flight (~1.8s flight + slow hover · Queen Bee)"},
        {"name": "Golf Cart Keys", "tier": "Pre-HM", "hm": 0, "speed": 41, "flight": "None", "special": "41 mph + high acceleration + ramming damage (Golfer NPC)"},
        {"name": "Dusty Rawhide Saddle", "tier": "Pre-HM", "hm": 0, "speed": 41, "flight": "None", "special": "41 mph Horse with double jump (Zoologist)"},
        {"name": "Black Studded Saddle", "tier": "Pre-HM", "hm": 0, "speed": 41, "flight": "None", "special": "41 mph Horse with double jump (Zoologist)"},
        {"name": "Royal Gilded Saddle", "tier": "Pre-HM", "hm": 0, "speed": 41, "flight": "None", "special": "41 mph Horse with double jump (Zoologist)"},
        {"name": "Mollusk Whistle", "tier": "Pre-HM", "hm": 0, "speed": 33, "flight": "Swim", "special": "Flamingo — walks on water & 33 mph ground speed (Zoologist)"},
        {"name": "Fuzzy Carrot", "tier": "Pre-HM", "hm": 0, "speed": 38, "flight": "None", "special": "Negates fall damage + high jump (Angler 5th quest)"},
        {"name": "Hardy Saddle", "tier": "Pre-HM", "hm": 0, "speed": 30, "flight": "Swim", "special": "Fast underwater swimming + light (Golden / Titanium Crates)"},
        {"name": "Pogo Stick", "tier": "Pre-HM", "hm": 0, "speed": 24, "flight": "None", "special": "Continuous bouncing jump (Party Girl)"},
    ],
}


def apply_image_and_group_fixes(data: dict) -> int:
    changed = 0
    for item in data.get("items", []):
        ov = IMAGE_OVERRIDES.get(item["name"])
        if ov and item.get("img") != ov:
            item["img"] = ov
            changed += 1
        cls_ov = WEAPON_CLASS_OVERRIDES.get(item["name"])
        if cls_ov:
            st = item.setdefault("st", {})
            if st.get("cls") != cls_ov:
                st["cls"] = cls_ov
                changed += 1
        buy = item.get("buy")
        if buy and buy.get("npcs"):
            cleaned_npcs = []
            for n in buy["npcs"]:
                if n.startswith("seed:"):
                    changed += 1
                    continue
                norm = NPC_NAME_NORMALIZE.get(n, n)
                if norm != n:
                    changed += 1
                if norm not in cleaned_npcs:
                    cleaned_npcs.append(norm)
            buy["npcs"] = cleaned_npcs
    data["npcs"] = NPCS
    data["events"] = EVENTS
    data["bestModifiers"] = BEST_MODIFIERS
    data["modifiers"] = MODIFIERS
    data["buffs"] = BUFFS
    data["fishingGuide"] = FISHING_GUIDE
    data["biomes"] = BIOMES
    data["mobility"] = MOBILITY
    enemies_path = DATA_DIR / "enemies.json"
    if enemies_path.exists():
        data["enemies"] = json.loads(enemies_path.read_text(encoding="utf-8"))
    else:
        data.setdefault("enemies", [])
    demos_path = DATA_DIR / "demo-files.json"
    if demos_path.exists():
        demo_files = json.loads(demos_path.read_text(encoding="utf-8"))
        demo_map = {}
        for fn in demo_files:
            m = re.match(r"^(.+?)_\(demo\)\.(gif|mp4)$", fn, re.I)
            if not m:
                continue
            k = m.group(1).replace("_", " ").lower()
            if k not in demo_map or (m.group(2).lower() == "gif" and not demo_map[k].endswith(".gif")):
                demo_map[k] = fn
        alias_demos = {
            "Format:C": "Format_C_(demo).gif",
            "Anti-Gravity Hook": "Gravity_Hook_(demo).gif",
            "Ultra Absorbent Sponge": "Ultra_Absorbant_Sponge_(demo).gif",
            "Jack 'O Lantern Launcher": "Jack_O'_Lantern_Launcher_(demo).gif",
            "Bug Net": "Bug_Net_and_Golden_Bug_Net_(demo).gif",
            "Golden Bug Net": "Bug_Net_and_Golden_Bug_Net_(demo).gif",
            "Paper Airplane": "Paper_Airplanes_(demo).gif",
            "White Paper Airplane": "Paper_Airplanes_(demo).gif",
        }
        mob_names = {x["name"] for x in MOBILITY.get("hooks", [])} | {x["name"] for x in MOBILITY.get("mounts", [])}
        extra_ok = {
            "Magic Mirror", "Ice Mirror", "Cell Phone", "Shellphone", "Void Bag",
            "Drill Containment Unit", "Portal Gun", "Rod of Discord", "Rod of Harmony",
            "Clentaminator", "Actuation Rod", "The Grand Design", "Bottomless Water Bucket",
            "Ultra Absorbent Sponge", "Staff of Regrowth", "Axe of Regrowth",
            "Gravedigger's Shovel", "Dirt Rod", "Rubblemaker", "Lawn Mower",
            "Bug Net", "Golden Bug Net", "Breathing Reed", "Umbrella", "Tragic Umbrella",
            "Snake Charmer's Flute", "Step Stool", "Digging Molecart", "Lilith's Necklace",
            "Shield of Cthulhu", "Master Ninja Gear", "Yoyo Bag", "Magic Conch", "Demon Conch",
        }
        for item in data.get("items", []):
            item.pop("demo", None)
            in_scope = (
                item.get("cat") in ("weapons", "tools")
                or item["name"] in mob_names
                or item["name"] in extra_ok
                or (item.get("cat") == "summons" and any(re.search(r"mount|minecart", f, re.I) for f in (item.get("fx") or [])))
            )
            if not in_scope:
                continue
            matched = alias_demos.get(item["name"]) or demo_map.get(item["name"].lower())
            if not matched:
                norm = re.sub(r"\s+", " ", item["name"].replace(":", " ")).strip().lower()
                matched = demo_map.get(norm)
            if matched:
                item["demo"] = matched
    for boss in data.get("bosses", []):
        ov = BOSS_IMAGE_OVERRIDES.get(boss["name"])
        if ov and boss.get("img") != ov:
            boss["img"] = ov
            changed += 1
    groups = data.setdefault("anyGroups", {})
    for k, v in EXTRA_ANY_GROUPS.items():
        if k not in groups:
            groups[k] = list(v)
    return changed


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


RARITY_SELL_EQUIP = {
    -13: 50_000, -12: 50_000, -1: 100, 0: 500, 1: 2_000, 2: 5_000, 3: 10_000,
    4: 20_000, 5: 35_000, 6: 50_000, 7: 75_000, 8: 100_000, 9: 100_000,
    10: 150_000, 11: 200_000, 12: 200_000, 13: 200_000,
}

CONSUMABLE_WEAPON_RE = re.compile(
    r"\b(grenade|bomb|dynamite|shuriken|throwing knife|poisoned knife|bone knife|frost daggerfish|javelin|spiky ball|beenade|molotov|star anise|snowball|rotten egg|paper airplane)\b",
    re.I,
)


def enrich_item_metadata(items: list[dict]) -> int:
    """Populate Sell Value (sell), Max Stack (stack), and Journey Research Count (res) for all items."""
    updated = 0
    for it in items:
        name = it["name"]
        low = name.lower()
        cat = it.get("cat", "misc")
        r = it.get("r", 0)
        st = it.get("st") or {}
        src_joined = " ".join(it.get("src") or []).lower()

        # 1. Max Stack (Terraria 1.4.4 unified rules)
        is_consumable_weapon = cat == "weapons" and bool(CONSUMABLE_WEAPON_RE.search(name))
        is_equip = cat in ("weapons", "armor", "accessories", "tools", "vanity") and not is_consumable_weapon
        is_mount_or_pet = cat == "summons" and any(
            k in " ".join(it.get("fx") or []).lower() for k in ("mount", "pet", "minecart", "light")
        )
        stack = 1 if (is_equip or is_mount_or_pet) else 9999
        it["stack"] = stack

        # 2. Journey Mode Research Count (Terraria 1.4.4)
        if "angler's active daily quest" in src_joined:
            res = 2
        elif "treasure bag" in low:
            res = 3
        elif cat == "summons" and not is_mount_or_pet:
            res = 3
        elif "crate" in low and "potion" not in low:
            res = 10 if any(k in low for k in ("wooden", "iron", "golden", "pearlwood", "mythril", "titanium")) else 5
        elif "bug net" in src_joined:
            res = 5
        elif is_equip or is_mount_or_pet or cat == "stations" or low.endswith((" banner", " trophy", " relic", " statue", " pylon", " music box")):
            res = 1
        elif low.endswith(" wall"):
            res = 400
        elif cat == "ammo" or is_consumable_weapon:
            res = 5 if st.get("bait") else 99
        elif cat == "potions":
            if st.get("hp") or st.get("mp"):
                res = 30
            elif any(b in (st.get("buffs") or []) for b in ("Well Fed", "Plenty Satisfied", "Exquisitely Stuffed")):
                res = 5
            else:
                res = 20
        elif low.endswith(" bar"):
            res = 25
        elif low in ("amethyst", "topaz", "sapphire", "emerald", "ruby", "diamond", "amber"):
            res = 15
        elif cat == "materials":
            res = 100 if (low.endswith(" ore") or "wood" in low or low in ("gel", "stone block", "dirt block", "sand block")) else 25
        elif cat == "blocks":
            res = 100
        else:
            res = 1 if r >= 4 else 25
        it["res"] = res

        # 3. Sell Value (exact buy/5 for vendor items, exact known values, clean tier values for equipment)
        if low in ("copper coin", "silver coin", "gold coin", "platinum coin"):
            sell_copper = 0
        elif (it.get("buy") or {}).get("copper", 0) > 0:
            sell_copper = it["buy"]["copper"] // 5
        elif low.startswith("gold ") and "bug net" in src_joined:
            sell_copper = 100_000  # 10 Gold
        elif low.endswith((" trophy", " relic")):
            sell_copper = 10_000  # 1 Gold
        elif low.endswith(" bar"):
            sell_copper = max(150, RARITY_SELL_EQUIP.get(r, 1_000) // 4)
        elif is_equip or is_mount_or_pet:
            sell_copper = RARITY_SELL_EQUIP.get(r, 2_000)
        elif cat == "potions":
            sell_copper = 200 if r <= 2 else 500
        elif "crate" in low and "potion" not in low:
            sell_copper = 10_000 if r >= 2 else 5_000
        elif "bug net" in src_joined:
            sell_copper = 500
        else:
            sell_copper = 0

        if sell_copper > 0:
            it["sell"] = format_coins(sell_copper)
        elif "sell" in it:
            del it["sell"]
        updated += 1
    return updated


def main() -> None:
    json_path = DATA_DIR / "terraria-data.json"
    js_path = DATA_DIR / "terraria-data.js"
    if json_path.exists():
        data = json.loads(json_path.read_text(encoding="utf-8"))
    else:
        raw_js = js_path.read_text(encoding="utf-8").strip()
        prefix = "window.TERRARIA_DATA="
        if raw_js.startswith(prefix):
            raw_js = raw_js[len(prefix):]
        if raw_js.endswith(";"):
            raw_js = raw_js[:-1]
        data = json.loads(raw_js)

    filled = enrich_missing_sources(data["items"])
    img_fixed = apply_image_and_group_fixes(data)
    meta_updated = enrich_item_metadata(data["items"])
    no_src = sum(1 for i in data["items"] if not any(k in i for k in ("rec", "buy", "drops", "loot", "src")))

    json_str = json.dumps(data, separators=(",", ":"), ensure_ascii=False)
    js_path.write_text(f"window.TERRARIA_DATA={json_str};", encoding="utf-8")

    print(
        f"Enriched={filled}, Image/Boss fixes={img_fixed}, Meta={meta_updated}, "
        f"AnyGroups={len(data['anyGroups'])}, NoSrc={no_src}, "
        f"JS={len(json_str)/(1024*1024):.2f} MB"
    )


if __name__ == "__main__":
    main()
