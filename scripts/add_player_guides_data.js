/* TerrariaDex — Wave 2: High-Impact Player Guides Data Enrichment
 * - Adds 88 missing buffs/debuffs (eliminating all 40 dead item cross-links + adding 32 core debuffs + 16 station/NPC/set buffs)
 * - Patches bloom conditions onto all 7 herbs
 * - Populates DATA.guides for Shimmer, Housing & Pylons, Alchemy & Herbs, and Core Formulas & Difficulty Modes
 */
"use strict";
const fs = require("fs");
const path = require("path");

const DATA_DIR = path.join(__dirname, "..", "data");
const JS_PATH = path.join(DATA_DIR, "terraria-data.js");

const raw = fs.readFileSync(JS_PATH, "utf8").trim();
const jsonText = raw.replace(/^window\.TERRARIA_DATA\s*=\s*/, "").replace(/;\s*$/, "");
const data = JSON.parse(jsonText);

const itemByName = new Map(data.items.map((i) => [i.name, i]));
const validImgs = new Set(data.items.map((i) => i.img).filter(Boolean));
for (const b of data.buffs || []) {
  if (b.img) validImgs.add(b.img);
}

function imgOf(itemName) {
  const it = itemByName.get(itemName);
  if (!it || !it.img || !validImgs.has(it.img)) {
    throw new Error(`Missing verified item sprite for: ${itemName}`);
  }
  return it.img;
}

/* ============================================================
 * 1A. MISSING BUFFS & DEBUFFS (88 entries)
 * ============================================================ */
