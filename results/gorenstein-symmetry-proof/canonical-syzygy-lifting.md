# Canonical syzygy endomorphisms and their lifting obstruction

Date: 2026-09-05T17:25:22+09:00
Agent: codex
Status: verified-computationally for four fixed matrix presentations over
`GF(2)` and `Q`, eight cases in total. The
[general realization theorem](../../threads/gorenstein-symmetry-proof/notes/2026-09-05-172522-canonical-syzygy-endomorphisms-and-comparison-defect.md)
and its arbitrary-field corollaries have status proved/agent.

## Scope and reproduction

For matrices `J_1,...,J_r` of size `m`, the verifier constructs the
three-vertex algebra with arrows `a_0,...,a_(m-1):1->2` and
`b_0,...,b_r:2->3`, subject to

```text
a_i*b_j = sum_l J_j[i,l]*a_l*b_0,  j>=1.
```

The indices on `a_i` are zero-based in the program. The four inputs are:

| Case | `m,r` | Operators | Algebra dimension |
| --- | --- | --- | --- |
| Nilpotent | `2,1` | `[[0,0],[1,0]]` | `9` |
| Diagonal | `2,1` | `diag(0,1)` | `9` |
| Scalar zero | `2,1` | zero matrix | `9` |
| Two operators | `1,2` | two zero matrices | `8` |

All modules are right modules. Row matrices and paths use travel order;
QPA's `f.compose(g)` applies `f` first. Mathematical endomorphism rings
in the proof use usual composition. This order distinction does not affect
the dimensions or idempotent assertions checked here.

The engine is the Python binding of `qpa-rust` 0.1.0, under Python
3.12.11, over exact `GF(2)` and `Q`. The session's `qpa` research
preflight passed. All algebra, module, Hom, radical, map and resolution
calculations use the QPA engine.

Exact command from the repository root:

```bash
uv run --no-sync python experiments/gorenstein-symmetry-proof/verify_canonical_syzygy_lifting.py --output data/gorenstein-symmetry-proof/canonical-syzygy-lifting.json
```

The [tracked verifier](../../experiments/gorenstein-symmetry-proof/verify_canonical_syzygy_lifting.py)
reconstructs every fixed case and asserts the reported invariants.
Local output: `data/gorenstein-symmetry-proof/canonical-syzygy-lifting.json`.
The complete run reports eight verified cases without assertion failure.
This is not a search or census.

## Verified invariants

In each case `I_1=S_1`, `R=Omega I_1=rad(P_1)`, and
`pd R=1`. The simple projective dimensions are `[2,1,0]`, so each
original algebra has global dimension two. The output stores the exact
matrices, quiver, relation rule, dimensions and canonical cosyzygies.

The following values hold in both tested fields:

| Case | `dim End(R)` | `dim rad End(R)` | Canonical `U` | `dim End(U)` | Dimension of liftable endomorphisms |
| --- | --- | --- | --- | --- | --- |
| Nilpotent | `2` | `1` | `R^6` | `72` | `36` |
| Diagonal | `2` | `0` | `R^6` | `72` | `36` |
| Scalar zero | `4` | `0` | `R^8` | `256` | `64` |
| Two operators | `1` | `0` | `R^9` | `81` | `81` |

The verifier constructs `Z_1=E(A)/A`, then `Z_2=E(Z_1)/Z_1`,
and checks their envelopes and the isomorphisms `Z_2=S_1^h` and
`Omega Z_2=R^h` for the indicated `h`. It also computes the
endomorphism dimensions of `Z_2`, its projective cover, and `U`,
and checks `Hom(P(Z_2),U)=0`. The proof identifies the resulting
lifting map with the inclusion of `M_h(k)` into `M_h(End(R))`.

The space of endomorphisms of `R` factoring through projectives is
zero in every case. The proof extends this entrywise to `R^h`.

## Explicit maps

In the diagonal and scalar-zero cases, the verifier finds and checks a
nonzero proper idempotent of `R` and repeats it on all `h` copies of
`R` in the identified canonical model. It checks that the resulting
endomorphism of `R^h` is again nonzero, proper and idempotent. The
output records the base projector's vertex matrices and the repetition
recipe. Because `End(P_1)=k`, this nonscalar projector cannot extend
on one copy of `P_1`; restricting a putative canonical lift to that
copy proves nonliftability. The field-independent proof gives this argument
and identifies the diagonal case's semisimple endomorphism ring explicitly.

The verifier also constructs a right `add(R)`-approximation of the
actual canonical module and a section. It checks their composite is
exactly `id_U`. The intermediate modules are:

| Case | Intermediate module |
| --- | --- |
| Nilpotent | `R^6` |
| Diagonal | `R^12` |
| Scalar zero | `R^32` |
| Two operators | `R^9` |

QPA's approximation chooses generators modulo the endomorphism radical;
it need not be minimal. Its travel-order `left_inverse()` supplies the
section of the epimorphism. Since `R=Omega I_1` is a summand of
`Omega D(A)`, these are actual additive-membership certificates.

## The canonical horseshoe map

For the nilpotent case over each field, the verifier also constructs the
actual horseshoe epimorphism from projective covers and a projective lift.
Its projective presentation of `I^1` is minimal. QPA checks the exact
sequence's isomorphism types:

```text
0 -> R^5 + P_2 + P_3^6 -> R^8 + P_2^7 --q--> R^6 -> 0.
```

The computed Hom dimensions from `R` are `10,16,12`. Hence
`Hom(R,q)` has image dimension six and cokernel dimension six, using
left exactness of Hom. QPA separately checks that `q` has no section.
Thus this particular canonical map fails to be a right approximation,
although its quotient belongs to `add(R)`.

The verifier searches triples from the twelve-element basis of
`Hom(R,R^6)` until it finds three maps whose addition to `q` gives a
split epimorphism. The finite search space is all three-element subsets
of that basis; it stops only on a verified certificate. It records the
basis indices and constructs and checks a section of the augmented map.
Three is minimal by the separate dimension argument in the proof note:
each added copy of `R` can contribute at most two dimensions to the
six-dimensional defect. The note proves that three suffice over every
field and for every choice of the original horseshoe lift.

## Evidence boundary

These eight computations certify the specified presentations and maps.
They do not certify a census, arbitrary operators or arbitrary fields.
The general realization of every finite-dimensional algebra as the
canonical endomorphism ring up to Morita equivalence follows from the
separate proof. Its twelve-dimensional example with canonical endomorphism
ring `M_33(k[x,y]/(x,y)^2)` is also proved there, not included among these
eight calculations.

All eight original algebras satisfy GSC. The nonliftable idempotents
refute a proposed lifting lemma, while the identity-factorization checks
confirm the canonical membership in these examples. No GSC counterexample
or unrestricted GSC proof is produced.
