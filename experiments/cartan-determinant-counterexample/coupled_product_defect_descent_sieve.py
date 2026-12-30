"""Exact integer sieve for coupled-product defect and support criteria.

This enumerates numerical boundary-rank/defect types only.  Structural
classification inputs remain mathematical inputs, not computational ones.
"""

from __future__ import annotations


def support_threshold(opposing_rank: int, defect_cap: int) -> int:
    """Return ``S_b(D)=b+ceil(3D/2)``."""
    return opposing_rank + (3 * defect_cap + 1) // 2


def residuals(
    e: int,
    rung: int,
    *,
    include_support_threshold: bool = False,
) -> list[tuple[int, int, int, int]]:
    """Return numerical types not closed by the selected criteria."""
    rows: list[tuple[int, int, int, int]] = []
    for r in range(3, e + 1):
        for s in range(3, r + 1):
            for dr in range(r - 1, e):
                for ds in range(s - 1, e):
                    closed = dr + ds >= e

                    # Minimal defect.
                    for rank, defect in ((r, dr), (s, ds)):
                        if rank <= e - 2 and defect == rank - 1:
                            closed = True

                    # Strengthened upper-rank-three theorem.
                    if s == 3 and r <= (e + 1) // 2:
                        closed = True

                    for a, defect, b in ((r, dr, s), (s, ds, r)):
                        n = e - a

                        # Balance-free asymmetric base rung.
                        if defect <= a and n >= 4 and b <= n - 1:
                            closed = True

                        # Successive maximal-kernel defect descents.
                        if defect <= a + 1 and n >= 5 and b <= n - 2:
                            closed = True
                        if rung >= 2 and defect <= a + 2 and n >= 7 and b <= n - 5:
                            closed = True
                        if rung >= 3 and defect <= a + 3 and n >= 8 and b <= n - 6:
                            closed = True
                        if rung >= 4 and defect <= a + 4 and n >= 10 and b <= n - 8:
                            closed = True

                        induced_defect_cap = defect - a + 1
                        if (
                            include_support_threshold
                            and b >= 3
                            and induced_defect_cap >= 1
                            and n >= support_threshold(b, induced_defect_cap)
                        ):
                            closed = True

                    if not closed:
                        rows.append((r, s, dr, ds))
    return rows


EXPECTED = {
    (9, 1): [],
    (10, 1): [],
    (11, 1): [],
    (12, 1): [],
    (13, 1): [(4, 4, 6, 6)],
    (13, 2): [],
    (14, 2): [],
    (15, 2): [(4, 4, 7, 7)],
    (15, 3): [],
    (16, 3): [],
    (17, 3): [(4, 4, 8, 8)],
    (17, 4): [],
    (18, 4): [],
    (19, 4): [(4, 4, 9, 9)],
}


def verify_support_recurrence(maximum_defect: int = 500) -> None:
    """Check the exact ceiling recurrence used by strong induction."""
    for opposing_rank in range(3, 25):
        for defect_cap in range(3, maximum_defect + 1):
            for rank in range(3, defect_cap + 1):
                assert (
                    support_threshold(opposing_rank, defect_cap) - rank
                    >= support_threshold(
                        opposing_rank,
                        defect_cap - rank + 1,
                    )
                )


def verify_universal_integer_step(limit: int = 1000) -> None:
    """Check the last elementary inequality in the universal proof."""
    for excess in range(1, limit + 1):
        assert (
            2 * excess + 1
            >= (3 * (excess + 1) + 1) // 2
        )


if __name__ == "__main__":
    for (e, rung), expected in EXPECTED.items():
        actual = residuals(e, rung)
        assert actual == expected, (e, rung, actual, expected)
        print(f"e={e}, rung={rung}: {actual}")

    verify_support_recurrence()
    verify_universal_integer_step()

    finite_sanity_limit = 64
    for e in range(3, finite_sanity_limit + 1):
        actual = residuals(
            e,
            4,
            include_support_threshold=True,
        )
        assert actual == [], (e, actual)
    print(
        "support threshold residuals through "
        f"e={finite_sanity_limit}: none"
    )
    print("ceiling recurrence and universal integer inequality: verified")
