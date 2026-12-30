# Valid APR boundary and PDS braid certificate (five-point incidence algebra)

Date: 2026-07-12

## Run

- Script: `experiments/incidence-op/n5_apr_boundary_braid_certificate.py`
- Command: `bash tools/uv-run python experiments/incidence-op/n5_apr_boundary_braid_certificate.py`
- Source: `data/incidence-op/finite_d_bruhat_interval_battery.json`
- Conventions: GF(2); module indices are zero-based in JSON; reflection letters are one-based; PDS means the lexicographically first reduced support for each Bruhat element.

## Certified output

For the incidence algebra of the poset with covers `01,02,03,04,13,23`, QPA finds 18 indecomposables. The simple projective is module 4, and

`dim Hom(TrD(S),P_i) = (0, 0, 0, 0, 0)`, `dim TrD(S) = (1, 1, 1, 1, 0)`.

Thus this is a valid APR step. In the canonical type-D5 root embedding:

- old word: `134532154325435423`;
- old module order: `(4, 3, 1, 2, 13, 0, 8, 10, 11, 17, 12, 15, 16, 14, 6, 7, 9, 5)`;
- target word: `345321543254354232`;
- target module order: `(3, 1, 2, 13, 0, 4, 10, 11, 17, 12, 15, 16, 14, 6, 7, 9, 5, 8)`.

Writing the old word as `omega=s_1 v`, the unique simple root satisfying `v(alpha_j)=alpha_1` is `j=2`; hence `omega=v s_2`. The target roots satisfy `root(FX)=s_1 root(X)` off the exceptional object and `root(E)=alpha_1`.

The 16 recorded commutation/three-braid moves carry the old word to the target word. At each move, the PDS support changes only on the braid positions by the standard rank-preserving local map. Literal cyclic rotation of support bits fails: its symmetric difference from target PDS supports is 1488.

The target Hom-word PDS supports equal quotient-closed deletion sets statewise. The reversed word `232453452345123543` in reversed module order equals submodule-closed deletion sets statewise.

## Boundary test

The proposed statewise identity is false:

- transported old quotient boundary avoiding `S`: 768 sets;
- target submodule-closed sets avoiding `E`: 768 sets;
- symmetric difference: 1440 (intersection 48);
- witness mask 10, i.e. target modules `{1, 3}`, lies only in the submodule-closed family.

No coordinate permutation repairs the identity: some one-coordinate rank signatures on the boundary have no signature match in the submodule family.

The graded identity nevertheless holds exactly, with common profile

`[1, 4, 11, 23, 39, 58, 76, 90, 97, 95, 85, 69, 51, 34, 20, 10, 4, 1, 0]`

and polynomial

`1 + 4q + 11q^2 + 23q^3 + 39q^4 + 58q^5 + 76q^6 + 90q^7 + 97q^8 + 95q^9 + 85q^10 + 69q^11 + 51q^12 + 34q^13 + 20q^14 + 10q^15 + 4q^16 + q^17`.

Since `S` is a free quotient coordinate on the old side and `E` is a free submodule coordinate on the target side, this also gives equality of the full old quotient-closed and target submodule-closed rank profiles for this APR step.

All assertions passed.
