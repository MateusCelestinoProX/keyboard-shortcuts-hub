# Graph Report - keyboard-shortcuts  (2026-12-01)

## Corpus Check
- 8 files · ~653,905 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2266 nodes · 5244 edges · 106 communities (54 shown, 46 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 337 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `740f021c`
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
- ws
- it
- le
- .update
- three.min.js
- pt
- .addAttribute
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
- ya
- Ne
- constructor
- .setAttribute
- nl
- er
- xc
- .multiplyScalar
- Xe
- Wn
- se
- yc
- .constructor
- yt
- jc
- .add
- .toJSON
- en
- ei
- ml
- .copy
- nc
- .fromJSON
- yo
- .dispatchEvent
- .dot
- ls
- .setFromMatrixPosition
- bt
- .applyMatrix4
- ec
- jt
- la
- Ce
- Kn
- en
- mc
- .fromArray
- us
- zt
- zl
- wo
- bg-engine.js
- .getRenderList
- .x
- .rotateOnAxis
- xs
- Na
- bl
- updateMatrixWorld
- .updateMatrices
- es
- fo
- gr
- bind
- .updateMatrix
- parseObject
- fl
- qc
- .translateOnAxis
- q
- ct
- ia
- .parse
- .updateProjectionMatrix
- ta
- Tt
- rc
- Zc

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
- `ws()` --indirect_call--> `L()`  [INFERRED]
  js/vendor/three.min.js → js/ogl.js
- `tt()` --indirect_call--> `Y()`  [INFERRED]
  js/ogl.js → js/vendor/three.min.js
- `gt()` --indirect_call--> `tt()`  [INFERRED]
  js/vendor/three.min.js → js/ogl.js
- `et()` --indirect_call--> `S()`  [INFERRED]
  js/ogl.js → js/vendor/three.min.js

## Import Cycles
- None detected.

## Communities (106 total, 46 thin omitted)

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
Cohesion: 0.04
Nodes (47): _, ae(), at, bs(), bt(), ce(), ct(), dt (+39 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (18): ai(), ci(), di(), _e(), fi(), gi(), hi(), ii() (+10 more)

### Community 5 - "ar"
Cohesion: 0.08
Nodes (5): ar, kt(), mr, Ut(), yr

### Community 7 - "tn"
Cohesion: 0.14
Nodes (7): fr(), A(), E(), m(), p(), ns(), tn

### Community 8 - "K"
Cohesion: 0.21
Nodes (3): br, K, kr

### Community 9 - ".z"
Cohesion: 0.08
Nodes (5): Gs(), Hs(), Os(), Rt(), Xs()

### Community 10 - "sr"
Cohesion: 0.08
Nodes (13): cr, dr(), ke, ki(), pr(), sr(), C(), et() (+5 more)

### Community 11 - "be"
Cohesion: 0.27
Nodes (6): be(), gt, nn(), l(), h(), l()

### Community 12 - "W"
Cohesion: 0.06
Nodes (14): bi(), Fs(), _i(), on, pn, pt, rn, Si() (+6 more)

### Community 13 - "V"
Cohesion: 0.08
Nodes (4): De(), ji(), qi(), V

### Community 15 - "ws"
Cohesion: 0.05
Nodes (52): v(), j(), tr, R(), bi(), bs, dispose(), ds() (+44 more)

### Community 16 - "it"
Cohesion: 0.15
Nodes (3): Ds(), it, St

### Community 18 - ".update"
Cohesion: 0.16
Nodes (4): cs, is, rr, Ys()

### Community 19 - "three.min.js"
Cohesion: 0.04
Nodes (30): Vr(), $c(), Ga, Hi(), hr(), intersectObject(), intersectObjects(), ir() (+22 more)

### Community 20 - "pt"
Cohesion: 0.05
Nodes (3): eh, pt(), Dt()

### Community 23 - "tn"
Cohesion: 0.05
Nodes (8): bo, dt(), $e(), ms(), Qe(), ss(), tn, ut()

### Community 24 - "At"
Cohesion: 0.07
Nodes (3): pe, At, fe

### Community 25 - "copy"
Cohesion: 0.06
Nodes (6): clone(), copy(), A(), sc, ts(), Xn()

### Community 27 - "e"
Cohesion: 0.10
Nodes (17): cl, er(), hl, ii, load(), oc, ol, parse() (+9 more)

### Community 29 - "sn"
Cohesion: 0.05
Nodes (11): an, cn, dn, fn, hn, ln, on, pn (+3 more)

### Community 30 - "Lc"
Cohesion: 0.08
Nodes (4): bc, getInput(), getOutput(), Lc

### Community 32 - "ya"
Cohesion: 0.08
Nodes (17): Ah, ao(), eo(), fh, hh, ho(), ja(), lo() (+9 more)

### Community 33 - "Ne"
Cohesion: 0.09
Nodes (3): ri(), ai, Ne

### Community 34 - "constructor"
Cohesion: 0.21
Nodes (20): br(), constructor(), i(), t(), gi(), l(), o(), i() (+12 more)

### Community 35 - ".setAttribute"
Cohesion: 0.15
Nodes (6): ca, Da, v(), mn, i(), yn()

### Community 36 - "nl"
Cohesion: 0.10
Nodes (3): il(), Ll, nl

### Community 39 - ".multiplyScalar"
Cohesion: 0.12
Nodes (8): as(), S(), is(), os(), setDirection(), setFromCamera(), M(), b()

### Community 40 - "Xe"
Cohesion: 0.08
Nodes (10): _a, cs, Do, go, hs, Rs, w(), Vs (+2 more)

### Community 41 - "Wn"
Cohesion: 0.11
Nodes (22): _allocateTargets(), _applyPMREM(), _blur(), _cleanup(), compileCubemapShader(), compileEquirectangularShader(), _compileMaterial(), fromCubemap() (+14 more)

### Community 44 - ".constructor"
Cohesion: 0.14
Nodes (13): d(), u(), y(), v(), mi(), g(), y(), oi() (+5 more)

### Community 45 - "yt"
Cohesion: 0.09
Nodes (3): vi(), h(), yt

### Community 48 - ".toJSON"
Cohesion: 0.10
Nodes (4): ac, Al, r(), tc

### Community 49 - "en"
Cohesion: 0.12
Nodes (8): ci, en, pi(), p(), Si(), ti, update(), wh()

### Community 50 - "ei"
Cohesion: 0.13
Nodes (9): ei, s(), gn(), a(), o(), ni, rt, yi() (+1 more)

### Community 52 - ".copy"
Cohesion: 0.16
Nodes (4): he(), Lt, Ot, ur()

### Community 57 - ".dispatchEvent"
Cohesion: 0.17
Nodes (4): Re(), gs, v(), ys

### Community 58 - ".dot"
Cohesion: 0.17
Nodes (4): ht(), setFromCartesianCoords(), setFromVector3(), Rt()

### Community 60 - ".setFromMatrixPosition"
Cohesion: 0.15
Nodes (4): Se(), we(), qn, b()

### Community 61 - "bt"
Cohesion: 0.13
Nodes (4): Aa, bt, Ra, Tt

### Community 69 - "mc"
Cohesion: 0.24
Nodes (3): dc, mc(), pc

### Community 71 - "us"
Cohesion: 0.23
Nodes (3): kl, Ql, us()

### Community 72 - "zt"
Cohesion: 0.24
Nodes (4): Ie(), Ne(), or, zt

### Community 73 - "zl"
Cohesion: 0.22
Nodes (3): n(), parseShapes(), zl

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
Cohesion: 0.24
Nodes (3): _s(), n(), updateMatrixWorld()

### Community 85 - "fo"
Cohesion: 0.24
Nodes (4): fo(), mo(), l(), po

### Community 87 - "bind"
Cohesion: 0.25
Nodes (5): bind(), bindSkeletons(), getValue(), parseSkeletons(), setValue()

### Community 89 - "parseObject"
Cohesion: 0.25
Nodes (6): co(), fa, io(), ka(), parseObject(), xa

### Community 100 - "Tt"
Cohesion: 0.40
Nodes (3): Et, Tt(), Zh()

## Knowledge Gaps
- **30 isolated node(s):** `fe`, `Ei`, `J`, `H`, `ir` (+25 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 647 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **46 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `webgl-backgrounds.js`, `U`, `ar`, `tn`, `K`, `.z`, `sr`, `be`, `W`, `V`, `ks`, `ws`, `it`, `le`, `.update`, `three.min.js`, `.addAttribute`, `At`, `Ne`, `er`, `.add`, `.copy`, `.dispatchEvent`, `.setFromMatrixPosition`, `en`, `zt`, `.getRenderList`, `.x`, `.rotateOnAxis`, `xs`, `gr`, `.translateOnAxis`, `q`?**
  _High betweenness centrality (0.365) - this node is a cross-community bridge._
- **Why does `ws()` connect `ws` to `sr`, `three.min.js`, `pt`, `Lt`, `tn`, `copy`, `vt`, `St`, `Ne`, `constructor`, `.setAttribute`, `xc`, `.multiplyScalar`, `Xe`, `se`, `.constructor`, `en`, `ei`, `nc`, `yo`, `.dispatchEvent`, `.dot`, `bt`, `.applyMatrix4`, `Ce`, `xs`, `updateMatrixWorld`, `bind`, `ct`, `ia`, `Tt`, `.decompose`?**
  _High betweenness centrality (0.150) - this node is a cross-community bridge._
- **Why does `R()` connect `ws` to `sr`, `_`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `ws()` (e.g. with `L()` and `R()`) actually correct?**
  _`ws()` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `fe`, `Ei`, `J` to the rest of the system?**
  _30 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06464883925947693 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.035298035298035296 - nodes in this community are weakly interconnected._