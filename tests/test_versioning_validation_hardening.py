"""Daily forge 2026-12-24 — versioning validation hardening (ROBUSTNESS).

Pre-fix holes in AdaptivePolicyVersioning.create_version: a
non-Mapping state escaped as raw TypeError ('int' object is not
iterable) or raw ValueError (dict update sequence), and a list of
pairs was silently accepted as a state dict and minted a version;
note accepted any object and stored it verbatim in the immutable
version record and history; an unhashable parent_id (list) crashed
with a raw TypeError from the dict membership test.
"""
import pytest

from hugrgate.adaptive.versioning import AdaptivePolicyVersioning
from hugrgate.errors import SpecError

BAD_STATES = [123, "state", [("a", 1)], None, 1.5, {"a"}]
BAD_NOTES = [123, None, b"n", ["n"]]
BAD_PARENTS = [["v1"], {"id": "v1"}, 123, b"v1", 1.5]


@pytest.mark.parametrize("bad", BAD_STATES)
def test_create_version_rejects_non_mapping_state(bad):
    with pytest.raises(SpecError):
        AdaptivePolicyVersioning().create_version(bad)


@pytest.mark.parametrize("bad", BAD_NOTES)
def test_create_version_rejects_non_string_note(bad):
    with pytest.raises(SpecError):
        AdaptivePolicyVersioning().create_version({"a": 1}, note=bad)


@pytest.mark.parametrize("bad", BAD_PARENTS)
def test_create_version_rejects_bad_parent_id(bad):
    with pytest.raises(SpecError):
        AdaptivePolicyVersioning().create_version({"a": 1}, parent_id=bad)


def test_valid_versioning_flow_still_works():
    v = AdaptivePolicyVersioning()
    v1 = v.create_version({"a": 1}, note="first")
    v2 = v.create_version({"a": 2}, parent_id=v1.version_id)
    assert v.verify(v1.version_id, {"a": 1}) is True
    assert [x.version_id for x in v.lineage(v2.version_id)] == [
        v2.version_id, v1.version_id]
    v.activate(v2.version_id)
    assert v.active.version_id == v2.version_id
