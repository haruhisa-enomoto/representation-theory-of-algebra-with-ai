"""Exact obstruction to a power law in the general cyclic Coxeter model.

This is not an OP counterexample.  On the 16-state canonical reduced-word
automaton of affine A2, period R=(0,1,2), it enumerates every mask on R^m
for m=1,2,3 and compares the recurrent-mask profile with profile(R)^m.
Run from the repository root with
    uv run python experiments/op-invariance/cyclic_coxeter_power_obstruction.py
"""
from collections import deque
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/op-invariance/cyclic_coxeter_power_obstruction.json"


def canonical_automaton():
    rank = 3
    cartan = [[2, -1, -1], [-1, 2, -1], [-1, -1, 2]]
    simple = [tuple(int(i == j) for j in range(rank)) for i in range(rank)]
    roots = set(simple)
    queue = deque(simple)
    while queue:
        root = queue.popleft()
        for letter in range(rank):
            pairing = sum(cartan[letter][j] * root[j] for j in range(rank))
            if pairing == -1:
                target = tuple(root[j] + int(j == letter) for j in range(rank))
                if target not in roots:
                    roots.add(target)
                    queue.append(target)
    roots = sorted(roots)
    root_index = {root: i for i, root in enumerate(roots)}

    def transition(state, letter):
        alpha = simple[letter]
        if root_index[alpha] in state:
            return None
        image = {root_index[alpha]}
        for index in state:
            root = roots[index]
            pairing = sum(cartan[letter][j] * root[j] for j in range(rank))
            reflected = tuple(root[j] - (pairing if j == letter else 0)
                              for j in range(rank))
            if reflected in root_index:
                image.add(root_index[reflected])
        return frozenset(image)

    states = [frozenset()]
    state_index = {states[0]: 0}
    queue = deque(states)
    while queue:
        state = queue.popleft()
        for letter in range(rank):
            target = transition(state, letter)
            if target is not None and target not in state_index:
                state_index[target] = len(states)
                states.append(target)
                queue.append(target)
    table = [[None if (target := transition(state, letter)) is None
              else state_index[target] for letter in range(rank)]
             for state in states]
    assert len(states) == 16
    return states, table


def has_cycle(transformation):
    completed = set()
    for start in range(len(transformation)):
        if start in completed:
            continue
        path = []
        positions = {}
        state = start
        while state >= 0 and state not in completed and state not in positions:
            positions[state] = len(path)
            path.append(state)
            state = transformation[state]
        if state >= 0 and state in positions:
            return True
        completed.update(path)
    return False


def recurrent_masks(table, period):
    answer = []
    for mask in product((0, 1), repeat=len(period)):
        transformation = list(range(len(table)))
        for letter, selected in zip(period, mask):
            image = []
            for state in transformation:
                target = -1 if state < 0 else table[state][letter]
                if target is None:
                    target = -1
                elif not selected:
                    target = state
                image.append(target)
            transformation = image
        if has_cycle(transformation):
            answer.append("".join(str(bit) for bit in mask))
    return answer


def profile(masks, degree):
    result = [0] * (degree + 1)
    for mask in masks:
        result[mask.count("1")] += 1
    return result


def polynomial_power(coefficients, exponent):
    result = [1]
    for _ in range(exponent):
        product_coefficients = [0] * (len(result) + len(coefficients) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(coefficients):
                product_coefficients[i + j] += a * b
        result = product_coefficients
    return result


def main():
    states, table = canonical_automaton()
    period = (0, 1, 2)
    rows = []
    base = None
    for multiplier in (1, 2, 3):
        masks = recurrent_masks(table, period * multiplier)
        coefficients = profile(masks, 3 * multiplier)
        if base is None:
            base = coefficients
        expected_power = polynomial_power(base, multiplier)
        rows.append({"multiplier": multiplier, "period": list(period * multiplier),
                     "recurrent_masks": masks, "profile": coefficients,
                     "base_profile_power": expected_power,
                     "power_law": coefficients == expected_power})
    assert [row["profile"] for row in rows] == [
        [1, 0, 0, 1],
        [1, 0, 0, 2, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    ]
    assert [row["power_law"] for row in rows] == [True, True, False]
    payload = {"model": "canonical reduced-word automaton of affine A2",
               "state_count": len(states),
               "automaton_states": [sorted(state) for state in states],
               "transition_table": table, "base_period": list(period),
               "rows": rows,
               "scope_warning": "Obstruction in the general Coxeter model, not an OP counterexample."}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n")
    for row in rows:
        print(row["multiplier"], row["profile"], row["power_law"],
              row["recurrent_masks"])


if __name__ == "__main__":
    main()
