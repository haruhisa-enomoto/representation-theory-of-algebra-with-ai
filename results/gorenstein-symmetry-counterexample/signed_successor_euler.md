# Euler invariants of the signed successor

On 8 December 2026 Codex computed two invariants of the integral signed ARC marks on their ordinary three-block window and its signed two-block quotient. The input consists of the six-vertex path and relation matrices and two finite tensor squares. The projective Euler forms, marked vectors and Serre matrix convention are specified in [the mathematical note](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-125137-the-secondary-euler-pairing-of-the-ordinary-signed-successor.md).

| Window | Secondary pairings at heights 0 through 5, modulo 101 | Cyclic Serre ranks at heights 1 and 2, modulo 3 |
| --- | --- | --- |
| Signed two-block quotient | 31, 100, 95, 37, 79, 41 | 231, 225 |
| Ordinary three-block algebra | 31, 100, 95, 37, 79, 41 | 259, 241 |

The distinct pairings at heights 1 and 2 prevent a fully faithful exact endofunctor from taking the first marked object to the second. The distinct cyclic ranks also distinguish their products with a nonzero Serre eigenvector modulo 3. These computations use the integral form, so the congruences apply over every coefficient field in which the stated integral chart is base-changed.

From the repository root run the following command. The program uses deterministic exact integer inverses and finite-field linear algebra. It checks the inverse in both orientations on the second marked vector on each window and compares both tables with their recorded values.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/signed_successor_euler.py > data/gorenstein-symmetry-counterexample/signed_successor_euler.json
```

The run used CPython 3.12.11, NumPy 2.5.1 and SymPy 1.14.0 on Linux. The output including the version metadata has SHA-256 `752e0cd579fa17bd10d0b257a6e4620b8e264de00e766e596833c89b235019ea`. [Program](../../experiments/gorenstein-symmetry-counterexample/signed_successor_euler.py).

## The quotient by 35 projectives

For the signed two-block window, quotienting by the 35 projectives at the root that are left-orthogonal to the marks gives secondary pairings 16, 21, 77, 81, 98 modulo 101 at heights one through five. The two factor matrices have ranks 3 and 4. The differences of their outer products have rank 12, which increases to 13 on adjoining the differences of the original Serre pairing. A row functional in the output kills all twelve columns and takes value 97 on the additional column. This excludes the marked translation in every admissible quotient by a subcategory of the indicated 35-projective subcategory. [Proof and scope](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-08-144409-admissible-quotients-of-the-signed-window-preserving-the-marked-objects.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/signed_successor_euler.py --admissible-quotients > data/gorenstein-symmetry-counterexample/signed_admissible_quotients.json
```

The output on the versions specified above has SHA-256 `3a35315aaf0a38dbc3d2a48931427d79c61e0df18b458c6cd90c0e2ccdf71bbf`. The exact finite checks and the quotient Gram inverse use the original integral construction.
