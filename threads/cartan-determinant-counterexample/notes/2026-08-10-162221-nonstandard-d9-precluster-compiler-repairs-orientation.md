# The complete nonstandard `D9` precluster compiler repairs orientation

Date: 2026-08-10T16:22:21+09:00

Agent: codex

## Status

Proved/literature for the precluster-to-minimal-Auslander--Gorenstein
correspondence and the Cohen--Macaulay duality.  Verified-computationally over
`GF(2)` for the stable syzygy permutation, extension orthogonality, complete
finite precluster classification, `Z(C)` categories, and Hom determinants.
The periodic exhaustion argument is proved/agent.  No Cartan counterexample
is obtained.

## 1. Structurally guaranteeing Gorensteinness first

Claim 91 showed that none of the eighty negative pair endomorphism rings in
the nonstandard `(D9,1/3,1)` host is Iwanaga--Gorenstein.  The natural reversal
is to begin with a generator whose endomorphism ring is Gorenstein by theorem.

Iyama--Solberg define an `n`-precluster tilting subcategory `C=add M` by four
conditions: it is a functorially finite generator-cogenerator, it is closed
under `tau_n` and its inverse, and

```text
Ext^i(C,C)=0 for 0<i<n.
```

For such `M`, `Gamma=End_A(M)` is an `n`-minimal
Auslander--Gorenstein algebra.  See Iyama--Solberg,
*Auslander--Gorenstein algebras and precluster tilting*,
arXiv:1608.04179v2, source lines 911--924 and 1430--1475.

The same paper defines

```text
Z(C) = intersection_(0<i<n) C^(perp_i)
       intersection intersection_(0<i<n) (perp_i C)
```

and proves a duality

```text
Hom_A(-,M): Z(C) -> CM Gamma.
```

See source lines 1557--1584.  Consequently, when the host is
representation-finite, the complete CM category of `Gamma` can be computed
inside the already finite module category of the host.

## 2. Exhaustive precluster classification in nonstandard `D9`

Let `A` be Asashiba's characteristic-two nonstandard RFS algebra of type
`(D9,1/3,1)`.  It has three projectives and 45 stable indecomposable modules.
For a selfinjective host, a generator-cogenerator is `A direct_sum T`; the
precluster conditions on its nonprojective part are exactly

```text
tau_n(T)=T,
Ext^i(T,T)=0 for 1<=i<n.
```

The verifier computes the stable syzygy permutation and finds exact order
ten.  It then partitions the 45 vertices into `tau_n=tau Omega^(n-1)` orbits,
rejects an orbit if it has an internal extension in the required range, and
enumerates compatible unions of the survivors.  For `2<=n<=10` the result is

| `n` | `tau_n` orbits | Internally rigid | Precluster unions including empty |
|---:|---:|---:|---:|
| 2 | 8 | 0 | 1 |
| 3 | 9 | 0 | 1 |
| 4 | 40 | 5 | 6 |
| 5 | 9 | 0 | 1 |
| 6 | 8 | 0 | 1 |
| 7 | 9 | 0 | 1 |
| 8 | 8 | 0 | 1 |
| 9 | 45 | 0 | 1 |
| 10 | 8 | 0 | 1 |

The five nonempty possibilities for `n=4` are mutually incompatible
singletons at mesh vertices

```text
0, 9, 18, 27, 36.
```

They form one translation orbit.  There is no untested larger `n`: for every
nonprojective indecomposable `X`, `Omega^10 X` is isomorphic to `X`, so
`Ext^10(X,X)` contains its stable identity.  The precluster vanishing range
therefore excludes every nonprojective summand once `n>=11`.

The empty nonprojective choice gives the original selfinjective algebra and
its classical determinant-one Auslander algebra.  The `n=1` case produces
minimal Auslander--Gorenstein dimension at most two, which is already excluded
as a nontrivial CM-Auslander counterexample input by Claim 75.

## 3. Exact CM-Auslander determinants

For each of the five nontrivial `4`-precluster generators `M`, the verifier
first computes

```text
det C(End_A(M))=0.
```

This singular first-stage orientation is not itself the target.  The
Iyama--Solberg category `Z(add M)` has twelve indecomposable objects: the three
projectives and nine stable modules.  Under their duality, its Hom matrix is,
up to transpose, the Cartan matrix of the CM-Auslander algebra of
`Gamma=End_A(M)`.  Direct exact Hom computation gives

```text
det Hom_A(Z(add M),Z(add M))=1
```

for all five translates.  Claim 75 supplies finite global dimension of this
CM-Auslander algebra.  Therefore every structurally Gorenstein precluster
candidate in this host repairs orientation at the final stage.

## 4. Reproducibility

The expanded maintained verifier is

[`rfs-d9-nonstandard-negative-pair-screen/verify.py`](../../../experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py).

The exact command was

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d9-nonstandard-negative-pair-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.json
```

It completed successfully with QPA port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  The output schema is
`nonstandard-rfs-d9-negative-screen-v4`; all five `Z(C)` object lists and
determinants are retained there.  The human-readable result is

[`nonstandard-rfs-d9-negative-pair-screen-gf2.md`](../../../results/cartan-determinant-counterexample/nonstandard-rfs-d9-negative-pair-screen-gf2.md).

## 5. Strategic consequence

The precluster compiler is still conceptually stronger than an arbitrary
negative-endomorphism search: Gorensteinness and the full CM category are
theoretical rather than guessed.  In this nonstandard finite RFS host,
however, higher rigidity leaves only one translation orbit and its
CM-Auslander determinant is positive.

A successor should carry this compiler to a non-RFS finite exact category or
to a mixed-precluster construction whose `Z(C)` category is not a positive
Dynkin mesh sector.  Enlarging arbitrary D9 subsets is now dominated by this
complete structurally Gorenstein classification.

## Canonical implications

- The nonstandard `(D9,1/3,1)` host has exactly five nontrivial higher
  precluster generators, all `4`-precluster singletons in one translation
  orbit.
- Their minimal Auslander--Gorenstein endomorphism rings have Cartan
  determinant zero, while all five CM-Auslander algebras have Cartan
  determinant one.
- No nontrivial `n`-precluster generator is missed at larger `n`, by exact
  syzygy period ten.
