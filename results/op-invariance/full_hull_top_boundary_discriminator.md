# Rank-free full-hull top/boundary discriminator

Date: 2026-07-15T12:42:10+09:00

Command: `uv run python experiments/op-invariance/full_hull_top_boundary_discriminator.py`

Conventions: A is a basic finite-dimensional representation-finite k-algebra and all modules are right modules; n=|ind A|. A subset C is quotient-closed when ind Fac(add C)=C, using quotients of direct sums, not merely of individual members; submodule closure is dual. R_Q(A;q)=sum_(C in L_Q)q^|C| and R_S(A)=R_Q(A^op). Here k=GF(2), indices and masks are zero-based, Omega=ind B-Inj B, and P_R=add(Proj B union tau^-R).

Scope: The five long-approximation control records and seven active-defect control records over GF(2). A3 fork/zigzag, lollipop, and commutative diamond/square occur in both source pipelines, so the twelve records represent nine algebra configurations. This is a fixed mechanism battery, not a census.

## Exact outcome

The proposed implication "a hereditary full-hull fiber spanning multiple
ranks has a bi-boundary unrestricted top" is refuted by the actual crossing
control. The weaker observation that the canonical top is hereditary survives
every hereditary hull in this exact fixed battery, but is not proved beyond
it.

Scope audit: the full-hull boundary candidates are first identified among
unrestricted coordinate generators, but no hereditary graph-vertex condition
is missing. For every coordinate state `R`, `Fac(I_R)=I_R` makes the
relative-injective wall quotient-closed, so an `E_R`-injective coresolution
stops after one step and `E_R` is hereditary. Dually,
`Sub(P_R)=P_R` gives a one-step `E_R`-projective resolution. Thus every
candidate satisfying either boundary closure condition automatically passes
the corner-amplitude/heredity test. This implication is one-way: a general
hereditary state need not be a Q or S boundary.

| source | case | hereditary states | rank-free hulls | rank-spanning | top-heredity failures | spanning bi-top failures |
|---|---|---:|---:|---:|---:|---:|
| long_approximation_pivot_audit | asymmetric_nakayama | 11 | 10 | 1 | 0 | 0 |
| long_approximation_pivot_audit | commutative_diamond | 70 | 69 | 1 | 0 | 0 |
| long_approximation_pivot_audit | targeted_a3_line | 7 | 7 | 0 | 0 | 0 |
| long_approximation_pivot_audit | targeted_a3_fork | 8 | 8 | 0 | 0 | 0 |
| long_approximation_pivot_audit | targeted_lollipop | 16 | 12 | 2 | 0 | 0 |
| active_defect_corner_exchange_probe | A3_zigzag | 8 | 8 | 0 | 0 | 0 |
| active_defect_corner_exchange_probe | D4_hereditary | 162 | 162 | 0 | 0 | 0 |
| active_defect_corner_exchange_probe | lollipop_r3 | 16 | 12 | 2 | 0 | 0 |
| active_defect_corner_exchange_probe | comm_square | 70 | 69 | 1 | 0 | 0 |
| active_defect_corner_exchange_probe | crossing | 114 | 105 | 7 | 0 | 6 |
| active_defect_corner_exchange_probe | loop_two_exits | 133 | 90 | 30 | 0 | 21 |
| active_defect_corner_exchange_probe | star_tail | 254 | 228 | 26 | 0 | 21 |

For cases with rank-spanning hulls, top boundary types are:

| case | bi | Q only | S only | neither |
|---|---:|---:|---:|---:|
| asymmetric_nakayama | 1 | 0 | 0 | 0 |
| commutative_diamond | 1 | 0 | 0 | 0 |
| targeted_lollipop | 2 | 0 | 0 | 0 |
| lollipop_r3 | 2 | 0 | 0 | 0 |
| comm_square | 1 | 0 | 0 | 0 |
| crossing | 1 | 2 | 2 | 2 |
| loop_two_exits | 9 | 7 | 7 | 7 |
| star_tail | 5 | 7 | 7 | 7 |

## Crossing refutation

The full hull `(F,S)=(8183,8127)`
has hereditary generators `[2833, 3857]` at ranks
`[5, 6]`. Its two unrestricted grounds and top are

```text
U_Q=7953,       U_S=3865,
U_H=U_Q intersect U_S=3857.
```

The top `U_H=3857` is hereditary and realizes the same hull, but
it is neither Q-boundary nor S-boundary. Thus the extra hereditary rank does
not contribute a neutral boundary pair in this hull.

## Source integrity

- `data/op-invariance/long_approximation_pivot_audit.json`: `38f883d16c3a578d3259d951514512a678dddb3db2ea93ae2d65e80fac55ffd0`
- `data/op-invariance/active_defect_corner_exchange_probe.json`: `b42150396d3568e56745a113eb36a9c8794205c5d196383464e5aa05a16c8f37`
