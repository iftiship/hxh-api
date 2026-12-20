const API_BASE = `${window.location.origin}/api/v1`;

const RESOURCES = [
  { key: "characters", label: "Characters", endpoint: "/characters", paginated: true, hasNenFilter: true },
  { key: "nen-types", label: "Nen Types", endpoint: "/nen-types", paginated: false },
  { key: "nen-techniques", label: "Nen Techniques", endpoint: "/nen-techniques", paginated: false },
  { key: "nen-abilities", label: "Nen Abilities", endpoint: "/nen-abilities", paginated: true, hasNenFilter: true },
  { key: "greed-island-cards", label: "Greed Island Cards", endpoint: "/greed-island-cards", paginated: true },
  { key: "affiliations", label: "Affiliations", endpoint: "/affiliations", paginated: false },
  { key: "battles", label: "Battles", endpoint: "/battles", paginated: true },
  { key: "locations", label: "Locations", endpoint: "/locations", paginated: false },
  { key: "arcs", label: "Arcs", endpoint: "/arcs", paginated: false },
  { key: "episodes", label: "Episodes", endpoint: "/episodes", paginated: true },
];

const DOC_GROUPS = [
  {
    id: "doc-characters",
    title: "Characters",
    routes: [
      { path: "/api/v1/characters", test: "/api/v1/characters?page=1&per_page=6", desc: "Paginated character list. Query: page, per_page, q, nen_type_id, status, affiliation_id, arc_id." },
      { path: "/api/v1/characters/{id}", test: "/api/v1/characters/2", desc: "Single character by integer ID (e.g. 1 = Gon, 2 = Killua, 3 = Kurapika)." },
      { path: "/api/v1/characters/{id}/full-profile", test: "/api/v1/characters/2/full-profile", desc: "Full expanded profile with Nen type, affiliations, abilities, battles, arc, and stats." },
      { path: "/api/v1/characters/{id}/abilities", test: "/api/v1/characters/3/abilities", desc: "All Hatsu abilities belonging to a character." },
      { path: "/api/v1/characters/{id}/affiliations", test: "/api/v1/characters/2/affiliations", desc: "All factions/groups connected to a character." },
      { path: "/api/v1/characters/{id}/battles", test: "/api/v1/characters/1/battles", desc: "Iconic battles involving a character." },
      { path: "/api/v1/characters/{id}/stats", test: "/api/v1/characters/3/stats", desc: "Summary counts (aliases, affiliations, abilities, battles, secondary Nen)." },
      { path: "/api/v1/characters/random", test: "/api/v1/characters/random", desc: "Returns a random character from the roster." },
      { path: "/api/v1/characters/search?q=", test: "/api/v1/characters/search?q=zoldyck", desc: "Search characters by name, alias, or occupation." },
      { path: "/api/v1/characters/filter/nen-type/{nen_type_id}", test: "/api/v1/characters/filter/nen-type/2", desc: "Filter characters by primary or secondary Nen type ID (1–6)." },
      { path: "/api/v1/characters/filter/status/{status}", test: "/api/v1/characters/filter/status/deceased", desc: "Filter characters by status (alive, deceased)." },
      { path: "/api/v1/characters/filter/affiliation/{affiliation_id}", test: "/api/v1/characters/filter/affiliation/2", desc: "Filter characters by affiliation ID (e.g. 2 = Phantom Troupe)." },
      { path: "/api/v1/characters/filter/arc/{arc_id}", test: "/api/v1/characters/filter/arc/6", desc: "Filter characters by first appearance arc ID." },
    ],
  },
  {
    id: "doc-nen",
    title: "Nen System (Types, Techniques & Abilities)",
    routes: [
      { path: "/api/v1/nen-types", test: "/api/v1/nen-types", desc: "All 6 Nen types with exact hexagon affinity percentages and water divination tests." },
      { path: "/api/v1/nen-types/{id}", test: "/api/v1/nen-types/1", desc: "Single Nen type by ID (1 = Enhancement … 6 = Specialization)." },
      { path: "/api/v1/nen-techniques", test: "/api/v1/nen-techniques", desc: "All 11 Basic & Advanced Nen techniques. Filter with ?tier=Basic|Advanced or ?q=." },
      { path: "/api/v1/nen-abilities", test: "/api/v1/nen-abilities?page=1&per_page=8", desc: "Paginated Hatsu abilities with restrictions. Query: page, per_page, q, nen_type_id, user_id." },
      { path: "/api/v1/nen-abilities/{id}", test: "/api/v1/nen-abilities/2", desc: "Single Nen ability by integer ID (e.g. 2 = Godspeed)." },
    ],
  },
  {
    id: "doc-greed-island",
    title: "Greed Island Cards",
    routes: [
      { path: "/api/v1/greed-island-cards", test: "/api/v1/greed-island-cards?page=1&per_page=8", desc: "Paginated Greed Island cards. Query: page, per_page, q, rank (SS-F), category." },
      { path: "/api/v1/greed-island-cards/{id}", test: "/api/v1/greed-island-cards/4", desc: "Single Greed Island card by ID (e.g. 4 = Angel's Breath #017)." },
    ],
  },
  {
    id: "doc-world",
    title: "Affiliations, Battles, Locations & Arcs",
    routes: [
      { path: "/api/v1/affiliations", test: "/api/v1/affiliations", desc: "All major factions (Phantom Troupe, Zoldycks, Hunter Association, Zodiacs, Chimera Ants)." },
      { path: "/api/v1/affiliations/{id}", test: "/api/v1/affiliations/2", desc: "Single affiliation by ID." },
      { path: "/api/v1/battles", test: "/api/v1/battles?page=1&per_page=6", desc: "Paginated iconic battles. Query: page, per_page, q, arc_id." },
      { path: "/api/v1/battles/{id}", test: "/api/v1/battles/8", desc: "Single battle by ID (e.g. 8 = Isaac Netero vs Meruem)." },
      { path: "/api/v1/locations", test: "/api/v1/locations", desc: "Major locations across the HxH world. Search with ?q=." },
      { path: "/api/v1/locations/{id}", test: "/api/v1/locations/6", desc: "Single location by ID (e.g. 6 = Greed Island)." },
      { path: "/api/v1/arcs", test: "/api/v1/arcs", desc: "All 8 canonical story arcs in order with episode & chapter ranges." },
      { path: "/api/v1/arcs/{id}", test: "/api/v1/arcs/6", desc: "Single story arc by ID (e.g. 6 = Chimera Ant Arc)." },
      { path: "/api/v1/arcs/{id}/episodes", test: "/api/v1/arcs/1/episodes", desc: "All 2011 anime episodes belonging to an arc." },
    ],
  },
  {
    id: "doc-episodes",
    title: "Episodes (2011 Anime — 148 Total)",
    routes: [
      { path: "/api/v1/episodes", test: "/api/v1/episodes?page=1&per_page=9", desc: "Paginated list of all 148 Hunter × Hunter (2011) episodes. Query: page, per_page, q, arc_id." },
      { path: "/api/v1/episodes/{episode_number}", test: "/api/v1/episodes/131", desc: "Single episode by number (e.g. 131 = Anger × And × Light)." },
    ],
  },
];

