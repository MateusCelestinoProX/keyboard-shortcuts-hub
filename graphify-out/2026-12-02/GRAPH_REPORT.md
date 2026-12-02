# Graph Report - keyboard-shortcuts  (2026-12-02)

## Corpus Check
- 15 files · ~656,980 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2300 nodes · 5282 edges · 112 communities (62 shown, 41 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 337 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eb476334`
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
- W
- V
- ks
- gt
- it
- le
- .update
- three.min.js
- pt
- ws
- Lt
- tn
- At
- .copy
- vt
- load
- St
- sn
- Lc
- Xe
- Ne
- constructor
- en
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
- .add
- .toJSON
- update
- xs
- ml
- ke
- nc
- ls
- .computeFrenetFrames
- yo
- .dispatchEvent
- re
- ya
- .invert
- bt
- .applyMatrix4
- copy
- jt
- la
- Ce
- Kn
- en
- ol
- kl
- Jr
- .addAttribute
- wo
- bg-engine.js
- .getRenderList
- .x
- rh
- Na
- bl
- updateMatrixWorld
- es
- fo
- gr
- ei
- clone
- MainActivity
- fl
- qc
- .fromJSON
- el
- q
- ct
- ia
- ic
- ⌘ Shortcuts Hub
- ge
- cs
- Et
- rc
- Zc
- build_android_apk.sh
- pl
- bind
- gradlew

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

## Communities (112 total, 41 thin omitted)

### Community 0 - "extract_data.py"
Cohesion: 0.16
Nodes (15): macos_special_shortcuts(), main(), normalize_table(), NotionTableParser, parse_bangs(), parse_html_tables(), parse_notion(), parse_simple_platform() (+7 more)

### Community 1 - "webgl-backgrounds.js"
Cohesion: 0.06
Nodes (61): gt, buildStrandsPalette(), easePower2InOut(), getOptimizedDPR(), hexToRgb(), hexToRgbArr(), initAcidSquares(), initAntigravity() (+53 more)

### Community 2 - "app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 3 - "_"
Cohesion: 0.04
Nodes (46): _, ae(), at, bs(), bt(), ce(), ct(), dt (+38 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (16): ai(), ci(), di(), fi(), gi(), hi(), ii(), li() (+8 more)

### Community 5 - "ar"
Cohesion: 0.09
Nodes (5): ar, kt(), mr, Ut(), yr

### Community 7 - "tn"
Cohesion: 0.15
Nodes (6): fr(), A(), E(), m(), ns(), tn

### Community 8 - "K"
Cohesion: 0.22
Nodes (3): br, K, kr

### Community 9 - ".z"
Cohesion: 0.07
Nodes (6): Gs(), Hs(), Os(), qs(), Rt(), Xs()

### Community 10 - "sr"
Cohesion: 0.11
Nodes (12): Ie(), Ne(), nn(), or, sr(), C(), et(), L() (+4 more)

### Community 11 - "be"
Cohesion: 0.31
Nodes (5): be(), rn, l(), h(), l()

### Community 12 - "W"
Cohesion: 0.07
Nodes (12): bi(), Fs(), _i(), on, pn, pt, Si(), Ti() (+4 more)

### Community 13 - "V"
Cohesion: 0.09
Nodes (3): De(), qi(), V

### Community 15 - "gt"
Cohesion: 0.14
Nodes (28): bi(), ds(), F(), G(), k(), V(), s(), F() (+20 more)

### Community 16 - "it"
Cohesion: 0.15
Nodes (3): Ds(), it, St

### Community 18 - ".update"
Cohesion: 0.15
Nodes (4): cs, is, rr, Ys()

### Community 19 - "three.min.js"
Cohesion: 0.04
Nodes (25): bs, $c(), Ga, Hi(), hr(), intersectObject(), intersectObjects(), ir() (+17 more)

### Community 21 - "ws"
Cohesion: 0.11
Nodes (17): s(), gn(), C(), i(), a(), o(), setValue(), uh() (+9 more)

### Community 23 - "tn"
Cohesion: 0.05
Nodes (8): bo, dt(), $e(), ms(), Qe(), ss(), tn, ut()

### Community 24 - "At"
Cohesion: 0.05
Nodes (7): pe, xe(), At, fe, ht(), setFromCartesianCoords(), setFromVector3()

### Community 25 - ".copy"
Cohesion: 0.15
Nodes (4): he(), Lt, Ot, ur()

### Community 27 - "load"
Cohesion: 0.18
Nodes (9): bindSkeletons(), cl, load(), oc, parse(), parseAnimations(), parseGeometries(), parseSkeletons() (+1 more)

### Community 29 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 30 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 32 - "Xe"
Cohesion: 0.08
Nodes (19): _a, ao(), Do, eo(), go, ho(), hs, io() (+11 more)

### Community 34 - "constructor"
Cohesion: 0.16
Nodes (20): ze, br(), constructor(), i(), t(), er(), l(), o() (+12 more)

### Community 35 - "en"
Cohesion: 0.10
Nodes (9): ca, ci, Da, v(), en, mn, i(), p() (+1 more)

### Community 39 - ".multiplyScalar"
Cohesion: 0.09
Nodes (6): as(), is(), Ll, os(), setDirection(), setFromCamera()

### Community 40 - "parseObject"
Cohesion: 0.10
Nodes (7): fa, $l, parseObject(), Rs, ta, tc, Vs

### Community 41 - "Wn"
Cohesion: 0.12
Nodes (20): _applyPMREM(), _blur(), _cleanup(), compileCubemapShader(), compileEquirectangularShader(), _compileMaterial(), fromCubemap(), fromEquirectangular() (+12 more)

### Community 44 - ".constructor"
Cohesion: 0.09
Nodes (26): _allocateTargets(), d(), u(), dc, S(), y(), gi(), v() (+18 more)

### Community 45 - "yt"
Cohesion: 0.09
Nodes (3): vi(), h(), yt

### Community 48 - ".toJSON"
Cohesion: 0.12
Nodes (3): ac, Al, r()

### Community 49 - "update"
Cohesion: 0.11
Nodes (14): dispose(), fi(), ni, pi(), p(), V(), Si(), ti (+6 more)

### Community 50 - "xs"
Cohesion: 0.15
Nodes (3): rt, Tt, xs

### Community 52 - "ke"
Cohesion: 0.09
Nodes (9): er, v(), ji(), ke, j(), tr, R(), ue() (+1 more)

### Community 55 - ".computeFrenetFrames"
Cohesion: 0.15
Nodes (4): cr, dr(), ki(), pr()

### Community 57 - ".dispatchEvent"
Cohesion: 0.14
Nodes (5): Re(), vs(), gs, v(), ys

### Community 59 - "ya"
Cohesion: 0.15
Nodes (7): Ah, co(), fh, lo(), Mh, uo(), ya

### Community 60 - ".invert"
Cohesion: 0.11
Nodes (6): _e(), Se(), we(), yi(), hh, qn

### Community 61 - "bt"
Cohesion: 0.14
Nodes (4): Aa, bt, li(), Ra

### Community 62 - ".applyMatrix4"
Cohesion: 0.16
Nodes (3): ri(), Ea(), jn()

### Community 63 - "copy"
Cohesion: 0.09
Nodes (4): ai, copy(), ec, sc

### Community 66 - "Ce"
Cohesion: 0.11
Nodes (4): Ee(), Te(), Ce, sh

### Community 67 - "Kn"
Cohesion: 0.15
Nodes (3): fs, Jl, Kn

### Community 70 - "ol"
Cohesion: 0.10
Nodes (6): dl, ol, setTexturePath(), uc, ul, vc

### Community 71 - "kl"
Cohesion: 0.17
Nodes (3): kl, Ql, vl()

### Community 72 - "Jr"
Cohesion: 0.22
Nodes (7): Vr(), Jr(), kr(), nr(), qr(), vr(), zr()

### Community 74 - "wo"
Cohesion: 0.18
Nodes (3): jo, wo, xo

### Community 75 - "bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

### Community 80 - "Na"
Cohesion: 0.20
Nodes (5): Ba, Ko, Na, _o, to()

### Community 82 - "updateMatrixWorld"
Cohesion: 0.14
Nodes (3): _s(), n(), updateMatrixWorld()

### Community 85 - "fo"
Cohesion: 0.24
Nodes (4): fo(), mo(), l(), po

### Community 87 - "ei"
Cohesion: 0.16
Nodes (6): ei, hl, ii, parseImages(), parseTextures(), sl

### Community 88 - "clone"
Cohesion: 0.13
Nodes (4): clone(), ts(), Wl, Xn()

### Community 89 - "MainActivity"
Cohesion: 0.26
Nodes (8): android.annotation.SuppressLint, MainActivity, android.os.Bundle, android.webkit.WebView, androidx.appcompat.app.AppCompatActivity, androidx.webkit.WebViewAssetLoader, Override, WebView

### Community 92 - ".fromJSON"
Cohesion: 0.16
Nodes (3): n(), parseShapes(), zl

### Community 94 - "q"
Cohesion: 0.23
Nodes (3): p(), q, zi()

### Community 95 - "ct"
Cohesion: 0.18
Nodes (3): ct(), Mt(), Yl

### Community 98 - "⌘ Shortcuts Hub"
Cohesion: 0.33
Nodes (5): 📱 Build Android Nativo (`com.shortcutshub.app`), 🌐 Executar Localmente (Web), ✨ Interface & Background Engine (Binaural Pro), 📦 Plataformas & Cobertura (`738` itens em `12` plataformas), ⌘ Shortcuts Hub

### Community 106 - "build_android_apk.sh"
Cohesion: 0.33
Nodes (5): ANDROID_HOME, BUILD_TOOLS, JAVA_HOME, PATH, build_android_apk.sh script

### Community 109 - "gradlew"
Cohesion: 0.83
Nodes (3): gradlew script, die(), warn()

## Knowledge Gaps
- **39 isolated node(s):** `build_android_apk.sh script`, `BUILD_TOOLS`, `JAVA_HOME`, `ANDROID_HOME`, `PATH` (+34 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 662 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `webgl-backgrounds.js`, `U`, `ar`, `tn`, `K`, `.z`, `sr`, `be`, `W`, `V`, `ks`, `it`, `le`, `.update`, `At`, `.copy`, `constructor`, `ke`, `.computeFrenetFrames`, `.dispatchEvent`, `.invert`, `.applyMatrix4`, `Ce`, `en`, `Jr`, `.addAttribute`, `.getRenderList`, `.x`, `gr`, `q`?**
  _High betweenness centrality (0.334) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `sr`, `gt`, `three.min.js`, `Lt`, `tn`, `vt`, `load`, `St`, `Xe`, `constructor`, `en`, `xc`, `.multiplyScalar`, `se`, `.constructor`, `.add`, `update`, `xs`, `ke`, `yo`, `.dispatchEvent`, `bt`, `.applyMatrix4`, `copy`, `updateMatrixWorld`, `ct`, `ia`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Why does `R()` connect `ke` to `_`, `ws`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `ws()` (e.g. with `L()` and `R()`) actually correct?**
  _`ws()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `build_android_apk.sh script`, `BUILD_TOOLS`, `JAVA_HOME` to the rest of the system?**
  _39 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06218487394957983 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.03614035087719298 - nodes in this community are weakly interconnected._