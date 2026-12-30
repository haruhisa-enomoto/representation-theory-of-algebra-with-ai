"""Exact determinant replay for the old five-site physical profiles.

Input arrays are recorded in ordered_euler_profiles.json beside this program.
The old left sites and the optional private-exit triples there are one-based.
The six ordinary rows are the packet-eliminated contractions for DX, DT, DZ,
DL4, DL5, DL6, with columns X, S, P_o, L4, L5, L6. The seventh, physical
row is D I-bar. No obsolete order-five or order-fifteen reduction is used.
All signed tests are determinants of the actual rank-one or incidence update.
"""

import json
from pathlib import Path

from sympy import Matrix, diag, eye, kronecker_product, zeros


SITES = range(5)
IDENTITY = eye(5)
F = Matrix([[int(i < j) for j in SITES] for i in SITES])
LEFT_COUNTS = ((2, 4), (2, 4), (2, 3))
RIGHT_COUNTS = ((1, 1), (1, 0), (1, 0))
CORRECT = Matrix(
    [
        [-10, 3, 1, 2, 2, 2],
        [-5, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0],
        [-14, 3, 0, 3, 2, 2],
        [-14, 3, 0, 2, 3, 2],
        [22, -5, 0, -4, -4, -3],
    ]
)
FORMER = CORRECT.copy()
FORMER[5, :] = Matrix([[-14, 3, 0, 2, 2, 3]])
SUBMODULE = Matrix([[18, -4, 0, -3, -3, -3]])
SOURCE_DUAL = Matrix([[-11, 3, 1, 2, 2, 2]])


def signed_counts(pair):
    increasing, decreasing = pair
    return increasing * F + decreasing * F.T


def physical_incidence(profile):
    """A 6-by-7 block array; the seventh column is the distinct D I-bar."""
    blocks = zeros(30, 35)
    left = [signed_counts(x) for x in profile.get("L", LEFT_COUNTS)]
    right = [signed_counts(x) for x in profile.get("R", RIGHT_COUNTS)]
    for i, j in profile.get("swaps", []):
        left[0][i - 1, j - 1] -= 1
        left[2][i - 1, j - 1] += 1

    bricks = 2 * IDENTITY + signed_counts(profile.get("extra_P", (0, 0)))
    if "private_exit_margins" in profile or "private_reverse_exits" in profile:
        private = 3 * F + 2 * F.T
        row_sums = diag(*(sum(private.row(i)) for i in SITES))
        col_sums = diag(*(sum(private.col(j)) for j in SITES))
        if "private_exit_margins" in profile:
            outgoing = Matrix(profile["private_exit_margins"])
            assert sum(outgoing) == 28
        else:
            outgoing, head_margin = zeros(5), zeros(5)
            for i, j, k, n in profile["private_reverse_exits"]:
                assert len({i, j, k}) == 3 and 0 < n <= private[i - 1, j - 1]
                outgoing[i - 1, k - 1] += n
                head_margin[j - 1, k - 1] += n
            assert sum(outgoing) == 38
            reverse = 2 * private.T - col_sums + head_margin
            left[0] += reverse
            left[1] += reverse
        bricks += 2 * private - 2 * row_sums - outgoing

    blocks[0:5, 0:5] = bricks
    blocks[5:10, 0:5] = signed_counts(profile.get("N", (0, 0)))
    blocks[5:10, 5:10] = Matrix(profile["J"])
    blocks[5:10, 30:35] = profile.get("Ibar", 0) * F
    blocks[10:15, 10:15] = diag(*profile.get("H", [0] * 5))
    for h, (leaf, r) in enumerate(zip(left, right), start=3):
        blocks[5 * h : 5 * (h + 1), 0:5] = leaf
        blocks[0:5, 5 * h : 5 * (h + 1)] = r
    return blocks


def determinant(matrix):
    return int(matrix.det(method="domain-ge"))


def satellite_signed(base, pairing, modified_exterior):
    # At parity -1 the ordinary Kronecker contraction becomes 2. The two
    # opposite copies of each terminal label 4 and 5 cancel, leaving DL6.
    # The vertex 2 -> v -> 1 uses 0-based old indices 1 and 0 below.
    old_input, old_output = zeros(30, 1), zeros(1, 35)
    for k in (2, 3, 4):
        old_input[k] = 1
        old_output[k] = 1
    old_input[1] -= 1
    old_input[(10 if modified_exterior else 0) + 1] += 3
    for offset in (15, 20):
        old_input[offset] += 1
    old_output[1] += 1
    old_output[0] -= 1
    old_output[30 if modified_exterior else 0] += 3
    old_output[25] += 1
    # The extra right row for the signed update is D S, not D I-bar.
    signed_pairing = kronecker_product(pairing.col_join(SOURCE_DUAL), IDENTITY)
    return determinant(base - 2 * old_input * old_output * signed_pairing)


def evaluate(profile, pairing):
    incidence = physical_incidence(profile)
    contraction = kronecker_product(pairing.col_join(SUBMODULE), IDENTITY)
    base = eye(30) + incidence * contraction
    values = {"ordinary": determinant(base)}
    if profile.get("signed"):
        values["split_satellite"] = {
            "bricks": satellite_signed(base, pairing, False),
            "projective_and_source": satellite_signed(base, pairing, True),
        }
        unused = {}
        for i in SITES:
            for j in SITES:
                if i == j:
                    continue
                capacity = 2 if i < j else 6
                if profile["J"][i][j] > capacity:
                    update = incidence.copy()
                    update[5 + i, 5 + j] -= 2
                    unused[f"{i + 1}->{j + 1}"] = determinant(
                        eye(30) + update * contraction
                    )
        values["unused_connector"] = unused
    return values


def main():
    profiles = json.loads(
        Path(__file__).with_name("ordered_euler_profiles.json").read_text()
    )
    assert (
        CORRECT[5, :] == CORRECT[1, :] - CORRECT[2, :] - CORRECT[3, :] - CORRECT[4, :]
    )
    assert CORRECT[5, :] - FORMER[5, :] == 2 * SUBMODULE
    # D S is a separate marked-satellite row, calculated directly from its
    # three before-elimination pairings against the two diagonal packets.
    packet = Matrix([[-2, 2, -3], [-2, 3, -3], [2, -3, 3]])
    outside = Matrix(
        [[0, 2, 0, -1, -1, -1], [0, 3, 0, -1, -1, -1], [1, -3, 0, 1, 1, 1]]
    )
    assert (
        SOURCE_DUAL
        == Matrix([[1, 1, 1, 0, 0, 0]])
        - 2 * Matrix([[0, 1, 0]]) * (eye(3) + 2 * packet).inv() * outside
    )
    assert SUBMODULE == ((eye(3) + 2 * packet).inv() * outside)[0, :]
    results = {}
    for profile in profiles:
        # Check transcription of physical incidence against the archived
        # arithmetic with the former six-type row, then apply the correction.
        historical = evaluate(profile, FORMER)
        assert historical["ordinary"] == -1, profile["name"]
        if profile.get("signed"):
            assert historical["split_satellite"] == profile["historical_satellite"]
            assert historical["unused_connector"] == profile["historical_unused"]
        corrected = evaluate(profile, CORRECT)
        results[profile["name"]] = {
            "historical": historical,
            "corrected": corrected,
            "corrected_ordinary_is_unit": abs(corrected["ordinary"]) == 1,
        }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
