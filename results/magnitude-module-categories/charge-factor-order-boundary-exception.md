# Fixed-charge factor-order boundary exception

Date: 2026-08-29T19:33:05+09:00
Agent: Codex (GPT-5.6)

## Question and exact scope

This computation tests whether the fixed kernel/cokernel occurrences used in
the cover-free magnitude campaign are consecutive across two-arm meshes and
extremal at three-arm meshes.

It treats one bound path algebra over `GF(2)`: vertices `1,2,3`, a loop `a`
at `1`, arrows `b:1->2` and `c:2->3`, and relations
`a^3=a^2b=abc=0`.  Modules are QPA right modules and path products follow
QPA's row-action convention.  AR knitting is uncapped and exhausts at 24
indecomposables, so the census is the whole module category.  All
irreducible maps and almost-split sequences in that category are used.

The backend is the repository's Python `qpa` binding to the source-faithful
Rust QPA port.  The session preflight passed against port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Program and command

Program:
[`verify_charge_factor_order_boundary_exception.py`](../../experiments/magnitude-module-categories/verify_charge_factor_order_boundary_exception.py)

Run from the repository root:

```text
uv run python experiments/magnitude-module-categories/verify_charge_factor_order_boundary_exception.py
```

The calculation is deterministic and has no random seed.  It uses exact
`GF(2)` linear algebra to decide whether one kernel inclusion or cokernel
quotient factors through another.

## Output

```text
indecomposables 24
terminal_counts {'E1': 10, 'E3': 4, 'ell': 3}
factor_orders {'groups': 20, 'non_total': 0, 'equivalent': 0}
alpha_two {'pairs': 14, 'consecutive': 14}
alpha_three {'nonextremal': 7, 'free_nonextremal': 0, 'max_label_degree': 4, 'max_free_label_degree': 2, 'free_neighbors_per_mesh': [3, 3, 4, 4]}
strong_count {'left': 12, 'right': 14}
```

## Interpretation

All 14 opposite fixed-charge pairs at two-arm meshes are consecutive in their
factor orders.  Unrestricted three-arm extremality and unrestricted
capacity two are false: seven incidences are nonextremal and two labels have
degree four.  Every exception is a boundary label.  After removing the three
boundary labels, all incidences are extremal, every remaining label has
degree at most two, and each three-arm mesh has at least three distinct free
labels.

This is an exact result for the displayed `GF(2)` algebra, not a proof over
all representation-finite algebras or a counterexample under an
algebraically closed field hypothesis.  Its role is to rule out the
unqualified arbitrary-Artin extremality lemma and to discriminate the refined
boundary/free-label target.