let state = {
  tab: "characters",
  page: 1,
  search: "",
  nenTypeId: "",
  nenTypesMap: {},
  nenColorMap: {},
  nenKanjiMap: {},
  lastModalJson: "",
};

let toastTimer;
function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("show"), 1900);
}

async function copyText(text, label = "Copied!") {
  try {
    await navigator.clipboard.writeText(text);
    showToast(label);
  } catch {
    showToast("Copy failed");
  }
}

function escapeHtml(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function highlightJson(obj) {
  const raw = JSON.stringify(obj, null, 2);
  return escapeHtml(raw).replace(
    /(&quot;[^&]+&quot;)(\s*:)?|\b(true|false|null)\b|-?\d+(?:\.\d+)?/g,
    (match, str, colon, bool) => {
      if (str && colon) return `<span class="tok-key">${str}</span>${colon}`;
      if (str) return `<span class="tok-str">${str}</span>`;
      if (bool) return `<span class="tok-bool">${match}</span>`;
      return `<span class="tok-num">${match}</span>`;
    }
  );
}

// ─── Light-Dismiss Modal ────────────────────────────────────────────────────

const jsonModal = document.getElementById("jsonModal");
if (!("closedBy" in HTMLDialogElement.prototype)) {
  jsonModal.addEventListener("click", (event) => {
    if (event.target !== jsonModal) return;
    const rect = jsonModal.getBoundingClientRect();
    const inside =
      rect.top <= event.clientY &&
      event.clientY <= rect.top + rect.height &&
      rect.left <= event.clientX &&
      event.clientX <= rect.left + rect.width;
    if (!inside) jsonModal.close();
  });
}

async function openJsonModal(path) {
  document.getElementById("jsonModalTitle").textContent = path;
  document.getElementById("jsonModalBody").textContent = "Loading...";
  if (!jsonModal.open) jsonModal.showModal();
  try {
    const res = await fetch(path);
    const data = await res.json();
    state.lastModalJson = JSON.stringify(data, null, 2);
    document.getElementById("jsonModalBody").innerHTML = highlightJson(data);
  } catch (err) {
    state.lastModalJson = "";
    document.getElementById("jsonModalBody").textContent = `Error: ${err.message}`;
  }
}

document.getElementById("copyModalJsonBtn").addEventListener("click", () => {
  if (state.lastModalJson) copyText(state.lastModalJson, "JSON copied!");
});

// ─── Init Hero & Stats ──────────────────────────────────────────────────────

async function initHero() {
  document.getElementById("baseUrlText").textContent = API_BASE;
  document.getElementById("copyBaseUrlBtn").addEventListener("click", () => {
    copyText(API_BASE, "Base URL copied!");
  });
  document.getElementById("copyQuickStartBtn").addEventListener("click", () => {
    copyText(`curl ${API_BASE}/characters/2`, "curl command copied!");
  });

  try {
    const [killuaRes, rootRes, nenRes] = await Promise.all([
      fetch("/api/v1/characters/2"),
      fetch("/api/v1"),
      fetch("/api/v1/nen-types"),
    ]);
    const killua = await killuaRes.json();
    const root = await rootRes.json();
    const nenTypes = await nenRes.json();

    const preview = {
      id: killua.id,
      name: killua.name,
      japanese_name: killua.japanese_name,
      status: killua.status,
      nen_type_id: killua.nen_type_id,
      occupation: killua.occupation,
      ability_ids: killua.ability_ids,
      first_arc_id: killua.first_arc_id,
      anime_debut: killua.anime_debut,
    };

    // Keep short number arrays on a single line like the JJK Quick Start reference
    const compactHighlighted = highlightJson(preview).replace(
      /\[\s*\n\s*((?:<span class="tok-num">\d+<\/span>,?\s*\n?\s*)+)\]/g,
      (m, inner) => `[${inner.replace(/\s+/g, " ").trim()}]`
    );

    document.getElementById("quickStartCode").innerHTML =
      `<span class="tok-method">GET</span> /api/v1/characters/2\n\n<span class="tok-comment">// Response</span>\n${compactHighlighted}`;

    const counts = root.counts || {};
    const statLabels = {
      characters: "Characters",
      nen_types: "Nen Types",
      nen_techniques: "Techniques",
      nen_abilities: "Abilities",
      greed_island_cards: "GI Cards",
      affiliations: "Factions",
      battles: "Battles",
      locations: "Locations",
      arcs: "Arcs",
      episodes: "Episodes",
    };
    document.getElementById("statsStrip").innerHTML = Object.entries(counts)
      .map(
        ([k, v]) =>
          `<div class="stat-pill"><span class="stat-num">${v}</span><span class="stat-label">${statLabels[k] || k}</span></div>`
      )
      .join("");

    const nenSelect = document.getElementById("nenFilter");
    nenTypes.forEach((nt) => {
      state.nenTypesMap[nt.id] = nt.name;
      state.nenColorMap[nt.id] = nt.color;
      state.nenKanjiMap[nt.id] = nt.japanese_name.replace("系", "");
      const opt = document.createElement("option");
      opt.value = nt.id;
      opt.textContent = nt.name;
      nenSelect.appendChild(opt);
    });
  } catch (err) {
    document.getElementById("quickStartCode").textContent = `Could not load API preview: ${err.message}`;
  }
}

// ─── Gallery ────────────────────────────────────────────────────────────────

function renderTabs() {
  const wrap = document.getElementById("galleryTabs");
  wrap.innerHTML = RESOURCES.map(
    (r) =>
      `<button type="button" class="tab-btn" role="tab" data-key="${r.key}" aria-selected="${r.key === state.tab}">${r.label}</button>`
  ).join("");
  wrap.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.tab = btn.dataset.key;
      state.page = 1;
      state.nenTypeId = "";
      document.getElementById("nenFilter").value = "";
      renderTabs();
      loadGallery();
    });
  });
}

