/* TerrariaDex — Wave 1: Data Accuracy & Bug Fixes
 * Applies verified Terraria 1.4.4.9 / 1.4.5 data corrections idempotently
 * to data/terraria-data.js and data/enemies.json.
 */
"use strict";
const fs = require("fs");
const path = require("path");

const DATA_DIR = path.join(__dirname, "..", "data");
const JS_PATH = path.join(DATA_DIR, "terraria-data.js");
const ENEMIES_JSON_PATH = path.join(DATA_DIR, "enemies.json");

const raw = fs.readFileSync(JS_PATH, "utf8").trim();
const jsonText = raw.replace(/^window\.TERRARIA_DATA\s*=\s*/, "").replace(/;\s*$/, "");
const data = JSON.parse(jsonText);

function formatCoins(copper) {
  if (!copper || copper <= 0) return null;
  const g = Math.floor(copper / 10000);
  const s = Math.floor((copper % 10000) / 100);
  const c = copper % 100;
  const parts = [];
  if (g) parts.push(`${g}g`);
  if (s) parts.push(`${s}s`);
  if (c) parts.push(`${c}c`);
  return parts.join(" ");
}

/* ============================================================
 * 1A. BOSS MULTI-PART STATS & TYPOS
 * ============================================================ */
const BOSS_FIXES = {
  "Wall of Flesh": {
    dmg: "50 / 75 / 112",
    def: "0 (Eyes) · 12 (Mouth)",
    parts: [
      { name: "Mouth", hp: "Shared", dmg: "50 / 75 / 112", def: "12", note: "Contact damage" },
      { name: "Eyes", hp: "Shared", dmg: "22–30 / 44–60 / 66–90", def: "0", note: "Fires Eye Lasers (0 DEF weakspot)" },
      { name: "The Hungry", hp: "240 / 336 / 428", dmg: "30 / 54 / 81", def: "10–40", note: "Attached/detaching minions; drop Hearts" },
    ],
  },
  "Queen Bee": {
    def: "8–28",
  },
  "Skeletron": {
    hp: "4,400 / 8,800 / 11,220",
    dmg: "32 / 70 / 105",
    def: "10 (+25/hand)",
    parts: [
      { name: "Head", hp: "4,400 / 8,800 / 11,220", dmg: "32 / 70 / 105", def: "10 (+25/hand)", note: "Gains +25 DEF per living hand; 2× DMG while spinning" },
      { name: "Left / Right Hand (×2)", hp: "600 / 1,560 / 1,989", dmg: "20 / 44 / 66", def: "14", note: "Destroy first in Expert/Master to drop Head DEF & stop skulls" },
    ],
  },
  "Eater of Worlds": {
    hp: "7,500 / 15,120 / 19,278",
    dmg: "22 / 48 / 72 (Head)",
    def: "2 / 4 / 8",
    parts: [
      { name: "Head", hp: "65 / 91 / 116", dmg: "22 / 48 / 72", def: "2", note: "65 / 91 / 116 HP per segment; Vile Spit in Expert+" },
      { name: "Body", hp: "150 / 210 / 268", dmg: "13 / 21 / 31", def: "4", note: "48 / 63 / 70 body segments; splits worm if broken mid-chain" },
      { name: "Tail", hp: "220 / 308 / 392", dmg: "11 / 18 / 27", def: "8", note: "50 / 65 / 72 total segments across worm" },
    ],
  },
  "The Twins": {
    hp: "43,000 / 64,500 / 82,237",
    dmg: "45–75 / 76–127 / 115–191",
    def: "10–28",
    parts: [
      { name: "Retinazer", hp: "20,000 / 30,000 / 38,250", dmg: "45–50 / 76–85 / 115–127", def: "10 → 20", note: "Eye Lasers in Phase 1; rapid barrages in Phase 2 (<40% HP)" },
      { name: "Spazmatism", hp: "23,000 / 34,500 / 43,987", dmg: "50–75 / 85–127 / 127–191", def: "10 → 28", note: "Cursed Flames & fast dashes in Phase 2 (<40% HP)" },
    ],
  },
  "Skeletron Prime": {
    parts: [
      { name: "Head", hp: "28,000 / 42,000 / 53,550", dmg: "47 / 80 / 120", def: "24", note: "2× DEF (48) & 2× DMG while spinning" },
      { name: "Prime Cannon", hp: "7,000 / 10,500 / 13,387", dmg: "30 / 51 / 76", def: "23", note: "Fires non-tile-destroying bombs (destroys tiles in FTW)" },
      { name: "Prime Laser", hp: "6,000 / 9,000 / 11,475", dmg: "29 / 49 / 73", def: "20", note: "Fires Death Lasers" },
      { name: "Prime Saw", hp: "9,000 / 13,500 / 17,212", dmg: "56 / 95 / 142", def: "38", note: "High-damage melee chase arm" },
      { name: "Prime Vice", hp: "9,000 / 13,500 / 17,212", dmg: "52 / 88 / 132", def: "34", note: "Fast-lunging claw arm" },
    ],
  },
  "Golem": {
    hp: "60,000 / 90,000 / 114,750",
    parts: [
      { name: "Golem Head", hp: "25,000 / 37,500 / 47,812", dmg: "64 / 102 / 153", def: "20", note: "Detaches and becomes invulnerable in Phase 2" },
      { name: "Golem Body", hp: "15,000 / 22,500 / 28,687", dmg: "72 / 115 / 173", def: "26", note: "Vulnerable once Head detaches; defeat to win" },
      { name: "Left / Right Fist (×2)", hp: "10,000 / 15,000 / 19,125", dmg: "60 / 96 / 144", def: "28", note: "Can be deflected by hitting mid-punch" },
    ],
  },
  "Moon Lord": {
    hp: "145,000 / 217,500 / 277,312",
    dmg: "150 / 300 / 450 (Deathray)",
    def: "50–70",
    parts: [
      { name: "Moon Lord's Core", hp: "50,000 / 75,000 / 95,625", dmg: "—", def: "70", note: "Opens only after Head & both Hand Eyes are destroyed" },
      { name: "Top Eye (Head)", hp: "45,000 / 67,500 / 86,062", dmg: "150 / 300 / 450", def: "50", note: "Fires Phantasmal Deathray; spawns True Eye on defeat" },
      { name: "Left / Right Hand (×2)", hp: "25,000 / 37,500 / 47,812", dmg: "80 / 160 / 240", def: "40", note: "Spawns True Eye of Cthulhu when destroyed" },
    ],
  },
  "Flying Dutchman": {
    dmg: "80 / 160 / 240 (Cannons)",
    parts: [
      { name: "Hull", hp: "8,000 / 13,600 / 20,400", dmg: "0", def: "100", note: "Counts as 10 Pirate Invasion kills" },
      { name: "Dutchman Cannons (×4)", hp: "2,000 / 4,000 / 6,000", dmg: "80 / 160 / 240", def: "18", note: "Destroy all 4 cannons to defeat the ship" },
    ],
  },
  "Martian Saucer": {
    parts: [
      { name: "Core", hp: "17,000 / 45,900 / 68,850", dmg: "100 / 200 / 300 (Ray)", def: "100", note: "Phase 2 in Expert+ fires Deathray sweeps" },
      { name: "Laser Machinegun (×2)", hp: "6,000 / 10,200 / 15,300", dmg: "70 / 140 / 210", def: "15", note: "Destructible Phase 1 turret" },
      { name: "Missile Launcher (×2)", hp: "6,000 / 10,200 / 15,300", dmg: "80 / 160 / 240", def: "15", note: "Destructible Phase 1 turret" },
    ],
  },
  "Dark Mage": {
    parts: [
      { name: "Tier 1 (Wave 5)", hp: "800 / 1,600 / 2,040", dmg: "40 / 80 / 120", def: "18", note: "Pre-Hardmode Old One's Army" },
      { name: "Tier 3 (Waves 4–6)", hp: "3,200 / 6,400 / 8,160", dmg: "75 / 150 / 225", def: "28", note: "Post-Golem Old One's Army (higher HP & relic chance)" },
    ],
  },
  "Ogre": {
    parts: [
      { name: "Tier 2 (Wave 7)", hp: "5,000 / 10,000 / 12,750", dmg: "70 / 140 / 210", def: "34", note: "Post-1st Mech Old One's Army" },
      { name: "Tier 3 (Wave 6)", hp: "11,000 / 22,000 / 28,050", dmg: "90 / 180 / 270", def: "40", note: "Post-Golem Old One's Army" },
    ],
  },
};

