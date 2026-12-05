# Graph Report - gdss-gpu-nusacompute  (2026-12-04)

## Corpus Check
- 94 files · ~58,225 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 3, .example 1, .toml 1)

## Summary
- 798 nodes · 2498 edges · 32 communities (21 shown, 11 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 154 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- AHP & MCDM Engine
- LLM Analysis & Completeness
- Session & Run Repository
- Case Editing & Validation
- Streamlit AppTest QA Suite
- Project Policies & Golden Docs
- Plotly Charts & Heatmaps
- Business Insights Aggregation
- Main App & Pairwise Slider
- GDSS Architecture & Specs
- Method Results & Step Renderer
- LLM Dispatch & Fallback Tests
- OpenRouter Client & Errors
- Saaty Fractions & Schemas
- DuckDuckGo Web Search
- Gemini Hydrogen Client Tests
- OpenRouter Model Allowlist
- Setup & Dependency Scripts
- Reasoning Model Headroom Tests
- PT NusaCompute GDSS Overview
- Voting Methods & Slider Specs
- Criteria Radar Comparison
- User Flow & Tab Layout
- LLM Test Env Isolation
- AHP Consistency Concepts
- GPU Case Criteria & Options
- Chat Web Search Integration
- Rankings Schema & QA Docs
- Session JSON Schema

## God Nodes (most connected - your core abstractions)
1. `Session` - 81 edges
2. `run_all()` - 49 edges
3. `RunResult` - 47 edges
4. `esc()` - 31 edges
5. `render_html()` - 31 edges
6. `ModelResult` - 31 edges
7. `goto()` - 29 edges
8. `render()` - 27 edges
9. `Step` - 27 edges
10. `callout()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `sync_session()` --uses--> `Session`  [INFERRED]
  app/case_edit.py → engine/schemas.py
- `add_alternative()` --uses--> `Session`  [INFERRED]
  app/case_edit.py → engine/schemas.py
- `remove_alternative()` --uses--> `Session`  [INFERRED]
  app/case_edit.py → engine/schemas.py
- `add_criterion()` --uses--> `Session`  [INFERRED]
  app/case_edit.py → engine/schemas.py
- `remove_criterion()` --uses--> `Session`  [INFERRED]
  app/case_edit.py → engine/schemas.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Individual Per-DM MCDM Models** — docs_models_ahp_model, docs_models_saw_model, docs_models_topsis_model, docs_models_copeland_criteria_model [EXTRACTED 1.00]
- **Group Aggregation Methods** — docs_models_borda_model, docs_models_copeland_group_model, docs_models_ahp_kelompok_aip [EXTRACTED 1.00]
- **LLM Grounding & Completeness Guardrail** — agents_llm_no_calculation_rule, prompts_analysis_system_hard_rules, prompts_chat_system_web_grounding_rules, changelog_uniform_ai_report [INFERRED 0.85]
- **GDSS Level 2 Subsystems (DGMS, MBMS, DBMS, LLM)** — docs_03_arsitektur_dgms_streamlit_ui, docs_03_arsitektur_mbms_calculation_engine, docs_03_arsitektur_dbms_json_storage, docs_03_arsitektur_llm_service [EXTRACTED 1.00]
- **NusaCompute GPU Case Study Inputs** — docs_02_studi_kasus_gpu_gpu_alternatives, docs_02_studi_kasus_gpu_evaluation_criteria, docs_02_studi_kasus_gpu_decision_makers, docs_02_studi_kasus_gpu_dm_weights_ahp [EXTRACTED 1.00]
- **Free-Tier LLM Quota & Accuracy Guardrails** — docs_07_integrasi_llm_engine_fallback_policy, docs_07_integrasi_llm_completeness_guarantee, docs_07_integrasi_llm_number_validation, docs_07_integrasi_llm_web_search_ddgs [INFERRED 0.85]

## Communities (32 total, 11 thin omitted)

### Community 0 - "AHP & MCDM Engine"
Cohesion: 0.07
Nodes (46): calculate_ahp_weights(), solve_ahp_group_aip(), nearest_saaty(), solve_ahp_individual(), to_latex_matrix(), solve_borda_unweighted(), solve_borda_weighted(), solve_copeland_criteria() (+38 more)

### Community 1 - "LLM Analysis & Completeness"
Cohesion: 0.06
Nodes (60): extract_all_numbers_from_json(), generate_markdown_from_sections(), _load_system_prompt(), robust_extract_sections(), run_analysis(), validate_numbers_in_text(), alt_label(), alt_names() (+52 more)

### Community 2 - "Session & Run Repository"
Cohesion: 0.05
Nodes (55): session_fingerprint(), sidebar(), export_rankings_csv(), init_storage(), list_chats(), list_runs(), list_sessions(), load_analysis() (+47 more)

### Community 3 - "Case Editing & Validation"
Cohesion: 0.06
Nodes (51): add_alternative(), add_criterion(), add_dm(), apply_value_table(), as_float(), blank_session(), blocking_problems(), build_pairwise() (+43 more)

### Community 4 - "Streamlit AppTest QA Suite"
Cohesion: 0.10
Nodes (41): analyzed(), fresh(), goto(), isolated_storage(), md_text(), test_add_and_remove_criterion_updates_team_assessment(), test_add_and_remove_dm_keeps_everything_consistent(), test_add_product_requires_values_before_analysis() (+33 more)

### Community 5 - "Project Policies & Golden Docs"
Cohesion: 0.06
Nodes (38): Developer AI Rules, English Interface & Internal JSON Keys Policy, Step Trace (steps), DDGS Web Search Migration, Decision Room v0.5.0 Redesign, Editable Case Data (v0.3.0), Uniform AI Report Completeness, Golden Results Answer Key (golden_results.json) (+30 more)

### Community 6 - "Plotly Charts & Heatmaps"
Cohesion: 0.13
Nodes (27): _alt_label(), _annotate_cells(), chart_agreement_heatmap(), chart_average_rank(), chart_bump(), chart_copeland_matrix(), chart_dm_weights(), chart_group_rank_heatmap() (+19 more)

### Community 7 - "Business Insights Aggregation"
Cohesion: 0.09
Nodes (21): close_calls(), consensus(), dm_picks(), rank_table(), group_label(), all_keys(), _chat(), render() (+13 more)

### Community 8 - "Main App & Pairwise Slider"
Cohesion: 0.10
Nodes (23): chart_criteria_weights(), render_pairwise_slider(), _tick(), _to_slider_val(), flash(), masthead(), _ahp(), _consistency_panel() (+15 more)

### Community 9 - "GDSS Architecture & Specs"
Cohesion: 0.09
Nodes (23): Calculation Engine Requirements (F-C1 to F-C6, N-2), LLM & Non-Functional Security Requirements (F-F1 to F-F6, N-4, N-5), Facilitator Session Setup (F-A1 to F-A6), 5 Executive Decision Makers (DM1 to DM5), Inter-DM AHP Weighting, NusaCompute Golden Reference Results, DBMS (JSON/CSV Storage & Repository), DGMS (Streamlit UI / app/) (+15 more)

### Community 10 - "Method Results & Step Renderer"
Cohesion: 0.34
Nodes (12): render_step(), top_alts(), _borda_view(), _fmt_score(), _group_view(), _individual_view(), render(), _result_table() (+4 more)

### Community 11 - "LLM Dispatch & Fallback Tests"
Cohesion: 0.16
Nodes (12): call_llm(), get_gemini_models(), test_all_engines_failing_returns_one_line_per_engine(), test_call_llm_dispatch_gemini(), test_call_llm_dispatch_openrouter_uses_the_chosen_model_first(), test_chosen_openrouter_model_fails_then_next_models_then_gemini(), test_engines_without_a_key_are_skipped(), test_fallback_can_be_turned_off() (+4 more)

### Community 12 - "OpenRouter Client & Errors"
Cohesion: 0.17
Nodes (9): call_openrouter(), _error_message(), explain_http_error(), FreeModel, openrouter_label(), _strip_think(), test_explain_http_error_messages(), test_openrouter_429_and_403_are_not_retried() (+1 more)

### Community 13 - "Saaty Fractions & Schemas"
Cohesion: 0.25
Nodes (8): format_fraction(), format_saaty_display(), fraction_to_float(), parse_fraction(), test_format_fraction(), test_format_saaty_display(), test_fraction_to_float(), test_parse_fraction_strings()

### Community 14 - "DuckDuckGo Web Search"
Cohesion: 0.19
Nodes (4): search_web(), _FakeDDGS, test_search_failure_returns_an_empty_list(), test_search_uses_ddgs_and_maps_the_fields()

### Community 15 - "Gemini Hydrogen Client Tests"
Cohesion: 0.21
Nodes (11): call_gemini(), _gemini_ok(), _http_error(), _resp(), test_5xx_retries_once_then_reports_friendly_error(), test_gemini_429_is_not_retried_and_explains_daily_quota(), test_gemini_empty_text_is_failure_not_blank_answer(), test_gemini_joins_text_parts_and_skips_thoughts() (+3 more)

### Community 16 - "OpenRouter Model Allowlist"
Cohesion: 0.20
Nodes (9): build_chain(), get_openrouter_models(), is_allowed_openrouter_model(), _selected_provider(), test_build_chain_orders(), test_gemma_and_inkling_are_removed_everywhere(), test_openrouter_default_list_is_the_four_large_free_models(), test_openrouter_disallows_small_or_paid_models() (+1 more)

### Community 18 - "Reasoning Model Headroom Tests"
Cohesion: 0.29
Nodes (4): test_openrouter_auto_tries_allowed_models_in_order(), fake(), test_openrouter_json_mode_only_for_models_that_support_it(), test_reasoning_model_gets_extra_token_headroom_others_do_not()

### Community 19 - "PT NusaCompute GDSS Overview"
Cohesion: 0.33
Nodes (4): Group Decision Support System (GDSS), PT NusaCompute, What-If Sensitivity Analysis (F-C6), 10-Stage Prototyping Work Plan

### Community 20 - "Voting Methods & Slider Specs"
Cohesion: 0.40
Nodes (4): Borda and Copeland Conflict Resolution, Decision Maker Input Requirements (F-B1 to F-B6), Pairwise Comparison Slider & Live CR Panel, Lecturer Slide Verification Tests (L-1 to L-4)

### Community 23 - "User Flow & Tab Layout"
Cohesion: 0.67
Nodes (3): End-to-End GDSS User Flow, Session Lifecycle Status, Seven-Tab Main Layout & Sidebar

## Knowledge Gaps
- **34 isolated node(s):** `DDGS Web Search Migration`, `Offline Classroom Presentation Mode`, `Streamlit Community Cloud Deployment`, `Docker Container Deployment`, `PT NusaCompute GPU Selection Case` (+29 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 241 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Session` connect `Session & Run Repository` to `AHP & MCDM Engine`, `LLM Analysis & Completeness`, `Case Editing & Validation`, `Streamlit AppTest QA Suite`, `Plotly Charts & Heatmaps`, `Business Insights Aggregation`, `Main App & Pairwise Slider`, `Method Results & Step Renderer`, `Saaty Fractions & Schemas`, `Criteria Radar Comparison`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 54 inferred relationships involving `Session` (e.g. with `add_alternative()` and `add_criterion()`) actually correct?**
  _`Session` has 54 INFERRED edges - model-reasoned connections that need verification._
- **What connects `DDGS Web Search Migration`, `Offline Classroom Presentation Mode`, `Streamlit Community Cloud Deployment` to the rest of the system?**
  _34 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AHP & MCDM Engine` be split into smaller, more focused modules?**
  _Cohesion score 0.06644144144144144 - nodes in this community are weakly interconnected._
- **Why does `run_all()` connect `AHP & MCDM Engine` to `LLM Analysis & Completeness`, `Session & Run Repository`, `Case Editing & Validation`, `Streamlit AppTest QA Suite`, `Plotly Charts & Heatmaps`, `Business Insights Aggregation`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `run_all()` (e.g. with `ModelResult` and `Session`) actually correct?**
  _`run_all()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `LLM Analysis & Completeness` be split into smaller, more focused modules?**
  _Cohesion score 0.05513612445664608 - nodes in this community are weakly interconnected._