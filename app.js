(() => {
  const DATA = window.SHORTCUTS_DATA;
  if (!DATA || !Array.isArray(DATA.platforms)) return;

  const state = {
    query: "",
    focusPlatformId: null,
  };

  const heroGrid = document.getElementById("heroGrid");
  const searchInput = document.getElementById("searchInput");
  const focusOverlay = document.getElementById("focusOverlay");
  const focusDeck = document.getElementById("focusDeck");
  const toastEl = document.getElementById("toast");

  // Crisp vector SVG figures representing each platform
  const PLATFORM_SVGS = {
    macos: `<svg viewBox="0 0 24 24" fill="currentColor"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.33c.64-.78 1.08-1.86.96-2.94-.93.04-2.05.62-2.71 1.4-.58.68-1.1 1.78-.96 2.84 1.04.08 2.07-.53 2.71-1.3z"/></svg>`,
    finder: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 3v9c0 1.5-1 2.5-2 3v6"/><path d="M8 9v1.5M16 9v1.5M8 15.5c2 1.5 6 1.5 8 0"/></svg>`,
    spotlight: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.35-4.35"/></svg>`,
    terminal: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="m7 10 3 2.5L7 15"/><path d="M13 15h4"/></svg>`,
    "disk-utility": `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3"/></svg>`,
    vscode: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m16 3 5 2.5v13L16 21l-12-9 12-9Z"/><path d="M16 3v18"/><path d="m4 12 12-6"/></svg>`,
    brave: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2 4 6v6c0 5.2 3.4 9.2 8 10 4.6-.8 8-4.8 8-10V6l-8-4Z"/><path d="M8.5 10.5 12 13l3.5-2.5M12 13v5"/></svg>`,
    bangs: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/></svg>`,
    "google-drive": `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6l6 10.5-3 5.5H6l-3-5.5L9 3Z"/><path d="M3 13.5h18M9 3l6 16M15 3 9 19"/></svg>`,
    "google-photos": `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 12c0-3 2.5-5 5-5 1.5 0 2.5 1 2.5 2.5S18 12 15 12h-3Z"/><path d="M12 12c0 3-2.5 5-5 5-1.5 0-2.5-1-2.5-2.5S6 12 9 12h3Z"/><path d="M12 12c-3 0-5-2.5-5-5 0-1.5 1-2.5 2.5-2.5S12 6 12 9v3Z"/><path d="M12 12c3 0 5 2.5 5 5 0 1.5-1 2.5-2.5 2.5S12 18 12 15v-3Z"/></svg>`,
    notion: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h11l3 3v13H8l-3-3V4Z"/><path d="M9 16V9l6 7V9"/></svg>`,
    telegram: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m21 3-9 18-3.5-7L2 10.5 21 3Z"/><path d="M21 3 8.5 14"/></svg>`,
  };

  function normalizeStr(s) {
    return (s || "")
      .toString()
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "");
  }

  function escapeHtml(s) {
    return (s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // ==========================================
  // KEYCAP RENDERER
  // ==========================================
  const MOD_MAP = {
    command: "⌘",
    cmd: "⌘",
    "⌘": "⌘",
    option: "⌥",
    opt: "⌥",
    alt: "⌥",
    "⌥": "⌥",
    control: "⌃",
    ctrl: "⌃",
    "⌃": "⌃",
    shift: "⇧",
    "⇧": "⇧",
    fn: "fn",
  };

  const SPECIAL_KEYS = {
    enter: "↵",
    return: "↵",
    "tecla retorno": "↵",
    tab: "⇥",
    "tecla tab": "⇥",
    esc: "⎋",
    escape: "⎋",
    delete: "⌫",
    backspace: "⌫",
    "barra de espaço": "␣",
    space: "␣",
    "up arrow": "↑",
    "down arrow": "↓",
    "left arrow": "←",
    "right arrow": "→",
    "seta acima": "↑",
    "seta abaixo": "↓",
    "seta para cima": "↑",
    "seta para baixo": "↓",
    "seta para a esquerda": "←",
    "seta para a direita": "→",
  };

  function formatSingleKey(tok) {
    const t = tok.trim();
    const low = t.toLowerCase();
    if (MOD_MAP[low]) return { label: MOD_MAP[low], mod: true };
    if (SPECIAL_KEYS[low]) return { label: SPECIAL_KEYS[low], mod: false };
    return { label: t, mod: false };
  }

  function renderCombo(combo) {
    const trimmed = combo.trim();
    if (!trimmed) return "";

    if (trimmed.includes("+")) {
      return trimmed
        .split("+")
        .map((p) => p.trim())
        .filter(Boolean)
        .map((p) => {
          const { label, mod } = formatSingleKey(p);
          return `<kbd class="${mod ? "mod" : ""}">${escapeHtml(label)}</kbd>`;
        })
        .join("");
    }

    if (/^[⌘⌥⌃⇧].+/.test(trimmed) && trimmed.length <= 16) {
      const tokens = [];
      const groups = trimmed.split(/\s+/);
      groups.forEach((grp, gIdx) => {
        if (gIdx > 0) tokens.push('<span class="key-sep">·</span>');
        let rest = grp;
        while (rest.length > 0 && "⌘⌥⌃⇧".includes(rest[0])) {
          tokens.push(`<kbd class="mod">${rest[0]}</kbd>`);
          rest = rest.slice(1);
        }
        if (rest) tokens.push(`<kbd>${escapeHtml(rest)}</kbd>`);
      });
      return tokens.join("");
    }

    if (trimmed.length <= 22 && !trimmed.includes(" de ") && !trimmed.includes(" para ")) {
      const { label, mod } = formatSingleKey(trimmed);
      return `<kbd class="${mod ? "mod" : ""}">${escapeHtml(label)}</kbd>`;
    }

    return `<span class="prose-shortcut">${escapeHtml(trimmed)}</span>`;
  }

  function cleanShortcutRaw(raw) {
    let str = (raw || "").trim();
    // Fix Notion HTML duplicated text without separator (e.g. "EspaçoOption + Command + Barra de Espaço")
    const half = Math.floor(str.length / 2);
    if (str.length > 16 && str.length % 2 === 0 && str.slice(0, half) === str.slice(half)) {
      str = str.slice(0, half);
    }
    return str;
  }

  function renderShortcutHtml(raw) {
    const str = cleanShortcutRaw(raw);
    if (!str) return "";

    // Split alternatives BEFORE checking length so multi-option shortcuts render as keycaps
    if (str.includes(" ou ")) {
      return str.split(" ou ").map((p) => renderCombo(p)).join('<span class="key-sep">/</span>');
    }
    if (str.includes(" / ")) {
      return str.split(" / ").map((p) => renderCombo(p)).join('<span class="key-sep">/</span>');
    }

    if (
      str.length > 46 ||
      str.includes("(") ||
      str.startsWith("Mantenha") ||
      str.startsWith("Clique") ||
      str.startsWith("Arraste")
    ) {
      return `<span class="prose-shortcut">${escapeHtml(str)}</span>`;
    }

    return renderCombo(str);
  }

  // Toast
  let toastTimer = null;
  function showToast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("show"), 1300);
  }

  function copyText(txt) {
    const clean = cleanShortcutRaw(txt);
    if (!clean) return;
    navigator.clipboard?.writeText(clean).then(
      () => showToast(clean),
      () => showToast(clean)
    );
  }

  // Group items by category preserving original order
  function groupByCategory(items) {
    const order = [];
    const map = new Map();
    items.forEach((item) => {
      const cat = item.category || "Geral";
      if (!map.has(cat)) {
        map.set(cat, []);
        order.push(cat);
      }
      map.get(cat).push(item);
    });
    return order.map((cat) => ({ category: cat, items: map.get(cat) }));
  }

  function renderPlatformSectionsHtml(items) {
    const sections = groupByCategory(items);
    const showCategoryLabels = sections.length > 1;

    return sections
      .map(
        ({ category, items: secItems }) => `
        <div class="sub-section">
          ${showCategoryLabels ? `<div class="sub-section-label">${escapeHtml(category)}</div>` : ""}
          ${secItems
            .map((item) => {
              const copyVal = item.shortcut || item.action;
              return `
                <div class="shortcut-row" data-copy="${escapeHtml(copyVal)}">
                  <span class="row-action">${escapeHtml(item.action)}</span>
                  <div class="row-keys">
                    <div class="keys-wrap">${renderShortcutHtml(item.shortcut)}</div>
                    ${
                      item.shortcutWin
                        ? `<div class="win-keys"><span class="win-tag">WIN</span>${renderShortcutHtml(item.shortcutWin)}</div>`
                        : ""
                    }
                  </div>
                </div>
              `;
            })
            .join("")}
        </div>
      `
      )
      .join("");
  }

  // ==========================================
  // RENDER SMALL SYMMETRICAL HERO BOXES (HOME)
  // ==========================================
  function renderHeroGrid() {
    const q = normalizeStr(state.query.trim());
    const platforms = q
      ? DATA.platforms.filter((p) =>
          p.items.some((item) =>
            normalizeStr(`${p.name} ${item.category} ${item.action} ${item.shortcut} ${item.shortcutWin || ""}`).includes(q)
          )
        )
      : DATA.platforms;

    heroGrid.innerHTML = platforms
      .map((p) => {
        const svg = PLATFORM_SVGS[p.id] || PLATFORM_SVGS.macos;
        return `
          <button class="hero-card" data-platform-id="${p.id}" type="button">
            <div class="hero-glow" style="background: ${p.color}"></div>
            <div class="hero-figure" style="color: ${p.color}">
              ${svg}
            </div>
            <h2 class="hero-title">${escapeHtml(p.name)}</h2>
          </button>
        `;
      })
      .join("");

    heroGrid.querySelectorAll("[data-platform-id]").forEach((card) => {
      card.addEventListener("click", () => openFocus(card.dataset.platformId));
    });
  }

  // ==========================================
  // CENTERED GLASS PAGE (ON HERO CLICK)
  // ==========================================
  function openFocus(platformId) {
    const plat = DATA.platforms.find((p) => p.id === platformId);
    if (!plat) return;
    state.focusPlatformId = platformId;

    const q = normalizeStr(state.query.trim());
    const items = q
      ? plat.items.filter((item) =>
          normalizeStr(`${plat.name} ${item.category} ${item.action} ${item.shortcut} ${item.shortcutWin || ""}`).includes(q)
        )
      : plat.items;

    const svg = PLATFORM_SVGS[plat.id] || PLATFORM_SVGS.macos;

    focusDeck.innerHTML = `
      <div class="hero-glow" style="background: ${plat.color}; top: -60px; right: -40px; width: 220px; height: 220px;"></div>
      <header class="deck-head">
        <div class="deck-head-left">
          <div class="deck-figure" style="color: ${plat.color}">${svg}</div>
          <h2 class="deck-title">${escapeHtml(plat.name)}</h2>
        </div>
        <button id="closeFocusBtn" class="close-btn" type="button" aria-label="Fechar">✕</button>
      </header>
      <div class="focus-body">
        ${renderPlatformSectionsHtml(items)}
      </div>
    `;

    focusDeck.querySelectorAll("[data-copy]").forEach((el) => {
      el.addEventListener("click", (e) => {
        e.stopPropagation();
        copyText(el.dataset.copy);
      });
    });

    document.getElementById("closeFocusBtn")?.addEventListener("click", closeFocus);

    focusOverlay.classList.remove("hidden");
    focusOverlay.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
  }

  function closeFocus() {
    state.focusPlatformId = null;
    focusOverlay.classList.add("hidden");
    focusOverlay.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
  }

  focusOverlay.addEventListener("click", (e) => {
    if (e.target === focusOverlay) closeFocus();
  });

  // Search
  searchInput.addEventListener("input", (e) => {
    state.query = e.target.value;
    renderHeroGrid();
    if (state.focusPlatformId) openFocus(state.focusPlatformId);
  });

  // Keyboard shortcuts
  document.addEventListener("keydown", (e) => {
    const inInput = document.activeElement === searchInput;
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      searchInput.focus();
      searchInput.select();
    } else if (e.key === "/" && !inInput) {
      e.preventDefault();
      searchInput.focus();
    } else if (e.key === "Escape") {
      if (state.focusPlatformId) {
        closeFocus();
      } else if (state.query) {
        state.query = "";
        searchInput.value = "";
        renderHeroGrid();
      }
      searchInput.blur();
    }
  });

  // Init
  renderHeroGrid();
})();
