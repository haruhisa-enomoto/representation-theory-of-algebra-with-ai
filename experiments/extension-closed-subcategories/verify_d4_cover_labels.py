"""Verify the small D4 cover-label certificate from preserved exact tables.

The all-field proof is symbolic in the accompanying note. This verifier checks
only the recorded F2 witness, without repeating any support enumeration.
"""

import json
from pathlib import Path


def main():
    source = json.loads(Path("data/enomoto-questions/eno011-extension-check.json").read_text())
    certificate = json.loads(Path(
        "data/extension-closed-subcategories/cover-simple-exchange.json").read_text())
    assert source["complete"] and certificate["complete"]
    case = next(c for c in source["cases"] if c["name"] == "D4: three arrows into 2")
    result = next(c for c in certificate["cases"] if c["name"] == case["name"])
    witness = next(r for r in result["records"] if r["lower"] == 716 and r["upper"] == 4076)
    assert witness["upper"] == 4076 and witness["shortest_labels"] == [10, 11]
    rules = [((1 << e["quotient"]) | (1 << e["submodule"]),
              sum(1 << i for i, x in enumerate(e["middle"]) if x))
             for e in case["extensions"]]

    def close(support):
        while True:
            previous = support
            for premise, conclusion in rules:
                if premise & support == premise:
                    support |= conclusion
            if previous == support:
                return support

    lower, upper = witness["lower"], witness["upper"]
    assert close(lower) == lower and close(upper) == upper
    added = [x for x in range(12) if (upper & ~lower) >> x & 1]
    assert all(close(lower | (1 << x)) == upper for x in added), "not a cover"
    shortest = min(sum(case["dimension_vectors"][x]) for x in added)
    labels = [x for x in added if sum(case["dimension_vectors"][x]) == shortest]
    assert labels == witness["shortest_labels"] and shortest == 3
    for x in labels:
        assert not any(sum(e["middle"]) == 1 and e["middle"][x]
                       and upper >> e["submodule"] & 1 and upper >> e["quotient"] & 1
                       for e in case["extensions"]), "label is not intrinsically simple"
    print("Verified the F2 D4 witness: lower 716, upper 4076, shortest simple labels 10 and 11.")


if __name__ == "__main__":
    main()
