import os, sys, pathlib
import pytest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from miniapp.accion import InMemoryRepo  # noqa: E402

@pytest.fixture
def items_basicos():
    return [
        {"precio": 100.0, "cantidad": 2},  # 200
        {"precio": 50.0, "cantidad": 1},   # +50 => subtotal 250
    ]

@pytest.fixture
def repo_mem():
    return InMemoryRepo()