const NEW_BUFFS = [
  // --- 14 Utility / Accessory / Weapon Buffs referenced by items ---
  {
    name: "Flipper", kind: "Buff", hm: 0, img: imgOf("Flipper Potion"),
    shortEffect: "Swim freely in liquids without sinking",
    effect: "Grants full swimming control in Water, Honey, and Lava (when paired with lava immunity) identically to the Flipper accessory.",
    duration: "8 min", stacking: "Granted by Flipper Potion.",
    extraItems: ["Flipper Potion", "Flipper", "Diving Gear", "Arctic Diving Gear"],
  },
  {
    name: "Gills", kind: "Buff", hm: 0, img: imgOf("Gills Potion"),
    shortEffect: "Breathe in Water without drowning",
    effect: "Prevents drowning while submerged in Water; in Terraria 1.4+, air-breathing is no longer inverted, so you can breathe both underwater and in open air.",
    duration: "4 min", stacking: "Granted by Gills Potion.",
    extraItems: ["Gills Potion", "Neptune's Shell", "Moon Shell", "Celestial Shell"],
  },
  {
    name: "Invisibility", kind: "Buff", hm: 0, img: imgOf("Invisibility Potion"),
    shortEffect: "Turns player invisible & reduces enemy aggro",
    effect: "Turns the player invisible (-750 aggro) and slightly reduces enemy spawn range; canceled instantly upon taking damage.",
    duration: "3 min", stacking: "Stacks with Putrid Scent / Arcane Flower stealth gear.",
    extraItems: ["Invisibility Potion"],
  },
  {
    name: "Night Owl", kind: "Buff", hm: 0, img: imgOf("Night Owl Potion"),
    shortEffect: "Boosts night & cave vision brightness",
    effect: "Increases player light sensitivity and night vision range in dark caves and at night without placing torches.",
    duration: "10 min", stacking: "Stacks with Ultrabright / Night Vision Helmet.",
    extraItems: ["Night Owl Potion", "Night Vision Helmet", "Ultrabright Helmet"],
  },
  {
    name: "Shine", kind: "Buff", hm: 0, img: imgOf("Shine Potion"),
    shortEffect: "Emits bright light around the player",
    effect: "Causes the player's body to emit a bright light aura, illuminating nearby tiles and underwater caves.",
    duration: "10 min", stacking: "Stacks with Mining Helmet, Shadow Orb, or Wisp in a Bottle.",
    extraItems: ["Shine Potion"],
  },
  {
    name: "Water Walking", kind: "Buff", hm: 0, img: imgOf("Water Walking Potion"),
    shortEffect: "Walk on Water, Honey, Lava & Shimmer",
    effect: "Allows walking on the surface of Water, Honey, Shimmer, and Lava (press Down to submerge; combine with Obsidian Skin for Lava).",
    duration: "10 min", stacking: "Same effect as Water Walking Boots / Terraspark Boots.",
    extraItems: ["Water Walking Potion", "Water Walking Boots", "Terraspark Boots"],
  },
  {
    name: "Merfolk", kind: "Buff", hm: 1, img: imgOf("Neptune's Shell"),
    shortEffect: "Unlimited underwater breathing & fast swim",
    effect: "Transforms the player into a Merfolk in Water or Honey, granting infinite breath, full underwater mobility, and normal jump height underwater.",
    duration: "While submerged (accessory)", stacking: "Does not affect Lava (unless paired with Lava immunity).",
    extraItems: ["Neptune's Shell", "Moon Shell", "Celestial Shell"],
  },
  {
    name: "Paladin's Shield", kind: "Buff", hm: 1, img: imgOf("Paladin's Shield"),
    shortEffect: "Transfers 25% of allies' damage to wearer",
    effect: "Allies on your team within 50 tiles gain this buff while the wearer has >25% HP, redirecting 25% of damage they take to the shield wearer.",
    duration: "Continuous aura (multiplayer)", stacking: "Also works with Frozen Shield and Hero Shield.",
    extraItems: ["Paladin's Shield", "Frozen Shield", "Hero Shield"],
  },
  {
    name: "Life Drain", kind: "Buff", hm: 1, img: imgOf("Life Drain"),
    shortEffect: "+1.5 to +4.5 HP/sec life regen while draining",
    effect: "Granted while channeling the Life Drain magic weapon on enemies, boosting life regeneration significantly.",
    duration: "2 sec (refreshed on hit)", stacking: "Stacks with Band of Regeneration, Campfire, and Honey.",
    extraItems: ["Life Drain"],
  },
  {
    name: "Mana Surge", kind: "Buff", hm: 1, img: imgOf("Mana Cloak"),
    shortEffect: "Rapidly restores mana when picking up cloak stars",
    effect: "Triggered when collecting mana stars spawned by Mana Cloak or Soul Cake, granting burst mana recovery.",
    duration: "2 sec", stacking: "Bypasses normal post-cast mana regen delay.",
    extraItems: ["Mana Cloak"],
  },
  {
    name: "Hearty Meal", kind: "Buff", hm: 0, img: imgOf("Ham Bat"),
    shortEffect: "Temporary +life regen after Ham Bat kills",
    effect: "Killing enemies with the Ham Bat grants 7 seconds of enhanced life regeneration (stacks visually refresh).",
    duration: "7 sec", stacking: "Stacks with Food and Regeneration Potion.",
    extraItems: ["Ham Bat"],
  },
  {
    name: "A Nice Buff", kind: "Buff", hm: 1, img: imgOf("Cool Whip"),
    shortEffect: "Summons a friendly Snowflake ally",
    effect: "Triggered by striking enemies with the Cool Whip, summoning an orbiting Snowflake that deals summon damage and chases targets.",
    duration: "4 sec", stacking: "Does not consume a minion slot; pairs with whip tag stacking.",
    extraItems: ["Cool Whip"],
  },
  {
    name: "Torch Blessing", kind: "Buff", hm: 0, img: imgOf("Torch God's Favor"),
    shortEffect: "Places biome-matched torches automatically",
    effect: "Granted when Torch God's Favor is active; converts normal Torches into the current biome's Torch when held/placed for positive Torch Luck.",
    duration: "Toggleable passive", stacking: "Eliminates negative biome Torch Luck.",
    extraItems: ["Torch God's Favor"],
  },
  {
    name: "Forbidden Ruin", kind: "Buff", hm: 1, img: imgOf("Ruinous Staff"),
    shortEffect: "Ruinous aura buff from Ruinous Staff",
    effect: "Active while wielding or channeling the Ruinous Staff's summoned attack effect.",
    duration: "Active", stacking: "Weapon-specific summon/magic buff.",
    extraItems: ["Ruinous Staff"],
  },

  // --- 26 Minion / Summon Buffs ---
  { name: "Abigail", kind: "Buff", hm: 0, img: imgOf("Abigail's Flower"), shortEffect: "Abigail's Flower minion (scales per slot)", effect: "Keeps Abigail active; each additional summon slot spent on Abigail increases her damage and visual evolution (40% Pre-HM / 130% HM per extra slot).", duration: "Unlimited (until death/cancel)", stacking: "Best single-target scaling minion in Early HM.", extraItems: ["Abigail's Flower"] },
  { name: "Baby Finch", kind: "Buff", hm: 0, img: imgOf("Finch Staff"), shortEffect: "Baby Finch minion fights for you", effect: "Summons Baby Finches that perch in a nest on your head when idle and dive at nearby enemies.", duration: "Unlimited", stacking: "Uses 1 minion slot per Finch.", extraItems: ["Finch Staff"] },
  { name: "Baby Slime", kind: "Buff", hm: 0, img: imgOf("Slime Staff"), shortEffect: "Baby Slime minion fights for you", effect: "Summons Baby Slimes that hop toward grounded enemies and jump to attack airborne foes.", duration: "Unlimited", stacking: "Deals 1 local i-frame hit; great for early Lucky Coin coin-farming.", extraItems: ["Slime Staff"] },
  { name: "Clay Bud", kind: "Buff", hm: 0, img: imgOf("Clay Bud Staff"), shortEffect: "Clay Bud minion fights for you", effect: "Summons Clay Bud minions from the Clay Bud Staff to attack nearby enemies.", duration: "Unlimited", stacking: "Uses 1 minion slot per minion.", extraItems: ["Clay Bud Staff"] },
  { name: "Deadly Sphere", kind: "Buff", hm: 1, img: imgOf("Deadly Sphere Staff"), shortEffect: "Deadly Sphere minion fights for you", effect: "Summons flying Deadly Spheres that rush through enemies at high speed.", duration: "Unlimited", stacking: "Uses 1 minion slot each (Post-Plantera Solar Eclipse).", extraItems: ["Deadly Sphere Staff"] },
  { name: "Desert Tiger", kind: "Buff", hm: 1, img: imgOf("Desert Tiger Staff"), shortEffect: "Single Desert Tiger (scales per slot)", effect: "Summons one Desert Tiger that upgrades in size, speed, and +40% base damage for every extra summon slot invested.", duration: "Unlimited", stacking: "Pounces through walls to shred enemies (Jungle Chest).", extraItems: ["Desert Tiger Staff"] },
  { name: "Enchanted Daggers", kind: "Buff", hm: 1, img: imgOf("Blade Staff"), shortEffect: "Enchanted Daggers ignore 25 DEF", effect: "Summons ultra-fast hovering Enchanted Daggers that ignore 25 enemy Defense and gain 75% (3/4) benefit from flat whip tag damage.", duration: "Unlimited", stacking: "Pairs best with Durendal, Snapthorn, and Cool Whip tag stacking.", extraItems: ["Blade Staff"] },
  { name: "Flinx", kind: "Buff", hm: 0, img: imgOf("Flinx Staff"), shortEffect: "Snow Flinx minion fights for you", effect: "Summons bouncing Snow Flinx minions that chase enemies across terrain with strong Pre-HM DPS.", duration: "Unlimited", stacking: "Uses 1 minion slot per Flinx.", extraItems: ["Flinx Staff"] },
  { name: "Foxparks", kind: "Buff", hm: 0, img: imgOf("Foxparks"), shortEffect: "Foxparks companion minion fights for you", effect: "Summons Foxparks to assist you in combat.", duration: "Unlimited", stacking: "1.4.5 crossover minion.", extraItems: ["Foxparks"] },
  { name: "Trusty Foxparks", kind: "Buff", hm: 1, img: imgOf("Trusty Foxparks"), shortEffect: "Hardmode Foxparks companion minion", effect: "Summons an upgraded Trusty Foxparks ally in combat.", duration: "Unlimited", stacking: "1.4.5 crossover minion.", extraItems: ["Trusty Foxparks"] },
  { name: "Hornet", kind: "Buff", hm: 0, img: imgOf("Hornet Staff"), shortEffect: "Hornet minion fires Poison stingers", effect: "Summons flying Hornets that shoot ranged stingers inflicting Poisoned.", duration: "Unlimited", stacking: "Uses 1 minion slot per Hornet.", extraItems: ["Hornet Staff"] },
  { name: "Imp", kind: "Buff", hm: 0, img: imgOf("Imp Staff"), shortEffect: "Flying Imp shoots piercing Fireballs", effect: "Summons Imps that shoot piercing fireballs inflicting On Fire! / Hellfire.", duration: "Unlimited", stacking: "Strongest Pre-HM Dungeon/Underworld minion.", extraItems: ["Imp Staff"] },
  { name: "Mushroom Boi!", kind: "Buff", hm: 0, img: imgOf("Mushroom Staff"), shortEffect: "Mushroom Boi! minion fights for you", effect: "Summons Mushroom Boi! minions from the Mushroom Staff.", duration: "Unlimited", stacking: "Uses 1 minion slot per minion.", extraItems: ["Mushroom Staff"] },
  { name: "Pirate", kind: "Buff", hm: 1, img: imgOf("Pirate Staff"), shortEffect: "Pirate minions fight on ground", effect: "Summons Pirates that charge enemies (occasionally leaving harmless gold poop).", duration: "Unlimited", stacking: "Uses 1 minion slot per Pirate.", extraItems: ["Pirate Staff"] },
  { name: "Pygmies", kind: "Buff", hm: 1, img: imgOf("Pygmy Staff"), shortEffect: "Pygmy minions throw Venom spears", effect: "Summons ground/flying Pygmies that hurl spears inflicting Acid Venom.", duration: "Unlimited", stacking: "Unlocks Pygmy Necklace from Witch Doctor while carried.", extraItems: ["Pygmy Staff"] },
  { name: "Ravens", kind: "Buff", hm: 1, img: imgOf("Raven Staff"), shortEffect: "Fast-homing Raven minions", effect: "Summons Ravens that relentlessly swoop and peck airborne or grounded enemies.", duration: "Unlimited", stacking: "Uses 1 minion slot per Raven (Pumpkin Moon).", extraItems: ["Raven Staff"] },
  { name: "Sanguine Bat", kind: "Buff", hm: 1, img: imgOf("Sanguine Staff"), shortEffect: "Sanguine Bat minion with 100% accuracy", effect: "Summons hovering Sanguine Bats that fly in a figure-eight formation beside you and dash reliably through blocks.", duration: "Unlimited", stacking: "Top Early HM minion (Dreadnautilus).", extraItems: ["Sanguine Staff"] },
  { name: "Sharknado", kind: "Buff", hm: 1, img: imgOf("Tempest Staff"), shortEffect: "Sharknado minion launches homing Sharks", effect: "Summons flying Sharknados that fire fast homing miniature sharks over long range.", duration: "Unlimited", stacking: "Uses 1 minion slot each (Duke Fishron).", extraItems: ["Tempest Staff"] },
  { name: "Spider", kind: "Buff", hm: 1, img: imgOf("Spider Staff"), shortEffect: "Spider minion latches onto enemies", effect: "Summons Spiders that run on ground/background walls and latch onto enemies, inflicting Acid Venom.", duration: "Unlimited", stacking: "Needs background walls to reach flying bosses efficiently.", extraItems: ["Spider Staff"] },
  { name: "Stardust Cell", kind: "Buff", hm: 1, img: imgOf("Stardust Cell Staff"), shortEffect: "Stardust Cells teleport & stack Celled DoT", effect: "Summons Stardust Cells that fire instant hitscan shots and apply stacking Celled DoT (up to 10×).", duration: "Unlimited", stacking: "Uses 1 minion slot per Cell.", extraItems: ["Stardust Cell Staff"] },
  { name: "Stardust Dragon", kind: "Buff", hm: 1, img: imgOf("Stardust Dragon Staff"), shortEffect: "Single Stardust Dragon grows longer per slot", effect: "Summons one continuous flying Stardust Dragon that adds +1 body segment (+23%–45% damage) per extra minion slot.", duration: "Unlimited", stacking: "Passes through all walls; strongest multi-target Lunar minion.", extraItems: ["Stardust Dragon Staff"] },
  { name: "Terraprisma", kind: "Buff", hm: 1, img: imgOf("Terraprisma"), shortEffect: "Radiant swords with instant dash tracking", effect: "Summons Terraprisma blades that sweep instantly across the screen with zero target drop-off.", duration: "Unlimited", stacking: "Guaranteed from defeating Daytime Empress of Light.", extraItems: ["Terraprisma"] },
  { name: "Twins", kind: "Buff", hm: 1, img: imgOf("Optic Staff"), shortEffect: "Spawns 2 Mini Twins per minion slot", effect: "Each summon slot spawns both a Retinamini (lasers) and a Spazmamini (dasher) with local i-frames.", duration: "Unlimited", stacking: "Great crowd control immediately after defeating The Twins.", extraItems: ["Optic Staff"] },
  { name: "UFO", kind: "Buff", hm: 1, img: imgOf("Xeno Staff"), shortEffect: "UFO minions fire instant hitscan lasers", effect: "Summons flying Martian Saucers that teleport cleanly beside targets and fire hitscan lasers that never miss.", duration: "Unlimited", stacking: "Uses 1 minion slot per UFO (Martian Saucer).", extraItems: ["Xeno Staff"] },
  { name: "Vampire Frog", kind: "Buff", hm: 0, img: imgOf("Vampire Frog Staff"), shortEffect: "Vampire Frog minion tongue-lashes foes", effect: "Summons grounded Vampire Frogs that attack with multi-hit tongue lashes.", duration: "Unlimited", stacking: "Best Early Pre-HM ground minion (Blood Moon fishing).", extraItems: ["Vampire Frog Staff"] },
  { name: "Whip Spider", kind: "Buff", hm: 0, img: imgOf("Cobwhip"), shortEffect: "Summoned spiderling from Cobwhip", effect: "Spawned temporarily when striking enemies with the Cobwhip.", duration: "Short (whip proc)", stacking: "1.4.5 whip synergy buff.", extraItems: ["Cobwhip"] },

  // --- 32 Core Missing Debuffs ---
  {
    name: "Potion Sickness", kind: "Debuff", hm: 0, img: imgOf("Healing Potion"),
    shortEffect: "Blocks consuming healing potions (60s)",
    effect: "Prevents drinking another Healing Potion or eating Restoration Potions until the timer expires.",
    duration: "60 sec (45 sec with Philosopher's Stone / Charm of Myths)",
    stacking: "Restoration Potion only inflicts 45s (33.75s with Philosopher's Stone).",
    extraItems: ["Healing Potion", "Greater Healing Potion", "Super Healing Potion", "Charm of Myths"],
  },
  {
    name: "Mana Sickness", kind: "Debuff", hm: 0, img: imgOf("Mana Potion"),
    shortEffect: "-25% to -50% magic damage after Mana Potions",
    effect: "Inflicted upon drinking any Mana Potion (including Mana Flower auto-use); starts at -25% magic damage and decays linearly over 5s, stacking up to 10s / -50% magic damage.",
    duration: "5 sec (stacks up to 10 sec)",
    stacking: "Use Mana Regeneration Potion or Star Statues / Celestial Cuffs to avoid Mana Sickness DPS loss.",
    extraItems: ["Mana Potion", "Greater Mana Potion", "Mana Cloak"],
  },
  {
    name: "Chaos State", kind: "Debuff", hm: 1, img: imgOf("Rod of Discord"),
    shortEffect: "Rod of Discord self-damage penalty (1/7 max HP)",
    effect: "Inflicted for 6s each time Rod of Discord is used; teleporting again while active deals 1/7 of your max HP as lethal chaos damage. Rod of Harmony is completely immune.",
    duration: "6 sec",
    stacking: "Blocked permanently by upgrading Rod of Discord to Rod of Harmony in Shimmer (post-Moon Lord).",
    extraItems: ["Rod of Discord"],
  },
  {
    name: "Shimmering", kind: "Debuff", hm: 0, img: imgOf("Bottomless Shimmer Bucket"),
    shortEffect: "Phases downward through solid blocks",
    effect: "Inflicted for 10s upon submerging in Shimmer liquid; makes the player fall straight through solid tiles until reaching an open cavern or liquid. Prevented by Chromatic Cloak.",
    duration: "Up to 10 sec (clears in open space)",
    stacking: "NPCs, Slimes, and Critters touching Shimmer undergo permanent Shimmer transmutations.",
    extraItems: ["Bottomless Shimmer Bucket"],
  },
  {
    name: "Horrified", kind: "Debuff", hm: 0, img: imgOf("Wall of Flesh Relic"),
    shortEffect: "Trying to escape Wall of Flesh kills you",
    effect: "Applied globally during Wall of Flesh; leaving the Underworld or using Magic Mirror/Recall instantly slays the player.",
    duration: "Until Wall of Flesh is defeated or reaches world edge",
    stacking: "Accompanied by The Tongue if you fall behind the Wall.",
    extraItems: ["Wall of Flesh Relic"],
  },
  {
    name: "The Tongue", kind: "Debuff", hm: 0, img: imgOf("Wall of Flesh Relic"),
    shortEffect: "Dragged violently toward Wall of Flesh",
    effect: "If the player moves behind Wall of Flesh or too far ahead, its tongue latches on, pulling the player through blocks and dealing continuous damage.",
    duration: "Until pulled back in front of the Wall",
    stacking: "Keep ahead of the Wall's Mouth to avoid.",
    extraItems: ["Wall of Flesh Relic"],
  },
  {
    name: "Moon Bite", kind: "Debuff", hm: 1, img: imgOf("Moon Lord Relic"),
    shortEffect: "Disables Vampire Knives & Spectre Hood lifesteal",
    effect: "Inflicted when Moon Lord's Tongue latches onto you (14–17s); completely disables all lifesteal effects (Vampire Knives, Spectre Hood) and spawns Moon Leech Clots.",
    duration: "14 sec (Classic) · 17 sec (Expert/Master)",
    stacking: "Kill the 3 Moon Leech Clots quickly or Moon Lord heals +1,000 HP each.",
    extraItems: ["Moon Lord Relic"],
  },
  {
    name: "Creative Shock", kind: "Debuff", hm: 0, img: imgOf("Eternia Crystal"),
    shortEffect: "Disables placing & breaking tiles (OOA)",
    effect: "Active within range of the Eternia Crystal during Old One's Army; prevents placing or mining blocks so the arena cannot be altered mid-event.",
    duration: "Throughout Old One's Army",
    stacking: "Prepare flat lanes and sentries before activating the Eternia Crystal Stand.",
    extraItems: ["Eternia Crystal"],
  },
  {
    name: "Water Candle", kind: "Debuff", hm: 0, img: imgOf("Water Candle"),
    shortEffect: "+33% enemy spawn rate & +50% max spawns",
    effect: "Active near placed or held Water Candles (169×124 tile aura); boosts enemy spawn speed and max concurrent mobs for farming.",
    duration: "While held or within aura",
    stacking: "Stacks with Battle Potion and Blood Moon; canceled out by Peace Candle.",
    extraItems: ["Water Candle"],
  },
  {
    name: "Shadow Candle", kind: "Debuff", hm: 0, img: imgOf("Shadow Candle"),
    shortEffect: "Nullifies Town NPC enemy spawn suppression",
    effect: "Placed Shadow Candles disable the peaceful Town reduction on monster spawns, letting farms run even inside your NPC town.",
    duration: "While within 85 tiles",
    stacking: "Pairs with Water Candle & Battle Potion.",
    extraItems: ["Shadow Candle"],
  },
  {
    name: "Suffocation", kind: "Debuff", hm: 0, img: imgOf("Sand Block"),
    shortEffect: "20 DPS from buried Sand/Silt/Slush",
    effect: "Deals 20 damage per second while the player's head is buried inside falling Sand, Silt, or Slush.",
    duration: "Until head is freed",
    stacking: "Avoid digging straight up beneath unsupported Sand, Silt, or Slush piles.",
    extraItems: ["Sand Block"],
  },
  { name: "Chilled", kind: "Debuff", hm: 0, img: imgOf("Hand Warmer"), shortEffect: "-25% movement speed", effect: "Reduces horizontal movement speed by 25% (from icy water in Expert+ Snow biome or Ice enemies).", duration: "5–15 sec", stacking: "Blocked by Hand Warmer and Ankh Shield.", extraItems: ["Hand Warmer", "Ankh Shield"] },
  { name: "Frozen", kind: "Debuff", hm: 1, img: imgOf("Hand Warmer"), shortEffect: "Cannot move or use items", effect: "Immobilizes the player completely in ice; taking any hit or waiting expires it.", duration: "1–3 sec", stacking: "Blocked by Hand Warmer and Ankh Shield.", extraItems: ["Hand Warmer", "Ankh Shield"] },
  { name: "Silenced", kind: "Debuff", hm: 0, img: imgOf("Megaphone"), shortEffect: "Prevents using Mana / Magic weapons", effect: "Blocks casting any weapon or item that consumes Mana.", duration: "5–10 sec", stacking: "Blocked by Megaphone, Countercurse Mantra, and Ankh Shield.", extraItems: ["Megaphone", "Ankh Shield"] },
  { name: "Cursed", kind: "Debuff", hm: 0, img: imgOf("Nazar"), shortEffect: "Prevents using ANY items or weapons", effect: "Disables using weapons, tools, potions, and mirrors temporarily (Cursed Skull, Enchanted Sword, etc.).", duration: "4–8 sec", stacking: "Blocked by Nazar, Countercurse Mantra, and Ankh Shield.", extraItems: ["Nazar", "Ankh Shield"] },
  { name: "Darkness", kind: "Debuff", hm: 0, img: imgOf("Blindfold"), shortEffect: "Severely shrinks player light radius", effect: "Dims lighting radius around the player.", duration: "15 sec", stacking: "Blocked by Blindfold, Reflective Shades, and Ankh Shield.", extraItems: ["Blindfold", "Ankh Shield"] },
  { name: "Blackout", kind: "Debuff", hm: 1, img: imgOf("Blindfold"), shortEffect: "Near-total vision blackout", effect: "Stronger version of Darkness inflicted by Dark Mummies and Hardmode underground enemies, shrinking visible screen light severely.", duration: "5–10 sec", stacking: "Prevented by Blindfold, Reflective Shades, or Ankh Shield.", extraItems: ["Blindfold", "Ankh Shield"] },
  { name: "Obstructed", kind: "Debuff", hm: 1, img: imgOf("Brain Suckler Banner"), shortEffect: "Brain Suckler blocks all screen vision", effect: "Covers the entire screen in darkness except a tiny circle around the player while a Brain Suckler clings to your head.", duration: "Until Brain Suckler is killed", stacking: "Cannot be blocked by Ankh Shield.", extraItems: ["Ankh Shield"] },
  { name: "Slow", kind: "Debuff", hm: 0, img: imgOf("Fast Clock"), shortEffect: "-50% movement speed", effect: "Halves horizontal movement speed (Pixies, Wraiths, Mummies, Gastropods).", duration: "10–30 sec", stacking: "Blocked by Fast Clock, The Plan, and Ankh Shield.", extraItems: ["Fast Clock", "Ankh Shield"] },
  { name: "Weak", kind: "Debuff", hm: 0, img: imgOf("Vitamins"), shortEffect: "-4 DEF, -5.1% melee dmg, -15% movement", effect: "Lowers defense (-4), melee damage/speed, and movement speed (Ghouls, Chaos Elementals, Shadow Chest Traps).", duration: "5–10 min (unless cured)", stacking: "Blocked by Vitamins, Armor Bracing, and Ankh Shield.", extraItems: ["Vitamins", "Ankh Shield"] },
  { name: "Stoned", kind: "Debuff", hm: 1, img: imgOf("Medusa Head"), shortEffect: "Petrifies player; increases fall damage", effect: "Turns the player to stone when looking directly at Medusa, immobilizing them and making short drops lethal.", duration: "3–5 sec", stacking: "Blocked by Pocket Mirror, Reflective Shades, and Ankh Shield.", extraItems: ["Pocket Mirror", "Ankh Shield"] },
  { name: "Webbed", kind: "Debuff", hm: 0, img: imgOf("Cobweb"), shortEffect: "Immobilizes player in spider webs", effect: "Locks player movement and items briefly (Black Recluse / Jungle Creeper spit).", duration: "1.5 sec", stacking: "Cannot be cleared by Nurse.", extraItems: ["Cobweb"] },
  { name: "Electrified", kind: "Debuff", hm: 1, img: imgOf("Martian Conduit Plating"), shortEffect: "4–16 DPS; 4× damage while moving", effect: "Deals 4 DPS while standing still, jumping to 16 DPS whenever moving horizontally (Martian Madness).", duration: "4–6 sec", stacking: "Stop moving briefly if hit hard in Expert/Master.", extraItems: ["Martian Conduit Plating"] },
  { name: "Feral Bite", kind: "Debuff", hm: 0, img: imgOf("Feral Claws"), shortEffect: "+20% dmg dealt, disabled life regen + random debuffs", effect: "Expert/Master Bat debuff: boosts player damage by +20% (in 1.4+) while halting natural regen and occasionally applying Confusion/Darkness/Silenced/Cursed/Slow/Weak.", duration: "30–90 sec", stacking: "Ankh Shield blocks the secondary random debuffs, not Feral Bite itself.", extraItems: ["Feral Claws"] },
  { name: "Distorted", kind: "Debuff", hm: 1, img: imgOf("Alien Queen Banner"), shortEffect: "Inverts/floats vertical gravity movement", effect: "Inflicted by Alien Queens (Vortex Pillar); periodically pushes the player upward or downward unpredictably.", duration: "5–10 sec", stacking: "Cannot be negated by Gravity Globe.", extraItems: ["Alien Queen Banner"] },
  { name: "Oozed", kind: "Debuff", hm: 1, img: imgOf("Toxic Flask"), shortEffect: "-66% movement speed (Ogre spit)", effect: "Drastically slows movement speed when hit by Old One's Army Ogres.", duration: "8 sec", stacking: "Use wings or hook to stay mobile.", extraItems: ["Toxic Flask"] },
  { name: "Mighty Wind", kind: "Debuff", hm: 0, img: imgOf("Sandstorm in a Bottle"), shortEffect: "Sandstorm wind pushes player horizontally", effect: "Active during Sandstorms when wind speed exceeds 38 mph; pushes players in the wind's direction (faster with wind, slower against it).", duration: "While exposed to Desert Sandstorm", stacking: "Block wind with solid walls behind you.", extraItems: ["Sandstorm in a Bottle"] },
  { name: "Burning", kind: "Debuff", hm: 0, img: imgOf("Hellstone"), shortEffect: "30 DPS & -50% move speed from hot tiles", effect: "Inflicted by standing on Hellstone, Meteorite, or Hellstone Bricks without protection.", duration: "While standing on hot blocks", stacking: "Prevented completely by Obsidian Skull, Obsidian Shield, Ankh Shield, or Terraspark Boots.", extraItems: ["Hellstone", "Ankh Shield", "Terraspark Boots"] },
  { name: "Withered Armor", kind: "Debuff", hm: 1, img: imgOf("Armor Polish"), shortEffect: "Halves player Defense (OOA)", effect: "Inflicted by Wither Beasts during Old One's Army; cuts current Defense in half.", duration: "8 sec", stacking: "Does not affect Armor Polish.", extraItems: ["Armor Polish"] },
  { name: "Withered Weapon", kind: "Debuff", hm: 1, img: imgOf("Vitamins"), shortEffect: "Halves player weapon damage (OOA)", effect: "Inflicted by Wither Beasts during Old One's Army; cuts all player damage dealt in half.", duration: "8 sec", stacking: "Target Wither Beasts with Sentries or clear fast.", extraItems: ["Vitamins"] },
  { name: "Oiled", kind: "Debuff", hm: 1, img: imgOf("Torch"), shortEffect: "Bonus +25 DPS when enemy is also On Fire", effect: "Coats enemies in oil (Huntress's Buckler / Red Riding armor set bonus), adding +25 DPS whenever they also suffer On Fire!, Frostburn, Cursed Inferno, or Shadowflame.", duration: "15 sec", stacking: "Stacks with all burn DoTs simultaneously.", extraItems: ["Torch"] },
  { name: "Wet", kind: "Debuff", hm: 0, img: imgOf("Water Gun"), shortEffect: "Cosmetic dripping water status", effect: "Visual-only dripping water effect from Water Gun, Slime Gun (Slime), or Bubble.", duration: "30 sec", stacking: "Purely cosmetic.", extraItems: ["Water Gun"] },

  // --- 16 Core Missing Station, NPC & Armor-Set Buffs ---
  { name: "Sugar Rush", kind: "Station", hm: 0, img: imgOf("Slice of Cake"), shortEffect: "+20% mining speed & +20% movement speed", effect: "Interact with a placed Slice of Cake (gifted by Party Girl during Parties) for 2 minutes of +20% mining and run speed.", duration: "2 min (refreshed on click)", stacking: "Stacks with Ancient Chisel & Mining Potion up to the +70% mining speed cap.", extraItems: ["Slice of Cake"] },
  { name: "Peace Candle", kind: "Station", hm: 0, img: imgOf("Peace Candle"), shortEffect: "-23% enemy spawn rate & -30% max spawns", effect: "Placed or held Peace Candle reduces nearby monster spawns (great for boss arenas and building).", duration: "While held or within 169×124 tile aura", stacking: "Stacks with Calming Potion and Sunflowers; cancels Water Candle.", extraItems: ["Peace Candle"] },
  { name: "Dryad's Blessing", kind: "Buff", hm: 0, img: imgOf("Nature's Gift"), shortEffect: "+8 DEF, +3 HP/s regen & Thorns (NPC aura)", effect: "Cast automatically by a nearby Dryad when enemies threaten the town; grants players +8 DEF, +3 HP/s regen, Thorns (50% reflected damage), and inflicts Dryad's Bane DoT on enemies.", duration: "While inside Dryad's leaf barrier", stacking: "Dryad's Bane DoT scales up automatically after each boss tier.", extraItems: ["Nature's Gift"] },
  { name: "Titanium Barrier", kind: "Buff", hm: 1, img: imgOf("Titanium Mask"), shortEffect: "Spinning titanium shards damage close foes", effect: "Titanium Armor set bonus: dealing damage generates up to 7 orbiting Titanium Shards that shred close-range enemies and trigger local immunity knockback.", duration: "10 sec (refreshed on hit)", stacking: "Replaces pre-1.4 Shadow Dodge.", extraItems: ["Titanium Mask"] },
  { name: "Holy Protection", kind: "Buff", hm: 1, img: imgOf("Hallowed Mask"), shortEffect: "Negates the next enemy hit (30s cooldown)", effect: "Hallowed / Ancient Hallowed Armor set bonus: attacking an enemy grants a buff that completely dodges the next attack (30s cooldown before re-triggering).", duration: "Until hit (30s cooldown)", stacking: "Does not stack cooldown-bypass with Brain of Confusion, though both roll independently.", extraItems: ["Hallowed Mask"] },
  { name: "Leaf Crystal", kind: "Buff", hm: 1, img: imgOf("Chlorophyte Mask"), shortEffect: "Overhead crystal fires homing leaves", effect: "Chlorophyte Armor set bonus: summons an automatic Leaf Crystal above your head that shoots fast homing leaf bolts at nearby enemies.", duration: "While full Chlorophyte set equipped", stacking: "Works with Melee, Ranged, Magic, and Summon Chlorophyte helmets.", extraItems: ["Chlorophyte Mask"] },
  { name: "Beetle Endurance", kind: "Buff", hm: 1, img: imgOf("Beetle Shell"), shortEffect: "Up to 45% Damage Reduction (3 beetles)", effect: "Beetle Armor (Shell) set bonus: spawns up to 3 Beetles reducing damage taken by 15% / 30% / 45% multiplicatively after Defense.", duration: "Continuous (1 beetle lost per hit)", stacking: "Multiplicative DR pool alongside Endurance Potion and Worm Scarf.", extraItems: ["Beetle Shell"] },
  { name: "Beetle Might", kind: "Buff", hm: 1, img: imgOf("Beetle Scale Mail"), shortEffect: "Up to +30% melee damage & +30% melee speed", effect: "Beetle Armor (Scale Mail) set bonus: dealing melee damage charges up to +10% / +20% / +30% melee damage and speed.", duration: "Decays without dealing melee hits", stacking: "Top mid-late Hardmode melee DPS armor.", extraItems: ["Beetle Scale Mail"] },
  { name: "Solar Shield", kind: "Buff", hm: 1, img: imgOf("Solar Flare Breastplate"), shortEffect: "+20% DR, explosive dash & 150-dmg ram", effect: "Solar Flare Armor set bonus: builds up to 3 charges giving 20% DR and enabling an explosion-dashing Shield slam.", duration: "Recharges 1 charge every 5 sec", stacking: "Highest melee survivability set in Endgame.", extraItems: ["Solar Flare Breastplate"] },
  { name: "Damage Nebula", kind: "Buff", hm: 1, img: imgOf("Nebula Mantle"), shortEffect: "+15% / +30% / +45% all damage (Nebula)", effect: "Dropped by Nebula Armor hits; picking up Damage Boosters stacks up to 3× for +45% all damage for all nearby teammates.", duration: "8 sec per stack", stacking: "Stacks alongside Life Nebula and Mana Nebula boosters.", extraItems: ["Nebula Mantle"] },
  { name: "Life Nebula", kind: "Buff", hm: 1, img: imgOf("Nebula Mantle"), shortEffect: "+3 / +6 / +9 HP/sec regen (Nebula)", effect: "Dropped by Nebula Armor hits; up to 3 stacks provide massive +9 HP/sec flat healing aura to you and nearby allies.", duration: "8 sec per stack", stacking: "Highest flat HP/s buff in Terraria.", extraItems: ["Nebula Mantle"] },
  { name: "Mana Nebula", kind: "Buff", hm: 1, img: imgOf("Nebula Mantle"), shortEffect: "+10 / +20 / +30 Mana/sec regen (Nebula)", effect: "Dropped by Nebula Armor hits; stacks up to 3× to keep Last Prism / Lunar Flare casting without Mana Sickness.", duration: "8 sec per stack", stacking: "Replaces Mana Potions in Endgame boss fights.", extraItems: ["Nebula Mantle"] },
  { name: "Rapid Healing", kind: "Buff", hm: 1, img: imgOf("Palladium Mask"), shortEffect: "+3 HP/sec regeneration on hit (Palladium)", effect: "Palladium Armor set bonus: striking any enemy triggers 5 seconds of +3 HP/sec life regeneration.", duration: "5 sec (refreshed on hit)", stacking: "Stacks with Campfire, Heart Lantern, Honey, and Regeneration Potion.", extraItems: ["Palladium Mask"] },
  { name: "Ballista Panic!", kind: "Buff", hm: 1, img: imgOf("Squire's Shield"), shortEffect: "Greatly boosts Ballista sentry fire rate", effect: "Squire / Valhalla Knight Armor set bonus: taking damage causes all deployed Ballista Sentries to fire bolts dramatically faster for 5 seconds.", duration: "5 sec", stacking: "Encourages tanky melee-hybrid Sentry setups.", extraItems: ["Squire's Shield"] },
  { name: "Cerebral Mindtrick", kind: "Buff", hm: 0, img: imgOf("Brain of Confusion"), shortEffect: "+10% crit & +10% summon dmg after dodge", effect: "Triggered when Brain of Confusion dodges an incoming attack (1/6 chance); grants +10% critical strike chance and +10% summon damage for 4 seconds.", duration: "4 sec", stacking: "Grants a brief dodge cooldown afterward.", extraItems: ["Brain of Confusion"] },
  { name: "Stealth", kind: "Buff", hm: 1, img: imgOf("Vortex Breastplate"), shortEffect: "-1,200 / -750 aggro & massive ranged crit/dmg", effect: "Active when standing still in Shroomite Armor (or toggled via Down+Down in Vortex Armor), trading movement speed for up to +60–80% ranged damage and +20% crit.", duration: "Toggle / Standing still", stacking: "Vortex Stealth works while flying at reduced speed!", extraItems: ["Vortex Breastplate", "Shroomite Mask"] },
];

