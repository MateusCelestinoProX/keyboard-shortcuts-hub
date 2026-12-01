# Graph Report - keyboard-shortcuts  (2026-12-01)

## Corpus Check
- 6 files · ~75,213 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 654 nodes · 1304 edges · 28 communities (19 shown, 8 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 34 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- extract_data.py
- webgl-backgrounds.js
- app.js
- _
- U
- ar
- tn
- q
- .z
- V
- zt
- pt
- ji
- ks
- ke
- it
- le
- .update
- W
- .draw
- .addAttribute
- Fs
- ct
- zs
- vt
- oe
- ue

## God Nodes (most connected - your core abstractions)
1. `_` - 208 edges
2. `requestAnimationFrame()` - 42 edges
3. `U` - 35 edges
4. `getOptimizedDPR()` - 34 edges
5. `V` - 33 edges
6. `resize()` - 29 edges
7. `ks` - 25 edges
8. `tn` - 23 edges
9. `W` - 19 edges
10. `sr()` - 19 edges

## Surprising Connections (you probably didn't know these)
- `j()` --indirect_call--> `v()`  [INFERRED]
  js/ogl.js → js/ogl.js  _Bridges community 10 → community 15_
- `he()` --calls--> `_`  [EXTRACTED]
  js/ogl.js → js/ogl.js  _Bridges community 3 → community 10_
- `ke` --calls--> `_`  [EXTRACTED]
  js/ogl.js → js/ogl.js  _Bridges community 3 → community 15_
- `zs` --calls--> `le()`  [EXTRACTED]
  js/ogl.js → js/ogl.js  _Bridges community 17 → community 32_
- `Fs()` --inherits--> `W`  [EXTRACTED]
  js/ogl.js → js/ogl.js  _Bridges community 22 → community 19_

## Import Cycles
- None detected.

## Communities (28 total, 8 thin omitted)

### Community 0 - "extract_data.py"
Cohesion: 0.18
Nodes (13): main(), normalize_table(), NotionTableParser, parse_bangs(), parse_html_tables(), parse_notion(), parse_simple_platform(), parse_telegram() (+5 more)

### Community 1 - "webgl-backgrounds.js"
Cohesion: 0.06
Nodes (60): buildStrandsPalette(), easePower2InOut(), getOptimizedDPR(), hexToRgb(), hexToRgbArr(), initAcidSquares(), initAntigravity(), initAurora() (+52 more)

### Community 2 - "app.js"
Cohesion: 0.30
Nodes (13): cleanShortcutRaw(), closeFocus(), copyText(), escapeHtml(), formatSingleKey(), groupByCategory(), normalizeStr(), openFocus() (+5 more)

### Community 3 - "_"
Cohesion: 0.04
Nodes (43): _, ae(), at, bs(), ce(), dt, Ee(), Ei (+35 more)

### Community 4 - "U"
Cohesion: 0.05
Nodes (18): ai(), di(), _e(), gi(), hi(), ii(), li(), mi() (+10 more)

### Community 5 - "ar"
Cohesion: 0.07
Nodes (8): ar, dr(), kt(), mr, Ot, pr(), Ut(), yr

### Community 8 - "q"
Cohesion: 0.05
Nodes (12): As(), br, en, gr, K, kr, nr, q (+4 more)

### Community 9 - ".z"
Cohesion: 0.08
Nodes (4): Gs(), Hs(), qs(), Xs()

### Community 10 - "V"
Cohesion: 0.05
Nodes (16): cr, De(), he(), Lt, or, qi(), sr(), C() (+8 more)

### Community 11 - "zt"
Cohesion: 0.15
Nodes (9): be(), gt, Ie(), Ne(), nn(), l(), h(), l() (+1 more)

### Community 12 - "pt"
Cohesion: 0.10
Nodes (8): bi(), _i(), pt, Se(), Si(), Ti(), vi(), zi()

### Community 14 - "ks"
Cohesion: 0.10
Nodes (3): ge(), ks, me()

### Community 15 - "ke"
Cohesion: 0.08
Nodes (14): ci(), er, fr(), A(), E(), m(), v(), p() (+6 more)

### Community 16 - "it"
Cohesion: 0.17
Nodes (3): Ds(), it, St

### Community 18 - ".update"
Cohesion: 0.18
Nodes (4): cs, is, rr, Ys()

### Community 19 - "W"
Cohesion: 0.18
Nodes (4): on, rn, un, W

### Community 29 - "ct"
Cohesion: 0.29
Nodes (3): ct(), fi(), ve

### Community 32 - "zs"
Cohesion: 0.33
Nodes (3): bt(), Tt(), zs

### Community 33 - "vt"
Cohesion: 0.33
Nodes (3): Es(), Ms(), vt()

## Knowledge Gaps
- **30 isolated node(s):** `fe`, `pe`, `Ei`, `J`, `H` (+25 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 163 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_` connect `_` to `webgl-backgrounds.js`, `U`, `ar`, `tn`, `q`, `.z`, `V`, `zt`, `pt`, `ji`, `ks`, `ke`, `it`, `le`, `.update`, `W`, `.draw`, `.addAttribute`, `Fs`, `ct`, `zs`, `vt`, `oe`, `ue`?**
  _High betweenness centrality (0.736) - this node is a cross-community bridge._
- **Why does `V` connect `V` to `webgl-backgrounds.js`, `_`, `ar`, `zt`, `ji`, `.update`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Why does `ks` connect `ks` to `q`, `webgl-backgrounds.js`, `_`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **What connects `fe`, `pe`, `Ei` to the rest of the system?**
  _30 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `webgl-backgrounds.js` be split into smaller, more focused modules?**
  _Cohesion score 0.06464883925947693 - nodes in this community are weakly interconnected._
- **Should `_` be split into smaller, more focused modules?**
  _Cohesion score 0.03860391327340032 - nodes in this community are weakly interconnected._
- **Should `U` be split into smaller, more focused modules?**
  _Cohesion score 0.046511627906976744 - nodes in this community are weakly interconnected._