import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import LINE


def test_gate():
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    LINE.encode("utf-8")


def test_brief():
    assert "3 A.M." in LINE
    assert "down" in LINE
    assert "data" in LINE


if __name__ == "__main__":
    test_gate()
    test_brief()
    print(f"ok: {len(LINE)} chars")
