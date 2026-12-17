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
