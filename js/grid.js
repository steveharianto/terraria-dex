/* TerrariaDex — Lazily-Built Progression Grid Matrix & Slide-Over Drawer */
(() => {
  "use strict";

  const TD = window.TerrariaDex;
  if (!TD) return;

  const {
    BANDS,
    PG_COLS,
    ITEMS,
    ARMOR_SETS,
    bossByName,
    bossByAlias,
    bagToBoss,
    el,
    resolveItemByName,
    pickPrimaryRecipe,
    getQuickHint,
    esc,
    highlightNumbersHtml,
    spriteHtml,
    rarityClass,
    rarityHex,
    primaryStatChip,
    renderIngredientRow,
    showTooltip,
    positionTooltip,
    hideTooltip,
    openGroupModal,
  } = TD;

  let pgBuilt = false;
  const pgLimits = new Map();
  let pgGridData = null;
  let pgHighlightedBand = "";
  let pgActiveSel = null;

  function bandOf(r) {
    const v = Number(r) | 0;
    if (v <= 1) return 0;
    if (v >= 10) return 9;
    return v - 1;
  }

  const bossBandMap = new Map();
  for (const b of BANDS) {
    for (const bn of b.bosses) bossBandMap.set(bn, b.id);
  }

  function bandOfItem(it) {
    const r = Number(it.r) | 0;
    if (r === -12 || r === -13) {
      if (it.loot) {
        for (const l of it.loot) {
          const bn = bagToBoss.get(l.src);
          if (bn && bossBandMap.has(bn)) return bossBandMap.get(bn);
        }
      }
      if (it.drops) {
        for (const d of it.drops) {
          const b = bossByAlias.get(d.src.toLowerCase());
          if (b && bossBandMap.has(b.name)) return bossBandMap.get(b.name);
        }
      }
      return it.hm ? 7 : 1;
    }
    return bandOf(r);
  }

  function maxNumInStr(s) {
    const m = String(s || "").match(/\d+/g);
    return m ? Math.max(...m.map(Number)) : 0;
  }

  function ensureProgressionGridBuilt() {
    if (pgBuilt) return;
    pgBuilt = true;

    pgGridData = Array.from({ length: BANDS.length }, () => ({
      Melee: [], Ranged: [], Magic: [], Summon: [], Armor: [], Acc: [],
    }));

    for (const it of ITEMS) {
      const b = bandOfItem(it);
      if (it.cat === "weapons" && it.st && it.st.cls && pgGridData[b][it.st.cls]) {
        pgGridData[b][it.st.cls].push(it);
      } else if (it.cat === "accessories") {
        pgGridData[b].Acc.push(it);
      }
    }

    for (const [setName, setObj] of Object.entries(ARMOR_SETS)) {
      const pieces = (setObj.pieces || []).map(resolveItemByName).filter(Boolean);
      const maxR = pieces.length ? Math.max(...pieces.map((p) => p.r | 0)) : 0;
      const maxDef = maxNumInStr(setObj.def);
      pgGridData[bandOf(maxR)].Armor.push({
        kind: "set",
        name: setName,
        set: setObj,
        pieces,
        rep: pieces[0] || null,
        maxR,
        maxDef,
      });
    }

    for (const row of pgGridData) {
      for (const cls of ["Melee", "Ranged", "Magic", "Summon"]) {
        row[cls].sort((a, b) => ((b.st?.dmg || 0) - (a.st?.dmg || 0)) || a.name.localeCompare(b.name));
      }
      row.Armor.sort((a, b) => (b.maxDef - a.maxDef) || a.name.localeCompare(b.name));
      row.Acc.sort(
        (a, b) => ((b.st?.def || 0) - (a.st?.def || 0)) || ((b.fx?.length || 0) - (a.fx?.length || 0)) || a.name.localeCompare(b.name)
      );
    }

    el.pgStageSelect.innerHTML =
      '<option value="">All stages (no highlight)</option>' +
      BANDS.map((b) => `<option value="${b.id}">Stage ${b.id}: ${esc(b.label)} (${esc(b.rule)})</option>`).join("");

    if (el.pgMobileClassBar) {
      const mobileCols = [
        ["all", "All"],
        ["Melee", "Melee"],
        ["Ranged", "Ranged"],
        ["Magic", "Magic"],
        ["Summon", "Summon"],
        ["Armor", "Armor"],
        ["Acc", "Acc"],
      ];
      el.pgMobileClassBar.innerHTML = mobileCols
        .map(([key, lbl]) => `<button type="button" role="tab" aria-selected="${key === "all"}" class="pg-cls-pill${key === "all" ? " active" : ""}" data-pg-filter="${key}">${lbl}</button>`)
        .join("");
    }

    renderPgMatrix();
  }

  function pgStatLabel(entry, col) {
    if (col === "Armor") return `${entry.maxDef} DEF`;
    if (col === "Acc") {
      if (entry.st?.def) return `${entry.st.def} DEF`;
      if (entry.fx?.length) return `${entry.fx.length} FX`;
      return "ACC";
    }
    return entry.st?.dmg != null ? `${entry.st.dmg}` : "—";
  }

  function renderPgCell(bandId, col) {
    const list = pgGridData[bandId][col];
    if (!list.length) return '<span style="color:var(--dim);font-size:12px;">—</span>';
    const key = `${bandId}:${col}`;
    const limit = pgLimits.get(key) || 4;
    const shown = list.slice(0, limit);
    const rem = list.length - shown.length;
    const lazy = bandId >= 2 || limit > 4;

    let html = '<div class="pg-cell-grid">';
    for (const entry of shown) {
      const isSet = entry.kind === "set";
      const sprItem = isSet ? (entry.rep || entry.pieces[0]) : entry;
      const type = isSet ? "set" : "item";
      const rCol = rarityHex(isSet ? entry.maxR : entry.r);
      const sel = pgActiveSel && pgActiveSel.type === type && pgActiveSel.key === entry.name ? " active" : "";
      html += `
        <button type="button" class="pg-tile${sel}" data-pg-type="${type}" data-pg-key="${esc(entry.name)}" style="border-top:3px solid ${rCol}" aria-label="${esc(entry.name)}">
          <div class="pg-tile-img">${spriteHtml(sprItem, entry.name, false, lazy)}</div>
          <span class="pg-tile-stat">${esc(pgStatLabel(entry, col))}</span>
        </button>
      `;
    }
    if (rem > 0) {
      const nextStep = limit === 4 ? Math.min(28, list.length) : list.length;
      html += `<button type="button" class="pg-tile-more" data-pg-expand="${esc(key)}" data-pg-next="${nextStep}" title="Show more (${rem} remaining)">+${rem}</button>`;
    } else if (limit > 4 && list.length > 4) {
      html += `<button type="button" class="pg-tile-more" data-pg-collapse="${esc(key)}" title="Collapse to top 4">−</button>`;
    }
    html += "</div>";
    return html;
  }

  function renderPgMatrix() {
    let html = "";
    for (const b of BANDS) {
      const isHl = pgHighlightedBand !== "" && Number(pgHighlightedBand) === b.id;
      const isDim = pgHighlightedBand !== "" && Number(pgHighlightedBand) !== b.id;
      const cls = isHl ? "highlighted" : isDim ? "dimmed" : "";
      const bossHtml = b.bosses
        .map((bn) => `<button type="button" class="pg-boss-chip" data-pg-type="boss" data-pg-key="${esc(bn)}">${esc(bn)}</button>`)
        .join("");

      html += `<tr class="${cls}" data-band="${b.id}">
        <th class="pg-row-hdr" scope="row">
          <div class="pg-stage-num">Stage ${b.id}</div>
          <div class="pg-stage-name">${esc(b.label)}</div>
          <div class="pg-stage-rule">≈ by rarity (${esc(b.rule)})</div>
          ${bossHtml ? `<div class="pg-boss-chips">${bossHtml}</div>` : ""}
        </th>`;
      for (const col of PG_COLS) {
        html += `<td data-pg-cell="${b.id}:${col}" data-pg-col-name="${col}">${renderPgCell(b.id, col)}</td>`;
      }
      html += "</tr>";
    }
    el.pgMatrixBody.innerHTML = html;
  }

  function openPgDrawer(type, key) {
    pgActiveSel = { type, key };
    for (const tile of el.pgMatrixBody.querySelectorAll(".pg-tile")) {
      tile.classList.toggle("active", tile.dataset.pgType === type && tile.dataset.pgKey === key);
    }

    if (type === "boss") {
      const b = bossByName.get(key);
      if (!b) return;
      el.pgDrawerTitle.textContent = b.name;
      el.pgDrawerBody.innerHTML = `
        <div style="display:flex;align-items:center;gap:12px;">
          <div class="hero-sprite boss-sprite" style="width:56px;height:56px;">${spriteHtml(b, b.name, true)}</div>
          <div>
            <div style="font-weight:800;font-size:16px;color:var(--boss);text-shadow:var(--outline);">${esc(b.name)}</div>
            <div style="font-size:12px;color:var(--muted);">${esc(b.tier)} Boss${b.hp ? ` · ${esc(b.hp)} HP` : ""}</div>
          </div>
        </div>
        <div class="card" style="margin:0;">
          <div class="cond-lbl">How to Spawn</div>
          <div style="font-size:13px;margin-bottom:8px;">${esc(b.shortSpawn)}</div>
          <ul class="spawn-list">${b.methods.map((m) => `<li>${highlightNumbersHtml(m)}</li>`).join("")}</ul>
        </div>
        <button type="button" class="t-btn active" data-goto-boss="${esc(b.name)}" style="justify-content:center;">Open Full Boss Page →</button>
      `;
      el.pgDrawer.classList.remove("hidden");
      TD.syncDrawerBackdrop();
      return;
    }

    if (type === "set") {
      const s = ARMOR_SETS[key];
      if (!s) return;
      const firstPiece = s.pieces && s.pieces[0];
      el.pgDrawerTitle.textContent = key;
      el.pgDrawerBody.innerHTML = `
        <div style="display:flex;align-items:center;gap:10px;">
          <span class="stat-chip def">Total ${esc(s.def)} DEF</span>
          <span class="tag-badge">${(s.pieces || []).length} pieces</span>
        </div>
        ${s.bonus && s.bonus.length ? `<div class="fx-list">${s.bonus.map((b) => `<div class="fx-row">${highlightNumbersHtml(b)}</div>`).join("")}</div>` : ""}
        <div class="ing-list">
          ${(s.pieces || [])
            .map((pName) => {
              const pit = resolveItemByName(pName);
              return `
                <button type="button" class="ing-row" data-goto-item="${esc(pName)}">
                  <span class="ing-left">
                    <span class="sprite-box">${spriteHtml(pit, pName)}</span>
                    <span class="ing-name ${pit ? rarityClass(pit.r) : ""}">${esc(pName)}</span>
                  </span>
                  <span class="ing-hint">${pit && pit.st?.def !== undefined ? `${pit.st.def} DEF` : ""}</span>
                </button>
              `;
            })
            .join("")}
        </div>
        ${firstPiece ? `<button type="button" class="t-btn active" data-goto-item="${esc(firstPiece)}" style="justify-content:center;">Open Full Wiki Page →</button>` : ""}
      `;
      el.pgDrawer.classList.remove("hidden");
      TD.syncDrawerBackdrop();
      return;
    }

    const it = resolveItemByName(key);
    if (!it) return;
    const rec = pickPrimaryRecipe(it);
    el.pgDrawerTitle.textContent = it.name;
    el.pgDrawerBody.innerHTML = `
      <div style="display:flex;align-items:center;gap:12px;">
        <div class="hero-sprite" style="width:52px;height:52px;">${spriteHtml(it, it.name, true)}</div>
        <div style="min-width:0;flex:1;">
          <div style="font-size:16px;font-weight:800;text-shadow:var(--outline);" class="${rarityClass(it.r)}">${esc(it.name)}</div>
          <div style="margin-top:4px;display:flex;flex-wrap:wrap;gap:5px;">${primaryStatChip(it)}</div>
        </div>
      </div>
      ${it.fx && it.fx.length ? `<div class="fx-list">${it.fx.map((f) => `<div class="fx-row">${highlightNumbersHtml(f)}</div>`).join("")}</div>` : ""}
      ${
        rec
          ? `<div class="card" style="margin:0;">
              <div class="card-head"><span class="card-title">Craft</span><span class="station-pill">@ ${esc(rec.st)}</span></div>
              <div class="ing-list">${rec.ings.map(([n, q]) => renderIngredientRow(n, q)).join("")}</div>
            </div>`
          : `<div class="card" style="margin:0;"><div class="cond-lbl">How to Get</div><div>${esc(getQuickHint(it.name))}</div></div>`
      }
      <div style="display:flex;gap:8px;">
        <button type="button" class="t-btn active" data-goto-item="${esc(it.name)}" style="flex:1;justify-content:center;">Open in Wiki →</button>
        <button type="button" class="t-btn" data-goto-graph="${esc(it.name)}" style="flex:1;justify-content:center;">Crafting Graph →</button>
      </div>
    `;
    el.pgDrawer.classList.remove("hidden");
    TD.syncDrawerBackdrop();
  }

  function initGrid() {
    el.pgStageSelect.addEventListener("change", () => {
      pgHighlightedBand = el.pgStageSelect.value;
      for (const tr of el.pgMatrixBody.querySelectorAll("tr")) {
        const bid = Number(tr.dataset.band);
        tr.classList.toggle("highlighted", pgHighlightedBand !== "" && bid === Number(pgHighlightedBand));
        tr.classList.toggle("dimmed", pgHighlightedBand !== "" && bid !== Number(pgHighlightedBand));
      }
      if (pgHighlightedBand !== "") {
        const target = el.pgMatrixBody.querySelector(`tr[data-band="${pgHighlightedBand}"]`);
        if (target) target.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    });

    el.pgMatrixBody.addEventListener("click", (e) => {
      const exp = e.target.closest("[data-pg-expand]");
      if (exp) {
        const key = exp.dataset.pgExpand;
        pgLimits.set(key, Number(exp.dataset.pgNext));
        const [bid, col] = key.split(":");
        const td = el.pgMatrixBody.querySelector(`td[data-pg-cell="${key}"]`);
        if (td) td.innerHTML = renderPgCell(Number(bid), col);
        return;
      }
      const colBtn = e.target.closest("[data-pg-collapse]");
      if (colBtn) {
        const key = colBtn.dataset.pgCollapse;
        pgLimits.delete(key);
        const [bid, col] = key.split(":");
        const td = el.pgMatrixBody.querySelector(`td[data-pg-cell="${key}"]`);
        if (td) td.innerHTML = renderPgCell(Number(bid), col);
        return;
      }
      const tile = e.target.closest("[data-pg-type]");
      if (tile) {
        hideTooltip();
        openPgDrawer(tile.dataset.pgType, tile.dataset.pgKey);
      }
    });

    el.pgMatrixBody.addEventListener("mouseover", (e) => {
      const tile = e.target.closest("[data-pg-type]");
      if (tile) showTooltip(tile.dataset.pgType, tile.dataset.pgKey, e.clientX, e.clientY);
    });
    el.pgMatrixBody.addEventListener("mousemove", (e) => {
      if (e.target.closest("[data-pg-type]")) positionTooltip(e.clientX, e.clientY);
      else hideTooltip();
    });
    el.pgMatrixBody.addEventListener("mouseleave", hideTooltip);

    if (el.pgMobileClassBar) {
      el.pgMobileClassBar.addEventListener("click", (e) => {
        const pill = e.target.closest("[data-pg-filter]");
        if (!pill || !el.pgMatrix) return;
        const val = pill.dataset.pgFilter;
        for (const p of el.pgMobileClassBar.querySelectorAll(".pg-cls-pill")) {
          const on = p === pill;
          p.classList.toggle("active", on);
          p.setAttribute("aria-selected", String(on));
        }
        if (val === "all") el.pgMatrix.removeAttribute("data-pg-col");
        else el.pgMatrix.setAttribute("data-pg-col", val);
      });
    }

    el.pgDrawerClose.addEventListener("click", () => {
      el.pgDrawer.classList.add("hidden");
      TD.syncDrawerBackdrop();
    });
    el.pgDrawerBody.addEventListener("click", (e) => {
      const gBoss = e.target.closest("[data-goto-boss]");
      if (gBoss) {
        el.pgDrawer.classList.add("hidden");
        TD.syncDrawerBackdrop();
        TD.setView("wiki", { skipHash: true });
        TD.selectBoss(gBoss.dataset.gotoBoss);
        return;
      }
      const gItem = e.target.closest("[data-goto-item]");
      if (gItem) {
        el.pgDrawer.classList.add("hidden");
        TD.syncDrawerBackdrop();
        TD.setView("wiki", { skipHash: true });
        TD.selectItem(gItem.dataset.gotoItem);
        return;
      }
      const gGraph = e.target.closest("[data-goto-graph]");
      if (gGraph) {
        el.pgDrawer.classList.add("hidden");
        TD.syncDrawerBackdrop();
        TD.setView("graph", { itemName: gGraph.dataset.gotoGraph });
        return;
      }
      const openBtn = e.target.closest("[data-open]");
      if (openBtn) openPgDrawer("item", openBtn.dataset.open);
      const grp = e.target.closest("[data-group]");
      if (grp) openGroupModal(grp.dataset.group);
    });
  }

  Object.assign(TD, {
    ensureProgressionGridBuilt,
    openPgDrawer,
    initGrid,
  });
})();