const buffByLow = new Map((data.buffs || []).map((b) => [b.name.toLowerCase(), b]));
for (const nb of NEW_BUFFS) {
  const existing = buffByLow.get(nb.name.toLowerCase());
  if (existing) {
    Object.assign(existing, nb);
  } else {
    data.buffs.push({ order: data.buffs.length + 1, ...nb });
    buffByLow.set(nb.name.toLowerCase(), data.buffs[data.buffs.length - 1]);
  }
}
data.buffs.forEach((b, i) => { b.order = i + 1; });

/* ============================================================
 * 1B. PATCH BLOOM CONDITIONS ON ALL 7 HERBS
 * ============================================================ */
const HERB_FIXES = {
  "Daybloom": {
    fx: ["Blooms during Daytime (4:30 AM – 7:30 PM) on Forest Grass or Planter Boxes"],
    src: ["Grown naturally on Forest surface Grass or harvested from Clay Pots / Planter Boxes during Day"],
  },
  "Moonglow": {
    fx: ["Blooms during Nighttime (7:30 PM – 4:30 AM) on Jungle Grass or Planter Boxes"],
    src: ["Grown naturally on Jungle Grass or harvested from Clay Pots / Planter Boxes at Night"],
  },
  "Blinkroot": {
    fx: ["Blooms randomly regardless of time or biome on Dirt, Mud, or Planter Boxes"],
    src: ["Grown underground on Dirt/Mud or in Clay Pots / Planter Boxes (random blink cycle)"],
  },
  "Deathweed": {
    fx: ["Blooms during a Blood Moon or Full Moon (night) on Corrupt/Crimson Grass or Planter Boxes"],
    src: ["Grown on Corrupt/Crimson Grass or in Planter Boxes (harvest during Full Moon or Blood Moon)"],
  },
  "Waterleaf": {
    fx: ["Blooms during Rain (anytime) or while submerged in Water on Sand or Planter Boxes"],
    src: ["Grown on Desert Sand or in Planter Boxes (harvest during Rain or when submerged)"],
  },
  "Fireblossom": {
    fx: ["Blooms during Sunset (3:45 PM – 7:30 PM, not raining) or when submerged in Lava on Ash or Planter Boxes"],
    src: ["Grown on Underworld Ash or in Planter Boxes (harvest at Sunset 3:45–7:30 PM or in Lava)"],
  },
  "Shiverthorn": {
    fx: ["Blooms permanently once mature (slow growth) on Snow/Ice or Planter Boxes"],
    src: ["Grown on Surface/Underground Snow & Ice or in Planter Boxes (stays bloomed indefinitely once ripe)"],
  },
};

