/* TerrariaDex — Data Store, O(1) Indexes, Recipe & Query Engine */
(() => {
  "use strict";

  const DATA = window.TERRARIA_DATA;
  if (!DATA || !Array.isArray(DATA.items)) {
    const body = document.getElementById("detailBody");
    if (body) {
      body.innerHTML =
        '<div class="card">Failed to load <code>data/terraria-data.js</code>. Run <code>python scripts/scrape_wiki.py</code> first.</div>';
    }
    return;
  }

  const CATEGORIES = [
    ["all", "All"],
    ["bosses", "Bosses"],
    ["npcs", "NPCs"],
    ["events", "Events"],
    ["enemies", "Bestiary"],
    ["biomes", "Biomes"],
    ["buffs", "Buffs"],
    ["weapons", "Weapons"],
    ["armor", "Armor"],
    ["accessories", "Accessories"],
    ["tools", "Tools"],
    ["potions", "Potions"],
    ["ammo", "Ammo"],
    ["materials", "Materials"],
    ["stations", "Stations"],
    ["summons", "Summons"],
    ["blocks", "Blocks"],
    ["vanity", "Vanity"],
    ["misc", "Misc"],
  ];

  const SOURCES = [
    ["any", "Any"],
    ["craft", "Craft"],
    ["shimmer", "Shimmer"],
    ["drop", "Drop"],
    ["loot", "Chest/Crate"],
    ["buy", "Buy"],
  ];

  const SECTION_SUBFILTERS = {
    enemies: [
      ["all", "All"],
      ["Enemy", "Enemies"],
      ["Mini-Boss", "Mini-Bosses"],
      ["Critter", "Critters"],
    ],
    buffs: [
      ["all", "All"],
      ["Debuff", "Debuffs"],
      ["Flask", "Flasks"],
      ["Buff", "Buffs"],
      ["Station", "Stations"],
    ],
    bosses: [
      ["all", "All"],
      ["Pre-HM", "Pre-HM"],
      ["Hardmode", "Hardmode"],
      ["Event", "Event Bosses"],
    ],
    npcs: [
      ["all", "All"],
      ["Pre-HM", "Pre-HM"],
      ["Hardmode", "Hardmode"],
      ["Town Pet", "Pets & Slimes"],
    ],
    events: [
      ["all", "All"],
      ["Pre-HM", "Pre-HM"],
      ["Weather", "Weather"],
      ["Hardmode", "Hardmode"],
      ["Seasonal", "Seasonal"],
    ],
    biomes: [
      ["all", "All"],
      ["Surface", "Surface"],
      ["Underground", "Underground"],
      ["Evil", "Evil & HM"],
      ["Special", "Special"],
    ],
  };

  const ICONIC_ITEMS = [
    "Zenith",
    "Terraspark Boots",
    "Ankh Shield",
    "Shellphone",
    "Terra Blade",
    "Rod of Discord",
    "Solar Flare Breastplate",
    "Minishark",
    "Super Healing Potion",
    "Night's Edge",
  ];

  const KEY_BOSSES = [
    "Eye of Cthulhu",
    "Wall of Flesh",
    "The Twins",
    "Plantera",
    "Golem",
    "Duke Fishron",
    "Empress of Light",
    "Moon Lord",
  ];

  const REFERENCE_PAGES = [
    {
      id: "shimmer",
      name: "Shimmer Encyclopedia & Permanent Upgrades",
      short: "Shimmer & Upgrades",
      icon: "✦",
      color: "var(--shimmer)",
      sub: "306 transmutations, 13 permanent upgrades, ore ladder & swap loops",
    },
    {
      id: "housing",
      name: "Housing, Happiness & Pylons",
      short: "Housing & Pylons",
      icon: "⌂",
      color: "var(--npc)",
      sub: "House limits, evil score, 75%–150% happiness formula & 8-Pylon setup",
    },
    {
      id: "alchemy",
      name: "Alchemy, Herbs & Potion Farming",
      short: "Alchemy & Herbs",
      icon: "⚗",
      color: "var(--buff)",
      sub: "7 herb bloom triggers, Regrowth harvesting & potion loadouts",
    },
    {
      id: "fishing",
      name: "Fishing & Crates",
      short: "Fishing & Crates",
      icon: "🎣",
      color: "var(--biome)",
      sub: "Fishing Power formula, 26 crates (13 pairs), Angler milestones & 41 quest fish",
    },
    {
      id: "modifiers",
      name: "Modifiers & Reforging",
      short: "Modifiers & Reforging",
      icon: "⚒",
      color: "var(--gold)",
      sub: "All 83 weapon, tool & accessory prefixes + Best-in-Slot by class",
      pool: "all",
    },
    {
      id: "mobility",
      name: "Wings, Hooks & Mounts",
      short: "Wings, Hooks & Mounts",
      icon: "✦",
      color: "var(--accent)",
      sub: "Sortable comparison of flight time, height, speed, hover & hook reach",
      tab: "wings",
    },
    {
      id: "mechanics",
      name: "Core Formulas & Difficulty Modes",
      short: "Formulas & Difficulty",
      icon: "∑",
      color: "var(--accent)",
      sub: "Classic / Expert / Master / Journey, Defense & DR order, Luck & caps",
    },
  ];

  const BANDS = [
    { id: 0, label: "Start", rule: "r ≤ 1", bosses: ["King Slime"] },
    { id: 1, label: "Early · Post-EoC/Evil", rule: "r 2", bosses: ["Eye of Cthulhu", "Eater of Worlds", "Brain of Cthulhu", "Dark Mage"] },
    { id: 2, label: "Pre-WoF · Dungeon/Hell", rule: "r 3", bosses: ["Queen Bee", "Skeletron", "Deerclops", "Wall of Flesh"] },
    { id: 3, label: "Early Hardmode", rule: "r 4", bosses: ["Queen Slime", "Dreadnautilus", "Flying Dutchman"] },
    { id: 4, label: "Mech Bosses", rule: "r 5", bosses: ["The Twins", "The Destroyer", "Skeletron Prime", "Ogre"] },
    { id: 5, label: "Post-Mech", rule: "r 6", bosses: ["Mothron", "Mourning Wood", "Pumpking", "Everscream", "Santa-NK1", "Ice Queen"] },
    { id: 6, label: "Plantera", rule: "r 7", bosses: ["Plantera"] },
    { id: 7, label: "Post-Plantera / Golem", rule: "r 8", bosses: ["Golem", "Duke Fishron", "Empress of Light", "Betsy", "Martian Saucer"] },
    { id: 8, label: "Lunar", rule: "r 9", bosses: ["Lunatic Cultist", "Solar Pillar", "Vortex Pillar", "Nebula Pillar", "Stardust Pillar"] },
    { id: 9, label: "Moon Lord / Endgame", rule: "r ≥ 10", bosses: ["Moon Lord"] },
  ];

  const PG_COLS = ["Melee", "Ranged", "Magic", "Summon", "Armor", "Acc"];

  const STATION_TO_ITEMS = {
    "Iron / Lead Anvil": ["Iron Anvil", "Lead Anvil"],
    "Mythril / Orichalcum Anvil": ["Mythril Anvil", "Orichalcum Anvil"],
    "Adamantite / Titanium Forge": ["Adamantite Forge", "Titanium Forge"],
    "Demon / Crimson Altar": [],
    "Placed Bottle": ["Bottle", "Alchemy Table", "Alchemy Flask"],
    "Cooking Pot": ["Cooking Pot", "Cauldron"],
    "Work Bench and Ecto Mist": ["Work Bench"],
    "Heavy Assembler and Ecto Mist": ["Heavy Assembler"],
    "Loom and Ecto Mist": ["Loom"],
    "Iron Anvil and Ecto Mist": ["Iron Anvil", "Lead Anvil"],
    "Table and Chair": ["Wooden Table", "Wooden Chair"],
  };

  const INGREDIENT_ALIASES = {
    "Blue Jellyfish (bait)": "Blue Jellyfish",
    "Green Jellyfish (bait)": "Green Jellyfish",
    "Pink Jellyfish (bait)": "Pink Jellyfish",
  };

  const ITEMS = DATA.items;
  const BOSSES = DATA.bosses || [];
  const NPCS = DATA.npcs || [];
  const EVENTS = DATA.events || [];
  const BEST_MODIFIERS = DATA.bestModifiers || [];
  const MODIFIERS = DATA.modifiers || [];
  const BUFFS = DATA.buffs || [];
  const FISHING_GUIDE = DATA.fishingGuide || {};
  const BIOMES = DATA.biomes || [];
  const ENEMIES = DATA.enemies || [];
  const MOBILITY = DATA.mobility || { wings: [], hooks: [], mounts: [] };
  const ARMOR_SETS = DATA.armorSets || {};
  const ANY_GROUPS = DATA.anyGroups || {};
  const GUIDES = DATA.guides || {};

  // O(1) lookup maps
  const byName = new Map();
  const byNameLower = new Map();
  const byId = new Map();
  const usedIn = new Map();
  const stationRecipes = new Map();
  const searchMeta = new Map();

  const bossByName = new Map();
  const bossByAlias = new Map();
  const bagToBoss = new Map();
  const summonToBosses = new Map();
  const bossDropsMap = new Map();
  const bossSearchMeta = new Map();

  const npcByName = new Map();
  const npcByLower = new Map();
  const npcShopMap = new Map();
  const npcDropsMap = new Map();
  const npcSearchMeta = new Map();

  const eventByName = new Map();
  const eventByLower = new Map();
  const summonToEvents = new Map();
  const bossToEvent = new Map();
  const eventDropsMap = new Map();
  const eventSearchMeta = new Map();

  const buffByName = new Map();
  const buffByLower = new Map();
  const buffSourcesMap = new Map();
  const buffSearchMeta = new Map();

  const biomeByName = new Map();
  const biomeByLower = new Map();
  const biomeByNpcLabel = new Map();
  const biomeHappyNpcsMap = new Map();
  const biomeDropsMap = new Map();
  const biomeSearchMeta = new Map();
  const questFishList = [];

  const enemyByName = new Map();
  const enemyByLower = new Map();
  const enemyDropsMap = new Map();
  const enemySearchMeta = new Map();
  const mobilityByItem = new Map();
  for (const type of ["wings", "hooks", "mounts"]) {
    for (const entry of MOBILITY[type] || []) {
      mobilityByItem.set(entry.name, { type, ...entry });
    }
  }

  function resolveItemByName(name) {
    if (!name) return null;
    const mapped = INGREDIENT_ALIASES[name] || name;
    return byName.get(mapped) || byNameLower.get(mapped.toLowerCase()) || null;
  }

  function resolveStationItems(stationName) {
    if (!stationName) return [];
    if (Object.prototype.hasOwnProperty.call(STATION_TO_ITEMS, stationName)) {
      return STATION_TO_ITEMS[stationName].map((n) => byName.get(n)).filter(Boolean);
    }
    const direct = byName.get(stationName);
    if (direct) return [direct];
    const parts = stationName.split(/\s*(?:\/| and )\s*/i);
    const out = [];
    for (const p of parts) {
      const it = byName.get(p.trim());
      if (it && !out.includes(it)) out.push(it);
    }
    return out;
  }

  function extractStationConditions(stationName) {
    if (!stationName) return [];
    const parts = stationName.split(/\s+and\s+/i);
    if (parts.length <= 1) return [];
    const conds = [];
    for (let i = 1; i < parts.length; i++) {
      const p = parts[i].trim();
      if (p && !byName.has(p)) conds.push(p);
    }
    return conds;
  }

  function raritySortRank(r) {
    const n = Number(r);
    if (n === -13) return 11.6;
    if (n === -12) return 11.5;
    return Number.isFinite(n) ? n : 0;
  }

  // Pass 1: Index bosses (O(BOSSES))
  const bossDropSeen = new Map();
  function addBossDrop(bossName, entry) {
    let seen = bossDropSeen.get(bossName);
    if (!seen) {
      seen = new Set();
      bossDropSeen.set(bossName, seen);
    }
    if (seen.has(entry.item.id)) return;
    seen.add(entry.item.id);
    bossDropsMap.get(bossName).push(entry);
  }

  for (const boss of BOSSES) {
    bossByName.set(boss.name, boss);
    bossByAlias.set(boss.name.toLowerCase(), boss);
    if (boss.aliases) {
      for (const a of boss.aliases) bossByAlias.set(a.toLowerCase(), boss);
    }
    if (boss.bag) bagToBoss.set(boss.bag, boss.name);
    for (const sItem of boss.summonItems || []) {
      const list = summonToBosses.get(sItem) || [];
      if (!list.includes(boss)) list.push(boss);
      summonToBosses.set(sItem, list);
    }
    const extra = [
      boss.tier,
      boss.biome,
      boss.shortSpawn,
      ...(boss.summonItems || []),
      ...(boss.aliases || []),
      ...(boss.methods || []),
    ];
    bossSearchMeta.set(boss.name, {
      nameLower: boss.name.toLowerCase(),
      extraLower: extra.join(" ").toLowerCase(),
    });
    bossDropsMap.set(boss.name, []);
  }

  for (const npc of NPCS) {
    npcByName.set(npc.name, npc);
    npcByLower.set(npc.name.toLowerCase(), npc);
    npcShopMap.set(npc.name, []);
    npcDropsMap.set(npc.name, []);
    const prefExtra = [];
    if (npc.prefs) {
      for (const grp of [npc.prefs.biome, npc.prefs.npc]) {
        if (!grp) continue;
        prefExtra.push(...(grp.love || []), ...(grp.like || []), ...(grp.dislike || []), ...(grp.hate || []));
      }
    }
    const extra = [
      npc.tier,
      npc.role,
      npc.shortUnlock,
      npc.bestSetup,
      ...(npc.unlock || []),
      ...(npc.services || []),
      ...prefExtra,
    ];
    npcSearchMeta.set(npc.name, {
      nameLower: npc.name.toLowerCase(),
      extraLower: extra.join(" ").toLowerCase(),
    });
  }

  const eventDropSeen = new Map();
  function addEventDrop(eventName, entry) {
    let seen = eventDropSeen.get(eventName);
    if (!seen) {
      seen = new Set();
      eventDropSeen.set(eventName, seen);
    }
    if (seen.has(entry.item.id)) return;
    seen.add(entry.item.id);
    eventDropsMap.get(eventName).push(entry);
  }

  for (const ev of EVENTS) {
    eventByName.set(ev.name, ev);
    eventByLower.set(ev.name.toLowerCase(), ev);
    eventDropsMap.set(ev.name, []);
    for (const sItem of ev.summonItems || []) {
      const list = summonToEvents.get(sItem) || [];
      if (!list.includes(ev)) list.push(ev);
      summonToEvents.set(sItem, list);
    }
    for (const bName of ev.bosses || []) {
      if (!bossToEvent.has(bName)) bossToEvent.set(bName, ev);
    }
    const extra = [
      ev.tier,
      ev.time,
      ev.prereq,
      ev.shortTrigger,
      ...(ev.summonItems || []),
      ...(ev.bosses || []),
      ...(ev.triggers || []),
      ...(ev.waves || []),
    ];
    eventSearchMeta.set(ev.name, {
      nameLower: ev.name.toLowerCase(),
      extraLower: extra.join(" ").toLowerCase(),
    });
  }

  function findEventForEnv(envStr) {
    if (!envStr) return null;
    const low = envStr.toLowerCase();
    for (const ev of EVENTS) {
      for (const kw of ev.envKeywords || []) {
        if (low.includes(kw)) return ev;
      }
    }
    return null;
  }

  const buffSourceSeen = new Map();
  function addBuffSource(buffName, item) {
    if (!item || !buffSourcesMap.has(buffName)) return;
    let seen = buffSourceSeen.get(buffName);
    if (!seen) {
      seen = new Set();
      buffSourceSeen.set(buffName, seen);
    }
    if (seen.has(item.id)) return;
    seen.add(item.id);
    buffSourcesMap.get(buffName).push(item);
  }

  for (const b of BUFFS) {
    buffByName.set(b.name, b);
    buffByLower.set(b.name.toLowerCase(), b);
    buffSourcesMap.set(b.name, []);
    const extra = [
      b.kind,
      b.shortEffect,
      b.effect,
      b.duration,
      b.stacking,
      ...(b.bossImmunities || []),
      ...(b.extraItems || []),
    ];
    buffSearchMeta.set(b.name, {
      nameLower: b.name.toLowerCase(),
      extraLower: extra.join(" ").toLowerCase(),
    });
  }

  const biomeDropSeen = new Map();
  function addBiomeDrop(biomeName, entry) {
    if (!biomeDropsMap.has(biomeName)) return;
    let seen = biomeDropSeen.get(biomeName);
    if (!seen) {
      seen = new Set();
      biomeDropSeen.set(biomeName, seen);
    }
    if (seen.has(entry.item.id)) return;
    seen.add(entry.item.id);
    biomeDropsMap.get(biomeName).push(entry);
  }

  for (const bm of BIOMES) {
    biomeByName.set(bm.name, bm);
    biomeByLower.set(bm.name.toLowerCase(), bm);
    biomeHappyNpcsMap.set(bm.name, { love: [], like: [] });
    biomeDropsMap.set(bm.name, []);
    for (const lbl of bm.npcBiome || []) {
      biomeByNpcLabel.set(lbl.toLowerCase(), bm);
    }
    const extra = [
      bm.tier,
      bm.shortDesc,
      bm.pylon,
      bm.biomeKey,
      bm.biomeWeapon,
      bm.notes,
      ...(bm.ores || []),
      ...(bm.crates || []),
      ...(bm.catches || []),
      ...(bm.bosses || []),
      ...(bm.chests || []),
      ...(bm.envKeywords || []),
    ].filter(Boolean);
    biomeSearchMeta.set(bm.name, {
      nameLower: bm.name.toLowerCase(),
      extraLower: extra.join(" ").toLowerCase(),
    });
  }

  for (const npc of NPCS) {
    const bp = npc.prefs?.biome;
    if (!bp) continue;
    for (const lbl of bp.love || []) {
      const bm = biomeByNpcLabel.get(lbl.toLowerCase());
      if (bm) biomeHappyNpcsMap.get(bm.name).love.push(npc);
    }
    for (const lbl of bp.like || []) {
      const bm = biomeByNpcLabel.get(lbl.toLowerCase());
      if (bm) biomeHappyNpcsMap.get(bm.name).like.push(npc);
    }
  }

  function findBiomeForEnv(envStr) {
    if (!envStr) return null;
    const low = envStr.toLowerCase();
    for (const bm of BIOMES) {
      for (const kw of bm.envKeywords || []) {
        if (low.includes(kw)) return bm;
      }
    }
    return null;
  }

  const enemyDropSeen = new Map();
  function addEnemyDrop(enemyName, entry) {
    if (!enemyDropsMap.has(enemyName)) return;
    let seen = enemyDropSeen.get(enemyName);
    if (!seen) {
      seen = new Set();
      enemyDropSeen.set(enemyName, seen);
    }
    if (seen.has(entry.item.id)) return;
    seen.add(entry.item.id);
    enemyDropsMap.get(enemyName).push(entry);
  }

  function resolveEnemyByName(rawSrc) {
    if (!rawSrc) return null;
    const clean = String(rawSrc).replace(/\s*\(bonus drop\)$/i, "").trim();
    return enemyByName.get(clean) || enemyByLower.get(clean.toLowerCase()) || null;
  }

  for (const en of ENEMIES) {
    enemyByName.set(en.name, en);
    enemyByLower.set(en.name.toLowerCase(), en);
    enemyDropsMap.set(en.name, []);
    const extra = [en.kind, en.env, en.banner, en.bait, en.note].filter(Boolean);
    enemySearchMeta.set(en.name, {
      nameLower: en.name.toLowerCase(),
      extraLower: extra.join(" ").toLowerCase(),
    });
  }

  // Pass 2: Single pass over ITEMS for name/id, search meta, boss drops, bag loot & usedIn
  const usedInSeen = new Map();
  function addUsedIn(targetKey, entry) {
    let arr = usedIn.get(targetKey);
    let seen = usedInSeen.get(targetKey);
    if (!arr) {
      arr = [];
      seen = new Set();
      usedIn.set(targetKey, arr);
      usedInSeen.set(targetKey, seen);
    }
    const sig = `${entry.item.id}|${entry.st}|${entry.sh ? 1 : 0}`;
    if (seen.has(sig)) return;
    seen.add(sig);
    arr.push(entry);
  }

  const pendingBagDrops = [];

  for (const item of ITEMS) {
    const nameLower = item.name.toLowerCase();
    byName.set(item.name, item);
    byNameLower.set(nameLower, item);
    byId.set(item.id, item);

    const extra = [];
    const stationsLower = [];

    if (item.rec) {
      for (const r of item.rec) {
        extra.push(r.st);
        stationsLower.push(r.st.toLowerCase());
        const mappedStations = STATION_TO_ITEMS[r.st];
        if (mappedStations) {
          for (const ms of mappedStations) stationsLower.push(ms.toLowerCase());
        }
        for (const [ingName, qty] of r.ings) {
          const canonicalIng = INGREDIENT_ALIASES[ingName] || ingName;
          extra.push(canonicalIng);
          const entry = { item, st: r.st, amt: r.amt || 1, sh: !!r.sh, qty: qty || 1, via: canonicalIng };
          addUsedIn(canonicalIng, entry);
          const members = ANY_GROUPS[canonicalIng];
          if (members) {
            for (const m of members) addUsedIn(m, entry);
          }
        }
      }
    }

    if (item.drops) {
      for (const d of item.drops) {
        extra.push(d.src);
        if (d.env) extra.push(d.env);
        const boss = bossByAlias.get(d.src.toLowerCase());
        if (boss) {
          addBossDrop(boss.name, {
            item,
            rate: d.rate || "—",
            qty: d.qty || "1",
            note: d.note || "",
            viaBag: false,
            mode: item.r === -13 ? "Master" : item.r === -12 ? "Expert" : "",
          });
        }
        const npcDropper = npcByLower.get(d.src.toLowerCase());
        if (npcDropper) {
          npcDropsMap.get(npcDropper.name).push({
            item,
            rate: d.rate || "—",
            qty: d.qty || "1",
            note: d.note || "",
          });
        }
        const enDropper = !boss && !npcDropper ? resolveEnemyByName(d.src) : null;
        if (enDropper) {
          addEnemyDrop(enDropper.name, {
            item,
            rate: d.rate || "—",
            qty: d.qty || "1",
            note: d.note || "",
            env: d.env || "",
          });
        }
        const evMatch = findEventForEnv(d.env);
        if (evMatch) {
          addEventDrop(evMatch.name, {
            item,
            src: d.src,
            rate: d.rate || "—",
            qty: d.qty || "1",
            note: d.note || "",
          });
        } else {
          const bmMatch = findBiomeForEnv(d.env);
          if (bmMatch) {
            addBiomeDrop(bmMatch.name, {
              item,
              src: d.src,
              rate: d.rate || "—",
              qty: d.qty || "1",
              note: d.note || "",
            });
          }
        }
      }
    }

    if (item.loot) {
      for (const l of item.loot) {
        extra.push(l.src);
        const bagBoss = bagToBoss.get(l.src);
        if (bagBoss) {
          pendingBagDrops.push([bagBoss, {
            item,
            rate: `${l.rate || "—"} (Bag)`,
            qty: l.qty || "1",
            note: l.note || "",
            viaBag: true,
            mode: item.r === -13 ? "Master" : item.r === -12 ? "Expert" : "",
          }]);
        }
      }
    }

    if (item.buy) {
      if (item.buy.npcs) {
        extra.push(...item.buy.npcs);
        for (const nName of item.buy.npcs) {
          const npc = npcByName.get(nName) || npcByLower.get(nName.toLowerCase());
          if (npc) {
            npcShopMap.get(npc.name).push({
              item,
              cost: item.buy.cost || "",
              copper: item.buy.copper || 0,
            });
          }
        }
      }
      if (item.buy.cost) extra.push(item.buy.cost);
    }
    if (item.fx) extra.push(...item.fx);
    if (item.set) extra.push(item.set);
    if (item.qf) {
      extra.push(item.qf.biome, item.qf.depth, item.qf.liquid);
      questFishList.push(item);
    } else if (item.src && item.src.some((s) => s.toLowerCase().includes("angler's active daily quest"))) {
      questFishList.push(item);
    }
    if (item.src) {
      extra.push(...item.src);
    }
    if (item.st) {
      for (const bn of item.st.buffs || []) {
        const bObj = buffByName.get(bn) || buffByLower.get(bn.toLowerCase());
        if (bObj) addBuffSource(bObj.name, item);
      }
      for (const dn of item.st.debuffs || []) {
        const dObj = buffByName.get(dn) || buffByLower.get(dn.toLowerCase());
        if (dObj) addBuffSource(dObj.name, item);
      }
    }

    searchMeta.set(item.id, {
      nameLower,
      extraLower: extra.join(" ").toLowerCase(),
      stationsLower: stationsLower.join(" "),
      clsLower: (item.st && item.st.cls ? item.st.cls : "").toLowerCase(),
    });
  }

  // Apply bag drops after direct drops so direct drops take priority on duplicate item IDs
  for (const [bossName, entry] of pendingBagDrops) {
    addBossDrop(bossName, entry);
  }
  for (const list of bossDropsMap.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name));
  }
  for (const list of npcShopMap.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || (b.copper - a.copper) || a.item.name.localeCompare(b.item.name));
  }
  for (const list of npcDropsMap.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name));
  }

  // Merge extra event rewards & linked event boss drops into eventDropsMap
  for (const ev of EVENTS) {
    for (const bName of ev.bosses || []) {
      for (const bd of bossDropsMap.get(bName) || []) {
        addEventDrop(ev.name, {
          item: bd.item,
          src: bName,
          rate: bd.rate || "—",
          qty: bd.qty || "1",
          note: bd.note || "",
        });
      }
    }
    for (const itemName of ev.extraLootItems || []) {
      const it = byName.get(itemName);
      if (it) {
        addEventDrop(ev.name, {
          item: it,
          src: it.drops?.[0]?.src || ev.name,
          rate: it.drops?.[0]?.rate || "Event",
          qty: it.drops?.[0]?.qty || "1",
          note: "",
        });
      }
    }
    eventDropsMap.get(ev.name).sort(
      (a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name)
    );
  }
  for (const b of BUFFS) {
    for (const itemName of b.extraItems || []) {
      const it = byName.get(itemName);
      if (it) addBuffSource(b.name, it);
    }
    buffSourcesMap.get(b.name).sort(
      (a, b2) => (raritySortRank(b2.r) - raritySortRank(a.r)) || a.name.localeCompare(b2.name)
    );
  }
  for (const list of biomeDropsMap.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name));
  }
  for (const list of enemyDropsMap.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name));
  }
  questFishList.sort((a, b) => a.name.localeCompare(b.name));
  for (const list of usedIn.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name));
  }

  // Index crafting stations now that byName is populated
  const stationSeen = new Map();
  for (const item of ITEMS) {
    if (!item.rec) continue;
    for (const r of item.rec) {
      if (r.sh) continue;
      const benches = resolveStationItems(r.st);
      for (const bench of benches) {
        let list = stationRecipes.get(bench.name);
        let seen = stationSeen.get(bench.name);
        if (!list) {
          list = [];
          seen = new Set();
          stationRecipes.set(bench.name, list);
          stationSeen.set(bench.name, seen);
        }
        const sig = `${item.id}|${r.st}`;
        if (seen.has(sig)) continue;
        seen.add(sig);
        list.push({ item, st: r.st, amt: r.amt || 1, ings: r.ings });
      }
    }
  }
  for (const list of stationRecipes.values()) {
    list.sort((a, b) => (raritySortRank(b.item.r) - raritySortRank(a.item.r)) || a.item.name.localeCompare(b.item.name));
  }

  // Persistence helpers
  function loadJson(key, sanitize) {
    try {
      const raw = localStorage.getItem(key);
      return sanitize(raw ? JSON.parse(raw) : []);
    } catch {
      return sanitize([]);
    }
  }

  function saveJson(key, val) {
    try {
      localStorage.setItem(key, JSON.stringify(val));
    } catch {
      // Ignore storage quota or private-mode restrictions
    }
  }

  // Shared application state
  const state = {
    view: "wiki", // wiki | grid | graph
    query: "",
    cat: "all",
    src: "any",
    subFilter: "all",
    prog: "all",
    sort: "relevance",
    filtered: [],
    renderedCount: 0,
    kbIndex: -1,
    selected: null, // { kind: 'item' | 'boss', data }
    recipeTab: "direct", // direct | tree | base
    usedFilter: "",
    stationFilter: "",
    stationShowAll: false,
    desktopBrowseOpen: true,
    desktopBrowsePinned: false,
    history: [],
    histIdx: -1,
    watchlist: loadJson("terrariadex_watchlist", (a) =>
      Array.isArray(a)
        ? a.filter(
            (n) =>
              typeof n === "string" &&
              (n.startsWith("boss:")
                ? bossByName.has(n.slice(5))
                : n.startsWith("npc:")
                ? npcByName.has(n.slice(4))
                : n.startsWith("event:")
                ? eventByName.has(n.slice(6))
                : n.startsWith("buff:")
                ? buffByName.has(n.slice(5))
                : n.startsWith("biome:")
                ? biomeByName.has(n.slice(6))
                : n.startsWith("enemy:")
                ? enemyByName.has(n.slice(6))
                : byName.has(n))
          )
        : []
    ),
    recentQueries: loadJson("td_recent_queries", (a) => (Array.isArray(a) ? a.slice(0, 8) : [])),
  };

  // Cached DOM references
  const $ = (id) => document.getElementById(id);
  const el = {
    app: $("app"),
    totalBadge: $("totalBadge"),
    brandHome: $("brandHome"),
    modeTabs: document.querySelectorAll(".mode-tab"),
    wikiView: $("wikiView"),
    gridView: $("gridView"),
    graphView: $("graphView"),
    searchInput: $("searchInput"),
    clearSearchBtn: $("clearSearchBtn"),
    openSpotlightBtn: $("openSpotlightBtn"),
    filterBar: $("filterBar"),
    mobileFilterToggle: $("mobileFilterToggle"),
    catFilters: $("catFilters"),
    srcFilters: $("srcFilters"),
    progFilters: $("progFilters"),
    sortSelect: $("sortSelect"),
    resultCount: $("resultCount"),
    resetFiltersBtn: $("resetFiltersBtn"),
    mobileQuickStrip: $("mobileQuickStrip"),
    itemList: $("itemList"),
    workspace: $("workspace"),
    detailBody: $("detailBody"),
    detailActions: $("detailActions"),
    backBtn: $("backBtn"),
    fwdBtn: $("fwdBtn"),
    desktopBrowseBtn: $("desktopBrowseBtn"),
    mobileHomeBtn: $("mobileHomeBtn"),
    mobileBackBtn: $("mobileBackBtn"),
    breadcrumbs: $("breadcrumbs"),
    drawerBackdrop: $("drawerBackdrop"),
    watchlistBtn: $("watchlistBtn"),
    watchlistCount: $("watchlistCount"),
    watchlistDrawer: $("watchlistDrawer"),
    watchlistBody: $("watchlistBody"),
    closeWatchlistBtn: $("closeWatchlistBtn"),
    groupModal: $("groupModal"),
    groupModalTitle: $("groupModalTitle"),
    groupModalBody: $("groupModalBody"),
    closeGroupModalBtn: $("closeGroupModalBtn"),
    // Spotlight
    spotBackdrop: $("spotlightBackdrop"),
    spotShell: $("spotShell"),
    spotInput: $("spotInput"),
    spotClearBtn: $("spotClearBtn"),
    spotCloseBtn: $("spotCloseBtn"),
    spotHints: $("spotHints"),
    spotRecent: $("spotRecent"),
    spotList: $("spotList"),
    spotPreview: $("spotPreview"),
    // Progression Grid
    pgStageSelect: $("pgStageSelect"),
    pgMobileClassBar: $("pgMobileClassBar"),
    pgMatrix: document.querySelector(".pg-matrix"),
    pgMatrixBody: $("pgMatrixBody"),
    pgDrawer: $("pgDrawer"),
    pgDrawerTitle: $("pgDrawerTitle"),
    pgDrawerBody: $("pgDrawerBody"),
    pgDrawerClose: $("pgDrawerClose"),
    // Fullscreen Graph
    graphJumpInput: $("graphJumpInput"),
    graphJumpDd: $("graphJumpDd"),
    graphBackBtn: $("graphBackBtn"),
    graphCenterBtn: $("graphCenterBtn"),
    graphCollapseBtn: $("graphCollapseBtn"),
    graphCrumbs: $("graphCrumbs"),
    graphOpenWikiBtn: $("graphOpenWikiBtn"),
    graphCanvasWrap: $("graphCanvasWrap"),
    graphStage: $("graphStage"),
    // Floating Tooltip
    tTooltip: $("tTooltip"),
  };

  function isMobileViewport() {
    return window.matchMedia ? window.matchMedia("(max-width: 859px)").matches : window.innerWidth <= 859;
  }

  function canHover() {
    return window.matchMedia ? window.matchMedia("(hover: hover) and (pointer: fine)").matches : true;
  }

  // Recipe & crafting tree helpers
  function standardRecipes(item) {
    return item && item.rec ? item.rec.filter((r) => !r.sh) : [];
  }

  function shimmerRecipes(item) {
    return item && item.rec ? item.rec.filter((r) => r.sh) : [];
  }

  function pickPrimaryRecipe(item) {
    const std = standardRecipes(item);
    if (!std.length) return null;
    return std.find((r) => r.st !== "Chlorophyte Extractinator") || std[0];
  }

  function orderedRecipes(item) {
    if (!item || !item.rec || !item.rec.length) return [];
    const std = standardRecipes(item).slice().sort((a, b) => {
      const ae = a.st === "Chlorophyte Extractinator" ? 1 : 0;
      const be = b.st === "Chlorophyte Extractinator" ? 1 : 0;
      return ae - be;
    });
    return [...std, ...shimmerRecipes(item)];
  }

  function buildCraftingTree(name, qty, depth, visited) {
    const item = resolveItemByName(name);
    if (!item || depth >= 9 || visited.has(item.name)) {
      return { name, item, qty, recipe: null, children: [] };
    }
    const recipe = pickPrimaryRecipe(item);
    if (!recipe) return { name: item.name, item, qty, recipe: null, children: [] };
    const nextVisited = new Set(visited);
    nextVisited.add(item.name);
    const crafts = Math.ceil(qty / (recipe.amt || 1));
    const children = recipe.ings.map(([ingName, ingQty]) =>
      buildCraftingTree(ingName, (ingQty || 1) * crafts, depth + 1, nextVisited)
    );
    return { name: item.name, item, qty, recipe, children };
  }

  function collectBaseMaterials(node, outMap) {
    if (!node.children || !node.children.length) {
      outMap.set(node.name, (outMap.get(node.name) || 0) + node.qty);
      return;
    }
    for (const child of node.children) collectBaseMaterials(child, outMap);
  }

  const quickHintCache = new Map();
  function getQuickHint(ingName) {
    if (quickHintCache.has(ingName)) return quickHintCache.get(ingName);
    let hint = "";
    if (ANY_GROUPS[ingName]) {
      hint = `Group (${ANY_GROUPS[ingName].length} options)`;
    } else {
      const item = resolveItemByName(ingName);
      if (item) {
        const rec = pickPrimaryRecipe(item);
        if (rec) {
          hint = `Craft @ ${rec.st}`;
        } else if (item.buy) {
          const who = item.buy.npcs && item.buy.npcs.length ? item.buy.npcs[0] : "NPC";
          hint = `Buy: ${who}${item.buy.cost ? " · " + item.buy.cost : ""}`;
        } else if (item.drops && item.drops.length) {
          const more = item.drops.length > 1 ? ` +${item.drops.length - 1}` : "";
          hint = `Drop: ${item.drops[0].src}${item.drops[0].rate ? " · " + item.drops[0].rate : ""}${more}`;
        } else if (item.loot && item.loot.length) {
          const more = item.loot.length > 1 ? ` +${item.loot.length - 1}` : "";
          hint = `Loot: ${item.loot[0].src}${more}`;
        } else if (shimmerRecipes(item).length) {
          hint = `Shimmer: ${shimmerRecipes(item)[0].ings[0][0]}`;
        } else if (item.src && item.src.length) {
          hint = item.src[0];
        }
      }
    }
    quickHintCache.set(ingName, hint);
    return hint;
  }

  // Query operator parser & search engine (@station, @"multi word", #class, !boss, $npc, ~event)
  function parseQueryOperators(raw) {
    let s = (raw || "").trim();
    let bossOnly = false;
    let npcOnly = false;
    let eventOnly = false;
    if (s.startsWith("!")) {
      bossOnly = true;
      s = s.slice(1).trim();
    } else if (s.startsWith("$")) {
      npcOnly = true;
      s = s.slice(1).trim();
    } else if (s.startsWith("~")) {
      eventOnly = true;
      s = s.slice(1).trim();
    }
    const stations = [];
    const classes = [];
    const textTokens = [];
    const tokens = s.match(/@"[^"]+"|@'[^']+'|\S+/g) || [];
    for (const tok of tokens) {
      if (tok.startsWith("@") && tok.length > 1) {
        let val = tok.slice(1);
        if ((val.startsWith('"') && val.endsWith('"')) || (val.startsWith("'") && val.endsWith("'"))) {
          val = val.slice(1, -1);
        }
        val = val.replace(/_/g, " ").trim().toLowerCase();
        if (val) stations.push(val);
      } else if (tok.startsWith("#") && tok.length > 1) {
        classes.push(tok.slice(1).toLowerCase());
      } else {
        textTokens.push(tok.toLowerCase());
      }
    }
    return { bossOnly, npcOnly, eventOnly, stations, classes, text: textTokens.join(" ") };
  }

  function scoreMeta(meta, q) {
    if (!q) return 1;
    const nl = meta.nameLower;
    if (nl === q) return 1000;
    if (nl.startsWith(q)) return 600;
    const idx = nl.indexOf(q);
    if (idx !== -1) {
      const prev = nl[idx - 1];
      if (prev === " " || prev === "-" || prev === "'") return 420;
      return 260;
    }
    if (meta.extraLower.includes(q)) return 90;
    return 0;
  }

  function matchesSource(item, src) {
    if (src === "any") return true;
    if (src === "craft") return !!(item.rec && item.rec.some((r) => !r.sh));
    if (src === "shimmer") return !!(item.rec && item.rec.some((r) => r.sh));
    if (src === "drop") return !!(item.drops && item.drops.length);
    if (src === "loot") return !!(item.loot && item.loot.length);
    if (src === "buy") return !!item.buy;
    return true;
  }

  const ICONIC_SET = new Set(ICONIC_ITEMS);
  function defaultItemRank(item) {
    if (!item) return 0;
    const iconicIdx = ICONIC_ITEMS.indexOf(item.name);
    if (iconicIdx >= 0) return 100 - iconicIdx;
    const r = Number(item.r);
    // Keep Master (-13) / Expert (-12) relics, pets, and vanity below core combat/progression gear on default empty list
    if (r === -13 || r === -12) {
      if (item.cat === "weapons" || item.cat === "accessories" || item.cat === "armor") return 11.5;
      return 3.5;
    }
    return raritySortRank(r);
  }

  function matchesSubFilter(cat, obj, sub) {
    if (!sub || sub === "all") return true;
    if (cat === "enemies") return (obj.kind || "Enemy") === sub;
    if (cat === "buffs") return obj.kind === sub;
    if (cat === "bosses") {
      if (sub === "Event") return obj.tier === "Event";
      if (sub === "Pre-HM") return !obj.hm && obj.tier !== "Event";
      if (sub === "Hardmode") return !!obj.hm && obj.tier !== "Event";
    }
    if (cat === "npcs") {
      if (sub === "Town Pet") return obj.tier === "Town Pet" || obj.tier === "Town Slime";
      if (sub === "Pre-HM") return !obj.hm && obj.tier !== "Town Pet" && obj.tier !== "Town Slime";
      if (sub === "Hardmode") return !!obj.hm && obj.tier !== "Town Pet" && obj.tier !== "Town Slime";
    }
    if (cat === "events") return obj.tier === sub;
    if (cat === "biomes") {
      const t = (obj.tier || "").toLowerCase();
      if (sub === "Surface") return t.includes("surface") || t.includes("guide") || t.includes("space");
      if (sub === "Underground") return t.includes("underground") || t.includes("ug") || t.includes("mini-biome");
      if (sub === "Evil") return t.includes("evil") || t.includes("hardmode");
      if (sub === "Special") return t.includes("special") || t.includes("structure");
    }
    return true;
  }

  function queryItemsAndBosses(rawQuery, opts = {}) {
    const parsed = parseQueryOperators(rawQuery);
    const cat = opts.cat || "all";
    const src = opts.src || "any";
    const subFilter = opts.subFilter || "all";
    const prog = opts.prog || "all";
    const results = [];

    if (parsed.bossOnly || cat === "bosses") {
      for (const b of BOSSES) {
        if (prog === "pre" && b.hm) continue;
        if (prog === "hm" && !b.hm) continue;
        if (!parsed.bossOnly && !matchesSubFilter("bosses", b, subFilter)) continue;
        const s = scoreMeta(bossSearchMeta.get(b.name), parsed.text);
        if (s <= 0) continue;
        results.push({ kind: "boss", data: b, score: s });
      }
      return { parsed, results };
    }

    if (parsed.npcOnly || cat === "npcs") {
      for (const n of NPCS) {
        if (prog === "pre" && n.hm) continue;
        if (prog === "hm" && !n.hm) continue;
        if (!parsed.npcOnly && !matchesSubFilter("npcs", n, subFilter)) continue;
        const s = scoreMeta(npcSearchMeta.get(n.name), parsed.text);
        if (s <= 0) continue;
        results.push({ kind: "npc", data: n, score: s });
      }
      return { parsed, results };
    }

    if (parsed.eventOnly || cat === "events") {
      for (const ev of EVENTS) {
        if (prog === "pre" && ev.hm) continue;
        if (prog === "hm" && !ev.hm) continue;
        if (!parsed.eventOnly && !matchesSubFilter("events", ev, subFilter)) continue;
        const s = scoreMeta(eventSearchMeta.get(ev.name), parsed.text);
        if (s <= 0) continue;
        results.push({ kind: "event", data: ev, score: s });
      }
      return { parsed, results };
    }

    if (cat === "enemies") {
      for (const en of ENEMIES) {
        if (prog === "pre" && en.hm) continue;
        if (prog === "hm" && !en.hm) continue;
        if (!matchesSubFilter("enemies", en, subFilter)) continue;
        const s = scoreMeta(enemySearchMeta.get(en.name), parsed.text);
        if (s <= 0) continue;
        results.push({ kind: "enemy", data: en, score: s });
      }
      return { parsed, results };
    }

    if (cat === "guides") {
      const q = parsed.text;
      for (const r of REFERENCE_PAGES) {
        const hay = `${r.name} ${r.short} ${r.sub}`.toLowerCase();
        if (!q || hay.includes(q)) {
          results.push({ kind: "ref", data: r, score: q && r.name.toLowerCase().includes(q) ? 800 : 500 });
        }
      }
      return { parsed, results };
    }

    if (cat === "biomes") {
      for (const bm of BIOMES) {
        if (bm.isFishingHub) continue;
        if (prog === "pre" && bm.hm) continue;
        if (prog === "hm" && !bm.hm) continue;
        if (!matchesSubFilter("biomes", bm, subFilter)) continue;
        const s = scoreMeta(biomeSearchMeta.get(bm.name), parsed.text);
        if (s <= 0) continue;
        results.push({ kind: "biome", data: bm, score: s });
      }
      return { parsed, results };
    }

    if (cat === "buffs") {
      for (const b of BUFFS) {
        if (prog === "pre" && b.hm) continue;
        if (prog === "hm" && !b.hm) continue;
        if (!matchesSubFilter("buffs", b, subFilter)) continue;
        const s = scoreMeta(buffSearchMeta.get(b.name), parsed.text);
        if (s <= 0) continue;
        results.push({ kind: "buff", data: b, score: s });
      }
      return { parsed, results };
    }

    const hasOps = parsed.stations.length > 0 || parsed.classes.length > 0;
    if (cat === "all" && src === "any" && !hasOps && parsed.text) {
      for (const b of BOSSES) {
        if (prog === "pre" && b.hm) continue;
        if (prog === "hm" && !b.hm) continue;
        const s = scoreMeta(bossSearchMeta.get(b.name), parsed.text);
        if (s >= 260) results.push({ kind: "boss", data: b, score: s + 50 });
      }
      for (const n of NPCS) {
        if (prog === "pre" && n.hm) continue;
        if (prog === "hm" && !n.hm) continue;
        const s = scoreMeta(npcSearchMeta.get(n.name), parsed.text);
        if (s >= 260) results.push({ kind: "npc", data: n, score: s + 40 });
      }
      for (const ev of EVENTS) {
        if (prog === "pre" && ev.hm) continue;
        if (prog === "hm" && !ev.hm) continue;
        const s = scoreMeta(eventSearchMeta.get(ev.name), parsed.text);
        if (s >= 260) results.push({ kind: "event", data: ev, score: s + 35 });
      }
      for (const bf of BUFFS) {
        if (prog === "pre" && bf.hm) continue;
        if (prog === "hm" && !bf.hm) continue;
        const s = scoreMeta(buffSearchMeta.get(bf.name), parsed.text);
        if (s >= 320) results.push({ kind: "buff", data: bf, score: s + 20 });
      }
      for (const bm of BIOMES) {
        if (prog === "pre" && bm.hm) continue;
        if (prog === "hm" && !bm.hm) continue;
        const s = scoreMeta(biomeSearchMeta.get(bm.name), parsed.text);
        if (s >= 320) results.push({ kind: "biome", data: bm, score: s + 25 });
      }
      for (const en of ENEMIES) {
        if (prog === "pre" && en.hm) continue;
        if (prog === "hm" && !en.hm) continue;
        const s = scoreMeta(enemySearchMeta.get(en.name), parsed.text);
        if (s >= 360) results.push({ kind: "enemy", data: en, score: s + 15 });
      }
    }

    for (const item of ITEMS) {
      if (cat !== "all" && item.cat !== cat) continue;
      if (prog === "pre" && item.hm) continue;
      if (prog === "hm" && !item.hm) continue;
      if (src !== "any" && !matchesSource(item, src)) continue;

      const meta = searchMeta.get(item.id);
      if (parsed.stations.length) {
        if (!meta.stationsLower || !parsed.stations.every((st) => meta.stationsLower.includes(st))) continue;
      }
      if (parsed.classes.length) {
        if (!meta.clsLower || !parsed.classes.some((c) => meta.clsLower.includes(c))) continue;
      }
      const s = scoreMeta(meta, parsed.text);
      if (s <= 0) continue;
      results.push({ kind: "item", data: item, score: s });
    }
    return { parsed, results };
  }

  function getBestModifierForItem(item) {
    if (!item) return null;
    const name = item.name || "";
    const st = item.st || {};
    if (item.cat === "accessories") {
      return { best: "Warding / Menacing", alt: "Lucky · Violent · Quick", pool: "accessory" };
    }
    if (item.cat === "tools" && (st.pick || st.axe || st.hammer)) {
      if (/\b(drill|chainsaw|jackhammer|drax)\b/i.test(name)) {
        return { best: "Godly / Demonic", alt: "Ruthless", pool: "universal" };
      }
      return { best: "Light", alt: "Legendary", pool: "melee" };
    }
    if (item.cat !== "weapons") return null;
    if (name === "Coin Gun") return null;
    const cls = (st.cls || "").toLowerCase();
    const zeroKb = st.kb !== undefined && Number(st.kb) <= 0;
    if (cls === "summon") {
      if (/\b(whip|snapthorn|spinal tap|firecracker|durendal|dark harvest|morning star|kaleidoscope|soulscourge|vasculash|starcrash|vulgar display of flower|electric eel|possession)\b/i.test(name)) {
        return { best: "Legendary", alt: "Godly", pool: "melee" };
      }
      return { best: "Ruthless", alt: "Mythical", pool: "universal" };
    }
    if (cls === "ranged") {
      if (zeroKb) return { best: "Demonic / Rapid", alt: "Deadly", pool: "ranged" };
      return { best: "Unreal", alt: "Demonic", pool: "ranged" };
    }
    if (cls === "magic") {
      if (/\b(last prism|laser machinegun|charged blaster cannon)\b/i.test(name)) {
        return { best: "Demonic / Mystic", alt: "Masterful", pool: "magic" };
      }
      if (zeroKb) return { best: "Demonic / Mystic", alt: "Masterful", pool: "magic" };
      return { best: "Mythical", alt: "Demonic", pool: "magic" };
    }
    if (cls === "melee") {
      if (name === "Terrarian") {
        return { best: "Legendary", alt: "Godly", pool: "melee", note: "Only yo-yo eligible for Legendary" };
      }
      if (
        /\b(yoyo|yo-yo|boomerang|chakram|glaive|spear|lance|pike|trident|naginata|halberd|flail|mace|ball o' hurt|meatball|sunfury|dao of pow|drippler crippler|flower pow|flairon|amarok|hel-fire|kraken|eye of cthulhu|code 1|code 2|cascade|chik|format:c|gradient|hive-five|malaise|rally|red's throw|valkyrie|wooden yoyo|yelets|amazon|artery|daybreak|solar eruption|vampire knives|scourge of the corruptor|shadowflame knife|chain guillotines|terragrim|arkhalis|sky dragon's fury)\b/i.test(name)
      ) {
        return { best: "Godly", alt: "Demonic", pool: "universal" };
      }
      if (zeroKb) return { best: "Godly / Demonic", alt: "Ruthless", pool: "universal" };
      return { best: "Legendary", alt: "Godly", pool: "melee" };
    }
    return { best: "Godly / Demonic", alt: "Ruthless", pool: "universal" };
  }

  function searchModifiers(rawQuery) {
    const q = (rawQuery || "").trim().toLowerCase();
    if (!q || q.startsWith("!") || q.startsWith("$") || q.startsWith("~") || q.startsWith("@") || q.startsWith("#")) {
      return [];
    }
    const out = [];
    if (
      "reforge".includes(q) ||
      "reforging".includes(q) ||
      "modifiers".includes(q) ||
      "prefixes".includes(q) ||
      q.includes("reforg") ||
      q.includes("modif") ||
      q.includes("prefix")
    ) {
      out.push({
        kind: "ref",
        data: { id: "modifiers", name: "Modifiers & Reforging Table", pool: "all", q: "" },
        score: 960,
      });
    }
    const seenMod = new Set();
    for (const m of MODIFIERS) {
      const low = m.name.toLowerCase();
      if (low === q || (q.length >= 3 && low.startsWith(q))) {
        const key = `${m.name}|${m.pool}`;
        if (seenMod.has(key)) continue;
        seenMod.add(key);
        out.push({
          kind: "ref",
          data: {
            id: "modifiers",
            name: `${m.name} (${m.pool})`,
            mod: m,
            pool: m.pool,
            q: m.name,
          },
          score: low === q ? 940 : 620,
        });
      }
    }
    return out;
  }

  function searchMobility(rawQuery) {
    const q = (rawQuery || "").trim().toLowerCase();
    if (!q || q.startsWith("!") || q.startsWith("$") || q.startsWith("~") || q.startsWith("@") || q.startsWith("#")) {
      return [];
    }
    const hits = [];
    if ("wings".includes(q) || q.includes("wing") || q.includes("flight") || q.includes("hover")) {
      hits.push({
        kind: "ref",
        data: { id: "mobility", name: "Wings Comparison Table", tab: "wings", q: "" },
        score: q === "wings" ? 970 : 680,
      });
    }
    if ("hooks".includes(q) || q.includes("hook") || q.includes("grapple")) {
      hits.push({
        kind: "ref",
        data: { id: "mobility", name: "Grappling Hooks Comparison Table", tab: "hooks", q: "" },
        score: q === "hooks" ? 970 : 680,
      });
    }
    if ("mounts".includes(q) || q.includes("mount")) {
      hits.push({
        kind: "ref",
        data: { id: "mobility", name: "Mounts Comparison Table", tab: "mounts", q: "" },
        score: q === "mounts" ? 970 : 680,
      });
    }
    if (!hits.length && ("mobility".includes(q) || q.includes("mobility"))) {
      hits.push({
        kind: "ref",
        data: { id: "mobility", name: "Wings, Hooks & Mounts Comparison", tab: "wings", q: "" },
        score: 950,
      });
    }
    return hits;
  }

  function searchGuides(rawQuery) {
    const q = (rawQuery || "").trim().toLowerCase();
    if (!q || q.startsWith("!") || q.startsWith("$") || q.startsWith("~") || q.startsWith("@") || q.startsWith("#")) {
      return [];
    }
    const GUIDE_DEFS = [
      {
        id: "shimmer",
        name: "Shimmer Encyclopedia & Permanent Upgrades",
        sub: "306 Shimmer transmutations, 13 permanent upgrades, ore ladder & swap loops",
        icon: "✦",
        color: "var(--shimmer)",
        keywords: ["shimmer", "aether", "transmut", "decraft", "permanent", "vital crystal", "aegis fruit", "ambrosia", "galaxy pearl", "gummy worm", "arcane crystal", "terraformer", "rod of harmony", "coin luck"],
      },
      {
        id: "housing",
        name: "Housing, Happiness & Pylons",
        sub: "House dimensions, evil biome limits, 75%–150% happiness math & 8-Pylon layout",
        icon: "⌂",
        color: "var(--npc)",
        keywords: ["housing", "house", "pylon", "happiness", "crowding", "solitude", "town", "npc happiness", "valid house"],
      },
      {
        id: "alchemy",
        name: "Alchemy, Herbs & Potion Farming",
        sub: "All 7 herb bloom triggers, Regrowth harvesting, Alchemy Table & role loadouts",
        icon: "⚗",
        color: "var(--buff)",
        keywords: ["alchemy", "herb", "bloom", "planter", "potion guide", "potions", "farming", "regrowth", "daybloom", "moonglow", "blinkroot", "deathweed", "waterleaf", "fireblossom", "shiverthorn"],
      },
      {
        id: "fishing",
        name: "Fishing & Crates",
        sub: "Fishing Power formula, 26 crates (13 pairs), Angler milestones & 41 quest fish",
        icon: "🎣",
        color: "var(--biome)",
        keywords: ["fishing", "crate", "crates", "angler", "quest fish", "bait", "bobber", "fishing power"],
      },
      {
        id: "mechanics",
        name: "Core Formulas & Difficulty Modes",
        sub: "Classic / Expert / Master / Journey, Defense & DR order, Luck, Armor Pen & caps",
        icon: "∑",
        color: "var(--accent)",
        keywords: ["formula", "formulas", "mechanic", "mechanics", "difficulty", "classic", "expert", "master", "journey", "luck", "damage reduction", "defense", "armor penetration", "mining speed", "spawn rate", "fall damage", "aggro"],
      },
    ];
    const hits = [];
    for (const g of GUIDE_DEFS) {
      let best = 0;
      const lowName = g.name.toLowerCase();
      if (lowName === q) best = 980;
      else if (g.keywords.some((k) => k === q)) best = 965;
      else if (g.keywords.some((k) => k.startsWith(q) || (q.length >= 4 && k.includes(q)) || (q.length >= 4 && q.includes(k)))) best = 760;
      else if (lowName.includes(q)) best = 690;
      if (best > 0) {
        hits.push({ kind: "ref", data: { id: g.id, name: g.name, sub: g.sub, icon: g.icon, color: g.color }, score: best });
      }
    }
    return hits;
  }

  window.TerrariaDex = {
    // Constants & datasets
    CATEGORIES,
    SOURCES,
    SECTION_SUBFILTERS,
    REFERENCE_PAGES,
    ICONIC_ITEMS,
    KEY_BOSSES,
    BANDS,
    PG_COLS,
    ITEMS,
    BOSSES,
    NPCS,
    EVENTS,
    BEST_MODIFIERS,
    MODIFIERS,
    BUFFS,
    FISHING_GUIDE,
    BIOMES,
    ENEMIES,
    MOBILITY,
    ARMOR_SETS,
    ANY_GROUPS,
    GUIDES,
    // Indexes
    byName,
    byNameLower,
    byId,
    usedIn,
    stationRecipes,
    searchMeta,
    bossByName,
    bossByAlias,
    bagToBoss,
    summonToBosses,
    bossDropsMap,
    bossSearchMeta,
    npcByName,
    npcByLower,
    npcShopMap,
    npcDropsMap,
    npcSearchMeta,
    eventByName,
    eventByLower,
    summonToEvents,
    bossToEvent,
    eventDropsMap,
    eventSearchMeta,
    findEventForEnv,
    buffByName,
    buffByLower,
    buffSourcesMap,
    buffSearchMeta,
    biomeByName,
    biomeByLower,
    biomeByNpcLabel,
    biomeHappyNpcsMap,
    biomeDropsMap,
    biomeSearchMeta,
    questFishList,
    findBiomeForEnv,
    enemyByName,
    enemyByLower,
    enemyDropsMap,
    enemySearchMeta,
    resolveEnemyByName,
    mobilityByItem,
    // State & DOM
    state,
    el,
    // Helpers
    isMobileViewport,
    canHover,
    loadJson,
    saveJson,
    resolveItemByName,
    resolveStationItems,
    extractStationConditions,
    raritySortRank,
    defaultItemRank,
    standardRecipes,
    shimmerRecipes,
    pickPrimaryRecipe,
    orderedRecipes,
    buildCraftingTree,
    collectBaseMaterials,
    getQuickHint,
    parseQueryOperators,
    scoreMeta,
    matchesSource,
    queryItemsAndBosses,
    getBestModifierForItem,
    searchModifiers,
    searchMobility,
    searchGuides,
  };
})();
