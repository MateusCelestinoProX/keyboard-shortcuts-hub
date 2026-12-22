# Graph Report - keyboard-shortcuts-hub  (2026-12-21)

## Corpus Check
- 21 files · ~1,314,757 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4576 nodes · 10596 edges · 142 communities (82 shown, 52 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 660 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `10b0c39e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- extract_data.py
- js/webgl-backgrounds.js
- app.js
- _
- U
- ar
- tn
- q
- .z
- .copy
- .lookAt
- W
- V
- ks
- ds
- Lt
- le
- Ce
- js/vendor/three.min.js
- pt
- ws
- Lt
- tn
- At
- copy
- vt
- assets/js/vendor/three.min.js
- St
- sn
- Lc
- se
- .constructor
- ec
- e
- constructor
- nl
- _
- xc
- pt
- assets/js/webgl-backgrounds.js
- .copy
- se
- yc
- n
- yt
- jc
- pt
- .fromJSON
- constructor
- be
- ml
- en
- nc
- ls
- vt
- yo
- U
- At
- load
- St
- sn
- wo
- copy
- ol
- .toJSON
- zt
- Kn
- Lc
- tn
- tn
- ks
- q
- xc
- ._update
- bg-engine.js
- jc
- V
- yc
- pt
- .update
- bl
- .z
- ml
- ct
- nl
- ar
- Kn
- W
- MainActivity
- fl
- mr
- la
- el
- bt
- ._onChangeCallback
- .update
- ⌘ Shortcuts Hub
- en
- ws
- .setHSL
- nc
- ge
- .toJSON
- bl
- build_android_apk.sh
- pl
- ic
- gradlew
- .fromJSON
- sc
- ls
- yo
- assets/app.js
- le
- ms
- ss
- .rotateOnAxis
- assets/bg-engine.js
- qo
- fl
- qc
- _a
- Do
- .copyLinearToSRGB
- .convertSRGBToLinear
- pl
- rc
- bo
- cn
- fn
- ln
- on
- pn
- un

## God Nodes (most connected - your core abstractions)
1. `_` - 208 edges
2. `_` - 208 edges
3. `Lt` - 135 edges
4. `Lt` - 135 edges
5. `copy()` - 128 edges
6. `copy()` - 128 edges
7. `vt` - 90 edges
8. `vt` - 90 edges
9. `ws()` - 69 edges
10. `ws()` - 69 edges

## Surprising Connections (you probably didn't know these)
- `xi()` --indirect_call--> `f()`  [INFERRED]
  android/app/src/main/assets/js/ogl.js → android/app/src/main/assets/js/vendor/three.min.js
- `ws()` --indirect_call--> `R()`  [INFERRED]
  android/app/src/main/assets/js/vendor/three.min.js → android/app/src/main/assets/js/ogl.js
- `j()` --indirect_call--> `Y()`  [INFERRED]
  android/app/src/main/assets/js/ogl.js → android/app/src/main/assets/js/vendor/three.min.js
- `gt()` --indirect_call--> `j()`  [INFERRED]
  android/app/src/main/assets/js/vendor/three.min.js → android/app/src/main/assets/js/ogl.js
- `et()` --indirect_call--> `S()`  [INFERRED]
  android/app/src/main/assets/js/ogl.js → android/app/src/main/assets/js/vendor/three.min.js

## Import Cycles
- None detected.

## Communities (142 total, 52 thin omitted)

### Community 0 - "extract_data.py"
Cohesion: 0.12
Nodes (21): antigravity_shortcuts(), _format_thor_shortcut(), _load_thor_shortcuts(), macos_special_shortcuts(), main(), normalize_table(), NotionTableParser, parse_bangs() (+13 more)

### Community 1 - "js/webgl-backgrounds.js"
Cohesion: 0.07
Nodes (65): activeRafHandles, buildStrandsPalette(), cancelAnimationFrame(), easePower2InOut(), flushPendingResumeCallbacks(), getOptimizedDPR(), hexToRgb(), hexToRgbArr() (+57 more)

### Community 2 - "app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 3 - "_"
Cohesion: 0.03
Nodes (51): _, ae(), at, bs(), bt(), ce(), ct(), dt (+43 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (16): ai(), ci(), di(), fi(), gi(), hi(), ii(), li() (+8 more)

### Community 5 - "ar"
Cohesion: 0.16
Nodes (3): ar, dr(), pr()

### Community 7 - "tn"
Cohesion: 0.13
Nodes (7): fr(), A(), E(), m(), p(), ns(), tn

### Community 8 - "q"
Cohesion: 0.09
Nodes (7): As(), br, gr, K, kr, nr, q

### Community 9 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 10 - ".copy"
Cohesion: 0.05
Nodes (21): cr, er, v(), he(), ke, ki(), Lt, Ot (+13 more)

### Community 11 - ".lookAt"
Cohesion: 0.10
Nodes (12): be(), _e(), gt, nn(), rn, l(), Se(), we() (+4 more)

### Community 12 - "W"
Cohesion: 0.11
Nodes (6): Ds(), it, on, St, un, W

### Community 13 - "V"
Cohesion: 0.08
Nodes (4): De(), ji(), qi(), V

### Community 14 - "ks"
Cohesion: 0.10
Nodes (3): ge(), ks, me()

### Community 15 - "ds"
Cohesion: 0.10
Nodes (31): ds(), F(), G(), k(), V(), z(), s(), F() (+23 more)

### Community 16 - "Lt"
Cohesion: 0.03
Nodes (10): Ea(), S(), A(), ht(), Lt, Ne, re, rh (+2 more)

### Community 18 - "Ce"
Cohesion: 0.05
Nodes (11): Ee(), Re(), Te(), xe(), Ce, gs, Ql, sh (+3 more)

### Community 19 - "js/vendor/three.min.js"
Cohesion: 0.02
Nodes (66): Vr(), _allocateTargets(), _applyPMREM(), Ba, bind(), _blur(), br(), $c() (+58 more)

### Community 20 - "pt"
Cohesion: 0.03
Nodes (4): eh, jt(), Mh, pt()

### Community 21 - "ws"
Cohesion: 0.04
Nodes (33): Aa, Ah, bi(), bs, bt, dispose(), ei, s() (+25 more)

### Community 22 - "Lt"
Cohesion: 0.03
Nodes (10): ai, Ea(), A(), ht(), Lt, Ne, re, rh (+2 more)

### Community 23 - "tn"
Cohesion: 0.05
Nodes (9): bo, Do, dt(), $e(), ms(), Qe(), ss(), tn (+1 more)

### Community 25 - "copy"
Cohesion: 0.03
Nodes (23): _e(), Aa, ai, Ce, clone(), copy(), cs, hh (+15 more)

### Community 26 - "vt"
Cohesion: 0.03
Nodes (8): _a, fo(), go, Rs, Vs, vt, Xe(), zo

### Community 27 - "assets/js/vendor/three.min.js"
Cohesion: 0.02
Nodes (93): Vr(), Ah, _allocateTargets(), ao(), _applyPMREM(), Ba, bind(), bindSkeletons() (+85 more)

### Community 29 - "sn"
Cohesion: 0.07
Nodes (5): an, dn, hn, sn, Yh()

### Community 30 - "Lc"
Cohesion: 0.07
Nodes (6): bc, getInput(), getOutput(), ic, Lc, parseMaterials()

### Community 31 - "se"
Cohesion: 0.03
Nodes (9): as(), ia, is(), la, oi(), se, vi(), h() (+1 more)

### Community 32 - ".constructor"
Cohesion: 0.09
Nodes (12): Re(), gs, mi(), m(), y(), ts(), M(), b() (+4 more)

### Community 34 - "e"
Cohesion: 0.07
Nodes (22): bindSkeletons(), cl, i(), dl, hl, load(), oc, ol (+14 more)

### Community 35 - "constructor"
Cohesion: 0.04
Nodes (57): ao(), ca, co(), constructor(), d(), u(), Da, v() (+49 more)

### Community 36 - "nl"
Cohesion: 0.11
Nodes (3): il(), Ll, nl

### Community 37 - "_"
Cohesion: 0.03
Nodes (52): _, ae(), at, bs(), bt(), ce(), ct(), dt (+44 more)

### Community 39 - "pt"
Cohesion: 0.04
Nodes (3): eh, jt(), pt()

### Community 40 - "assets/js/webgl-backgrounds.js"
Cohesion: 0.07
Nodes (65): activeRafHandles, buildStrandsPalette(), cancelAnimationFrame(), easePower2InOut(), flushPendingResumeCallbacks(), getOptimizedDPR(), hexToRgb(), hexToRgbArr() (+57 more)

### Community 41 - ".copy"
Cohesion: 0.05
Nodes (21): er, v(), he(), Ie(), ke, Lt, Ne(), nn() (+13 more)

### Community 42 - "se"
Cohesion: 0.07
Nodes (5): as(), ia, is(), os(), se

### Community 44 - "n"
Cohesion: 0.06
Nodes (7): ze, ec, hr(), je, jn(), lr(), n()

### Community 47 - "pt"
Cohesion: 0.08
Nodes (10): bi(), _i(), pn, pt, Si(), Ti(), vi(), zi() (+2 more)

### Community 48 - ".fromJSON"
Cohesion: 0.12
Nodes (4): Al, n(), parseShapes(), zl

### Community 49 - "constructor"
Cohesion: 0.06
Nodes (42): ze, br(), ca, r(), co(), constructor(), d(), u() (+34 more)

### Community 50 - "be"
Cohesion: 0.08
Nodes (12): be(), br, gt, K, kr, nr, rn, l() (+4 more)

### Community 52 - "en"
Cohesion: 0.05
Nodes (9): ri(), en, fi(), Mh, V(), Si(), ti, update() (+1 more)

### Community 55 - "vt"
Cohesion: 0.03
Nodes (6): fo(), mo(), l(), po, vt, zo

### Community 57 - "U"
Cohesion: 0.05
Nodes (15): ai(), ci(), di(), gi(), hi(), ii(), li(), mi() (+7 more)

### Community 59 - "load"
Cohesion: 0.18
Nodes (7): cl, load(), oc, parse(), parseAnimations(), parseGeometries(), pc

### Community 61 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 62 - "wo"
Cohesion: 0.17
Nodes (3): jo, wo, xo

### Community 63 - "copy"
Cohesion: 0.03
Nodes (30): ri(), ci, clone(), copy(), cs, en, S(), hh (+22 more)

### Community 64 - "ol"
Cohesion: 0.08
Nodes (10): dl, hl, ii, ol, parseImages(), setTexturePath(), sl, uc (+2 more)

### Community 65 - ".toJSON"
Cohesion: 0.11
Nodes (4): ac, r(), tc, ts()

### Community 66 - "zt"
Cohesion: 0.24
Nodes (4): Ie(), Ne(), or, zt

### Community 67 - "Kn"
Cohesion: 0.11
Nodes (4): fs, Jl, Kn, vl()

### Community 68 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 69 - "tn"
Cohesion: 0.15
Nodes (6): fr(), A(), E(), m(), ns(), tn

### Community 71 - "ks"
Cohesion: 0.10
Nodes (3): ge(), ks, me()

### Community 72 - "q"
Cohesion: 0.09
Nodes (6): As(), en, p(), gr, q, sn

### Community 74 - "._update"
Cohesion: 0.14
Nodes (3): jo, wo, xo

### Community 75 - "bg-engine.js"
Cohesion: 0.30
Nodes (13): applyVideoFraming(), bootEngine(), changeBackground(), getNextBgUrl(), hideAllVideos(), isVideoUrl(), playNextVideoTrack(), playSingleVideoElement() (+5 more)

### Community 77 - "V"
Cohesion: 0.06
Nodes (6): cr, De(), ji(), ki(), qi(), V

### Community 79 - "pt"
Cohesion: 0.08
Nodes (9): bi(), _i(), pn, pt, Se(), Si(), Ti(), vi() (+1 more)

### Community 80 - ".update"
Cohesion: 0.13
Nodes (5): cs, Fs(), is, rr, Ys()

### Community 82 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 84 - "ct"
Cohesion: 0.14
Nodes (4): ct(), es(), ns(), Mt()

### Community 86 - "ar"
Cohesion: 0.08
Nodes (8): ar, dr(), kt(), mr, Ot, pr(), Ut(), yr

### Community 87 - "Kn"
Cohesion: 0.11
Nodes (5): fs, Jl, Kn, Ql, vl()

### Community 88 - "W"
Cohesion: 0.10
Nodes (6): Ds(), it, on, St, un, W

### Community 89 - "MainActivity"
Cohesion: 0.26
Nodes (8): android.annotation.SuppressLint, MainActivity, android.os.Bundle, android.webkit.WebView, androidx.appcompat.app.AppCompatActivity, androidx.webkit.WebViewAssetLoader, Override, WebView

### Community 91 - "mr"
Cohesion: 0.15
Nodes (4): kt(), mr, Ut(), yr

### Community 94 - "bt"
Cohesion: 0.06
Nodes (11): bt, ct(), ei, es(), li(), ns(), parseTextures(), Ra (+3 more)

### Community 96 - ".update"
Cohesion: 0.12
Nodes (5): cs, Fs(), is, rr, Ys()

### Community 98 - "⌘ Shortcuts Hub"
Cohesion: 0.33
Nodes (5): 📱 Build Android Nativo (`com.shortcutshub.app`), 🌐 Executar Localmente (Web), ✨ Interface & Background Engine (Binaural Pro), 📦 Plataformas & Cobertura (`906` itens em `13` plataformas), ⌘ Shortcuts Hub

### Community 100 - "ws"
Cohesion: 0.05
Nodes (57): et(), L(), tt(), xs(), bi(), bs, dispose(), ds() (+49 more)

### Community 101 - ".setHSL"
Cohesion: 0.33
Nodes (3): dt(), Qe(), ut()

### Community 104 - ".toJSON"
Cohesion: 0.09
Nodes (4): ac, el, sc, tc

### Community 105 - "bl"
Cohesion: 0.10
Nodes (3): bl, dc, Ll

### Community 106 - "build_android_apk.sh"
Cohesion: 0.33
Nodes (5): ANDROID_HOME, BUILD_TOOLS, JAVA_HOME, PATH, build_android_apk.sh script

### Community 109 - "gradlew"
Cohesion: 0.83
Nodes (3): gradlew script, die(), warn()

### Community 111 - ".fromJSON"
Cohesion: 0.12
Nodes (4): Al, n(), parseShapes(), zl

### Community 118 - "assets/app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 123 - ".rotateOnAxis"
Cohesion: 0.20
Nodes (3): Ee(), Te(), xe()

### Community 124 - "assets/bg-engine.js"
Cohesion: 0.30
Nodes (13): applyVideoFraming(), bootEngine(), changeBackground(), getNextBgUrl(), hideAllVideos(), isVideoUrl(), playNextVideoTrack(), playSingleVideoElement() (+5 more)

## Knowledge Gaps
- **75 isolated node(s):** `fe`, `Ei`, `J`, `H`, `ir` (+70 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1331 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **52 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `copy`, `assets/js/vendor/three.min.js`, `.constructor`, `assets/js/webgl-backgrounds.js`, `.copy`, `constructor`, `be`, `en`, `U`, `tn`, `ks`, `q`, `V`, `pt`, `.z`, `ar`, `W`, `.update`, `le`, `.rotateOnAxis`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Why does `_` connect `_` to `js/webgl-backgrounds.js`, `U`, `ar`, `tn`, `q`, `.z`, `.copy`, `.lookAt`, `W`, `V`, `ks`, `le`, `Ce`, `js/vendor/three.min.js`, `n`, `pt`, `copy`, `zt`, `.update`, `mr`, `._onChangeCallback`, `en`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `.constructor`, `tn`, `pt`, `.copy`, `Lt`, `constructor`, `en`, `yo`, `vt`, `copy`, `assets/js/vendor/three.min.js`, `St`, `bt`, `se`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **What connects `fe`, `Ei`, `J` to the rest of the system?**
  _75 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `extract_data.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12 - nodes in this community are weakly interconnected._
- **Should `js/webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06818181818181818 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.031710362047440696 - nodes in this community are weakly interconnected._