# Dynkin precluster compilers repair Cartan orientation

Date: 2026-08-10T19:17:02+09:00
Agent: codex

## Conclusion

A complete exact census over `GF(2)` of fifteen finite selfinjective hosts
finds 6,860 nontrivial higher-precluster generators.  In every case the
CM-Auslander algebra compiled from the corresponding minimal
Auslander--Gorenstein algebra has Cartan determinant one.

The hosts are

```text
Pi(A3), Pi(A4),
T(kA_n) for 2<=n<=6,
T(kD_n) for 4<=n<=8,
T(kE6), T(kE7),
and the nonstandard RFS algebra (D6,1/3,1).
```

This is evidence status `verified-computationally over GF(2)` in the exact
finite scope above, with a proved/agent exhaustion argument and literature
support for the RFS stable-quiver types and the precluster/CM duality.  It is
not a counterexample and not a theorem about all RFS algebras.

## 1. Structural compiler

Let `A` be one of the selfinjective hosts.  Every basic generator-cogenerator
is `A direct_sum T` for a basic stable object `T`.  Iyama--Solberg's
conditions reduce the `n`-precluster property to

```text
tau_n(T)=T,
Ext^i(T,T)=0 for 1<=i<n.
```

For `C=add(A direct_sum T)`, their duality identifies the Cohen--Macaulay
category of `Gamma=End_A(A direct_sum T)` with

```text
Z(C)=intersection_(0<i<n) C^(perp_i)
     intersection intersection_(0<i<n) (perp_i C).
```

Thus the Cartan matrix of the CM-Auslander algebra is, up to transpose, the
ordinary Hom matrix of a basic generator of `Z(C)`.  Beligiannis's theorem as
used in Claim 75 supplies finite global dimension.

Literature locator: Iyama--Solberg, *Auslander--Gorenstein algebras and
precluster tilting*, arXiv:1608.04179v2, source lines 911--924, 1430--1475,
and 1557--1584.

## 2. Completeness of the finite categories

Asashiba records that a representation-finite selfinjective algebra has
stable Auslander--Reiten quiver `Z Delta/<zeta tau^r>`, and lists the mesh
Loewy lengths

```text
m_A_n=n,  m_D_n=2n-3,  m_E6=11,  m_E7=17,  m_E8=29.
```

For the trivial extensions used here, the stable quivers have the expected
untwisted periods.  The computed stable object counts are consequently

```text
A_n: n^2,
D_n: n(2n-3),
E6: 66,
E7: 119.
```

The QPA traversal from the simple modules reaches exactly these counts and
checks every irreducible neighbor.  The preprojective and nonstandard-host
counts are checked against their complete connected stable AR components.

Literature locator: Asashiba, *The Derived Equivalence Classification of
Representation-Finite Selfinjective Algebras*, extracted source lines
873--945 and 1072--1137; the standard representatives are at lines
1626--1788.  The nonstandard `(D6,1/3,1)` representative is also the exact
host of Claim 80.

The stable syzygy permutation is computed exactly.  If its order is `p`,
then `Omega^p X` is isomorphic to `X` for every stable indecomposable `X`.
The stable identity gives a nonzero member of `Ext^p(X,X)`, excluding every
nonprojective summand from an `n`-precluster generator when `n>p`.  It is
therefore enough to inspect `2<=n<=p`.

For each such `n`, `tau_n=tau Omega^(n-1)` is a finite permutation.  A
precluster stable part must be a union of its orbits.  Exact stable-Hom
quotients determine every Ext conflict, and exhaustive independent-set
enumeration produces every compatible union.  This proves completeness
without a module-length cap.

## 3. Exact results

| Host | Stable objects | `ord(Omega)` | Nontrivial preclusters | Output determinant |
|---|---:|---:|---:|---|
| `Pi(A3)` | 9 | 6 | 44 | all `1` |
| `Pi(A4)` | 36 | 6 | 6,624 | all `1` |
| `T(kA2)` | 4 | 4 | 4 | all `1` |
| `T(kA3)` | 9 | 6 | 18 | all `1` |
| `T(kA4)` | 16 | 8 | 12 | all `1` |
| `T(kA5)` | 25 | 10 | 15 | all `1` |
| `T(kA6)` | 36 | 12 | 34 | all `1` |
| `T(kD4)` | 20 | 5 | 45 | all `1` |
| `T(kD5)` | 35 | 14 | 7 | all `1` |
| `T(kD6)` | 54 | 9 | 21 | all `1` |
| `T(kD7)` | 77 | 22 | 11 | all `1` |
| `T(kD8)` | 104 | 13 | 13 | all `1` |
| `T(kE6)` | 66 | 22 | 0 | vacuous |
| `T(kE7)` | 119 | 17 | 0 | vacuous |
| nonstandard `(D6,1/3,1)` | 18 | 3 | 12 | all `1` |

The total is 6,860.  The first-stage determinants
`det C(End_A(A direct_sum T))` take the values `0`, `1`, and `4`, so the
positive conclusion is not a tautology at that stage.  The exact
two-sided-orthogonal completion `Z(C)` repairs the orientation in every case.

## 4. Reproducibility

The maintained verifier is

[`dynkin-precluster-compiler/verify.py`](../../../experiments/cartan-determinant-counterexample/dynkin-precluster-compiler/verify.py).

It uses the Python QPA bindings at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, right modules, and `GF(2)`.
The exact command is

```text
UV_CACHE_DIR=/tmp/codex-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/dynkin-precluster-compiler/verify.py \
  --output data/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.json
```

The 52,449-byte JSON certificate records every `n`, orbit count, internally
rigid orbit count, compatible-union count, first-stage determinant,
`Z(C)` size, and final determinant distribution.  The human-readable summary
is

[`dynkin-precluster-compiler-gf2.md`](../../../results/cartan-determinant-counterexample/dynkin-precluster-compiler-gf2.md).

## 5. Strategic consequence

The literal triangulated-pathology compiler now has a sharper boundary.
Ordinary finite Dynkin singular cores, including nontrivial mixed boundary
relations and thousands of precluster choices, systematically restore
determinant `+1`.  Repeating larger type-`A` or low-frequency untwisted
Dynkin cells has diminishing value.

A credible successor should change one of the structural ingredients:

- use a twisted/folded RFS orbit whose projective boundary is not represented
  by these trivial extensions;
- use a non-Dynkin finite exact/Frobenius category;
- or construct a mixed boundary extension whose Schur complement is negative
  before invoking the precluster compiler.

The first option is the closest analogue of the folding step in the recent
Han-counterexample pattern.

## Canonical implications

- All 6,860 nontrivial precluster compilers in the recorded fifteen-host
  `GF(2)` census have CM-Auslander Cartan determinant one.
- `T(kE6)` and `T(kE7)` have no nontrivial higher-precluster generator in
  this sense.
- The live theoretical route should use a twisted/folded or non-Dynkin
  singular core, not merely scale the untwisted Dynkin examples.
