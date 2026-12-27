# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

### Improved
- Enhanced `add_page_offset_to_toc_json` in `backend/app/services/indexing.py` to handle float page values by rounding instead of truncating
- Added `test_float_page_value` to `backend/tests/test_toc_page_offset.py` covering float page value handling with rounding
Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- `generate_node_summary_safe` handles `None` or non-string `llm_response` gracefully, returning fallback instead of crashing with `TypeError`

### Added
- Edge case protection for LLM response validation in indexing pipeline

## 1.9.1 — work-in-progress checkpoint

### Added
- httpx-based real LLM call in `backend/app/services/chat.py` when `LLM_API_KEY` is configured
- Falls back to mock response on failure (connection error, non-200 response)
- Usage tracking preserved: `complete=1` on success, `complete=-1` on fallback
- Mock mode (no `LLM_API_KEY`) continues to work unchanged
- Targeted tests added: `backend/tests/test_chat.py` (8 tests)

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- `add_page_offset_to_toc_json` function for TOC page offset handling with None value support
- Recursive processing of nested TOC children
- Comprehensive test suite (11 tests) for TOC page offset functionality
## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- Pydantic validation models for LLM JSON outputs (NodeSummaryOutput, NodeStructureOutput, DocumentAnalysisOutput, ChatResponseOutput)
- Validation utilities: `validate_llm_json_output()` and `safe_parse_llm_json()` with fallback support
- Integration with indexing pipeline for summary generation (`generate_node_summary`, `generate_node_summary_safe`, `update_node_summary`)
- Integration with chat service for per-call usage measurement
- Test endpoint `/api/v1/index/validate-summary` for validation testing
- Comprehensive test suite (18 tests) for validation models and utilities

### Fixed
- `get_leaf_nodes` KeyError bug (safe `.get()` access pattern)
## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- FastAPI backend with REST API for documents, indexing, and chat
- React + TypeScript + Vite frontend with dashboard UI
- Hierarchical document indexing with tree structure
- Incremental index updates using node-level content hashing
- Document version history tracking
- Text-based index search with match type highlighting
- Chat interface with per-call LLM usage tracking
- Keycloak OIDC authentication integration (SAML broker ready)
- SQLite persistent storage with SQLAlchemy
- Docker Compose deployment with backend, frontend, Keycloak
- CI/CD pipeline with backend tests, frontend typecheck/build/test, Docker builds

### Fixed
- `get_leaf_nodes` KeyError bug (safe `.get()` access pattern)

### Security
- Non-root Docker users
- HttpOnly cookie-ready auth structure
- Environment-based secrets (no hardcoded credentials)

All notable changes to this project will be documented in this file.