function padId(n) {
  return String(n).padStart(3, "0");
}

function cardFields(resourceKey, item) {
  const nenName = (id) => state.nenTypesMap[id] || `Nen #${id}`;
  const nenColor = (id) => state.nenColorMap[id] || "#10b981";
  const nenKanji = (id) => state.nenKanjiMap[id] || "念";
  const rankColor = (r) =>
    r === "SS" ? "#ef4444" : r === "S" ? "#f59e0b" : r === "A" ? "#14b8a6" : r === "B" ? "#3b82f6" : "#8b5cf6";

  switch (resourceKey) {
    case "characters": {
      const isDeceased = item.status.toLowerCase().includes("deceased");
      return {
        accent: nenColor(item.nen_type_id),
        watermark: nenKanji(item.nen_type_id),
        serial: `NO. ${padId(item.id)}`,
        badge: nenName(item.nen_type_id),
        title: item.name,
        subHtml: `<span class="status-dot ${isDeceased ? "deceased" : ""}"></span>${escapeHtml(item.status)} · ${escapeHtml(item.japanese_name)}`,
        desc: item.summary,
        chips: [item.anime_debut, `${item.ability_ids.length} ${item.ability_ids.length === 1 ? "ability" : "abilities"}`, `${item.battle_ids.length} ${item.battle_ids.length === 1 ? "battle" : "battles"}`],
        path: `/api/v1/characters/${item.id}/full-profile`,
        foot: "View full profile →",
      };
    }
    case "nen-types":
      return {
        accent: item.color || nenColor(item.id),
        watermark: item.japanese_name.replace("系", ""),
        serial: `TYPE ${padId(item.id)}`,
        badge: `${item.affinities[item.name.toLowerCase()] ?? 100}%`,
        title: item.name,
        subHtml: escapeHtml(item.japanese_name),
        desc: item.description,
        chips: ["Water Divination", "Hexagon Matrix"],
        path: `/api/v1/nen-types/${item.id}`,
        foot: "View affinities →",
      };
    case "nen-techniques":
      return {
        accent: item.tier === "Advanced" ? "#f59e0b" : "#10b981",
        watermark: item.japanese_name,
        serial: `TECH ${padId(item.id)}`,
        badge: item.tier,
        title: item.name,
        subHtml: escapeHtml(item.japanese_name),
        desc: item.description,
        chips: [`${item.tier} Nen`],
        path: `/api/v1/nen-techniques/${item.id}`,
        foot: "Inspect JSON →",
      };
    case "nen-abilities":
      return {
        accent: nenColor(item.nen_type_ids[0]),
        watermark: nenKanji(item.nen_type_ids[0]),
        serial: `HATSU ${padId(item.id)}`,
        badge: item.nen_type_ids.map(nenName).slice(0, 2).join(" / "),
        title: item.name,
        subHtml: `${item.user_ids.length} user${item.user_ids.length === 1 ? "" : "s"}`,
        desc: item.description,
        chips: item.nen_type_ids.map(nenName),
        path: `/api/v1/nen-abilities/${item.id}`,
        foot: "Inspect JSON →",
      };
    case "greed-island-cards":
      return {
        accent: rankColor(item.rank),
        watermark: `#${item.card_number}`,
        serial: `CARD ${item.card_number}`,
        badge: `Rank ${item.rank}`,
        title: item.name,
        subHtml: escapeHtml(item.category),
        desc: item.effect,
        chips: [item.category, `Rank ${item.rank}`],
        path: `/api/v1/greed-island-cards/${item.id}`,
        foot: "Inspect card →",
      };
    case "affiliations":
      return {
        accent: item.name.includes("Phantom") ? "#ef4444" : item.name.includes("Zoldyck") ? "#8b5cf6" : item.name.includes("Chimera") ? "#ec4899" : "#10b981",
        watermark: "団",
        serial: `GROUP ${padId(item.id)}`,
        badge: item.type,
        title: item.name,
        subHtml: `Base: ${escapeHtml(item.base)}`,
        desc: item.description,
        chips: [`${item.member_ids.length} members`],
        path: `/api/v1/affiliations/${item.id}`,
        foot: "Inspect faction →",
      };
    case "battles":
      return {
        accent: "#ef4444",
        watermark: "戦",
        serial: `CLASH ${padId(item.id)}`,
        badge: `Arc #${item.arc_id}`,
        title: item.name,
        subHtml: `Winner: ${escapeHtml(item.winner)}`,
        desc: item.summary,
        chips: [`${item.participant_ids.length} fighters`, `Location #${item.location_id}`],
        path: `/api/v1/battles/${item.id}`,
        foot: "Inspect battle →",
      };
    case "locations":
      return {
        accent: "#14b8a6",
        watermark: "地",
        serial: `LOC ${padId(item.id)}`,
        badge: `${item.arc_ids.length} arc${item.arc_ids.length === 1 ? "" : "s"}`,
        title: item.name,
        subHtml: escapeHtml(item.region),
        desc: item.description,
        chips: [item.region],
        path: `/api/v1/locations/${item.id}`,
        foot: "Inspect location →",
      };
    case "arcs":
      return {
        accent: item.order === 6 ? "#ef4444" : item.order === 5 ? "#f59e0b" : "#10b981",
        watermark: `0${item.order}`,
        serial: `ARC ${padId(item.order)}`,
        badge: `Ep ${item.episodes_2011}`,
        title: item.name,
        subHtml: `Chapters ${escapeHtml(item.chapters)}`,
        desc: item.summary,
        chips: [`${item.location_ids.length} locations`],
        path: `/api/v1/arcs/${item.id}`,
        foot: "Inspect arc →",
      };
    case "episodes":
      return {
        accent: item.arc_id === 6 ? "#ef4444" : item.arc_id === 5 ? "#f59e0b" : item.arc_id === 4 ? "#8b5cf6" : "#10b981",
        watermark: `E${padId(item.episode_number)}`,
        serial: `EP ${padId(item.episode_number)}`,
        badge: `Arc #${item.arc_id}`,
        title: item.title,
        subHtml: `${item.aired ? escapeHtml(item.aired) : "TBA"} · ${item.duration_minutes} min`,
        desc: item.synopsis,
        chips: [item.japanese_title || `Episode ${item.episode_number}`],
        path: `/api/v1/episodes/${item.episode_number}`,
        foot: "Inspect episode →",
      };
    default:
      return {
        accent: "#10b981",
        watermark: "念",
        serial: `NO. ${padId(item.id)}`,
        badge: `#${item.id}`,
        title: item.name,
        subHtml: "",
        desc: item.description || item.summary || "",
        chips: [],
        path: `/api/v1/${resourceKey}/${item.id}`,
        foot: "Inspect JSON →",
      };
  }
}

