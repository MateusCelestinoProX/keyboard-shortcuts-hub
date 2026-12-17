# Graph Report - keyboard-shortcuts-hub  (2026-12-04)

## Corpus Check
- 21 files · ~1,312,014 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4554 nodes · 10476 edges · 141 communities (82 shown, 52 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 662 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `24f555ee`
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
- be
- W
- V
- ks
- ds
- Lt
- le
- Ce
- js/vendor/three.min.js
- pt
- gt
- Lt
- tn
- At
- Ce
- vt
- assets/js/vendor/three.min.js
- St
- sn
- Lc
- .equals
- ws
- copy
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
- ws
- yt
- jc
- pt
- .fromJSON
- e
- W
- ml
- en
- nc
- vt
- yo
- U
- At
- ls
- St
- sn
- .applyMatrix4
- copy
- .fromArray
- .toJSON
- .rotateOnAxis
- Kn
- Lc
- tn
- tn
- ks
- q
- xc
- wo
- bg-engine.js
- jc
- V
- yc
- pt
- Na
- bl
- .z
- ml
- ct
- nl
- ar
- Kn
- it
- MainActivity
- fl
- qo
- zl
- el
- yt
- fe
- .update
- ⌘ Shortcuts Hub
- ge
- ps
- dc
- nc
- Ll
- .toJSON
- bl
- build_android_apk.sh
- pl
- ct
- gradlew
- Rl
- .fromJSON
- mr
- ls
- yo
- assets/app.js
- gt
- le
- wo
- ds
- .rotateOnAxis
- assets/bg-engine.js
- fo
- fl
- qc
- qc
- .setHSL
- el
- _o
- pl
- bind
- qo
- ss
- ac
- Zc
- zo
- .constructor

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
- `ws()` --indirect_call--> `L()`  [INFERRED]
  android/app/src/main/assets/js/vendor/three.min.js → android/app/src/main/assets/js/ogl.js
- `j()` --indirect_call--> `Y()`  [INFERRED]
  android/app/src/main/assets/js/ogl.js → android/app/src/main/assets/js/vendor/three.min.js
- `tt()` --indirect_call--> `Y()`  [INFERRED]
  android/app/src/main/assets/js/ogl.js → android/app/src/main/assets/js/vendor/three.min.js

## Import Cycles
- None detected.

## Communities (141 total, 52 thin omitted)

### Community 0 - "extract_data.py"
Cohesion: 0.12
Nodes (21): antigravity_shortcuts(), _format_thor_shortcut(), _load_thor_shortcuts(), macos_special_shortcuts(), main(), normalize_table(), NotionTableParser, parse_bangs() (+13 more)

### Community 1 - "js/webgl-backgrounds.js"
Cohesion: 0.06
Nodes (61): gt, buildStrandsPalette(), easePower2InOut(), getOptimizedDPR(), hexToRgb(), hexToRgbArr(), initAcidSquares(), initAntigravity() (+53 more)

### Community 2 - "app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 3 - "_"
Cohesion: 0.03
Nodes (50): _, ae(), at, bs(), bt(), ct(), dt, Ei (+42 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (16): ai(), ci(), di(), fi(), gi(), hi(), ii(), li() (+8 more)

### Community 5 - "ar"
Cohesion: 0.08
Nodes (8): ar, dr(), kt(), mr, Ot, pr(), Ut(), yr

### Community 7 - "tn"
Cohesion: 0.14
Nodes (6): fr(), A(), E(), m(), ns(), tn

### Community 8 - "q"
Cohesion: 0.06
Nodes (11): As(), br, en, p(), gr, K, kr, nr (+3 more)

### Community 9 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 10 - ".copy"
Cohesion: 0.05
Nodes (23): er, v(), he(), Ie(), ke, Lt, Ne(), or (+15 more)

### Community 11 - "be"
Cohesion: 0.24
Nodes (6): be(), nn(), rn, l(), h(), l()

### Community 12 - "W"
Cohesion: 0.08
Nodes (9): cs, Ds(), is, it, on, rr, un, W (+1 more)

### Community 13 - "V"
Cohesion: 0.06
Nodes (8): cr, De(), ji(), ki(), qi(), St, ui(), V

### Community 14 - "ks"
Cohesion: 0.10
Nodes (3): ge(), ks, me()

### Community 15 - "ds"
Cohesion: 0.13
Nodes (28): ds(), F(), G(), k(), V(), z(), s(), F() (+20 more)

### Community 16 - "Lt"
Cohesion: 0.03
Nodes (10): ze, S(), A(), ht(), je, Lt, Ne, re (+2 more)

### Community 18 - "Ce"
Cohesion: 0.08
Nodes (5): Re(), Ce, s(), sh, Wl

### Community 19 - "js/vendor/three.min.js"
Cohesion: 0.02
Nodes (84): Vr(), Ah, _allocateTargets(), ao(), _applyPMREM(), bind(), _blur(), br() (+76 more)

### Community 21 - "gt"
Cohesion: 0.20
Nodes (6): bi(), fi(), li(), ms(), gt(), _t()

### Community 22 - "Lt"
Cohesion: 0.03
Nodes (13): _e(), as(), Ea(), S(), A(), ht(), is(), Lt (+5 more)

### Community 23 - "tn"
Cohesion: 0.04
Nodes (14): _a, bo, cs, Do, dt(), $e(), fo(), hs (+6 more)

### Community 25 - "Ce"
Cohesion: 0.02
Nodes (21): _e(), as(), Ce, Da, Ea(), ia, is(), jn() (+13 more)

### Community 26 - "vt"
Cohesion: 0.03
Nodes (3): jt(), Mh, vt

### Community 27 - "assets/js/vendor/three.min.js"
Cohesion: 0.02
Nodes (73): _a, Ah, ao(), _applyPMREM(), Ba, _blur(), $c(), _cleanup() (+65 more)

### Community 29 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 30 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 31 - ".equals"
Cohesion: 0.15
Nodes (3): mo(), l(), po

### Community 32 - "ws"
Cohesion: 0.04
Nodes (74): _allocateTargets(), br(), bs, ci, constructor(), d(), u(), i() (+66 more)

### Community 33 - "copy"
Cohesion: 0.03
Nodes (19): Aa, ai, bo, bt, clone(), copy(), cs, ec (+11 more)

### Community 34 - "e"
Cohesion: 0.05
Nodes (33): ze, bindSkeletons(), cl, i(), hl, hr(), ic, ii (+25 more)

### Community 35 - "constructor"
Cohesion: 0.07
Nodes (15): ca, constructor(), Da, v(), en, t(), mn, i() (+7 more)

### Community 37 - "_"
Cohesion: 0.03
Nodes (50): _, ae(), at, bs(), bt(), ce(), ct(), dt (+42 more)

### Community 39 - "pt"
Cohesion: 0.03
Nodes (4): eh, jt(), Mh, pt()

### Community 40 - "assets/js/webgl-backgrounds.js"
Cohesion: 0.06
Nodes (61): gt, buildStrandsPalette(), easePower2InOut(), getOptimizedDPR(), hexToRgb(), hexToRgbArr(), initAcidSquares(), initAntigravity() (+53 more)

### Community 41 - ".copy"
Cohesion: 0.06
Nodes (18): cr, er, he(), ke, ki(), Lt, Ot, sr() (+10 more)

### Community 42 - "se"
Cohesion: 0.04
Nodes (7): ce(), hh, ia, _s(), n(), se, updateMatrixWorld()

### Community 44 - "ws"
Cohesion: 0.06
Nodes (55): d(), u(), dispose(), y(), gi(), C(), gs, l() (+47 more)

### Community 47 - "pt"
Cohesion: 0.06
Nodes (12): bi(), Fs(), _i(), pn, pt, Se(), Si(), Ti() (+4 more)

### Community 49 - "e"
Cohesion: 0.06
Nodes (25): bindSkeletons(), cl, hl, ic, ii, il(), load(), oc (+17 more)

### Community 50 - "W"
Cohesion: 0.05
Nodes (21): be(), br, Ds(), Ie(), K, kr, Ne(), nn() (+13 more)

### Community 52 - "en"
Cohesion: 0.08
Nodes (11): ca, v(), en, Ga, hh, mn, i(), Pa (+3 more)

### Community 57 - "U"
Cohesion: 0.05
Nodes (18): ai(), ci(), di(), fi(), gi(), hi(), ii(), li() (+10 more)

### Community 61 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 63 - "copy"
Cohesion: 0.03
Nodes (16): Aa, ai, bt, clone(), copy(), ec, ei, jn() (+8 more)

### Community 64 - ".fromArray"
Cohesion: 0.06
Nodes (7): Re(), dl, gs, la, ts(), v(), ys

### Community 65 - ".toJSON"
Cohesion: 0.06
Nodes (6): r(), dl, go, la, tc, ts()

### Community 66 - ".rotateOnAxis"
Cohesion: 0.18
Nodes (3): Ee(), Te(), xe()

### Community 67 - "Kn"
Cohesion: 0.08
Nodes (6): fs, Jl, kl, Kn, Ql, vl()

### Community 68 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 69 - "tn"
Cohesion: 0.09
Nodes (11): cs, fr(), A(), E(), m(), v(), p(), ns() (+3 more)

### Community 70 - "tn"
Cohesion: 0.08
Nodes (3): $e(), Ke(), tn

### Community 71 - "ks"
Cohesion: 0.10
Nodes (3): ge(), ks, me()

### Community 72 - "q"
Cohesion: 0.09
Nodes (8): As(), en, gr, q, sn, Vr(), kr(), vr()

### Community 74 - "wo"
Cohesion: 0.18
Nodes (3): jo, wo, xo

### Community 75 - "bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

### Community 77 - "V"
Cohesion: 0.08
Nodes (4): De(), ji(), qi(), V

### Community 79 - "pt"
Cohesion: 0.08
Nodes (9): bi(), _i(), pn, pt, Se(), Si(), Ti(), vi() (+1 more)

### Community 80 - "Na"
Cohesion: 0.22
Nodes (4): Ba, Ko, Na, _o

### Community 82 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 83 - "ml"
Cohesion: 0.10
Nodes (3): Al, ml, Rl

### Community 84 - "ct"
Cohesion: 0.14
Nodes (4): ct(), es(), ns(), Mt()

### Community 86 - "ar"
Cohesion: 0.16
Nodes (3): ar, dr(), pr()

### Community 87 - "Kn"
Cohesion: 0.13
Nodes (4): fs, Jl, Kn, vl()

### Community 89 - "MainActivity"
Cohesion: 0.26
Nodes (8): android.annotation.SuppressLint, MainActivity, android.os.Bundle, android.webkit.WebView, androidx.appcompat.app.AppCompatActivity, androidx.webkit.WebViewAssetLoader, Override, WebView

### Community 92 - "zl"
Cohesion: 0.20
Nodes (4): n(), parseShapes(), Yl, zl

### Community 96 - ".update"
Cohesion: 0.15
Nodes (4): Fs(), is, rr, Ys()

### Community 98 - "⌘ Shortcuts Hub"
Cohesion: 0.33
Nodes (5): 📱 Build Android Nativo (`com.shortcutshub.app`), 🌐 Executar Localmente (Web), ✨ Interface & Background Engine (Binaural Pro), 📦 Plataformas & Cobertura (`905` itens em `13` plataformas), ⌘ Shortcuts Hub

### Community 100 - "ps"
Cohesion: 0.22
Nodes (16): s(), G(), H(), O(), U(), ps(), B(), G() (+8 more)

### Community 104 - ".toJSON"
Cohesion: 0.12
Nodes (3): ac, r(), tc

### Community 106 - "build_android_apk.sh"
Cohesion: 0.33
Nodes (5): ANDROID_HOME, BUILD_TOOLS, JAVA_HOME, PATH, build_android_apk.sh script

### Community 108 - "ct"
Cohesion: 0.14
Nodes (4): ct(), es(), ns(), Mt()

### Community 109 - "gradlew"
Cohesion: 0.83
Nodes (3): gradlew script, die(), warn()

### Community 111 - ".fromJSON"
Cohesion: 0.14
Nodes (4): n(), parseShapes(), Yl, zl

### Community 112 - "mr"
Cohesion: 0.15
Nodes (4): kt(), mr, Ut(), yr

### Community 118 - "assets/app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 119 - "gt"
Cohesion: 0.15
Nodes (10): j(), bi(), fi(), li(), ms(), K(), Q(), gt() (+2 more)

### Community 121 - "wo"
Cohesion: 0.17
Nodes (3): jo, wo, xo

### Community 122 - "ds"
Cohesion: 0.27
Nodes (8): ds(), F(), G(), k(), V(), z(), F(), z()

### Community 123 - ".rotateOnAxis"
Cohesion: 0.20
Nodes (3): Ee(), Te(), xe()

### Community 124 - "assets/bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

### Community 125 - "fo"
Cohesion: 0.24
Nodes (4): fo(), mo(), l(), po

### Community 129 - ".setHSL"
Cohesion: 0.33
Nodes (3): dt(), Qe(), ut()

## Knowledge Gaps
- **69 isolated node(s):** `fe`, `Ei`, `J`, `H`, `ir` (+64 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1323 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **52 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `Lt`, `Ce`, `assets/js/webgl-backgrounds.js`, `.copy`, `W`, `U`, `.fromArray`, `tn`, `ks`, `q`, `V`, `pt`, `.z`, `ar`, `it`, `.update`, `mr`, `le`, `.rotateOnAxis`?**
  _High betweenness centrality (0.092) - this node is a cross-community bridge._
- **Why does `_` connect `_` to `js/webgl-backgrounds.js`, `U`, `ar`, `tn`, `q`, `.z`, `.copy`, `be`, `W`, `V`, `ks`, `le`, `Ce`, `js/vendor/three.min.js`, `Lt`, `e`, `se`, `pt`, `.applyMatrix4`, `.rotateOnAxis`, `fe`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `.fromArray`, `copy`, `ps`, `tn`, `nc`, `tn`, `.copy`, `xc`, `ct`, `Lt`, `e`, `en`, `gt`, `yo`, `vt`, `Ce`, `assets/js/vendor/three.min.js`, `St`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **What connects `fe`, `Ei`, `J` to the rest of the system?**
  _69 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `extract_data.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12 - nodes in this community are weakly interconnected._
- **Should `js/webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06218487394957983 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.03239289446185998 - nodes in this community are weakly interconnected._