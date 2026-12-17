/* Match official terraria.wiki.gg demo animations from data/demo-files.json
 * onto Weapons, Special Tools, Hooks, and Mounts in data/terraria-data.js.
 */
"use strict";
const fs = require("fs");
const path = require("path");

const DATA_DIR = path.join(__dirname, "..", "data");
const demos = JSON.parse(fs.readFileSync(path.join(DATA_DIR, "demo-files.json"), "utf8"));
const jsPath = path.join(DATA_DIR, "terraria-data.js");
const raw = fs.readFileSync(jsPath, "utf8").trim();
const jsonText = raw.replace(/^window\.TERRARIA_DATA\s*=\s*/, "").replace(/;\s*$/, "");
const data = JSON.parse(jsonText);

// Build normalized lookup: "item name" (lowercase, stripped of : and punctuation quirks) -> exact filename
const demoMap = new Map();
for (const fname of demos) {
  const m = fname.match(/^(.+?)_\(demo\)\.(gif|mp4)$/i);
  if (!m) continue;
  const key = m[1].replace(/_/g, " ").toLowerCase();
  // Prefer .gif over .mp4 unless only .mp4 exists (e.g., Drill Containment Unit)
  if (!demoMap.has(key) || (m[2].toLowerCase() === "gif" && !demoMap.get(key).endsWith(".gif"))) {
    demoMap.set(key, fname);
  }
}

// Explicit alias map for wiki filenames that differ slightly from the exact item name
const ALIAS_DEMOS = {
  "Format:C": "Format_C_(demo).gif",
  "Anti-Gravity Hook": "Gravity_Hook_(demo).gif",
  "Ultra Absorbent Sponge": "Ultra_Absorbant_Sponge_(demo).gif",
  "Jack 'O Lantern Launcher": "Jack_O'_Lantern_Launcher_(demo).gif",
  "Bug Net": "Bug_Net_and_Golden_Bug_Net_(demo).gif",
  "Golden Bug Net": "Bug_Net_and_Golden_Bug_Net_(demo).gif",
  "Paper Airplane": "Paper_Airplanes_(demo).gif",
  "White Paper Airplane": "Paper_Airplanes_(demo).gif",
};

// Also allow special non-weapon utility items explicitly in tools/summons/accessories/blocks
const EXTRA_ALLOWED_NAMES = new Set([
  "Magic Mirror", "Ice Mirror", "Cell Phone", "Shellphone",
  "Void Bag", "Drill Containment Unit", "Portal Gun",
  "Rod of Discord", "Rod of Harmony", "Clentaminator",
  "Actuation Rod", "The Grand Design", "Bottomless Water Bucket",
  "Ultra Absorbent Sponge", "Staff of Regrowth", "Axe of Regrowth",
  "Gravedigger's Shovel", "Dirt Rod", "Rubblemaker", "Lawn Mower",
  "Bug Net", "Golden Bug Net", "Breathing Reed", "Umbrella", "Tragic Umbrella",
  "Snake Charmer's Flute", "Step Stool", "Digging Molecart",
  "Lilith's Necklace", "Shield of Cthulhu", "Master Ninja Gear",
  "Yoyo Bag", "Magic Conch", "Demon Conch",
]);

const mobSet = new Set([
  ...(data.mobility?.hooks || []).map((x) => x.name),
  ...(data.mobility?.mounts || []).map((x) => x.name),
]);

const counts = { weapons: 0, tools: 0, mounts_hooks: 0, other_special: 0 };
for (const it of data.items) {
  delete it.demo;
  const inScope =
    it.cat === "weapons" ||
    it.cat === "tools" ||
    mobSet.has(it.name) ||
    (it.cat === "summons" && (it.fx || []).some((f) => /mount|minecart/i.test(f))) ||
    EXTRA_ALLOWED_NAMES.has(it.name);

  if (!inScope) continue;

  let matched = ALIAS_DEMOS[it.name] || demoMap.get(it.name.toLowerCase());
  if (!matched) {
    // Try stripping colons / normalizing punctuation
    const norm = it.name.replace(/:/g, " ").replace(/\s+/g, " ").trim().toLowerCase();
    matched = demoMap.get(norm);
  }
  if (matched) {
    it.demo = matched;
    if (it.cat === "weapons") counts.weapons++;
    else if (mobSet.has(it.name)) counts.mounts_hooks++;
    else if (it.cat === "tools") counts.tools++;
    else counts.other_special++;
  }
}

const outStr = "window.TERRARIA_DATA=" + JSON.stringify(data) + ";";
fs.writeFileSync(jsPath, outStr, "utf8");
const total = counts.weapons + counts.tools + counts.mounts_hooks + counts.other_special;
console.log(`Matched ${total} official demos:`, counts, `JS=${(outStr.length / (1024 * 1024)).toFixed(2)} MB`);