async function loadGallery() {
  const resCfg = RESOURCES.find((r) => r.key === state.tab);
  const nenFilterEl = document.getElementById("nenFilter");
  nenFilterEl.hidden = !resCfg.hasNenFilter;

  const params = new URLSearchParams();
  if (resCfg.paginated) {
    params.set("page", String(state.page));
    params.set("per_page", "9");
  }
  if (state.search.trim()) params.set("q", state.search.trim());
  if (resCfg.hasNenFilter && state.nenTypeId) params.set("nen_type_id", state.nenTypeId);

  const query = params.toString() ? `?${params.toString()}` : "";
  const url = `/api/v1${resCfg.endpoint}${query}`;
  const grid = document.getElementById("galleryGrid");
  const pag = document.getElementById("galleryPagination");

  try {
    const res = await fetch(url);
    const payload = await res.json();
    const items = resCfg.paginated ? payload.data : payload;
    const total = resCfg.paginated ? payload.meta.total : items.length;

    document.getElementById("galleryCount").textContent = `${total} item${total === 1 ? "" : "s"}`;

    if (!items.length) {
      grid.innerHTML = `<div class="empty-state">No matches found for your filter.</div>`;
      pag.innerHTML = "";
      return;
    }

    grid.innerHTML = items
      .map((item) => {
        const c = cardFields(resCfg.key, item);
        return `
          <button type="button" class="entity-card" style="--card-accent: ${c.accent}" data-path="${escapeHtml(c.path)}">
            <div class="entity-card-inner">
              <div class="card-banner">
                <span class="card-watermark" aria-hidden="true">${escapeHtml(c.watermark)}</span>
                <div class="card-top">
                  <span class="card-id">${escapeHtml(c.serial)}</span>
                  <span class="card-badge">${escapeHtml(c.badge)}</span>
                </div>
                <h3 class="card-title">${escapeHtml(c.title)}</h3>
                ${c.subHtml ? `<p class="card-sub">${c.subHtml}</p>` : ""}
              </div>
              <div class="card-body">
                <p class="card-desc">${escapeHtml(c.desc)}</p>
                ${c.chips.length ? `<div class="card-meta-row">${c.chips.map((ch) => `<span class="meta-chip">${escapeHtml(ch)}</span>`).join("")}</div>` : ""}
              </div>
              <div class="card-foot"><span>${escapeHtml(c.foot)}</span><span>JSON</span></div>
            </div>
          </button>
        `;
      })
      .join("");

    grid.querySelectorAll(".entity-card").forEach((card) => {
      card.addEventListener("click", () => openJsonModal(card.dataset.path));
    });

    if (resCfg.paginated && payload.meta.last_page > 1) {
      const { current_page, last_page } = payload.meta;
      pag.innerHTML = `
        <button type="button" class="page-btn" id="prevPage" ${current_page <= 1 ? "disabled" : ""}>← Prev</button>
        <span class="gallery-count">Page ${current_page} / ${last_page}</span>
        <button type="button" class="page-btn" id="nextPage" ${current_page >= last_page ? "disabled" : ""}>Next →</button>
      `;
      document.getElementById("prevPage").addEventListener("click", () => {
        state.page = Math.max(1, state.page - 1);
        loadGallery();
      });
      document.getElementById("nextPage").addEventListener("click", () => {
        state.page = Math.min(last_page, state.page + 1);
        loadGallery();
      });
    } else {
      pag.innerHTML = "";
    }
  } catch (err) {
    grid.innerHTML = `<div class="empty-state">Failed to load from ${escapeHtml(url)}: ${escapeHtml(err.message)}</div>`;
    pag.innerHTML = "";
  }
}

