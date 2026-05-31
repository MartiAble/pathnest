import pytest

from pathnest import delete_path, get_path, has_path, set_path, update_path
from pathnest.exceptions import PathNotFoundError


def test_get_path_with_dot_syntax():
    data = {"user": {"profile": {"name": "Ada"}}}
    assert get_path(data, "user.profile.name") == "Ada"


def test_get_path_with_sequence_tokens():
    data = {"users": [{"name": "Ada"}, {"name": "Linus"}]}
    assert get_path(data, ["users", 1, "name"]) == "Linus"


def test_get_path_returns_default_when_missing():
    assert get_path({}, "missing.value", default="fallback") == "fallback"


def test_get_path_raises_when_missing_and_no_default():
    with pytest.raises(PathNotFoundError):
        get_path({}, "missing.value")


def test_has_path_supports_existing_and_missing_paths():
    data = {"items": [{"id": 1}]}
    assert has_path(data, "items.0.id") is True
    assert has_path(data, "items.1.id") is False


def test_set_path_updates_existing_value_mutably():
    data = {"user": {"name": "Ada"}}
    result = set_path(data, "user.name", "Grace")
    assert result is data
    assert data["user"]["name"] == "Grace"


def test_set_path_can_create_missing_dict_branches():
    data = {}
    result = set_path(data, "meta.flags.enabled", True, create=True)
    assert result == {"meta": {"flags": {"enabled": True}}}


def test_set_path_can_append_to_list_when_create_true_and_index_matches_length():
    data = {"items": []}
    result = set_path(data, "items.0", {"id": 1}, create=True)
    assert result == {"items": [{"id": 1}]}


def test_set_path_immutable_returns_copy():
    data = {"user": {"name": "Ada"}}
    result = set_path(data, "user.name", "Grace", immutable=True)
    assert result == {"user": {"name": "Grace"}}
    assert data == {"user": {"name": "Ada"}}


def test_delete_path_removes_key():
    data = {"user": {"name": "Ada", "role": "admin"}}
    result = delete_path(data, "user.role")
    assert result == {"user": {"name": "Ada"}}


def test_delete_path_removes_list_item():
    data = {"items": ["a", "b", "c"]}
    result = delete_path(data, "items.1")
    assert result == {"items": ["a", "c"]}


def test_update_path_transforms_existing_value():
    data = {"stats": {"count": 2}}
    result = update_path(data, "stats.count", lambda value: value + 1)
    assert result == {"stats": {"count": 3}}


def test_update_path_can_create_from_default():
    data = {}
    result = update_path(data, "stats.count", lambda value: value + 1, create=True, default=0)
    assert result == {"stats": {"count": 1}}


def test_set_path_raises_for_missing_branch_when_create_disabled():
    with pytest.raises(PathNotFoundError):
        set_path({}, "user.name", "Ada")


def test_empty_segment_is_rejected():
    with pytest.raises(ValueError):
        get_path({}, "user..name")
