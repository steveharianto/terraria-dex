/* TerrariaDex — Wiki Explorer List, Landing Page, Item & Boss Detail Views */
(() => {
  "use strict";

  const TD = window.TerrariaDex;
  if (!TD) return;

  const {
    CATEGORIES,
    SOURCES,
    SECTION_SUBFILTERS,
    ICONIC_ITEMS,
    KEY_BOSSES,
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
    byName,
    usedIn,
    stationRecipes,
    bossByName,
    bossByAlias,
    summonToBosses,
    bossDropsMap,
    npcByName,
    npcByLower,
    npcShopMap,
    npcDropsMap,
    eventByName,
    eventByLower,
    summonToEvents,
    bossToEvent,
    eventDropsMap,
    findEventForEnv,
    buffByName,
    buffByLower,
    buffSourcesMap,
    biomeByName,
    biomeByLower,
    biomeByNpcLabel,
    biomeHappyNpcsMap,
    biomeDropsMap,
    questFishList,
    findBiomeForEnv,
    enemyByName,
    enemyByLower,
    enemyDropsMap,
    resolveEnemyByName,
    mobilityByItem,
    state,
    el,
    resolveItemByName,
    resolveStationItems,
    extractStationConditions,
    raritySortRank,
    defaultItemRank,
    standardRecipes,
    shimmerRecipes,
    pickPrimaryRecipe,
    buildCraftingTree,
    collectBaseMaterials,
    getQuickHint,
    queryItemsAndBosses,
    getBestModifierForItem,
    esc,
    highlightNumbersHtml,
    spriteUrl,
    spriteHtml,
    rarityClass,
    useTimeLabel,
    kbLabel,
    primaryStatChip,
    sourceDotsHtml,
    formatCoinsHtml,
    renderStationPillHtml,
    renderIngredientRow,
    saveWatchlist,
    renderWatchlist,
    openGroupModal,
    openDemoModal,
  } = TD;

  let activeEmbedGraph = null;
  function destroyEmbedGraph() {
    if (activeEmbedGraph) {
      activeEmbedGraph.destroy();
      activeEmbedGraph = null;
    }
  }

  function syncDesktopFocus() {
    if (!el.wikiView) return;
    const isFocus = !state.desktopBrowseOpen;
    el.wikiView.classList.toggle("desktop-focus", isFocus);
    if (el.desktopBrowseBtn) {
      el.desktopBrowseBtn.textContent = isFocus ? "☰ Browse" : "✕ Hide Browse";
      el.desktopBrowseBtn.classList.toggle("active", !isFocus);
      el.desktopBrowseBtn.setAttribute("aria-expanded", String(!isFocus));
    }
  }

  function toggleDesktopBrowse() {
    state.desktopBrowseOpen = !state.desktopBrowseOpen;
    state.desktopBrowsePinned = state.desktopBrowseOpen;
    syncDesktopFocus();
  }

  function updateMobileFilterBadge() {
    if (!el.mobileFilterToggle) return;
    let activeCount = 0;
    if (SECTION_SUBFILTERS[state.cat]) {
      if (state.subFilter !== "all") activeCount++;
    } else if (state.src !== "any") {
      activeCount++;
    }
    if (state.prog !== "all") activeCount++;
    if (state.sort !== "relevance") activeCount++;
    el.mobileFilterToggle.textContent = activeCount ? `Filters (${activeCount})` : "Filters";
    el.mobileFilterToggle.classList.toggle("active", activeCount > 0 || el.filterBar.classList.contains("mobile-filters-open"));
  }

  function renderMobileQuickStrip() {
    if (!el.mobileQuickStrip) return;
    const guidesHtml = [
      `<button type="button" class="mq-chip" style="color:var(--gold);border-color:rgba(250,204,21,0.5);" data-mq-home="1">⌂ Home</button>`,
      `<button type="button" class="mq-chip" style="color:var(--gold);" data-ref-modifiers="all">⚒ Reforge</button>`,
      `<button type="button" class="mq-chip" style="color:var(--accent);" data-ref-mobility="wings">✦ Wings</button>`,
      `<button type="button" class="mq-chip" style="color:var(--biome);" data-biome="Fishing & Crates">🎣 Fishing</button>`,
    ].join("");
    const itemsHtml = ICONIC_ITEMS.slice(0, 4)
      .map((name) => {
        const it = byName.get(name);
        if (!it) return "";
        return `<button type="button" class="mq-chip" data-open="${esc(it.name)}"><span class="rarity-dot ${rarityClass(it.r)}">${esc(it.name)}</span></button>`;
      })
      .join("");
    const bossesHtml = KEY_BOSSES.slice(0, 3)
      .map((name) => {
        const b = bossByName.get(name);
        if (!b) return "";
        return `<button type="button" class="mq-chip boss" data-boss="${esc(b.name)}">${esc(b.name)}</button>`;
      })
      .join("");
    el.mobileQuickStrip.innerHTML = `${guidesHtml}${itemsHtml}${bossesHtml}`;
  }

  function renderSecondaryFilters() {
    const subs = SECTION_SUBFILTERS[state.cat];
    if (subs) {
      el.srcFilters.innerHTML = subs
        .map(
          ([key, label]) =>
            `<button type="button" class="seg-btn ${key === state.subFilter ? "active" : ""}" data-subfilter="${esc(key)}">${esc(label)}</button>`
        )
        .join("");
      const hideProg = state.cat === "bosses" || state.cat === "npcs" || state.cat === "events";
      el.progFilters.classList.toggle("hidden", hideProg);
    } else {
      el.srcFilters.innerHTML = SOURCES.map(
        ([key, label]) => `<button type="button" class="seg-btn ${key === state.src ? "active" : ""}" data-src="${key}">${label}</button>`
      ).join("");
      el.progFilters.classList.remove("hidden");
    }
  }

  function enterMobileListMode() {
    el.workspace.classList.remove("mobile-home", "mobile-detail");
    el.wikiView.classList.remove("mobile-home-active", "mobile-detail-active");
    if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
  }

  // Filtering & chunked list rendering
  function applyFilters() {
    const qRaw = state.query;
    const hasFilters =
      qRaw.trim() ||
      state.cat !== "all" ||
      state.src !== "any" ||
      state.subFilter !== "all" ||
      state.prog !== "all";
    el.resetFiltersBtn.classList.toggle("hidden", !hasFilters);
    el.clearSearchBtn.classList.toggle("hidden", !qRaw);
    if (el.mobileQuickStrip) {
      el.mobileQuickStrip.classList.toggle("hidden", Boolean(hasFilters));
    }
    updateMobileFilterBadge();

    const { parsed, results } = queryItemsAndBosses(qRaw, {
      cat: state.cat,
      src: state.src,
      subFilter: state.subFilter,
      prog: state.prog,
    });

    if (
      parsed.bossOnly ||
      state.cat === "bosses" ||
      parsed.npcOnly ||
      state.cat === "npcs" ||
      parsed.eventOnly ||
      state.cat === "events" ||
      state.cat === "enemies" ||
      state.cat === "biomes" ||
      state.cat === "buffs"
    ) {
      results.sort((a, b) => {
        if (state.sort === "name") return a.data.name.localeCompare(b.data.name);
        if (parsed.text && b.score !== a.score) return b.score - a.score;
        return a.data.order - b.data.order;
      });
    } else {
      const sortMode = state.sort;
      const isDefaultEmpty = sortMode === "relevance" && !parsed.text;
      results.sort((a, b) => {
        if (sortMode === "damage") {
          const da = a.kind === "item" && a.data.st?.dmg ? a.data.st.dmg : -1;
          const db = b.kind === "item" && b.data.st?.dmg ? b.data.st.dmg : -1;
          if (db !== da) return db - da;
        } else if (sortMode === "defense") {
          const da = a.kind === "item" && a.data.st?.def !== undefined ? a.data.st.def : -1;
          const db = b.kind === "item" && b.data.st?.def !== undefined ? b.data.st.def : -1;
          if (db !== da) return db - da;
        } else if (sortMode === "rarity") {
          const ra = a.kind === "item" ? raritySortRank(a.data.r) : 99;
          const rb = b.kind === "item" ? raritySortRank(b.data.r) : 99;
          if (rb !== ra) return rb - ra;
        } else if (sortMode === "name") {
          return a.data.name.localeCompare(b.data.name);
        } else if (isDefaultEmpty) {
          const ra = a.kind === "item" ? defaultItemRank(a.data) : 99;
          const rb = b.kind === "item" ? defaultItemRank(b.data) : 99;
          if (rb !== ra) return rb - ra;
        } else {
          if (b.score !== a.score) return b.score - a.score;
          if (a.kind !== b.kind) return a.kind === "boss" ? -1 : 1;
          if (a.kind === "item" && b.kind === "item") {
            const ra = raritySortRank(a.data.r);
            const rb = raritySortRank(b.data.r);
            if (rb !== ra) return rb - ra;
          }
        }
        return a.data.name.localeCompare(b.data.name);
      });
    }

    state.filtered = results;
    state.kbIndex = -1;
    renderList(true);
  }

  function renderList(resetScroll = false) {
    const total = state.filtered.length;
    const isBoss = state.cat === "bosses" || state.query.trim().startsWith("!");
    const isNpc = state.cat === "npcs" || state.query.trim().startsWith("$");
    const isEvent = state.cat === "events" || state.query.trim().startsWith("~");
    const isEnemy = state.cat === "enemies";
    const isBiome = state.cat === "biomes";
    const isBuff = state.cat === "buffs";
    const unit = isBoss
      ? (total === 1 ? "boss" : "bosses")
      : isNpc
      ? (total === 1 ? "NPC" : "NPCs")
      : isEvent
      ? (total === 1 ? "event" : "events")
      : isEnemy
      ? (total === 1 ? "enemy" : "enemies")
      : isBiome
      ? (total === 1 ? "biome" : "biomes")
      : isBuff
      ? (total === 1 ? "buff / debuff" : "buffs & debuffs")
      : (total === 1 ? "item" : "items");
    el.resultCount.textContent = `${total.toLocaleString()} ${unit}`;

    if (resetScroll) {
      el.itemList.innerHTML = "";
      el.itemList.scrollTop = 0;
      state.renderedCount = 0;
    }
    if (!total) {
      el.itemList.innerHTML = '<div class="empty-note">No matches for the current search or filters.</div>';
      return;
    }
    appendListChunk(45);
  }

  function appendListChunk(batchSize = 45) {
    const start = state.renderedCount;
    const end = Math.min(state.filtered.length, start + batchSize);
    if (start >= end) return;

    const frag = document.createDocumentFragment();
    for (let i = start; i < end; i++) {
      const entry = state.filtered[i];
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "item-row";
      btn.setAttribute("role", "option");
      btn.dataset.idx = String(i);
      btn.dataset.kind = entry.kind;
      btn.dataset.name = entry.data.name;

      const isSel = !!(state.selected && state.selected.kind === entry.kind && state.selected.data.name === entry.data.name);
      btn.setAttribute("aria-selected", String(isSel));
      if (isSel) btn.classList.add("selected");
      if (i === state.kbIndex) btn.classList.add("kb-focus");

      if (entry.kind === "boss") {
        const b = entry.data;
        const baseHp = b.hp ? `${b.hp.split(" / ")[0]} HP` : b.tier;
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(b, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title" style="display:flex;align-items:center;gap:6px;">
              <span>${esc(b.name)}</span>
              <span class="boss-pill">${esc(b.tier)}</span>
            </div>
            <div class="row-sub-text">${esc(b.shortSpawn)}</div>
          </span>
          <span class="stat-chip boss-hp">${esc(baseHp)}</span>
        `;
      } else if (entry.kind === "npc") {
        const n = entry.data;
        const shopCount = (npcShopMap.get(n.name) || []).length;
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(n, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title" style="display:flex;align-items:center;gap:6px;">
              <span>${esc(n.name)}</span>
              <span class="npc-pill">${esc(n.tier)}</span>
            </div>
            <div class="row-sub-text">${esc(n.shortUnlock)}</div>
          </span>
          ${shopCount ? `<span class="stat-chip npc-shop">${shopCount} sold</span>` : '<span class="stat-chip npc-shop">NPC</span>'}
        `;
      } else if (entry.kind === "event") {
        const ev = entry.data;
        const lootCount = (eventDropsMap.get(ev.name) || []).length;
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(ev, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title" style="display:flex;align-items:center;gap:6px;">
              <span>${esc(ev.name)}</span>
              <span class="event-pill">${esc(ev.tier)}</span>
            </div>
            <div class="row-sub-text">${esc(ev.shortTrigger)}</div>
          </span>
          ${lootCount ? `<span class="stat-chip event-drops">${lootCount} drops</span>` : '<span class="stat-chip event-drops">EVENT</span>'}
        `;
      } else if (entry.kind === "buff") {
        const bf = entry.data;
        const srcCount = (buffSourcesMap.get(bf.name) || []).length;
        const pCls = bf.kind === "Debuff" ? "buff-pill debuff" : bf.kind === "Flask" ? "buff-pill flask" : "buff-pill";
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(bf, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title" style="display:flex;align-items:center;gap:6px;">
              <span>${esc(bf.name)}</span>
              <span class="${pCls}">${esc(bf.kind)}</span>
            </div>
            <div class="row-sub-text">${esc(bf.shortEffect)}</div>
          </span>
          ${srcCount ? `<span class="stat-chip">${srcCount} items</span>` : ""}
        `;
      } else if (entry.kind === "biome") {
        const bm = entry.data;
        const dropCount = (biomeDropsMap.get(bm.name) || []).length;
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(bm, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title" style="display:flex;align-items:center;gap:6px;">
              <span>${esc(bm.name)}</span>
              <span class="biome-pill">${esc(bm.tier)}</span>
            </div>
            <div class="row-sub-text">${esc(bm.shortDesc)}</div>
          </span>
          ${bm.isFishingHub ? '<span class="stat-chip def">26 crates</span>' : dropCount ? `<span class="stat-chip def">${dropCount} drops</span>` : ""}
        `;
      } else if (entry.kind === "enemy") {
        const en = entry.data;
        const dropCount = (enemyDropsMap.get(en.name) || []).length;
        const kindLabel = en.kind === "Critter" ? "CRITTER" : en.kind === "Mini-Boss" ? "MINI-BOSS" : en.hm ? "HM" : "PRE-HM";
        const pillCls = en.kind === "Critter" ? "enemy-pill critter" : en.kind === "Mini-Boss" ? "enemy-pill miniboss" : "enemy-pill";
        const rightChip = en.kind === "Critter"
          ? (en.bait ? `<span class="stat-chip tool">${esc(en.bait)} Bait</span>` : '<span class="stat-chip npc-shop">5 HP</span>')
          : (en.hp ? `<span class="stat-chip dmg">${esc(en.hp.split(" / ")[0])} HP</span>` : `<span class="stat-chip">${dropCount} drops</span>`);
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(en, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title" style="display:flex;align-items:center;gap:6px;">
              <span>${esc(en.name)}</span>
              <span class="${pillCls}">${kindLabel}</span>
            </div>
            <div class="row-sub-text">${esc(en.env || "Various")}</div>
          </span>
          ${rightChip}
        `;
      } else {
        const item = entry.data;
        const hint = getQuickHint(item.name);
        btn.innerHTML = `
          <span class="sprite-box">${spriteHtml(item, null, false, true)}</span>
          <span class="row-main">
            <div class="row-title ${rarityClass(item.r)}">${esc(item.name)}</div>
            <div class="row-sub">${sourceDotsHtml(item)}</div>
            ${hint ? `<div class="row-hint-line">${esc(hint)}</div>` : ""}
          </span>
          ${primaryStatChip(item)}
        `;
      }
      frag.appendChild(btn);
    }
    el.itemList.appendChild(frag);
    state.renderedCount = end;
  }

  // Selection, history & navigation bar
  function selectEntry(kind, nameOrObj, opts = {}) {
    if (kind === "ref") {
      if (nameOrObj && ["shimmer", "housing", "alchemy", "mechanics"].includes(nameOrObj.id)) {
        openGuidePage(nameOrObj.id, {
          tab: nameOrObj.tab || "",
          q: nameOrObj.q || "",
          skipHash: opts.skipHash,
          fromHistory: opts.fromHistory,
        });
      } else if (nameOrObj && nameOrObj.id === "mobility") {
        openMobilityPage({
          tab: nameOrObj.tab || "wings",
          q: nameOrObj.q || "",
          skipHash: opts.skipHash,
          fromHistory: opts.fromHistory,
        });
      } else {
        openModifiersPage({
          pool: (nameOrObj && nameOrObj.pool) || "all",
          q: (nameOrObj && nameOrObj.q) || "",
          skipHash: opts.skipHash,
          fromHistory: opts.fromHistory,
        });
      }
      return;
    }
    let data = null;
    if (kind === "boss") {
      data = typeof nameOrObj === "string"
        ? (bossByName.get(nameOrObj) || bossByAlias.get(nameOrObj.toLowerCase()))
        : nameOrObj;
    } else if (kind === "npc") {
      data = typeof nameOrObj === "string"
        ? (npcByName.get(nameOrObj) || npcByLower.get(nameOrObj.toLowerCase()))
        : nameOrObj;
    } else if (kind === "event") {
      data = typeof nameOrObj === "string"
        ? (eventByName.get(nameOrObj) || eventByLower.get(nameOrObj.toLowerCase()))
        : nameOrObj;
    } else if (kind === "buff") {
      data = typeof nameOrObj === "string"
        ? (buffByName.get(nameOrObj) || buffByLower.get(nameOrObj.toLowerCase()))
        : nameOrObj;
    } else if (kind === "biome") {
      data = typeof nameOrObj === "string"
        ? (biomeByName.get(nameOrObj) || biomeByLower.get(nameOrObj.toLowerCase()) || biomeByNpcLabel.get(nameOrObj.toLowerCase()))
        : nameOrObj;
    } else if (kind === "enemy") {
      data = typeof nameOrObj === "string"
        ? (resolveEnemyByName(nameOrObj) || enemyByName.get(nameOrObj) || enemyByLower.get(nameOrObj.toLowerCase()))
        : nameOrObj;
    } else {
      data = typeof nameOrObj === "string" ? resolveItemByName(nameOrObj) : nameOrObj;
      if (!data && typeof nameOrObj === "string" && ANY_GROUPS[nameOrObj]) {
        openGroupModal(nameOrObj);
        return;
      }
    }
    if (!data) return;

    state.selected = { kind, data };
    if (!opts.keepRecipeTab) state.recipeTab = "direct";
    state.usedFilter = "";
    state.stationFilter = "";
    state.stationShowAll = false;

    if (!opts.fromHistory) {
      const cur = state.history[state.histIdx];
      if (!cur || cur.kind !== kind || cur.data.name !== data.name) {
        state.history = state.history.slice(0, state.histIdx + 1);
        state.history.push({ kind, data });
        if (state.history.length > 40) state.history.shift();
        state.histIdx = state.history.length - 1;
      }
    }

    if (!opts.skipHash && state.view === "wiki") {
      const prefix =
        kind === "boss"
          ? "#boss="
          : kind === "npc"
          ? "#npc="
          : kind === "event"
          ? "#event="
          : kind === "buff"
          ? "#buff="
          : kind === "biome"
          ? "#biome="
          : kind === "enemy"
          ? "#enemy="
          : "#item=";
      const nextHash = `${prefix}${encodeURIComponent(data.name)}`;
      if (location.hash !== nextHash) {
        if (TD.isMobileViewport() && !opts.fromHistory) {
          history.pushState(null, "", nextHash);
        } else {
          history.replaceState(null, "", nextHash);
        }
      }
    }

    el.workspace.classList.remove("mobile-home");
    el.wikiView.classList.remove("mobile-home-active");
    el.workspace.classList.add("mobile-detail");
    el.wikiView.classList.add("mobile-detail-active");
    if (!state.desktopBrowsePinned) state.desktopBrowseOpen = false;
    syncDesktopFocus();
    if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
    updateNavUi();
    if (kind === "boss") renderBossDetail(data);
    else if (kind === "npc") renderNpcDetail(data);
    else if (kind === "event") renderEventDetail(data);
    else if (kind === "buff") renderBuffDetail(data);
    else if (kind === "biome") renderBiomeDetail(data);
    else if (kind === "enemy") renderEnemyDetail(data);
    else renderDetail();
    syncSelectedRowClass();
    if (TD.updatePageTitle) TD.updatePageTitle();
  }

  function selectItem(nameOrItem, opts = {}) {
    selectEntry("item", nameOrItem, opts);
  }

  function selectBoss(nameOrBoss, opts = {}) {
    selectEntry("boss", nameOrBoss, opts);
  }

  function selectNpc(nameOrNpc, opts = {}) {
    selectEntry("npc", nameOrNpc, opts);
  }

  function selectEvent(nameOrEvent, opts = {}) {
    selectEntry("event", nameOrEvent, opts);
  }

  function selectBuff(nameOrBuff, opts = {}) {
    selectEntry("buff", nameOrBuff, opts);
  }

  function selectBiome(nameOrBiome, opts = {}) {
    selectEntry("biome", nameOrBiome, opts);
  }

  function selectEnemy(nameOrEnemy, opts = {}) {
    selectEntry("enemy", nameOrEnemy, opts);
  }

  function openModifiersPage(opts = {}) {
    const pool = opts.pool || "all";
    const q = opts.q || "";
    const data = { id: "modifiers", name: "Modifiers & Reforging", pool, q };
    state.selected = { kind: "ref", data };

    if (!opts.fromHistory) {
      const cur = state.history[state.histIdx];
      if (!cur || cur.kind !== "ref" || cur.data.id !== "modifiers") {
        state.history = state.history.slice(0, state.histIdx + 1);
        state.history.push({ kind: "ref", data });
        if (state.history.length > 40) state.history.shift();
        state.histIdx = state.history.length - 1;
      } else {
        cur.data = data;
      }
    }

    if (!opts.skipHash && state.view === "wiki") {
      let nextHash = "#ref=modifiers";
      if (pool && pool !== "all") nextHash += `&pool=${encodeURIComponent(pool)}`;
      if (q) nextHash += `&q=${encodeURIComponent(q)}`;
      if (location.hash !== nextHash) {
        if (TD.isMobileViewport() && !opts.fromHistory) {
          history.pushState(null, "", nextHash);
        } else {
          history.replaceState(null, "", nextHash);
        }
      }
    }

    el.workspace.classList.remove("mobile-home");
    el.wikiView.classList.remove("mobile-home-active");
    el.workspace.classList.add("mobile-detail");
    el.wikiView.classList.add("mobile-detail-active");
    if (!state.desktopBrowsePinned) state.desktopBrowseOpen = false;
    syncDesktopFocus();
    if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
    updateNavUi();
    renderModifiersPage({ pool, q });
    syncSelectedRowClass();
    if (TD.updatePageTitle) TD.updatePageTitle();
  }

  function openMobilityPage(opts = {}) {
    const tab = ["wings", "hooks", "mounts"].includes(opts.tab) ? opts.tab : "wings";
    const q = opts.q || "";
    const data = { id: "mobility", name: "Wings, Hooks & Mounts", tab, q };
    state.selected = { kind: "ref", data };

    if (!opts.fromHistory) {
      const cur = state.history[state.histIdx];
      if (!cur || cur.kind !== "ref" || cur.data.id !== "mobility") {
        state.history = state.history.slice(0, state.histIdx + 1);
        state.history.push({ kind: "ref", data });
        if (state.history.length > 40) state.history.shift();
        state.histIdx = state.history.length - 1;
      } else {
        cur.data = data;
      }
    }

    if (!opts.skipHash && state.view === "wiki") {
      let nextHash = `#ref=mobility&tab=${encodeURIComponent(tab)}`;
      if (q) nextHash += `&q=${encodeURIComponent(q)}`;
      if (location.hash !== nextHash) {
        if (TD.isMobileViewport() && !opts.fromHistory) {
          history.pushState(null, "", nextHash);
        } else {
          history.replaceState(null, "", nextHash);
        }
      }
    }

    el.workspace.classList.remove("mobile-home");
    el.wikiView.classList.remove("mobile-home-active");
    el.workspace.classList.add("mobile-detail");
    el.wikiView.classList.add("mobile-detail-active");
    if (!state.desktopBrowsePinned) state.desktopBrowseOpen = false;
    syncDesktopFocus();
    if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
    updateNavUi();
    renderMobilityPage({ tab, q });
    syncSelectedRowClass();
    if (TD.updatePageTitle) TD.updatePageTitle();
  }

  function openGuidePage(guideId, opts = {}) {
    const meta = (TD.GUIDE_META && TD.GUIDE_META[guideId]) || null;
    if (!meta || !TD.renderPlayerGuide) return;
    const data = { id: guideId, name: meta.title, tab: opts.tab || "", q: opts.q || "" };
    state.selected = { kind: "ref", data };

    if (!opts.fromHistory) {
      const cur = state.history[state.histIdx];
      if (!cur || cur.kind !== "ref" || cur.data.id !== guideId) {
        state.history = state.history.slice(0, state.histIdx + 1);
        state.history.push({ kind: "ref", data });
        if (state.history.length > 40) state.history.shift();
        state.histIdx = state.history.length - 1;
      } else {
        cur.data = data;
      }
    }

    if (!opts.skipHash && state.view === "wiki") {
      let nextHash = `#ref=${encodeURIComponent(guideId)}`;
      if (opts.tab) nextHash += `&tab=${encodeURIComponent(opts.tab)}`;
      if (opts.q) nextHash += `&q=${encodeURIComponent(opts.q)}`;
      if (location.hash !== nextHash) {
        if (TD.isMobileViewport() && !opts.fromHistory) {
          history.pushState(null, "", nextHash);
        } else {
          history.replaceState(null, "", nextHash);
        }
      }
    }

    el.workspace.classList.remove("mobile-home");
    el.wikiView.classList.remove("mobile-home-active");
    el.workspace.classList.add("mobile-detail");
    el.wikiView.classList.add("mobile-detail-active");
    if (!state.desktopBrowsePinned) state.desktopBrowseOpen = false;
    syncDesktopFocus();
    if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
    updateNavUi();
    destroyEmbedGraph();
    TD.renderPlayerGuide(guideId, opts);
    syncSelectedRowClass();
    if (TD.updatePageTitle) TD.updatePageTitle();
  }

  function syncSelectedRowClass() {
    const selKind = state.selected ? state.selected.kind : "";
    const selName = state.selected ? state.selected.data.name : "";
    for (const row of el.itemList.querySelectorAll(".item-row")) {
      const on = row.dataset.kind === selKind && row.dataset.name === selName;
      row.classList.toggle("selected", on);
      row.setAttribute("aria-selected", String(on));
    }
  }

  function updateNavUi() {
    el.backBtn.disabled = state.histIdx <= 0;
    el.fwdBtn.disabled = state.histIdx >= state.history.length - 1;

    if (!state.selected) {
      el.breadcrumbs.innerHTML = '<span class="crumb-btn current">⌂ Home Hub</span>';
      el.detailActions.innerHTML = "";
      return;
    }

    // Hierarchical breadcrumb: Home › Section › Current Page
    const sel = state.selected;
    let secCat = "";
    let secLabel = "";
    if (sel.kind === "boss") { secCat = "bosses"; secLabel = "Bosses"; }
    else if (sel.kind === "npc") { secCat = "npcs"; secLabel = "NPCs"; }
    else if (sel.kind === "event") { secCat = "events"; secLabel = "Events"; }
    else if (sel.kind === "enemy") { secCat = "enemies"; secLabel = "Bestiary"; }
    else if (sel.kind === "biome") { secCat = "biomes"; secLabel = "Biomes"; }
    else if (sel.kind === "buff") { secCat = "buffs"; secLabel = "Buffs"; }
    else if (sel.kind === "ref") { secCat = ""; secLabel = "Guides"; }
    else {
      secCat = sel.data.cat || "all";
      secLabel = (CATEGORIES.find((c) => c[0] === secCat) || [, "Items"])[1];
    }

    const secHtml = secCat
      ? `<button type="button" class="crumb-btn" data-jump-cat="${esc(secCat)}">${esc(secLabel)}</button>`
      : `<span class="crumb-btn" style="cursor:default;">${esc(secLabel)}</span>`;
    el.breadcrumbs.innerHTML = `<button type="button" class="crumb-home-btn" data-go-home="1">⌂ Home</button><span class="crumb-sep">›</span>${secHtml}<span class="crumb-sep">›</span><span class="crumb-btn current">${esc(sel.data.name)}</span>`;

    if (state.selected.kind === "ref") {
      const gMeta = TD.GUIDE_META && TD.GUIDE_META[state.selected.data.id];
      const refWikiUrl = gMeta
        ? gMeta.wikiUrl
        : state.selected.data.id === "mobility"
        ? "https://terraria.wiki.gg/wiki/Wings"
        : "https://terraria.wiki.gg/wiki/Modifiers";
      el.detailActions.innerHTML = `
        <button type="button" class="t-btn nav-btn" id="copyLinkBtn" title="Copy direct link">Link</button>
        <a class="t-btn nav-btn" href="${refWikiUrl}" target="_blank" rel="noopener noreferrer">Wiki ↗</a>
      `;
      return;
    }
    const name = state.selected.data.name;
    const wikiUrl = `https://terraria.wiki.gg/wiki/${encodeURIComponent(name.replace(/ /g, "_"))}`;
    const pinKey =
      state.selected.kind === "boss"
        ? `boss:${name}`
        : state.selected.kind === "npc"
        ? `npc:${name}`
        : state.selected.kind === "event"
        ? `event:${name}`
        : state.selected.kind === "buff"
        ? `buff:${name}`
        : state.selected.kind === "biome"
        ? `biome:${name}`
        : state.selected.kind === "enemy"
        ? `enemy:${name}`
        : name;
    const pinned = state.watchlist.includes(pinKey);
    if (
      state.selected.kind === "boss" ||
      state.selected.kind === "npc" ||
      state.selected.kind === "event" ||
      state.selected.kind === "buff" ||
      state.selected.kind === "biome" ||
      state.selected.kind === "enemy"
    ) {
      el.detailActions.innerHTML = `
        <button type="button" class="t-btn nav-btn ${pinned ? "active" : ""}" id="pinItemBtn">${pinned ? "★ Pinned" : "☆ Pin"}</button>
        <button type="button" class="t-btn nav-btn" id="copyLinkBtn" title="Copy direct link">Link</button>
        <a class="t-btn nav-btn" href="${wikiUrl}" target="_blank" rel="noopener noreferrer">Wiki ↗</a>
      `;
      return;
    }

    el.detailActions.innerHTML = `
      <button type="button" class="t-btn nav-btn" id="openInGraphBtn" title="View in Fullscreen Crafting Graph">Graph</button>
      <button type="button" class="t-btn nav-btn ${pinned ? "active" : ""}" id="pinItemBtn">${pinned ? "★ Pinned" : "☆ Pin"}</button>
      <button type="button" class="t-btn nav-btn" id="copyLinkBtn" title="Copy direct link">Link</button>
      <a class="t-btn nav-btn" href="${wikiUrl}" target="_blank" rel="noopener noreferrer">Wiki ↗</a>
    `;
  }

  function updateKbFocus() {
    for (const r of el.itemList.querySelectorAll(".item-row")) {
      const match = Number(r.dataset.idx) === state.kbIndex;
      r.classList.toggle("kb-focus", match);
      if (match) r.scrollIntoView({ block: "nearest" });
    }
  }

  // Home Hub (Desktop + Mobile)
  function renderLanding() {
    destroyEmbedGraph();
    state.selected = null;
    state.desktopBrowsePinned = false;
    state.desktopBrowseOpen = true;
    syncDesktopFocus();
    el.workspace.classList.remove("mobile-detail");
    el.wikiView.classList.remove("mobile-detail-active");
    el.workspace.classList.add("mobile-home");
    el.wikiView.classList.add("mobile-home-active");
    if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
    updateNavUi();
    syncSelectedRowClass();
    if (TD.updatePageTitle) TD.updatePageTitle();

    const dirItems = [
      { cat: "bosses", label: "Bosses", count: `${BOSSES.length} guides`, color: "var(--boss)", sprite: spriteHtml(bossByName.get("Eye of Cthulhu")) },
      { cat: "npcs", label: "Town NPCs", count: `${NPCS.length} NPCs`, color: "var(--npc)", sprite: spriteHtml(npcByName.get("Guide")) },
      { cat: "events", label: "Events", count: `${EVENTS.length} events`, color: "var(--event)", sprite: spriteHtml(eventByName.get("Solar Eclipse")) },
      { cat: "enemies", label: "Bestiary", count: `${ENEMIES.length} entries`, color: "var(--enemy)", sprite: spriteHtml(enemyByName.get("Chaos Elemental")) },
      { cat: "biomes", label: "Biomes", count: `${Math.max(0, BIOMES.length - 1)} biomes`, color: "var(--biome)", sprite: spriteHtml(biomeByName.get("Jungle")) },
      { cat: "buffs", label: "Buffs & Debuffs", count: `${BUFFS.length} effects`, color: "var(--buff)", sprite: spriteHtml(buffByName.get("Ichor")) },
      { cat: "all", label: "All Items", count: `${ITEMS.length.toLocaleString()} items`, color: "var(--gold)", sprite: spriteHtml(byName.get("Zenith")) },
    ];

    const dirHtml = dirItems
      .map(
        (d) => `
        <button type="button" class="home-dir-card" data-home-cat="${esc(d.cat)}">
          <span class="sprite-box">${d.sprite}</span>
          <span class="row-main">
            <div class="home-dir-title" style="color:${d.color};">${esc(d.label)}</div>
            <div class="home-dir-count">${esc(d.count)}</div>
          </span>
        </button>
      `
      )
      .join("");

    const guidesHtml = `
      <button type="button" class="home-guide-card" data-ref-guide="shimmer">
        <div class="home-guide-title" style="color:var(--shimmer);">✦ Shimmer &amp; Upgrades</div>
        <div class="home-guide-sub">253 transmuted items, 13 permanent upgrades &amp; swap loops</div>
      </button>
      <button type="button" class="home-guide-card" data-ref-guide="housing">
        <div class="home-guide-title" style="color:var(--npc);">⌂ Housing &amp; Pylons</div>
        <div class="home-guide-sub">Valid house rules, 75%–150% happiness &amp; 8-Pylon layout</div>
      </button>
      <button type="button" class="home-guide-card" data-ref-guide="alchemy">
        <div class="home-guide-title" style="color:var(--buff);">⚗ Alchemy &amp; Herbs</div>
        <div class="home-guide-sub">7 herb bloom triggers, Regrowth &amp; potion role cheat sheet</div>
      </button>
      <button type="button" class="home-guide-card" data-ref-guide="mechanics">
        <div class="home-guide-title" style="color:var(--accent);">∑ Formulas &amp; Difficulty</div>
        <div class="home-guide-sub">Expert/Master scaling, DR order, Luck &amp; 70% mining cap</div>
      </button>
      <button type="button" class="home-guide-card" data-ref-modifiers="all">
        <div class="home-guide-title">⚒ Reforging &amp; Modifiers</div>
        <div class="home-guide-sub">All ${MODIFIERS.length} prefixes + Best-in-Slot picks per class</div>
      </button>
      <button type="button" class="home-guide-card" data-ref-mobility="wings">
        <div class="home-guide-title" style="color:var(--accent);">✦ Wings, Hooks &amp; Mounts</div>
        <div class="home-guide-sub">Sortable flight time, height, speed, reach &amp; hover table</div>
      </button>
      <button type="button" class="home-guide-card" data-biome="Fishing & Crates">
        <div class="home-guide-title" style="color:var(--biome);">🎣 Fishing &amp; Crates</div>
        <div class="home-guide-sub">Fishing Power formula, 26 crates &amp; ${questFishList.length} quest fish</div>
      </button>
      <button type="button" class="home-guide-card" id="landingGridBtn">
        <div class="home-guide-title" style="color:var(--green);">◈ Progression Grid</div>
        <div class="home-guide-sub">Best weapons, armor &amp; accessories by stage × class</div>
      </button>
      <button type="button" class="home-guide-card" id="landingGraphBtn">
        <div class="home-guide-title" style="color:var(--shimmer);">⑂ Crafting Graph</div>
        <div class="home-guide-sub">Interactive recipe tree explorer (Zenith, Terraspark…)</div>
      </button>
    `;

    const pathsHtml = `
      <div class="home-path-card">
        <div class="home-path-step">1 · First Night &amp; Start</div>
        <div class="home-path-chips">
          <button type="button" class="ov-inline-chip" data-open="Work Bench">Work Bench</button>
          <button type="button" class="ov-inline-chip" data-biome="Forest" style="color:var(--biome);">Forest</button>
          <button type="button" class="ov-inline-chip" data-npc="Guide" style="color:var(--npc);">Guide</button>
          <button type="button" class="ov-inline-chip" data-boss="King Slime" style="color:var(--boss);">King Slime</button>
          <button type="button" class="ov-inline-chip" data-boss="Eye of Cthulhu" style="color:var(--boss);">Eye of Cthulhu</button>
        </div>
      </div>
      <div class="home-path-card">
        <div class="home-path-step">2 · Pre-Hardmode Goals</div>
        <div class="home-path-chips">
          <button type="button" class="ov-inline-chip" data-open="Night's Edge">Night's Edge</button>
          <button type="button" class="ov-inline-chip" data-open="Terraspark Boots">Terraspark Boots</button>
          <button type="button" class="ov-inline-chip" data-npc="Goblin Tinkerer" style="color:var(--npc);">Goblin Tinkerer</button>
          <button type="button" class="ov-inline-chip" data-boss="Skeletron" style="color:var(--boss);">Skeletron</button>
          <button type="button" class="ov-inline-chip" data-boss="Wall of Flesh" style="color:var(--boss);">Wall of Flesh</button>
        </div>
      </div>
      <div class="home-path-card">
        <div class="home-path-step">3 · Hardmode Core</div>
        <div class="home-path-chips">
          <button type="button" class="ov-inline-chip" data-ref-mobility="wings" style="color:var(--accent);">Wings Table</button>
          <button type="button" class="ov-inline-chip" data-buff="Ichor" style="color:var(--debuff);">Ichor</button>
          <button type="button" class="ov-inline-chip" data-boss="The Twins" style="color:var(--boss);">Mech Bosses</button>
          <button type="button" class="ov-inline-chip" data-boss="Plantera" style="color:var(--boss);">Plantera</button>
          <button type="button" class="ov-inline-chip" data-event="Solar Eclipse" style="color:var(--event);">Solar Eclipse</button>
        </div>
      </div>
      <div class="home-path-card">
        <div class="home-path-step">4 · Endgame Trees</div>
        <div class="home-path-chips">
          <button type="button" class="ov-inline-chip" data-open="Terra Blade">Terra Blade</button>
          <button type="button" class="ov-inline-chip" data-open="Ankh Shield">Ankh Shield</button>
          <button type="button" class="ov-inline-chip" data-open="Shellphone">Shellphone</button>
          <button type="button" class="ov-inline-chip" data-open="Zenith">Zenith</button>
          <button type="button" class="ov-inline-chip" data-boss="Moon Lord" style="color:var(--boss);">Moon Lord</button>
        </div>
      </div>
    `;

    const bossHtml = KEY_BOSSES.map((name) => {
      const b = bossByName.get(name);
      if (!b) return "";
      return `
        <button type="button" class="quick-item" data-boss="${esc(b.name)}">
          <span class="sprite-box">${spriteHtml(b)}</span>
          <span class="row-main">
            <div class="row-title">${esc(b.name)}</div>
            <div class="row-sub"><span class="boss-pill">${esc(b.tier)}</span></div>
          </span>
        </button>
      `;
    }).join("");

    el.detailBody.innerHTML = `
      <div class="home-hub">
        <div class="home-hero">
          <div class="home-hero-top">
            <div>
              <div class="landing-title">TerrariaDex Quick Wiki</div>
              <p class="landing-sub" style="margin-bottom:0;">
                ${ITEMS.length.toLocaleString()} items · ${BOSSES.length} bosses · ${NPCS.length} NPCs · ${EVENTS.length} events · ${ENEMIES.length} bestiary · ${Math.max(0, BIOMES.length - 1)} biomes · ${BUFFS.length} buffs
              </p>
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <button type="button" class="t-btn active" id="landingSpotBtn">⌕ Spotlight (Ctrl+K)</button>
              <button type="button" class="t-btn mobile-only" id="mobileBrowseListBtn">Browse List →</button>
            </div>
          </div>
        </div>

        <div class="section" style="margin-bottom:0;">
          <div class="section-head"><span class="section-title">Browse the Wiki</span></div>
          <div class="home-dir-grid">${dirHtml}</div>
        </div>

        <div class="section" style="margin-bottom:0;">
          <div class="section-head"><span class="section-title">Reference Tables &amp; Tools</span></div>
          <div class="home-guides-grid">${guidesHtml}</div>
        </div>

        <div class="section" style="margin-bottom:0;">
          <div class="section-head"><span class="section-title">New or Returning? Follow Progression</span></div>
          <div class="home-path-grid">${pathsHtml}</div>
        </div>

        <div class="section" style="margin-bottom:0;">
          <div class="section-head">
            <span class="section-title">Key Bosses (How to Spawn &amp; Drops)</span>
            <button type="button" class="text-btn" id="viewAllBossesBtn">View all ${BOSSES.length} bosses →</button>
          </div>
          <div class="quick-grid">${bossHtml}</div>
        </div>
      </div>
    `;
    el.detailBody.scrollTop = 0;
  }

  // Boss detail view
  function renderBossDetail(boss) {
    destroyEmbedGraph();
    const statChips = [];
    if (boss.hp) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">HP (Classic/Exp/Mst)</span><span class="hero-stat-val hp">${esc(boss.hp)}</span></div>`);
    if (boss.dmg) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Damage</span><span class="hero-stat-val dmg">${esc(boss.dmg)}</span></div>`);
    if (boss.def) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Defense</span><span class="hero-stat-val def">${esc(boss.def)}</span></div>`);

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite boss-sprite">${spriteHtml(boss, boss.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name">${esc(boss.name)}</h1>
            <span class="tag-badge boss">${esc(boss.tier)} Boss</span>
            ${boss.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          ${statChips.length ? `<div class="hero-stats">${statChips.join("")}</div>` : ""}
        </div>
      </div>
    `;

    const partsHtml = boss.parts?.length
      ? `
      <div class="section">
        <div class="section-head"><span class="section-title">Boss Parts / Tiers (${boss.parts.length})</span></div>
        <div class="card">
          <table class="data-table">
            <thead><tr><th>Part / Tier</th><th>HP (Classic/Exp/Mst)</th><th>Damage</th><th>Defense</th><th>Notes</th></tr></thead>
            <tbody>
              ${boss.parts
                .map(
                  (p) => `<tr>
                    <td><strong>${esc(p.name)}</strong></td>
                    <td>${esc(p.hp || "—")}</td>
                    <td>${esc(p.dmg || "—")}</td>
                    <td>${esc(p.def || "—")}</td>
                    <td style="color:var(--muted);">${esc(p.note || "")}</td>
                  </tr>`
                )
                .join("")}
            </tbody>
          </table>
        </div>
      </div>
    `
      : "";

    const summonRows = (boss.summonItems || [])
      .map((sName) => {
        const it = resolveItemByName(sName);
        const hint = getQuickHint(sName);
        return `
          <button type="button" class="ing-row" data-open="${esc(it ? it.name : sName)}">
            <span class="ing-left">
              <span class="sprite-box">${spriteHtml(it, sName)}</span>
              <span class="ing-name ${it ? rarityClass(it.r) : ""}">${esc(sName)}</span>
            </span>
            ${hint ? `<span class="ing-hint">${esc(hint)}</span>` : ""}
          </button>
        `;
      })
      .join("");

    const parentEvent = bossToEvent.get(boss.name);
    const biomeValHtml = parentEvent
      ? `<button type="button" class="src-name-btn" style="color:var(--event);" data-event="${esc(parentEvent.name)}">${esc(boss.biome)} →</button>`
      : esc(boss.biome);

    const spawnHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">How to Spawn / Summon / Find</span></div>
        <div class="card">
          <div class="cond-grid">
            <div class="cond-box"><div class="cond-lbl">Biome / Location</div><div class="cond-val">${biomeValHtml}</div></div>
            <div class="cond-box"><div class="cond-lbl">Time</div><div class="cond-val">${esc(boss.time)}</div></div>
            <div class="cond-box"><div class="cond-lbl">Prerequisite</div><div class="cond-val">${esc(boss.prereq)}</div></div>
          </div>
          ${summonRows ? `<div style="margin-bottom:10px;"><div class="cond-lbl" style="margin-bottom:6px;">Summon / Key Items</div><div class="ing-list">${summonRows}</div></div>` : ""}
          <ul class="spawn-list">${boss.methods.map((m) => `<li>${highlightNumbersHtml(m)}</li>`).join("")}</ul>
        </div>
      </div>
    `;

    const bagItem = boss.bag ? byName.get(boss.bag) : null;
    const bagHtml = bagItem
      ? `<div style="margin-bottom:10px;"><button type="button" class="ing-row" data-open="${esc(bagItem.name)}"><span class="ing-left"><span class="sprite-box">${spriteHtml(bagItem)}</span><span class="ing-name ${rarityClass(bagItem.r)}">${esc(bagItem.name)}</span></span><span class="ing-hint">Expert / Master Mode Boss Bag</span></button></div>`
      : "";

    const drops = bossDropsMap.get(boss.name) || [];
    const dropsHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Drops &amp; Treasure Bag (${drops.length})</span></div>
        <div class="card">
          ${bagHtml}
          ${
            drops.length
              ? `<table class="data-table"><thead><tr><th>Item</th><th>Stat</th><th>Rate</th><th>Qty</th></tr></thead><tbody>
                  ${drops
                    .map(
                      (d) => `<tr>
                      <td><button type="button" class="tree-link ${rarityClass(d.item.r)}" data-open="${esc(d.item.name)}"><span class="sprite-box">${spriteHtml(d.item)}</span><span>${esc(d.item.name)}</span></button>${d.mode ? ` <span class="tag-badge ${d.mode.toLowerCase()}">${esc(d.mode)}</span>` : ""}${d.note ? `<span class="note-inline">${esc(d.note)}</span>` : ""}</td>
                      <td>${primaryStatChip(d.item) || "—"}</td>
                      <td class="rate-cell">${esc(d.rate)}</td>
                      <td>${esc(d.qty)}</td>
                    </tr>`
                    )
                    .join("")}
                </tbody></table>`
              : '<div class="empty-note">No direct item drops listed.</div>'
          }
        </div>
      </div>
    `;

    const MAIN_BOSS_CHAIN = [
      "King Slime", "Eye of Cthulhu", "Eater of Worlds", "Brain of Cthulhu",
      "Queen Bee", "Skeletron", "Deerclops", "Wall of Flesh",
      "Queen Slime", "The Twins", "The Destroyer", "Skeletron Prime",
      "Plantera", "Golem", "Duke Fishron", "Empress of Light",
      "Lunatic Cultist", "Moon Lord",
    ];
    const chainIdx = MAIN_BOSS_CHAIN.indexOf(boss.name);
    let progBarHtml = "";
    if (chainIdx >= 0) {
      const prevB = chainIdx > 0 ? bossByName.get(MAIN_BOSS_CHAIN[chainIdx - 1]) : null;
      const nextB = chainIdx < MAIN_BOSS_CHAIN.length - 1 ? bossByName.get(MAIN_BOSS_CHAIN[chainIdx + 1]) : null;
      progBarHtml = `
        <div class="section">
          <div class="section-head"><span class="section-title">Boss Progression Path</span></div>
          <div class="boss-prog-bar">
            ${prevB ? `<button type="button" class="boss-prog-btn" data-boss="${esc(prevB.name)}">← ${esc(prevB.name)}</button>` : '<span class="mod-zero">Start of Progression</span>'}
            <span style="font:700 11px/1 var(--mono);color:var(--muted);">Stage ${chainIdx + 1} / ${MAIN_BOSS_CHAIN.length}</span>
            ${nextB ? `<button type="button" class="boss-prog-btn" data-boss="${esc(nextB.name)}">${esc(nextB.name)} →</button>` : '<span class="mod-pos">Final Boss</span>'}
          </div>
        </div>
      `;
    }

    el.detailBody.innerHTML = heroHtml + partsHtml + spawnHtml + dropsHtml + progBarHtml;
    el.detailBody.scrollTop = 0;
  }

  // Town NPC detail view
  function renderNpcDetail(npc) {
    destroyEmbedGraph();
    const shop = npcShopMap.get(npc.name) || [];
    const drops = npcDropsMap.get(npc.name) || [];

    const statChips = [];
    if (shop.length) {
      statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Shop Stock</span><span class="hero-stat-val def">${shop.length} items</span></div>`);
    }
    if (npc.prefs?.biome?.love?.length) {
      statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Loves Biome</span><span class="hero-stat-val tool">${esc(npc.prefs.biome.love.join(", "))}</span></div>`);
    } else if (npc.prefs?.biome?.like?.length) {
      statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Likes Biome</span><span class="hero-stat-val tool">${esc(npc.prefs.biome.like.join(", "))}</span></div>`);
    }

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite npc-sprite">${spriteHtml(npc, npc.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:var(--npc);">${esc(npc.name)}</h1>
            <span class="tag-badge npc">${esc(npc.tier)} NPC</span>
            ${npc.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          ${statChips.length ? `<div class="hero-stats">${statChips.join("")}</div>` : ""}
        </div>
      </div>
    `;

    const NPC_RELATED_LINKS = {
      "Goblin Tinkerer": [{ kind: "event", name: "Goblin Army", label: "Unlocked by Goblin Army" }],
      "Pirate": [{ kind: "event", name: "Pirate Invasion", label: "Unlocked by Pirate Invasion" }],
      "Santa Claus": [{ kind: "event", name: "Frost Legion", label: "Unlocked by Frost Legion" }, { kind: "event", name: "Christmas", label: "Christmas Seasonal" }],
      "Tavernkeep": [{ kind: "event", name: "Old One's Army", label: "Starts Old One's Army" }],
      "Dryad": [{ kind: "boss", name: "Eye of Cthulhu", label: "Defeat Eye of Cthulhu / Evil Boss" }],
      "Witch Doctor": [{ kind: "boss", name: "Queen Bee", label: "Defeat Queen Bee" }],
      "Clothier": [{ kind: "boss", name: "Skeletron", label: "Defeat Skeletron" }],
      "Wizard": [{ kind: "boss", name: "Wall of Flesh", label: "Enter Hardmode (Wall of Flesh)" }],
      "Tax Collector": [{ kind: "biome", name: "Underworld", label: "Purify Tortured Soul in Underworld" }],
      "Steampunker": [{ kind: "boss", name: "The Destroyer", label: "Defeat any Mechanical Boss" }],
      "Cyborg": [{ kind: "boss", name: "Plantera", label: "Defeat Plantera" }],
      "Truffle": [{ kind: "biome", name: "Glowing Mushroom", label: "Surface Glowing Mushroom House" }],
      "Princess": [{ kind: "boss", name: "Plantera", label: "All other Town NPCs moved in" }],
    };
    const relLinks = NPC_RELATED_LINKS[npc.name] || [];
    const relChipsHtml = relLinks.length
      ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;">${relLinks
          .map((rl) => {
            if (rl.kind === "event") return `<button type="button" class="ov-inline-chip" style="color:var(--event);" data-event="${esc(rl.name)}"><span>${esc(rl.label)}</span><span class="event-pill">EVENT</span></button>`;
            if (rl.kind === "boss") return `<button type="button" class="ov-inline-chip" style="color:var(--boss);" data-boss="${esc(rl.name)}"><span>${esc(rl.label)}</span><span class="boss-pill">BOSS</span></button>`;
            return `<button type="button" class="ov-inline-chip" style="color:var(--biome);" data-biome="${esc(rl.name)}"><span>${esc(rl.label)}</span><span class="biome-pill">BIOME</span></button>`;
          })
          .join("")}</div>`
      : "";

    const unlockHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">How to Unlock &amp; Role</span></div>
        <div class="card overview-card">
          <p class="overview-lead">${esc(npc.role)}.</p>
          <ul class="spawn-list">${(npc.unlock || []).map((u) => `<li>${highlightNumbersHtml(u)}</li>`).join("")}</ul>
          ${relChipsHtml}
          ${
            npc.services?.length
              ? `<div style="margin-top:10px;"><div class="cond-lbl" style="margin-bottom:5px;">Services &amp; Highlights</div><div class="fx-list">${npc.services.map((s) => `<div class="fx-row">${highlightNumbersHtml(s)}</div>`).join("")}</div></div>`
              : ""
          }
        </div>
      </div>
    `;

    let prefsHtml = "";
    if (npc.prefs) {
      const renderPrefRows = (group, isNpc) => {
        const tiers = [
          ["love", "Loves", group.love || []],
          ["like", "Likes", group.like || []],
          ["dislike", "Dislikes", group.dislike || []],
          ["hate", "Hates", group.hate || []],
        ];
        const rows = tiers
          .filter(([, , list]) => list.length)
          .map(([, label, list], _i) => {
            const cls = label === "Loves" ? "love" : label === "Likes" ? "like" : label === "Dislikes" ? "dislike" : "hate";
            const chips = list
              .map((val) => {
                if (isNpc && (npcByName.has(val) || npcByLower.has(val.toLowerCase()))) {
                  return `<button type="button" class="ov-inline-chip" data-npc="${esc(val)}">${esc(val)}</button>`;
                }
                if (!isNpc) {
                  const bmObj = biomeByNpcLabel.get(val.toLowerCase()) || biomeByLower.get(val.toLowerCase());
                  if (bmObj) {
                    return `<button type="button" class="ov-inline-chip" data-biome="${esc(bmObj.name)}" style="color:var(--biome);">${esc(val)}</button>`;
                  }
                }
                return `<span class="ov-inline-chip">${esc(val)}</span>`;
              })
              .join("");
            return `<div class="pref-row"><span class="pref-tier ${cls}">${label}</span>${chips}</div>`;
          })
          .join("");
        return rows || '<div class="empty-note" style="padding:4px 0;">No specific preferences.</div>';
      };

      prefsHtml = `
        <div class="section">
          <div class="section-head">
            <span class="section-title">Happiness &amp; Pylon Preferences</span>
            <button type="button" class="text-btn" data-ref-guide="housing" style="color:var(--npc);">Happiness Formula &amp; 8-Pylon Guide →</button>
          </div>
          <div class="card">
            <div class="pref-grid">
              <div class="pref-box">
                <div class="cond-lbl">Biomes</div>
                ${renderPrefRows(npc.prefs.biome || {}, false)}
              </div>
              <div class="pref-box">
                <div class="cond-lbl">Neighbors (within 25 tiles)</div>
                ${renderPrefRows(npc.prefs.npc || {}, true)}
              </div>
            </div>
            ${npc.bestSetup ? `<div class="best-setup-box"><strong>Best Setup:</strong> ${highlightNumbersHtml(npc.bestSetup)}</div>` : ""}
          </div>
        </div>
      `;
    } else if (npc.bestSetup) {
      prefsHtml = `
        <div class="section">
          <div class="section-head"><span class="section-title">Housing &amp; Notes</span></div>
          <div class="card"><div class="best-setup-box" style="margin-top:0;"><strong>Tip:</strong> ${highlightNumbersHtml(npc.bestSetup)}</div></div>
        </div>
      `;
    }

    const renderShopRows = (list, filterText) => {
      const f = filterText.trim().toLowerCase();
      const shown = f ? list.filter((e) => e.item.name.toLowerCase().includes(f)) : list;
      if (!shown.length) return '<div class="empty-note">No matching shop items.</div>';
      return shown
        .map(
          (e) => `
          <button type="button" class="used-card" data-open="${esc(e.item.name)}">
            <span class="sprite-box">${spriteHtml(e.item)}</span>
            <span class="row-main">
              <div class="row-title ${rarityClass(e.item.r)}">${esc(e.item.name)}</div>
              <div class="used-meta">${e.cost ? formatCoinsHtml(e.cost) : "—"}</div>
            </span>
            ${primaryStatChip(e.item)}
          </button>
        `
        )
        .join("");
    };

    const shopHtml = shop.length
      ? `
        <div class="section">
          <div class="section-head">
            <span class="section-title">Shop Inventory (${shop.length})</span>
            ${shop.length > 12 ? '<div class="used-controls"><input type="search" id="npcShopFilterInput" class="used-filter" placeholder="Filter shop items..."></div>' : ""}
          </div>
          <div class="used-grid" id="npcShopGrid">${renderShopRows(shop, "")}</div>
        </div>
      `
      : "";

    const dropsHtml = drops.length
      ? `
        <div class="section">
          <div class="section-head"><span class="section-title">NPC Drops (${drops.length})</span></div>
          <div class="card">
            <table class="data-table"><thead><tr><th>Item</th><th>Stat</th><th>Rate</th><th>Qty</th></tr></thead><tbody>
              ${drops
                .map(
                  (d) => `<tr>
                  <td><button type="button" class="tree-link ${rarityClass(d.item.r)}" data-open="${esc(d.item.name)}"><span class="sprite-box">${spriteHtml(d.item)}</span><span>${esc(d.item.name)}</span></button>${d.note ? `<span class="note-inline">${esc(d.note)}</span>` : ""}</td>
                  <td>${primaryStatChip(d.item) || "—"}</td>
                  <td class="rate-cell">${esc(d.rate)}</td>
                  <td>${esc(d.qty)}</td>
                </tr>`
                )
                .join("")}
            </tbody></table>
          </div>
        </div>
      `
      : "";

    const reforgeCallout =
      npc.name === "Goblin Tinkerer"
        ? `
          <button type="button" class="summon-callout reforge-callout" data-ref-modifiers="all">
            <span class="summon-callout-left">
              <span class="sprite-box" style="color:var(--gold);font-size:17px;">⚒</span>
              <span class="row-main">
                <div class="row-title" style="display:flex;align-items:center;gap:6px;color:var(--gold);">
                  <span>Modifiers &amp; Reforging Table</span>
                  <span class="mod-bis-tag">${MODIFIERS.length} PREFIXES</span>
                </div>
                <div class="row-sub-text">Compare all weapon, tool &amp; accessory modifiers + Best-in-Slot by class</div>
              </span>
            </span>
            <span class="t-btn nav-btn">Open Table →</span>
          </button>
        `
        : npc.name === "Angler"
        ? `
          <button type="button" class="summon-callout" style="background:linear-gradient(135deg, rgba(14, 165, 233, 0.22), var(--panel));border-color:var(--biome-bd);" data-biome="Fishing & Crates">
            <span class="summon-callout-left">
              <span class="sprite-box">${spriteHtml(byName.get("Golden Fishing Rod"), "Golden Fishing Rod")}</span>
              <span class="row-main">
                <div class="row-title" style="display:flex;align-items:center;gap:6px;color:var(--biome);">
                  <span>Fishing &amp; Crates Guide</span>
                  <span class="biome-pill">26 CRATES · ${questFishList.length} QUEST FISH</span>
                </div>
                <div class="row-sub-text">Fishing Power formula, Pre-HM vs Hardmode crate table &amp; Angler milestones</div>
              </span>
            </span>
            <span class="t-btn nav-btn">Open Guide →</span>
          </button>
        `
        : "";

    el.detailBody.innerHTML = heroHtml + unlockHtml + reforgeCallout + prefsHtml + shopHtml + dropsHtml;
    el.detailBody.scrollTop = 0;

    const shopFilterInput = document.getElementById("npcShopFilterInput");
    if (shopFilterInput) {
      shopFilterInput.addEventListener("input", (e) => {
        const grid = document.getElementById("npcShopGrid");
        if (grid) grid.innerHTML = renderShopRows(shop, e.target.value);
      });
    }
  }

  // Event & Invasion detail view
  function renderEventDetail(ev) {
    destroyEmbedGraph();
    const loot = eventDropsMap.get(ev.name) || [];
    const bosses = (ev.bosses || []).map((bn) => bossByName.get(bn)).filter(Boolean);

    const statChips = [];
    if (loot.length) {
      statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Loot Pool</span><span class="hero-stat-val def">${loot.length} items</span></div>`);
    }
    if (bosses.length) {
      statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Event Bosses</span><span class="hero-stat-val hp">${bosses.length}</span></div>`);
    }

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite event-sprite">${spriteHtml(ev, ev.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:var(--event);">${esc(ev.name)}</h1>
            <span class="tag-badge event">${esc(ev.tier)} Event</span>
            ${ev.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          ${statChips.length ? `<div class="hero-stats">${statChips.join("")}</div>` : ""}
        </div>
      </div>
    `;

    const summonRows = (ev.summonItems || [])
      .map((sName) => {
        const it = resolveItemByName(sName);
        const hint = getQuickHint(sName);
        return `
          <button type="button" class="ing-row" data-open="${esc(it ? it.name : sName)}">
            <span class="ing-left">
              <span class="sprite-box">${spriteHtml(it, sName)}</span>
              <span class="ing-name ${it ? rarityClass(it.r) : ""}">${esc(sName)}</span>
            </span>
            ${hint ? `<span class="ing-hint">${esc(hint)}</span>` : ""}
          </button>
        `;
      })
      .join("");

    const triggerHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">How to Trigger / Summon</span></div>
        <div class="card">
          <div class="cond-grid">
            <div class="cond-box"><div class="cond-lbl">Time / Window</div><div class="cond-val">${esc(ev.time)}</div></div>
            <div class="cond-box"><div class="cond-lbl">Prerequisite</div><div class="cond-val">${esc(ev.prereq)}</div></div>
            <div class="cond-box"><div class="cond-lbl">Duration / Goal</div><div class="cond-val">${esc(ev.duration)}</div></div>
          </div>
          ${summonRows ? `<div style="margin-bottom:10px;"><div class="cond-lbl" style="margin-bottom:6px;">Summon / Trigger Items</div><div class="ing-list">${summonRows}</div></div>` : ""}
          <ul class="spawn-list">${(ev.triggers || []).map((t) => `<li>${highlightNumbersHtml(t)}</li>`).join("")}</ul>
          ${
            ev.waves?.length
              ? `<div style="margin-top:12px;"><div class="cond-lbl" style="margin-bottom:5px;">Waves &amp; Progression Scaling</div><div class="fx-list">${ev.waves.map((w) => `<div class="fx-row">${highlightNumbersHtml(w)}</div>`).join("")}</div></div>`
              : ""
          }
        </div>
      </div>
    `;

    const bossesHtml = bosses.length
      ? `
        <div class="section">
          <div class="section-head"><span class="section-title">Event Bosses &amp; Mini-Bosses (${bosses.length})</span></div>
          <div class="card">
            <div class="ing-list">
              ${bosses
                .map(
                  (b) => `
                <button type="button" class="ing-row" data-boss="${esc(b.name)}">
                  <span class="ing-left">
                    <span class="sprite-box">${spriteHtml(b)}</span>
                    <span class="ing-name" style="color:var(--boss);">${esc(b.name)}</span>
                    <span class="boss-pill">BOSS</span>
                  </span>
                  <span class="ing-hint">${b.hp ? `${esc(b.hp.split(" / ")[0])} HP` : esc(b.tier)}</span>
                </button>
              `
                )
                .join("")}
            </div>
          </div>
        </div>
      `
      : "";

    const renderLootRows = (list, filterText) => {
      const f = filterText.trim().toLowerCase();
      const shown = f
        ? list.filter(
            (d) =>
              d.item.name.toLowerCase().includes(f) ||
              (d.src && d.src.toLowerCase().includes(f)) ||
              (d.note && d.note.toLowerCase().includes(f))
          )
        : list;
      if (!shown.length) return '<tr><td colspan="5" class="empty-note">No matching event drops.</td></tr>';
      return shown
        .map((d) => {
          const bMatch = d.src ? bossByAlias.get(d.src.toLowerCase()) : null;
          const enMatch = !bMatch && d.src ? resolveEnemyByName(d.src) : null;
          const srcCell = bMatch
            ? `<button type="button" class="src-name-btn" data-boss="${esc(bMatch.name)}">${esc(d.src)}</button> <span class="boss-pill">BOSS</span>`
            : enMatch
            ? `<button type="button" class="src-name-btn" style="color:var(--enemy);" data-enemy="${esc(enMatch.name)}">${esc(d.src)}</button>`
            : esc(d.src || ev.name);
          return `<tr>
            <td><button type="button" class="tree-link ${rarityClass(d.item.r)}" data-open="${esc(d.item.name)}"><span class="sprite-box">${spriteHtml(d.item)}</span><span>${esc(d.item.name)}</span></button>${d.note ? `<span class="note-inline">${esc(d.note)}</span>` : ""}</td>
            <td>${srcCell}</td>
            <td>${primaryStatChip(d.item) || "—"}</td>
            <td class="rate-cell">${esc(d.rate || "—")}</td>
            <td>${esc(d.qty || "1")}</td>
          </tr>`;
        })
        .join("");
    };

    const lootHtml = `
      <div class="section">
        <div class="section-head">
          <span class="section-title">Event Loot Pool (${loot.length})</span>
          ${loot.length > 12 ? '<div class="used-controls"><input type="search" id="eventLootFilterInput" class="used-filter" placeholder="Filter loot or enemy..."></div>' : ""}
        </div>
        <div class="card">
          ${
            loot.length
              ? `<table class="data-table"><thead><tr><th>Item</th><th>Dropped By</th><th>Stat</th><th>Rate</th><th>Qty</th></tr></thead><tbody id="eventLootBody">${renderLootRows(loot, "")}</tbody></table>`
              : '<div class="empty-note">No exclusive enemy drops — see event mechanics above.</div>'
          }
        </div>
      </div>
    `;

    el.detailBody.innerHTML = heroHtml + triggerHtml + bossesHtml + lootHtml;
    el.detailBody.scrollTop = 0;

    const lootFilterInput = document.getElementById("eventLootFilterInput");
    if (lootFilterInput) {
      lootFilterInput.addEventListener("input", (e) => {
        const tbody = document.getElementById("eventLootBody");
        if (tbody) tbody.innerHTML = renderLootRows(loot, e.target.value);
      });
    }
  }

  // Modifiers & Reforging Table reference view
  function formatModifierStatsHtml(stats) {
    const labels = {
      dmg: ["DMG", "%", true],
      spd: ["Spd", "%", true],
      crit: ["Crit", "%", true],
      kb: ["KB", "%", true],
      size: ["Size", "%", true],
      vel: ["Vel", "%", true],
      mana: ["Mana", "%", false],
      def: ["DEF", "", true],
      mspd: ["Move Spd", "%", true],
      aspd: ["Melee Spd", "%", true],
      maxMana: ["Max Mana", "", true],
    };
    const parts = [];
    for (const [k, v] of Object.entries(stats || {})) {
      const cfg = labels[k];
      if (!cfg) continue;
      const [lbl, unit, posIsGood] = cfg;
      const good = posIsGood ? v > 0 : v < 0;
      const sign = v > 0 ? "+" : "";
      parts.push(`<span class="mod-delta ${good ? "mod-pos" : "mod-neg"}">${sign}${v}${unit} ${lbl}</span>`);
    }
    return `<div class="mod-stats-cell">${parts.join("")}</div>`;
  }

  function renderModifiersPage(opts = {}) {
    destroyEmbedGraph();
    let activePool = opts.pool || "all";
    let filterText = opts.q || "";
    const tinkerer = npcByName.get("Goblin Tinkerer");

    const poolDefs = [
      ["all", "All"],
      ["accessory", "Accessory"],
      ["melee", "Melee & Tools"],
      ["ranged", "Ranged"],
      ["magic", "Magic & Summon"],
      ["universal", "Universal"],
      ["common", "Common"],
    ];
    const poolCounts = { all: MODIFIERS.length };
    for (const m of MODIFIERS) poolCounts[m.pool] = (poolCounts[m.pool] || 0) + 1;

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite">${tinkerer ? spriteHtml(tinkerer, "Goblin Tinkerer", true) : '<span style="font-size:26px;color:var(--gold);">⚒</span>'}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:var(--gold);">Modifiers &amp; Reforging Table</h1>
            <span class="tag-badge">Goblin Tinkerer</span>
          </div>
          <div class="hero-stats">
            <div class="hero-stat"><span class="hero-stat-lbl">Prefixes</span><span class="hero-stat-val">${MODIFIERS.length}</span></div>
            <div class="hero-stat"><span class="hero-stat-lbl">Reforge Cost</span><span class="hero-stat-val def">⅓ of item value</span></div>
            ${tinkerer ? `<button type="button" class="ov-inline-chip" data-npc="Goblin Tinkerer" style="align-self:center;"><span style="color:var(--npc);">Goblin Tinkerer Guide →</span></button>` : ""}
          </div>
        </div>
      </div>
    `;

    const bisHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Best-in-Slot Modifiers by Class</span></div>
        <div class="mod-bis-grid">
          ${BEST_MODIFIERS.map(
            (b) => `
            <button type="button" class="mod-bis-card" data-mod-pool="${esc(b.pool)}">
              <div class="mod-bis-head">
                <span class="mod-bis-cls" style="color:${b.accent};">${esc(b.label)}</span>
                <span class="mod-bis-alt">Alt: ${esc(b.alt)}</span>
              </div>
              <div class="mod-bis-best">${esc(b.best)}</div>
              <div class="mod-bis-sum">${esc(b.summary)}</div>
              <div class="mod-bis-note">${esc(b.note)}</div>
            </button>
          `
          ).join("")}
        </div>
      </div>
    `;

    const renderRows = (pool, qStr) => {
      const f = qStr.trim().toLowerCase();
      const shown = MODIFIERS.filter((m) => {
        if (pool !== "all" && m.pool !== pool) return false;
        if (!f) return true;
        if (m.name.toLowerCase().includes(f) || m.pool.toLowerCase().includes(f)) return true;
        return Object.keys(m.stats || {}).some((k) => k.toLowerCase().includes(f));
      });
      if (!shown.length) return '<tr><td colspan="5" class="empty-note">No matching modifiers.</td></tr>';
      return shown
        .map((m) => {
          const tierStr = m.tier > 0 ? `+${m.tier}` : String(m.tier);
          const tierCls = m.tier > 0 ? "mod-pos" : m.tier < 0 ? "mod-neg" : "mod-zero";
          const valCls = m.val.startsWith("+") ? "mod-pos" : m.val.startsWith("-") ? "mod-neg" : "mod-zero";
          return `
            <tr>
              <td><strong style="color:${m.bis ? "var(--gold)" : "#fff"};text-shadow:var(--outline);">${esc(m.name)}</strong>${m.bis ? '<span class="mod-bis-tag">BiS</span>' : ""}</td>
              <td><span class="mod-pool-pill">${esc(m.pool)}</span></td>
              <td>${formatModifierStatsHtml(m.stats)}</td>
              <td class="${tierCls}">${tierStr}</td>
              <td class="${valCls}">${esc(m.val)}</td>
            </tr>
          `;
        })
        .join("");
    };

    const tableHtml = `
      <div class="section" id="modTableSection">
        <div class="section-head">
          <span class="section-title">All Reforge Modifiers</span>
          <div class="used-controls">
            <input type="search" id="modFilterInput" class="used-filter" value="${esc(filterText)}" placeholder="Filter prefix or stat...">
          </div>
        </div>
        <div class="card">
          <div class="mod-toolbar">
            <div class="subtabs" id="modPoolTabs" role="tablist" style="flex-wrap:wrap;">
              ${poolDefs
                .map(
                  ([key, lbl]) =>
                    `<button type="button" role="tab" aria-selected="${key === activePool}" class="subtab ${key === activePool ? "active" : ""}" data-mpool="${key}">${lbl} (${poolCounts[key] || 0})</button>`
                )
                .join("")}
            </div>
          </div>
          <table class="data-table">
            <thead>
              <tr><th>Prefix</th><th>Pool</th><th>Stat Modifiers</th><th>Tier</th><th>Value %</th></tr>
            </thead>
            <tbody id="modTableBody">${renderRows(activePool, filterText)}</tbody>
          </table>
        </div>
      </div>
    `;

    el.detailBody.innerHTML = heroHtml + bisHtml + tableHtml;
    el.detailBody.scrollTop = 0;

    const poolTabs = document.getElementById("modPoolTabs");
    const filterInput = document.getElementById("modFilterInput");
    const tbody = document.getElementById("modTableBody");

    const syncTable = () => {
      if (tbody) tbody.innerHTML = renderRows(activePool, filterText);
      if (poolTabs) {
        for (const b of poolTabs.querySelectorAll("[data-mpool]")) {
          const on = b.dataset.mpool === activePool;
          b.classList.toggle("active", on);
          b.setAttribute("aria-selected", String(on));
        }
      }
    };

    if (poolTabs) {
      poolTabs.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-mpool]");
        if (!btn) return;
        activePool = btn.dataset.mpool;
        syncTable();
      });
    }
    if (filterInput) {
      filterInput.addEventListener("input", (e) => {
        filterText = e.target.value;
        syncTable();
      });
    }
    for (const card of el.detailBody.querySelectorAll("[data-mod-pool]")) {
      card.addEventListener("click", () => {
        activePool = card.dataset.modPool;
        filterText = "";
        if (filterInput) filterInput.value = "";
        syncTable();
        const sec = document.getElementById("modTableSection");
        if (sec) sec.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }
  }

  // Buff, Debuff & Flask detail view
  function renderBuffDetail(bf) {
    destroyEmbedGraph();
    const sources = buffSourcesMap.get(bf.name) || [];
    const isDebuff = bf.kind === "Debuff";
    const isFlask = bf.kind === "Flask";
    const accentColor = isDebuff ? "var(--debuff)" : isFlask ? "var(--gold)" : "var(--buff)";
    const badgeCls = isDebuff ? "tag-badge debuff" : "tag-badge buff";

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite ${isDebuff ? "debuff-sprite" : "buff-sprite"}">${spriteHtml(bf, bf.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:${accentColor};">${esc(bf.name)}</h1>
            <span class="${badgeCls}">${esc(bf.kind)}</span>
            ${bf.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          <div class="hero-stats">
            <div class="hero-stat"><span class="hero-stat-lbl">Duration</span><span class="hero-stat-val">${esc(bf.duration)}</span></div>
            <div class="hero-stat"><span class="hero-stat-lbl">Item Sources</span><span class="hero-stat-val def">${sources.length}</span></div>
          </div>
        </div>
      </div>
    `;

    const effectHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Exact Effect &amp; Mechanics</span></div>
        <div class="card overview-card">
          <p class="overview-lead">${highlightNumbersHtml(bf.effect)}</p>
          <div class="overview-grid">
            <div class="ov-row"><div class="ov-lbl">Quick Summary</div><div class="ov-val">${highlightNumbersHtml(bf.shortEffect)}</div></div>
            <div class="ov-row"><div class="ov-lbl">Duration</div><div class="ov-val">${highlightNumbersHtml(bf.duration)}</div></div>
            ${bf.stacking ? `<div class="ov-row"><div class="ov-lbl">Stacking / Notes</div><div class="ov-val">${highlightNumbersHtml(bf.stacking)}</div></div>` : ""}
          </div>
        </div>
      </div>
    `;

    const immunities = (bf.bossImmunities || []).filter((bn) => bossByName.has(bn));
    const immHtml = immunities.length
      ? `
        <div class="section">
          <div class="section-head"><span class="section-title">Notable Boss Immunities (${immunities.length})</span></div>
          <div class="card">
            <div class="npc-chips">
              ${immunities
                .map((bn) => `<button type="button" class="ov-inline-chip" data-boss="${esc(bn)}"><span>${esc(bn)}</span><span class="boss-pill">IMMUNE</span></button>`)
                .join("")}
            </div>
          </div>
        </div>
      `
      : "";

    const renderSourceCards = (list, fText) => {
      const f = fText.trim().toLowerCase();
      const shown = f ? list.filter((it) => it.name.toLowerCase().includes(f)) : list;
      if (!shown.length) return '<div class="empty-note">No matching source items.</div>';
      return shown
        .map(
          (it) => `
          <button type="button" class="used-card" data-open="${esc(it.name)}">
            <span class="sprite-box">${spriteHtml(it)}</span>
            <span class="row-main">
              <div class="row-title ${rarityClass(it.r)}">${esc(it.name)}</div>
              <div class="used-meta">${esc(getQuickHint(it.name) || it.cat)}</div>
            </span>
            ${primaryStatChip(it)}
          </button>
        `
        )
        .join("");
    };

    const sourcesHtml = `
      <div class="section">
        <div class="section-head">
          <span class="section-title">Items That ${isDebuff ? "Inflict" : "Grant"} ${esc(bf.name)} (${sources.length})</span>
          ${sources.length > 12 ? '<div class="used-controls"><input type="search" id="buffSrcFilterInput" class="used-filter" placeholder="Filter items..."></div>' : ""}
        </div>
        ${
          sources.length
            ? `<div class="used-grid" id="buffSrcGrid">${renderSourceCards(sources, "")}</div>`
            : '<div class="card"><div class="empty-note">Applied by world mechanics or enemies.</div></div>'
        }
      </div>
    `;

    el.detailBody.innerHTML = heroHtml + effectHtml + immHtml + sourcesHtml;
    el.detailBody.scrollTop = 0;

    const srcFilter = document.getElementById("buffSrcFilterInput");
    if (srcFilter) {
      srcFilter.addEventListener("input", (e) => {
        const grid = document.getElementById("buffSrcGrid");
        if (grid) grid.innerHTML = renderSourceCards(sources, e.target.value);
      });
    }
  }

  // Biome & Fishing Hub detail view
  function renderFishingHub(bm) {
    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite biome-sprite">${spriteHtml(bm, bm.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:var(--biome);">Fishing &amp; Crates Guide</h1>
            <span class="tag-badge biome">Reference Guide</span>
          </div>
          <div class="hero-stats">
            <div class="hero-stat"><span class="hero-stat-lbl">Crates</span><span class="hero-stat-val def">26 (13 pairs)</span></div>
            <div class="hero-stat"><span class="hero-stat-lbl">Quest Fish</span><span class="hero-stat-val tool">${questFishList.length}</span></div>
            <button type="button" class="ov-inline-chip" data-npc="Angler" style="align-self:center;"><span style="color:var(--npc);">Angler NPC Guide →</span></button>
          </div>
        </div>
      </div>
    `;

    const factorsHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Fishing Power Formula &amp; Modifiers</span></div>
        <div class="card">
          <div class="overview-grid" style="border-top:none;">
            ${(FISHING_GUIDE.powerFactors || [])
              .map(
                (p) => `<div class="ov-row"><div class="ov-lbl">${esc(p.factor)}</div><div class="ov-val">${highlightNumbersHtml(p.effect)}</div></div>`
              )
              .join("")}
          </div>
        </div>
      </div>
    `;

    const crateCell = (name) => {
      const it = byName.get(name);
      return it
        ? `<button type="button" class="tree-link ${rarityClass(it.r)}" data-open="${esc(it.name)}"><span class="sprite-box" style="width:24px;height:24px;">${spriteHtml(it)}</span><span>${esc(it.name)}</span></button>`
        : esc(name);
    };

    const cratesHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">All 26 Fishing Crates (Pre-HM ↔ Hardmode)</span></div>
        <div class="card">
          <table class="data-table">
            <thead><tr><th>Biome</th><th>Pre-Hardmode</th><th>Hardmode</th><th>Key Loot Highlights</th></tr></thead>
            <tbody>
              ${(FISHING_GUIDE.cratePairs || [])
                .map((c) => {
                  const bmMatch = biomeByName.get(c.biome);
                  const bCell = bmMatch
                    ? `<button type="button" class="src-name-btn" style="color:var(--biome);" data-biome="${esc(bmMatch.name)}">${esc(c.biome)}</button>`
                    : esc(c.biome);
                  return `<tr>
                    <td>${bCell}</td>
                    <td>${crateCell(c.pre)}</td>
                    <td>${crateCell(c.hm)}</td>
                    <td style="white-space:normal;color:var(--muted);font-size:12px;">${esc(c.highlights)}</td>
                  </tr>`;
                })
                .join("")}
            </tbody>
          </table>
        </div>
      </div>
    `;

    const milestonesHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Guaranteed Angler Quest Milestones</span></div>
        <div class="card">
          <table class="data-table">
            <thead><tr><th>Milestone</th><th>Reward</th><th>Effect / Note</th></tr></thead>
            <tbody>
              ${(FISHING_GUIDE.anglerMilestones || [])
                .map((m) => `<tr><td class="rate-cell">${esc(m.quests)}</td><td>${crateCell(m.reward)}</td><td style="white-space:normal;color:var(--muted);">${esc(m.note)}</td></tr>`)
                .join("")}
            </tbody>
          </table>
        </div>
      </div>
    `;

    const renderQuestFish = (fText) => {
      const f = fText.trim().toLowerCase();
      const shown = f
        ? questFishList.filter((it) => {
            const qfStr = it.qf ? `${it.qf.biome} ${it.qf.depth} ${it.qf.liquid}` : "";
            const hmHit =
              f === "hm" || ("hardmode".startsWith(f) && f.length >= 3)
                ? !!it.hm
                : f === "pre" || f === "pre-hm" || f === "prehm" || f === "pre-hardmode" || f === "prehardmode"
                  ? !it.hm
                  : false;
            return (
              it.name.toLowerCase().includes(f) ||
              qfStr.toLowerCase().includes(f) ||
              hmHit ||
              (it.src || []).join(" ").toLowerCase().includes(f)
            );
          })
        : questFishList;
      if (!shown.length) return '<div class="empty-note">No matching quest fish.</div>';
      return shown
        .map((it) => {
          const loc = it.qf
            ? `${it.qf.biome} · ${it.qf.depth}${it.qf.liquid && it.qf.liquid !== "Water" ? " · " + it.qf.liquid : ""}`
            : "Angler Daily Quest Fish";
          return `
          <button type="button" class="used-card" data-open="${esc(it.name)}">
            <span class="sprite-box">${spriteHtml(it)}</span>
            <span class="row-main">
              <div class="row-title ${rarityClass(it.r)}">${esc(it.name)}${it.hm ? ' <span class="tag-badge hm">HM</span>' : ""}</div>
              <div class="used-meta">${esc(loc)}</div>
            </span>
          </button>
        `;
        })
        .join("");
    };

    const qfishHtml = `
      <div class="section">
        <div class="section-head">
          <span class="section-title">All Angler Quest Fish (${questFishList.length})</span>
          <div class="used-controls"><input type="search" id="questFishFilterInput" class="used-filter" placeholder="Filter quest fish..."></div>
        </div>
        <div class="used-grid" id="questFishGrid">${renderQuestFish("")}</div>
      </div>
    `;

    el.detailBody.innerHTML = heroHtml + factorsHtml + cratesHtml + milestonesHtml + qfishHtml;
    el.detailBody.scrollTop = 0;

    const qfInput = document.getElementById("questFishFilterInput");
    if (qfInput) {
      qfInput.addEventListener("input", (e) => {
        const grid = document.getElementById("questFishGrid");
        if (grid) grid.innerHTML = renderQuestFish(e.target.value);
      });
    }
  }

  function renderBiomeDetail(bm) {
    destroyEmbedGraph();
    if (bm.isFishingHub) {
      renderFishingHub(bm);
      return;
    }
    const happy = biomeHappyNpcsMap.get(bm.name) || { love: [], like: [] };
    const drops = biomeDropsMap.get(bm.name) || [];
    const bosses = (bm.bosses || []).map((bn) => bossByName.get(bn)).filter(Boolean);

    const statChips = [];
    if (bm.pylon) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Pylon</span><span class="hero-stat-val def">${esc(bm.pylon)}</span></div>`);
    if (bm.biomeKey) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Biome Key</span><span class="hero-stat-val dmg">${esc(bm.biomeKey)}</span></div>`);
    if (drops.length) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Biome Drops</span><span class="hero-stat-val">${drops.length}</span></div>`);

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite biome-sprite">${spriteHtml(bm, bm.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:var(--biome);">${esc(bm.name)}</h1>
            <span class="tag-badge biome">${esc(bm.tier)}</span>
            ${bm.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          ${statChips.length ? `<div class="hero-stats">${statChips.join("")}</div>` : ""}
        </div>
      </div>
    `;

    const itemChip = (name) => {
      const it = byName.get(name);
      return it
        ? `<button type="button" class="ov-inline-chip" data-open="${esc(it.name)}"><span class="sprite-box" style="width:20px;height:20px;">${spriteHtml(it)}</span><span class="${rarityClass(it.r)}">${esc(it.name)}</span></button>`
        : `<span class="ov-inline-chip">${esc(name)}</span>`;
    };

    const overviewRows = [];
    if (bm.pylon) overviewRows.push(`<div class="ov-row"><div class="ov-lbl">Pylon</div><div class="ov-val">${itemChip(bm.pylon)}</div></div>`);
    if (bm.biomeKey) {
      overviewRows.push(
        `<div class="ov-row"><div class="ov-lbl">Biome Chest</div><div class="ov-val">${itemChip(bm.biomeKey)}${bm.biomeWeapon ? `<span style="color:var(--muted);">→</span>${itemChip(bm.biomeWeapon)}` : ""}</div></div>`
      );
    }
    if (bm.ores?.length) {
      overviewRows.push(`<div class="ov-row"><div class="ov-lbl">Ores &amp; Resources</div><div class="ov-val">${bm.ores.map(itemChip).join("")}</div></div>`);
    }
    if (bm.chests?.length) {
      overviewRows.push(
        `<div class="ov-row"><div class="ov-lbl">Chests &amp; Loot</div><div class="ov-val" style="flex-direction:column;align-items:flex-start;gap:4px;">${bm.chests.map((c) => `<div>• ${esc(c)}</div>`).join("")}</div></div>`
      );
    }

    const overviewHtml = `
      <div class="section">
        <div class="section-head">
          <span class="section-title">Biome Overview &amp; Key Loot</span>
          ${bm.name === "Aether (Shimmer)" ? '<button type="button" class="text-btn" data-ref-guide="shimmer" style="color:var(--shimmer);">Open Shimmer Encyclopedia →</button>' : ""}
        </div>
        <div class="card overview-card">
          ${bm.notes ? `<p class="overview-lead">${highlightNumbersHtml(bm.notes)}</p>` : ""}
          ${overviewRows.length ? `<div class="overview-grid">${overviewRows.join("")}</div>` : ""}
        </div>
      </div>
    `;

    const happyHtml =
      happy.love.length || happy.like.length
        ? `
          <div class="section">
            <div class="section-head"><span class="section-title">Happy Town NPCs (Pylon Housing)</span></div>
            <div class="card">
              <div style="display:flex;flex-direction:column;gap:8px;">
                ${
                  happy.love.length
                    ? `<div class="pref-row"><span class="pref-tier love">Loves</span>${happy.love.map((n) => `<button type="button" class="ov-inline-chip" data-npc="${esc(n.name)}" style="color:var(--npc);">${esc(n.name)}</button>`).join("")}</div>`
                    : ""
                }
                ${
                  happy.like.length
                    ? `<div class="pref-row"><span class="pref-tier like">Likes</span>${happy.like.map((n) => `<button type="button" class="ov-inline-chip" data-npc="${esc(n.name)}" style="color:var(--npc);">${esc(n.name)}</button>`).join("")}</div>`
                    : ""
                }
              </div>
            </div>
          </div>
        `
        : "";

    const fishingHtml =
      bm.crates?.length || bm.catches?.length
        ? `
          <div class="section">
            <div class="section-head">
              <span class="section-title">Fishing &amp; Crates</span>
              <button type="button" class="text-btn" data-biome="Fishing & Crates">Full Fishing &amp; Crates Guide →</button>
            </div>
            <div class="card">
              <div class="overview-grid" style="border-top:none;">
                ${bm.crates?.length ? `<div class="ov-row"><div class="ov-lbl">Biome Crates</div><div class="ov-val">${bm.crates.map(itemChip).join("")}</div></div>` : ""}
                ${bm.catches?.length ? `<div class="ov-row"><div class="ov-lbl">Notable Catches</div><div class="ov-val">${bm.catches.map(itemChip).join("")}</div></div>` : ""}
              </div>
            </div>
          </div>
        `
        : "";

    const bossesHtml = bosses.length
      ? `
        <div class="section">
          <div class="section-head"><span class="section-title">Biome Bosses (${bosses.length})</span></div>
          <div class="card">
            <div class="ing-list">
              ${bosses
                .map(
                  (b) => `
                <button type="button" class="ing-row" data-boss="${esc(b.name)}">
                  <span class="ing-left">
                    <span class="sprite-box">${spriteHtml(b)}</span>
                    <span class="ing-name" style="color:var(--boss);">${esc(b.name)}</span>
                    <span class="boss-pill">BOSS</span>
                  </span>
                  <span class="ing-hint">${b.hp ? `${esc(b.hp.split(" / ")[0])} HP` : esc(b.tier)}</span>
                </button>
              `
                )
                .join("")}
            </div>
          </div>
        </div>
      `
      : "";

    const renderDropRows = (list, fText) => {
      const f = fText.trim().toLowerCase();
      const shown = f
        ? list.filter((d) => d.item.name.toLowerCase().includes(f) || (d.src && d.src.toLowerCase().includes(f)))
        : list;
      if (!shown.length) return '<tr><td colspan="5" class="empty-note">No matching biome drops.</td></tr>';
      return shown
        .map((d) => {
          const bMatch = d.src ? bossByAlias.get(d.src.toLowerCase()) : null;
          const enMatch = !bMatch && d.src ? resolveEnemyByName(d.src) : null;
          const srcCell = bMatch
            ? `<button type="button" class="src-name-btn" data-boss="${esc(bMatch.name)}">${esc(d.src)}</button> <span class="boss-pill">BOSS</span>`
            : enMatch
            ? `<button type="button" class="src-name-btn" style="color:var(--enemy);" data-enemy="${esc(enMatch.name)}">${esc(d.src)}</button>`
            : esc(d.src || bm.name);
          return `<tr>
            <td><button type="button" class="tree-link ${rarityClass(d.item.r)}" data-open="${esc(d.item.name)}"><span class="sprite-box">${spriteHtml(d.item)}</span><span>${esc(d.item.name)}</span></button>${d.note ? `<span class="note-inline">${esc(d.note)}</span>` : ""}</td>
            <td>${srcCell}</td>
            <td>${primaryStatChip(d.item) || "—"}</td>
            <td class="rate-cell">${esc(d.rate || "—")}</td>
            <td>${esc(d.qty || "1")}</td>
          </tr>`;
        })
        .join("");
    };

    const dropsHtml = drops.length
      ? `
        <div class="section">
          <div class="section-head">
            <span class="section-title">Biome Enemy Drops (${drops.length})</span>
            ${drops.length > 12 ? '<div class="used-controls"><input type="search" id="biomeDropFilterInput" class="used-filter" placeholder="Filter drop or enemy..."></div>' : ""}
          </div>
          <div class="card">
            <table class="data-table"><thead><tr><th>Item</th><th>Dropped By</th><th>Stat</th><th>Rate</th><th>Qty</th></tr></thead><tbody id="biomeDropBody">${renderDropRows(drops, "")}</tbody></table>
          </div>
        </div>
      `
      : "";

    el.detailBody.innerHTML = heroHtml + overviewHtml + happyHtml + fishingHtml + bossesHtml + dropsHtml;
    el.detailBody.scrollTop = 0;

    const dropInput = document.getElementById("biomeDropFilterInput");
    if (dropInput) {
      dropInput.addEventListener("input", (e) => {
        const tbody = document.getElementById("biomeDropBody");
        if (tbody) tbody.innerHTML = renderDropRows(drops, e.target.value);
      });
    }
  }

  // Enemy / Bestiary detail view
  function renderEnemyDetail(en) {
    destroyEmbedGraph();
    const drops = enemyDropsMap.get(en.name) || [];
    const isCritter = en.kind === "Critter";
    const isMiniBoss = en.kind === "Mini-Boss";
    const statChips = [];
    if (en.hp) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">HP (Classic/Exp/Mst)</span><span class="hero-stat-val hp">${esc(en.hp)}</span></div>`);
    if (en.dmg && en.dmg !== "0") statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Damage</span><span class="hero-stat-val dmg">${esc(en.dmg)}</span></div>`);
    if (en.def && en.def !== "0") statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Defense</span><span class="hero-stat-val def">${esc(en.def)}</span></div>`);
    if (en.kb && en.kb !== "0%") statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">KB Resist</span><span class="hero-stat-val">${esc(en.kb)}</span></div>`);
    if (en.bait) statChips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Bait Power</span><span class="hero-stat-val tool">${esc(en.bait)}</span></div>`);

    const titleColor = isCritter ? "var(--npc)" : isMiniBoss ? "var(--boss)" : "var(--enemy)";
    const spriteCls = isCritter ? "hero-sprite npc-sprite" : isMiniBoss ? "hero-sprite boss-sprite" : "hero-sprite enemy-sprite";
    const tagCls = isCritter ? "tag-badge npc" : isMiniBoss ? "tag-badge boss" : "tag-badge enemy";

    const heroHtml = `
      <div class="hero">
        <div class="${spriteCls}">${spriteHtml(en, en.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:${titleColor};">${esc(en.name)}</h1>
            <span class="${tagCls}">${esc(en.kind || "Enemy")}</span>
            ${en.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          <div class="hero-stats">${statChips.join("")}</div>
        </div>
      </div>
    `;

    const evMatch = en.env ? findEventForEnv(en.env) : null;
    const bmMatch = !evMatch && en.env ? findBiomeForEnv(en.env) : null;
    const locValHtml = evMatch
      ? `<button type="button" class="src-name-btn" style="color:var(--event);" data-event="${esc(evMatch.name)}">${esc(en.env)} →</button>`
      : bmMatch
      ? `<button type="button" class="src-name-btn" style="color:var(--biome);" data-biome="${esc(bmMatch.name)}">${esc(en.env)} →</button>`
      : esc(en.env || "Various");

    const bannerItem = en.banner ? byName.get(en.banner) : null;
    const bannerRowHtml = bannerItem
      ? `<div style="margin-top:10px;"><button type="button" class="ing-row" data-open="${esc(bannerItem.name)}"><span class="ing-left"><span class="sprite-box">${spriteHtml(bannerItem)}</span><span class="ing-name ${rarityClass(bannerItem.r)}">${esc(bannerItem.name)}</span></span><span class="ing-hint">50 kills · +50% DMG / -25% DMG taken vs ${esc(en.name)}</span></button></div>`
      : "";

    const critterItemObj = en.critterItem ? byName.get(en.critterItem) : null;
    const critterRowHtml = critterItemObj
      ? `<div style="margin-top:10px;"><button type="button" class="ing-row" data-open="${esc(critterItemObj.name)}"><span class="ing-left"><span class="sprite-box">${spriteHtml(critterItemObj)}</span><span class="ing-name ${rarityClass(critterItemObj.r)}">${esc(critterItemObj.name)}</span></span><span class="ing-hint">Catch with Bug Net${critterItemObj.sell ? ` · Sells for ${critterItemObj.sell}` : ""}</span></button></div>`
      : "";

    const whereHtml = `
      <div class="section">
        <div class="section-head"><span class="section-title">Where to Find &amp; Spawn Info</span></div>
        <div class="card">
          <div class="cond-grid" style="margin-bottom:${en.note || bannerRowHtml || critterRowHtml ? "10px" : "0"};">
            <div class="cond-box"><div class="cond-lbl">Biome / Event</div><div class="cond-val">${locValHtml}</div></div>
            <div class="cond-box"><div class="cond-lbl">Progression</div><div class="cond-val">${en.hm ? "Hardmode" : "Pre-Hardmode"}</div></div>
          </div>
          ${en.note ? `<ul class="spawn-list"><li>${highlightNumbersHtml(en.note)}</li></ul>` : ""}
          ${bannerRowHtml}
          ${critterRowHtml}
        </div>
      </div>
    `;

    const dropsHtml = isCritter && !drops.length
      ? ""
      : `
      <div class="section">
        <div class="section-head"><span class="section-title">Drops (${drops.length})</span></div>
        <div class="card">
          ${
            drops.length
              ? `<table class="data-table"><thead><tr><th>Item</th><th>Stat</th><th>Rate</th><th>Qty</th></tr></thead><tbody>
                  ${drops
                    .map(
                      (d) => `<tr>
                      <td><button type="button" class="tree-link ${rarityClass(d.item.r)}" data-open="${esc(d.item.name)}"><span class="sprite-box">${spriteHtml(d.item)}</span><span>${esc(d.item.name)}</span></button>${d.mode ? ` <span class="tag-badge ${d.mode.toLowerCase()}">${esc(d.mode)}</span>` : ""}${d.note ? `<span class="note-inline">${esc(d.note)}</span>` : ""}</td>
                      <td>${primaryStatChip(d.item) || "—"}</td>
                      <td class="rate-cell">${esc(d.rate)}</td>
                      <td>${esc(d.qty)}</td>
                    </tr>`
                    )
                    .join("")}
                </tbody></table>`
              : '<div class="empty-note">No direct item drops listed.</div>'
          }
        </div>
      </div>
    `;

    el.detailBody.innerHTML = heroHtml + whereHtml + dropsHtml;
    el.detailBody.scrollTop = 0;
  }

  // Wings, Hooks & Mounts Comparison Table
  function renderMobilityPage(opts = {}) {
    destroyEmbedGraph();
    let activeTab = ["wings", "hooks", "mounts"].includes(opts.tab) ? opts.tab : "wings";
    let filterText = opts.q || "";
    let sortKey = activeTab === "wings" ? "height" : activeTab === "hooks" ? "reach" : "speed";
    let sortDir = -1;

    const wings = MOBILITY.wings || [];
    const hooks = MOBILITY.hooks || [];
    const mounts = MOBILITY.mounts || [];
    const heroItem = byName.get("Celestial Starboard");

    const topPicks = {
      wings: [
        { stage: "Pre-HM", item: "Fledgling Wings", stat: "0.42s · 18 tiles", note: "Only Pre-HM wings; negates all fall damage." },
        { stage: "Early HM", item: "Frozen Wings", stat: "2.67s · 81 tiles · 38 mph", note: "Tied with Harpy/Flame/Butterfly/Bat/Bee Wings." },
        { stage: "Post-Plantera / Golem", item: "Fishron Wings", stat: "3.0s · 143 tiles · 41 mph", note: "Empress Wings (3× ascent) & Betsy's Wings (51 mph hover) are top alternatives." },
        { stage: "Endgame BiS", item: "Celestial Starboard", stat: "3.0s · 151 tiles · 56 mph Hover", note: "Best overall wings in Terraria (Expert Moon Lord)." },
      ],
      hooks: [
        { stage: "Pre-HM", item: "Ivy Whip", stat: "24.4 tiles · 3 hooks", note: "Easy early craft; Web Slinger has 8 hooks." },
        { stage: "Early HM", item: "Hook of Dissonance", stat: "30 tiles · Instant Teleport", note: "Best boss-dodging grapple (Queen Slime)." },
        { stage: "Utility / Builder", item: "Static Hook", stat: "37.5 tiles · Longest Reach", note: "Winch Up/Down and freeze anywhere in midair." },
        { stage: "Endgame BiS", item: "Lunar Hook", stat: "34.4 tiles · 4 hooks · Vel 18", note: "Fastest 4-hook grapple in the game." },
      ],
      mounts: [
        { stage: "Pre-HM", item: "Slimy Saddle", stat: "Fast Fall + Boss Bounce", note: "Essential for rapid vertical dodging (King Slime)." },
        { stage: "Early HM", item: "Gelatinous Pillion", stat: "41 mph · Short Flight + Bounce", note: "Upgraded Slimy Saddle with wing flight (Queen Slime)." },
        { stage: "Infinite Flight BiS", item: "Witch's Broom", stat: "46 mph · Infinite Flight", note: "Fits through doors & works in water (Expert Mourning Wood)." },
        { stage: "Speed / Water BiS", item: "Shrimpy Truffle", stat: "82 mph + 15% DMG in Water", note: "Fastest combat mount in rain/bubbles or <50% HP." },
      ],
    };

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite">${heroItem ? spriteHtml(heroItem, heroItem.name, true) : '<span style="font-size:24px;color:var(--accent);">✦</span>'}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name" style="color:var(--accent);">Wings, Hooks &amp; Mounts Comparison</h1>
            <span class="tag-badge">Mobility Reference</span>
          </div>
          <div class="hero-stats">
            <div class="hero-stat"><span class="hero-stat-lbl">Wings</span><span class="hero-stat-val def">${wings.length}</span></div>
            <div class="hero-stat"><span class="hero-stat-lbl">Hooks</span><span class="hero-stat-val tool">${hooks.length}</span></div>
            <div class="hero-stat"><span class="hero-stat-lbl">Mounts</span><span class="hero-stat-val dmg">${mounts.length}</span></div>
          </div>
        </div>
      </div>
    `;

    const renderBody = () => {
      const picks = topPicks[activeTab] || [];
      const picksHtml = `
        <div class="section">
          <div class="section-head"><span class="section-title">Top ${activeTab === "wings" ? "Wings" : activeTab === "hooks" ? "Grappling Hooks" : "Mounts"} by Progression</span></div>
          <div class="mod-bis-grid">
            ${picks
              .map((p) => {
                const it = byName.get(p.item);
                return `
                  <button type="button" class="mod-bis-card" data-open="${esc(p.item)}">
                    <div class="mod-bis-head">
                      <span class="mod-bis-cls" style="color:var(--accent);">${esc(p.stage)}</span>
                    </div>
                    <div class="mod-bis-best" style="display:flex;align-items:center;gap:8px;font-size:15px;">
                      <span class="sprite-box" style="width:26px;height:26px;">${spriteHtml(it, p.item)}</span>
                      <span class="${it ? rarityClass(it.r) : ""}">${esc(p.item)}</span>
                    </div>
                    <div class="mod-bis-sum">${esc(p.stat)}</div>
                    <div class="mod-bis-note">${esc(p.note)}</div>
                  </button>
                `;
              })
              .join("")}
          </div>
        </div>
      `;

      const f = filterText.trim().toLowerCase();
      const rawList = activeTab === "wings" ? wings : activeTab === "hooks" ? hooks : mounts;
      const filtered = rawList.filter((x) => {
        if (!f) return true;
        return (
          x.name.toLowerCase().includes(f) ||
          (x.tier && x.tier.toLowerCase().includes(f)) ||
          (x.special && x.special.toLowerCase().includes(f)) ||
          (x.flight && x.flight.toLowerCase().includes(f)) ||
          (x.mode && x.mode.toLowerCase().includes(f))
        );
      });

      const sorted = [...filtered].sort((a, b) => {
        if (sortKey === "name") return sortDir * a.name.localeCompare(b.name);
        const av = Number(a[sortKey] ?? 0);
        const bv = Number(b[sortKey] ?? 0);
        if (av !== bv) return sortDir * (av - bv);
        return a.name.localeCompare(b.name);
      });

      const thBtn = (key, label) => {
        const act = sortKey === key;
        const arrow = act ? (sortDir < 0 ? "↓" : "↑") : "↕";
        return `<button type="button" class="th-sort ${act ? "active" : ""}" data-msort="${key}">${label}<span>${arrow}</span></button>`;
      };

      let theadHtml = "";
      let rowsHtml = "";
      if (activeTab === "wings") {
        theadHtml = `<tr><th>${thBtn("name", "Wing")}</th><th>Tier</th><th>${thBtn("time", "Flight")}</th><th>${thBtn("height", "Height")}</th><th>${thBtn("hSpeed", "H-Speed")}</th><th>Hover / Special</th></tr>`;
        rowsHtml = sorted.length
          ? sorted
              .map((w) => {
                const it = byName.get(w.name);
                return `<tr>
                  <td><button type="button" class="tree-link ${it ? rarityClass(it.r) : ""}" data-open="${esc(w.name)}"><span class="sprite-box" style="width:26px;height:26px;">${spriteHtml(it, w.name)}</span><span>${esc(w.name)}</span></button></td>
                  <td><span class="mod-pool-pill">${esc(w.tier)}</span></td>
                  <td class="rate-cell">${w.time}s</td>
                  <td class="mod-pos">${w.height} tiles</td>
                  <td style="font-family:var(--mono);font-weight:700;">${w.hSpeed} mph</td>
                  <td style="white-space:normal;color:var(--muted);font-size:12px;">${w.hover ? '<span class="mob-badge-inf" style="margin-right:5px;">Hover</span>' : ""}${esc(w.special)}</td>
                </tr>`;
              })
              .join("")
          : '<tr><td colspan="6" class="empty-note">No matching wings.</td></tr>';
      } else if (activeTab === "hooks") {
        theadHtml = `<tr><th>${thBtn("name", "Hook")}</th><th>Tier</th><th>${thBtn("reach", "Reach")}</th><th>${thBtn("hooks", "Hooks")}</th><th>${thBtn("vel", "Velocity")}</th><th>Mode &amp; Special</th></tr>`;
        rowsHtml = sorted.length
          ? sorted
              .map((h) => {
                const it = byName.get(h.name);
                return `<tr>
                  <td><button type="button" class="tree-link ${it ? rarityClass(it.r) : ""}" data-open="${esc(h.name)}"><span class="sprite-box" style="width:26px;height:26px;">${spriteHtml(it, h.name)}</span><span>${esc(h.name)}</span></button></td>
                  <td><span class="mod-pool-pill">${esc(h.tier)}</span></td>
                  <td class="mod-pos">${h.reach} tiles</td>
                  <td class="rate-cell">${h.hooks}×</td>
                  <td style="font-family:var(--mono);font-weight:700;">${h.vel}</td>
                  <td style="white-space:normal;color:var(--muted);font-size:12px;"><span class="mod-pool-pill" style="margin-right:5px;">${esc(h.mode)}</span>${esc(h.special)}</td>
                </tr>`;
              })
              .join("")
          : '<tr><td colspan="6" class="empty-note">No matching hooks.</td></tr>';
      } else {
        theadHtml = `<tr><th>${thBtn("name", "Mount Item")}</th><th>Tier</th><th>${thBtn("speed", "Top Speed")}</th><th>Flight / Swim</th><th>Special &amp; Notes</th></tr>`;
        rowsHtml = sorted.length
          ? sorted
              .map((m) => {
                const it = byName.get(m.name);
                const flightBadge =
                  m.flight === "Infinite"
                    ? '<span class="mob-badge-inf">Infinite Flight</span>'
                    : m.flight === "None"
                    ? '<span class="mod-zero">Ground</span>'
                    : `<span class="mod-pool-pill">${esc(m.flight)}</span>`;
                return `<tr>
                  <td><button type="button" class="tree-link ${it ? rarityClass(it.r) : ""}" data-open="${esc(m.name)}"><span class="sprite-box" style="width:26px;height:26px;">${spriteHtml(it, m.name)}</span><span>${esc(m.name)}</span></button></td>
                  <td><span class="mod-pool-pill">${esc(m.tier)}</span></td>
                  <td class="mod-pos">${m.speed} mph</td>
                  <td>${flightBadge}</td>
                  <td style="white-space:normal;color:var(--muted);font-size:12px;">${esc(m.special)}</td>
                </tr>`;
              })
              .join("")
          : '<tr><td colspan="5" class="empty-note">No matching mounts.</td></tr>';
      }

      const tableHtml = `
        <div class="section">
          <div class="section-head">
            <span class="section-title">Comparison Table (${sorted.length})</span>
            <div class="used-controls">
              <input type="search" id="mobFilterInput" class="used-filter" value="${esc(filterText)}" placeholder="Filter name, tier, hover...">
            </div>
          </div>
          <div class="card">
            <div class="mod-toolbar">
              <div class="subtabs" id="mobTabs" role="tablist">
                <button type="button" role="tab" aria-selected="${activeTab === "wings"}" class="subtab ${activeTab === "wings" ? "active" : ""}" data-mobtab="wings">Wings (${wings.length})</button>
                <button type="button" role="tab" aria-selected="${activeTab === "hooks"}" class="subtab ${activeTab === "hooks" ? "active" : ""}" data-mobtab="hooks">Hooks (${hooks.length})</button>
                <button type="button" role="tab" aria-selected="${activeTab === "mounts"}" class="subtab ${activeTab === "mounts" ? "active" : ""}" data-mobtab="mounts">Mounts (${mounts.length})</button>
              </div>
            </div>
            <table class="data-table">
              <thead>${theadHtml}</thead>
              <tbody>${rowsHtml}</tbody>
            </table>
          </div>
        </div>
      `;

      el.detailBody.innerHTML = heroHtml + picksHtml + tableHtml;

      const tabsEl = document.getElementById("mobTabs");
      if (tabsEl) {
        tabsEl.addEventListener("click", (e) => {
          const btn = e.target.closest("[data-mobtab]");
          if (!btn) return;
          activeTab = btn.dataset.mobtab;
          sortKey = activeTab === "wings" ? "height" : activeTab === "hooks" ? "reach" : "speed";
          sortDir = -1;
          filterText = "";
          history.replaceState(null, "", `#ref=mobility&tab=${encodeURIComponent(activeTab)}`);
          renderBody();
        });
      }

      const fInput = document.getElementById("mobFilterInput");
      if (fInput) {
        fInput.addEventListener("input", (e) => {
          filterText = e.target.value;
          const pos = e.target.selectionStart;
          renderBody();
          const nextInput = document.getElementById("mobFilterInput");
          if (nextInput) {
            nextInput.focus();
            if (pos !== null) nextInput.setSelectionRange(pos, pos);
          }
        });
      }

      for (const btn of el.detailBody.querySelectorAll("[data-msort]")) {
        btn.addEventListener("click", () => {
          const k = btn.dataset.msort;
          if (sortKey === k) sortDir *= -1;
          else {
            sortKey = k;
            sortDir = k === "name" ? 1 : -1;
          }
          renderBody();
        });
      }
    };

    renderBody();
    el.detailBody.scrollTop = 0;
  }

  // Item detail view helpers
  function describeItemRole(item) {
    const tier = item.hm ? "Hardmode" : "Pre-HM";
    const st = item.st || {};
    const name = item.name;
    const srcText = (item.src || []).join(" ").toLowerCase();

    if (item.cat === "weapons") return `${tier} ${st.cls || ""} weapon`.replace(/\s+/g, " ").trim();
    if (item.cat === "armor") return `${tier} ${st.slot ? st.slot + " " : ""}armor${item.set ? ` (${item.set})` : ""}`;
    if (item.cat === "accessories") {
      if (/\bwings\b/i.test(name)) return `${tier} Wings accessory`;
      if (/\bshield\b/i.test(name)) return `${tier} Shield accessory`;
      if (/\bboots\b/i.test(name)) return `${tier} Boots accessory`;
      return `${tier} accessory`;
    }
    if (item.cat === "tools") {
      const roles = [];
      if (st.pick) roles.push("pickaxe");
      if (st.axe) roles.push("axe");
      if (st.hammer) roles.push("hammer");
      if (st.fish || /\bfishing\s+(?:pole|rod)\b|caster/i.test(name)) roles.push("fishing rod");
      if (roles.length) return `${tier} ${roles.join(" / ")}`;
      if (/rod of (?:discord|harmony)/i.test(name)) return `${tier} teleportation tool`;
      if (/hook|slinger|hand|grasp/i.test(name)) return `${tier} grappling hook`;
      return `${tier} utility tool`;
    }
    if (item.cat === "stations") {
      const count = (stationRecipes.get(name) || []).length;
      return count ? `${tier} crafting station (${count.toLocaleString()} recipe${count === 1 ? "" : "s"})` : `${tier} crafting station`;
    }
    if (item.cat === "summons") {
      if (summonToBosses.has(name) || summonToEvents.has(name)) return `${tier} boss / event summon`;
      if (/cart/i.test(name)) return `${tier} minecart`;
      return `${tier} pet / mount / event summon`;
    }
    if (item.cat === "potions") {
      if (st.hp && st.mp) return `${tier} restoration potion`;
      if (st.hp) return `${tier} healing potion`;
      if (st.mp) return `${tier} mana potion`;
      return `${tier} buff potion / food`;
    }
    if (item.cat === "ammo") return st.bait ? `${tier} bait (${st.bait}% power)` : `${tier} ammunition`;
    if (item.cat === "vanity") {
      if (name.includes("Music Box")) return "Music Box accessory / furniture";
      if (/\bdye\b/i.test(name)) return "Armor / accessory dye";
      return `${tier} vanity item`;
    }
    if (item.cat === "materials") {
      if (srcText.includes("bug net")) return `${tier} critter / crafting material`;
      if (/\bbar$/i.test(name)) return `${tier} metal bar (crafting material)`;
      if (/\bore$/i.test(name)) return `${tier} ore (crafting material)`;
      return `${tier} crafting material`;
    }
    if (item.cat === "blocks") {
      if (/chest|safe|piggy|vault|void bag/i.test(name)) return "Storage item";
      if (/grave|tombstone|headstone|obelisk/i.test(name)) return "Tombstone marker";
      if (/\bwall$/i.test(name)) return "Background wall";
      if (/\bplatform$/i.test(name)) return "Platform";
      return `${tier} placeable block / furniture`;
    }
    if (srcText.includes("angler's active daily quest")) return "Angler quest fish";
    if (/\bkey$/i.test(name) && srcText.includes("biome chest")) return "Hardmode Dungeon biome key";
    if (/crate|treasure bag/i.test(name)) return `${tier} grab bag / crate`;
    return `${tier} miscellaneous item`;
  }

  function summarizeItemStatsForLead(item) {
    const st = item.st || {};
    const parts = [];
    if (st.dmg !== undefined) parts.push(`${st.dmg} dmg`);
    if (st.crit !== undefined && st.crit > 4) parts.push(`${st.crit}% crit`);
    if (st.spd !== undefined && item.cat === "weapons") parts.push(useTimeLabel(st.spd).toLowerCase());
    if (st.auto && item.cat === "weapons") parts.push("autoswing");
    if (st.def !== undefined) parts.push(`${st.def} DEF`);
    if (st.pick) parts.push(`${st.pick} pickaxe power`);
    if (st.axe) parts.push(`${st.axe} axe power`);
    if (st.hammer) parts.push(`${st.hammer} hammer power`);
    if (st.fish) parts.push(`${st.fish} fishing power`);
    if (st.hp) parts.push(`+${st.hp} HP`);
    if (st.mp) parts.push(`+${st.mp} MP`);
    if (!parts.length && item.fx && item.fx.length) parts.push(item.fx[0]);
    return parts.slice(0, 3).join(", ");
  }

  function renderItemOverview(item) {
    const role = describeItemRole(item);
    const statSummary = summarizeItemStatsForLead(item);
    const std = standardRecipes(item);
    const shim = shimmerRecipes(item);
    const benchNames = [];
    for (const r of std) if (!benchNames.includes(r.st)) benchNames.push(r.st);

    const roleWithStat = statSummary ? `${role} (${statSummary})` : role;
    const howClauses = [];
    if (benchNames.length) {
      const benchStr = benchNames.join(" or ");
      howClauses.push(benchStr === "By Hand" ? "Crafted By Hand (no bench needed)" : `Crafted at ${benchStr}`);
    }
    if (item.buy) {
      const npcStr = item.buy.npcs?.length ? item.buy.npcs.join(" / ") : "NPC vendor";
      howClauses.push(`${benchNames.length ? "or bought" : "bought"} from ${npcStr}${item.buy.cost ? ` for ${item.buy.cost}` : ""}`);
    }
    if (item.drops?.length) {
      const topDrops = item.drops.slice(0, 2).map((d) => `${d.src}${d.rate ? ` (${d.rate})` : ""}`).join(" / ");
      const more = item.drops.length > 2 ? ` +${item.drops.length - 2} more` : "";
      howClauses.push(`${howClauses.length ? "or dropped" : "dropped"} by ${topDrops}${more}`);
    }
    if (item.loot?.length) {
      const topLoot = item.loot.slice(0, 2).map((l) => l.src).join(" / ");
      const more = item.loot.length > 2 ? ` +${item.loot.length - 2} more` : "";
      howClauses.push(`${howClauses.length ? "or found" : "found"} in ${topLoot}${more}`);
    }
    if (shim.length) {
      const shimIn = shim.map((r) => r.ings.map(([n]) => n).join(" + ")).join(" / ");
      howClauses.push(`${howClauses.length ? "or Shimmered" : "transmuted via Shimmer"} from ${shimIn}`);
    }
    if (!howClauses.length && item.src?.length) howClauses.push(item.src[0].replace(/\.$/, ""));

    let leadText = `${roleWithStat}.`;
    if (howClauses.length) {
      const joined = howClauses.join(", ");
      leadText = benchNames.length
        ? `${roleWithStat}. ${joined.charAt(0).toUpperCase() + joined.slice(1)}.`
        : `${roleWithStat}. Not craftable at a bench — ${joined.charAt(0).toLowerCase() + joined.slice(1)}.`;
    }

    let benchValHtml = "";
    if (benchNames.length) {
      const chips = [];
      for (const stName of benchNames) {
        if (stName === "By Hand") {
          chips.push('<span class="ov-inline-chip">By Hand (no bench needed)</span>');
          continue;
        }
        const resolved = resolveStationItems(stName);
        const conds = extractStationConditions(stName);
        if (resolved.length) {
          for (const b of resolved) {
            chips.push(`<button type="button" class="ov-inline-chip bench" data-open="${esc(b.name)}"><span class="sprite-box" style="width:20px;height:20px;">${spriteHtml(b)}</span><span>${esc(b.name)}</span></button>`);
          }
          for (const c of conds) {
            chips.push(`<span class="ov-inline-chip">+ ${esc(c)}</span>`);
          }
        } else {
          chips.push(`<span class="ov-inline-chip bench">${esc(stName)}</span>`);
        }
      }
      if (shim.length) chips.push('<span class="ov-inline-chip sh">✦ Shimmer</span>');
      benchValHtml = chips.join("");
    } else if (shim.length) {
      const shimChips = shim
        .flatMap((r) =>
          r.ings.map(([n]) => {
            const it = resolveItemByName(n);
            return it
              ? `<button type="button" class="ov-inline-chip sh" data-open="${esc(it.name)}">${esc(it.name)}</button>`
              : `<span class="ov-inline-chip sh">${esc(n)}</span>`;
          })
        )
        .join("");
      benchValHtml = `<span class="ov-not-craft">Not craftable at a bench</span> <span class="ov-inline-chip sh">✦ Shimmer from</span> ${shimChips}`;
    } else {
      benchValHtml = '<span class="ov-not-craft">Not craftable</span>';
    }

    const getParts = [];
    if (benchNames.length) {
      getParts.push(`<span>Craft at <strong>${esc(benchNames.join(" / "))}</strong> (see recipe below)</span>`);
    }
    if (item.buy) {
      const npcChips = (item.buy.npcs?.length ? item.buy.npcs : ["NPC Vendor"])
        .map((n) =>
          npcByName.has(n) || npcByLower.has(n.toLowerCase())
            ? `<button type="button" class="ov-inline-chip" data-npc="${esc(n)}"><span style="color:var(--npc);">${esc(n)}</span></button>`
            : `<strong>${esc(n)}</strong>`
        )
        .join("");
      getParts.push(`<span>Buy:</span>${npcChips}${item.buy.cost ? `<span>(${formatCoinsHtml(item.buy.cost)})</span>` : ""}`);
    }
    if (item.drops?.length) {
      const dropHtml = item.drops.slice(0, 3).map((d) => {
        const bMatch = bossByAlias.get(d.src.toLowerCase());
        if (bMatch) {
          return `<button type="button" class="ov-inline-chip" data-boss="${esc(bMatch.name)}"><span>${esc(d.src)}</span><span class="boss-pill">BOSS</span>${d.rate ? `<span class="rate-cell">${esc(d.rate)}</span>` : ""}</button>`;
        }
        const enMatch = resolveEnemyByName(d.src);
        if (enMatch) {
          return `<button type="button" class="ov-inline-chip" data-enemy="${esc(enMatch.name)}"><span style="color:var(--enemy);">${esc(d.src)}</span>${d.rate ? `<span class="rate-cell">${esc(d.rate)}</span>` : ""}</button>`;
        }
        return `<button type="button" class="ov-inline-chip" data-search="${esc(d.src)}"><span>${esc(d.src)}</span>${d.rate ? `<span class="rate-cell">${esc(d.rate)}</span>` : ""}</button>`;
      }).join("");
      const extra = item.drops.length > 3 ? `<span>+${item.drops.length - 3} more drops</span>` : "";
      getParts.push(`${dropHtml}${extra}`);
    }
    if (item.loot?.length) {
      const lootHtml = item.loot.slice(0, 2).map((l) => {
        const targetIt = byName.get(l.src);
        return targetIt
          ? `<button type="button" class="ov-inline-chip" data-open="${esc(targetIt.name)}"><span>${esc(l.src)}</span>${l.rate ? `<span class="rate-cell">${esc(l.rate)}</span>` : ""}</button>`
          : `<span class="ov-inline-chip">${esc(l.src)}${l.rate ? ` (${esc(l.rate)})` : ""}</span>`;
      }).join("");
      const extra = item.loot.length > 2 ? `<span>+${item.loot.length - 2} more containers</span>` : "";
      getParts.push(`${lootHtml}${extra}`);
    }
    if (shim.length && benchNames.length) {
      const shimIn = shim.flatMap((r) => r.ings.map(([n]) => esc(n))).join(", ");
      getParts.push(`<span class="ov-inline-chip sh">✦ Shimmer from ${shimIn}</span>`);
    }
    if (item.src?.length) getParts.push(`<span>${highlightNumbersHtml(item.src.join(" · "))}</span>`);

    const useParts = [];
    const benchList = stationRecipes.get(item.name) || [];
    if (benchList.length) {
      useParts.push(`<span>Crafts <strong>${benchList.length.toLocaleString()}</strong> recipe${benchList.length === 1 ? "" : "s"} (see below)</span>`);
    }
    for (const b of summonToBosses.get(item.name) || []) {
      useParts.push(`<button type="button" class="ov-inline-chip" data-boss="${esc(b.name)}"><span>Summons ${esc(b.name)}</span><span class="boss-pill">BOSS</span></button>`);
    }
    for (const ev of summonToEvents.get(item.name) || []) {
      useParts.push(`<button type="button" class="ov-inline-chip" data-event="${esc(ev.name)}"><span>Triggers ${esc(ev.name)}</span><span class="event-pill">EVENT</span></button>`);
    }
    if (item.set && ARMOR_SETS[item.set]) {
      const sDef = ARMOR_SETS[item.set].def;
      useParts.push(`<span>Part of <strong>${esc(item.set)}</strong>${sDef ? ` (${esc(sDef)} total DEF)` : ""}</span>`);
    }
    const uses = usedIn.get(item.name) || [];
    if (uses.length) {
      const topUses = uses.slice(0, 3).map((u) => `<button type="button" class="ov-inline-chip" data-open="${esc(u.item.name)}">${esc(u.item.name)}</button>`).join("");
      const more = uses.length > 3 ? `<span>+${uses.length - 3} more</span>` : "";
      useParts.push(`<span>Used in <strong>${uses.length}</strong> recipe${uses.length === 1 ? "" : "s"}:</span>${topUses}${more}`);
    }

    const bestMod = getBestModifierForItem(item);
    const bestModRow = bestMod
      ? `<div class="ov-row"><div class="ov-lbl">Best Reforge</div><div class="ov-val"><button type="button" class="ov-inline-chip reforge-chip" data-ref-modifiers="${esc(bestMod.pool)}"><span>⚒ ${esc(bestMod.best)}</span></button><span style="color:var(--muted);font-size:12px;">Alt: ${esc(bestMod.alt)}${bestMod.note ? ` · ${esc(bestMod.note)}` : ""}</span></div></div>`
      : "";
    const herbSet = new Set(["Daybloom", "Moonglow", "Blinkroot", "Deathweed", "Waterleaf", "Fireblossom", "Shiverthorn", "Alchemy Table", "Staff of Regrowth", "Axe of Regrowth"]);
    const guideLinkRow = herbSet.has(item.name)
      ? `<div class="ov-row"><div class="ov-lbl">Player Guide</div><div class="ov-val"><button type="button" class="ov-inline-chip" style="color:var(--buff);border-color:rgba(134,239,172,0.45);" data-ref-guide="alchemy"><span>⚗ Alchemy &amp; Herb Farming Guide →</span></button></div></div>`
      : "";
    const qfRow = item.qf
      ? `<div class="ov-row"><div class="ov-lbl">Catch Location</div><div class="ov-val"><span><strong>${esc(item.qf.biome)}</strong> · ${esc(item.qf.depth)} · ${esc(item.qf.liquid)}</span>${item.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}</div></div>`
      : "";
    const mobInfo = mobilityByItem.get(item.name);
    const mobRow = mobInfo
      ? `<div class="ov-row"><div class="ov-lbl">Mobility Stats</div><div class="ov-val"><button type="button" class="ov-inline-chip" style="color:var(--accent);border-color:rgba(125,211,252,0.45);" data-ref-mobility="${esc(mobInfo.type)}"><span>✦ Compare all ${mobInfo.type === "wings" ? "Wings" : mobInfo.type === "hooks" ? "Hooks" : "Mounts"} →</span></button><span style="color:var(--muted);font-size:12px;">${esc(mobInfo.special)}</span></div></div>`
      : "";
    const metaParts = [];
    metaParts.push(`<span class="ov-not-craft">Sell: ${item.sell ? formatCoinsHtml(item.sell) : "No value"}</span>`);
    if (item.stack) metaParts.push(`<span class="ov-not-craft">Max Stack: ${item.stack.toLocaleString()}</span>`);
    if (item.res) metaParts.push(`<span class="ov-not-craft">Research: ${item.res}</span>`);
    const metaRow = `<div class="ov-row"><div class="ov-lbl">Item Details</div><div class="ov-val">${metaParts.join("")}</div></div>`;

    let demoColHtml = "";
    if (item.demo) {
      const demoSrc = spriteUrl(item.demo);
      const isMp4 = item.demo.toLowerCase().endsWith(".mp4");
      const mediaTag = isMp4
        ? `<video class="demo-media" src="${demoSrc}" autoplay loop muted playsinline onloadeddata="this.parentElement.classList.remove('is-loading')" onerror="window.__tdDemoErr(this)"></video>`
        : `<img class="demo-media" src="${demoSrc}" alt="${esc(item.name)} in-game demo" loading="lazy" referrerpolicy="no-referrer" data-demo="${esc(item.demo)}" onload="this.parentElement.classList.remove('is-loading')" onerror="window.__tdDemoErr(this)">`;
      demoColHtml = `
        <div class="overview-demo-col">
          <div class="demo-head-row">
            <span class="demo-lbl">▶ In-Game Demo</span>
            <span class="demo-zoom-hint">Click to zoom ⤢</span>
          </div>
          <button type="button" class="demo-frame is-loading" data-demo-zoom="${esc(item.demo)}" data-demo-name="${esc(item.name)}" title="Click to enlarge demo">
            ${mediaTag}
          </button>
        </div>
      `;
    }

    const overviewGridHtml = `
      <div>
        <p class="overview-lead">${highlightNumbersHtml(leadText)}</p>
        <div class="overview-grid">
          <div class="ov-row"><div class="ov-lbl">What It Is</div><div class="ov-val">${esc(roleWithStat)}</div></div>
          <div class="ov-row"><div class="ov-lbl">Crafting Bench</div><div class="ov-val">${benchValHtml}</div></div>
          <div class="ov-row"><div class="ov-lbl">How to Get</div><div class="ov-val">${getParts.join("")}</div></div>
          ${qfRow}
          ${guideLinkRow}
          ${mobRow}
          ${bestModRow}
          ${useParts.length ? `<div class="ov-row"><div class="ov-lbl">Primary Use</div><div class="ov-val">${useParts.join("")}</div></div>` : ""}
          ${metaRow}
        </div>
      </div>
    `;

    return `
      <div class="section">
        <div class="section-head"><span class="section-title">Overview</span></div>
        <div class="card overview-card${demoColHtml ? " overview-split" : ""}">
          ${overviewGridHtml}
          ${demoColHtml}
        </div>
      </div>
    `;
  }

  function renderHeroStats(item) {
    const st = item.st;
    const chips = [];
    const add = (lbl, val, cls = "") => {
      chips.push(`<div class="hero-stat"><span class="hero-stat-lbl">${esc(lbl)}</span><span class="hero-stat-val ${cls}">${esc(val)}</span></div>`);
    };
    if (st) {
      if (st.dmg !== undefined) add(st.cls ? `${st.cls} Damage` : "Damage", st.dmg, "dmg");
      if (st.crit !== undefined) add("Crit", `${st.crit}%`);
      if (st.spd !== undefined) add("Speed", `${st.spd} (${useTimeLabel(st.spd)})`);
      if (st.kb !== undefined) add("Knockback", `${st.kb} (${kbLabel(st.kb)})`);
      if (st.auto) add("Autoswing", "Yes");
      if (st.mana !== undefined) add("Mana", st.mana, "mp");
      if (st.vel !== undefined) add("Velocity", st.vel);
      if (st.def !== undefined) add("Defense", st.def, "def");
      if (st.slot) add("Slot", st.slot);
      if (st.pick) add("Pickaxe", st.pick, "tool");
      if (st.axe) add("Axe", st.axe, "tool");
      if (st.hammer) add("Hammer", st.hammer, "tool");
      if (st.fish) add("Fishing", st.fish, "tool");
      if (st.tspd !== undefined) add("Tool Speed", st.tspd, "tool");
      if (st.rng !== undefined) add("Range", `${st.rng > 0 ? "+" : ""}${st.rng} tiles`);
      if (st.hp !== undefined) add("Heals HP", `+${st.hp}`, "hp");
      if (st.mp !== undefined) add("Restores Mana", `+${st.mp}`, "mp");
      if (st.bait) add("Bait Power", st.bait, "tool");
      if (st.debuffs?.length) {
        const links = st.debuffs
          .map((d) => {
            const bObj = buffByName.get(d) || buffByLower.get(d.toLowerCase());
            return bObj
              ? `<button type="button" class="hero-stat-link debuff" data-buff="${esc(bObj.name)}">${esc(d)}</button>`
              : `<span class="hero-stat-val">${esc(d)}</span>`;
          })
          .join('<span style="color:var(--dim);">, </span>');
        chips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Inflicts</span><span>${links}</span></div>`);
      }
      if (st.buffs?.length) {
        const links = st.buffs
          .map((b) => {
            const bObj = buffByName.get(b) || buffByLower.get(b.toLowerCase());
            return bObj
              ? `<button type="button" class="hero-stat-link" data-buff="${esc(bObj.name)}">${esc(b)}</button>`
              : `<span class="hero-stat-val">${esc(b)}</span>`;
          })
          .join('<span style="color:var(--dim);">, </span>');
        chips.push(`<div class="hero-stat"><span class="hero-stat-lbl">Buff</span><span>${links}</span></div>`);
      }
    }
    if (item.cat === "armor" && item.set && ARMOR_SETS[item.set]?.def) {
      add("Set Defense", ARMOR_SETS[item.set].def, "def");
    }
    const mob = mobilityByItem.get(item.name);
    if (mob) {
      if (mob.type === "wings") {
        add("Flight Time", `${mob.time}s`, "tool");
        add("Max Height", `${mob.height} tiles`, "def");
        add("H-Speed", `${mob.hSpeed} mph`);
        if (mob.hover) add("Hover", "Yes", "tool");
      } else if (mob.type === "hooks") {
        add("Reach", `${mob.reach} tiles`, "def");
        add("Max Hooks", `${mob.hooks}× (${mob.mode})`, "tool");
        add("Velocity", mob.vel);
      } else if (mob.type === "mounts") {
        add("Top Speed", `${mob.speed} mph`, "dmg");
        add("Flight / Swim", mob.flight, "def");
      }
    }
    return chips.length ? `<div class="hero-stats">${chips.join("")}</div>` : "";
  }

  function renderEffectsAndSet(item) {
    const hasFx = item.fx && item.fx.length > 0;
    const setObj = item.set ? ARMOR_SETS[item.set] : null;
    const hasSet = !!(setObj && (setObj.bonus?.length || setObj.pieces?.length > 1));
    if (!hasFx && !hasSet) return "";

    const fxHtml = hasFx
      ? `<div class="fx-list">${item.fx.map((line) => `<div class="fx-row">${highlightNumbersHtml(line)}</div>`).join("")}</div>`
      : "";

    let setHtml = "";
    if (hasSet) {
      const bonuses = setObj.bonus?.length
        ? `<div class="fx-list">${setObj.bonus.map((b) => `<div class="fx-row">${highlightNumbersHtml(b)}</div>`).join("")}</div>`
        : "";
      const pieces = setObj.pieces?.length
        ? `<div class="piece-chips">${setObj.pieces
            .map((pName) => {
              const pItem = byName.get(pName);
              const slot = pItem?.st?.slot ? `${pItem.st.slot}: ` : "";
              return `<button type="button" class="piece-chip ${pName === item.name ? "current" : ""}" data-open="${esc(pName)}"><span class="sprite-box" style="width:24px;height:24px;">${spriteHtml(pItem, pName)}</span><span>${esc(slot)}${esc(pName)}</span></button>`;
            })
            .join("")}</div>`
        : "";
      setHtml = `
        <div class="set-block" style="${hasFx ? "" : "margin-top:0;padding-top:0;border-top:none;"}">
          <div class="set-head">
            <span class="set-title">Set Bonus — ${esc(item.set)}</span>
            ${setObj.def ? `<span class="stat-chip def">Total ${esc(setObj.def)} DEF</span>` : ""}
          </div>
          ${bonuses}${pieces}
        </div>
      `;
    }

    return `<div class="section"><div class="section-head"><span class="section-title">Effects &amp; Boosts</span></div><div class="card">${fxHtml}${setHtml}</div></div>`;
  }

  function renderRecipesBlock(item, headingLabel = "Recipe") {
    const std = standardRecipes(item);
    const shim = shimmerRecipes(item);
    if (!std.length && !shim.length) return "";

    const primaryRec = pickPrimaryRecipe(item);
    const tree = primaryRec ? buildCraftingTree(item.name, primaryRec.amt || 1, 0, new Set()) : null;
    const hasNested = !!(tree && tree.children.some((c) => c.children && c.children.length > 0));
    if (state.recipeTab === "base" && !hasNested) state.recipeTab = "direct";

    const tabsHtml = `
      <div class="subtabs" role="tablist">
        <button type="button" role="tab" aria-selected="${state.recipeTab === "direct"}" class="subtab ${state.recipeTab === "direct" ? "active" : ""}" data-rtab="direct">Direct Recipe</button>
        <button type="button" role="tab" aria-selected="${state.recipeTab === "tree"}" class="subtab ${state.recipeTab === "tree" ? "active" : ""}" data-rtab="tree">Crafting Graph</button>
        ${hasNested ? `<button type="button" role="tab" aria-selected="${state.recipeTab === "base"}" class="subtab ${state.recipeTab === "base" ? "active" : ""}" data-rtab="base">Base Materials</button>` : ""}
      </div>
    `;

    let bodyHtml = "";
    if (state.recipeTab === "tree") {
      bodyHtml = `
        <div class="card" style="padding:10px;">
          <div class="card-head" style="margin-bottom:8px;">
            <div class="card-title">Interactive Crafting Graph <span style="font-size:11px;font-weight:500;color:var(--muted);">(click + to expand · click node to jump)</span></div>
            <div style="display:flex;align-items:center;gap:6px;">
              <button type="button" class="t-btn nav-btn hidden" id="embedCollapseBtn" title="Collapse expanded sub-tiers">Collapse</button>
              <button type="button" class="t-btn nav-btn" id="expandGraphFullBtn">⤢ Fullscreen</button>
            </div>
          </div>
          <div id="embedGraphWrap" class="graph-embed-wrap">
            <div id="embedGraphStage" class="graph-stage"></div>
          </div>
        </div>
      `;
    } else if (state.recipeTab === "base" && tree && primaryRec) {
      const baseMap = new Map();
      collectBaseMaterials(tree, baseMap);
      const entries = Array.from(baseMap.entries()).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
      bodyHtml = `
        <div class="card">
          <div class="card-head">
            <div class="card-title">Total Raw Materials (${entries.length})</div>
            ${primaryRec.amt > 1 ? `<span class="qty-badge">Per ×${primaryRec.amt}</span>` : ""}
          </div>
          <div class="ing-list">${entries.map(([n, q]) => renderIngredientRow(n, q)).join("")}</div>
        </div>
      `;
    } else {
      if (std.length) {
        bodyHtml += std
          .map(
            (r) => `
            <div class="card">
              <div class="card-head">
                <div class="card-title"><span>Craft</span>${r.amt > 1 ? `<span class="qty-badge">Crafts ×${r.amt}</span>` : ""}</div>
                ${renderStationPillHtml(r.st)}
              </div>
              <div class="ing-list">${r.ings.map(([n, q]) => renderIngredientRow(n, q)).join("")}</div>
            </div>
          `
          )
          .join("");
      }
      if (shim.length) {
        bodyHtml += shim
          .map(
            (r) => `
            <div class="card shimmer-card">
              <div class="card-head">
                <div class="card-title"><span>Shimmer Transmutation</span>${r.amt > 1 ? `<span class="qty-badge">Yields ×${r.amt}</span>` : ""}</div>
                <span class="station-pill shimmer">✦ Shimmer</span>
              </div>
              <div class="ing-list">${r.ings.map(([n, q]) => renderIngredientRow(n, q)).join("")}</div>
            </div>
          `
          )
          .join("");
      }
    }

    return `<div class="section-head"><span class="section-title">${esc(headingLabel)}</span>${tabsHtml}</div>${bodyHtml}`;
  }

  function renderHowToGet(item) {
    const blocks = [];
    for (const b of summonToBosses.get(item.name) || []) {
      blocks.push(`
        <button type="button" class="summon-callout" data-boss="${esc(b.name)}">
          <span class="summon-callout-left">
            <span class="sprite-box">${spriteHtml(b)}</span>
            <span class="row-main">
              <div class="row-title" style="display:flex;align-items:center;gap:6px;"><span>Summons ${esc(b.name)}</span><span class="boss-pill">BOSS</span></div>
              <div class="row-sub-text">${esc(b.shortSpawn)}</div>
            </span>
          </span>
          <span class="t-btn nav-btn">Spawn Guide →</span>
        </button>
      `);
    }
    for (const ev of summonToEvents.get(item.name) || []) {
      blocks.push(`
        <button type="button" class="summon-callout event-callout" data-event="${esc(ev.name)}">
          <span class="summon-callout-left">
            <span class="sprite-box">${spriteHtml(ev)}</span>
            <span class="row-main">
              <div class="row-title" style="display:flex;align-items:center;gap:6px;"><span>Triggers ${esc(ev.name)}</span><span class="event-pill">EVENT</span></div>
              <div class="row-sub-text">${esc(ev.shortTrigger)}</div>
            </span>
          </span>
          <span class="t-btn nav-btn">Event Guide →</span>
        </button>
      `);
    }

    const recipeIsFirst = blocks.length === 0;
    const recHtml = renderRecipesBlock(item, recipeIsFirst ? "How to Get — Recipe" : "Recipe");
    const mergedHeader = Boolean(recHtml && recipeIsFirst);
    if (recHtml) blocks.push(recHtml);

    if (item.buy) {
      const npcs = item.buy.npcs?.length ? item.buy.npcs : ["NPC Vendor"];
      blocks.push(`
        <div class="card">
          <div class="card-head">
            <div class="card-title">Buy from NPC</div>
            ${item.buy.cost ? `<span class="coin-str">${formatCoinsHtml(item.buy.cost)}</span>` : ""}
          </div>
          <div class="npc-chips">${npcs
            .map((n) =>
              npcByName.has(n) || npcByLower.has(n.toLowerCase())
                ? `<button type="button" class="npc-chip" data-npc="${esc(n)}">${esc(n)}</button>`
                : `<span class="npc-chip">${esc(n)}</span>`
            )
            .join("")}</div>
        </div>
      `);
    }

    if (item.drops?.length) {
      blocks.push(`
        <div class="card">
          <div class="card-head"><div class="card-title">Enemy / Boss Drops (${item.drops.length})</div></div>
          <table class="data-table">
            <thead><tr><th>Enemy / Boss</th><th>Biome</th><th>Rate</th><th>Qty</th></tr></thead>
            <tbody>
              ${item.drops
                .map((d) => {
                  const bMatch = bossByAlias.get(d.src.toLowerCase());
                  const enMatch = !bMatch ? resolveEnemyByName(d.src) : null;
                  const nameCell = bMatch
                    ? `<button type="button" class="src-name-btn" data-boss="${esc(bMatch.name)}">${esc(d.src)}</button> <span class="boss-pill">BOSS</span>`
                    : enMatch
                    ? `<button type="button" class="src-name-btn" style="color:var(--enemy);" data-enemy="${esc(enMatch.name)}">${esc(d.src)}</button>`
                    : `<button type="button" class="src-name-btn" data-search="${esc(d.src)}">${esc(d.src)}</button>`;
                  const subLines = [];
                  if (bMatch) subLines.push(bMatch.shortSpawn);
                  if (d.note) subLines.push(d.note);
                  const evMatch = d.env ? findEventForEnv(d.env) : null;
                  const bmMatch = !evMatch && d.env ? findBiomeForEnv(d.env) : null;
                  const envCell = evMatch
                    ? `<button type="button" class="src-name-btn" style="color:var(--event);" data-event="${esc(evMatch.name)}">${esc(d.env)}</button>`
                    : bmMatch
                    ? `<button type="button" class="src-name-btn" style="color:var(--biome);" data-biome="${esc(bmMatch.name)}">${esc(d.env)}</button>`
                    : esc(d.env || "—");
                  return `<tr><td>${nameCell}${subLines.length ? `<span class="note-inline">${esc(subLines.join(" · "))}</span>` : ""}</td><td>${envCell}</td><td class="rate-cell">${esc(d.rate || "—")}</td><td>${esc(d.qty || "1")}</td></tr>`;
                })
                .join("")}
            </tbody>
          </table>
        </div>
      `);
    }

    if (item.loot?.length) {
      blocks.push(`
        <div class="card">
          <div class="card-head"><div class="card-title">Chests, Crates &amp; Bags (${item.loot.length})</div></div>
          <table class="data-table">
            <thead><tr><th>Container</th><th>Chance</th><th>Qty</th></tr></thead>
            <tbody>
              ${item.loot
                .map((l) => {
                  const tIt = byName.get(l.src);
                  return `<tr><td>${tIt ? `<button type="button" class="src-name-btn" data-open="${esc(tIt.name)}">${esc(l.src)}</button>` : `<button type="button" class="src-name-btn" data-search="${esc(l.src)}">${esc(l.src)}</button>`}${l.note ? `<span class="note-inline">${esc(l.note)}</span>` : ""}</td><td class="rate-cell">${esc(l.rate || "—")}</td><td>${esc(l.qty || "1")}</td></tr>`;
                })
                .join("")}
            </tbody>
          </table>
        </div>
      `);
    }

    if (item.src?.length) {
      blocks.push(`<div class="card"><div class="card-head"><div class="card-title">Acquisition</div></div><div class="ing-list">${item.src.map((s) => `<div class="ing-row" style="cursor:default">${esc(s)}</div>`).join("")}</div></div>`);
    }

    const sectionHead = mergedHeader ? "" : '<div class="section-head"><span class="section-title">How to Get</span></div>';
    return `<div class="section">${sectionHead}${blocks.join("")}</div>`;
  }

  function renderUsedCardsHtml(uses, itemName, filterText) {
    const f = filterText.trim().toLowerCase();
    const shown = f ? uses.filter((u) => u.item.name.toLowerCase().includes(f) || u.st.toLowerCase().includes(f)) : uses;
    return shown.length
      ? shown
          .map(
            (u) => `<button type="button" class="used-card" data-open="${esc(u.item.name)}"><span class="sprite-box">${spriteHtml(u.item)}</span><span class="row-main"><div class="row-title ${rarityClass(u.item.r)}">${esc(u.item.name)}</div><div class="used-meta">${u.sh ? "✦ " : ""}${esc(u.st)} · ×${u.qty}${u.via !== itemName ? ` (${esc(u.via)})` : ""}</div></span>${primaryStatChip(u.item)}</button>`
          )
          .join("")
      : '<div class="empty-note">No matching craft outputs.</div>';
  }

  function renderUsedToCraft(item) {
    const uses = usedIn.get(item.name) || [];
    if (!uses.length) return "";
    return `
      <div class="section">
        <div class="section-head">
          <span class="section-title">Used to Craft (${uses.length})</span>
          <div class="used-controls">
            ${!standardRecipes(item).length ? `<button type="button" class="t-btn nav-btn" data-goto-graph="${esc(item.name)}">View Crafting Graph →</button>` : ""}
            ${uses.length > 8 ? `<input type="search" id="usedFilterInput" class="used-filter" value="${esc(state.usedFilter)}" placeholder="Filter results...">` : ""}
          </div>
        </div>
        <div class="used-grid" id="usedGrid">${renderUsedCardsHtml(uses, item.name, state.usedFilter)}</div>
      </div>
    `;
  }

  function renderStationCardsHtml(list, filterText, showAll) {
    const f = filterText.trim().toLowerCase();
    const filtered = f
      ? list.filter((e) => e.item.name.toLowerCase().includes(f) || e.ings.some(([n]) => n.toLowerCase().includes(f)))
      : list;
    const limit = showAll ? filtered.length : 48;
    const shown = filtered.slice(0, limit);
    return {
      totalFiltered: filtered.length,
      limit,
      html: shown.length
        ? shown
            .map(
              (e) => `<button type="button" class="used-card" data-open="${esc(e.item.name)}"><span class="sprite-box">${spriteHtml(e.item)}</span><span class="row-main"><div class="row-title ${rarityClass(e.item.r)}">${esc(e.item.name)}</div><div class="used-meta">${e.ings.map(([n, q]) => `${q}× ${n}`).join(", ")}</div></span>${primaryStatChip(e.item)}</button>`
            )
            .join("")
        : '<div class="empty-note">No matching recipes at this bench.</div>',
    };
  }

  function renderCraftedAtStation(item) {
    const list = stationRecipes.get(item.name) || [];
    if (!list.length) return "";
    const { totalFiltered, limit, html } = renderStationCardsHtml(list, state.stationFilter, state.stationShowAll);
    return `
      <div class="section">
        <div class="section-head">
          <span class="section-title">Crafted at This Bench (${list.length.toLocaleString()})</span>
          ${list.length > 8 ? `<div class="used-controls"><input type="search" id="stationFilterInput" class="used-filter" value="${esc(state.stationFilter)}" placeholder="Filter bench recipes..."></div>` : ""}
        </div>
        <div class="used-grid" id="stationGrid">${html}</div>
        ${totalFiltered > limit ? `<div style="margin-top:8px;"><button type="button" class="t-btn nav-btn" id="stationShowAllBtn">Show all ${totalFiltered.toLocaleString()} recipes</button></div>` : ""}
      </div>
    `;
  }

  function renderDetail(opts = {}) {
    destroyEmbedGraph();
    if (!state.selected || state.selected.kind !== "item") {
      renderLanding();
      return;
    }
    const prevScroll = opts.preserveScroll ? el.detailBody.scrollTop : 0;
    const item = state.selected.data;
    const catLabel = (CATEGORIES.find((c) => c[0] === item.cat) || [, item.cat])[1];

    const heroHtml = `
      <div class="hero">
        <div class="hero-sprite">${spriteHtml(item, item.name, true)}</div>
        <div class="hero-info">
          <div class="hero-title-row">
            <h1 class="hero-name ${rarityClass(item.r)}">${esc(item.name)}</h1>
            <span class="tag-badge">${esc(catLabel)}</span>
            ${item.hm ? '<span class="tag-badge hm">Hardmode</span>' : '<span class="tag-badge">Pre-HM</span>'}
          </div>
          ${renderHeroStats(item)}
        </div>
      </div>
    `;

    el.detailBody.innerHTML =
      heroHtml +
      renderItemOverview(item) +
      renderEffectsAndSet(item) +
      renderHowToGet(item) +
      renderUsedToCraft(item) +
      renderCraftedAtStation(item);
    el.detailBody.scrollTop = prevScroll;

    // Mount embedded Crafting Graph when the Crafting Graph sub-tab is active
    const embedStage = document.getElementById("embedGraphStage");
    const embedWrap = document.getElementById("embedGraphWrap");
    if (embedStage && embedWrap) {
      activeEmbedGraph = TD.createGraphController({
        stageEl: embedStage,
        wrapEl: embedWrap,
        embedded: true,
        onRecenterItem: (targetName) => selectItem(targetName, { keepRecipeTab: true }),
      });
      activeEmbedGraph.recenter(item.name, { force: true, skipAnim: true });
    }

    const usedInput = document.getElementById("usedFilterInput");
    if (usedInput) {
      usedInput.addEventListener("input", (e) => {
        state.usedFilter = e.target.value;
        const pos = e.target.selectionStart;
        const container = document.getElementById("usedGrid");
        container.innerHTML = renderUsedCardsHtml(usedIn.get(item.name) || [], item.name, state.usedFilter);
        if (pos !== null) usedInput.setSelectionRange(pos, pos);
      });
    }

    const stationAllBtn = document.getElementById("stationShowAllBtn");
    const stationInput = document.getElementById("stationFilterInput");
    if (stationInput) {
      stationInput.addEventListener("input", (e) => {
        state.stationFilter = e.target.value;
        const pos = e.target.selectionStart;
        const container = document.getElementById("stationGrid");
        const res = renderStationCardsHtml(stationRecipes.get(item.name) || [], state.stationFilter, state.stationShowAll);
        container.innerHTML = res.html;
        if (stationAllBtn) {
          const hasMore = res.totalFiltered > res.limit;
          stationAllBtn.classList.toggle("hidden", !hasMore);
          if (hasMore) stationAllBtn.textContent = `Show all ${res.totalFiltered.toLocaleString()} recipes`;
        }
        if (pos !== null) stationInput.setSelectionRange(pos, pos);
      });
    }

    if (stationAllBtn) {
      stationAllBtn.addEventListener("click", () => {
        state.stationShowAll = true;
        renderDetail({ preserveScroll: true });
      });
    }
  }

  function initFilterPills() {
    el.catFilters.innerHTML = CATEGORIES.map(([key, label]) => {
      const btn = `<button type="button" role="tab" aria-selected="${key === state.cat}" class="cat-pill ${key === state.cat ? "active" : ""}" data-cat="${key}">${label}</button>`;
      return key === "buffs" ? `${btn}<span class="cat-divider" aria-hidden="true"></span>` : btn;
    }).join("");
    renderSecondaryFilters();
  }

  function initWiki() {
    renderMobileQuickStrip();
    updateMobileFilterBadge();

    if (el.mobileFilterToggle) {
      el.mobileFilterToggle.addEventListener("click", () => {
        const open = el.filterBar.classList.toggle("mobile-filters-open");
        el.mobileFilterToggle.setAttribute("aria-expanded", String(open));
        updateMobileFilterBadge();
      });
    }

    if (el.mobileQuickStrip) {
      el.mobileQuickStrip.addEventListener("click", (e) => {
        if (e.target.closest("[data-mq-home]")) {
          history.replaceState(null, "", location.pathname + location.search);
          renderLanding();
          return;
        }
        const refMod = e.target.closest("[data-ref-modifiers]");
        if (refMod) { openModifiersPage({ pool: refMod.dataset.refModifiers || "all" }); return; }
        const refMob = e.target.closest("[data-ref-mobility]");
        if (refMob) { openMobilityPage({ tab: refMob.dataset.refMobility || "wings" }); return; }
        const bmBtn = e.target.closest("[data-biome]");
        if (bmBtn) { selectBiome(bmBtn.dataset.biome); return; }
        const bossBtn = e.target.closest("[data-boss]");
        if (bossBtn) { selectBoss(bossBtn.dataset.boss); return; }
        const openBtn = e.target.closest("[data-open]");
        if (openBtn) { selectItem(openBtn.dataset.open); }
      });
    }

    let searchTimer = null;
    el.searchInput.addEventListener("input", () => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => {
        state.query = el.searchInput.value;
        if (state.view !== "wiki") TD.setView("wiki");
        if (state.query.trim()) {
          enterMobileListMode();
          state.desktopBrowseOpen = true;
          state.desktopBrowsePinned = true;
          syncDesktopFocus();
        }
        applyFilters();
      }, 60);
    });

    el.clearSearchBtn.addEventListener("click", () => {
      el.searchInput.value = "";
      state.query = "";
      applyFilters();
      el.searchInput.focus();
    });

    el.catFilters.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-cat]");
      if (!btn) return;
      state.cat = btn.dataset.cat;
      state.subFilter = "all";
      for (const b of el.catFilters.querySelectorAll(".cat-pill")) {
        const on = b === btn;
        b.classList.toggle("active", on);
        b.setAttribute("aria-selected", String(on));
      }
      renderSecondaryFilters();
      enterMobileListMode();
      applyFilters();
    });

    el.srcFilters.addEventListener("click", (e) => {
      const subBtn = e.target.closest("[data-subfilter]");
      if (subBtn) {
        state.subFilter = subBtn.dataset.subfilter;
        for (const b of el.srcFilters.querySelectorAll(".seg-btn")) b.classList.toggle("active", b === subBtn);
        applyFilters();
        return;
      }
      const btn = e.target.closest("[data-src]");
      if (!btn) return;
      state.src = btn.dataset.src;
      for (const b of el.srcFilters.querySelectorAll(".seg-btn")) b.classList.toggle("active", b === btn);
      applyFilters();
    });

    el.progFilters.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-prog]");
      if (!btn) return;
      state.prog = btn.dataset.prog;
      for (const b of el.progFilters.querySelectorAll(".seg-btn")) b.classList.toggle("active", b === btn);
      applyFilters();
    });

    el.sortSelect.addEventListener("change", () => {
      state.sort = el.sortSelect.value;
      applyFilters();
    });

    el.resetFiltersBtn.addEventListener("click", () => {
      el.searchInput.value = "";
      state.query = "";
      state.cat = "all";
      state.src = "any";
      state.subFilter = "all";
      state.prog = "all";
      state.sort = "relevance";
      el.sortSelect.value = "relevance";
      initFilterPills();
      for (const b of el.progFilters.querySelectorAll(".seg-btn")) b.classList.toggle("active", b.dataset.prog === "all");
      applyFilters();
    });

    el.itemList.addEventListener("scroll", () => {
      if (el.itemList.scrollTop + el.itemList.clientHeight >= el.itemList.scrollHeight - 240) appendListChunk(45);
    });

    el.itemList.addEventListener("click", (e) => {
      const row = e.target.closest(".item-row");
      if (row) selectEntry(row.dataset.kind || "item", row.dataset.name);
    });

    el.detailBody.addEventListener("click", (e) => {
      if (e.target.closest("#landingSpotBtn")) { TD.openSpotlight(); return; }
      if (e.target.closest("#mobileBrowseListBtn")) { enterMobileListMode(); return; }
      if (e.target.closest("#landingGridBtn")) { TD.setView("grid"); return; }
      if (e.target.closest("#landingGraphBtn")) { TD.setView("graph", { itemName: "Zenith" }); return; }
      if (e.target.closest("#landingModsBtn")) { openModifiersPage({ pool: "all" }); return; }
      if (e.target.closest("#landingMobBtn")) { openMobilityPage({ tab: "wings" }); return; }
      const homeCatBtn = e.target.closest("[data-home-cat]");
      if (homeCatBtn) {
        state.cat = homeCatBtn.dataset.homeCat || "all";
        state.subFilter = "all";
        state.query = "";
        el.searchInput.value = "";
        initFilterPills();
        enterMobileListMode();
        state.desktopBrowseOpen = true;
        state.desktopBrowsePinned = true;
        syncDesktopFocus();
        applyFilters();
        return;
      }
      const refModBtn = e.target.closest("[data-ref-modifiers]");
      if (refModBtn) { openModifiersPage({ pool: refModBtn.dataset.refModifiers || "all" }); return; }
      const refMobBtn = e.target.closest("[data-ref-mobility]");
      if (refMobBtn) { openMobilityPage({ tab: refMobBtn.dataset.refMobility || "wings" }); return; }
      const refGuideBtn = e.target.closest("[data-ref-guide]");
      if (refGuideBtn) { openGuidePage(refGuideBtn.dataset.refGuide); return; }
      if (e.target.closest("#embedCollapseBtn") && activeEmbedGraph) {
        activeEmbedGraph.collapseAll();
        return;
      }
      if (e.target.closest("#expandGraphFullBtn") && state.selected?.kind === "item") {
        TD.setView("graph", { itemName: state.selected.data.name });
        return;
      }
      const gotoGraph = e.target.closest("[data-goto-graph]");
      if (gotoGraph) { TD.setView("graph", { itemName: gotoGraph.dataset.gotoGraph }); return; }

      if (e.target.closest("#viewAllEventsBtn")) {
        state.cat = "events";
        initFilterPills();
        applyFilters();
        return;
      }
      if (e.target.closest("#viewAllNpcsBtn")) {
        state.cat = "npcs";
        initFilterPills();
        applyFilters();
        return;
      }
      if (e.target.closest("#viewAllBossesBtn")) {
        state.cat = "bosses";
        state.subFilter = "all";
        initFilterPills();
        enterMobileListMode();
        state.desktopBrowseOpen = true;
        state.desktopBrowsePinned = true;
        syncDesktopFocus();
        applyFilters();
        return;
      }
      const rtab = e.target.closest("[data-rtab]");
      if (rtab) {
        state.recipeTab = rtab.dataset.rtab;
        renderDetail({ preserveScroll: true });
        return;
      }
      const grp = e.target.closest("[data-group]");
      if (grp) { openGroupModal(grp.dataset.group); return; }
      const demoZoom = e.target.closest("[data-demo-zoom]");
      if (demoZoom) { openDemoModal(demoZoom.dataset.demoName || "Demo", demoZoom.dataset.demoZoom); return; }
      const bossBtn = e.target.closest("[data-boss]");
      if (bossBtn) { selectBoss(bossBtn.dataset.boss); return; }
      const npcBtn = e.target.closest("[data-npc]");
      if (npcBtn) { selectNpc(npcBtn.dataset.npc); return; }
      const eventBtn = e.target.closest("[data-event]");
      if (eventBtn) { selectEvent(eventBtn.dataset.event); return; }
      const buffBtn = e.target.closest("[data-buff]");
      if (buffBtn) { selectBuff(buffBtn.dataset.buff); return; }
      const biomeBtn = e.target.closest("[data-biome]");
      if (biomeBtn) { selectBiome(biomeBtn.dataset.biome); return; }
      const enemyBtn = e.target.closest("[data-enemy]");
      if (enemyBtn) { selectEnemy(enemyBtn.dataset.enemy); return; }
      const openBtn = e.target.closest("[data-open]");
      if (openBtn) { selectItem(openBtn.dataset.open); return; }
      const searchBtn = e.target.closest("[data-search]");
      if (searchBtn) {
        el.searchInput.value = searchBtn.dataset.search;
        state.query = searchBtn.dataset.search;
        state.cat = "all";
        state.src = "any";
        state.prog = "all";
        initFilterPills();
        for (const b of el.progFilters.querySelectorAll(".seg-btn")) b.classList.toggle("active", b.dataset.prog === "all");
        el.workspace.classList.remove("mobile-detail");
        el.wikiView.classList.remove("mobile-detail-active");
        if (TD.syncMobileSearchBar) TD.syncMobileSearchBar();
        applyFilters();
      }
    });

    el.detailActions.addEventListener("click", (e) => {
      if (e.target.closest("#openInGraphBtn") && state.selected?.kind === "item") {
        TD.setView("graph", { itemName: state.selected.data.name });
        return;
      }
      const copyBtn = e.target.closest("#copyLinkBtn");
      if (copyBtn) {
        const url = location.href;
        const done = () => {
          copyBtn.textContent = "✓ Copied";
          copyBtn.classList.add("active");
          setTimeout(() => {
            if (copyBtn.isConnected) {
              copyBtn.textContent = "Link";
              copyBtn.classList.remove("active");
            }
          }, 1500);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(done, done);
        } else {
          const ta = document.createElement("textarea");
          ta.value = url;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand("copy"); } catch { /* ignore */ }
          ta.remove();
          done();
        }
        return;
      }
      const pinBtn = e.target.closest("#pinItemBtn");
      if (!pinBtn || !state.selected) return;
      const pinKey =
        state.selected.kind === "boss"
          ? `boss:${state.selected.data.name}`
          : state.selected.kind === "npc"
          ? `npc:${state.selected.data.name}`
          : state.selected.kind === "event"
          ? `event:${state.selected.data.name}`
          : state.selected.kind === "buff"
          ? `buff:${state.selected.data.name}`
          : state.selected.kind === "biome"
          ? `biome:${state.selected.data.name}`
          : state.selected.kind === "enemy"
          ? `enemy:${state.selected.data.name}`
          : state.selected.data.name;
      const idx = state.watchlist.indexOf(pinKey);
      if (idx >= 0) state.watchlist.splice(idx, 1);
      else state.watchlist.unshift(pinKey);
      saveWatchlist();
      renderWatchlist();
      updateNavUi();
    });

    el.backBtn.addEventListener("click", () => {
      if (state.histIdx > 0) {
        state.histIdx -= 1;
        const entry = state.history[state.histIdx];
        selectEntry(entry.kind, entry.data, { fromHistory: true });
      }
    });
    el.fwdBtn.addEventListener("click", () => {
      if (state.histIdx < state.history.length - 1) {
        state.histIdx += 1;
        const entry = state.history[state.histIdx];
        selectEntry(entry.kind, entry.data, { fromHistory: true });
      }
    });
    if (el.desktopBrowseBtn) {
      el.desktopBrowseBtn.addEventListener("click", toggleDesktopBrowse);
    }
    if (el.mobileHomeBtn) {
      el.mobileHomeBtn.addEventListener("click", () => {
        history.replaceState(null, "", location.pathname + location.search);
        renderLanding();
      });
    }
    el.mobileBackBtn.addEventListener("click", () => {
      enterMobileListMode();
      if (
        location.hash.startsWith("#item=") ||
        location.hash.startsWith("#boss=") ||
        location.hash.startsWith("#npc=") ||
        location.hash.startsWith("#event=") ||
        location.hash.startsWith("#buff=") ||
        location.hash.startsWith("#biome=") ||
        location.hash.startsWith("#enemy=") ||
        location.hash.startsWith("#ref=")
      ) {
        history.replaceState(null, "", location.pathname + location.search);
      }
    });
    el.breadcrumbs.addEventListener("click", (e) => {
      if (e.target.closest("[data-go-home]")) {
        history.replaceState(null, "", location.pathname + location.search);
        renderLanding();
        return;
      }
      const jumpCat = e.target.closest("[data-jump-cat]");
      if (jumpCat) {
        state.cat = jumpCat.dataset.jumpCat;
        state.subFilter = "all";
        state.query = "";
        el.searchInput.value = "";
        initFilterPills();
        enterMobileListMode();
        state.desktopBrowseOpen = true;
        state.desktopBrowsePinned = true;
        syncDesktopFocus();
        applyFilters();
        return;
      }
      const btn = e.target.closest("[data-hist]");
      if (!btn) return;
      const idx = Number(btn.dataset.hist);
      if (idx >= 0 && idx < state.history.length) {
        state.histIdx = idx;
        const entry = state.history[idx];
        selectEntry(entry.kind, entry.data, { fromHistory: true });
      }
    });
  }

  Object.assign(TD, {
    applyFilters,
    renderList,
    appendListChunk,
    selectEntry,
    selectItem,
    selectBoss,
    selectNpc,
    selectEvent,
    selectBuff,
    selectBiome,
    selectEnemy,
    openModifiersPage,
    openMobilityPage,
    openGuidePage,
    updateNavUi,
    updateKbFocus,
    syncDesktopFocus,
    toggleDesktopBrowse,
    renderLanding,
    renderBossDetail,
    renderNpcDetail,
    renderEventDetail,
    renderModifiersPage,
    renderMobilityPage,
    renderBuffDetail,
    renderBiomeDetail,
    renderEnemyDetail,
    renderDetail,
    initFilterPills,
    initWiki,
  });
})();
