from __future__ import annotations

from copy import deepcopy
from typing import Any, Callable, Iterable, List, Sequence, Union

from .exceptions import PathNotFoundError

Token = Union[str, int]
PathLike = Union[str, Sequence[Token]]
_MISSING = object()


def _parse_path(path: PathLike) -> List[Token]:
    if isinstance(path, str):
        if path == "":
            return []
        parts = path.split(".")
        tokens: List[Token] = []
        for part in parts:
            if part == "":
                raise ValueError("Path contains an empty segment")
            if part.lstrip("-").isdigit():
                tokens.append(int(part))
            else:
                tokens.append(part)
        return tokens
    return list(path)


def _copy_if_needed(data: Any, *, immutable: bool) -> Any:
    return deepcopy(data) if immutable else data


def _missing(path: PathLike) -> PathNotFoundError:
    return PathNotFoundError(f"Path not found: {path!r}")


def get_path(data: Any, path: PathLike, default: Any = _MISSING) -> Any:
    current = data
    for token in _parse_path(path):
        try:
            if isinstance(token, int):
                current = current[token]
            else:
                current = current[token]
        except (KeyError, IndexError, TypeError):
            if default is _MISSING:
                raise _missing(path)
            return default
    return current


def has_path(data: Any, path: PathLike) -> bool:
    try:
        get_path(data, path)
        return True
    except PathNotFoundError:
        return False


def set_path(data: Any, path: PathLike, value: Any, *, create: bool = False, immutable: bool = False) -> Any:
    target = _copy_if_needed(data, immutable=immutable)
    tokens = _parse_path(path)

    if not tokens:
        return value

    current = target
    for index, token in enumerate(tokens[:-1]):
        next_token = tokens[index + 1]
        if isinstance(token, int):
            if not isinstance(current, list):
                raise TypeError(f"Expected list at segment {token!r}")
            if token < 0 or token >= len(current):
                raise _missing(path)
            if current[token] is None and create:
                current[token] = [] if isinstance(next_token, int) else {}
            current = current[token]
        else:
            if not isinstance(current, dict):
                raise TypeError(f"Expected dict at segment {token!r}")
            if token not in current:
                if not create:
                    raise _missing(path)
                current[token] = [] if isinstance(next_token, int) else {}
            current = current[token]

    last = tokens[-1]
    if isinstance(last, int):
        if not isinstance(current, list):
            raise TypeError(f"Expected list at final segment {last!r}")
        if last < 0:
            raise IndexError("Negative indexes are not supported")
        if last < len(current):
            current[last] = value
        elif create and last == len(current):
            current.append(value)
        else:
            raise _missing(path)
    else:
        if not isinstance(current, dict):
            raise TypeError(f"Expected dict at final segment {last!r}")
        if not create and last not in current:
            raise _missing(path)
        current[last] = value

    return target


def delete_path(data: Any, path: PathLike, *, immutable: bool = False) -> Any:
    target = _copy_if_needed(data, immutable=immutable)
    tokens = _parse_path(path)

    if not tokens:
        raise ValueError("Cannot delete the root object")

    parent = get_path(target, tokens[:-1]) if len(tokens) > 1 else target
    last = tokens[-1]

    try:
        if isinstance(last, int):
            if not isinstance(parent, list):
                raise TypeError(f"Expected list at final segment {last!r}")
            del parent[last]
        else:
            if not isinstance(parent, dict):
                raise TypeError(f"Expected dict at final segment {last!r}")
            del parent[last]
    except (KeyError, IndexError, TypeError):
        raise _missing(path)

    return target


def update_path(
    data: Any,
    path: PathLike,
    updater: Callable[[Any], Any],
    *,
    create: bool = False,
    immutable: bool = False,
    default: Any = None,
) -> Any:
    current_value = get_path(data, path, default=default if create else _MISSING)
    return set_path(
        data,
        path,
        updater(current_value),
        create=create,
        immutable=immutable,
    )
