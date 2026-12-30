"""Exact integer tests on the supplied seven-switch simple Betti matrices."""

from itertools import product
from pathlib import Path
import json
import numpy as np

C = np.array(
    [[21, 22, 102, 143], [22, 21, 102, 143], [56, 56, 265, 372], [88, 88, 417, 585]],
    dtype=np.int64,
)


def maximum(beta_data):
    delta = np.zeros((4, 4), dtype=np.int64)
    result = []
    g = [1, 0, 2, 3]
    for beta in beta_data:
        next_delta = beta - beta[g][:, g] - delta
        result.append(beta - np.maximum(delta, 0) - np.maximum(next_delta, 0))
        delta = next_delta
    assert not np.any(delta)
    return np.array(result)


def syzygies(betti, cartan):
    sizes = [np.eye(4, dtype=np.int64)]
    for layer in betti:
        sizes.append(layer @ cartan - sizes[-1])
    assert not np.any(sizes[-1])
    return np.array(sizes[:-1])


def fold_after(maximum, cap):
    # The forced boundary gains from the top down, then the minimal choice zero.
    gain = np.zeros_like(maximum)
    for target, last in enumerate(cap):
        for n in range(8, last, -1):
            gain[n - 1, :, target] = maximum[n, :, target] - gain[n, :, target]
    return gain


def cancel(maximum, gain):
    previous = np.concatenate(([np.zeros((4, 4), dtype=np.int64)], gain[:-1]))
    return maximum - gain - previous


def test_one_side(h, c, multiplicity):
    sizes = syzygies(h, c)
    assert np.all(sizes >= h)
    assert np.all(sizes - h <= sizes @ h[1])
    assert np.all((h.sum(axis=2) != 0) | (sizes.sum(axis=2) == 0))
    concentration = sizes[:, :, 3] - h[:, :, 3]
    assert np.all(
        concentration[1:] >= multiplicity * (sizes[1:, :, 0] + sizes[1:, :, 1])
    )
    return [int(np.flatnonzero(h[:, i].sum(axis=1))[-1]) for i in range(4)]


def validate(h):
    assert np.all(h >= 0)
    rd = test_one_side(h, C, 3)
    ld = test_one_side(h.swapaxes(1, 2), C.T, 2)
    assert rd == [8, 8, 6, 7]
    left = h.swapaxes(1, 2)
    sizes = syzygies(left, C.T)
    radical = sizes - left
    a, f = h[1, 0, 2], h[1, 3, 2]
    left_socle_bound = a * (radical[:, :, 0] + radical[:, :, 1]) + f * radical[:, :, 3]
    assert np.all(sizes[1:, :, 2] <= left_socle_bound[1:])
    return ld


def quiver(a, b, c, d, e):
    return np.array([[0, 0, a, b], [0, 0, a, b], [c, c, 0, d], [e, e, 1, 0]])


def initial_gains(high, q):
    gain = np.zeros_like(high)
    gain[1] = high[1] - q
    h = cancel(high, gain)
    for left, betti, cartan, count in [
        (False, h, C, 3),
        (True, h.swapaxes(1, 2), C.T, 2),
    ]:
        size = syzygies(betti, cartan)[2]
        extra = np.maximum(betti[2] - size, 0)
        extra[:, 3] = np.maximum(
            extra[:, 3], betti[2, :, 3] - size[:, 3] + count * (size[:, 0] + size[:, 1])
        )
        gain[2] = np.maximum(gain[2], extra.T if left else extra)
    return gain


def profile(beta_data, lower_x):
    high = maximum(beta_data)
    assert not high[9].any()
    assert validate(high) == [8, 8, 8, 7]
    profiles = []
    for x in range(lower_x, 9):
        for z in range(5, 8):
            if max(x, z) < 7:
                continue
            profile = [x, x, 8, z]
            gain = fold_after(high, profile)
            assert np.all(gain >= 0)
            assert validate(cancel(high, gain)) == profile
            profiles.append(profile)
    cases = 0
    for args in product(range(1, 3), range(1, 4), range(3), range(1, 3), range(1, 5)):
        q = quiver(*args)
        initial = initial_gains(high, q)
        for pd in profiles:
            all_gains = initial + fold_after(high, pd)
            assert np.all(all_gains >= 0)
            assert validate(cancel(high, all_gains)) == pd
            cases += 1
    # A second witness minimizes the right and left terminal support simultaneously.
    gain = np.zeros_like(high)
    rpd = [8, 8, 6, 7]
    for i, n in enumerate(rpd):
        gain[n - 1, i, :2] = high[n, i, :2]
    gain += initial_gains(high, quiver(1, 1, 1, 1, 1))
    h = cancel(high, gain)
    lpd = validate(h)
    assert lpd == [7, 7, 8, 7]
    assert all(set(np.flatnonzero(h[n, i])) == {2} for i, n in enumerate(rpd))
    assert all(set(np.flatnonzero(h[n, :, j])) <= {0, 1} for j, n in enumerate(lpd))
    return {
        "integer_quiver_pd_witnesses": cases,
        "right_pd": rpd,
        "feasible_left_pd": profiles,
        "tight_terminal_right": [h[n, i].tolist() for i, n in enumerate(rpd)],
        "tight_terminal_left": [h[n, :, j].tolist() for j, n in enumerate(lpd)],
        "maximal_balanced_total": high.sum(axis=(1, 2)).tolist(),
    }


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    path = (
        root
        / "data/cartan-determinant-counterexample/2026-11-20-ordered-bar-resolutions.json"
    )
    cases = json.loads(path.read_text())
    result = {}
    for name, entry in cases.items():
        betti = np.array(entry["betti"], dtype=np.int64)
        h = maximum(betti)
        right = [int(np.flatnonzero(h[:, i].sum(axis=1))[-1]) for i in range(4)]
        terminal = [int(h[n, i, 2] - h[n - 1, i, 2]) for i, n in enumerate(right)]
        assert right == [8, 8, 6, 7] and terminal == [12, 12, 12, 12]
        result[name] = {"right_pd": right, "terminal_lower_bound_at_2": terminal}
        if name in ("seven_switches", "twenty_two"):
            result[name].update(profile(betti, 5 if name == "twenty_two" else 4))
    print(json.dumps(result, indent=2))
