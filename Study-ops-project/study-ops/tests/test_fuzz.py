import pytest
from fuzz import fuzz_import

from study_ops.importer import import_deck


@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5])
def test_import_never_crashes(seed):
    assert fuzz_import(import_deck, seed) == []