for (const it of data.items) {
  if (HERB_FIXES[it.name]) {
    it.fx = HERB_FIXES[it.name].fx;
    it.src = HERB_FIXES[it.name].src;
  }
}

/* ============================================================
 * 1C. STRUCTURED DATA FOR 4 HIGH-IMPACT PLAYER GUIDES
 * ============================================================ */
data.guides = {
  shimmer: {
    permanentUpgrades: [
      { item: "Vital Crystal", source: "Life Crystal → Shimmer", bonus: "+20% permanent Life Regeneration speed", limit: "1 per character" },
      { item: "Arcane Crystal", source: "Mana Crystal → Shimmer", bonus: "-20% Mana Regen delay & +10% Mana Regen rate", limit: "1 per character" },
      { item: "Aegis Fruit", source: "Life Fruit → Shimmer (HM)", bonus: "+4 permanent Defense", limit: "1 per character" },
      { item: "Ambrosia", source: "Any Fruit → Shimmer", bonus: "+5% Mining Speed & +5% Tile/Wall Placement Speed", limit: "1 per character" },
      { item: "Gummy Worm", source: "Gold Worm → Shimmer", bonus: "+3 permanent Fishing Power", limit: "1 per character" },
      { item: "Galaxy Pearl", source: "Pink Pearl → Shimmer", bonus: "+0.03 permanent Luck", limit: "1 per character" },
      { item: "Artisan Loaf", source: "Bought from Skeleton Merchant (moon phase)", bonus: "+4 tiles Crafting Station reach radius", limit: "1 per character" },
      { item: "Peddler's Satchel", source: "Peddler's Hat → Shimmer", bonus: "Traveling Merchant carries +1 extra item slot per visit", limit: "1 per world" },
      { item: "Demon Heart", source: "Wall of Flesh Treasure Bag (Expert+)", bonus: "+1 permanent Accessory Slot (active in Expert/Master)", limit: "1 per character" },
      { item: "Torch God's Favor", source: "Survive The Torch God (101+ underground torches)", bonus: "Auto-converts held/placed Torches to biome Torch (positive Torch Luck)", limit: "1 per character" },
      { item: "Minecart Upgrade Kit", source: "Dropped by Mechanical Bosses (Crafted from 3 Mech pieces)", bonus: "Boosts all minecarts up to 102 mph + mounts a defensive laser probe", limit: "1 per character" },
      { item: "Advanced Combat Techniques", source: "Fished during Blood Moon (Pre-HM+)", bonus: "+20% Defense & +20% Attack to all Town NPCs", limit: "1 per world" },
      { item: "Advanced Combat Techniques: Volume Two", source: "Spell Tome → Shimmer (HM)", bonus: "+20% Defense & +20% Attack to all Town NPCs (stacks with Vol. 1)", limit: "1 per world" },
    ],
    oreLadder: [
      "Luminite", "Chlorophyte Ore", "Titanium Ore", "Adamantite Ore",
      "Orichalcum Ore", "Mythril Ore", "Palladium Ore", "Cobalt Ore",
      "Platinum Ore", "Gold Ore", "Tungsten Ore", "Silver Ore",
      "Lead Ore", "Iron Ore", "Tin Ore", "Copper Ore",
    ],
    swapLoops: [
      {
        title: "Ankh Shield Pairs (2-Way Loops)",
        items: [
          ["Blindfold", "Pocket Mirror"],
          ["Vitamins", "Armor Polish"],
          ["Fast Clock", "Trifold Map"],
          ["Adhesive Bandage", "Bezoar"],
          ["Megaphone", "Nazar"],
        ],
        note: "Each pair converts back and forth infinitely in Shimmer — cut Ankh grinding time in half.",
      },
      {
        title: "Shellphone & Info Loops (3-Way Cycle)",
        items: [
          ["Fisherman's Pocket Guide", "Weather Radio", "Sextant"],
        ],
        note: "Cycles clockwise into the next Angler info accessory; Shellphone itself switches Home/Spawn/Ocean/Underworld on right-click.",
      },
      {
        title: "Fishing Tackle Loop (3-Way Cycle)",
        items: [
          ["High Test Fishing Line", "Angler Earring", "Tackle Box"],
        ],
        note: "Duplicate Angler drops shimmer straight into the piece you are missing for the Angler Tackle Bag.",
      },
      {
        title: "Key One-Way & Post-Moon Lord Upgrades",
        items: [
          ["Clentaminator", "Terraformer"],
          ["Rod of Discord", "Rod of Harmony"],
          ["Bottomless Water Bucket", "Bottomless Shimmer Bucket"],
          ["Lava Charm", "Magma Stone"],
        ],
        note: "Terraformer, Rod of Harmony, and Bottomless Shimmer Bucket require Moon Lord defeated; Lava Charm ↔ Magma Stone swaps both ways.",
      },
    ],
    rules: [
      { title: "Decrafting Crafted Gear", body: "Dropping any craftable item into Shimmer splits it back into its exact crafting ingredients (strips reforges cleanly so you can re-craft for free Modifier rolls!)." },
      { title: "Boss & Anti-Exploit Locks", body: "Post-Moon Lord upgrades (Terraformer, Rod of Harmony, Bottomless Shimmer Bucket) and Lihzahrd Temple blocks only transmute after their boss gate. Alchemy-crafted potions may withhold ~33% of ingredients to prevent Alchemy Table duplication." },
      { title: "Coin Luck & Shimmering Debuff", body: "Tossing Coins into Shimmer consumes them for up to +0.20 Coin Luck (instead of transmuting). Submerging players inflicts Shimmering (10s), phasing downward through solid blocks until an open cavern." },
      { title: "Entities, Critters & 26 Town NPC Forms", body: "Slimes morph into Shimmer Slimes; Critters/Gold/Gem Critters become Faelings; Skeletons turn into the Skeleton Merchant; Sparkle Slime Balloons summon Diva Slime; submerging any Town NPC unlocks their alternate Shimmered look." },
    ],
  },
  housing: {
    houseRules: [
      { label: "Total Size Limits", val: "60 to 749 tiles total (including walls/floor/ceiling frame; e.g. 10×6 interior or 3×10 compact). Needs ≥1 solid non-platform floor block away from side walls." },
      { label: "Required Furniture", val: "At least 1 Flat-Surface (Table, Work Bench, Dresser, Piano, Bathtub, Bookcase), 1 Comfort (Chair, Bed, Bench, Sofa, Toilet, Throne), and 1 Light source (Torches/Candles/Lamps — Furnaces don't count)." },
      { label: "Entrance & Walls", val: "At least 1 Door, Trapdoor, Tall Gate, or Platform (in floor/ceiling/wall), plus valid player-placed background walls (no gaps larger than 4×4 tiles; natural dirt walls are invalid)." },
      { label: "Evil Biome Cancellation", val: "Houses fail if Corruption/Crimson score reaches ≥50 within ~45 tiles (each evil block = +1, Hallowed block = -1, Sunflower = -5). Placing 10 Sunflowers can neutralize small nearby patches." },
    ],
    happinessFactors: [
      { factor: "Price Multiplier Range", impact: "75% to 150%", detail: "Best discounts reach 75% buy price (4/3 sell boost); worst crowding/hate hits 150% markup. Goblin Tinkerer & Nurse heals scale directly with Happiness." },
      { factor: "Pylon Purchase Threshold", impact: "≤ 90% Price", detail: "An NPC only sells their biome Pylon when their Happiness multiplier is 0.90 (90%) or better. Using an already-placed Pylon has ZERO happiness requirement." },
      { factor: "Solitude Bonus", impact: "0.95× (-5%)", detail: "Granted if ≤ 2 other Town NPCs live within 25 tiles AND ≤ 3 others live within 120 tiles (space towns ≥120+ tiles apart)." },
      { factor: "Neighbor & Biome Prefs", impact: "Love 0.88× · Like 0.94×", detail: "Dislike adds 1.06×, Hate adds 1.12× (checked within 25 tiles). Princess stacks a flat 0.88× bonus with up to 3 neighbors nearby." },
      { factor: "Crowding Penalty", impact: "+5% per extra NPC", detail: "Applies if >3 other NPCs are within 25 tiles or >4 are within 120 tiles." },
      { factor: "Town Pets & Town Slimes", impact: "0 Crowding · +1 Pylon", detail: "Pets (Cat, Dog, Bunny) and all 8 Town Slimes can share an NPC's house, never add crowding penalties, and count toward the 2-entity minimum needed to power a Pylon!" },
    ],
    pylonRules: [
      "Need 2+ Town NPCs, Town Pets, or Town Slimes housed near the Pylon (Universal Pylon works anywhere with 0 NPCs, sold at 100% Bestiary).",
      "Only 1 Pylon of each biome type can be placed per world; Aether Pylon is obtained by tossing any Pylon into Shimmer.",
      "Teleportation works at any happiness level once placed, but is locked while any Boss is alive or an Invasion is active.",
    ],
    optimalPylons: [
      { biome: "Forest", pylon: "Forest Pylon", npcs: ["Guide", "Zoologist", "Golfer"], reason: "Early-game spawn hub; Zoologist loves Golfer & Forest." },
      { biome: "Snow & Ice", pylon: "Snow Pylon", npcs: ["Cyborg", "Steampunker", "Tax Collector"], reason: "Cyborg and Tax Collector love the Snow biome; Steampunker likes Cyborg." },
      { biome: "Cavern", pylon: "Cavern Pylon", npcs: ["Goblin Tinkerer", "Mechanic", "Clothier"], reason: "Goblin Tinkerer loves Mechanic & Underground/Cavern → max 75% reforge discount!" },
      { biome: "Desert", pylon: "Desert Pylon", npcs: ["Arms Dealer", "Nurse", "Dye Trader"], reason: "Arms Dealer + Nurse love Desert and each other → sells Desert/Hallow/Forest/Snow Pylon reliably." },
      { biome: "Jungle", pylon: "Jungle Pylon", npcs: ["Witch Doctor", "Dryad", "Painter"], reason: "All 3 love/like Jungle and each other; Painter sells Painting/Pylon easily." },
      { biome: "Ocean", pylon: "Ocean Pylon", npcs: ["Angler", "Pirate", "Stylist"], reason: "Angler & Pirate love Ocean; Stylist likes Pirate & Ocean." },
      { biome: "The Hallow", pylon: "Hallow Pylon", npcs: ["Wizard", "Party Girl", "Tavernkeep"], reason: "Party Girl loves Wizard & Hallow; Wizard loves Hallow + likes Merchant." },
      { biome: "Glowing Mushroom", pylon: "Mushroom Pylon", npcs: ["Truffle", "Guide"], reason: "Truffle only spawns in a Surface Glowing Mushroom biome; loves Guide & Mushroom." },
    ],
  },
  alchemy: {
    herbs: [
      { herb: "Daybloom", seed: "Daybloom Seeds", planter: "Daybloom Planter Box", soil: "Forest Grass", bloom: "Daytime (4:30 AM – 7:30 PM)", keyPotions: ["Ironskin Potion", "Regeneration Potion", "Spelunker Potion", "Shine Potion"] },
      { herb: "Moonglow", seed: "Moonglow Seeds", planter: "Moonglow Planter Box", soil: "Jungle Grass", bloom: "Nighttime (7:30 PM – 4:30 AM)", keyPotions: ["Spelunker Potion", "Magic Power Potion", "Mana Regeneration Potion", "Summoning Potion"] },
      { herb: "Blinkroot", seed: "Blinkroot Seeds", planter: "Blinkroot Planter Box", soil: "Dirt / Mud", bloom: "Randomly toggles glow/bloom (any time)", keyPotions: ["Swiftness Potion", "Spelunker Potion", "Mining Potion", "Water Walking Potion"] },
      { herb: "Deathweed", seed: "Deathweed Seeds", planter: "Deathweed Planter Box", soil: "Evil Grass / Stone", bloom: "Blood Moon or Full Moon (Night)", keyPotions: ["Wrath Potion", "Rage Potion", "Battle Potion", "Obsidian Skin Potion"] },
      { herb: "Waterleaf", seed: "Waterleaf Seeds", planter: "Waterleaf Planter Box", soil: "Sand Block", bloom: "During Rain or submerged in Water", keyPotions: ["Obsidian Skin Potion", "Archery Potion", "Crate Potion", "Water Walking Potion"] },
      { herb: "Fireblossom", seed: "Fireblossom Seeds", planter: "Fireblossom Planter Box", soil: "Ash Block", bloom: "Sunset (3:45–7:30 PM, clear) or in Lava", keyPotions: ["Obsidian Skin Potion", "Inferno Potion", "Magic Power Potion", "Greater Luck Potion"] },
      { herb: "Shiverthorn", seed: "Shiverthorn Seeds", planter: "Shiverthorn Planter Box", soil: "Snow / Ice Block", bloom: "Permanently once mature (slow growth)", keyPotions: ["Lifeforce Potion", "Endurance Potion", "Dangersense Potion", "Warmth Potion"] },
    ],
    farmingRules: [
      { item: "Staff of Regrowth", alt: "Axe of Regrowth", body: "Never breaks unbloomed herbs inside Clay Pots or Planter Boxes! Guarantees 1–2 herbs + 1–5 seeds per bloomed plant (even wild unbloomed herbs yield seeds)." },
      { item: "Daybloom Planter Box", alt: "", body: "All 7 Planter Boxes sold by Dryad (1s each, boss-unlocked) work identically for ANY herb type, act as flat pass-through platforms, and shield herbs from stray pickaxes." },
      { item: "Alchemy Table", alt: "Bottle", body: "Grants a 33% chance per ingredient NOT to consume materials when crafting potions (also found in the Dungeon or obtained by Shimmering a Bewitching Table)." },
    ],
    potionRoles: [
      {
        role: "Boss Combat (Universal)",
        tab: "boss",
        potions: [
          { item: "Ironskin Potion", note: "+8 Defense (8 min)" },
          { item: "Regeneration Potion", note: "+2 HP/sec regen (8 min)" },
          { item: "Swiftness Potion", note: "+25% Movement Speed (8 min)" },
          { item: "Endurance Potion", note: "+10% Damage Reduction (4 min)" },
          { item: "Lifeforce Potion", note: "+20% Max HP — up to 600 HP (8 min)" },
          { item: "Heartreach Potion", note: "Massively expands Heart pickup range (8 min)" },
          { item: "Inferno Potion", note: "Fire ring burns projectiles/mobs & gives light (4 min)" },
          { item: "Golden Delight", note: "Exquisitely Stuffed (+4 DEF, +10% dmg, +4% crit, +40% move, +15% mining)" },
          { item: "Thorns Potion", note: "Reflects 100% contact damage back at attackers (8 min)" },
        ],
      },
      {
        role: "Boss Combat (Class Specific)",
        tab: "boss",
        potions: [
          { item: "Wrath Potion", note: "+10% All Damage (Corruption Ebonkoi)" },
          { item: "Rage Potion", note: "+10% Crit Chance (Crimson Hemopiranha)" },
          { item: "Archery Potion", note: "+10% Arrow dmg & +20% Arrow velocity (Ranged)" },
          { item: "Ammo Reservation Potion", note: "20% chance not to consume ammo (Ranged)" },
          { item: "Magic Power Potion", note: "+20% Magic Damage (Magic)" },
          { item: "Mana Regeneration Potion", note: "Removes move penalty & speeds Mana Regen (Magic)" },
          { item: "Summoning Potion", note: "+1 Max Minion slot (Summoner)" },
        ],
      },
      {
        role: "Mining & Exploration",
        tab: "explore",
        potions: [
          { item: "Mining Potion", note: "+25% Mining Speed (stacks up to +70% cap)" },
          { item: "Spelunker Potion", note: "Highlights all Ores, Chests, Life Crystals & Pots" },
          { item: "Dangersense Potion", note: "Highlights Traps, Pressure Plates, Cobwebs & Thorns" },
          { item: "Hunter Potion", note: "Highlights all nearby Enemies, Mimics & Critters" },
          { item: "Obsidian Skin Potion", note: "Complete Lava immunity for Hellstone & WoF" },
          { item: "Featherfall Potion", note: "Slow fall & zero fall damage — great for Space/Wall of Flesh" },
          { item: "Gravitation Potion", note: "Flip gravity to hunt Floating Islands effortlessly" },
          { item: "Biome Sight Potion", note: "Highlights Evil, Hallow & Sand infections through blocks" },
        ],
      },
      {
        role: "Fishing",
        tab: "fishing",
        potions: [
          { item: "Fishing Potion", note: "+15 Fishing Power (8 min)" },
          { item: "Sonar Potion", note: "Shows exact catch name above bobber before reeling" },
          { item: "Crate Potion", note: "Doubles crate catch chance (10% → 25%)" },
        ],
      },
      {
        role: "Building & Mob Farming",
        tab: "build",
        potions: [
          { item: "Builder Potion", note: "+25% Tile/Wall placement speed & +1 tile reach" },
          { item: "Calming Potion", note: "-17% spawn rate & -20% max spawns for safe building" },
          { item: "Battle Potion", note: "+100% spawn rate & +100% max spawns for farms" },
          { item: "Greater Luck Potion", note: "+0.3 Luck decaying over 15 min for rare drops (RoD/Keys)" },
        ],
      },
    ],
  },
  mechanics: {
    difficulties: [
      { stat: "Enemy HP / Damage", classic: "1×", expert: "2× (HM/Post-Plantera up to ~4×)", master: "3× (up to ~6×)" },
      { stat: "Defense Effectiveness", classic: "0.5× (2 DEF = -1 dmg)", expert: "0.75× (4 DEF = -3 dmg)", master: "1.0× (1 DEF = -1 dmg)" },
      { stat: "Base Accessory Slots", classic: "5 slots", expert: "5 (+1 w/ Demon Heart = 6)", master: "6 (+1 w/ Demon Heart = 7)" },
      { stat: "Coins Dropped on Death", classic: "50% (enemies can't loot)", expert: "75% (enemies pick up coins)", master: "100% (enemies pick up coins)" },
      { stat: "Boss Loot & Exclusives", classic: "Standard direct drops", expert: "Treasure Bags + Expert Accessories", master: "Bags + Relics (100%) + Master Pets (25%)" },
      { stat: "Natural Life Regen", classic: "100% normal rate", expert: "50% unless Well Fed", master: "50% unless Well Fed" },
    ],
    drOrder: [
      { step: "1 · Pre-Defense Modifiers", detail: "Banners, Warmth Potion (-30% ice damage), and Dead Man's Sweater apply first to raw incoming hit." },
      { step: "2 · Flat Defense Subtraction", detail: "Subtract floor(Defense × 0.50 / 0.75 / 1.00) in Classic / Expert / Master (damage never drops below 1)." },
      { step: "3 · Additive DR Pool", detail: "Sum flat DR buffs: Endurance Potion (10%), Worm Scarf (17%), Ice Barrier (25%), Chlorophyte Mask (5%), Turtle Shell (15%)." },
      { step: "4 · Multiplicative Set DR", detail: "Apply Beetle Endurance (15% / 30% / 45%) or Solar Shield (20%) multiplicatively after the additive DR pool." },
      { step: "5 · Paladin's Shield Transfer", detail: "If shielded by an ally above 25% HP, 25% of remaining damage transfers to the shield wearer." },
    ],
    luckSources: [
      { source: "Torch Luck", val: "0.00 to +0.20", note: "Matching biome torches nearby boost Luck; Torch God's Favor makes every placed torch biome-correct." },
      { source: "Garden Gnome", val: "+0.20", note: "Static aura covering a 170×125 rectangular tile box around any placed Gnome." },
      { source: "Lantern Night", val: "+0.30", note: "Global buff triggered after first-time Boss/Invasion clears (or randomly 1/14 nights post-Moon Lord)." },
      { source: "Luck Potions", val: "+0.1 / +0.2 / +0.3", note: "Lesser / Normal / Greater Luck Potions boost Luck (strongest right after drinking, decays gradually)." },
      { source: "Coin Luck (Shimmer)", val: "Up to +0.20", note: "Tossing Coins into Shimmer converts their value into temporary Coin Luck (1 Platinum = max +0.20 for ~62 min)." },
      { source: "Ladybug Luck", val: "+0.20 / +0.40", note: "Touching wild Ladybug (+0.2) or Gold Ladybug (+0.4) grants temporary luck; killing Ladybugs gives -0.2/-0.4!" },
      { source: "Galaxy Pearl", val: "+0.03", note: "Permanent account-wide character luck boost from Shimmering a Pink Pearl." },
    ],
    formulas: [
      { title: "Mining Speed Hard Cap (+70%)", body: "Mining bonuses (Ancient Chisel +25%, Mining Potion +25%, Slice of Cake +20%, Exquisitely Stuffed +15%, Mining Armor +30%, Celestial Shell +15%) cap strictly at +70% total — any excess is wasted! Tool modifier speed (Light) scales separately via useTime and DOES stack past +70%." },
      { title: "Armor Penetration (AP)", body: "Every 2 Armor Penetration adds +1 effective damage per hit (half of AP), capped at the target's Defense. Debuffs like Ichor (-15 DEF) and Betsy's Curse (-40 DEF) apply first before AP is checked (Shark Tooth Necklace +5 + Stinger Necklace +5 + Sharpened +12 = +22 AP)." },
      { title: "Critical Strikes & Summons", body: "Base player crit chance is 4%. Additive crit% doubles final damage (2×) AFTER enemy defense subtraction. Minions and Whips cannot crit natively, EXCEPT via Whip summon tag crit buffs (Kaleidoscope +10%, Morning Star +12%)." },
      { title: "Enemy Spawn Window & Caps", body: "Enemies spawn in a 168×94 tile box around the player (excluding an inner 124×70 safe zone). Housing 3+ Town NPCs reduces mob spawns to zero (overridden by Shadow Candle, Blood Moon, or Invasions)." },
      { title: "Life & Mana Regeneration", body: "Standing completely still ramps natural HP regen rapidly (boosted further by Shiny Stone, Campfire, Heart Lantern, Honey). Casting magic pauses Mana Regen for 0.7s–3.7s unless Mana Regeneration Potion or Star/Nebula pickups are active." },
      { title: "Fall Damage & Aggro / Stealth", body: "Safe fall distance is 25 tiles; beyond 25 tiles takes 10 damage per tile (halved by Featherfall/Slime Mount, negated by Lucky Horseshoe or any Wings). Aggro ranges from +400 (Flesh Knuckles / Hero Shield) to -400 (Putrid Scent / Arcane Flower) and -750/-1,200 (Shroomite/Vortex)." },
    ],
  },
};

const outJs = "window.TERRARIA_DATA=" + JSON.stringify(data) + ";";
fs.writeFileSync(JS_PATH, outJs, "utf8");
console.log(
  `Patched guides & buffs (${(outJs.length / (1024 * 1024)).toFixed(2)} MB): ` +
  `${data.buffs.length} buffs, 7 herbs updated, ${Object.keys(data.guides).length} guides added`
);