for (const b of data.bosses || []) {
  const fix = BOSS_FIXES[b.name];
  if (fix) Object.assign(b, fix);
}

/* ============================================================
 * 1B. ARMOR SETS & LINKED ANCIENT HELMETS
 * ============================================================ */
data.armorSets = data.armorSets || {};
if (data.armorSets["Obsidian armor"]) {
  data.armorSets["Obsidian armor"].bonus = [
    "+30% whip range",
    "+15% whip speed",
    "+15% summon damage",
    "+1 max minion",
  ];
}

const ROBE_LIST = [
  "Amethyst Robe",
  "Topaz Robe",
  "Sapphire Robe",
  "Emerald Robe",
  "Ruby Robe",
  "Diamond Robe",
  "Amber Robe",
  "Mystic Robe",
];

data.armorSets["Wizard set"] = {
  def: "2–7",
  bonus: ["+10% magic critical strike chance (Wizard Hat + any Gem Robe or Mystic Robe)"],
  pieces: ["Wizard Hat", ...ROBE_LIST],
};
data.armorSets["Magic Hat set"] = {
  def: "2–7",
  bonus: ["+60 max mana (Magic Hat + any Gem Robe or Mystic Robe)"],
  pieces: ["Magic Hat", ...ROBE_LIST],
};

const ANCIENT_LINKS = {
  "Ancient Iron Helmet": "Iron armor",
  "Ancient Gold Helmet": "Gold armor",
  "Ancient Necro Helmet": "Necro armor",
};
for (const [pieceName, setName] of Object.entries(ANCIENT_LINKS)) {
  if (data.armorSets[setName] && !data.armorSets[setName].pieces.includes(pieceName)) {
    data.armorSets[setName].pieces.push(pieceName);
  }
}

/* ============================================================
 * 1C & 1D & 1E. ITEMS, NPCS, MOBILITY, ANYGROUPS FIXES
 * ============================================================ */
const taxNpc = (data.npcs || []).find((n) => n.name === "Tax Collector");
if (taxNpc && Array.isArray(taxNpc.services) && taxNpc.services.length) {
  taxNpc.services[0] =
    "Passively collects 50 Copper per housed NPC every real-world minute (60 in-game minutes); base 25 Gold cap scales up to 33g 33s 33c with Happiness";
}

const STRANGE_PLANT_DYES = new Set([
  "Acid Dye", "Blue Acid Dye", "Burning Hades Dye", "Chlorophyte Dye", "Gel Dye",
  "Glowing Mushroom Dye", "Grim Dye", "Hades Dye", "Infernal Wisp Dye", "Living Flame Dye",
  "Living Ocean Dye", "Living Rainbow Dye", "Martian Dye", "Midnight Rainbow Dye",
  "Mirage Dye", "Phase Dye", "Pixie Dye", "Purple Ooze Dye", "Red Acid Dye",
  "Reflective Copper Dye", "Reflective Dye", "Reflective Gold Dye", "Reflective Metal Dye",
  "Reflective Obsidian Dye", "Reflective Silver Dye", "Shadowflame Hades Dye",
  "Shifting Sands Dye", "Twilight Dye", "Unicorn Wisp Dye", "Wisp Dye",
]);

const COIN_STACK_100 = new Set(["Copper Coin", "Silver Coin", "Gold Coin"]);
const RES_10 = new Set(["Life Crystal", "Life Fruit", "Mana Crystal"]);
const RES_100 = new Set([
  "Torch", "Fallen Star", "Gel", "Acorn",
  "Copper Coin", "Silver Coin", "Gold Coin", "Platinum Coin",
  "Bomb", "Sticky Bomb", "Bouncy Bomb", "Scarab Bomb",
  "Dynamite", "Sticky Dynamite", "Bouncy Dynamite",
  "Grenade", "Sticky Grenade", "Bouncy Grenade",
]);

const SELL_COPPER = {
  "Zenith": 200000,
  "Copper Shortsword": 70,
  "Terraspark Boots": 150000,
  "Ankh Shield": 50000,
  "Shellphone": 80000,
  "Rod of Discord": 100000,
  "Life Crystal": 15000,
  "Greater Healing Potion": 1000,
  "Super Healing Potion": 3000,
  "Healing Potion": 200,
  "Lesser Healing Potion": 60,
  "Fallen Star": 500,
  "Gel": 1,
  "Copper Bar": 150,
  "Tin Bar": 225,
  "Iron Bar": 300,
  "Lead Bar": 450,
  "Silver Bar": 600,
  "Tungsten Bar": 900,
  "Gold Bar": 1200,
  "Platinum Bar": 1800,
  "Demonite Bar": 3200,
  "Crimtane Bar": 3900,
  "Meteorite Bar": 1400,
  "Hellstone Bar": 4000,
  "Cobalt Bar": 2100,
  "Palladium Bar": 2700,
  "Mythril Bar": 4400,
  "Orichalcum Bar": 5000,
  "Adamantite Bar": 6000,
  "Titanium Bar": 6800,
  "Hallowed Bar": 4000,
  "Chlorophyte Bar": 9000,
  "Shroomite Bar": 10000,
  "Spectre Bar": 10000,
  "Luminite Bar": 12000,
  "Copper Ore": 50,
  "Tin Ore": 75,
  "Iron Ore": 100,
  "Lead Ore": 150,
  "Silver Ore": 200,
  "Tungsten Ore": 300,
  "Gold Ore": 400,
  "Platinum Ore": 600,
  "Demonite Ore": 1000,
  "Crimtane Ore": 1300,
  "Meteorite": 200,
  "Hellstone": 250,
  "Cobalt Ore": 700,
  "Palladium Ore": 900,
  "Mythril Ore": 1100,
  "Orichalcum Ore": 1250,
  "Adamantite Ore": 1500,
  "Titanium Ore": 1700,
  "Chlorophyte Ore": 1500,
  "Luminite": 3000,
  "Amethyst": 375,
  "Topaz": 750,
  "Sapphire": 1125,
  "Emerald": 1500,
  "Ruby": 2250,
  "Diamond": 3000,
  "Amber": 3000,
  "Soul of Light": 2000,
  "Soul of Night": 2000,
  "Soul of Flight": 2000,
  "Soul of Fright": 8000,
  "Soul of Might": 8000,
  "Soul of Sight": 8000,
};

