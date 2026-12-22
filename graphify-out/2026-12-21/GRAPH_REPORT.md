# Graph Report - keyboard-shortcuts-hub  (2026-12-20)

## Corpus Check
- 21 files · ~1,313,063 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4566 nodes · 10570 edges · 137 communities (78 shown, 50 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 660 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fa323cca`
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
- ws
- .multiplyScalar
- le
- Ce
- js/vendor/three.min.js
- pt
- ms
- Lt
- tn
- At
- Ce
- vt
- assets/js/vendor/three.min.js
- St
- sn
- Lc
- Lt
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
- .constructor
- yt
- jc
- pt
- .fromJSON
- e
- q
- ml
- constructor
- nc
- vt
- yo
- U
- At
- ls
- St
- sn
- .intersectMeshes
- copy
- la
- .toJSON
- be
- Kn
- Lc
- tn
- tn
- ks
- en
- xc
- ._update
- bg-engine.js
- jc
- V
- yc
- W
- .update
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
- mr
- _sceneToCubeUV
- el
- yt
- fe
- .update
- ⌘ Shortcuts Hub
- en
- gt
- .setHSL
- nc
- Ll
- .toJSON
- bl
- build_android_apk.sh
- pl
- .parse
- gradlew
- bind
- .fromJSON
- mr
- ls
- yo
- assets/app.js
- le
- ac
- .rotateOnAxis
- assets/bg-engine.js
- ss
- fl
- qc
- qc
- _a
- Do
- ._update
- pl
- zo
- qo
- Zc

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
- `tt()` --indirect_call--> `Y()`  [INFERRED]
  android/app/src/main/assets/js/ogl.js → android/app/src/main/assets/js/vendor/three.min.js
- `gt()` --indirect_call--> `tt()`  [INFERRED]
  android/app/src/main/assets/js/vendor/three.min.js → android/app/src/main/assets/js/ogl.js

## Import Cycles
- None detected.

## Communities (137 total, 50 thin omitted)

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
Cohesion: 0.11
Nodes (9): fr(), A(), E(), m(), v(), ns(), tn, tr (+1 more)

### Community 8 - "q"
Cohesion: 0.08
Nodes (9): As(), br, p(), gr, K, kr, nr, q (+1 more)

### Community 9 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 10 - ".copy"
Cohesion: 0.05
Nodes (22): er, he(), Ie(), ke, Lt, Ne(), nn(), or (+14 more)

### Community 11 - "be"
Cohesion: 0.18
Nodes (7): be(), gt, rn, l(), Se(), h(), l()

### Community 12 - "W"
Cohesion: 0.11
Nodes (6): Ds(), it, on, St, un, W

### Community 13 - "V"
Cohesion: 0.08
Nodes (4): De(), ji(), qi(), V

### Community 14 - "ks"
Cohesion: 0.09
Nodes (3): ge(), ks, me()

### Community 15 - "ws"
Cohesion: 0.05
Nodes (52): j(), L(), tt(), dispose(), ds(), F(), G(), k() (+44 more)

### Community 16 - ".multiplyScalar"
Cohesion: 0.05
Nodes (8): S(), A(), ht(), Ne, re, rh, setDirection(), setFromCamera()

### Community 18 - "Ce"
Cohesion: 0.04
Nodes (13): Ee(), Te(), Ce, fa, $l, la, parseObject(), sh (+5 more)

### Community 19 - "js/vendor/three.min.js"
Cohesion: 0.02
Nodes (73): Vr(), _allocateTargets(), ao(), Ba, bi(), bs, $c(), co() (+65 more)

### Community 20 - "pt"
Cohesion: 0.03
Nodes (7): eh, fo(), jt(), mo(), l(), po, pt()

### Community 22 - "Lt"
Cohesion: 0.03
Nodes (13): as(), Ea(), y(), A(), ht(), is(), Lt, Ne (+5 more)

### Community 25 - "Ce"
Cohesion: 0.04
Nodes (16): _e(), bindSkeletons(), Ce, t(), hh, hs, parseSkeletons(), Ql (+8 more)

### Community 27 - "assets/js/vendor/three.min.js"
Cohesion: 0.02
Nodes (83): _a, Ah, ao(), _applyPMREM(), Ba, _blur(), $c(), _cleanup() (+75 more)

### Community 29 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 30 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 31 - "Lt"
Cohesion: 0.03
Nodes (6): as(), ia, is(), Lt, p(), se

### Community 32 - "ws"
Cohesion: 0.04
Nodes (48): Re(), _allocateTargets(), bs, d(), u(), y(), Et, ge (+40 more)

### Community 33 - "copy"
Cohesion: 0.04
Nodes (15): ri(), Aa, ai, bo, bt, clone(), copy(), ec (+7 more)

### Community 34 - "e"
Cohesion: 0.05
Nodes (49): ze, bindSkeletons(), br(), cl, dc, i(), t(), er() (+41 more)

### Community 35 - "constructor"
Cohesion: 0.06
Nodes (22): ca, ci, constructor(), Da, v(), en, fh, hh (+14 more)

### Community 37 - "_"
Cohesion: 0.03
Nodes (53): _, ae(), at, bs(), bt(), ce(), ct(), dt (+45 more)

### Community 39 - "pt"
Cohesion: 0.04
Nodes (4): eh, jt(), pt(), Dt()

### Community 40 - "assets/js/webgl-backgrounds.js"
Cohesion: 0.07
Nodes (65): activeRafHandles, buildStrandsPalette(), cancelAnimationFrame(), easePower2InOut(), flushPendingResumeCallbacks(), getOptimizedDPR(), hexToRgb(), hexToRgbArr() (+57 more)

### Community 41 - ".copy"
Cohesion: 0.05
Nodes (17): cr, er, he(), ke, ki(), Lt, Ot, sr() (+9 more)

### Community 42 - "se"
Cohesion: 0.04
Nodes (13): _e(), d(), u(), S(), ia, qn, p(), _s() (+5 more)

### Community 44 - ".constructor"
Cohesion: 0.08
Nodes (14): Re(), fs, gn(), gs, o(), mi(), g(), m() (+6 more)

### Community 47 - "pt"
Cohesion: 0.09
Nodes (8): bi(), _i(), pn, pt, Si(), Ti(), vi(), zi()

### Community 48 - ".fromJSON"
Cohesion: 0.11
Nodes (4): Al, n(), parseShapes(), zl

### Community 49 - "e"
Cohesion: 0.05
Nodes (46): ze, br(), cl, i(), dispose(), ei, s(), er() (+38 more)

### Community 50 - "q"
Cohesion: 0.07
Nodes (12): As(), br, p(), gr, K, kr, nr, q (+4 more)

### Community 52 - "constructor"
Cohesion: 0.05
Nodes (18): ca, ci, constructor(), Da, v(), Ea(), en, Mh (+10 more)

### Community 55 - "vt"
Cohesion: 0.04
Nodes (4): fo(), vt, Yl, zo

### Community 57 - "U"
Cohesion: 0.05
Nodes (15): ai(), ci(), di(), gi(), hi(), ii(), li(), mi() (+7 more)

### Community 61 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 62 - ".intersectMeshes"
Cohesion: 0.15
Nodes (3): cr, Fs(), ki()

### Community 63 - "copy"
Cohesion: 0.02
Nodes (26): ri(), Aa, Ah, ai, bo, bt, clone(), copy() (+18 more)

### Community 65 - ".toJSON"
Cohesion: 0.09
Nodes (4): ac, r(), dl, tc

### Community 66 - "be"
Cohesion: 0.11
Nodes (11): be(), gt, Ie(), Ne(), nn(), or, l(), ve (+3 more)

### Community 68 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 69 - "tn"
Cohesion: 0.11
Nodes (9): fr(), A(), E(), m(), v(), ns(), tn, tr (+1 more)

### Community 70 - "tn"
Cohesion: 0.05
Nodes (8): dt(), $e(), Ke(), ms(), Qe(), ss(), tn, ut()

### Community 71 - "ks"
Cohesion: 0.10
Nodes (3): ge(), ks, me()

### Community 75 - "bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

### Community 77 - "V"
Cohesion: 0.09
Nodes (4): De(), ji(), qi(), V

### Community 79 - "W"
Cohesion: 0.05
Nodes (16): bi(), Fs(), _i(), on, pn, pt, rn, rr (+8 more)

### Community 80 - ".update"
Cohesion: 0.16
Nodes (4): cs, is, rr, Ys()

### Community 82 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 84 - "ct"
Cohesion: 0.13
Nodes (4): ct(), es(), ns(), Mt()

### Community 86 - "ar"
Cohesion: 0.16
Nodes (3): ar, dr(), pr()

### Community 87 - "Kn"
Cohesion: 0.11
Nodes (4): fs, Jl, Kn, vl()

### Community 88 - "it"
Cohesion: 0.16
Nodes (3): Ds(), it, St

### Community 89 - "MainActivity"
Cohesion: 0.26
Nodes (8): android.annotation.SuppressLint, MainActivity, android.os.Bundle, android.webkit.WebView, androidx.appcompat.app.AppCompatActivity, androidx.webkit.WebViewAssetLoader, Override, WebView

### Community 91 - "mr"
Cohesion: 0.15
Nodes (4): kt(), mr, Ut(), yr

### Community 92 - "_sceneToCubeUV"
Cohesion: 0.20
Nodes (12): _applyPMREM(), _blur(), _cleanup(), fromCubemap(), fromEquirectangular(), fromScene(), _fromTexture(), _halfBlur() (+4 more)

### Community 94 - "yt"
Cohesion: 0.06
Nodes (5): ct(), es(), ns(), Mt(), yt

### Community 96 - ".update"
Cohesion: 0.20
Nodes (3): cs, is, Ys()

### Community 98 - "⌘ Shortcuts Hub"
Cohesion: 0.33
Nodes (5): 📱 Build Android Nativo (`com.shortcutshub.app`), 🌐 Executar Localmente (Web), ✨ Interface & Background Engine (Binaural Pro), 📦 Plataformas & Cobertura (`906` itens em `13` plataformas), ⌘ Shortcuts Hub

### Community 100 - "gt"
Cohesion: 0.05
Nodes (39): j(), bi(), ds(), F(), G(), k(), V(), z() (+31 more)

### Community 101 - ".setHSL"
Cohesion: 0.33
Nodes (3): dt(), Qe(), ut()

### Community 102 - "nc"
Cohesion: 0.13
Nodes (3): bind(), getValue(), nc

### Community 104 - ".toJSON"
Cohesion: 0.12
Nodes (3): Al, r(), tc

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
Nodes (4): n(), el, parseShapes(), zl

### Community 112 - "mr"
Cohesion: 0.15
Nodes (4): kt(), mr, Ut(), yr

### Community 118 - "assets/app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 123 - ".rotateOnAxis"
Cohesion: 0.20
Nodes (3): Ee(), Te(), xe()

### Community 124 - "assets/bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

## Knowledge Gaps
- **75 isolated node(s):** `fe`, `Ei`, `J`, `H`, `ir` (+70 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1331 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `Ce`, `ws`, `copy`, `assets/js/webgl-backgrounds.js`, `.copy`, `e`, `q`, `U`, `be`, `tn`, `ks`, `en`, `V`, `W`, `.z`, `ar`, `it`, `.update`, `mr`, `le`, `.rotateOnAxis`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Why does `_` connect `_` to `js/webgl-backgrounds.js`, `U`, `ar`, `tn`, `q`, `.z`, `.copy`, `be`, `W`, `V`, `ks`, `le`, `Ce`, `js/vendor/three.min.js`, `e`, `se`, `.constructor`, `pt`, `.intersectMeshes`, `copy`, `.update`, `mr`, `fe`, `en`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `copy`, `gt`, `tn`, `tn`, `pt`, `.copy`, `xc`, `.multiplyScalar`, `e`, `constructor`, `yo`, `vt`, `Ce`, `assets/js/vendor/three.min.js`, `St`, `yt`, `Lt`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **What connects `fe`, `Ei`, `J` to the rest of the system?**
  _75 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `extract_data.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12 - nodes in this community are weakly interconnected._
- **Should `js/webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06818181818181818 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.031710362047440696 - nodes in this community are weakly interconnected._