# pathnest plan

## Chosen stack

Python

## Package idea

`pathnest`: a tiny utility package for reading, setting, updating, and deleting nested values in `dict` / `list` structures using dot paths.

## Why this idea

- Small enough for a single high-quality release
- Broadly useful in scripts, APIs, ETL jobs, and tests
- Easy to understand and publish as a dependency-free utility
- Clear MVP boundaries

## MVP

Public API:

- `get_path()`
- `has_path()`
- `set_path()`
- `delete_path()`
- `update_path()`
- `PathNotFoundError`

MVP scope:

- Dot path strings and token lists
- Dict + list traversal
- Optional default values
- Optional branch creation
- Optional immutable updates
- Tests and CI

Out of scope for v0.1.0:

- Escaped dot syntax
- Wildcards
- Bulk path operations
- Negative indexes
- PyPI publish automation

## DX / API shape

- Functional API, no classes required
- Safe defaults with explicit exceptions
- `create=` and `immutable=` flags instead of multiple helper variants
- English README with examples first

## Package architecture

- `src/pathnest/core.py` — public function implementations
- `src/pathnest/exceptions.py` — package exceptions
- `src/pathnest/__init__.py` — clean exports
- `tests/test_core.py` — behavior coverage
- `.github/workflows/ci.yml` — test matrix

## README structure

- What it is
- Why it exists
- Features
- Installation
- Quick start
- Path syntax
- API reference
- Examples
- Limitations
- Development
- Release checklist

## Release checklist

- [x] Choose stack and package concept
- [x] Define MVP
- [x] Define DX and API
- [x] Implement code
- [x] Add tests
- [x] Write README
- [x] Add CI workflow
- [x] Verify repository structure
- [ ] Publish package registry release