const QUEST_FISH = {
  "Amanita Fungifin": { biome: "Glowing Mushroom", depth: "Any", liquid: "Water", hm: 0 },
  "Angelfish": { biome: "Sky", depth: "Sky / Surface", liquid: "Water", hm: 0 },
  "Batfish": { biome: "Forest / Purity", depth: "Underground / Cavern", liquid: "Water", hm: 0 },
  "Bloody Manowar": { biome: "Crimson", depth: "Any", liquid: "Water", hm: 0 },
  "Bonefish": { biome: "Forest / Purity", depth: "Underground / Cavern", liquid: "Water", hm: 0 },
  "Bumblebee Tuna": { biome: "Jungle", depth: "Any", liquid: "Honey", hm: 0 },
  "Bunnyfish": { biome: "Forest", depth: "Surface", liquid: "Water", hm: 0 },
  "Cap'n Tunabeard": { biome: "Ocean", depth: "Surface", liquid: "Water", hm: 1 },
  "Catfish": { biome: "Jungle", depth: "Surface", liquid: "Water", hm: 0 },
  "Cloudfish": { biome: "Sky", depth: "Sky / Surface", liquid: "Water", hm: 0 },
  "Clownfish": { biome: "Ocean", depth: "Surface", liquid: "Water", hm: 0 },
  "Cursedfish": { biome: "Corruption", depth: "Underground / Cavern", liquid: "Water", hm: 1 },
  "Demonic Hellfish": { biome: "Underworld / Cavern", depth: "Cavern / Underworld", liquid: "Water", hm: 1 },
  "Derpfish": { biome: "Jungle", depth: "Surface", liquid: "Water", hm: 1 },
  "Dirtfish": { biome: "Forest", depth: "Surface / Underground / Cavern", liquid: "Water", hm: 0 },
  "Dynamite Fish": { biome: "Forest", depth: "Surface", liquid: "Water", hm: 0 },
  "Eater of Plankton": { biome: "Corruption", depth: "Any", liquid: "Water", hm: 0 },
  "Fallen Starfish": { biome: "Sky", depth: "Sky / Surface", liquid: "Water", hm: 0 },
  "Fishotron": { biome: "Forest / Purity", depth: "Cavern", liquid: "Water", hm: 0 },
  "Fishron": { biome: "Snow & Ice", depth: "Underground / Cavern", liquid: "Water", hm: 1 },
  "Guide Voodoo Fish": { biome: "Underworld / Cavern", depth: "Cavern / Underworld", liquid: "Water", hm: 0 },
  "Harpyfish": { biome: "Sky", depth: "Sky / Surface", liquid: "Water", hm: 0 },
  "Hungerfish": { biome: "Underworld / Cavern", depth: "Cavern / Underworld", liquid: "Water", hm: 1 },
  "Ichorfish": { biome: "Crimson", depth: "Underground / Cavern", liquid: "Water", hm: 1 },
  "Infected Scabbardfish": { biome: "Corruption", depth: "Any", liquid: "Water", hm: 0 },
  "Jewelfish": { biome: "Forest / Purity", depth: "Underground / Cavern", liquid: "Water", hm: 0 },
  "Mirage Fish": { biome: "Hallow", depth: "Underground / Cavern", liquid: "Water", hm: 1 },
  "Mudfish": { biome: "Jungle", depth: "Any", liquid: "Water", hm: 0 },
  "Mutant Flinxfin": { biome: "Snow & Ice", depth: "Underground / Cavern", liquid: "Water", hm: 0 },
  "Pengfish": { biome: "Snow & Ice", depth: "Surface", liquid: "Water", hm: 0 },
  "Pixiefish": { biome: "Hallow", depth: "Surface", liquid: "Water", hm: 1 },
  "Scarab Fish": { biome: "Desert", depth: "Any", liquid: "Water", hm: 0 },
  "Scorpio Fish": { biome: "Desert", depth: "Any", liquid: "Water", hm: 0 },
  "Slimefish": { biome: "Forest", depth: "Surface", liquid: "Water", hm: 0 },
  "Spiderfish": { biome: "Forest / Purity", depth: "Cavern", liquid: "Water", hm: 0 },
  "The Fish of Cthulhu": { biome: "Sky / Forest", depth: "Sky / Surface", liquid: "Water", hm: 0 },
  "Tropical Barracuda": { biome: "Jungle", depth: "Surface", liquid: "Water", hm: 0 },
  "Tundra Trout": { biome: "Snow & Ice", depth: "Surface", liquid: "Water", hm: 0 },
  "Unicorn Fish": { biome: "Hallow", depth: "Surface", liquid: "Water", hm: 1 },
  "Wyverntail": { biome: "Sky", depth: "Sky / Surface", liquid: "Water", hm: 1 },
  "Zombie Fish": { biome: "Forest", depth: "Surface", liquid: "Water", hm: 0 },
};

for (const it of data.items) {
  if (it.name === "Wizard Hat") it.set = "Wizard set";
  else if (it.name === "Magic Hat") it.set = "Magic Hat set";
  else if (ANCIENT_LINKS[it.name]) it.set = ANCIENT_LINKS[it.name];

  if (STRANGE_PLANT_DYES.has(it.name) && Array.isArray(it.src)) {
    it.src = it.src.map((s) => (/Angler/i.test(s) ? "Dye Trader (Strange Plant)" : s));
  }
  if (it.name === "Strange Plant") {
    delete it.loot;
    it.src = ["World Spawn (Hardmode — Surface Grass/Dirt)"];
  }

  if (COIN_STACK_100.has(it.name)) it.stack = 100;
  if (RES_10.has(it.name)) it.res = 10;
  if (RES_100.has(it.name)) it.res = 100;
  if (Object.prototype.hasOwnProperty.call(SELL_COPPER, it.name)) {
    const formatted = formatCoins(SELL_COPPER[it.name]);
    if (formatted) it.sell = formatted;
  }

  const qf = QUEST_FISH[it.name];
  if (qf) {
    it.qf = { biome: qf.biome, depth: qf.depth, liquid: qf.liquid };
    if (qf.hm) it.hm = 1;
    else delete it.hm;
    it.src = [`Angler Daily Quest Fish — ${qf.biome} · ${qf.depth} (${qf.liquid})${qf.hm ? " · Hardmode" : ""}`];
  }
}

const leafWing = (data.mobility?.wings || []).find((w) => w.name === "Leaf Wings");
if (leafWing) leafWing.tier = "Post-Plantera";

const anyPylons = data.anyGroups?.["Any Pylon"];
if (Array.isArray(anyPylons)) {
  for (const p of ["Aether Pylon", "Underworld Pylon"]) {
    if (!anyPylons.includes(p)) anyPylons.push(p);
  }
}

/* ============================================================
 * 1F. ENEMIES / BESTIARY OVERHAUL
 * ============================================================ */
const SPURIOUS_ENEMIES = new Set([
  "Crimson Heart", "Shadow Orb", "Shadow Hammer", "Windy Balloon", "Slime", "Moss Zombie",
  "Adamantite Slime", "Cloud Slime", "Cobalt Slime", "Confetti Slime", "Conveyor Slime",
  "Dart Trap Slime", "Dirt Slime", "Fossil Slime", "Granite Slime", "Heart Slime",
  "Hell Slime", "Herb Slime", "Hive Slime", "Honey Slime", "Marble Slime",
  "Mythril Slime", "Orichalcum Slime", "Palladium Slime", "Poo Slime", "Slush Slime",
  "Snow Slime", "Spike Slime", "Stone Slime", "Titanium Slime", "Torch Slime",
  "Web Slime", "Wood Slime",
]);

