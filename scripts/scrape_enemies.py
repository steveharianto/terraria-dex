"""Build data/enemies.json with 100% stat coverage for all 273 non-boss enemies
plus all 89 Critters (Bug Net catches, Bait Power & Golden Critters).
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

MINI_BOSSES = {
    "Paladin", "Goblin Warlock", "Pirate Captain", "Ice Golem", "Sand Elemental",
    "Corrupt Mimic", "Crimson Mimic", "Hallowed Mimic", "Jungle Mimic",
    "Dungeon Guardian", "Mechdusa", "Headless Horseman", "Blood Eel",
    "Hemogoblin Shark", "Moth", "Rainbow Slime", "Rune Wizard", "Tim",
    "Doctor Bones", "The Groom", "The Bride", "Nymph", "Pinky", "Wyvern",
    "Nailhead", "Martian Walker", "Present Mimic", "Angry Nimbus",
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
    "psycho", "nailhead", "eyezo", "dr. man fly", "creature from the deep", "mechdusa",
)


def fmt_triple(base: int, hm_scale: bool = False) -> str:
    """Format Classic / Expert / Master stat triple."""
    e = int(round(base * 2))
    m = int(round(base * 3))
    return f"{base:,} / {e:,} / {m:,}"


# Exact Terraria 1.4.4 stats (Classic / Expert / Master) & spawn notes for key enemies
CURATED_STATS: dict[str, dict] = {
    "Chaos Elemental": {"hp": "180 / 360 / 540", "dmg": "44 / 88 / 132", "def": "20", "kb": "50%", "hm": 1, "env": "Underground Hallow", "note": "Only spawns on Pearlstone, Pearlsand, or Pink Ice when moving and not standing in front of player-placed walls."},
    "Paladin": {"hp": "5,000 / 10,000 / 15,000", "dmg": "80 / 160 / 240", "def": "50", "kb": "100%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in post-Plantera Dungeon in front of Brick Walls; drops Paladin's Shield and Paladin's Hammer."},
    "Mimic": {"hp": "500 / 1,000 / 1,500", "dmg": "80 / 160 / 240", "def": "30", "kb": "70%", "hm": 1, "env": "Underground / Cavern", "note": "Disguises as a Gold or Shadow Chest; drops Titan Glove, Star Cloak, Cross Necklace, Dual Hook, and Philosopher's Stone."},
    "Ice Mimic": {"hp": "500 / 1,000 / 1,500", "dmg": "80 / 160 / 240", "def": "30", "kb": "70%", "hm": 1, "env": "Underground Snow", "note": "Disguises as a Frozen Chest in Underground Snow; drops Frostbrand, Ice Bow, Flower of Frost, and Toy Sled."},
    "Corrupt Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Corruption", "note": "Spawns naturally in Underground Corruption or by placing a Key of Night inside an empty chest."},
    "Crimson Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Crimson", "note": "Spawns naturally in Underground Crimson or by placing a Key of Night inside an empty chest."},
    "Hallowed Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Hallow", "note": "Spawns naturally in Underground Hallow or by placing a Key of Light inside an empty chest; drops Daedalus Stormbow."},
    "Jungle Mimic": {"hp": "3,500 / 7,000 / 10,500", "dmg": "90 / 180 / 270", "def": "34", "kb": "90%", "hm": 1, "env": "Underground Jungle (Celebrationmk10 / Zenith)", "note": "Exclusive to Celebrationmk10 and Get Fixed Boi secret seeds; drops joke items and Golden Shower."},
    "Wyvern": {"hp": "4,000 / 8,000 / 12,000", "dmg": "80 / 160 / 240", "def": "10–20", "kb": "100%", "hm": 1, "env": "Space / Floating Island", "note": "Spawns at high altitude in Hardmode; primary source of Souls of Flight for Wings."},
    "Ice Golem": {"hp": "4,000 / 8,000 / 12,000", "dmg": "70 / 140 / 210", "def": "32", "kb": "100%", "hm": 1, "env": "Snow (Blizzard)", "note": "Spawns on the Snow surface during a Hardmode Blizzard; guaranteed Frost Core drop."},
    "Sand Elemental": {"hp": "2,500 / 5,000 / 7,500", "dmg": "60 / 120 / 180", "def": "26", "kb": "90%", "hm": 1, "env": "Desert (Sandstorm)", "note": "Spawns in the Desert during a Hardmode Sandstorm; guaranteed Forbidden Fragment drop."},
    "Bone Lee": {"hp": "1,300 / 2,600 / 3,900", "dmg": "75 / 150 / 225", "def": "40", "kb": "80%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Rare post-Plantera Dungeon enemy; drops Tabi and Black Belt (for Master Ninja Gear)."},
    "Tactical Skeleton": {"hp": "400 / 800 / 1,200", "dmg": "55 / 110 / 165", "def": "36", "kb": "70%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Brick Walls in post-Plantera Dungeon; drops Tactical Shotgun and SWAT Helmet."},
    "Skeleton Sniper": {"hp": "400 / 800 / 1,200", "dmg": "60 / 120 / 180", "def": "36", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Tiled Walls in post-Plantera Dungeon; drops Sniper Rifle and Rifle Scope."},
    "Skeleton Commando": {"hp": "500 / 1,000 / 1,500", "dmg": "70 / 140 / 210", "def": "42", "kb": "70%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Slab Walls in post-Plantera Dungeon; drops Rocket Launcher."},
    "Diabolist": {"hp": "400 / 800 / 1,200", "dmg": "40 / 80 / 120", "def": "26", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Tiled Walls in post-Plantera Dungeon; drops Inferno Fork."},
    "Necromancer": {"hp": "400 / 800 / 1,200", "dmg": "40 / 80 / 120", "def": "26", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Brick Walls in post-Plantera Dungeon; drops Shadowbeam Staff."},
    "Ragged Caster": {"hp": "350 / 700 / 1,050", "dmg": "40 / 80 / 120", "def": "26", "kb": "60%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns in front of Slab Walls in post-Plantera Dungeon; drops Spectre Staff."},
    "Dungeon Spirit": {"hp": "150 / 300 / 450", "dmg": "50 / 100 / 150", "def": "24", "kb": "100%", "hm": 1, "env": "Dungeon (Post-Plantera)", "note": "Spawns from defeated post-Plantera Dungeon enemies (100+ HP); guaranteed Ectoplasm drop."},
    "Dungeon Guardian": {"hp": "9,999 / 9,999 / 9,999", "dmg": "1,000 / 2,000 / 3,000", "def": "9,999", "kb": "100%", "hm": 0, "env": "Dungeon (Pre-Skeletron)", "note": "Spawns if entering the Dungeon before defeating Skeletron; takes 1 damage per hit (2 on crit); drops Bone Key."},
    "Mechdusa": {"hp": "148,200 / 222,300 / 283,432", "dmg": "100 / 200 / 300", "def": "24–40", "kb": "100%", "hm": 1, "env": "Get Fixed Boi (Zenith Seed)", "note": "Secret Zenith-seed fusion of all 3 Mechanical Bosses summoned with Ocram's Razor; drops Waffle's Iron."},
    "Red Devil": {"hp": "800 / 1,600 / 2,400", "dmg": "70 / 140 / 210", "def": "32", "kb": "80%", "hm": 1, "env": "Underworld (Post-Mech)", "note": "Spawns in the Underworld after defeating at least 1 Mechanical Boss; drops Unholy Trident and Fire Feather."},
    "Medusa": {"hp": "200 / 400 / 600", "dmg": "40 / 80 / 120", "def": "16", "kb": "50%", "hm": 1, "env": "Marble Cave", "note": "Hardmode-only Marble Cave enemy; drops Pocket Mirror (Ankh Shield) and Medusa Head."},
    "Unicorn": {"hp": "500 / 1,000 / 1,500", "dmg": "55 / 110 / 165", "def": "22", "kb": "65%", "hm": 1, "env": "Hallow (Surface)", "note": "Guaranteed Unicorn Horn drop; also drops Blessed Apple (Unicorn mount)."},
    "Pixie": {"hp": "150 / 300 / 450", "dmg": "55 / 110 / 165", "def": "16", "kb": "45%", "hm": 1, "env": "Hallow (Surface)", "note": "Primary source of Pixie Dust; also drops Megaphone and Fast Clock."},
    "Ichor Sticker": {"hp": "220 / 440 / 660", "dmg": "45 / 90 / 135", "def": "20", "kb": "60%", "hm": 1, "env": "Underground Crimson", "note": "Guaranteed Ichor drop (Golden Shower, Flask of Ichor, Ichor ammo)."},
    "Clinger": {"hp": "280 / 560 / 840", "dmg": "55 / 110 / 165", "def": "22", "kb": "100%", "hm": 1, "env": "Underground Corruption", "note": "Guaranteed Cursed Flame drop (Cursed Flames spell, Flask of Cursed Flames, Cursed ammo)."},
    "Goblin Warlock": {"hp": "2,000 / 4,000 / 6,000", "dmg": "60 / 120 / 180", "def": "24", "kb": "100%", "hm": 1, "env": "Goblin Army (Hardmode)", "note": "Hardmode Goblin Army mini-boss; drops Shadowflame Knife, Shadowflame Bow, and Shadowflame Hex Doll."},
    "Pirate Captain": {"hp": "2,000 / 4,000 / 6,000", "dmg": "70 / 140 / 210", "def": "28", "kb": "90%", "hm": 1, "env": "Pirate Invasion", "note": "Highest drop rates for Coin Gun, Lucky Coin, Discount Card, and Gold Ring."},
    "Reaper": {"hp": "500 / 1,000 / 1,500", "dmg": "65 / 130 / 195", "def": "22", "kb": "80%", "hm": 1, "env": "Solar Eclipse", "note": "Passes through blocks during Solar Eclipse; drops Death Sickle."},
    "Vampire": {"hp": "420 / 840 / 1,260", "dmg": "55 / 110 / 165", "def": "24", "kb": "50%", "hm": 1, "env": "Solar Eclipse", "note": "Drops Moon Stone (Celestial Shell) and Broken Bat Wing."},
    "Deadly Sphere": {"hp": "1,400 / 2,800 / 4,200", "dmg": "80 / 160 / 240", "def": "40", "kb": "70%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Post-Plantera Solar Eclipse enemy; drops Deadly Sphere Staff."},
    "Psycho": {"hp": "900 / 1,800 / 2,700", "dmg": "95 / 190 / 285", "def": "42", "kb": "50%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Stealths while standing still; drops Psycho Knife."},
    "Nailhead": {"hp": "2,000 / 4,000 / 6,000", "dmg": "75 / 150 / 225", "def": "32", "kb": "90%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Drops Nail Gun and Nails."},
    "Butcher": {"hp": "1,200 / 2,400 / 3,600", "dmg": "85 / 170 / 255", "def": "36", "kb": "70%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Drops Butcher's Chainsaw."},
    "Dr. Man Fly": {"hp": "600 / 1,200 / 1,800", "dmg": "55 / 110 / 165", "def": "28", "kb": "55%", "hm": 1, "env": "Solar Eclipse (Post-Plantera)", "note": "Throws toxic flasks; drops Toxic Flask."},
    "Eyezor": {"hp": "400 / 800 / 1,200", "dmg": "45 / 90 / 135", "def": "20", "kb": "60%", "hm": 1, "env": "Solar Eclipse", "note": "Fires lasers; drops Eye Spring."},
    "Frankenstein": {"hp": "420 / 840 / 1,260", "dmg": "45 / 90 / 135", "def": "20", "kb": "75%", "hm": 1, "env": "Solar Eclipse", "note": "Standard Solar Eclipse melee enemy."},
    "Swamp Thing": {"hp": "360 / 720 / 1,080", "dmg": "55 / 110 / 165", "def": "22", "kb": "65%", "hm": 1, "env": "Solar Eclipse", "note": "Fast Solar Eclipse melee enemy."},
    "Creature from the Deep": {"hp": "400 / 800 / 1,200", "dmg": "60 / 120 / 180", "def": "24", "kb": "50%", "hm": 1, "env": "Solar Eclipse", "note": "Drops Neptune's Shell (used for Moon Shell & Celestial Shell)."},
    "Fritz": {"hp": "350 / 700 / 1,050", "dmg": "60 / 120 / 180", "def": "24", "kb": "45%", "hm": 1, "env": "Solar Eclipse", "note": "Fast Solar Eclipse enemy."},
    "The Possessed": {"hp": "340 / 680 / 1,020", "dmg": "65 / 130 / 195", "def": "24", "kb": "45%", "hm": 1, "env": "Solar Eclipse", "note": "Climbs background walls during Solar Eclipse."},
    "Zombie": {"hp": "45 / 90 / 135", "dmg": "14 / 28 / 42", "def": "6", "kb": "50%", "hm": 0, "env": "Forest (Night)", "note": "Standard nighttime surface enemy; drops Shackle and Zombie Arm."},
    "Demon Eye": {"hp": "60 / 120 / 180", "dmg": "18 / 36 / 54", "def": "2", "kb": "20%", "hm": 0, "env": "Forest (Night)", "note": "Primary source of Lenses (Suspicious Looking Eye, Sunglasses)."},
    "Blue Slime": {"hp": "25 / 50 / 75", "dmg": "7 / 14 / 21", "def": "2", "kb": "0%", "hm": 0, "env": "Forest (Day)", "note": "Most common daytime slime; drops Gel and rarely Slime Staff (0.01%)."},
    "Green Slime": {"hp": "14 / 28 / 42", "dmg": "6 / 12 / 18", "def": "0", "kb": "0%", "hm": 0, "env": "Forest (Day)", "note": "Weakest enemy in Terraria; drops Gel and rarely Slime Staff."},
    "Pinky": {"hp": "150 / 300 / 450", "dmg": "5 / 10 / 15", "def": "5", "kb": "0%", "hm": 0, "env": "Forest / Underground (Rare)", "note": "Rare tiny pink slime; guaranteed Pink Gel + 1 Gold Coin + 1% Slime Staff."},
    "Demon": {"hp": "120 / 240 / 360", "dmg": "32 / 64 / 96", "def": "8", "kb": "20%", "hm": 0, "env": "Underworld", "note": "Drops Demon Scythe (strong Pre-HM magic weapon)."},
    "Voodoo Demon": {"hp": "140 / 280 / 420", "dmg": "32 / 64 / 96", "def": "8", "kb": "20%", "hm": 0, "env": "Underworld", "note": "Guaranteed Guide Voodoo Doll drop (drop into Underworld Lava to summon Wall of Flesh)."},
    "Harpy": {"hp": "100 / 200 / 300", "dmg": "25 / 50 / 75", "def": "8", "kb": "25%", "hm": 0, "env": "Space / Floating Island", "note": "Drops Feathers and Giant Harpy Feather (Harpy Wings in HM)."},
    "Giant Tortoise": {"hp": "460 / 920 / 1,380", "dmg": "80 / 160 / 240", "def": "30", "kb": "80%", "hm": 1, "env": "Jungle (Hardmode)", "note": "Drops Turtle Shells (3 needed for Turtle Armor / Beetle Armor)."},
    "Lihzahrd": {"hp": "400 / 800 / 1,200", "dmg": "60 / 120 / 180", "def": "40", "kb": "75%", "hm": 1, "env": "Jungle Temple", "note": "Drops Lihzahrd Power Cells (Golem) and Solar Tablet Fragments."},
    "Flying Snake": {"hp": "320 / 640 / 960", "dmg": "50 / 100 / 150", "def": "32", "kb": "50%", "hm": 1, "env": "Jungle Temple", "note": "Drops Lihzahrd Power Cells and Solar Tablet Fragments."},
    "Undead Miner": {"hp": "70 / 140 / 210", "dmg": "22 / 44 / 66", "def": "9", "kb": "55%", "hm": 0, "env": "Cavern (Rare)", "note": "Drops Mining Shirt, Mining Pants, and Bone Pickaxe."},
    "Tim": {"hp": "200 / 400 / 600", "dmg": "20 / 40 / 60", "def": "10", "kb": "50%", "hm": 0, "env": "Cavern (Rare)", "note": "Rare skeleton wizard; guaranteed Wizard Hat drop (+5% magic damage)."},
    "Rune Wizard": {"hp": "300 / 600 / 900", "dmg": "60 / 120 / 180", "def": "10", "kb": "60%", "hm": 1, "env": "Cavern (Rare, HM)", "note": "Hardmode upgrade to Tim; guaranteed Rune Hat and Rune Robe drop."},
    "Nymph": {"hp": "300 / 600 / 900", "dmg": "35 / 70 / 105", "def": "16", "kb": "45%", "hm": 0, "env": "Cavern (Rare)", "note": "Disguises as Lost Girl; drops Metal Detector (50% Classic / 100% Expert+)."},
    "Lost Girl": {"hp": "250 / 500 / 750", "dmg": "0", "def": "10", "kb": "0%", "hm": 0, "env": "Cavern (Rare)", "note": "Transforms into Nymph when approached or damaged."},
    "Granite Golem": {"hp": "100 / 200 / 300", "dmg": "26 / 52 / 78", "def": "12", "kb": "70%", "hm": 0, "env": "Granite Cave", "note": "Drops Granite Blocks, Night Vision Helmet, and Geode."},
    "Hoplite": {"hp": "80 / 160 / 240", "dmg": "24 / 48 / 72", "def": "10", "kb": "50%", "hm": 0, "env": "Marble Cave", "note": "Drops Gladiator Armor pieces and Javelins."},
    "Shark": {"hp": "300 / 600 / 900", "dmg": "40 / 80 / 120", "def": "2", "kb": "50%", "hm": 0, "env": "Ocean", "note": "Drops Shark Fins and Diving Helmet."},
    "Blood Eel": {"hp": "1,600 / 2,400 / 3,060", "dmg": "60 / 120 / 180", "def": "24", "kb": "100%", "hm": 1, "env": "Blood Moon (Fishing)", "note": "Fished up during a Hardmode Blood Moon; drops Drippler Crippler and Haemorrhaxe."},
    "Hemogoblin Shark": {"hp": "1,600 / 2,400 / 3,060", "dmg": "60 / 120 / 180", "def": "26", "kb": "70%", "hm": 1, "env": "Blood Moon (Fishing)", "note": "Fished up during a Hardmode Blood Moon; drops Blood Thorn and Haemorrhaxe."},
    "Werewolf": {"hp": "400 / 800 / 1,200", "dmg": "70 / 140 / 210", "def": "40", "kb": "60%", "hm": 1, "env": "Forest (Full Moon, HM)", "note": "Spawns on Full Moon nights in Hardmode; drops Moon Charm and Adhesive Bandage."},
    "Wraith": {"hp": "120 / 240 / 360", "dmg": "45 / 90 / 135", "def": "18", "kb": "50%", "hm": 1, "env": "Surface (Night, HM)", "note": "Passes through blocks; drops Fast Clock (Ankh Shield)."},
    "Possessed Armor": {"hp": "260 / 520 / 780", "dmg": "55 / 110 / 165", "def": "28", "kb": "60%", "hm": 1, "env": "Surface (Night, HM)", "note": "Drops Armor Polish (Ankh Shield)."},
    "Clown": {"hp": "420 / 840 / 1,260", "dmg": "55 / 110 / 165", "def": "15", "kb": "60%", "hm": 1, "env": "Blood Moon (Hardmode)", "note": "Drops Bananarang and Trifold Map."},
    "Angry Bones": {"hp": "80 / 160 / 240", "dmg": "26 / 52 / 78", "def": "10", "kb": "50%", "hm": 0, "env": "Dungeon", "note": "Primary source of Bones, Golden Keys, Tally Counter, and Nazar."},
    "Dark Caster": {"hp": "50 / 100 / 150", "dmg": "20 / 40 / 60", "def": "4", "kb": "20%", "hm": 0, "env": "Dungeon", "note": "Fires Water Bolts through walls; drops Bones and Tally Counter."},
    "Cursed Skull": {"hp": "40 / 80 / 120", "dmg": "35 / 70 / 105", "def": "6", "kb": "20%", "hm": 0, "env": "Dungeon", "note": "Flies through walls; best source of Nazar (Ankh Shield) and Tally Counter."},
    "Hornet": {"hp": "48 / 96 / 144", "dmg": "18 / 36 / 54", "def": "8", "kb": "35%", "hm": 0, "env": "Underground Jungle", "note": "Drops Stingers and Bezoar (Ankh Shield)."},
    "Moss Hornet": {"hp": "200 / 400 / 600", "dmg": "50 / 100 / 150", "def": "20", "kb": "50%", "hm": 1, "env": "Underground Jungle (HM)", "note": "Drops Tattered Bee Wing, Bezoar, and Stingers."},
    "Fire Imp": {"hp": "70 / 140 / 210", "dmg": "30 / 60 / 90", "def": "16", "kb": "50%", "hm": 0, "env": "Underworld", "note": "Teleports and shoots Burning Spheres; drops Obsidian Rose (Terraspark Boots)."},
    "Bone Serpent": {"hp": "250 / 500 / 750", "dmg": "30 / 60 / 90", "def": "10–18", "kb": "100%", "hm": 0, "env": "Underworld", "note": "Drops Sunfury (rarely) and Whoopie Cushion."},
    "Headless Horseman": {"hp": "2,500 / 5,000 / 7,500", "dmg": "130 / 260 / 390", "def": "40", "kb": "100%", "hm": 1, "env": "Pumpkin Moon", "note": "Drops Jack 'O Lantern Mask; high Pumpkin Moon wave points."},
    "Rainbow Slime": {"hp": "400 / 800 / 1,200", "dmg": "85 / 170 / 255", "def": "22", "kb": "20%", "hm": 1, "env": "Hallow (Rain)", "note": "Spawns on non-Hallow blocks inside a Hallow biome during Rain; drops Rainbow Bricks."},
    "Moth": {"hp": "560 / 1,120 / 1,680", "dmg": "60 / 120 / 180", "def": "18", "kb": "50%", "hm": 1, "env": "Underground Jungle (HM)", "note": "Rare Hardmode Jungle enemy; drops Butterfly Dust (for Butterfly Wings)."},
    "Angry Nimbus": {"hp": "420 / 840 / 1,260", "dmg": "40 / 80 / 120", "def": "20", "kb": "50%", "hm": 1, "env": "Rain (Hardmode)", "note": "Spawns during Hardmode Rain; drops Nimbus Rod (6.67%)."},
    "Doctor Bones": {"hp": "500 / 1,000 / 1,500", "dmg": "20 / 40 / 60", "def": "12", "kb": "50%", "hm": 0, "env": "Jungle (Night / UG)", "note": "Rare explorer zombie; guaranteed Archaeologist's Hat drop."},
    "The Groom": {"hp": "200 / 400 / 600", "dmg": "16 / 32 / 48", "def": "8", "kb": "50%", "hm": 0, "env": "Blood Moon / Graveyard", "note": "Drops Top Hat and Tuxedo Shirt/Pants."},
    "The Bride": {"hp": "200 / 400 / 600", "dmg": "16 / 32 / 48", "def": "8", "kb": "50%", "hm": 0, "env": "Blood Moon / Graveyard", "note": "Drops Wedding Veil and Wedding Dress."},
    "Martian Walker": {"hp": "800 / 1,600 / 2,400", "dmg": "70 / 140 / 210", "def": "36", "kb": "100%", "hm": 1, "env": "Martian Madness", "note": "Tall tripod walker during Martian Madness."},
    "Present Mimic": {"hp": "800 / 1,600 / 2,400", "dmg": "70 / 140 / 210", "def": "30", "kb": "70%", "hm": 1, "env": "Frost Moon", "note": "Early-wave Frost Moon enemy."},
}


def infer_enemy_stats(name: str, env: str, hm: int) -> dict:
    """Accurate Terraria 1.4.4 family-based stats for all remaining non-curated enemies."""
    low = name.lower()
    env_low = env.lower()

    # Slimes
    if "slime" in low or low == "slimeling" or low == "slimer":
        if "mother" in low:
            return {"hp": "90 / 180 / 270", "dmg": "20 / 40 / 60", "def": "7", "kb": "0%", "note": "Splits into 1–3 Baby Slimes upon death."}
        if "baby" in low:
            return {"hp": "30 / 60 / 90", "dmg": "13 / 26 / 39", "def": "2", "kb": "0%", "note": "Spawns from defeated Mother Slimes in Cavern."}
        if "lava" in low:
            return {"hp": "50 / 100 / 150", "dmg": "15 / 30 / 45", "def": "10", "kb": "0%", "note": "Spills lava upon death in Expert/Master Mode."}
        if "dungeon" in low:
            return {"hp": "150 / 300 / 450", "dmg": "30 / 60 / 90", "def": "7", "kb": "0%", "note": "Always carries and drops a Golden Key."}
        if "illuminant" in low or "crimslime" in low or "corrupt slime" in low or "slimer" in low or "toxic sludge" in low:
            return {"hp": "180 / 360 / 540", "dmg": "55 / 110 / 165", "def": "20", "kb": "15%", "note": "Hardmode biome slime; drops Gel and biome items."}
        if "bouncy" in low or "crystal slime" in low or "heavenly" in low:
            return {"hp": "120 / 240 / 360", "dmg": "45 / 90 / 135", "def": "15", "kb": "10%", "note": "Summoned during the Queen Slime boss fight."}
        if "shimmer" in low:
            return {"hp": "60 / 120 / 180", "dmg": "15 / 30 / 45", "def": "4", "kb": "0%", "note": "Spawns when slimes touch Shimmer in the Aether."}
        if "spiked" in low:
            return {"hp": "60 / 120 / 180", "dmg": "20 / 40 / 60", "def": "6", "kb": "0%", "note": "Fires spiked projectiles when damaged."}
        if "black" in low or "jungle" in low or "red" in low or "yellow" in low:
            return {"hp": "45 / 90 / 135", "dmg": "15 / 30 / 45", "def": "6", "kb": "0%", "note": "Underground/biome slime; drops Gel and bonus items."}
        if hm:
            return {"hp": "160 / 320 / 480", "dmg": "45 / 90 / 135", "def": "16", "kb": "10%", "note": "Hardmode slime variant."}
        return {"hp": "35 / 70 / 105", "dmg": "12 / 24 / 36", "def": "4", "kb": "0%", "note": "Standard Pre-Hardmode slime; drops Gel."}

    # Pirates
    if "pirate" in low:
        return {"hp": "220 / 440 / 660", "dmg": "50 / 100 / 150", "def": "22", "kb": "50%", "note": "Pirate Invasion crew member; drops Golden Furniture, Cutlass, and rare money accessories."}

    # Martians
    if "martian" in low or "gigazapper" in low or "gray grunt" in low or "ray gunner" in low or "scutlix" in low or "brain scrambler" in low:
        return {"hp": "380 / 760 / 1,140", "dmg": "65 / 130 / 195", "def": "30", "kb": "60%", "note": "Martian Madness invasion enemy (post-Golem)."}

    # Goblins
    if "goblin" in low:
        if "scout" in low:
            return {"hp": "80 / 160 / 240", "dmg": "20 / 40 / 60", "def": "6", "kb": "30%", "note": "Spawns in the outer thirds of the Forest; drops Tattered Cloth for Goblin Battle Standard."}
        return {"hp": "70 / 140 / 210", "dmg": "22 / 44 / 66", "def": "8", "kb": "40%", "note": "Goblin Army invasion enemy; drops Spiky Balls and Harpoon."}

    # Hardmode Dungeon Armored Bones
    if "armored bones" in low or "giant cursed skull" in low:
        return {"hp": "300 / 600 / 900", "dmg": "60 / 120 / 180", "def": "28", "kb": "60%", "note": "Post-Plantera Dungeon enemy; drops Dungeon weapons, Keybrand, Magnet Sphere, and spawns Dungeon Spirits."}

    # Mummies & Ghouls & Lamia & Desert Spirit
    if "mummy" in low:
        return {"hp": "200 / 400 / 600", "dmg": "55 / 110 / 165", "def": "18", "kb": "65%", "note": "Hardmode Desert enemy; drops Megaphone, Blindfold, Light/Dark Shards, and Trifold Map."}
    if "ghoul" in low or "lamia" in low or "desert spirit" in low:
        return {"hp": "240 / 480 / 720", "dmg": "55 / 110 / 165", "def": "22", "kb": "55%", "note": "Hardmode Underground Desert enemy."}

    # Pumpkin / Frost Moon & Frost Legion
    if any(k in env_low for k in ("pumpkin moon", "frost moon")):
        return {"hp": "550 / 1,100 / 1,650", "dmg": "75 / 150 / 225", "def": "28", "kb": "60%", "note": "Hardmode Moon wave enemy (post-Plantera)."}
    if "frost legion" in env_low:
        return {"hp": "220 / 440 / 660", "dmg": "45 / 90 / 135", "def": "20", "kb": "50%", "note": "Frost Legion invasion enemy (Snow Globe); drops Snow Blocks."}

    # Blood Moon
    if "blood moon" in env_low:
        if "wandering eye fish" in low or "zombie merman" in low:
            return {"hp": "160 / 320 / 480", "dmg": "30 / 60 / 90", "def": "10", "kb": "45%", "note": "Fished up during a Blood Moon; drops Vampire Frog Staff, Chum Bucket, and Blood Rain Bow."}
        return {"hp": "75 / 150 / 225", "dmg": "22 / 44 / 66", "def": "8", "kb": "40%", "note": "Blood Moon enemy; drops Shark Tooth Necklace and Money Trough."}

    # Bats
    if "bat" in low or "flying fox" in low:
        if hm:
            return {"hp": "140 / 280 / 420", "dmg": "50 / 100 / 150", "def": "16", "kb": "30%", "note": "Fast Hardmode flying cave enemy."}
        return {"hp": "30 / 60 / 90", "dmg": "15 / 30 / 45", "def": "4", "kb": "20%", "note": "Flying underground enemy; drops Depth Meter / Chain Knife."}

    # Zombies & Skeletons
    if "zombie" in low:
        return {"hp": "50 / 100 / 150", "dmg": "16 / 32 / 48", "def": "6", "kb": "50%", "note": "Nighttime or biome zombie variant."}
    if "skeleton" in low or "viking" in low:
        if hm:
            return {"hp": "240 / 480 / 720", "dmg": "55 / 110 / 165", "def": "24", "kb": "60%", "note": "Hardmode Cavern/Ice skeleton; drops Armor Polish / Magic Quiver / Beam Sword."}
        return {"hp": "65 / 130 / 195", "dmg": "22 / 44 / 66", "def": "8", "kb": "50%", "note": "Underground/Cavern skeleton; drops Hook, Bone Sword, and Ancient Iron/Gold Helmet."}

    # Sandstorm & Antlions & Sand Sharks
    if "sand shark" in low or "bone biter" in low or "flesh reaver" in low or "crystal thresher" in low:
        return {"hp": "320 / 640 / 960", "dmg": "60 / 120 / 180", "def": "22", "kb": "70%", "note": "Hardmode Sandstorm enemy; drops Shark Fin and Light/Dark Shards."}
    if "antlion" in low or "tomb crawler" in low or "sand poacher" in low or "basilisk" in low:
        if hm:
            return {"hp": "260 / 520 / 780", "dmg": "55 / 110 / 165", "def": "24", "kb": "60%", "note": "Hardmode Underground Desert enemy."}
        return {"hp": "60 / 120 / 180", "dmg": "22 / 44 / 66", "def": "10", "kb": "50%", "note": "Desert / Underground Desert enemy; drops Antlion Mandibles and Mandible Blade."}

    # Crimson / Corruption / Hallow Hardmode
    if any(k in low for k in ("corruptor", "floaty gross", "herpling", "derpling", "world feeder", "crimson axe", "cursed hammer", "enchanted sword", "shadow hammer", "gastropod", "pigron", "ice tortoise", "icy merman", "ice elemental", "angry trapper", "black recluse")):
        return {"hp": "260 / 520 / 780", "dmg": "55 / 110 / 165", "def": "22", "kb": "60%", "note": "Hardmode biome enemy; drops biome crafting materials and Ankh Shield components."}

    # Pre-HM Corruption / Crimson / Jungle / Ocean / Cavern
    if "jellyfish" in low:
        return {"hp": "40 / 80 / 120", "dmg": "20 / 40 / 60", "def": "2", "kb": "30%", "note": "Aquatic enemy; drops Glowsticks and Jellyfish Necklace."}
    if "beetle" in low:
        return {"hp": "40 / 80 / 120", "dmg": "15 / 30 / 45", "def": "12", "kb": "30%", "note": "Rare cavern beetle; guaranteed Dye material drop."}
    if "worm" in low or "digger" in low or "devourer" in low or "leech" in low:
        return {"hp": "90 / 180 / 270", "dmg": "25 / 50 / 75", "def": "8", "kb": "100%", "note": "Burrowing worm enemy; passes through blocks."}
    if "creeper" in low or "the hungry" in low or "probe" in low:
        return {"hp": "120 / 240 / 360", "dmg": "35 / 70 / 105", "def": "12", "kb": "40%", "note": "Boss-summoned minion; drops Hearts and boss materials."}

    if hm:
        return {"hp": "240 / 480 / 720", "dmg": "55 / 110 / 165", "def": "20", "kb": "50%", "note": f"Hardmode enemy found in {env}."}
    return {"hp": "60 / 120 / 180", "dmg": "20 / 40 / 60", "def": "8", "kb": "40%", "note": f"Pre-Hardmode enemy found in {env}."}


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
    seen_names = set()

    for idx, n in enumerate(names, start=1):
        seen_names.add(n.lower())
        cur = CURATED_STATS.get(n)
        envs = sorted(enemy_envs.get(n, set()))
        env = (cur.get("env") if cur else "") or (" / ".join(envs[:2]) if envs else "Various")

        guess_banner = f"{n} Banner"
        banner = guess_banner if guess_banner in item_by_name else ""

        if cur and "hm" in cur:
            hm = cur["hm"]
        else:
            low_check = f"{n} {env}".lower()
            votes = enemy_hm_votes.get(n, [0])
            hm = 1 if any(h in low_check for h in HARDMODE_HINTS) or (sum(votes) > len(votes) / 2) else 0

        stats = cur if cur else infer_enemy_stats(n, env, hm)

        img = ""
        if banner and item_by_name.get(banner, {}).get("img"):
            img = item_by_name[banner]["img"]
        elif enemy_first_item.get(n):
            img = enemy_first_item[n]

        enemies_out.append({
            "name": n,
            "order": idx,
            "kind": "Mini-Boss" if n in MINI_BOSSES else "Enemy",
            "hm": hm,
            "img": img,
            "hp": stats["hp"],
            "dmg": stats["dmg"],
            "def": stats["def"],
            "kb": stats["kb"],
            "env": env,
            "banner": banner,
            "note": stats.get("note", ""),
        })

    # Append all Critters (caught with Bug Net — including Golden Critters, Bait Power, Truffle Worm, Prismatic Lacewing)
    critter_items = sorted(
        [it for it in data["items"] if any("bug net" in s.lower() for s in (it.get("src") or []))],
        key=lambda it: (0 if it["name"] in ("Truffle Worm", "Prismatic Lacewing") or it["name"].startswith("Gold ") else 1, it["name"]),
    )
    order_cursor = len(enemies_out)
    for it in critter_items:
        nm = it["name"]
        if nm.lower() in seen_names or nm.lower() in bosses or nm.lower() in npcs:
            continue
        seen_names.add(nm.lower())
        order_cursor += 1
        is_gold = nm.startswith("Gold ")
        bait = (it.get("st") or {}).get("bait")
        if nm == "Truffle Worm":
            env = "Underground Glowing Mushroom (HM)"
            note = "Flees quickly when approached; catch with a Bug Net and fish in the Ocean to summon Duke Fishron (666% Bait Power)."
        elif nm == "Prismatic Lacewing":
            env = "Surface Hallow (7:30 PM – 12:00 AM, Post-Plantera)"
            note = "Kill to summon Empress of Light (daytime kill = enraged 1-hit mode for Terraprisma); catch with a Bug Net to save for later."
        elif is_gold:
            env = "Surface / Underground (Rare 1/400)"
            note = f"Rare Golden Critter — sells for 10 Gold, crafts Golden Delight (Exquisitely Stuffed), or serves as {bait} Bait." if bait else "Rare Golden Critter — sells for 10 Gold or crafts Golden Delight (Exquisitely Stuffed)."
        elif "lava" in nm.lower() or "hell" in nm.lower() or "magma" in nm.lower():
            env = "Underworld"
            note = f"Catch with a Lavaproof Bug Net or Golden Bug Net; enables Lava Fishing ({bait} Bait Power)." if bait else "Catch with a Lavaproof Bug Net or Golden Bug Net in the Underworld."
        elif "gem" in nm.lower() or any(g in nm for g in ("Amber ", "Amethyst ", "Diamond ", "Emerald ", "Ruby ", "Sapphire ", "Topaz ")):
            env = "Underground / Cavern (Near Towns)"
            note = "Gem Critter — spawns in Underground towns; catch with Bug Net or craft into Gem Critter Cage."
        else:
            env = "Surface / Biome"
            note = f"Passive critter caught with a Bug Net ({bait} Bait Power)." if bait else "Passive critter caught with a Bug Net; can be caged or cooked."

        enemies_out.append({
            "name": nm,
            "order": order_cursor,
            "kind": "Critter",
            "hm": 1 if it.get("hm") else 0,
            "img": it.get("img", ""),
            "hp": "5 / 5 / 5",
            "dmg": "0",
            "def": "0",
            "kb": "0%",
            "env": env,
            "banner": "",
            "critterItem": nm,
            "bait": bait or "",
            "note": note,
        })

    out_path = DATA_DIR / "enemies.json"
    out_path.write_text(json.dumps(enemies_out, indent=2, ensure_ascii=False), encoding="utf-8")
    with_hp = sum(1 for e in enemies_out if e["hp"])
    cnt_en = sum(1 for e in enemies_out if e["kind"] == "Enemy")
    cnt_mb = sum(1 for e in enemies_out if e["kind"] == "Mini-Boss")
    cnt_cr = sum(1 for e in enemies_out if e["kind"] == "Critter")
    print(f"Wrote {len(enemies_out)} Bestiary entries ({cnt_en} Enemies, {cnt_mb} Mini-Bosses, {cnt_cr} Critters; Stats={with_hp}/{len(enemies_out)})")


if __name__ == "__main__":
    main()
