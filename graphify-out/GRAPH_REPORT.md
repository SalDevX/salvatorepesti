# Graph Report - salvatorepesti.com  (2026-12-06)

## Corpus Check
- 21 files · ~38,034 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 176 nodes · 246 edges · 18 communities (17 shown, 1 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `66d24fc8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- validator.py
- smoke_test.py
- FailBlock
- commit
- Last updated: 2026-12-06 (66d24fc)
- Last updated: 2026-12-06 (66d24fc)
- salvatorepesti.com — Claude Memory
- Load on demand — when verifying a spec.
- Session Start
- MEMORY_CHANGELOG.md
- main.js
- asset_versions.py

## God Nodes (most connected - your core abstractions)
1. `Last updated: 2026-12-06 (66d24fc)` - 11 edges
2. `_run_validator()` - 10 edges
3. `_make_diff()` - 9 edges
4. `FailBlock` - 9 edges
5. `MetaController` - 9 edges
6. `_load_project_rules()` - 9 edges
7. `Load on demand — when verifying a spec.` - 6 edges
8. `RetryPlan` - 5 edges
9. `files_in_diff()` - 5 edges
10. `files_touched_in_diff()` - 5 edges

## Surprising Connections (you probably didn't know these)
- `test_meta_controller_import()` --uses--> `FailBlock`  [INFERRED]
  tests/smoke_test.py → tools/meta_controller.py
- `test_meta_controller_import()` --uses--> `MetaController`  [INFERRED]
  tests/smoke_test.py → tools/meta_controller.py
- `test_meta_controller_import()` --uses--> `RetryPlan`  [INFERRED]
  tests/smoke_test.py → tools/meta_controller.py
- `test_failblock_from_text_parses_category()` --uses--> `FailBlock`  [INFERRED]
  tests/smoke_test.py → tools/meta_controller.py
- `test_failblock_infers_category_from_signal()` --uses--> `FailBlock`  [INFERRED]
  tests/smoke_test.py → tools/meta_controller.py

## Import Cycles
- None detected.

## Communities (18 total, 1 thin omitted)

### Community 0 - "validator.py"
Cohesion: 0.10
Nodes (28): added_lines(), added_lines_for_file(), files_in_diff(), files_touched_in_diff(), _load_project_rules(), main(), Asset filenames referenced in diffs must exist on disk in assets/., Desktop UI changes must be paired with a matching mobile change in the same… (+20 more)

### Community 1 - "smoke_test.py"
Cohesion: 0.08
Nodes (11): _make_diff(), _run_validator(), test_rule1_fails_on_inline_style(), test_rule1_only_fires_on_index_html(), test_rule1_passes_on_class_attribute(), test_rule2_fails_when_email_decode_removed(), test_rule2_passes_when_email_decode_untouched(), test_rule3_fails_on_unsafe_eval() (+3 more)

### Community 2 - "FailBlock"
Cohesion: 0.16
Nodes (15): log_info(), log_warn(), main(), run_agent(), run_validator(), test_failblock_from_text_parses_category(), test_failblock_infers_category_from_signal(), test_meta_controller_import() (+7 more)

### Community 3 - "commit"
Cohesion: 0.29
Nodes (17): check_dirty(), commit(), git(), graphify_update(), main(), parse_args(), print_section(), push_and_deploy() (+9 more)

### Community 4 - "Last updated: 2026-12-06 (66d24fc)"
Cohesion: 0.14
Nodes (13): Agent System — @memory-keeper, Community 0 — Meta-Controller (tools/meta_controller.py), Community 1 — Portfolio Presentation (index.html + js/main.js), Community 2 — Validator Core (tools/validator.py), Community 3 — Validator Rules: Project-Specific (tools/validator_rules.py), Community 4 — CDN / Performance (index.html), Community 5 — Cloudflare / Edge (index.html + _headers + wrangler.toml), Community 6 — Security (index.html + _headers) (+5 more)

### Community 5 - "Last updated: 2026-12-06 (66d24fc)"
Cohesion: 0.22
Nodes (8): Critical Path, Global invariants — apply to every task, every agent, God Nodes — never touch without full cross-agent audit, Last updated: 2026-12-06 (66d24fc), Memory load policy, Routing — which file to read, salvatorepesti.com — AGENTS.md, Specialized agent team for 100 nodes.

### Community 6 - "salvatorepesti.com — Claude Memory"
Cohesion: 0.22
Nodes (8): Architecture, Cascade / Fallback Systems, Data Flow, Deploy / Build Pipeline, Key Components, Known Issues / Fragile, Recent Fixes, salvatorepesti.com — Claude Memory

### Community 7 - "Load on demand — when verifying a spec."
Cohesion: 0.22
Nodes (8): Cloudflare Pages _headers Format, CSP Script Allowlist (as of 2026-05-24), Deploy Mode, God Node Audit Protocol, Load on demand — when verifying a spec., Memory Module Load Policy, salvatorepesti.com — MEMORY_REFERENCE.md, Schemas, deploy modes, lookup tables.

### Community 8 - "Session Start"
Cohesion: 0.33
Nodes (5): After Every Code Change, Before Applying Any Diff, Before Every Task, graphify, Session Start

### Community 9 - "MEMORY_CHANGELOG.md"
Cohesion: 0.40
Nodes (4): 2026-05-24, Append-only fix history. Never edit existing entries., Load on demand — recent fix context only., salvatorepesti.com — MEMORY_CHANGELOG.md

### Community 11 - "asset_versions.py"
Cohesion: 0.50
Nodes (4): file_hash(), main(), Path, stamp()

## Knowledge Gaps
- **38 isolated node(s):** `salvatorepesti.com — AGENTS.md`, `Specialized agent team for 100 nodes.`, `Routing — which file to read`, `Memory load policy`, `Global invariants — apply to every task, every agent` (+33 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MetaController` connect `FailBlock` to `smoke_test.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Why does `FailBlock` connect `FailBlock` to `smoke_test.py`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **What connects `salvatorepesti.com — AGENTS.md`, `Specialized agent team for 100 nodes.`, `Routing — which file to read` to the rest of the system?**
  _38 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `validator.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10114942528735632 - nodes in this community are weakly interconnected._
- **Should `smoke_test.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07957957957957958 - nodes in this community are weakly interconnected._
- **Should `Last updated: 2026-12-06 (66d24fc)` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._