# pathnest

Tiny utilities for reading and updating nested `dict` / `list` data via dot paths.

`pathnest` is a deliberately small Python package for a common job: safely reading, updating, and deleting deeply nested JSON-like data structures without writing repetitive traversal code.

## Why this exists

When application code repeatedly does things like:

- `payload["user"]["profile"]["name"]`
- manual `if key in ...` chains
- custom nested mutation helpers in every project

…the same plumbing keeps getting rewritten.

`pathnest` provides a tiny, dependency-free MVP with a predictable API.

## Features

- Read nested values with `get_path()`
- Check existence with `has_path()`
- Update nested values with `set_path()`
- Delete nested values with `delete_path()`
- Transform values in place with `update_path()`
- Optional immutable mode via deep copy
- Optional branch creation for missing dictionaries/lists

## Installation

```bash
pip install pathnest
```

## Quick start

```python
from pathnest import get_path, set_path, update_path, delete_path

payload = {
    "user": {
        "profile": {"name": "Ada"},
        "tags": ["admin"]
    }
}

name = get_path(payload, "user.profile.name")
# "Ada"

set_path(payload, "user.profile.name", "Grace")

update_path(payload, "user.tags.0", lambda value: value.upper())

delete_path(payload, "user.profile.name")
```

## Path syntax

### String paths

String paths use dot notation:

```python
get_path(data, "user.profile.name")
get_path(data, "items.0.title")
```

Numeric segments are interpreted as list indexes.

### Token sequences

If you prefer explicit tokens:

```python
get_path(data, ["items", 0, "title"])
```

## API

### `get_path(data, path, default=_MISSING)`

Returns the value at `path`.

- Raises `PathNotFoundError` when the path is missing and no `default` is provided
- Returns `default` when supplied

### `has_path(data, path)`

Returns `True` if the path exists, otherwise `False`.

### `set_path(data, path, value, *, create=False, immutable=False)`

Sets a nested value.

- `create=True` creates missing branches
- `immutable=True` returns a deep-copied updated structure instead of mutating the input
- For lists, appending is supported when `create=True` and the final index equals the current list length

### `delete_path(data, path, *, immutable=False)`

Deletes a nested key or list item.

### `update_path(data, path, updater, *, create=False, immutable=False, default=None)`

Reads the current value, passes it to `updater`, and writes back the result.

Useful for counters and incremental transforms.

## Examples

### Create nested branches

```python
data = {}
set_path(data, "meta.flags.enabled", True, create=True)
# {"meta": {"flags": {"enabled": True}}}
```

### Immutable update

```python
data = {"user": {"name": "Ada"}}
updated = set_path(data, "user.name", "Grace", immutable=True)

assert data == {"user": {"name": "Ada"}}
assert updated == {"user": {"name": "Grace"}}
```

### Counter update

```python
data = {}
update_path(data, "stats.count", lambda value: value + 1, create=True, default=0)
# {"stats": {"count": 1}}
```

## Limitations

Current MVP intentionally stays small:

- Dot characters inside dictionary keys are not escaped
- Negative list indexes are not supported
- Intermediate list auto-expansion is not supported except for append-at-end
- Immutable mode uses `deepcopy`, which is simple but not optimized for huge objects

## Development

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e .[dev]
pytest
```

## Release checklist

- [x] Define MVP and package scope
- [x] Implement public API
- [x] Add tests
- [x] Write README
- [x] Add CI workflow
- [ ] Publish to PyPI

## License

MIT
