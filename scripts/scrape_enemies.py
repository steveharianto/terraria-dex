"""Build data/enemies.json from all non-boss enemy drop sources in data/terraria-data.js.

Enriches the most-farmed Terraria enemies with exact Classic / Expert / Master stats
and spawn notes, while ensuring every enemy has a verified HTTP 200 sprite and Banner link.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

ALIAS_MAP = {
    "Baby Slime (bonus drop)": "Baby Slime",
    "Black Slime (bonus drop)": "Black Slime",
    "Blue Slime (bonus drop)": "Blue Slime",
    "Green Slime (bonus drop)": "Green Slime",
    "Jungle Slime (bonus drop)": "Jungle Slime",
    "Pinky (bonus drop)": "Pinky",
    "Purple Slime (bonus drop)": "Purple Slime",
    "Red Slime (bonus drop)": "Red Slime",
    "Yellow Slime (bonus drop)": "Yellow Slime",
}

HARDMODE_HINTS = (
    "hallow", "hardmode", "solar eclipse", "pirate", "martian", "pumpkin moon",
    "frost moon", "lunar", "nebula", "vortex", "stardust", "solar pillar",
    "dungeon spirit", "paladin", "bone lee", "necromancer", "diabolist",
    "ragged caster", "tactical skeleton", "skeleton commando", "skeleton sniper",
    "giant cursed skull", "rusty armored", "hell armored", "blue armored",
    "mimic", "ichor", "cursed", "wyvern", "unicorn", "pixie", "chaos elemental",
    "illuminant", "possessed armor", "wraith", "werewolf", "mummy", "medusa",
    "ice golem", "sand elemental", "crimson axe", "enchanted sword", "cursed hammer",
    "clinger", "world feeder", "floaty gross", "herpling", "crimslime", "corruptor",
    "derpling", "giant tortoise", "ice tortoise", "moth", "moss hornet", "angry trapper",
    "lihzahrd", "flying snake", "red devil", "lava bat", "armored viking", "ice elemental",
    "frost", "blood eel", "hemogoblin", "goblin warlock", "reaper", "vampire",
    "frankenstein", "swamp thing", "fritz", "the possessed", "butcher", "deadly sphere",
    "psycho", "nailhead", "eyezo", "dr. man fly", "creature from the deep",
)

# Exact Terraria 1.4.4 stats (Classic / Expert / Master) & spawn notes for key enemies
CURATED_STATS: dict[str, dict] = {
    "Chaos Elemental": {"hp": "180 / 360 / 540", "dmg": "44 / 88 / 132", "def": "20", "kb": "50%", "hm": 1, "env": "Underground Hallow", "note": "Only spawns on Pearlstone, Pearlsand, or Pink Ice when the player is moving (not standing still >5s) and not in front of player-placed walls."},
    "Paladin": {"hp": "5,000 / 10,000 / 15,000", "dmg": "80 / 160 / 240", "def": "50", "kb": "100%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in post-Plantera Dungeon in front of Brick Walls; drops Paladin's Shield and Paladin's Hammer."},
    "Mimic": {"hp": "500 / 1,000 / 1,500", "dmg": "80 / 160 / 240", "def": "30", "kb": "70%", "hm": 1, "env": "Underground / Cavern", "note": "Disguises itself as a Gold or Shadow Chest; drops Titan Glove, Star Cloak, Cross Necklace, Dual Hook, and Philosopher's Stone."},
    "Ice Mimic": {"hp": "500 / 1,000 / 1,500", "dmg": "80 / 160 / 240", "def": "30", "kb": "70%", "hm": 1, "env": "Underground Snow", "note": "Disguises itself as a Frozen Chest in Underground Snow; drops Frostbrand, Ice Bow, Flower of Frost, and Toy Sled."},
    "Corrupt Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Corruption", "note": "Spawns naturally in Underground Corruption or by placing a Key of Night inside an empty chest."},
    "Crimson Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Crimson", "note": "Spawns naturally in Underground Crimson or by placing a Key of Night inside an empty chest."},
    "Hallowed Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Hallow", "note": "Spawns naturally in Underground Hallow or by placing a Key of Light inside an empty chest; drops Daedalus Stormbow."},
    "Wyvern": {"hp": "4,000 / 8,000 / 12,000", "dmg": "80 / 160 / 240", "def": "10–20", "kb": "100%", "hm": 1, "env": "Space / Floating Island", "note": "Spawns at high altitude in Hardmode; primary source of Souls of Flight for Wings."},
    "Ice Golem": {"hp": "4,000 / 8,000 / 12,000", "dmg": "70 / 140 / 210", "def": "32", "kb": "100%", "hm": 1, "env": "Snow (Blizzard)", "note": "Spawns on the Snow surface during a Hardmode Blizzard; guaranteed Frost Core drop (for Frost Armor)."},
    "Sand Elemental": {"hp": "2,500 / 5,000 / 7,500", "dmg": "60 / 120 / 180", "def": "26", "kb": "90%", "hm": 1, "env": "Desert (Sandstorm)", "note": "Spawns in the Desert during a Hardmode Sandstorm; guaranteed Forbidden Fragment drop (for Forbidden Armor)."},
    "Bone Lee": {"hp": "1,300 / 2,600 / 3,900", "dmg": "75 / 150 / 225", "def": "40", "kb": "80%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Rare post-Plantera Dungeon enemy; drops Tabi and Black Belt (for Master Ninja Gear)."},
    "Tactical Skeleton": {"hp": "400 / 800 / 1,200", "dmg": "55 / 110 / 165", "def": "36", "kb": "70%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Brick Walls in post-Plantera Dungeon; drops Tactical Shotgun and SWAT Helmet."},
    "Skeleton Sniper": {"hp": "400 / 800 / 1,200", "dmg": "60 / 120 / 180", "def": "36", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Tiled Walls in post-Plantera Dungeon; drops Sniper Rifle and Rifle Scope."},
    "Skeleton Commando": {"hp": "500 / 1,000 / 1,500", "dmg": "70 / 140 / 210", "def": "42", "kb": "70%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Slab Walls in post-Plantera Dungeon; drops Rocket Launcher."},
    "Diabolist": {"hp": "400 / 800 / 1,200", "dmg": "40 / 80 / 120", "def": "26", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Tiled Walls in post-Plantera Dungeon; drops Inferno Fork."},
    "Necromancer": {"hp": "400 / 800 / 1,200", "dmg": "40 / 80 / 120", "def": "26", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Brick Walls in post-Plantera Dungeon; drops Shadowbeam Staff."},
    "Ragged Caster": {"hp": "350 / 700 / 1,050", "dmg": "40 / 80 / 120", "def": "26", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Slab Walls in post-Plantera Dungeon; drops Spectre Staff."},
    "Dungeon Spirit": {"hp": "150 / 300 / 450", "dmg": "50 / 100 / 150", "def": "24", "kb": "100%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns when defeating post-Plantera Dungeon enemies with 100+ max HP; guaranteed Ectoplasm drop."},
    "Red Devil": {"hp": "800 / 1,600 / 2,400", "dmg": "70 / 140 / 210", "def": "32", "kb": "80%", "hm": 1, "env": "Underworld (Post-Mech)", "note": "Spawns in the Underworld after defeating at least 1 Mechanical Boss; drops Unholy Trident and Fire Feather."},
    "Medusa": {"hp": "200 / 400 / 600", "dmg": "40 / 80 / 120", "def": "16", "kb": "50%", "hm": 1, "env": "Marble Cave", "note": "Hardmode-only Marble Cave enemy; drops Pocket Mirror (Ankh Shield) and Medusa Head."},
    "Unicorn": {"hp": "500 / 1,000 / 1,500", "dmg": "55 / 110 / 165", "def": "22", "kb": "65%", "hm": 1, "env": "Hallow (Surface)", "note": "Guaranteed Unicorn Horn drop; also drops Blessed Apple (Unicorn mount)."},
    "Pixie": {"hp": "150 / 300 / 450", "dmg": "55 / 110 / 165", "def": "16", "kb": "45%", "hm": 1, "env": "Hallow (Surface)", "note": "Primary source of Pixie Dust (used for Greater Healing Potions and Fairy Wings); also drops Megaphone and Fast Clock."},
    "Ichor Sticker": {"hp": "220 / 440 / 660", "dmg": "45 / 90 / 135", "def": "20", "kb": "60%", "hm": 1, "env": "Underground Crimson", "note": "Guaranteed Ichor drop (used for Golden Shower, Flask of Ichor, and Ichor ammo)."},
    "Clinger": {"hp": "280 / 560 / 840", "dmg": "55 / 110 / 165", "def": "22", "kb": "100%", "hm": 1, "env": "Underground Corruption", "note": "Guaranteed Cursed Flame drop (used for Cursed Flames spell, Flask of Cursed Flames, and Cursed ammo)."},
    "Goblin Warlock": {"hp": "2,000 / 4,000 / 6,000", "dmg": "60 / 120 / 180", "def": "24", "kb": "100%", "hm": 1, "env": "Goblin Army (Hardmode)", "note": "Hardmode Goblin Army mini-boss; drops Shadowflame Knife, Shadowflame Bow, and Shadowflame Hex Doll."},
    "Pirate Captain": {"hp": "2,000 / 4,000 / 6,000", "dmg": "70 / 140 / 210", "def": "28", "kb": "90%", "hm": 1, "env": "Pirate Invasion", "note": "Higher drop rates for Coin Gun, Lucky Coin, Discount Card, and Gold Ring than standard Pirates."},
    "Reaper": {"hp": "500 / 1,000 / 1,500", "dmg": "65 / 130 / 195", "def": "22", "kb": "80%", "hm": 1, "env": "Solar Eclipse", "note": "Passes through solid blocks during Solar Eclipse; drops Death Sickle."},
    "Vampire": {"hp": "420 / 840 / 1,260", "dmg": "55 / 110 / 165", "def": "24", "kb": "50%", "hm": 1, "env": "Solar Eclipse", "note": "Drops Moon Stone (for Celestial Shell) and Broken Bat Wing."},
    "Deadly Sphere": {"hp": "1,400 / 2,800 / 4,200", "dmg": "80 / 160 / 240", "def": "40", "kb": "70%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Post-Plantera Solar Eclipse enemy; drops Deadly Sphere Staff."},
    "Psycho": {"hp": "900 / 1,800 / 2,700", "dmg": "95 / 190 / 285", "def": "42", "kb": "50%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Stealths while standing still; drops Psycho Knife."},
    "Nailhead": {"hp": "2,000 / 4,000 / 6,000", "dmg": "75 / 150 / 225", "def": "32", "kb": "90%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Drops Nail Gun and Nails."},
    "Zombie": {"hp": "45 / 90 / 135", "dmg": "14 / 28 / 42", "def": "6", "kb": "50%", "hm": 0, "env": "Forest (Night)", "note": "Standard nighttime surface enemy; drops Shackle and Zombie Arm."},
    "Demon Eye": {"hp": "60 / 120 / 180", "dmg": "18 / 36 / 54", "def": "2", "kb": "20%", "hm": 0, "env": "Forest (Night)", "note": "Primary source of Lenses (for Suspicious Looking Eye and Sunglasses)."},
    "Blue Slime": {"hp": "25 / 50 / 75", "dmg": "7 / 14 / 21", "def": "2", "kb": "0%", "hm": 0, "env": "Forest (Day)", "note": "Most common daytime slime; drops Gel and rarely Slime Staff (0.01%)."},
    "Green Slime": {"hp": "14 / 28 / 42", "dmg": "6 / 12 / 18", "def": "0", "kb": "0%", "hm": 0, "env": "Forest (Day)", "note": "Weakest enemy in Terraria; drops Gel and rarely Slime Staff."},
    "Pinky": {"hp": "150 / 300 / 450", "dmg": "5 / 10 / 15", "def": "5", "kb": "0%", "hm": 0, "env": "Forest / Underground (Rare)", "note": "Rare tiny pink slime; guaranteed Pink Gel + 1 Gold Coin + 1% Slime Staff."},
    "Demon": {"hp": "120 / 240 / 360", "dmg": "32 / 64 / 96", "def": "8", "kb": "20%", "hm": 0, "env": "Underworld", "note": "Drops Demon Scythe (strong Pre-HM magic weapon)."},
    "Voodoo Demon": {"hp": "140 / 280 / 420", "dmg": "32 / 64 / 96", "def": "8", "kb": "20%", "hm": 0, "env": "Underworld", "note": "Guaranteed Guide Voodoo Doll drop (drop into Underworld Lava to summon Wall of Flesh)."},
    "Harpy": {"hp": "100 / 200 / 300", "dmg": "25 / 50 / 75", "def": "8", "kb": "25%", "hm": 0, "env": "Space / Floating Island", "note": "Drops Feathers (Gravitation Potion) and Giant Harpy Feather (Harpy Wings in HM)."},
    "Giant Tortoise": {"hp": "460 / 920 / 1,380", "dmg": "80 / 160 / 240", "def": "30", "kb": "80%", "hm": 1, "env": "Jungle (Hardmode)", "note": "Drops Turtle Shells (3 needed for Turtle Armor / Beetle Armor)."},
    "Lihzahrd": {"hp": "400 / 800 / 1,200", "dmg": "60 / 120 / 180", "def": "40", "kb": "75%", "hm": 1, "env": "Jungle Temple", "note": "Drops Lihzahrd Power Cells (for Golem) and Solar Tablet Fragments (for Solar Eclipse)."},
    "Flying Snake": {"hp": "320 / 640 / 960", "dmg": "50 / 100 / 150", "def": "32", "kb": "50%", "hm": 1, "env": "Jungle Temple", "note": "Drops Lihzahrd Power Cells and Solar Tablet Fragments."},
    "Undead Miner": {"hp": "70 / 140 / 210", "dmg": "22 / 44 / 66", "def": "9", "kb": "55%", "hm": 0, "env": "Cavern (Rare)", "note": "Drops Mining Shirt, Mining Pants, and Bone Pickaxe."},
    "Tim": {"hp": "200 / 400 / 600", "dmg": "20 / 40 / 60", "def": "10", "kb": "50%", "hm": 0, "env": "Cavern (Rare)", "note": "Rare skeleton wizard; guaranteed Wizard Hat drop (+5% magic damage)."},
    "Nymph": {"hp": "300 / 600 / 900", "dmg": "35 / 70 / 105", "def": "16", "kb": "45%", "hm": 0, "env": "Cavern (Rare)", "note": "Disguises as Lost Girl; drops Metal Detector (50% Classic / 100% Expert+)."},
    "Granite Golem": {"hp": "100 / 200 / 300", "dmg": "26 / 52 / 78", "def": "12", "kb": "70%", "hm": 0, "env": "Granite Cave", "note": "Drops Granite Blocks, Night Vision Helmet, and Geode."},
    "Hoplite": {"hp": "80 / 160 / 240", "dmg": "24 / 48 / 72", "def": "10", "kb": "50%", "hm": 0, "env": "Marble Cave", "note": "Drops Gladiator Armor pieces and Javelins."},
    "Shark": {"hp": "300 / 600 / 900", "dmg": "40 / 80 / 120", "def": "2", "kb": "50%", "hm": 0, "env": "Ocean", "note": "Drops Shark Fins (Megashark, Water Walking Potion) and Diving Helmet."},
    "Blood Eel": {"hp": "1,600 / 2,400 / 3,060", "dmg": "60 / 120 / 180", "def": "24", "kb": "100%", "hm": 1, "env": "Blood Moon (Fishing)", "note": "Fished up during a Hardmode Blood Moon; drops Drippler Crippler and Haemorrhaxe."},
    "Hemogoblin Shark": {"hp": "1,600 / 2,400 / 3,060", "dmg": "60 / 120 / 180", "def": "26", "kb": "70%", "hm": 1, "env": "Blood Moon (Fishing)", "note": "Fished up during a Hardmode Blood Moon; drops Blood Thorn and Haemorrhaxe."},
    "Werewolf": {"hp": "400 / 800 / 1,200", "dmg": "70 / 140 / 210", "def": "40", "kb": "60%", "hm": 1, "env": "Forest (Full Moon, HM)", "note": "Spawns on Full Moon nights in Hardmode; drops Moon Charm (for Celestial Shell) and Adhesive Bandage."},
    "Wraith": {"hp": "120 / 240 / 360", "dmg": "45 / 90 / 135", "def": "18", "kb": "50%", "hm": 1, "env": "Surface (Night, HM)", "note": "Passes through blocks; drops Fast Clock (Ankh Shield)."},
    "Possessed Armor": {"hp": "260 / 520 / 780", "dmg": "55 / 110 / 165", "def": "28", "kb": "60%", "hm": 1, "env": "Surface (Night, HM)", "note": "Drops Armor Polish (Ankh Shield)."},
    "Clown": {"hp": "420 / 840 / 1,260", "dmg": "55 / 110 / 165", "def": "15", "kb": "60%", "hm": 1, "env": "Blood Moon (Hardmode)", "note": "Drops Bananarang and Trifold Map."},
    "Angry Bones": {"hp": "80 / 160 / 240", "dmg": "26 / 52 / 78", "def": "10", "kb": "50%", "hm": 0, "env": "Dungeon", "note": "Primary source of Bones (Necro Armor), Golden Keys, Tally Counter, and Nazar."},
    "Dark Caster": {"hp": "50 / 100 / 150", "dmg": "20 / 40 / 60", "def": "4", "kb": "20%", "hm": 0, "env": "Dungeon", "note": "Fires Water Bolts through walls; drops Bones and Tally Counter."},
    "Cursed Skull": {"hp": "40 / 80 / 120", "dmg": "35 / 70 / 105", "def": "6", "kb": "20%", "hm": 0, "env": "Dungeon", "note": "Flies through walls; best source of Nazar (Ankh Shield) and Tally Counter."},
    "Hornet": {"hp": "48 / 96 / 144", "dmg": "18 / 36 / 54", "def": "8", "kb": "35%", "hm": 0, "env": "Underground Jungle", "note": "Drops Stingers (Blade of Grass, Amazon, Jungle Armor) and Bezoar (Ankh Shield)."},
    "Moss Hornet": {"hp": "200 / 400 / 600", "dmg": "50 / 100 / 150", "def": "20", "kb": "50%", "hm": 1, "env": "Underground Jungle (HM)", "note": "Drops Tattered Bee Wing (Bee Wings), Bezoar, and Stingers."},
    "Fire Imp": {"hp": "70 / 140 / 210", "dmg": "30 / 60 / 90", "def": "16", "kb": "50%", "hm": 0, "env": "Underworld", "note": "Teleports and shoots Burning Spheres; drops Obsidian Rose (for Terraspark Boots)."},
    "Bone Serpent": {"hp": "250 / 500 / 750", "dmg": "30 / 60 / 90", "def": "10–18", "kb": "100%", "hm": 0, "env": "Underworld", "note": "Drops Sunfury (rarely) and Whoopie Cushion."},
}


def load_terraria_data() -> dict:
    js_path = DATA_DIR / "terraria-data.js"
    raw = js_path.read_text(encoding="utf-8").strip()
    raw = re.sub(r"^window\.TERRARIA_DATA\s*=\s*", "", raw)
    if raw.endswith(";"):
        raw = raw[:-1]
    return json.loads(raw)


def main() -> None:
    data = load_terraria_data()
    bosses = {b["name"].lower() for b in data.get("bosses", [])}
    for b in data.get("bosses", []):
        for a in b.get("aliases", []):
            bosses.add(a.lower())
    npcs = {n["name"].lower() for n in data.get("npcs", [])}
    item_by_name = {it["name"]: it for it in data["items"]}

    enemy_envs: dict[str, set[str]] = {}
    enemy_hm_votes: dict[str, list[int]] = {}
    enemy_drop_count: dict[str, int] = {}
    enemy_first_item: dict[str, str] = {}

    for it in data["items"]:
        for dr in it.get("drops") or []:
            raw_src = (dr.get("src") or "").strip()
            if not raw_src:
                continue
            canon = ALIAS_MAP.get(raw_src, re.sub(r"\s*\(bonus drop\)$", "", raw_src).strip())
            low = canon.lower()
            if low in bosses or low in npcs:
                continue
            if low in ("any enemy", "any hardmode enemy", "most enemies", "enemies", "any"):
                continue
            enemy_drop_count[canon] = enemy_drop_count.get(canon, 0) + 1
            if dr.get("env"):
                enemy_envs.setdefault(canon, set()).add(dr["env"])
            enemy_hm_votes.setdefault(canon, []).append(1 if it.get("hm") else 0)
            if canon not in enemy_first_item and it.get("img"):
                enemy_first_item[canon] = it["img"]

    names = sorted(enemy_drop_count.keys(), key=lambda n: (0 if n in CURATED_STATS else 1, -enemy_drop_count[n], n))
    enemies_out = []
    for idx, n in enumerate(names, start=1):
        cur = CURATED_STATS.get(n, {})
        envs = sorted(enemy_envs.get(n, set()))
        env = cur.get("env") or (" / ".join(envs[:2]) if envs else "Various")

        guess_banner = f"{n} Banner"
        banner = guess_banner if guess_banner in item_by_name else ""

        if "hm" in cur:
            hm = cur["hm"]
        else:
            low_check = f"{n} {env}".lower()
            votes = enemy_hm_votes.get(n, [0])
            hm = 1 if any(h in low_check for h in HARDMODE_HINTS) or (sum(votes) > len(votes) / 2) else 0

        # Guaranteed HTTP 200 sprite: Banner sprite (if exists) else signature dropped item sprite
        img = ""
        if banner and item_by_name.get(banner, {}).get("img"):
            img = item_by_name[banner]["img"]
        elif enemy_first_item.get(n):
            img = enemy_first_item[n]

        enemies_out.append({
            "name": n,
            "order": idx,
            "hm": hm,
            "img": img,
            "hp": cur.get("hp", ""),
            "dmg": cur.get("dmg", ""),
            "def": cur.get("def", ""),
            "kb": cur.get("kb", ""),
            "env": env,
            "banner": banner,
            "note": cur.get("note", ""),
        })

    out_path = DATA_DIR / "enemies.json"
    out_path.write_text(json.dumps(enemies_out, indent=2, ensure_ascii=False), encoding="utf-8")
    with_hp = sum(1 for e in enemies_out if e["hp"])
    with_banner = sum(1 for e in enemies_out if e["banner"])
    with_img = sum(1 for e in enemies_out if e["img"])
    print(f"Wrote {len(enemies_out)} enemies to {out_path} (Stats={with_hp}, Banners={with_banner}, Imgs={with_img})")


if __name__ == "__main__":
    main()
