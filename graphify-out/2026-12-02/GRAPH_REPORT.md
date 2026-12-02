# Graph Report - keyboard-shortcuts  (2026-12-01)

## Corpus Check
- 14 files · ~655,582 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2292 nodes · 5274 edges · 116 communities (53 shown, 53 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 337 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `05e7f3f5`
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
- .lookAt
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
- copy
- vt
- e
- St
- sn
- Lc
- re
- Xe
- Ne
- r
- en
- nl
- mr
- xc
- .multiplyScalar
- parseObject
- Wn
- se
- yc
- constructor
- yt
- jc
- n
- .toJSON
- pi
- ei
- ml
- .copy
- nc
- el
- yo
- .dispatchEvent
- .dot
- ls
- .updateWorldMatrix
- bt
- .applyMatrix4
- ec
- jt
- la
- Ce
- Kn
- en
- dc
- .fromArray
- us
- ya
- zl
- wo
- bg-engine.js
- .getRenderList
- .x
- .translateOnAxis
- xs
- Na
- bl
- updateMatrixWorld
- .updateMatrices
- es
- s
- gr
- .apply
- Wl
- MainActivity
- fl
- qc
- .fromJSON
- q
- ct
- ia
- .parse
- .updateProjectionMatrix
- ge
- Ll
- Rl
- rc
- Zc
- build_android_apk.sh
- pl
- gradlew
- ms
- qo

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
- `tt()` --indirect_call--> `Y()`  [INFERRED]
  js/ogl.js → js/vendor/three.min.js
- `gt()` --indirect_call--> `tt()`  [INFERRED]
  js/vendor/three.min.js → js/ogl.js

## Import Cycles
- None detected.

## Communities (116 total, 53 thin omitted)

### Community 0 - "extract_data.py"
Cohesion: 0.18
Nodes (13): main(), normalize_table(), NotionTableParser, parse_bangs(), parse_html_tables(), parse_notion(), parse_simple_platform(), parse_telegram() (+5 more)

### Community 1 - "webgl-backgrounds.js"
Cohesion: 0.06
Nodes (60): buildStrandsPalette(), easePower2InOut(), getOptimizedDPR(), hexToRgb(), hexToRgbArr(), initAcidSquares(), initAntigravity(), initAurora() (+52 more)

### Community 2 - "app.js"
Cohesion: 0.34
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 3 - "_"
Cohesion: 0.03
Nodes (49): _, ae(), at, bs(), bt(), ct(), dt, Ei (+41 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (16): ai(), ci(), di(), fi(), gi(), hi(), ii(), li() (+8 more)

### Community 5 - "ar"
Cohesion: 0.13
Nodes (4): ar, dr(), pr(), _r

### Community 7 - "tn"
Cohesion: 0.11
Nodes (9): fr(), A(), E(), m(), v(), ns(), tn, tr (+1 more)

### Community 8 - "K"
Cohesion: 0.22
Nodes (3): br, K, kr

### Community 9 - ".z"
Cohesion: 0.09
Nodes (3): Gs(), Hs(), Xs()

### Community 10 - "sr"
Cohesion: 0.07
Nodes (13): cr, er, ke, ki(), nn(), sr(), C(), et() (+5 more)

### Community 11 - ".lookAt"
Cohesion: 0.10
Nodes (12): be(), _e(), gt, Ie(), Ne(), rn, l(), we() (+4 more)

### Community 12 - "W"
Cohesion: 0.06
Nodes (14): bi(), Fs(), _i(), on, pn, pt, Si(), Ti() (+6 more)

### Community 13 - "V"
Cohesion: 0.08
Nodes (4): De(), ji(), qi(), V

### Community 15 - "gt"
Cohesion: 0.14
Nodes (23): j(), ds(), G(), k(), V(), z(), F(), z() (+15 more)

### Community 16 - "it"
Cohesion: 0.12
Nodes (4): Ds(), it, or, St

### Community 18 - ".update"
Cohesion: 0.15
Nodes (4): cs, is, rr, Ys()

### Community 19 - "three.min.js"
Cohesion: 0.03
Nodes (36): Vr(), bi(), bs, $c(), fi(), Ga, Hi(), hr() (+28 more)

### Community 21 - "ws"
Cohesion: 0.15
Nodes (14): C(), f(), m(), mt(), J(), _t, ws(), At() (+6 more)

### Community 23 - "tn"
Cohesion: 0.05
Nodes (11): _a, bo, dt(), $e(), fo(), is(), Qe(), ss() (+3 more)

### Community 24 - "At"
Cohesion: 0.06
Nodes (4): me(), pe, At, fe

### Community 25 - "copy"
Cohesion: 0.08
Nodes (5): Aa, ai, clone(), copy(), sc

### Community 27 - "e"
Cohesion: 0.10
Nodes (17): br(), cl, i(), hl, il(), load(), oc, ol (+9 more)

### Community 29 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 30 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 32 - "Xe"
Cohesion: 0.09
Nodes (18): ao(), cs, Do, eo(), go, ho(), hs, io() (+10 more)

### Community 34 - "r"
Cohesion: 0.22
Nodes (19): t(), gi(), l(), o(), i(), a(), ka(), c() (+11 more)

### Community 35 - "en"
Cohesion: 0.10
Nodes (5): ca, co(), en, mn, p()

### Community 37 - "mr"
Cohesion: 0.15
Nodes (4): kt(), mr, Ut(), yr

### Community 40 - "parseObject"
Cohesion: 0.10
Nodes (7): fa, $l, parseObject(), Rs, ta, tc, Vs

### Community 41 - "Wn"
Cohesion: 0.11
Nodes (23): _allocateTargets(), _applyPMREM(), _blur(), _cleanup(), compileCubemapShader(), compileEquirectangularShader(), _compileMaterial(), fromCubemap() (+15 more)

### Community 44 - "constructor"
Cohesion: 0.14
Nodes (15): constructor(), d(), u(), Da, v(), y(), v(), mi() (+7 more)

### Community 45 - "yt"
Cohesion: 0.09
Nodes (3): vi(), h(), yt

### Community 47 - "n"
Cohesion: 0.15
Nodes (7): ze, er(), je, jn(), oi(), r(), n()

### Community 48 - ".toJSON"
Cohesion: 0.15
Nodes (3): ac, r(), ts()

### Community 49 - "pi"
Cohesion: 0.17
Nodes (8): ci, i(), pi(), p(), Si(), ti, Xn(), yn()

### Community 50 - "ei"
Cohesion: 0.11
Nodes (11): dispose(), ei, s(), Et, ni, G(), U(), rt (+3 more)

### Community 52 - ".copy"
Cohesion: 0.15
Nodes (5): he(), Lt, Ot, ur(), ye()

### Community 57 - ".dispatchEvent"
Cohesion: 0.16
Nodes (4): Re(), gs, v(), ys

### Community 58 - ".dot"
Cohesion: 0.14
Nodes (4): S(), ht(), M(), b()

### Community 61 - "bt"
Cohesion: 0.14
Nodes (5): bt, ii, parseTextures(), Ra, Tt

### Community 71 - "us"
Cohesion: 0.23
Nodes (3): kl, Ql, us()

### Community 72 - "ya"
Cohesion: 0.15
Nodes (7): Ah, fh, hh, lo(), Mh, uo(), ya

### Community 74 - "wo"
Cohesion: 0.18
Nodes (3): jo, wo, xo

### Community 75 - "bg-engine.js"
Cohesion: 0.40
Nodes (8): bootEngine(), changeBackground(), getNextBgUrl(), loadVideoSource(), playNextVideoTrack(), renderWidgetList(), selectBackground(), startBgInterval()

### Community 79 - "xs"
Cohesion: 0.19
Nodes (3): qs(), b(), xs

### Community 80 - "Na"
Cohesion: 0.20
Nodes (5): Ba, Ko, Na, _o, to()

### Community 82 - "updateMatrixWorld"
Cohesion: 0.22
Nodes (3): _s(), n(), updateMatrixWorld()

### Community 85 - "s"
Cohesion: 0.24
Nodes (9): s(), A(), G(), H(), O(), U(), mo(), l() (+1 more)

### Community 87 - ".apply"
Cohesion: 0.13
Nodes (7): bind(), bindSkeletons(), getValue(), parseSkeletons(), pc, setValue(), uh()

### Community 89 - "MainActivity"
Cohesion: 0.26
Nodes (8): android.annotation.SuppressLint, MainActivity, android.os.Bundle, android.webkit.WebView, androidx.appcompat.app.AppCompatActivity, androidx.webkit.WebViewAssetLoader, Override, WebView

### Community 94 - "q"
Cohesion: 0.23
Nodes (3): p(), q, zi()

### Community 106 - "build_android_apk.sh"
Cohesion: 0.33
Nodes (5): ANDROID_HOME, BUILD_TOOLS, JAVA_HOME, PATH, build_android_apk.sh script

### Community 109 - "gradlew"
Cohesion: 0.83
Nodes (3): gradlew script, die(), warn()

## Knowledge Gaps
- **35 isolated node(s):** `build_android_apk.sh script`, `BUILD_TOOLS`, `JAVA_HOME`, `ANDROID_HOME`, `PATH` (+30 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 656 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **53 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `webgl-backgrounds.js`, `U`, `ar`, `tn`, `K`, `.z`, `sr`, `.lookAt`, `W`, `V`, `ks`, `it`, `le`, `.update`, `three.min.js`, `At`, `mr`, `se`, `n`, `.copy`, `.dispatchEvent`, `.updateWorldMatrix`, `.applyMatrix4`, `en`, `.getRenderList`, `.x`, `.translateOnAxis`, `xs`, `gr`, `q`?**
  _High betweenness centrality (0.349) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `tn`, `sr`, `gt`, `three.min.js`, `Lt`, `tn`, `copy`, `vt`, `St`, `r`, `en`, `.multiplyScalar`, `se`, `constructor`, `n`, `ei`, `yo`, `.dispatchEvent`, `bt`, `.applyMatrix4`, `Ce`, `xs`, `updateMatrixWorld`, `s`, `.apply`, `ct`, `ia`?**
  _High betweenness centrality (0.152) - this node is a cross-community bridge._
- **Why does `R()` connect `tn` to `sr`, `_`, `ws`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `ws()` (e.g. with `L()` and `R()`) actually correct?**
  _`ws()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `build_android_apk.sh script`, `BUILD_TOOLS`, `JAVA_HOME` to the rest of the system?**
  _35 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06464883925947693 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.03327596098680436 - nodes in this community are weakly interconnected._