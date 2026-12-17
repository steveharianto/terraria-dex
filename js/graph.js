/* TerrariaDex — Interactive 3-Column SVG Cubic-Bezier Crafting Graph */
(() => {
  "use strict";

  const TD = window.TerrariaDex;
  if (!TD) return;

  const {
    ITEMS,
    ANY_GROUPS,
    byName,
    usedIn,
    searchMeta,
    state,
    el,
    resolveItemByName,
    pickPrimaryRecipe,
    shimmerRecipes,
    orderedRecipes,
    getQuickHint,
    scoreMeta,
    esc,
    spriteHtml,
    rarityClass,
    primaryStatChip,
    renderStationPillHtml,
    showTooltip,
    positionTooltip,
    hideTooltip,
    openGroupModal,
  } = TD;

  function cubicPoint(t, p0, p1, p2, p3) {
    const u = 1 - t;
    return u * u * u * p0 + 3 * u * u * t * p1 + 3 * u * t * t * p2 + t * t * t * p3;
  }

  function createGraphController(opts) {
    const { stageEl, wrapEl, embedded, onRecenterItem } = opts;
    const gState = {
      focus: "Zenith",
      recIdx: 0,
      expanded: new Set(),
      rightExpanded: false,
      history: ["Zenith"],
      trail: ["Zenith"],
      edges: [],
      rafId: 0,
    };

    const MAX_RIGHT = embedded ? 14 : 24;
    const MAX_SPRITES = embedded ? 44 : 64;

    function buildModel() {
      const focusItem = resolveItemByName(gState.focus) || byName.get("Zenith") || ITEMS[0];
      const recs = orderedRecipes(focusItem);
      if (gState.recIdx >= recs.length) gState.recIdx = 0;
      const activeRec = recs[gState.recIdx] || null;
      const edges = [];
      const depthCols = [];
      const prefix = embedded ? "eg_" : "fg_";
      const centerId = `${prefix}center`;

      if (activeRec) {
        const d1 = [];
        activeRec.ings.forEach(([ingName, qty], i) => {
          const nodeId = `${prefix}L1_${i}`;
          const ingIt = resolveItemByName(ingName);
          const craftRec = ingIt ? (pickPrimaryRecipe(ingIt) || shimmerRecipes(ingIt)[0] || null) : null;
          d1.push({
            id: nodeId,
            name: ingName,
            item: ingIt,
            qty: qty || 1,
            shimmer: !!activeRec.sh,
            craftRec,
            parentId: centerId,
            parentName: focusItem.name,
          });
          edges.push({ fromId: nodeId, toId: centerId, qty: qty || 1, kind: activeRec.sh ? "shimmer" : "craft" });
        });
        depthCols.push(d1);

        let curDepth = 1;
        while (curDepth <= 4) {
          const parents = depthCols[curDepth - 1];
          const nextNodes = [];
          for (const pNode of parents) {
            if (!gState.expanded.has(pNode.id) || !pNode.craftRec) continue;
            pNode.craftRec.ings.forEach(([subName, subQty], j) => {
              const subId = `${pNode.id}_${j}`;
              const subIt = resolveItemByName(subName);
              const subRec =
                subIt && subName !== focusItem.name && subName !== pNode.name
                  ? (pickPrimaryRecipe(subIt) || shimmerRecipes(subIt)[0] || null)
                  : null;
              nextNodes.push({
                id: subId,
                name: subName,
                item: subIt,
                qty: subQty || 1,
                shimmer: !!pNode.craftRec.sh,
                craftRec: subRec,
                parentId: pNode.id,
                parentName: pNode.name,
              });
              edges.push({
                fromId: subId,
                toId: pNode.id,
                qty: subQty || 1,
                kind: pNode.craftRec.sh ? "shimmer" : "craft",
              });
            });
          }
          if (!nextNodes.length) break;
          depthCols.push(nextNodes);
          curDepth++;
        }
      }

      const usedAll = usedIn.get(focusItem.name) || [];
      const shownUsed = gState.rightExpanded ? usedAll : usedAll.slice(0, MAX_RIGHT);
      const rightNodes = shownUsed.map((u, i) => {
        const nodeId = `${prefix}R_${i}`;
        edges.push({ fromId: centerId, toId: nodeId, qty: u.qty || 1, kind: u.sh ? "shimmer" : "used" });
        return { id: nodeId, name: u.item.name, ...u };
      });

      return { focusItem, recs, activeRec, depthCols, usedAll, rightNodes, edges, centerId, prefix };
    }

    function sprBudget(nameOrItem, budget) {
      if (budget.count < MAX_SPRITES) {
        budget.count++;
        return spriteHtml(
          typeof nameOrItem === "string" ? null : nameOrItem,
          typeof nameOrItem === "string" ? nameOrItem : nameOrItem.name
        );
      }
      const lbl = typeof nameOrItem === "string" ? nameOrItem : nameOrItem.name;
      return `<span class="sprite-fallback">${esc(lbl.slice(0, 2).toUpperCase())}</span>`;
    }

    function renderNode(node, dir, budget) {
      const targetName = node.item ? node.item.name : (ANY_GROUPS[node.name]?.[0] || node.name);
      const disp = node.item || resolveItemByName(targetName);
      const cls = disp ? rarityClass(disp.r) : "";
      const subText =
        dir === "ing"
          ? (node.craftRec ? `@ ${node.craftRec.st}` : getQuickHint(node.name) || "Base material")
          : (node.sh ? "✦ Shimmer" : `@ ${node.st}`);
      const isExp = gState.expanded.has(node.id);
      const canExp = dir === "ing" && !!node.craftRec;
      const isGroup = !node.item && !!ANY_GROUPS[node.name];

      return `
        <div class="node-card ${node.shimmer || node.sh ? "shimmer" : ""}" id="${esc(node.id)}" data-tt-type="item" data-tt-key="${esc(targetName)}">
          <button type="button" class="node-main" ${isGroup ? `data-group="${esc(node.name)}"` : `data-gfocus="${esc(targetName)}"`}>
            <span class="sprite-box" style="width:28px;height:28px;">${sprBudget(node.item || node.name, budget)}</span>
            <span class="node-txt">
              <div class="node-name ${cls}">${esc(node.name)}</div>
              <div class="node-sub">${esc(subText)}</div>
            </span>
          </button>
          ${
            canExp
              ? `<button type="button" class="exp-btn ${isExp ? "open" : ""}" data-gtoggle="${esc(node.id)}" title="${isExp ? "Collapse" : "Expand"} sub-ingredients">${isExp ? "−" : "+"}</button>`
              : ""
          }
        </div>
      `;
    }

    function render() {
      const m = buildModel();
      gState.edges = m.edges;
      const budget = { count: 1 };

      let leftHtml = "";
      for (let d = m.depthCols.length - 1; d >= 0; d--) {
        const nodes = m.depthCols[d];
        if (d === 0) {
          leftHtml += `
            <div class="g-col left-col">
              <div class="g-col-head"><span>Ingredients</span><span>${nodes.length}</span></div>
              ${nodes.map((n) => renderNode(n, "ing", budget)).join("")}
            </div>
          `;
        } else {
          const groups = new Map();
          for (const n of nodes) {
            if (!groups.has(n.parentId)) groups.set(n.parentId, { parentName: n.parentName, list: [] });
            groups.get(n.parentId).list.push(n);
          }
          leftHtml += `
            <div class="g-col left-col">
              <div class="g-col-head"><span>Sub-tier ${d + 1}</span><span>${nodes.length}</span></div>
              ${[...groups.values()]
                .map(
                  (g) => `
                  <div class="parent-grp">
                    <div class="parent-grp-lbl">↳ ${esc(g.parentName)}</div>
                    ${g.list.map((n) => renderNode(n, "ing", budget)).join("")}
                  </div>
                `
                )
                .join("")}
            </div>
          `;
        }
      }
      if (!m.depthCols.length) {
        leftHtml = `
          <div class="g-col left-col">
            <div class="g-col-head"><span>Ingredients</span><span>0</span></div>
            <div class="empty-node">Non-crafted / base item</div>
          </div>
        `;
      }

      const fi = m.focusItem;
      const recTabsHtml =
        m.recs.length > 1
          ? `
            <div class="rec-tabs">
              ${m.recs
                .map(
                  (r, i) => `
                <button type="button" class="rec-tab ${r.sh ? "shimmer" : ""} ${i === gState.recIdx ? "active" : ""}" data-grec="${i}">
                  ${r.sh ? "✦ Shimmer" : `@ ${esc(r.st)}`}
                </button>
              `
                )
                .join("")}
            </div>
          `
          : "";

      const centerHtml = `
        <div class="center-col">
          ${recTabsHtml}
          <div class="center-node" id="${esc(m.centerId)}">
            <div class="center-top">
              <div class="center-spr">${spriteHtml(fi, fi.name, true)}</div>
              <div style="min-width:0;flex:1;">
                <div class="center-title ${rarityClass(fi.r)}">${esc(fi.name)}</div>
                <div class="center-stats">
                  ${primaryStatChip(fi)}
                  ${m.activeRec && m.activeRec.amt > 1 ? `<span class="qty-badge">×${m.activeRec.amt}</span>` : ""}
                </div>
              </div>
            </div>
            <div class="center-meta">
              ${
                m.activeRec
                  ? (m.activeRec.sh
                      ? `<span class="station-pill shimmer">✦ Shimmer Transmutation</span>`
                      : renderStationPillHtml(m.activeRec.st))
                  : `<span>${esc(getQuickHint(fi.name) || "Base item")}</span>`
              }
            </div>
          </div>
        </div>
      `;

      const moreCount = m.usedAll.length - m.rightNodes.length;
      const rightHtml = `
        <div class="g-col right-col">
          <div class="g-col-head"><span>Used in</span><span>${m.usedAll.length}</span></div>
          ${
            m.rightNodes.length
              ? m.rightNodes.map((n) => renderNode(n, "out", budget)).join("")
              : '<div class="empty-node">Final gear / not used</div>'
          }
          ${moreCount > 0 ? `<button type="button" class="more-node" data-gmore="1">+${moreCount} more</button>` : ""}
          ${gState.rightExpanded && m.usedAll.length > MAX_RIGHT ? '<button type="button" class="more-node" data-gless="1">Show fewer</button>' : ""}
        </div>
      `;

      stageEl.innerHTML = `
        <svg class="wires-svg" id="${esc(m.prefix)}wires" aria-hidden="true"></svg>
        <div class="left-cluster">${leftHtml}</div>
        ${centerHtml}
        ${rightHtml}
      `;

      if (!embedded) {
        renderGraphCrumbs();
        if (el.graphCollapseBtn) el.graphCollapseBtn.classList.toggle("hidden", gState.expanded.size === 0);
      } else {
        const embedColBtn = document.getElementById("embedCollapseBtn");
        if (embedColBtn) embedColBtn.classList.toggle("hidden", gState.expanded.size === 0);
      }
      scheduleRedraw();
    }

    function drawWires() {
      const prefix = embedded ? "eg_" : "fg_";
      const svg = document.getElementById(`${prefix}wires`);
      if (!svg || !stageEl.isConnected) return;
      const stageRect = stageEl.getBoundingClientRect();
      if (!stageRect.width && !stageRect.height) return;
      svg.setAttribute("width", String(stageEl.scrollWidth));
      svg.setAttribute("height", String(stageEl.scrollHeight));

      let paths = "";
      let labels = "";
      const centerId = `${prefix}center`;

      for (const edge of gState.edges) {
        const fromEl = document.getElementById(edge.fromId);
        const toEl = document.getElementById(edge.toId);
        if (!fromEl || !toEl) continue;

        const fr = fromEl.getBoundingClientRect();
        const tr = toEl.getBoundingClientRect();
        const x1 = fr.right - stageRect.left;
        const y1 = fr.top + fr.height / 2 - stageRect.top;
        const x2 = tr.left - stageRect.left;
        const y2 = tr.top + tr.height / 2 - stageRect.top;

        const dx = Math.max(28, Math.abs(x2 - x1) * 0.48);
        const cx1 = x1 + dx;
        const cx2 = x2 - dx;

        paths += `<path class="wire-path ${edge.kind}" data-from="${esc(edge.fromId)}" data-to="${esc(edge.toId)}" d="M ${x1.toFixed(1)} ${y1.toFixed(1)} C ${cx1.toFixed(1)} ${y1.toFixed(1)}, ${cx2.toFixed(1)} ${y2.toFixed(1)}, ${x2.toFixed(1)} ${y2.toFixed(1)}" />`;

        const t = edge.kind === "used" || edge.fromId === centerId ? 0.68 : 0.32;
        const lx = cubicPoint(t, x1, cx1, cx2, x2);
        const ly = cubicPoint(t, y1, y1, y2, y2);
        const txt = `×${edge.qty}`;
        const w = Math.max(24, txt.length * 7 + 10);
        labels += `
          <g class="wire-lbl" data-from="${esc(edge.fromId)}" data-to="${esc(edge.toId)}" transform="translate(${lx.toFixed(1)}, ${ly.toFixed(1)})">
            <rect class="wire-lbl-bg ${edge.kind}" x="${(-w / 2).toFixed(1)}" y="-9" width="${w}" height="18" rx="5" />
            <text class="wire-lbl-txt ${edge.kind}" x="0" y="0">${esc(txt)}</text>
          </g>
        `;
      }
      svg.innerHTML = paths + labels;
    }

    function centerViewport() {
      if (!wrapEl) return;
      const prefix = embedded ? "eg_" : "fg_";
      const centerNode = document.getElementById(`${prefix}center`);
      if (!centerNode) return;
      const wrapRect = wrapEl.getBoundingClientRect();
      const nodeRect = centerNode.getBoundingClientRect();
      const targetLeft = wrapEl.scrollLeft + (nodeRect.left - wrapRect.left) - (wrapEl.clientWidth - nodeRect.width) / 2;
      const targetTop = wrapEl.scrollTop + (nodeRect.top - wrapRect.top) - (wrapEl.clientHeight - nodeRect.height) / 2;
      wrapEl.scrollLeft = Math.max(0, targetLeft);
      if (wrapEl.scrollHeight > wrapEl.clientHeight) {
        wrapEl.scrollTop = Math.max(0, targetTop);
      }
    }

    function scheduleRedraw(shouldCenterMobile = false) {
      if (gState.rafId) cancelAnimationFrame(gState.rafId);
      gState.rafId = requestAnimationFrame(() => {
        gState.rafId = 0;
        drawWires();
        if (shouldCenterMobile && TD.isMobileViewport()) centerViewport();
      });
    }

    function recenter(name, ropts = {}) {
      const target = resolveItemByName(name);
      if (!target) return;
      const apply = () => {
        gState.focus = target.name;
        gState.recIdx = 0;
        gState.expanded.clear();
        gState.rightExpanded = false;
        if (!ropts.skipHistory) {
          if (gState.history[gState.history.length - 1] !== target.name) {
            gState.history.push(target.name);
          }
        }
        if (ropts.crumbIdx != null) {
          gState.trail = gState.trail.slice(0, ropts.crumbIdx + 1);
        } else {
          const ex = gState.trail.indexOf(target.name);
          if (ex >= 0) gState.trail = gState.trail.slice(0, ex + 1);
          else gState.trail.push(target.name);
          if (gState.trail.length > 8) gState.trail = gState.trail.slice(-8);
        }
        render();
        if (TD.isMobileViewport()) scheduleRedraw(true);
        stageEl.classList.remove("recentering");
        if (!embedded && state.view === "graph") {
          history.replaceState(null, "", `#view=graph&item=${encodeURIComponent(target.name)}`);
          if (TD.updatePageTitle) TD.updatePageTitle();
        }
      };

      if (ropts.skipAnim) {
        apply();
      } else {
        stageEl.classList.add("recentering");
        setTimeout(apply, 130);
      }
    }

    function renderGraphCrumbs() {
      el.graphBackBtn.disabled = gState.history.length <= 1;
      el.graphCrumbs.innerHTML = gState.trail
        .map((n, i) => {
          const cur = i === gState.trail.length - 1;
          return `${i > 0 ? '<span class="crumb-sep">›</span>' : ""}<button type="button" class="crumb-btn ${cur ? "current" : ""}" data-gcrumb="${i}">${esc(n)}</button>`;
        })
        .join("");
    }

    stageEl.addEventListener("click", (e) => {
      const tog = e.target.closest("[data-gtoggle]");
      if (tog) {
        const id = tog.dataset.gtoggle;
        if (gState.expanded.has(id)) gState.expanded.delete(id);
        else gState.expanded.add(id);
        render();
        return;
      }
      const rtab = e.target.closest("[data-grec]");
      if (rtab) {
        gState.recIdx = Number(rtab.dataset.grec);
        gState.expanded.clear();
        render();
        return;
      }
      if (e.target.closest("[data-gmore]")) {
        gState.rightExpanded = true;
        render();
        return;
      }
      if (e.target.closest("[data-gless]")) {
        gState.rightExpanded = false;
        render();
        return;
      }
      const grp = e.target.closest("[data-group]");
      if (grp) {
        openGroupModal(grp.dataset.group);
        return;
      }
      if (!embedded) {
        const openBtn = e.target.closest("[data-open]");
        if (openBtn) {
          hideTooltip();
          recenter(openBtn.dataset.open);
          return;
        }
      }
      const focusBtn = e.target.closest("[data-gfocus]");
      if (focusBtn) {
        hideTooltip();
        const target = focusBtn.dataset.gfocus;
        if (onRecenterItem) onRecenterItem(target);
        else recenter(target);
      }
    });

    let hoveredNodeId = "";
    function setWireHighlight(nodeId) {
      if (nodeId === hoveredNodeId) return;
      hoveredNodeId = nodeId;
      const prefix = embedded ? "eg_" : "fg_";
      const svg = document.getElementById(`${prefix}wires`);
      if (!svg) return;
      const items = svg.querySelectorAll(".wire-path, .wire-lbl");
      if (!nodeId) {
        for (const elNode of items) {
          elNode.classList.remove("wire-focus", "wire-dim");
        }
        return;
      }
      for (const elNode of items) {
        const hit = elNode.getAttribute("data-from") === nodeId || elNode.getAttribute("data-to") === nodeId;
        elNode.classList.toggle("wire-focus", hit);
        elNode.classList.toggle("wire-dim", !hit);
      }
    }

    stageEl.addEventListener("mouseover", (e) => {
      const card = e.target.closest("[data-tt-key]");
      if (card) {
        showTooltip(card.dataset.ttType || "item", card.dataset.ttKey, e.clientX, e.clientY);
        if (card.classList.contains("node-card") && card.id) setWireHighlight(card.id);
      } else {
        setWireHighlight("");
      }
    });
    stageEl.addEventListener("mousemove", (e) => {
      if (e.target.closest("[data-tt-key]")) positionTooltip(e.clientX, e.clientY);
      else hideTooltip();
    });
    stageEl.addEventListener("mouseleave", () => {
      hideTooltip();
      setWireHighlight("");
    });

    let resizeObserver = null;
    if (typeof ResizeObserver !== "undefined" && wrapEl) {
      resizeObserver = new ResizeObserver(scheduleRedraw);
      resizeObserver.observe(wrapEl);
    }

    // Desktop drag-to-pan on empty graph canvas
    let panState = null;
    const onPanDown = (e) => {
      if (e.button !== 0 || !wrapEl) return;
      if (e.target.closest("button, a, input, select")) return;
      panState = { x: e.clientX, y: e.clientY, left: wrapEl.scrollLeft, top: wrapEl.scrollTop };
      wrapEl.classList.add("panning");
    };
    const onPanMove = (e) => {
      if (!panState || !wrapEl) return;
      wrapEl.scrollLeft = panState.left - (e.clientX - panState.x);
      wrapEl.scrollTop = panState.top - (e.clientY - panState.y);
    };
    const onPanUp = () => {
      if (!panState || !wrapEl) return;
      panState = null;
      wrapEl.classList.remove("panning");
    };
    if (wrapEl) {
      wrapEl.addEventListener("mousedown", onPanDown);
      window.addEventListener("mousemove", onPanMove);
      window.addEventListener("mouseup", onPanUp);
    }

    return {
      get focus() {
        return gState.focus;
      },
      recenter,
      render,
      scheduleRedraw,
      centerViewport,
      collapseAll() {
        if (!gState.expanded.size) return;
        gState.expanded.clear();
        render();
      },
      back() {
        if (gState.history.length > 1) {
          gState.history.pop();
          const prev = gState.history[gState.history.length - 1];
          recenter(prev, { skipHistory: true });
        }
      },
      goCrumb(idx) {
        const n = gState.trail[idx];
        if (n) recenter(n, { crumbIdx: idx });
      },
      destroy() {
        if (gState.rafId) {
          cancelAnimationFrame(gState.rafId);
          gState.rafId = 0;
        }
        if (resizeObserver) {
          resizeObserver.disconnect();
          resizeObserver = null;
        }
        if (wrapEl) {
          wrapEl.removeEventListener("mousedown", onPanDown);
          window.removeEventListener("mousemove", onPanMove);
          window.removeEventListener("mouseup", onPanUp);
        }
      },
    };
  }

  const fullGraph = createGraphController({
    stageEl: el.graphStage,
    wrapEl: el.graphCanvasWrap,
    embedded: false,
  });

  function initGraph() {
    el.graphBackBtn.addEventListener("click", () => fullGraph.back());
    if (el.graphCenterBtn) {
      el.graphCenterBtn.addEventListener("click", () => fullGraph.centerViewport());
    }
    if (el.graphCollapseBtn) {
      el.graphCollapseBtn.addEventListener("click", () => fullGraph.collapseAll());
    }
    el.graphCrumbs.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-gcrumb]");
      if (btn) fullGraph.goCrumb(Number(btn.dataset.gcrumb));
    });
    el.graphOpenWikiBtn.addEventListener("click", () => {
      TD.setView("wiki", { skipHash: true });
      TD.selectItem(fullGraph.focus);
    });

    let jumpTimer = null;
    let jumpIdx = -1;
    function syncJumpActive() {
      const opts = el.graphJumpDd.querySelectorAll(".graph-jump-opt");
      opts.forEach((o, i) => {
        const on = i === jumpIdx;
        o.classList.toggle("active", on);
        if (on) o.scrollIntoView({ block: "nearest" });
      });
    }

    el.graphJumpInput.addEventListener("input", () => {
      clearTimeout(jumpTimer);
      jumpTimer = setTimeout(() => {
        const q = el.graphJumpInput.value.trim().toLowerCase();
        jumpIdx = -1;
        if (!q) {
          el.graphJumpDd.classList.remove("open");
          return;
        }
        const hits = [];
        for (const it of ITEMS) {
          const s = scoreMeta(searchMeta.get(it.id), q);
          if (s > 90) hits.push({ it, s });
        }
        hits.sort((a, b) => (b.s - a.s) || (TD.raritySortRank(b.it.r) - TD.raritySortRank(a.it.r)) || a.it.name.localeCompare(b.it.name));
        const top = hits.slice(0, 12);
        el.graphJumpDd.innerHTML = top.length
          ? top
              .map(
                ({ it }, i) => `
                <button type="button" class="graph-jump-opt${i === 0 ? " active" : ""}" data-gjump="${esc(it.name)}">
                  <span class="sprite-box" style="width:26px;height:26px;">${spriteHtml(it)}</span>
                  <span class="row-title ${rarityClass(it.r)}" style="flex:1;">${esc(it.name)}</span>
                  ${primaryStatChip(it)}
                </button>
              `
              )
              .join("")
          : '<div class="empty-note">No matching items.</div>';
        jumpIdx = top.length ? 0 : -1;
        el.graphJumpDd.classList.add("open");
      }, 40);
    });

    el.graphJumpInput.addEventListener("keydown", (e) => {
      if (!el.graphJumpDd.classList.contains("open")) return;
      const opts = el.graphJumpDd.querySelectorAll(".graph-jump-opt");
      if (e.key === "ArrowDown" && opts.length) {
        e.preventDefault();
        jumpIdx = (jumpIdx + 1) % opts.length;
        syncJumpActive();
      } else if (e.key === "ArrowUp" && opts.length) {
        e.preventDefault();
        jumpIdx = (jumpIdx - 1 + opts.length) % opts.length;
        syncJumpActive();
      } else if (e.key === "Enter" && opts.length) {
        e.preventDefault();
        const chosen = opts[jumpIdx >= 0 ? jumpIdx : 0];
        if (chosen) {
          el.graphJumpDd.classList.remove("open");
          el.graphJumpInput.value = "";
          fullGraph.recenter(chosen.dataset.gjump);
        }
      } else if (e.key === "Escape") {
        el.graphJumpDd.classList.remove("open");
      }
    });

    el.graphJumpDd.addEventListener("click", (e) => {
      const opt = e.target.closest("[data-gjump]");
      if (!opt) return;
      el.graphJumpDd.classList.remove("open");
      el.graphJumpInput.value = "";
      fullGraph.recenter(opt.dataset.gjump);
    });

    document.addEventListener("click", (e) => {
      if (!e.target.closest(".graph-jump-wrap")) el.graphJumpDd.classList.remove("open");
    });
  }

  Object.assign(TD, {
    createGraphController,
    fullGraph,
    initGraph,
  });
})();
