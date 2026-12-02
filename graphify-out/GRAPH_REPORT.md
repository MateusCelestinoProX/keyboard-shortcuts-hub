# Graph Report - keyboard-shortcuts  (2026-12-02)

## Corpus Check
- 14 files · ~656,548 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2294 nodes · 5277 edges · 120 communities (60 shown, 50 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 337 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `59f97c73`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- extract_data.py
- webgl-backgrounds.js
- app.js
- _
- U
- ar
- tn
- K
- .z
- sr
- be
- pt
- V
- ks
- ps
- W
- le
- .update
- three.min.js
- pt
- ws
- Lt
- tn
- At
- .constructor
- vt
- e
- St
- sn
- Lc
- rh
- ya
- Ne
- i
- constructor
- nl
- eh
- xc
- .multiplyScalar
- parseObject
- Wn
- se
- yc
- .constructor
- yt
- jc
- .subVectors
- .toJSON
- updateMatrixWorld
- ei
- ml
- .copy
- nc
- .intersectMeshes
- yo
- .dispatchEvent
- Xe
- ls
- .setFromMatrixPosition
- bt
- ai
- copy
- jt
- la
- Ce
- Kn
- en
- ol
- us
- .removeEventListener
- .addAttribute
- wo
- bg-engine.js
- .getRenderList
- .x
- .apply
- Na
- bl
- .invert
- gt
- es
- fo
- gr
- parse
- pi
- MainActivity
- fl
- qc
- .fromJSON
- q
- ct
- ia
- ic
- .updateProjectionMatrix
- ds
- sc
- Rl
- .multiplyMatrices
- rc
- Zc
- build_android_apk.sh
- pl
- bind
- gradlew
- ms
- qo
- hs
- fn
- on
- pn

## God Nodes (most connected - your core abstractions)
1. `_` - 208 edges
2. `Lt` - 135 edges
3. `copy()` - 128 edges
4. `vt` - 90 edges
5. `ws()` - 70 edges
6. `tn` - 65 edges
7. `St` - 60 edges
8. `Ce` - 59 edges
9. `sn` - 53 edges
10. `se` - 49 edges

## Surprising Connections (you probably didn't know these)
- `xi()` --indirect_call--> `f()`  [INFERRED]
  js/ogl.js → js/vendor/three.min.js
- `ws()` --indirect_call--> `R()`  [INFERRED]
  js/vendor/three.min.js → js/ogl.js
- `ws()` --indirect_call--> `L()`  [INFERRED]
  js/vendor/three.min.js → js/ogl.js
- `j()` --indirect_call--> `Y()`  [INFERRED]
  js/ogl.js → js/vendor/three.min.js
- `gt()` --indirect_call--> `j()`  [INFERRED]
  js/vendor/three.min.js → js/ogl.js

## Import Cycles
- None detected.

## Communities (120 total, 50 thin omitted)

### Community 0 - "extract_data.py"
Cohesion: 0.16
Nodes (15): macos_special_shortcuts(), main(), normalize_table(), NotionTableParser, parse_bangs(), parse_html_tables(), parse_notion(), parse_simple_platform() (+7 more)

### Community 1 - "webgl-backgrounds.js"
Cohesion: 0.06
Nodes (60): buildStrandsPalette(), easePower2InOut(), getOptimizedDPR(), hexToRgb(), hexToRgbArr(), initAcidSquares(), initAntigravity(), initAurora() (+52 more)

### Community 2 - "app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 3 - "_"
Cohesion: 0.03
Nodes (50): _, ae(), at, bs(), bt(), ce(), ct(), dt (+42 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (15): ai(), ci(), di(), fi(), gi(), hi(), ii(), li() (+7 more)

### Community 5 - "ar"
Cohesion: 0.09
Nodes (6): ar, dr(), mr, Ot, pr(), yr

### Community 7 - "tn"
Cohesion: 0.15
Nodes (6): fr(), A(), E(), m(), ns(), tn

### Community 8 - "K"
Cohesion: 0.22
Nodes (3): br, K, kr

### Community 9 - ".z"
Cohesion: 0.06
Nodes (5): Gs(), Hs(), qs(), Xs(), xs

### Community 10 - "sr"
Cohesion: 0.09
Nodes (13): er, he(), ke, Lt, nn(), sr(), C(), et() (+5 more)

### Community 11 - "be"
Cohesion: 0.24
Nodes (6): be(), gt, rn, l(), h(), l()

### Community 12 - "pt"
Cohesion: 0.09
Nodes (10): bi(), _i(), pn, pt, Si(), vi(), xn, zi() (+2 more)

### Community 13 - "V"
Cohesion: 0.08
Nodes (4): De(), ji(), qi(), V

### Community 15 - "ps"
Cohesion: 0.20
Nodes (20): G(), k(), V(), s(), F(), G(), H(), O() (+12 more)

### Community 16 - "W"
Cohesion: 0.11
Nodes (6): Ds(), it, on, St, un, W

### Community 18 - ".update"
Cohesion: 0.12
Nodes (5): cs, Fs(), is, rr, Ys()

### Community 19 - "three.min.js"
Cohesion: 0.04
Nodes (31): Vr(), bi(), bs, $c(), er(), fi(), Ga, Hi() (+23 more)

### Community 21 - "ws"
Cohesion: 0.16
Nodes (14): A(), C(), f(), m(), mt(), _t, ws(), At() (+6 more)

### Community 23 - "tn"
Cohesion: 0.06
Nodes (7): bo, dt(), $e(), Qe(), ss(), tn, ut()

### Community 24 - "At"
Cohesion: 0.05
Nodes (4): pe, xe(), At, fe

### Community 27 - "e"
Cohesion: 0.26
Nodes (5): cl, load(), or(), e(), o()

### Community 29 - "sn"
Cohesion: 0.05
Nodes (8): an, cn, dn, hn, ln, sn, un, Yh()

### Community 30 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 32 - "ya"
Cohesion: 0.09
Nodes (18): Ah, ao(), eo(), fh, ho(), io(), ja(), lo() (+10 more)

### Community 34 - "i"
Cohesion: 0.15
Nodes (21): br(), i(), t(), l(), o(), hr(), i(), a() (+13 more)

### Community 35 - "constructor"
Cohesion: 0.08
Nodes (11): ca, co(), constructor(), Da, v(), en, mn, i() (+3 more)

### Community 39 - ".multiplyScalar"
Cohesion: 0.07
Nodes (5): Ea(), ht(), re, setDirection(), setFromCamera()

### Community 40 - "parseObject"
Cohesion: 0.20
Nodes (4): fa, $l, parseObject(), ta

### Community 41 - "Wn"
Cohesion: 0.11
Nodes (23): _allocateTargets(), _applyPMREM(), _blur(), _cleanup(), compileCubemapShader(), compileEquirectangularShader(), _compileMaterial(), fromCubemap() (+15 more)

### Community 42 - "se"
Cohesion: 0.07
Nodes (4): as(), is(), os(), se

### Community 44 - ".constructor"
Cohesion: 0.12
Nodes (18): d(), u(), S(), y(), gi(), v(), mc(), mi() (+10 more)

### Community 45 - "yt"
Cohesion: 0.09
Nodes (3): vi(), h(), yt

### Community 47 - ".subVectors"
Cohesion: 0.18
Nodes (3): ze, je, jn()

### Community 48 - ".toJSON"
Cohesion: 0.10
Nodes (4): ac, r(), el, tc

### Community 49 - "updateMatrixWorld"
Cohesion: 0.19
Nodes (3): Si(), ti, updateMatrixWorld()

### Community 50 - "ei"
Cohesion: 0.15
Nodes (6): ei, Et, ni, rt, Tt(), yi()

### Community 52 - ".copy"
Cohesion: 0.08
Nodes (11): v(), Ie(), Ne(), or, j(), Ti(), tr, R() (+3 more)

### Community 57 - ".dispatchEvent"
Cohesion: 0.16
Nodes (4): Re(), gs, v(), ys

### Community 58 - "Xe"
Cohesion: 0.11
Nodes (7): _a, Do, go, Rs, Vs, Xe(), zo

### Community 60 - ".setFromMatrixPosition"
Cohesion: 0.11
Nodes (6): _e(), Se(), we(), yi(), qn, b()

### Community 61 - "bt"
Cohesion: 0.13
Nodes (4): bt, li(), Ra, Tt

### Community 63 - "copy"
Cohesion: 0.10
Nodes (5): clone(), copy(), ec, ts(), Xn()

### Community 64 - "jt"
Cohesion: 0.10
Nodes (3): kt(), Ut(), jt()

### Community 66 - "Ce"
Cohesion: 0.11
Nodes (4): Ee(), Te(), Ce, sh

### Community 67 - "Kn"
Cohesion: 0.15
Nodes (3): fs, Kn, Yl

### Community 70 - "ol"
Cohesion: 0.10
Nodes (6): dl, ol, setTexturePath(), uc, ul, vc

### Community 71 - "us"
Cohesion: 0.17
Nodes (4): cs, kl, Ql, us()

### Community 72 - ".removeEventListener"
Cohesion: 0.31
Nodes (5): dispose(), s(), G(), U(), i()

### Community 74 - "wo"
Cohesion: 0.18
Nodes (3): jo, wo, xo

### Community 75 - "bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

### Community 80 - "Na"
Cohesion: 0.18
Nodes (5): Ba, Ko, Na, _o, to()

### Community 83 - "gt"
Cohesion: 0.50
Nodes (5): K(), Q(), gt(), _t(), V()

### Community 85 - "fo"
Cohesion: 0.24
Nodes (4): fo(), mo(), l(), po

### Community 87 - "parse"
Cohesion: 0.12
Nodes (12): bindSkeletons(), hl, ii, oc, parse(), parseAnimations(), parseGeometries(), parseImages() (+4 more)

### Community 88 - "pi"
Cohesion: 0.15
Nodes (4): ci, pi(), p(), Wl

### Community 89 - "MainActivity"
Cohesion: 0.26
Nodes (8): android.annotation.SuppressLint, MainActivity, android.os.Bundle, android.webkit.WebView, androidx.appcompat.app.AppCompatActivity, androidx.webkit.WebViewAssetLoader, Override, WebView

### Community 92 - ".fromJSON"
Cohesion: 0.11
Nodes (4): Al, n(), parseShapes(), zl

### Community 99 - "ds"
Cohesion: 0.15
Nodes (4): ds(), F(), z(), ge

### Community 106 - "build_android_apk.sh"
Cohesion: 0.33
Nodes (5): ANDROID_HOME, BUILD_TOOLS, JAVA_HOME, PATH, build_android_apk.sh script

### Community 109 - "gradlew"
Cohesion: 0.83
Nodes (3): gradlew script, die(), warn()

## Knowledge Gaps
- **35 isolated node(s):** `build_android_apk.sh script`, `BUILD_TOOLS`, `JAVA_HOME`, `ANDROID_HOME`, `PATH` (+30 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 657 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `webgl-backgrounds.js`, `U`, `ar`, `tn`, `K`, `.z`, `sr`, `be`, `pt`, `V`, `ks`, `W`, `le`, `.update`, `three.min.js`, `At`, `.subVectors`, `.copy`, `.intersectMeshes`, `.dispatchEvent`, `.setFromMatrixPosition`, `ai`, `jt`, `Ce`, `en`, `.addAttribute`, `.getRenderList`, `.x`, `gr`, `q`?**
  _High betweenness centrality (0.350) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `.z`, `sr`, `ps`, `three.min.js`, `Lt`, `tn`, `vt`, `St`, `i`, `constructor`, `.multiplyScalar`, `se`, `.constructor`, `updateMatrixWorld`, `ei`, `.copy`, `yo`, `.dispatchEvent`, `Xe`, `bt`, `ai`, `copy`, `Ce`, `.applyMatrix4`, `.removeEventListener`, `.apply`, `gt`, `parse`, `ct`, `ia`, `ds`?**
  _High betweenness centrality (0.151) - this node is a cross-community bridge._
- **Why does `R()` connect `.copy` to `sr`, `_`, `ws`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `ws()` (e.g. with `L()` and `R()`) actually correct?**
  _`ws()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `build_android_apk.sh script`, `BUILD_TOOLS`, `JAVA_HOME` to the rest of the system?**
  _35 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06464883925947693 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.03320599471054952 - nodes in this community are weakly interconnected._