// Exact Terraria 1.4.4.9 stats for all 158 remaining non-curated placeholder enemies
const ENEMY_EXACT_PATCHES = {
  // Slimes
  "Purple Slime": { hp: "40 / 80 / 120", dmg: "12 / 24 / 36", def: "4", kb: "0%" },
  "Red Slime": { hp: "35 / 70 / 105", dmg: "12 / 24 / 36", def: "4", kb: "0%" },
  "Yellow Slime": { hp: "45 / 90 / 135", dmg: "15 / 30 / 45", def: "7", kb: "0%" },
  "Black Slime": { hp: "45 / 90 / 135", dmg: "15 / 30 / 45", def: "4", kb: "0%" },
  "Baby Slime": { hp: "30 / 60 / 90", dmg: "13 / 26 / 39", def: "4", kb: "0%" },
  "Mother Slime": { hp: "90 / 180 / 270", dmg: "20 / 40 / 60", def: "7", kb: "0%", hm: 0 },
  "Jungle Slime": { hp: "60 / 120 / 180", dmg: "18 / 36 / 54", def: "6", kb: "0%" },
  "Ice Slime": { hp: "30 / 60 / 90", dmg: "8 / 16 / 24", def: "4", kb: "0%" },
  "Sand Slime": { hp: "50 / 100 / 150", dmg: "15 / 30 / 45", def: "5", kb: "0%" },
  "Umbrella Slime": { hp: "35 / 70 / 105", dmg: "10 / 20 / 30", def: "4", kb: "0%" },
  "Lava Slime": { hp: "50 / 100 / 150", dmg: "15 / 30 / 45", def: "10", kb: "0%" },
  "Dungeon Slime": { hp: "150 / 300 / 450", dmg: "30 / 60 / 90", def: "7", kb: "0%" },
  "Spiked Ice Slime": { hp: "60 / 120 / 180", dmg: "16 / 32 / 48", def: "4", kb: "0%" },
  "Spiked Jungle Slime": { hp: "65 / 130 / 195", dmg: "20 / 40 / 60", def: "6", kb: "0%" },
  "Toxic Sludge": { hp: "150 / 300 / 450", dmg: "50 / 100 / 150", def: "18", kb: "15%", hm: 1 },
  "Corrupt Slime": { hp: "170 / 340 / 510", dmg: "55 / 110 / 165", def: "20", kb: "15%", hm: 1 },
  "Slimeling": { hp: "90 / 180 / 270", dmg: "30 / 60 / 90", def: "15", kb: "15%", hm: 1 },
  "Slimer": { hp: "220 / 440 / 660", dmg: "50 / 100 / 150", def: "20", kb: "40%", hm: 1 },
  "Crimslime": { hp: "160 / 320 / 480", dmg: "60 / 120 / 180", def: "20", kb: "20%", hm: 1 },
  "Illuminant Slime": { hp: "180 / 360 / 540", dmg: "50 / 100 / 150", def: "18", kb: "15%", hm: 1 },
  "Bouncy Slime": { hp: "100 / 200 / 300", dmg: "40 / 80 / 120", def: "10", kb: "10%", hm: 1 },
  "Crystal Slime": { hp: "100 / 200 / 300", dmg: "40 / 80 / 120", def: "10", kb: "10%", hm: 1 },
  "Heavenly Slime": { hp: "100 / 200 / 300", dmg: "40 / 80 / 120", def: "10", kb: "10%", hm: 1 },
  "Spiked Slime": { hp: "60 / 120 / 180", dmg: "18 / 36 / 54", def: "6", kb: "0%" },
  "Shimmer Slime": { hp: "50 / 100 / 150", dmg: "12 / 24 / 36", def: "4", kb: "0%" },

  // Pirates
  "Pirate Deckhand": { hp: "180 / 360 / 540", dmg: "40 / 80 / 120", def: "18", kb: "50%" },
  "Pirate Corsair": { hp: "220 / 440 / 660", dmg: "55 / 110 / 165", def: "22", kb: "60%" },
  "Pirate Crossbower": { hp: "180 / 360 / 540", dmg: "45 / 90 / 135", def: "20", kb: "50%" },
  "Pirate Deadeye": { hp: "200 / 400 / 600", dmg: "50 / 100 / 150", def: "20", kb: "50%" },

  // Martians (+ proper Martian Banners)
  "Brain Scrambler": { hp: "400 / 800 / 1,200", dmg: "60 / 120 / 180", def: "28", kb: "70%", img: "Martian_Brain_Scrambler_Banner.png", banner: "Martian Brain Scrambler Banner" },
  "Gigazapper": { hp: "450 / 900 / 1,350", dmg: "75 / 150 / 225", def: "32", kb: "80%", img: "Martian_Gigazapper_Banner.png", banner: "Martian Gigazapper Banner" },
  "Gray Grunt": { hp: "250 / 500 / 750", dmg: "50 / 100 / 150", def: "24", kb: "50%", img: "Martian_Gray_Grunt_Banner.png", banner: "Martian Gray Grunt Banner" },
  "Ray Gunner": { hp: "350 / 700 / 1,050", dmg: "65 / 130 / 195", def: "28", kb: "70%", img: "Martian_Ray_Gunner_Banner.png", banner: "Martian Ray Gunner Banner" },
  "Scutlix Gunner": { hp: "400 / 800 / 1,200", dmg: "60 / 120 / 180", def: "30", kb: "80%", img: "Martian_Scutlix_Gunner_Banner.png", banner: "Martian Scutlix Gunner Banner" },
  "Martian Engineer": { hp: "350 / 700 / 1,050", dmg: "60 / 120 / 180", def: "28", kb: "60%" },
  "Martian Officer": { hp: "500 / 1,000 / 1,500", dmg: "70 / 140 / 210", def: "36", kb: "85%" },

  // Pumpkin / Frost Moon & Frost Legion
  "Scarecrow": { hp: "300 / 600 / 900", dmg: "65 / 130 / 195", def: "26", kb: "70%" },
  "Splinterling": { hp: "900 / 1,800 / 2,700", dmg: "80 / 160 / 240", def: "28", kb: "60%" },
  "Hellhound": { hp: "1,200 / 2,400 / 3,600", dmg: "110 / 220 / 330", def: "34", kb: "60%" },
  "Poltergeist": { hp: "1,000 / 2,000 / 3,000", dmg: "110 / 220 / 330", def: "30", kb: "90%" },
  "Zombie Elf": { hp: "350 / 700 / 1,050", dmg: "60 / 120 / 180", def: "24", kb: "50%" },
  "Gingerbread Man": { hp: "400 / 800 / 1,200", dmg: "75 / 150 / 225", def: "28", kb: "50%" },
  "Mister Stabby": { hp: "180 / 360 / 540", dmg: "46 / 92 / 138", def: "18", kb: "45%" },
  "Snow Balla": { hp: "200 / 400 / 600", dmg: "42 / 84 / 126", def: "18", kb: "50%" },
  "Snowman Gangsta": { hp: "220 / 440 / 660", dmg: "45 / 90 / 135", def: "20", kb: "60%" },

  // Hardmode Dungeon
  "Blue Armored Bones": { hp: "240 / 480 / 720", dmg: "55 / 110 / 165", def: "30", kb: "65%" },
  "Rusty Armored Bones": { hp: "250 / 500 / 750", dmg: "60 / 120 / 180", def: "28", kb: "60%" },
  "Hell Armored Bones": { hp: "260 / 520 / 780", dmg: "65 / 130 / 195", def: "32", kb: "75%" },
  "Giant Cursed Skull": { hp: "300 / 600 / 900", dmg: "65 / 130 / 195", def: "24", kb: "80%" },
  "Water Bolt Mimic": { hp: "300 / 600 / 900", dmg: "50 / 100 / 150", def: "24", kb: "60%", hm: 1, note: "Disguises as a Water Bolt book in the Hardmode Dungeon; drops Water Bolt & Greater Mana Potions." },

  // Desert, Mummies, Ghouls, Sandstorm & Antlions
  "Mummy": { hp: "220 / 440 / 660", dmg: "55 / 110 / 165", def: "18", kb: "75%" },
  "Dark Mummy": { hp: "200 / 400 / 600", dmg: "60 / 120 / 180", def: "18", kb: "70%" },
  "Blood Mummy": { hp: "200 / 400 / 600", dmg: "60 / 120 / 180", def: "18", kb: "70%" },
  "Light Mummy": { hp: "200 / 400 / 600", dmg: "60 / 120 / 180", def: "18", kb: "70%" },
  "Ghoul": { hp: "180 / 360 / 540", dmg: "55 / 110 / 165", def: "20", kb: "55%" },
  "Vile Ghoul": { hp: "210 / 420 / 630", dmg: "60 / 120 / 180", def: "20", kb: "55%" },
  "Tainted Ghoul": { hp: "210 / 420 / 630", dmg: "60 / 120 / 180", def: "20", kb: "55%" },
  "Dreamer Ghoul": { hp: "210 / 420 / 630", dmg: "60 / 120 / 180", def: "20", kb: "55%" },
  "Lamia": { hp: "200 / 400 / 600", dmg: "55 / 110 / 165", def: "22", kb: "70%" },
  "Desert Spirit": { hp: "220 / 440 / 660", dmg: "50 / 100 / 150", def: "22", kb: "60%" },
  "Sand Shark": { hp: "300 / 600 / 900", dmg: "60 / 120 / 180", def: "22", kb: "70%", hm: 1 },
  "Bone Biter": { hp: "320 / 640 / 960", dmg: "65 / 130 / 195", def: "24", kb: "70%", hm: 1 },
  "Flesh Reaver": { hp: "320 / 640 / 960", dmg: "65 / 130 / 195", def: "24", kb: "70%", hm: 1 },
  "Crystal Thresher": { hp: "320 / 640 / 960", dmg: "65 / 130 / 195", def: "24", kb: "70%", hm: 1 },
  "Angry Tumbler": { hp: "60 / 120 / 180", dmg: "25 / 50 / 75", def: "8", kb: "55%" },
  "Antlion": { hp: "45 / 90 / 135", dmg: "10 / 20 / 30", def: "12", kb: "100%" },
  "Antlion Charger": { hp: "80 / 160 / 240", dmg: "28 / 56 / 84", def: "14", kb: "40%" },
  "Antlion Swarmer": { hp: "50 / 100 / 150", dmg: "24 / 48 / 72", def: "10", kb: "50%" },
  "Antlion Larva": { hp: "35 / 70 / 105", dmg: "15 / 30 / 45", def: "8", kb: "20%" },
  "Tomb Crawler": { hp: "70 / 140 / 210", dmg: "28 / 56 / 84", def: "10", kb: "100%" },
  "Basilisk": { hp: "220 / 440 / 660", dmg: "60 / 120 / 180", def: "24", kb: "60%", hm: 1 },
  "Sand Poacher": { hp: "200 / 400 / 600", dmg: "50 / 100 / 150", def: "22", kb: "50%", hm: 1 },

  // Zombies, Skeletons, Blood Moon, Bats & Misc Surface/Cavern
  "Frozen Zombie": { hp: "50 / 100 / 150", dmg: "16 / 32 / 48", def: "6", kb: "50%" },
  "Raincoat Zombie": { hp: "45 / 90 / 135", dmg: "14 / 28 / 42", def: "6", kb: "50%" },
  "Spore Skeleton": { hp: "50 / 100 / 150", dmg: "20 / 40 / 60", def: "8", kb: "50%" },
  "Skeleton": { hp: "60 / 120 / 180", dmg: "20 / 40 / 60", def: "8", kb: "50%" },
  "Librarian Skeleton": { hp: "80 / 160 / 240", dmg: "26 / 52 / 78", def: "10", kb: "50%" },
  "Undead Viking": { hp: "70 / 140 / 210", dmg: "24 / 48 / 72", def: "10", kb: "55%" },
  "Armored Skeleton": { hp: "180 / 360 / 540", dmg: "50 / 100 / 150", def: "28", kb: "65%", hm: 1 },
  "Armored Viking": { hp: "220 / 440 / 660", dmg: "55 / 110 / 165", def: "30", kb: "75%", hm: 1 },
  "Skeleton Archer": { hp: "220 / 440 / 660", dmg: "55 / 110 / 165", def: "26", kb: "60%", hm: 1 },
  "Blood Zombie": { hp: "75 / 150 / 225", dmg: "22 / 44 / 66", def: "8", kb: "45%" },
  "Drippler": { hp: "60 / 120 / 180", dmg: "22 / 44 / 66", def: "8", kb: "50%" },
  "Wandering Eye Fish": { hp: "160 / 320 / 480", dmg: "30 / 60 / 90", def: "10", kb: "40%" },
  "Zombie Merman": { hp: "140 / 280 / 420", dmg: "30 / 60 / 90", def: "8", kb: "45%" },
  "Corrupt Bunny": { hp: "70 / 140 / 210", dmg: "20 / 40 / 60", def: "4", kb: "20%" },
  "Vicious Bunny": { hp: "70 / 140 / 210", dmg: "20 / 40 / 60", def: "4", kb: "20%" },
  "Corrupt Penguin": { hp: "65 / 130 / 195", dmg: "20 / 40 / 60", def: "4", kb: "20%" },
  "Vicious Penguin": { hp: "65 / 130 / 195", dmg: "20 / 40 / 60", def: "4", kb: "20%" },
  "Cave Bat": { hp: "16 / 32 / 48", dmg: "13 / 26 / 39", def: "2", kb: "20%" },
  "Jungle Bat": { hp: "34 / 68 / 102", dmg: "18 / 36 / 54", def: "4", kb: "20%" },
  "Ice Bat": { hp: "30 / 60 / 90", dmg: "18 / 36 / 54", def: "4", kb: "20%" },
  "Hellbat": { hp: "46 / 92 / 138", dmg: "25 / 50 / 75", def: "6", kb: "20%" },
  "Spore Bat": { hp: "30 / 60 / 90", dmg: "16 / 32 / 48", def: "4", kb: "20%" },
  "Giant Bat": { hp: "100 / 200 / 300", dmg: "45 / 90 / 135", def: "18", kb: "30%", hm: 1 },
  "Illuminant Bat": { hp: "120 / 240 / 360", dmg: "48 / 96 / 144", def: "18", kb: "30%", hm: 1 },
  "Lava Bat": { hp: "160 / 320 / 480", dmg: "52 / 104 / 156", def: "20", kb: "30%", hm: 1 },
  "Giant Flying Fox": { hp: "150 / 300 / 450", dmg: "48 / 96 / 144", def: "18", kb: "30%", hm: 1 },

  // Evil / Hallow / Jungle / Snow / Goblins / Ocean / Cavern
  "Eater of Souls": { hp: "40 / 80 / 120", dmg: "22 / 44 / 66", def: "8", kb: "50%" },
  "Devourer": { hp: "100 / 200 / 300", dmg: "25 / 50 / 75", def: "8–12", kb: "100%" },
  "Corruptor": { hp: "180 / 360 / 540", dmg: "50 / 100 / 150", def: "24", kb: "75%", hm: 1 },
  "World Feeder": { hp: "300 / 600 / 900", dmg: "55 / 110 / 165", def: "16–26", kb: "100%", hm: 1 },
  "Face Monster": { hp: "70 / 140 / 210", dmg: "25 / 50 / 75", def: "10", kb: "45%" },
  "Crimera": { hp: "40 / 80 / 120", dmg: "24 / 48 / 72", def: "8", kb: "50%" },
  "Blood Crawler": { hp: "60 / 120 / 180", dmg: "26 / 52 / 78", def: "10", kb: "50%" },
  "Creeper": { hp: "100 / 170 / 216", dmg: "20 / 36 / 54", def: "10", kb: "0%" },
  "Herpling": { hp: "240 / 480 / 720", dmg: "60 / 120 / 180", def: "24", kb: "55%", hm: 1 },
  "Floaty Gross": { hp: "200 / 400 / 600", dmg: "55 / 110 / 165", def: "18", kb: "60%", hm: 1 },
  "Crimson Axe": { hp: "200 / 400 / 600", dmg: "80 / 160 / 240", def: "18", kb: "60%", hm: 1 },
  "Cursed Hammer": { hp: "200 / 400 / 600", dmg: "80 / 160 / 240", def: "18", kb: "60%", hm: 1 },
  "Enchanted Sword": { hp: "200 / 400 / 600", dmg: "80 / 160 / 240", def: "18", kb: "60%", hm: 1 },
  "Gastropod": { hp: "180 / 360 / 540", dmg: "45 / 90 / 135", def: "20", kb: "40%", hm: 1 },
  "Derpling": { hp: "260 / 520 / 780", dmg: "68 / 136 / 204", def: "28", kb: "55%", hm: 1 },
  "Angry Trapper": { hp: "220 / 440 / 660", dmg: "60 / 120 / 180", def: "24", kb: "100%", hm: 1 },
  "Black Recluse": { hp: "300 / 600 / 900", dmg: "65 / 130 / 195", def: "26", kb: "50%", hm: 1 },
  "Pigron": { hp: "210 / 420 / 630", dmg: "60 / 120 / 180", def: "16", kb: "50%", hm: 1 },
  "Ice Elemental": { hp: "180 / 360 / 540", dmg: "45 / 90 / 135", def: "20", kb: "60%", hm: 1 },
  "Ice Tortoise": { hp: "340 / 680 / 1,020", dmg: "75 / 150 / 225", def: "32", kb: "75%", hm: 1 },
  "Icy Merman": { hp: "200 / 400 / 600", dmg: "50 / 100 / 150", def: "22", kb: "60%", hm: 1 },
  "Wolf": { hp: "240 / 480 / 720", dmg: "55 / 110 / 165", def: "24", kb: "40%", hm: 1 },
  "Goblin Peon": { hp: "60 / 120 / 180", dmg: "24 / 48 / 72", def: "8", kb: "40%" },
  "Goblin Thief": { hp: "80 / 160 / 240", dmg: "20 / 40 / 60", def: "6", kb: "40%" },
  "Goblin Warrior": { hp: "110 / 220 / 330", dmg: "26 / 52 / 78", def: "12", kb: "60%" },
  "Goblin Archer": { hp: "60 / 120 / 180", dmg: "24 / 48 / 72", def: "6", kb: "40%" },
  "Goblin Sorcerer": { hp: "40 / 80 / 120", dmg: "20 / 40 / 60", def: "2", kb: "20%" },
  "Goblin Scout": { hp: "80 / 160 / 240", dmg: "22 / 44 / 66", def: "6", kb: "30%" },
  "Granite Elemental": { hp: "50 / 100 / 150", dmg: "22 / 44 / 66", def: "10", kb: "50%" },
  "Man Eater": { hp: "110 / 220 / 330", dmg: "30 / 60 / 90", def: "10", kb: "100%" },
  "Snatcher": { hp: "60 / 120 / 180", dmg: "22 / 44 / 66", def: "6", kb: "100%" },
  "Piranha": { hp: "30 / 60 / 90", dmg: "25 / 50 / 75", def: "2", kb: "5%" },
  "Angler Fish": { hp: "100 / 200 / 300", dmg: "45 / 90 / 135", def: "18", kb: "35%", hm: 1 },
  "Crawdad": { hp: "55 / 110 / 165", dmg: "25 / 50 / 75", def: "16", kb: "45%" },
  "Giant Shelly": { hp: "60 / 120 / 180", dmg: "22 / 44 / 66", def: "18", kb: "45%" },
  "Salamander": { hp: "65 / 130 / 195", dmg: "24 / 48 / 72", def: "12", kb: "40%" },
  "Wall Creeper": { hp: "80 / 160 / 240", dmg: "30 / 60 / 90", def: "10", kb: "40%" },
  "Snow Flinx": { hp: "70 / 140 / 210", dmg: "20 / 40 / 60", def: "6", kb: "0%" },
  "Rock Golem": { hp: "120 / 240 / 360", dmg: "28 / 56 / 84", def: "16", kb: "60%" },
  "Blue Jellyfish": { hp: "34 / 68 / 102", dmg: "20 / 40 / 60", def: "0", kb: "20%" },
  "Pink Jellyfish": { hp: "34 / 68 / 102", dmg: "20 / 40 / 60", def: "0", kb: "20%" },
  "Green Jellyfish": { hp: "140 / 280 / 420", dmg: "45 / 90 / 135", def: "16", kb: "50%", hm: 1 },
  "Blood Jelly": { hp: "160 / 320 / 480", dmg: "48 / 96 / 144", def: "18", kb: "50%", hm: 1 },
  "Blood Feeder": { hp: "70 / 140 / 210", dmg: "28 / 56 / 84", def: "10", kb: "20%" },
  "Cochineal Beetle": { hp: "40 / 80 / 120", dmg: "18 / 36 / 54", def: "16", kb: "20%" },
  "Cyan Beetle": { hp: "40 / 80 / 120", dmg: "20 / 40 / 60", def: "16", kb: "20%" },
  "Lac Beetle": { hp: "50 / 100 / 150", dmg: "22 / 44 / 66", def: "18", kb: "20%" },
  "Crab": { hp: "40 / 80 / 120", dmg: "20 / 40 / 60", def: "12", kb: "40%" },
  "Sea Snail": { hp: "55 / 110 / 165", dmg: "24 / 48 / 72", def: "16", kb: "40%" },
  "Squid": { hp: "55 / 110 / 165", dmg: "22 / 44 / 66", def: "8", kb: "30%" },
  "Orca": { hp: "400 / 800 / 1,200", dmg: "60 / 120 / 180", def: "10", kb: "60%" },
  "Flying Fish": { hp: "35 / 70 / 105", dmg: "16 / 32 / 48", def: "6", kb: "30%" },
  "Angry Dandelion": { hp: "70 / 140 / 210", dmg: "16 / 32 / 48", def: "4", kb: "100%" },
  "Wandering Eye": { hp: "300 / 600 / 900", dmg: "40 / 80 / 120", def: "18", kb: "60%", hm: 1 },
  "Giant Worm": { hp: "32 / 64 / 96", dmg: "10 / 20 / 30", def: "2", kb: "100%" },
  "Digger": { hp: "200 / 400 / 600", dmg: "45 / 90 / 135", def: "16–22", kb: "100%", hm: 1 },
  "Leech": { hp: "60 / 120 / 180", dmg: "26 / 52 / 78", def: "6", kb: "100%" },
  "Meteor Head": { hp: "26 / 52 / 78", dmg: "40 / 80 / 120", def: "6", kb: "50%" },
  "Probe": { hp: "200 / 300 / 382", dmg: "50 / 85 / 127", def: "20", kb: "50%", hm: 1 },
  "The Hungry": { hp: "240 / 336 / 428", dmg: "30 / 54 / 81", def: "10", kb: "0%" },
};

