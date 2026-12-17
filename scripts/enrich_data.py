import json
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
    no_src = sum(1 for i in data["items"] if not any(k in i for k in ("rec", "buy", "drops", "loot", "src")))

    json_str = json.dumps(data, separators=(",", ":"), ensure_ascii=False)
    js_path.write_text(f"window.TERRARIA_DATA={json_str};", encoding="utf-8")

    print(
        f"Enriched={filled}, Image/Boss fixes={img_fixed}, "
        f"AnyGroups={len(data['anyGroups'])}, NoSrc={no_src}, "
        f"JS={len(json_str)/(1024*1024):.2f} MB"
    )


if __name__ == "__main__":
    main()
