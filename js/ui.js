/* TerrariaDex — UI Formatters, Sprite Loader, Floating Tooltips, Watchlist & Modals */
(() => {
  "use strict";

  const TD = window.TerrariaDex;
  if (!TD) return;

  const {
    ARMOR_SETS,
    ANY_GROUPS,
    byName,
    bossByName,
    bossByAlias,
    npcByName,
    eventByName,
    buffByName,
    biomeByName,
    enemyByName,
    state,
    el,
    saveJson,
    resolveItemByName,
    resolveStationItems,
    getQuickHint,
  } = TD;

  const RARITY_HEX = {
    "-13": "#ff4d2e", "-12": "#f472b6",
    "-1": "#9ca3af", 0: "#ffffff", 1: "#9696ff", 2: "#96ff96", 3: "#ffc896",
    4: "#ff9696", 5: "#ff96ff", 6: "#d2a0ff", 7: "#96ff0a", 8: "#ffff0a",
    9: "#5ce6ff", 10: "#ff4a75", 11: "#c084fc", 12: "#ff3cc7", 13: "#38e5ff",
  };

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function highlightNumbersHtml(text) {
    return esc(text).replace(
      /(&(?:#\d+|#x[\da-fA-F]+|[a-zA-Z]+);)|([+-]?\d+(?:\.\d+)?%?)/g,
      (_match, entity, num) => (entity ? entity : `<span class="num-hi">${num}</span>`)
    );
  }

  function encodeWikiFile(img) {
    return encodeURIComponent(img).replace(/\(/g, "%28").replace(/\)/g, "%29").replace(/'/g, "%27");
  }

  function spriteUrl(img) {
    if (!img) return "";
    return `https://terraria.wiki.gg/images/${encodeWikiFile(img)}`;
  }

  window.__tdDemoErr = (mediaEl) => {
    if (!mediaEl || !mediaEl.isConnected) return;
    const rawDemo = mediaEl.getAttribute("data-demo") || "";
    const stage = Number(mediaEl.getAttribute("data-stage") || "0");
    if (rawDemo && stage < 1 && mediaEl.tagName === "IMG") {
      mediaEl.setAttribute("data-stage", "1");
      mediaEl.src = `https://terraria.wiki.gg/wiki/Special:FilePath/${encodeWikiFile(rawDemo)}`;
      return;
    }
    const col = mediaEl.closest(".overview-demo-col");
    if (col) {
      const split = col.closest(".overview-split");
      col.remove();
      if (split) split.classList.remove("overview-split");
    }
  };

  let demoModalLastFocus = null;
  function openDemoModal(itemName, demoFile) {
    const modal = document.getElementById("demoModal");
    const title = document.getElementById("demoModalTitle");
    const body = document.getElementById("demoModalBody");
    const closeBtn = document.getElementById("closeDemoModalBtn");
    if (!modal || !title || !body || !demoFile) return;
    demoModalLastFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    title.textContent = `${itemName} — In-Game Demo`;
    const url = spriteUrl(demoFile);
    if (demoFile.toLowerCase().endsWith(".mp4")) {
      body.innerHTML = `<video class="demo-modal-media" src="${url}" autoplay loop muted playsinline controls></video>`;
    } else {
      body.innerHTML = `<img class="demo-modal-media" src="${url}" alt="${esc(itemName)} in-game demonstration" referrerpolicy="no-referrer">`;
    }
    modal.classList.remove("hidden");
    if (closeBtn) closeBtn.focus();
  }

  function closeDemoModal(restoreFocus = true) {
    const modal = document.getElementById("demoModal");
    const body = document.getElementById("demoModalBody");
    if (!modal) return;
    modal.classList.add("hidden");
    if (body) body.innerHTML = "";
    if (restoreFocus && demoModalLastFocus && demoModalLastFocus.isConnected) {
      demoModalLastFocus.focus();
    }
    demoModalLastFocus = null;
  }

  // Resilient 3-stage sprite retry loader to handle wiki CDN rate limits
  window.__tdImgErr = (imgEl) => {
    if (!imgEl || !imgEl.isConnected) return;
    const rawImg = imgEl.getAttribute("data-img") || "";
    const init = imgEl.getAttribute("data-init") || "?";
    const stage = Number(imgEl.getAttribute("data-stage") || "0");
    if (!rawImg || stage >= 2) {
      const span = document.createElement("span");
      span.className = "sprite-fallback";
      span.textContent = init;
      imgEl.replaceWith(span);
      return;
    }
    const nextStage = stage + 1;
    imgEl.setAttribute("data-stage", String(nextStage));
    const enc = encodeWikiFile(rawImg);
    const delay = nextStage === 1 ? 250 : 800;
    const nextUrl =
      nextStage === 1
        ? `https://terraria.wiki.gg/wiki/Special:FilePath/${enc}`
        : `https://terraria.wiki.gg/images/${enc}?r=1`;
    setTimeout(() => {
      if (imgEl.isConnected) imgEl.src = nextUrl;
    }, delay);
  };

  function spriteHtml(obj, fallbackName, big = false, lazy = false) {
    let resolvedObj = obj;
    if (!resolvedObj && fallbackName) {
      if (ANY_GROUPS[fallbackName]) {
        for (const memberName of ANY_GROUPS[fallbackName]) {
          const m = byName.get(memberName);
          if (m && m.img) {
            resolvedObj = m;
            break;
          }
        }
      } else {
        resolvedObj = resolveItemByName(fallbackName);
      }
    }
    const label = fallbackName || (resolvedObj ? resolvedObj.name : "?");
    const initials = label.slice(0, 2).toUpperCase();
    const img = resolvedObj ? resolvedObj.img : `${label.replace(/ /g, "_")}.png`;
    if (!img) {
      return `<span class="sprite-fallback">${esc(initials)}</span>`;
    }
    const cls = big ? "" : "sprite-img";
    const lazyAttr = lazy ? ' loading="lazy"' : "";
    return `<img class="${cls}" src="${spriteUrl(img)}" alt=""${lazyAttr} referrerpolicy="no-referrer" data-img="${esc(img)}" data-init="${esc(initials)}" onerror="window.__tdImgErr(this)">`;
  }

  function rarityClass(r) {
    const n = Number(r);
    if (!Number.isFinite(n)) return "r-0";
    if (n === -13) return "r--13";
    if (n === -12) return "r--12";
    if (n < -1) return "r--1";
    if (n > 13) return "r-13";
    return `r-${n}`;
  }

  function rarityHex(r) {
    const n = Number(r) | 0;
    if (n === -13) return RARITY_HEX["-13"];
    if (n === -12) return RARITY_HEX["-12"];
    const clamped = Math.max(-1, Math.min(13, n));
    return RARITY_HEX[clamped] || "#ffffff";
  }

  function useTimeLabel(ut) {
    if (ut <= 8) return "Insanely fast";
    if (ut <= 20) return "Very fast";
    if (ut <= 25) return "Fast";
    if (ut <= 30) return "Average";
    if (ut <= 35) return "Slow";
    if (ut <= 45) return "Very slow";
    if (ut <= 55) return "Extremely slow";
    return "Snail";
  }

  function kbLabel(kb) {
    if (kb <= 0) return "No knockback";
    if (kb <= 1.5) return "Extremely weak";
    if (kb <= 3) return "Very weak";
    if (kb <= 4) return "Weak";
    if (kb <= 6) return "Average";
    if (kb <= 7) return "Strong";
    if (kb <= 9) return "Very strong";
    if (kb <= 11) return "Extremely strong";
    return "Insane";
  }

  function primaryStatChip(item) {
    const st = item.st;
    if (!st) return "";
    if (st.dmg) {
      const cls = st.cls ? ` ${st.cls}` : "";
      return `<span class="stat-chip dmg">${st.dmg}${esc(cls)}</span>`;
    }
    if (st.def !== undefined) return `<span class="stat-chip def">${st.def} DEF</span>`;
    if (st.pick) return `<span class="stat-chip tool">${esc(st.pick)} Pick</span>`;
    if (st.axe) return `<span class="stat-chip tool">${esc(st.axe)} Axe</span>`;
    if (st.hammer) return `<span class="stat-chip tool">${esc(st.hammer)} Ham</span>`;
    if (st.fish) return `<span class="stat-chip tool">${esc(st.fish)} Fish</span>`;
    if (st.hp) return `<span class="stat-chip heal">+${st.hp} HP</span>`;
    if (st.mp) return `<span class="stat-chip def">+${st.mp} MP</span>`;
    if (st.bait) return `<span class="stat-chip tool">${esc(st.bait)} Bait</span>`;
    return "";
  }

  function sourceDotsHtml(item) {
    const dots = [];
    const hasStd = item.rec && item.rec.some((r) => !r.sh);
    const hasShim = item.rec && item.rec.some((r) => r.sh);
    if (hasStd) dots.push('<span class="src-dot">Craft</span>');
    if (hasShim) dots.push('<span class="src-dot sh">Shimmer</span>');
    if (item.drops && item.drops.length) dots.push('<span class="src-dot">Drop</span>');
    if (item.loot && item.loot.length) dots.push('<span class="src-dot">Loot</span>');
    if (item.buy) dots.push('<span class="src-dot">Buy</span>');
    return dots.join("");
  }

  function formatCoinsHtml(costStr) {
    if (!costStr) return "";
    return costStr
      .split(" ")
      .map((part) => `<span class="c-${esc(part.slice(-1))}">${esc(part)}</span>`)
      .join(" ");
  }

  function renderStationPillHtml(stationName) {
    const benches = resolveStationItems(stationName);
    const conds = TD.extractStationConditions ? TD.extractStationConditions(stationName) : [];
    const condHtml = conds.length ? ` <span class="station-pill">+ ${esc(conds.join(" + "))}</span>` : "";
    if (!benches.length) return `<span class="station-pill">@ ${esc(stationName)}</span>`;
    if (benches.length === 1) {
      return `<button type="button" class="station-pill" data-open="${esc(benches[0].name)}">@ ${esc(stationName)}</button>`;
    }
    return `<span class="station-pill-group">@ ${benches
      .map((b) => `<button type="button" class="station-pill" data-open="${esc(b.name)}">${esc(b.name)}</button>`)
      .join('<span class="crumb-sep">/</span>')}${condHtml}</span>`;
  }

  function renderIngredientRow(ingName, qty) {
    const resolved = resolveItemByName(ingName);
    const isGroup = !!ANY_GROUPS[ingName];
    const hint = getQuickHint(ingName);
    return `
      <button type="button" class="ing-row" ${isGroup ? `data-group="${esc(ingName)}"` : `data-open="${esc(resolved ? resolved.name : ingName)}"`}>
        <span class="ing-left">
          <span class="sprite-box">${spriteHtml(resolved, ingName)}</span>
          <span class="ing-name ${resolved ? rarityClass(resolved.r) : ""}">${esc(ingName)}</span>
          <span class="ing-qty">×${qty}</span>
        </span>
        ${hint ? `<span class="ing-hint">${esc(hint)}</span>` : ""}
      </button>
    `;
  }

  // Floating in-game Terraria tooltip
  function buildTerrariaTooltipHtml(type, key) {
    if (type === "boss") {
      const b = bossByName.get(key) || bossByAlias.get(String(key).toLowerCase());
      if (!b) return "";
      return `
        <div class="tt-name" style="color:var(--boss)">${esc(b.name)}</div>
        <div class="tt-line">${esc(b.tier)} Boss${b.hp ? ` · ${esc(b.hp)} HP` : ""}</div>
        <div class="tt-get">${esc(b.shortSpawn)}</div>
      `;
    }
    if (type === "set") {
      const s = ARMOR_SETS[key];
      if (!s) return "";
      const pieces = (s.pieces || []).map(resolveItemByName).filter(Boolean);
      const maxR = pieces.length ? Math.max(...pieces.map((p) => p.r | 0)) : 0;
      return `
        <div class="tt-name" style="color:${rarityHex(maxR)}">${esc(key)}</div>
        <div class="tt-line">${esc(s.def)} total defense (${pieces.length} pieces)</div>
        ${s.bonus && s.bonus.length ? `<div class="tt-fx">Set bonus: ${esc(s.bonus[0])}</div>` : ""}
      `;
    }
    const it = resolveItemByName(key);
    if (!it) return "";
    const st = it.st || {};
    const lines = [];
    if (st.dmg !== undefined) {
      const clsWord = st.cls ? `${st.cls.toLowerCase()} ` : "";
      lines.push(`${st.dmg} ${clsWord}damage`);
    }
    if (st.crit !== undefined) lines.push(`${st.crit}% critical strike chance`);
    if (st.spd !== undefined && it.cat === "weapons") lines.push(`${useTimeLabel(st.spd)} speed`);
    if (st.kb !== undefined) lines.push(`${kbLabel(st.kb)} knockback`);
    if (st.mana !== undefined) lines.push(`Uses ${st.mana} mana`);
    if (it.cat === "armor" || it.cat === "accessories") lines.push("Equipable");
    if (st.def !== undefined) lines.push(`${st.def} defense`);
    if (st.pick) lines.push(`${st.pick} pickaxe power`);
    if (st.axe) lines.push(`${st.axe} axe power`);
    if (st.hammer) lines.push(`${st.hammer} hammer power`);
    if (st.fish) lines.push(`${st.fish} fishing power`);
    if (st.hp) lines.push(`Restores ${st.hp} life`);
    if (st.mp) lines.push(`Restores ${st.mp} mana`);

    const getHint = getQuickHint(it.name);
    const fx = (it.fx || []).slice(0, 2);
    return `
      <div class="tt-name" style="color:${rarityHex(it.r)}">${esc(it.name)}</div>
      ${lines.map((l) => `<div class="tt-line">${esc(l)}</div>`).join("")}
      ${getHint ? `<div class="tt-get">${esc(getHint)}</div>` : ""}
      ${fx.map((f) => `<div class="tt-fx">${esc(f)}</div>`).join("")}
    `;
  }

  let activeTooltipKey = "";
  function showTooltip(type, key, x, y) {
    if (!TD.canHover()) return;
    const cacheKey = `${type}:${key}`;
    if (cacheKey !== activeTooltipKey) {
      const html = buildTerrariaTooltipHtml(type, key);
      if (!html) {
        hideTooltip();
        return;
      }
      activeTooltipKey = cacheKey;
      el.tTooltip.innerHTML = html;
    }
    el.tTooltip.classList.remove("hidden");
    positionTooltip(x, y);
  }

  function positionTooltip(x, y) {
    if (!TD.canHover() || el.tTooltip.classList.contains("hidden")) return;
    const pad = 12;
    const rect = el.tTooltip.getBoundingClientRect();
    let left = x + 16;
    let top = y + 16;
    if (left + rect.width + pad > window.innerWidth) left = Math.max(pad, x - rect.width - 14);
    if (top + rect.height + pad > window.innerHeight) top = Math.max(pad, window.innerHeight - rect.height - pad);
    el.tTooltip.style.left = `${left}px`;
    el.tTooltip.style.top = `${top}px`;
  }

  function hideTooltip() {
    activeTooltipKey = "";
    el.tTooltip.classList.add("hidden");
  }

  // Pinned bookmarks drawer & Any-Group modal
  function saveWatchlist() {
    saveJson("terrariadex_watchlist", state.watchlist);
    el.watchlistCount.textContent = String(state.watchlist.length);
  }

  function renderWatchlist() {
    el.watchlistCount.textContent = String(state.watchlist.length);
    if (!state.watchlist.length) {
      el.watchlistBody.innerHTML = '<div class="empty-note">Pin items or bosses to keep quick bookmarks here.</div>';
      return;
    }
    const clearHtml =
      state.watchlist.length > 1
        ? '<div class="drawer-toolbar"><button type="button" class="text-btn" data-clear-pins="1">Clear all pinned</button></div>'
        : "";
    el.watchlistBody.innerHTML =
      clearHtml +
      state.watchlist
        .map((key) => {
          if (key.startsWith("ref:")) {
            const refId = key.slice(4);
            const rp = (TD.REFERENCE_PAGES || []).find((p) => p.id === refId);
            if (!rp) return "";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-ref-open="${esc(rp.id)}">
                  <span class="sprite-box" style="color:${esc(rp.color || "var(--accent)")};font-size:15px;">${esc(rp.icon || "✦")}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(rp.short || rp.name)}</span>
                    <span class="mod-pool-pill">REF</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          if (key.startsWith("boss:")) {
            const b = bossByName.get(key.slice(5));
            if (!b) return "";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-boss="${esc(b.name)}">
                  <span class="sprite-box">${spriteHtml(b)}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(b.name)}</span>
                    <span class="boss-pill">BOSS</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          if (key.startsWith("npc:")) {
            const n = npcByName.get(key.slice(4));
            if (!n) return "";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-npc="${esc(n.name)}">
                  <span class="sprite-box">${spriteHtml(n)}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(n.name)}</span>
                    <span class="npc-pill">NPC</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          if (key.startsWith("event:")) {
            const ev = eventByName.get(key.slice(6));
            if (!ev) return "";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-event="${esc(ev.name)}">
                  <span class="sprite-box">${spriteHtml(ev)}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(ev.name)}</span>
                    <span class="event-pill">EVENT</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          if (key.startsWith("buff:")) {
            const bf = buffByName.get(key.slice(5));
            if (!bf) return "";
            const pCls = bf.kind === "Debuff" ? "buff-pill debuff" : bf.kind === "Flask" ? "buff-pill flask" : "buff-pill";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-buff="${esc(bf.name)}">
                  <span class="sprite-box">${spriteHtml(bf)}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(bf.name)}</span>
                    <span class="${pCls}">${esc(bf.kind)}</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          if (key.startsWith("biome:")) {
            const bm = biomeByName.get(key.slice(6));
            if (!bm) return "";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-biome="${esc(bm.name)}">
                  <span class="sprite-box">${spriteHtml(bm)}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(bm.name)}</span>
                    <span class="biome-pill">BIOME</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          if (key.startsWith("enemy:")) {
            const en = enemyByName.get(key.slice(6));
            if (!en) return "";
            return `
              <div class="drawer-row">
                <button type="button" class="drawer-row-btn" data-enemy="${esc(en.name)}">
                  <span class="sprite-box">${spriteHtml(en)}</span>
                  <span class="row-title" style="display:flex;align-items:center;gap:5px;">
                    <span>${esc(en.name)}</span>
                    <span class="enemy-pill">ENEMY</span>
                  </span>
                </button>
                <button type="button" class="icon-btn" data-unpin="${esc(key)}" title="Unpin">✕</button>
              </div>
            `;
          }
          const it = byName.get(key);
          if (!it) return "";
          return `
            <div class="drawer-row">
              <button type="button" class="drawer-row-btn" data-open="${esc(it.name)}">
                <span class="sprite-box">${spriteHtml(it)}</span>
                <span class="row-title ${rarityClass(it.r)}">${esc(it.name)}</span>
              </button>
              ${primaryStatChip(it)}
              <button type="button" class="icon-btn" data-unpin="${esc(it.name)}" title="Unpin">✕</button>
            </div>
          `;
        })
        .join("");
  }

  let groupModalLastFocus = null;
  function openGroupModal(groupName) {
    groupModalLastFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null;
    const members = ANY_GROUPS[groupName] || [];
    el.groupModalTitle.textContent = `${groupName} (${members.length} valid items)`;
    el.groupModalBody.innerHTML = members
      .map((name) => {
        const it = byName.get(name);
        return `<button type="button" class="used-card" data-open="${esc(name)}"><span class="sprite-box">${spriteHtml(it, name)}</span><span class="row-title ${it ? rarityClass(it.r) : ""}">${esc(name)}</span></button>`;
      })
      .join("");
    el.groupModal.classList.remove("hidden");
    el.closeGroupModalBtn.focus();
  }

  function closeGroupModal(restoreFocus = true) {
    el.groupModal.classList.add("hidden");
    if (restoreFocus && groupModalLastFocus && groupModalLastFocus.isConnected) {
      groupModalLastFocus.focus();
    }
    groupModalLastFocus = null;
  }

  function syncDrawerBackdrop() {
    if (!el.drawerBackdrop) return;
    const anyOpen =
      !el.watchlistDrawer.classList.contains("hidden") ||
      !el.pgDrawer.classList.contains("hidden");
    el.drawerBackdrop.classList.toggle("hidden", !anyOpen);
  }

  Object.assign(TD, {
    esc,
    highlightNumbersHtml,
    encodeWikiFile,
    spriteUrl,
    spriteHtml,
    rarityClass,
    rarityHex,
    useTimeLabel,
    kbLabel,
    primaryStatChip,
    sourceDotsHtml,
    formatCoinsHtml,
    renderStationPillHtml,
    renderIngredientRow,
    buildTerrariaTooltipHtml,
    showTooltip,
    positionTooltip,
    hideTooltip,
    syncDrawerBackdrop,
    saveWatchlist,
    renderWatchlist,
    openGroupModal,
    closeGroupModal,
    openDemoModal,
    closeDemoModal,
  });
})();