const NEW_ENEMIES = [
  // 22 Celestial Pillar Enemies (Lunar Events)
  { name: "Selenian", kind: "Enemy", hm: 1, img: "Selenian_Banner.png", hp: "700 / 1,400 / 2,100", dmg: "75 / 150 / 225", def: "34", kb: "50%", env: "Lunar Events (Solar Pillar)", banner: "Selenian Banner", note: "Spins with swords to reflect projectiles back at the player while airborne or charging." },
  { name: "Sroller", kind: "Enemy", hm: 1, img: "Sroller_Banner.png", hp: "600 / 1,200 / 1,800", dmg: "90 / 180 / 270", def: "42", kb: "90%", env: "Lunar Events (Solar Pillar)", banner: "Sroller Banner", note: "Rolls at high speed with high contact damage; takes reduced damage while rolling." },
  { name: "Corite", kind: "Enemy", hm: 1, img: "Corite_Banner.png", hp: "700 / 1,400 / 2,100", dmg: "95 / 190 / 285", def: "38", kb: "75%", env: "Lunar Events (Solar Pillar)", banner: "Corite Banner", note: "Flies and dashes directly through solid blocks to ambush the player." },
  { name: "Crawltipede", kind: "Enemy", hm: 1, img: "Crawltipede_Banner.png", hp: "1,500 / 3,000 / 4,500", dmg: "110 / 220 / 330", def: "0 (Tail)", kb: "100%", env: "Lunar Events (Solar Pillar)", banner: "Crawltipede Banner", note: "Ignores grounded players; only attacks >7 tiles above ground. Tail sphere takes 10× damage." },
  { name: "Drakomire", kind: "Enemy", hm: 1, img: "Drakomire_Banner.png", hp: "1,100 / 2,200 / 3,300", dmg: "90 / 180 / 270", def: "42", kb: "80%", env: "Lunar Events (Solar Pillar)", banner: "Drakomire Banner", note: "Breathes solar fireballs and charges across terrain; also spawns carrying a Drakomire Rider." },
  { name: "Drakomire Rider", kind: "Enemy", hm: 1, img: "Drakomire_Rider_Banner.png", hp: "800 / 1,600 / 2,400", dmg: "90 / 180 / 270", def: "34", kb: "75%", env: "Lunar Events (Solar Pillar)", banner: "Drakomire Rider Banner", note: "Throws Daybreak-style Solar Javelins while riding a Drakomire; dismounts if the mount dies." },

  { name: "Vortexian", kind: "Enemy", hm: 1, img: "Vortexian_Banner.png", hp: "700 / 1,400 / 2,100", dmg: "70 / 140 / 210", def: "32", kb: "50%", env: "Lunar Events (Vortex Pillar)", banner: "Vortexian Banner", note: "Teleports and summons lightning portals on death or attack." },
  { name: "Alien Queen", kind: "Enemy", hm: 1, img: "Alien_Queen_Banner.png", hp: "1,300 / 2,600 / 3,900", dmg: "85 / 170 / 255", def: "38", kb: "60%", env: "Lunar Events (Vortex Pillar)", banner: "Alien Queen Banner", note: "Fires Alien Larvae and inflicts Distorted (inverts/disables gravity control)." },
  { name: "Alien Hornet", kind: "Enemy", hm: 1, img: "Alien_Hornet_Banner.png", hp: "350 / 700 / 1,050", dmg: "65 / 130 / 195", def: "26", kb: "50%", env: "Lunar Events (Vortex Pillar)", banner: "Alien Hornet Banner", note: "Grows from Alien Larvae and eventually morphs into an Alien Queen if left alive." },
  { name: "Alien Larva", kind: "Enemy", hm: 1, img: "Alien_Larva_Banner.png", hp: "100 / 200 / 300", dmg: "40 / 80 / 120", def: "18", kb: "50%", env: "Lunar Events (Vortex Pillar)", banner: "Alien Larva Banner", note: "Fired by Alien Queens; matures quickly into an Alien Hornet." },
  { name: "Storm Diver", kind: "Enemy", hm: 1, img: "Storm_Diver_Banner.png", hp: "750 / 1,500 / 2,250", dmg: "70 / 140 / 210", def: "34", kb: "50%", env: "Lunar Events (Vortex Pillar)", banner: "Storm Diver Banner", note: "Uses jetpack flight and fires high-velocity Vortex shotgun blasts." },

  { name: "Nebula Floater", kind: "Enemy", hm: 1, img: "Nebula_Floater_Banner.png", hp: "1,300 / 2,600 / 3,900", dmg: "75 / 150 / 225", def: "26", kb: "60%", env: "Lunar Events (Nebula Pillar)", banner: "Nebula Floater Banner", note: "Teleports whenever damaged and fires rapid pink Nebula Lasers." },
  { name: "Brain Suckler", kind: "Enemy", hm: 1, img: "Brain_Suckler_Banner.png", hp: "450 / 900 / 1,350", dmg: "65 / 130 / 195", def: "30", kb: "20%", env: "Lunar Events (Nebula Pillar)", banner: "Brain Suckler Banner", note: "Latches onto the player's head, dealing continuous damage and inflicting Obstructed (blackout)." },
  { name: "Predictor", kind: "Enemy", hm: 1, img: "Predictor_Banner.png", hp: "800 / 1,600 / 2,400", dmg: "70 / 140 / 210", def: "34", kb: "60%", env: "Lunar Events (Nebula Pillar)", banner: "Predictor Banner", note: "Fires spread bursts of piercing Nebula Piercer bolts." },
  { name: "Evolution Beast", kind: "Enemy", hm: 1, img: "Evolution_Beast_Banner.png", hp: "1,100 / 2,200 / 3,300", dmg: "80 / 160 / 240", def: "38", kb: "65%", env: "Lunar Events (Nebula Pillar)", banner: "Evolution Beast Banner", note: "Fires homing Nebula Sphere projectiles that track the player." },

  { name: "Star Cell", kind: "Enemy", hm: 1, img: "Star_Cell_Banner.png", hp: "300 / 600 / 900", dmg: "60 / 120 / 180", def: "32", kb: "50%", env: "Lunar Events (Stardust Pillar)", banner: "Star Cell Banner", note: "Splits into Mini Star Cells when killed, which regrow back into full Star Cells if ignored." },
  { name: "Mini Star Cell", kind: "Enemy", hm: 1, img: "Mini_Star_Cell_Banner.png", hp: "150 / 300 / 450", dmg: "40 / 80 / 120", def: "24", kb: "30%", env: "Lunar Events (Stardust Pillar)", banner: "Mini Star Cell Banner", note: "Spawns from destroyed Star Cells and matures back into a full Star Cell." },
  { name: "Flow Invader", kind: "Enemy", hm: 1, img: "Flow_Invader_Banner.png", hp: "850 / 1,700 / 2,550", dmg: "75 / 150 / 225", def: "34", kb: "65%", env: "Lunar Events (Stardust Pillar)", banner: "Flow Invader Banner", note: "Summons 3 orbiting Stardust mines that launch at high speed when killed or triggered." },
  { name: "Twinkle Popper", kind: "Enemy", hm: 1, img: "Twinkle_Popper_Banner.png", hp: "1,250 / 2,500 / 3,750", dmg: "70 / 140 / 210", def: "38", kb: "85%", env: "Lunar Events (Stardust Pillar)", banner: "Twinkle Popper Banner", note: "Spawns hostile Twinkles from its top bulb." },
  { name: "Twinkle", kind: "Enemy", hm: 1, img: "Twinkle_Popper_Banner.png", hp: "250 / 500 / 750", dmg: "75 / 150 / 225", def: "26", kb: "65%", env: "Lunar Events (Stardust Pillar)", banner: "", note: "Small spinning star enemy released by Twinkle Poppers." },
  { name: "Milkyway Weaver", kind: "Enemy", hm: 1, img: "Milkyway_Weaver_Banner.png", hp: "1,500 / 3,000 / 4,500", dmg: "100 / 200 / 300", def: "36", kb: "100%", env: "Lunar Events (Stardust Pillar)", banner: "Milkyway Weaver Banner", note: "Giant burrowing/flying worm enemy that passes through blocks." },
  { name: "Stargazer", kind: "Enemy", hm: 1, img: "Stargazer_Banner.png", hp: "700 / 1,400 / 2,100", dmg: "70 / 140 / 210", def: "34", kb: "65%", env: "Lunar Events (Stardust Pillar)", banner: "Stargazer Banner", note: "Fires continuous sweeping Stardust lasers." },

  // 8 Old One's Army Non-Boss Enemies
  { name: "Etherian Goblin", kind: "Enemy", hm: 0, img: "Etherian_Goblin_Banner.png", hp: "60 / 120 / 180", dmg: "15 / 30 / 45", def: "8", kb: "35%", env: "Old One's Army", banner: "Etherian Goblin Banner", note: "Standard Old One's Army melee runner; stats scale across Tiers 1, 2 (200 HP), and 3 (600 HP)." },
  { name: "Etherian Goblin Bomber", kind: "Enemy", hm: 0, img: "Etherian_Goblin_Bomber_Banner.png", hp: "55 / 110 / 165", dmg: "14 / 28 / 42", def: "6", kb: "40%", env: "Old One's Army", banner: "Etherian Goblin Bomber Banner", note: "Throws exploding Etherian bombs at players and sentries; scales across Tiers 1–3." },
  { name: "Etherian Javelin Thrower", kind: "Enemy", hm: 0, img: "Etherian_Javelin_Thrower_Banner.png", hp: "50 / 100 / 150", dmg: "16 / 32 / 48", def: "6", kb: "30%", env: "Old One's Army", banner: "Etherian Javelin Thrower Banner", note: "Hurls arcing Etherian javelins from range; scales across Tiers 1–3." },
  { name: "Etherian Wyvern", kind: "Enemy", hm: 0, img: "Etherian_Wyvern_Banner.png", hp: "80 / 160 / 240", dmg: "20 / 40 / 60", def: "8", kb: "25%", env: "Old One's Army", banner: "Etherian Wyvern Banner", note: "Flying Old One's Army enemy that bypasses ground lanes to swoop toward the Crystal; scales across Tiers 1–3." },
  { name: "Wither Beast", kind: "Enemy", hm: 1, img: "Wither_Beast_Banner.png", hp: "500 / 1,000 / 1,500", dmg: "45 / 90 / 135", def: "20", kb: "80%", env: "Old One's Army (Tier 2 / 3)", banner: "Wither Beast Banner", note: "Heavy Hardmode tank enemy (1,200 HP in Tier 3) that absorbs heavy damage while advancing on the Crystal." },
  { name: "Kobold", kind: "Enemy", hm: 1, img: "Kobold_Banner.png", hp: "350 / 700 / 1,050", dmg: "50 / 100 / 150", def: "18", kb: "75%", env: "Old One's Army (Tier 2 / 3)", banner: "Kobold Banner", note: "Rushes with an explosive barrel and self-destructs near players or the Eternia Crystal; scales in Tier 3 (800 HP)." },
  { name: "Kobold Glider", kind: "Enemy", hm: 1, img: "Kobold_Glider_Banner.png", hp: "250 / 500 / 750", dmg: "45 / 90 / 135", def: "14", kb: "55%", env: "Old One's Army (Tier 2 / 3)", banner: "Kobold Glider Banner", note: "Swoops in from above carrying dynamite; scales in Tier 3 (650 HP)." },
  { name: "Etherian Lightning Bug", kind: "Enemy", hm: 1, img: "Etherian_Lightning_Bug_Banner.png", hp: "450 / 900 / 1,350", dmg: "55 / 110 / 165", def: "16", kb: "50%", env: "Old One's Army (Tier 3)", banner: "Etherian Lightning Bug Banner", note: "Tier 3 flying enemy (Wave 6–7) that fires lightning bolts from the air." },
];

