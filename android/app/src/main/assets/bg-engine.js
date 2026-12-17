(() => {
  const GALLERIES = {
    gym: [
      "backgrounds/gym/012f4996731b766a5f6fce9ae5fa16a0.jpg",
      "backgrounds/gym/04747ba8c86d370f14b19aff88c73f77.jpg",
      "backgrounds/gym/1-20260505_170907.jpg",
      "backgrounds/gym/2-20260327_135337.jpg",
      "backgrounds/gym/3-20260313_123924.jpg",
      "backgrounds/gym/416bb19b1eefa7c850b4db3cb09bac12_copia.jpg",
      "backgrounds/gym/4567a6460e49dca509404aa4031c11d2.jpg",
      "backgrounds/gym/9811449c83f06fc824d7a95f235d376e_copia.jpg",
      "backgrounds/gym/b3668afb13ab00288ff06c9d72453d19.jpg",
      "backgrounds/gym/c6081876648f7ce1a6e4734daa79e7d4.jpg",
      "backgrounds/gym/e5ef0ddde9b00540cdf18e4b226e0bee.jpg",
      "backgrounds/gym/eca2c6f16007ec99ca3c5058876b2af6.jpg",
      "backgrounds/gym/f4fcf6bb7808351828fbd6ed76cba496.jpg",
      "backgrounds/gym/onboarding.jpg"
    ],
    flowers: [
      "backgrounds/flowers/59da96db902a205e9f90e651a4bcaa72.jpg",
      "backgrounds/flowers/797d233401eae1b36818abc988af10d4.jpg",
      "backgrounds/flowers/7f15501be01e3225966e2ab7fe1b735a.jpg",
      "backgrounds/flowers/8e7943acb3073ec2e112542af9fcc2c6.jpg",
      "backgrounds/flowers/a7a3a081d906882bcf9068afc3894eee.jpg",
      "backgrounds/flowers/b268e4783280047be44e09f1fca7dec6.jpg",
      "backgrounds/flowers/beb4c6ac11f067d61799142fe1a6e27d.jpg",
      "backgrounds/flowers/e55174e6ec437489913f134318952c1e.jpg"
    ],
    red: [
      "backgrounds/red/08c3aa3a5c3631b23cec57233f5c365c.jpg",
      "backgrounds/red/465148a473500d0bf6c3b9c83b98ec92.jpg",
      "backgrounds/red/6c5d14bcb2f0390ee694119aa6704655.jpg",
      "backgrounds/red/7361af8ac2d01d02c9752f89b3365d47.jpg",
      "backgrounds/red/963a4bd9af77842586e2b4cdd53eb931.jpg",
      "backgrounds/red/f8247f7bffb7269d9e3b2310844b330d.jpg",
      "backgrounds/red/fb71f9cd02c7e3f7e41589d90f6fdaa8.jpg"
    ],
    soft: [
      "backgrounds/soft/05f22143098023a6978520a73a77637e.jpg",
      "backgrounds/soft/142622f0d35efbffebc9b8a7995168dd.jpg",
      "backgrounds/soft/37c572ab0404204cb6f367c2a9f78a54.jpg",
      "backgrounds/soft/3e3b1728d96b733b8f3bbf418021dd42.jpg",
      "backgrounds/soft/69b55c9be40f117fd5f076d27334d2cf.jpg",
      "backgrounds/soft/6e86f5937cb8ef54593b94952a59d5a1.jpg",
      "backgrounds/soft/71acf6cb2cad2c986df87d817a06c33b.jpg",
      "backgrounds/soft/72859fb9ef398cd2a69777dc26d7d1d2.jpg",
      "backgrounds/soft/73ba35d0e4557dacaeb9ffaab42cd635.jpg",
      "backgrounds/soft/747c0ca848cc44632e4c94436348fe07.jpg",
      "backgrounds/soft/7b78f45b8a8f62b1cb9c7477d0b83f63.jpg",
      "backgrounds/soft/800c456fafbe63fae067663194fe47e9.jpg",
      "backgrounds/soft/8f432d4e77f909f3abccb186f47ffff3.jpg",
      "backgrounds/soft/b1cd9d06a79b40e08ff9b945cd051aab.jpg",
      "backgrounds/soft/b26f28a14964906204ec288ddf524432.jpg",
      "backgrounds/soft/bbf00645951aa952366c3a446a07c990.jpg",
      "backgrounds/soft/c4058aae27b4310eb2c979cf9f6a817d.jpg",
      "backgrounds/soft/e82d7e3487abb787a3398210d02801c8.jpg",
      "backgrounds/soft/f24ac251210bc82b90f9c33ce2438194.jpg",
      "backgrounds/soft/f9f930471adfb299ae9ad2f9b319421b.jpg"
    ],
    motivation: [
      "backgrounds/motivation/1000427297.jpg",
      "backgrounds/motivation/1000427303.jpg",
      "backgrounds/motivation/1000427312.jpg",
      "backgrounds/motivation/img_8287.jpeg",
      "backgrounds/motivation/img_9915.jpeg",
      "backgrounds/motivation/projetounohome_20260613_155750_319.jpg",
      "backgrounds/motivation/projetounohome_20260613_155802_757.jpg",
      "backgrounds/motivation/projetounohome_20260613_155833_559.jpg",
      "backgrounds/motivation/projetounohome_20260613_155903_814.jpg",
      "backgrounds/motivation/projetounohome_20260613_171838_541.jpg",
      "backgrounds/motivation/vaideuno_20260613_155457_985.jpg",
      "backgrounds/motivation/vaideuno_20260613_155513_639.jpg",
      "backgrounds/motivation/vaideuno_20260613_170029_918.jpg",
      "backgrounds/motivation/vaideuno_20260613_171916_766.jpg",
      "backgrounds/motivation/welitonofc001-20260222-0004.jpg",
      "backgrounds/motivation/welitonofc001-20260222-0049.jpg",
      "backgrounds/motivation/welitonofc001-20260222-0097.jpg"
    ]
  };

  const CINEMATIC_VIDEOS = [
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260506_031045_0e1165dd-ab48-46e3-ad3d-5fe77f217647.mp4",
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260405_171521_25968ba2-b594-4b32-aab7-f6b69398a6fa.mp4",
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260429_115139_0fc6bd3d-3631-4d26-ab9b-28293887dcc9.mp4",
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260411_104032_69319010-2458-492b-b04d-b40a5dfa4482.mp4",
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260403_050628_c4e32401-fab4-4a27-b7a8-6e9291cd5959.mp4",
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260324_151826_c7218672-6e92-402c-9e45-f1e0f454bdc4.mp4",
    "https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260319_055001_8e16d972-3b2b-441c-86ad-2901a54682f9.mp4"
  ];

  const webglTypes = [
    "softaurora", "particles", "ghostfibers", "plasmawave", "strands", "siderays",
    "beams", "floatinglines", "silk", "radar", "ripplegrid", "pixelblast",
    "magicrings", "gridscan", "liquidchrome", "linewaves", "ferrofluid", "dither",
    "darkveil", "webthreads", "topography", "balatro", "faultyterminal", "morphslider",
    "antigravity", "aurora", "letterglitch", "plasma", "liquidether", "orb",
    "prism", "prismaticburst", "lightning", "evileye", "lighttunnel", "ancidsquares", "moltenmetal"
  ];

  const GALLERIES_POOL = ["gym", "flowers", "red", "soft", "motivation", "api", "video", "galaxybits", ...webglTypes];

  const BG_ITEMS_CATALOG = [
    // Modos Especiais
    { id: "random", name: "Aleatório Dinâmico", icon: "🎲", category: "modes" },
    { id: "video", name: "Cinematic Video", icon: "🌐", category: "modes" },
    { id: "api", name: "API Background", icon: "🌐", category: "modes" },
    // Galerias Fotográficas
    { id: "gym", name: "GYM Images", icon: "🏋️", category: "galleries" },
    { id: "flowers", name: "Flowers", icon: "🌸", category: "galleries" },
    { id: "red", name: "Red Aesthetic", icon: "🔴", category: "galleries" },
    { id: "soft", name: "Gen X Soft Club", icon: "💿", category: "galleries" },
    { id: "motivation", name: "Motivacional", icon: "💪", category: "galleries" },
    // Todos os 37 Shaders WebGL
    { id: "galaxybits", name: "Todos os 37 Shaders", icon: "✨", category: "shaders" },
    { id: "liquidchrome", name: "Liquid Chrome", icon: "🪞", category: "shaders" },
    { id: "softaurora", name: "Soft Aurora", icon: "🌌", category: "shaders" },
    { id: "particles", name: "Particles OGL 3D", icon: "🟣", category: "shaders" },
    { id: "ghostfibers", name: "Ghost Fibers", icon: "🌌", category: "shaders" },
    { id: "plasmawave", name: "Plasma Wave", icon: "🌊", category: "shaders" },
    { id: "strands", name: "Strands Ethereal", icon: "✨", category: "shaders" },
    { id: "siderays", name: "Side Rays", icon: "⚡", category: "shaders" },
    { id: "beams", name: "Beams 3D", icon: "💡", category: "shaders" },
    { id: "floatinglines", name: "Floating Lines", icon: "〰️", category: "shaders" },
    { id: "silk", name: "Silk Cloth", icon: "🧣", category: "shaders" },
    { id: "radar", name: "Tactical Radar", icon: "🎯", category: "shaders" },
    { id: "ripplegrid", name: "Ripple Grid", icon: "🌐", category: "shaders" },
    { id: "pixelblast", name: "Pixel Blast", icon: "🔲", category: "shaders" },
    { id: "magicrings", name: "Magic Rings", icon: "💍", category: "shaders" },
    { id: "gridscan", name: "Grid Scan", icon: "📐", category: "shaders" },
    { id: "linewaves", name: "Line Waves", icon: "〰️", category: "shaders" },
    { id: "ferrofluid", name: "Ferrofluid", icon: "🧲", category: "shaders" },
    { id: "dither", name: "Dither Wave", icon: "👾", category: "shaders" },
    { id: "darkveil", name: "Dark Veil", icon: "🌑", category: "shaders" },
    { id: "webthreads", name: "Web Threads", icon: "🕸️", category: "shaders" },
    { id: "topography", name: "Topography", icon: "🗺️", category: "shaders" },
    { id: "balatro", name: "Balatro Vortex", icon: "🃏", category: "shaders" },
    { id: "faultyterminal", name: "Faulty Terminal", icon: "📺", category: "shaders" },
    { id: "morphslider", name: "Morph Slider", icon: "🔀", category: "shaders" },
    { id: "antigravity", name: "Antigravity", icon: "🛸", category: "shaders" },
    { id: "aurora", name: "Aurora Borealis", icon: "🌈", category: "shaders" },
    { id: "letterglitch", name: "Letter Glitch", icon: "🔤", category: "shaders" },
    { id: "plasma", name: "Sine Plasma", icon: "🔮", category: "shaders" },
    { id: "liquidether", name: "Liquid Ether", icon: "💧", category: "shaders" },
    { id: "orb", name: "Energy Orb", icon: "🔮", category: "shaders" },
    { id: "prism", name: "Prism Refraction", icon: "💎", category: "shaders" },
    { id: "prismaticburst", name: "Prismatic Burst", icon: "💥", category: "shaders" },
    { id: "lightning", name: "Lightning Arc", icon: "⚡", category: "shaders" },
    { id: "evileye", name: "Evil Eye", icon: "👁️", category: "shaders" },
    { id: "lighttunnel", name: "Light Tunnel", icon: "🚀", category: "shaders" },
    { id: "ancidsquares", name: "Acid Squares", icon: "🟩", category: "shaders" },
    { id: "moltenmetal", name: "Molten Metal", icon: "🌋", category: "shaders" }
  ];

  // State (persisted)
  let wallpaperCategory = localStorage.getItem("shortcuts_bg_category") || "liquidchrome";
  let bgBlur = parseInt(localStorage.getItem("shortcuts_bg_blur"), 10);
  if (isNaN(bgBlur) || bgBlur < 0 || bgBlur > 25) bgBlur = 0;
  let bgDim = parseInt(localStorage.getItem("shortcuts_bg_dim"), 10);
  if (isNaN(bgDim) || bgDim < 0 || bgDim > 90) bgDim = 30;
  const bgSpeed = 10000;

  let currentBgIndex = 0;
  let currentVidIdx = 0;
  let galaxyBitsIndex = 0;
  let isVideoLoopRunning = false;
  let bgInterval = null;
  let activeTab = (BG_ITEMS_CATALOG.find((i) => i.id === wallpaperCategory)?.category) || "shaders";

  // DOM Elements
  const video1 = document.getElementById("bg-video-1");
  const video2 = document.getElementById("bg-video-2");
  const webglContainer = document.getElementById("bg-webgl-container");
  const layer1 = document.getElementById("bg-layer-active");
  const layer2 = document.getElementById("bg-layer-next");

  const widgetBtn = document.getElementById("bgWidgetBtn");
  const widgetPanel = document.getElementById("bgWidgetPanel");
  const widgetList = document.getElementById("bgWidgetList");
  const cycleBtn = document.getElementById("bgCycleBtn");
  const blurRange = document.getElementById("bgBlurRange");
  const blurVal = document.getElementById("bgBlurVal");
  const dimRange = document.getElementById("bgDimRange");
  const dimVal = document.getElementById("bgDimVal");

  let activeSlide = layer1;
  let activeVidEl = video1;
  let nextVidEl = video2;

  function applyAtmosphere() {
    document.documentElement.style.setProperty("--bg-blur", `${bgBlur}px`);
    document.documentElement.style.setProperty("--bg-darkness", `${bgDim / 100}`);
    if (blurRange) blurRange.value = String(bgBlur);
    if (blurVal) blurVal.textContent = `${bgBlur}px`;
    if (dimRange) dimRange.value = String(bgDim);
    if (dimVal) dimVal.textContent = `${bgDim}%`;
  }

  function loadVideoSource(vidEl, url) {
    if (!vidEl) return;
    vidEl.disablePictureInPicture = true;
    vidEl.playsInline = true;
    vidEl.muted = true;
    if (vidEl.src !== url) {
      vidEl.src = url;
      vidEl.load();
    }
  }

  function playNextVideoTrack() {
    if (wallpaperCategory !== "video" && !isVideoLoopRunning) return;
    if (!video1 || !video2) return;

    video1.style.display = "block";
    video2.style.display = "block";

    const currentUrl = CINEMATIC_VIDEOS[currentVidIdx];
    const nextIdx = (currentVidIdx + 1) % CINEMATIC_VIDEOS.length;
    const nextUrl = CINEMATIC_VIDEOS[nextIdx];

    loadVideoSource(activeVidEl, currentUrl);
    activeVidEl.classList.add("active");
    nextVidEl.classList.remove("active");

    activeVidEl.play().catch(() => {});
    loadVideoSource(nextVidEl, nextUrl);

    const onEnded = () => {
      activeVidEl.removeEventListener("ended", onEnded);
      nextVidEl.play().catch(() => {});
      nextVidEl.classList.add("active");
      activeVidEl.classList.remove("active");

      setTimeout(() => {
        try { activeVidEl.pause(); } catch {}
        currentVidIdx = nextIdx;
        const temp = activeVidEl;
        activeVidEl = nextVidEl;
        nextVidEl = temp;
        playNextVideoTrack();
      }, 1500);
    };

    activeVidEl.addEventListener("ended", onEnded, { once: true });
  }

  function getNextBgUrl(category) {
    if (category === "api") {
      return `https://picsum.photos/1920/1080?random=${Math.floor(Math.random() * 1000)}`;
    }
    const list = GALLERIES[category] || GALLERIES.gym;
    const img = list[currentBgIndex % list.length];
    currentBgIndex = (currentBgIndex + 1) % list.length;
    return img;
  }

  function changeBackground() {
    let effective = wallpaperCategory;
    if (wallpaperCategory === "random") {
      effective = GALLERIES_POOL[Math.floor(Math.random() * GALLERIES_POOL.length)];
    }

    // GalaxyBits (rotation across all 37 shaders)
    if (effective === "galaxybits") {
      isVideoLoopRunning = false;
      if (video1) video1.style.display = "none";
      if (video2) video2.style.display = "none";
      if (layer1) layer1.style.display = "none";
      if (layer2) layer2.style.display = "none";
      if (webglContainer) webglContainer.style.display = "block";

      if (typeof window.renderWebGLBackground === "function") {
        window.renderWebGLBackground(webglTypes[galaxyBitsIndex]);
        galaxyBitsIndex = (galaxyBitsIndex + 1) % webglTypes.length;
      }
      return;
    }

    // Individual WebGL Shader
    if (webglTypes.includes(effective)) {
      isVideoLoopRunning = false;
      if (video1) video1.style.display = "none";
      if (video2) video2.style.display = "none";
      if (layer1) layer1.style.display = "none";
      if (layer2) layer2.style.display = "none";
      if (webglContainer) webglContainer.style.display = "block";

      if (typeof window.renderWebGLBackground === "function") {
        window.renderWebGLBackground(effective);
      }
      return;
    } else {
      if (typeof window.stopWebGLBackground === "function") {
        window.stopWebGLBackground();
      }
      if (webglContainer) webglContainer.style.display = "none";
    }

    // Cinematic Video
    if (effective === "video") {
      if (layer1) layer1.style.display = "none";
      if (layer2) layer2.style.display = "none";
      if (!isVideoLoopRunning) {
        isVideoLoopRunning = true;
        playNextVideoTrack();
      }
      return;
    }

    // Photo Galleries / API
    isVideoLoopRunning = false;
    if (video1) video1.style.display = "none";
    if (video2) video2.style.display = "none";
    if (layer1) layer1.style.display = "block";
    if (layer2) layer2.style.display = "block";

    const nextUrl = getNextBgUrl(effective);
    const nextLayer = activeSlide === layer1 ? layer2 : layer1;
    if (nextLayer) {
      const img = new Image();
      img.src = nextUrl;
      img.onload = () => {
        nextLayer.style.backgroundImage = `url("${nextUrl}")`;
        nextLayer.classList.add("active");
        if (activeSlide) activeSlide.classList.remove("active");
        activeSlide = nextLayer;
      };
    }
  }

  function startBgInterval() {
    if (bgInterval) {
      clearInterval(bgInterval);
      bgInterval = null;
    }
    if (webglTypes.includes(wallpaperCategory)) return;
    bgInterval = setInterval(() => { if (!document.hidden) changeBackground(); }, bgSpeed);
  }

  function selectBackground(id) {
    wallpaperCategory = id;
    localStorage.setItem("shortcuts_bg_category", id);
    currentBgIndex = Math.floor(Math.random() * 8);
    renderWidgetList();
    changeBackground();
    startBgInterval();
  }

  function renderWidgetList() {
    if (!widgetList) return;
    const items = BG_ITEMS_CATALOG.filter((i) => i.category === activeTab);
    widgetList.innerHTML = items
      .map(
        (item) => `
        <button class="bg-opt ${item.id === wallpaperCategory ? "active" : ""}" data-bg-id="${item.id}" type="button">
          <span class="bg-opt-icon">${item.icon}</span>
          <span class="bg-opt-name">${item.name}</span>
          <span class="bg-opt-dot"></span>
        </button>
      `
      )
      .join("");

    widgetList.querySelectorAll("[data-bg-id]").forEach((btn) => {
      btn.addEventListener("click", () => selectBackground(btn.dataset.bgId));
    });
  }

  // Widget UI events
  document.querySelectorAll("[data-bg-tab]").forEach((tabBtn) => {
    tabBtn.classList.toggle("active", tabBtn.dataset.bgTab === activeTab);
    tabBtn.addEventListener("click", () => {
      activeTab = tabBtn.dataset.bgTab;
      document.querySelectorAll("[data-bg-tab]").forEach((b) => {
        b.classList.toggle("active", b.dataset.bgTab === activeTab);
      });
      renderWidgetList();
    });
  });

  widgetBtn?.addEventListener("click", (e) => {
    e.stopPropagation();
    widgetPanel?.classList.toggle("hidden");
  });

  document.addEventListener("click", (e) => {
    if (widgetPanel && !widgetPanel.classList.contains("hidden")) {
      if (!widgetPanel.contains(e.target) && e.target !== widgetBtn && !widgetBtn.contains(e.target)) {
        widgetPanel.classList.add("hidden");
      }
    }
  });

  cycleBtn?.addEventListener("click", () => {
    changeBackground();
  });

  blurRange?.addEventListener("input", (e) => {
    bgBlur = parseInt(e.target.value, 10) || 0;
    localStorage.setItem("shortcuts_bg_blur", String(bgBlur));
    applyAtmosphere();
  });

  dimRange?.addEventListener("input", (e) => {
    bgDim = parseInt(e.target.value, 10) || 0;
    localStorage.setItem("shortcuts_bg_dim", String(bgDim));
    applyAtmosphere();
  });

  // Init
  applyAtmosphere();
  renderWidgetList();

  function bootEngine() {
    changeBackground();
    startBgInterval();
  }

  if (document.readyState === "complete" && typeof window.renderWebGLBackground === "function") {
    bootEngine();
  } else {
    window.addEventListener("load", bootEngine);
  }
})();
