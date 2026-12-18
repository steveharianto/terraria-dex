/* TerrariaDex — High-Impact Player Guides
 * Renders Shimmer Encyclopedia, Housing & Pylons, Alchemy & Herbs,
 * and Core Formulas & Difficulty Modes reference views.
 */
(() => {
  "use strict";

  const TD = window.TerrariaDex;
  if (!TD) return;

  const {
    ITEMS,
    GUIDES = {},
    REFERENCE_PAGES = [],
    byName,
    el,
    esc,
    highlightNumbersHtml,
    spriteHtml,
    rarityClass,
    resolveItemByName,
  } = TD;

  const GUIDE_META = {
    shimmer: {
      id: "shimmer",
      title: "Shimmer Encyclopedia & Permanent Upgrades",
      short: "Shimmer & Upgrades",
      icon: "✦",
      color: "var(--shimmer)",
      heroItem: "Bottomless Shimmer Bucket",
      wikiUrl: "https://terraria.wiki.gg/wiki/Shimmer",
      sub: "306 transmutations, 13 permanent upgrades, ore ladder, swap loops & decrafting",
    },
    housing: {
      id: "housing",
      title: "Housing, Happiness & Pylons",
      short: "Housing & Pylons",
      icon: "⌂",
      color: "var(--npc)",
      heroItem: "Forest Pylon",
      wikiUrl: "https://terraria.wiki.gg/wiki/Housing",
      sub: "House rules, 75%–150% happiness formula, crowding radii & optimal 8-Pylon setup",
    },
    alchemy: {
      id: "alchemy",
      title: "Alchemy, Herbs & Potion Farming",
      short: "Alchemy & Herbs",
      icon: "⚗",
      color: "var(--buff)",
      heroItem: "Alchemy Table",
      wikiUrl: "https://terraria.wiki.gg/wiki/Potions",
      sub: "7 herb bloom triggers, Regrowth harvesting, Alchemy Table & potion loadouts",
    },
    fishing: {
      id: "fishing",
      title: "Fishing & Crates",
      short: "Fishing & Crates",
      icon: "🎣",
      color: "var(--biome)",
      heroItem: "Golden Fishing Rod",
      wikiUrl: "https://terraria.wiki.gg/wiki/Fishing",
      sub: "Fishing Power formula, 26 crates (13 pairs), Angler milestones & 41 quest fish",
    },
    mechanics: {
      id: "mechanics",
      title: "Core Formulas & Difficulty Modes",
      short: "Formulas & Difficulty",
      icon: "∑",
      color: "var(--accent)",
      heroItem: "Celestial Shell",
      wikiUrl: "https://terraria.wiki.gg/wiki/Difficulty",
      sub: "Classic / Expert / Master / Journey, Defense & DR order, Luck, Armor Pen & caps",
    },
  };

  function renderRefSwitcherHtml(activeId) {
    const pages = REFERENCE_PAGES.length ? REFERENCE_PAGES : [];
    if (!pages.length) return "";
    return `
      <nav class="ref-switcher" aria-label="Reference & Systems pages">
        ${pages
          .map(
            (p) =>
              `<button type="button" class="ref-switch-pill${p.id === activeId ? " active" : ""}" data-ref-switch="${esc(p.id)}" style="--ref-clr:${p.color};"><span aria-hidden="true">${esc(p.icon)}</span><span>${esc(p.short)}</span></button>`
          )
          .join("")}
      </nav>
    `;
  }

  function itemChipHtml(name, opts = {}) {
    const it = resolveItemByName(name) || byName.get(name);
    if (!it) return `<span class="ov-inline-chip">${esc(name)}</span>`;
    const sub = opts.qty && opts.qty > 1 ? ` ×${opts.qty}` : "";
    return `<button type="button" class="ov-inline-chip" data-open="${esc(it.name)}"><span class="sprite-box" style="width:18px;height:18px;">${spriteHtml(it)}</span><span class="${rarityClass(it.r)}">${esc(it.name)}${sub}</span></button>`;
  }

  function renderHero(meta, badgesHtml, statsHtml) {
    const heroIt = byName.get(meta.heroItem);
    const sprite = heroIt ? spriteHtml(heroIt, meta.title, true) : `<span style="font-size:26px;color:${meta.color};">${meta.icon}</span>`;
    return `
      <div class="hero">
        <div class="hero-sprite">${sprite}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:${meta.color};">${esc(meta.title)}</h1>
            ${badgesHtml || ""}
          </div>
          ${statsHtml ? `<div class="hero-stats">${statsHtml}</div>` : ""}
        </div>
      </div>
    `;
  }

  function renderShimmerGuide(opts = {}) {
    const g = GUIDES.shimmer || {};
    const upgrades = g.permanentUpgrades || [];
    const ladder = g.oreLadder || [];
    const loops = g.swapLoops || [];
    const rules = g.rules || [];

    const shimmerEntries = [];
    for (const it of ITEMS) {
      for (const r of it.rec || []) {
        if (!r.sh) continue;
        shimmerEntries.push({
          output: it,
          amt: r.amt || 1,
          ings: r.ings || [],
        });
      }
    }
    shimmerEntries.sort((a, b) => a.output.name.localeCompare(b.output.name));

    const heroHtml = renderHero(
      GUIDE_META.shimmer,
      '<span class="tag-badge" style="color:var(--shimmer);border-color:rgba(192,132,252,0.45);">Aether Liquid</span>',
      `
        <div class="hero-stat"><span class="hero-stat-lbl">Transmutations</span><span class="hero-stat-val" style="color:var(--shimmer);">${shimmerEntries.length}</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Permanent Upgrades</span><span class="hero-stat-val">${upgrades.length}</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Debuff</span><button type="button" class="ov-inline-chip" data-buff="Shimmering" style="margin:0;"><span style="color:var(--shimmer);">Shimmering →</span></button></div>
        <button type="button" class="ov-inline-chip" data-biome="Aether (Shimmer)" style="align-self:center;"><span style="color:var(--biome);">Aether Biome →</span></button>
      `
    );

    const jumpBarHtml = `
      <div class="guide-jump-bar">
        <span class="spot-hint-lbl" style="padding-left:0;">Jump to</span>
        <button type="button" class="op-chip" data-jump-sec="shimmerUpgradesSec">Permanent Upgrades (${upgrades.length})</button>
        <button type="button" class="op-chip" data-jump-sec="shimmerLadderSec">Ore Ladder</button>
        <button type="button" class="op-chip" data-jump-sec="shimmerLoopsSec">Swap Loops</button>
        <button type="button" class="op-chip" data-jump-sec="shimmerRulesSec">Decrafting &amp; Physics</button>
        <button type="button" class="op-chip" data-jump-sec="shimmerTransmutationsSec" data-focus-id="shimmerFilterInput" style="color:var(--shimmer);border-color:rgba(192,132,252,0.45);">All ${shimmerEntries.length} Transmutations ↓</button>
      </div>
    `;

    const upgradesHtml = `
      <div class="section" id="shimmerUpgradesSec">
        <div class="section-head"><span class="section-title">Permanent Character &amp; World Upgrades (${upgrades.length})</span></div>
        <div class="card">
          <div class="table-wrap">
            <table class="data-table guide-table">
              <thead><tr><th>Upgrade Item</th><th>How to Obtain</th><th>Permanent Bonus</th><th>Limit</th></tr></thead>
              <tbody>
                ${upgrades
                  .map(
                    (u) => `<tr>
                      <td>${itemChipHtml(u.item)}</td>
                      <td style="color:var(--muted);">${esc(u.source)}</td>
                      <td>${highlightNumbersHtml(u.bonus)}</td>
                      <td><span class="tag-badge">${esc(u.limit)}</span></td>
                    </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    `;

    const ladderHtml = `
      <div class="section" id="shimmerLadderSec">
        <div class="section-head"><span class="section-title">Ore Downgrade Ladder (Top → Bottom Only)</span></div>
        <div class="card">
          <p class="overview-lead" style="margin-bottom:10px;">
            Tossing any mined ore into Shimmer converts it down one tier. Ores can only downgrade (never upgrade), Demonite/Crimtane do not convert, and smelted Bars do not swap.
          </p>
          <div class="guide-ladder">
            ${ladder
              .map((ore, idx) => `${itemChipHtml(ore)}${idx < ladder.length - 1 ? '<span class="guide-arrow">→</span>' : ""}`)
              .join("")}
          </div>
        </div>
      </div>
    `;

    const loopsHtml = `
      <div class="section" id="shimmerLoopsSec">
        <div class="section-head"><span class="section-title">Accessory Swap Loops &amp; Key Shimmer Upgrades</span></div>
        <div class="guide-loop-grid">
          ${loops
            .map(
              (lp) => `
              <div class="card" style="margin:0;">
                <div class="cond-lbl" style="margin-bottom:8px;color:var(--shimmer);">${esc(lp.title)}</div>
                <div style="display:flex;flex-direction:column;gap:6px;margin-bottom:8px;">
                  ${lp.items
                    .map(
                      (row) => `<div style="display:flex;flex-wrap:wrap;align-items:center;gap:6px;">
                        ${row.map((n, idx) => `${itemChipHtml(n)}${idx < row.length - 1 ? '<span class="guide-arrow">⇄</span>' : ""}`).join("")}
                      </div>`
                    )
                    .join("")}
                </div>
                <div style="font-size:12px;color:var(--muted);line-height:1.4;">${esc(lp.note)}</div>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `;

    const rulesHtml = `
      <div class="section" id="shimmerRulesSec">
        <div class="section-head"><span class="section-title">Decrafting Rules, Coin Luck &amp; Liquid Physics</span></div>
        <div class="guide-formula-grid">
          ${rules
            .map(
              (r) => `
              <div class="guide-formula-card">
                <div class="guide-formula-title">${esc(r.title)}</div>
                <div class="guide-formula-body">${highlightNumbersHtml(r.body)}</div>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `;

    let filterText = opts.q || "";
    const renderRows = (q) => {
      const f = q.trim().toLowerCase();
      const shown = f
        ? shimmerEntries.filter(
            (e) =>
              e.output.name.toLowerCase().includes(f) ||
              e.ings.some(([n]) => n.toLowerCase().includes(f))
          )
        : shimmerEntries;
      if (!shown.length) return '<tr><td colspan="2" class="empty-note">No matching Shimmer transmutations.</td></tr>';
      return shown
        .map(
          (e) => `<tr>
            <td>${e.ings.map(([n, qty]) => itemChipHtml(n, { qty })).join(" + ")}</td>
            <td><span class="guide-arrow" style="margin-right:6px;">→</span>${itemChipHtml(e.output.name, { qty: e.amt })}</td>
          </tr>`
        )
        .join("");
    };

    const allTableHtml = `
      <div class="section" id="shimmerTransmutationsSec">
        <div class="section-head">
          <span class="section-title">All Shimmer Transmutations (${shimmerEntries.length})</span>
          <div class="used-controls">
            <input type="search" id="shimmerFilterInput" class="used-filter" placeholder="Filter input or output item..." value="${esc(filterText)}">
          </div>
        </div>
        <div class="card">
          <div class="table-wrap">
            <table class="data-table guide-table">
              <thead><tr><th>Throw Into Shimmer</th><th>Transmutes To</th></tr></thead>
              <tbody id="shimmerTableBody">${renderRows(filterText)}</tbody>
            </table>
          </div>
        </div>
      </div>
    `;

    el.detailBody.innerHTML = renderRefSwitcherHtml("shimmer") + heroHtml + jumpBarHtml + upgradesHtml + ladderHtml + loopsHtml + rulesHtml + allTableHtml;
    el.detailBody.scrollTop = 0;

    const inp = document.getElementById("shimmerFilterInput");
    if (inp) {
      inp.addEventListener("input", (e) => {
        const tbody = document.getElementById("shimmerTableBody");
        if (tbody) tbody.innerHTML = renderRows(e.target.value);
      });
    }
  }

  function renderHousingGuide() {
    const g = GUIDES.housing || {};
    const houseRules = g.houseRules || [];
    const happy = g.happinessFactors || [];
    const pylonRules = g.pylonRules || [];
    const optimal = g.optimalPylons || [];

    const heroHtml = renderHero(
      GUIDE_META.housing,
      '<span class="tag-badge npc">Town &amp; Pylons</span>',
      `
        <div class="hero-stat"><span class="hero-stat-lbl">House Size</span><span class="hero-stat-val">60 – 749 tiles</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Price Range</span><span class="hero-stat-val def">75% – 150%</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Buy Pylon At</span><span class="hero-stat-val">≤ 90% Price</span></div>
      `
    );

    const rulesHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Valid House Requirements &amp; Evil Biome Limits</span></div>
        <div class="guide-formula-grid">
          ${houseRules
            .map(
              (r) => `
              <div class="guide-formula-card">
                <div class="guide-formula-title">${esc(r.label)}</div>
                <div class="guide-formula-body">${highlightNumbersHtml(r.val)}</div>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `;

    const happyHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Happiness Formula &amp; Crowding Rules</span></div>
        <div class="card">
          <div class="table-wrap">
            <table class="data-table guide-table">
              <thead><tr><th>Factor</th><th>Modifier</th><th>Exact Rule</th></tr></thead>
              <tbody>
                ${happy
                  .map(
                    (h) => `<tr>
                      <td><strong>${esc(h.factor)}</strong></td>
                      <td><span class="stat-chip">${esc(h.impact)}</span></td>
                      <td style="color:var(--muted);">${highlightNumbersHtml(h.detail)}</td>
                    </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    `;

    const pylonSetupHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Pylon Network Rules &amp; Optimal 8-Biome Town Setup</span></div>
        <div class="card" style="margin-bottom:10px;">
          <ul class="spawn-list">${pylonRules.map((r) => `<li>${highlightNumbersHtml(r)}</li>`).join("")}</ul>
        </div>
        <div class="card">
          <div class="table-wrap">
            <table class="data-table guide-table">
              <thead><tr><th>Biome</th><th>Pylon</th><th>Recommended Neighbors</th><th>Why It Works</th></tr></thead>
              <tbody>
                ${optimal
                  .map(
                    (row) => `<tr>
                      <td><button type="button" class="ov-inline-chip" data-biome="${esc(row.biome)}" style="color:var(--biome);">${esc(row.biome)}</button></td>
                      <td>${itemChipHtml(row.pylon)}</td>
                      <td><div style="display:flex;flex-wrap:wrap;gap:4px;">${row.npcs.map((n) => `<button type="button" class="ov-inline-chip" data-npc="${esc(n)}" style="color:var(--npc);">${esc(n)}</button>`).join("")}</div></td>
                      <td style="color:var(--muted);">${esc(row.reason)}</td>
                    </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    `;

    el.detailBody.innerHTML = renderRefSwitcherHtml("housing") + heroHtml + rulesHtml + happyHtml + pylonSetupHtml;
    el.detailBody.scrollTop = 0;
  }

  function renderAlchemyGuide(opts = {}) {
    const g = GUIDES.alchemy || {};
    const herbs = g.herbs || [];
    const farming = g.farmingRules || [];
    const roleGroups = g.potionRoles || [];
    let activeTab = opts.tab || "all";

    const heroHtml = renderHero(
      GUIDE_META.alchemy,
      '<span class="tag-badge buff">33% Ingredient Save</span>',
      `
        <div class="hero-stat"><span class="hero-stat-lbl">Herbs</span><span class="hero-stat-val buff">${herbs.length}</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Potion Categories</span><span class="hero-stat-val">${roleGroups.length}</span></div>
        <button type="button" class="ov-inline-chip" data-open="Alchemy Table" style="align-self:center;">Alchemy Table →</button>
        <button type="button" class="ov-inline-chip" data-open="Staff of Regrowth" style="align-self:center;">Staff of Regrowth →</button>
      `
    );

    const herbsHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">All 7 Herbs — Bloom Conditions &amp; Planter Boxes</span></div>
        <div class="card">
          <div class="table-wrap">
            <table class="data-table guide-table" id="alchemyHerbsTable">
              <thead><tr><th>Herb</th><th>Natural Soil</th><th>Exact Bloom Trigger</th><th>Seed / Planter Box</th><th class="herb-potions-col">Key Potions</th></tr></thead>
              <tbody>
                ${herbs
                  .map(
                    (h) => `<tr>
                      <td>${itemChipHtml(h.herb)}</td>
                      <td style="color:var(--muted);">${esc(h.soil)}</td>
                      <td><strong>${highlightNumbersHtml(h.bloom)}</strong></td>
                      <td><div style="display:flex;flex-wrap:wrap;gap:4px;">${itemChipHtml(h.seed)}${itemChipHtml(h.planter)}</div></td>
                      <td class="herb-potions-col"><div style="display:flex;flex-wrap:wrap;gap:4px;">${h.keyPotions.map((p) => itemChipHtml(p)).join("")}</div></td>
                    </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    `;

    const farmHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Herb Farming &amp; Alchemy Table Rules</span></div>
        <div class="guide-formula-grid">
          ${farming
            .map(
              (f) => `
              <div class="guide-formula-card">
                <div class="guide-formula-title" style="display:flex;flex-wrap:wrap;gap:6px;align-items:center;">
                  ${itemChipHtml(f.item)}${f.alt ? itemChipHtml(f.alt) : ""}
                </div>
                <div class="guide-formula-body">${highlightNumbersHtml(f.body)}</div>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `;

    const tabs = [
      ["all", "All Roles"],
      ["boss", "Boss Combat"],
      ["explore", "Mining & Explore"],
      ["fishing", "Fishing"],
      ["build", "Building & Farm"],
    ];

    const renderPotions = (tab) => {
      const shown = tab === "all" ? roleGroups : roleGroups.filter((rg) => rg.tab === tab);
      return shown
        .map(
          (rg) => `
          <div class="card" style="margin-bottom:10px;">
            <div class="cond-lbl" style="margin-bottom:8px;color:var(--buff);">${esc(rg.role)} (${rg.potions.length})</div>
            <div class="used-grid">
              ${rg.potions
                .map((p) => {
                  const it = resolveItemByName(p.item) || byName.get(p.item);
                  return `
                    <button type="button" class="used-card" data-open="${esc(it ? it.name : p.item)}">
                      <span class="sprite-box">${spriteHtml(it, p.item)}</span>
                      <span class="row-main">
                        <div class="row-title ${it ? rarityClass(it.r) : ""}">${esc(p.item)}</div>
                        <div class="used-meta">${esc(p.note)}</div>
                      </span>
                    </button>
                  `;
                })
                .join("")}
            </div>
          </div>
        `
        )
        .join("");
    };

    const potionsSectionHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Potion-by-Role Loadout Cheat Sheet</span></div>
        <div class="subtabs" id="alchemyRoleTabs" style="margin-bottom:10px;">
          ${tabs
            .map(
              ([id, lbl]) =>
                `<button type="button" class="subtab${activeTab === id ? " active" : ""}" data-alchemy-tab="${id}">${esc(lbl)}</button>`
            )
            .join("")}
        </div>
        <div id="alchemyPotionsBody">${renderPotions(activeTab)}</div>
      </div>
    `;

    el.detailBody.innerHTML = renderRefSwitcherHtml("alchemy") + heroHtml + herbsHtml + farmHtml + potionsSectionHtml;
    el.detailBody.scrollTop = 0;

    const tabsEl = document.getElementById("alchemyRoleTabs");
    if (tabsEl) {
      tabsEl.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-alchemy-tab]");
        if (!btn) return;
        activeTab = btn.dataset.alchemyTab;
        for (const b of tabsEl.querySelectorAll(".subtab")) {
          b.classList.toggle("active", b.dataset.alchemyTab === activeTab);
        }
        const body = document.getElementById("alchemyPotionsBody");
        if (body) body.innerHTML = renderPotions(activeTab);
      });
    }
  }

  function renderMechanicsGuide() {
    const g = GUIDES.mechanics || {};
    const diffs = g.difficulties || [];
    const drOrder = g.drOrder || [];
    const luckSources = g.luckSources || [];
    const formulas = g.formulas || [];

    const heroHtml = renderHero(
      GUIDE_META.mechanics,
      '<span class="tag-badge">1.4.4.9 Mechanics</span>',
      `
        <div class="hero-stat"><span class="hero-stat-lbl">Mining Speed Cap</span><span class="hero-stat-val tool">+70%</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Base Crit</span><span class="hero-stat-val crit">4%</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Safe Fall</span><span class="hero-stat-val">25 tiles</span></div>
        <div class="hero-stat"><span class="hero-stat-lbl">Spawn Box</span><span class="hero-stat-val">168 × 94 tiles</span></div>
      `
    );

    const diffHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Difficulty Modes: Classic vs. Expert vs. Master (plus Journey)</span></div>
        <div class="card">
          <div class="table-wrap">
            <table class="data-table guide-table">
              <thead><tr><th>Mechanic</th><th>Classic (1×)</th><th>Expert (2×)</th><th>Master (3×)</th></tr></thead>
              <tbody>
                ${diffs
                  .map(
                    (d) => `<tr>
                      <td><strong>${esc(d.stat)}</strong></td>
                      <td>${esc(d.classic)}</td>
                      <td style="color:var(--accent);">${esc(d.expert)}</td>
                      <td style="color:var(--boss);">${esc(d.master)}</td>
                    </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
          <div class="best-setup-box">
            <strong>Journey Mode:</strong> Start with Iron gear + Finch Staff + Fledgling Wings + Magic Mirror, adjust difficulty slider live (0.5× Journey / 1× Classic / 2× Expert / 3× Master), toggle Godmode, 0×–10× Enemy Spawns, Time/Weather/Wind, and disable Evil/Hallow spread after researching items to duplicate infinitely.
          </div>
        </div>
      </div>
    `;

    const drHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Defense &amp; Damage Reduction (DR) Order of Operations</span></div>
        <div class="card">
          <div style="display:flex;flex-direction:column;gap:8px;">
            ${drOrder
              .map(
                (s) => `<div class="guide-formula-card" style="padding:9px 12px;">
                  <div class="guide-formula-title" style="color:var(--accent);">${esc(s.step)}</div>
                  <div class="guide-formula-body">${highlightNumbersHtml(s.detail)}</div>
                </div>`
              )
              .join("")}
          </div>
        </div>
      </div>
    `;

    const luckHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Luck Formula &amp; All Luck Sources</span></div>
        <div class="card">
          <p class="overview-lead" style="margin-bottom:10px;">
            Positive Luck improves rare enemy/chest drop odds, increases Gold/Critter spawns, Fishing catch rarity, and rolls player damage slightly higher twice (picking the better result). Check current luck via the Wizard's dialogue.
          </p>
          <div class="table-wrap">
            <table class="data-table guide-table">
              <thead><tr><th>Luck Source</th><th>Bonus</th><th>How It Works</th></tr></thead>
              <tbody>
                ${luckSources
                  .map(
                    (l) => `<tr>
                      <td><strong>${esc(l.source)}</strong></td>
                      <td><span class="mod-delta mod-pos">${esc(l.val)}</span></td>
                      <td style="color:var(--muted);">${highlightNumbersHtml(l.note)}</td>
                    </tr>`
                  )
                  .join("")}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    `;

    const formulasHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Core Combat, Mining, Regen &amp; Spawn Formulas</span></div>
        <div class="guide-formula-grid">
          ${formulas
            .map(
              (f) => `
              <div class="guide-formula-card">
                <div class="guide-formula-title">${esc(f.title)}</div>
                <div class="guide-formula-body">${highlightNumbersHtml(f.body)}</div>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `;

    el.detailBody.innerHTML = renderRefSwitcherHtml("mechanics") + heroHtml + diffHtml + drHtml + luckHtml + formulasHtml;
    el.detailBody.scrollTop = 0;
  }

  function renderPlayerGuide(guideId, opts = {}) {
    if (guideId === "shimmer") renderShimmerGuide(opts);
    else if (guideId === "housing") renderHousingGuide(opts);
    else if (guideId === "alchemy") renderAlchemyGuide(opts);
    else if (guideId === "mechanics") renderMechanicsGuide(opts);
  }

  TD.GUIDE_META = GUIDE_META;
  TD.renderRefSwitcherHtml = renderRefSwitcherHtml;
  TD.renderPlayerGuide = renderPlayerGuide;
})();
