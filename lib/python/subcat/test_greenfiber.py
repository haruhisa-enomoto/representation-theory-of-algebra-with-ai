"""Focused exact tests for principal-Green packet fibers."""
from fractions import Fraction

from subcat.greenfiber import ambient_phi, inverse, scan_packet_fibers


def dual_numbers_mesh():
    """AR mesh of k[x]/(x^2), ordered (simple S, projective P)."""
    return {
        "n": 2,
        "proj": {0: False, 1: True},
        "inj": {0: False, 1: True},
        "tau": {0: 0},
        "mid": {0: [1], 1: []},
        "radp": {0: [], 1: [0]},
    }


def test_inverse_and_dual_numbers_ambient_phi():
    phi = ambient_phi(dual_numbers_mesh())
    assert phi == [[2, -1], [-1, 1]]
    assert inverse(phi) == [
        [Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(2)],
    ]


def test_dual_numbers_singleton_packet_exact_fibers():
    # For both Fac and Sub the closed masks are empty, {S}, and {S,P}.
    # The bi-closed residual {S} has singleton complement {P}.  Its two
    # projected bases have fibers {empty} and {empty,{P}}, respectively.
    family = [0b00, 0b01, 0b11]
    result = scan_packet_fibers(
        dual_numbers_mesh(), family, family, packet_cap=1
    )

    assert result["Q"]["packet_count"] == 1
    assert result["S"]["packet_count"] == 1
    assert result["Q"]["base_fiber_count"] == 2
    assert result["S"]["base_fiber_count"] == 2
    assert result["Q"]["shell_collision_count"] == 0
    assert result["S"]["shell_collision_count"] == 0
    assert result["Q"]["repeated_shell_signature_group_count"] == 0
    assert result["S"]["repeated_shell_signature_group_count"] == 0
