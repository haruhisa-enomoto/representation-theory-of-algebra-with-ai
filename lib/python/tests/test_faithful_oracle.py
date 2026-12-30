"""Unit test for subcat.faithful_oracle (parser + orbit builder; no GAP).

Run: bash tools/uv-run python lib/python/tests/test_faithful_oracle.py
"""
from subcat.faithful_oracle import (
    FL1_BATTERY,
    FL1_CASES,
    oracle_program,
    parse_oracle,
    tau_orbits,
)

CANNED = """\
NMOD 4
IMG 1 2 1 0
IMG 1 2 0 1
DIMS 1 2 1 1
INJECTIVES 3
PROJECTIVES 1 4
MODULEMETA 1 1,0 1,0 1,0
MODULEMETA 2 1,1 0,1 1,0
MODULEMETA 3 0,1 0,1 0,1
MODULEMETA 4 0,1 0,1 0,1
RAD 2 1 0
SOC 2 1 0
TAU 2 3
TAUM 1 2
TAUM 2 3
STAU 2 3 1
ARARROW 1 2
"""


def test_parse() -> None:
    parsed = parse_oracle(CANNED)
    assert parsed["dimensions"] == [1, 2, 1, 1]
    assert parsed["injectives"] == [2]
    assert parsed["projectives"] == [0, 3]
    assert parsed["images"][(0, 1)] == [[1, 0], [0, 1]]
    assert parsed["metadata"][1]["top_vector"] == [0, 1]
    assert parsed["rad_rows"][1] == [[1, 0]]
    assert parsed["tau"] == {1: 2}
    assert parsed["tau_minus"] == {0: 1, 1: 2}
    assert parsed["sigma_tau"] == {1: [2, 0]}
    assert parsed["ar_arrows"] == [(0, 1)]


def test_orbits() -> None:
    parsed = parse_oracle(CANNED)
    # linear orbit 0 -> 1 -> 2 (P at left end, I at right end); 3 = proj-inj?
    # 3 is projective and NOT injective here but has no tau^-: treat as its
    # own boundary orbit start with empty walk.
    orbits = tau_orbits(parsed)
    assert [0, 1, 2] in orbits and [3] in orbits and len(orbits) == 2


def test_program_and_cases() -> None:
    assert len(FL1_CASES) == 23 and len(FL1_BATTERY) == 9
    assert all(name in FL1_CASES for name in FL1_BATTERY)
    program = oracle_program(FL1_CASES["lollipop_r3"])
    for token in ("INJECTIVES", "RAD", "STAU", "ARARROW", "QUIT;"):
        assert token in program


if __name__ == "__main__":
    test_parse()
    test_orbits()
    test_program_and_cases()
    print("faithful_oracle tests OK")