let searchDebounce;
document.getElementById("gallerySearch").addEventListener("input", (e) => {
  clearTimeout(searchDebounce);
  searchDebounce = setTimeout(() => {
    state.search = e.target.value;
    state.page = 1;
    loadGallery();
  }, 180);
});

document.getElementById("nenFilter").addEventListener("change", (e) => {
  state.nenTypeId = e.target.value;
  state.page = 1;
  loadGallery();
});

// ─── Docs, Endpoints & Quick-Jump Drawer ────────────────────────────────────

function renderDocsAndEndpoints() {
  const docsEl = document.getElementById("docsAccordions");
  const tableEl = document.getElementById("endpointsTable");
  const fabLinksEl = document.getElementById("fabLinks");

  docsEl.innerHTML = DOC_GROUPS.map(
    (g, idx) => `
      <details id="${g.id}" class="doc-group" ${idx === 0 ? "open" : ""}>
        <summary>
          <span>${escapeHtml(g.title)}</span>
          <span class="doc-summary-right">${g.routes.length} routes</span>
        </summary>
        <div class="doc-group-body">
          ${g.routes
            .map(
              (r) => `
                <div class="doc-item">
                  <div class="doc-item-main">
                    <div class="doc-route">
                      <span class="method-badge">GET</span>
                      <code class="route-path">${escapeHtml(r.path)}</code>
                    </div>
                    <span class="doc-item-desc">${escapeHtml(r.desc)}</span>
                  </div>
                  <div class="doc-item-actions">
                    <button type="button" class="btn-ghost-sm" data-copy="${escapeHtml(API_BASE + r.path.replace('/api/v1', ''))}">Copy</button>
                    <button type="button" class="btn-ghost-sm" data-test="${escapeHtml(r.test)}">Test Live</button>
                  </div>
                </div>
              `
            )
            .join("")}
        </div>
      </details>
    `
  ).join("");

  const allRoutes = DOC_GROUPS.flatMap((g) => g.routes);
  tableEl.innerHTML = allRoutes
    .map(
      (r) => `
        <div class="ep-row">
          <span class="method-badge">GET</span>
          <code class="route-path">${escapeHtml(r.path)}</code>
          <span class="ep-desc">${escapeHtml(r.desc)}</span>
          <div class="doc-item-actions">
            <button type="button" class="btn-ghost-sm" data-test="${escapeHtml(r.test)}">Try</button>
          </div>
        </div>
      `
    )
    .join("");

  document.querySelectorAll("[data-test]").forEach((btn) => {
    btn.addEventListener("click", () => openJsonModal(btn.dataset.test));
  });
  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", () => copyText(btn.dataset.copy, "Endpoint copied!"));
  });

  const navTargets = [
    { href: "#home", label: "Home" },
    { href: "#gallery", label: "Gallery" },
    { href: "#documentation", label: "Documentation" },
    ...DOC_GROUPS.map((g) => ({ href: `#${g.id}`, label: g.title.split(" (")[0] })),
    { href: "#endpoints", label: "All Endpoints" },
    { href: "/docs", label: "Swagger UI ↗" },
  ];
  fabLinksEl.innerHTML = navTargets
    .map((n) => `<a href="${n.href}">${escapeHtml(n.label)}</a>`)
    .join("");
}

const fabBtn = document.getElementById("fabBtn");
const fabDrawer = document.getElementById("fabDrawer");
const toggleFab = (open) => {
  const next = typeof open === "boolean" ? open : fabDrawer.hidden;
  fabDrawer.hidden = !next;
  fabBtn.setAttribute("aria-expanded", String(next));
};
fabBtn.addEventListener("click", () => toggleFab());
document.getElementById("fabCloseBtn").addEventListener("click", () => toggleFab(false));
fabDrawer.addEventListener("click", (e) => {
  if (e.target.tagName === "A") toggleFab(false);
});

// Boot
renderTabs();
renderDocsAndEndpoints();
initHero().then(() => loadGallery());