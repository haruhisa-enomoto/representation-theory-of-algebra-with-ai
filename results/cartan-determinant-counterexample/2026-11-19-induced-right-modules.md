# Four signed Euler witnesses for the induced right modules

Date: 2026-11-19T23:24:24+09:00
Agent: /root/endomorphism (witnesses), /root (replay)
Status: verified-computationally for the sixteen specified integer determinants.

All four 165-component profiles have signed Euler determinant −1. Their higher operations and the elimination of the regular satellite factors are specified in the [construction](../../threads/cartan-determinant-counterexample/notes/2026-11-19-232127-inducing-the-high-initial-over-the-active-reverse-quartic.md). S denotes the two-stage quotient, R₀ the same algebra with its reverse quartics, and F the old left factor used in the induced right module. A sink exit is a physical degree-two upper from a private site to a nonincident old sink. Every such exit in these four profiles has a regular upper in the opposite direction.

| Right module induced over | Old left factors | New degree-eight diagonal copies from the reverse quartic | Additional unpaired old-leaf diagonals | Physical sink exits, including the original 21 | Induced old sink copies | Determinants at orders 30, 45, 80, 95 |
|---|---|---:|---:|---:|---:|---|
| S | Leaves 4, 5 | 0 | 0 | 94 | 188 | −1, −1, −1, −1 |
| S | Leaves 4, 5 and outside source | 0 | 0 | 132 | 396 | −1, −1, −1, −1 |
| R₀ | Leaves 4, 5 and outside source | 150 | 0 | 150 | 450 | −1, −1, −1, −1 |
| R₀ | Leaves 4, 5 and outside source | 150 | 281 | 2991 | 8973 | −1, −1, −1, −1 |

For each row the [input](../../experiments/cartan-determinant-counterexample/relabeled_induced_right_profiles.json) gives the five-by-five old connector matrix and every additional private sink position and multiplicity. The [verifier](../../experiments/cartan-determinant-counterexample/verify_terminal_exchange_165.py) uses the original 27 old leaf changes, applies the signed shifts with the corrected leaf-six pairing, checks the permitted sink positions, and assembles each integer matrix from the physical incidences. Orders 80 and 95 retain the fifty private transfers. Orders 45 and 95 retain the three diagonal packet slots per old site. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/verify_terminal_exchange_165.py --induced-right-units

The exact output records all matrix orders, signs and multiplicities. Paired simple summands in adjacent degrees cancel in the signed incidence at every primitive. Thus the third row also certifies the model with 919 pairs in degrees seven and eight and another 281 pairs in degrees eight and nine. In the fourth row the additional 281 eighth summands have no ninth partners.

## Other computations underlying the comparisons

The two [orientation calculations](2026-11-19-single-reverse-orientation-ranks.md) and the four [relabeled comparisons](2026-11-19-relabeled-single-reverse.md) have their commands and finite scope in the linked records. The following two runs certify the old-leaf allocation and the predecessor with products in degree five.

    uv run python experiments/cartan-determinant-counterexample/verify_opposite_orientation_rank.py --socle-readings
    uv run python experiments/cartan-determinant-counterexample/verify_terminal_exchange_165.py --degree-five-unit

The complete set of generated files under `data/cartan-determinant-counterexample/` for these comparisons is

- 2026-11-19-single-reverse-orientation-ranks.json
- 2026-11-19-joint-orientation-ranks.json
- 2026-11-19-relabeled-single-reverse-ranks.json
- 2026-11-19-relabeled-single-reverse-euler.json
- 2026-11-19-relabeled-regular-triangles.json
- 2026-11-19-relabeled-ordinary-triangles.json
- 2026-11-19-relabeled-socle-allocation.json
- 2026-11-19-relabeled-degree-five-unit.json
- 2026-11-19-relabeled-induced-right-units.json
