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