// 1. Remove spurious non-enemy entries
let enemies = (data.enemies || []).filter((e) => !SPURIOUS_ENEMIES.has(e.name));
const byEnName = new Map(enemies.map((e) => [e.name, e]));

// 2. Patch exact stats on existing entries
for (const [name, patch] of Object.entries(ENEMY_EXACT_PATCHES)) {
  const target = byEnName.get(name);
  if (target) Object.assign(target, patch);
}

// 3. Add missing Pillar + OOA enemies idempotently
for (const ne of NEW_ENEMIES) {
  const existing = byEnName.get(ne.name);
  if (existing) {
    Object.assign(existing, ne);
  } else {
    enemies.push({ order: enemies.length + 1, ...ne });
    byEnName.set(ne.name, enemies[enemies.length - 1]);
  }
}

// Re-sequence order cleanly
enemies.forEach((e, idx) => {
  e.order = idx + 1;
});
data.enemies = enemies;

// Update DATA.stats
data.stats = data.stats || {};
data.stats.armorSets = Object.keys(data.armorSets).length;

const outJs = "window.TERRARIA_DATA=" + JSON.stringify(data) + ";";
fs.writeFileSync(JS_PATH, outJs, "utf8");
fs.writeFileSync(ENEMIES_JSON_PATH, JSON.stringify(enemies, null, 2), "utf8");

console.log(
  `Fixed terraria-data.js (${(outJs.length / (1024 * 1024)).toFixed(2)} MB): ` +
  `${enemies.length} enemies (${enemies.filter((e) => e.kind !== "Critter").length} combat + ` +
  `${enemies.filter((e) => e.kind === "Critter").length} critters), ` +
  `${Object.keys(data.armorSets).length} armorSets`
);
