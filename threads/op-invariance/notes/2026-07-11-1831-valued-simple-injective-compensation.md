Date: 2026-07-11 18:31 JST
Agent: codex
Type: proof

# Valued simple-injective compensation: the exact A2/B2/G2 factor theorem

## Outcome

The split simple-injective one-point compensation theorem extends exactly to
arbitrary residue division rings, and finite representation type itself leaves
only three factors.

Let `A` be a finite-dimensional representation-finite `k`-algebra, let `M`
be a simple injective right `A`-module, and put

```text
Delta=End_A(M),       d=dim_k Delta,
T=A[M]=[ k  M ].                                           (0.1)
       [ 0  A ]
```

Then

```text
T is representation-finite  <=>  d in {1,2,3}.             (0.2)
```

In the finite cases define

```text
h(1)=3,       h(2)=4,       h(3)=6.                        (0.3)
```

There are exact profile identities

```text
R_Q(T;q)=[h(d)]_q R_Q(A;q),
R_S(T;q)=[h(d)]_q R_S(A;q).                                (0.4)
```

Consequently OP holds for `T` if and only if it holds for `A`.  The dual
theorem holds for a one-point coextension by a simple projective, with the
same three factors.

For `d=1`, this is the committed split `[3]_q` theorem.  The new factors are
the valued `B2` and `G2` compensations `[4]_q` and `[6]_q`.  In particular,
the simplest genuinely purely inseparable source peels are completely safe:
a quadratic residue gives `[4]_q`, a cubic residue gives `[6]_q`, and a
higher-degree residue is incompatible with finite type.

The proof uses the exact direct-sum trace and joint-kernel closure.  It does
not assume that the ground field is perfect or algebraically closed.

## 1. Every mixed module splits into an old module and a rank-two species

A right `T`-module is a triple

```text
Z=(V,X,phi),       phi:V tensor_k M -> X.                  (1.1)
```

Adjunction identifies the structure map with

```text
hat(phi):V -> Hom_A(M,X).                                  (1.2)
```

Because `M` is simple, every nonzero map `M->X` is monic.  Because `M` is
injective, every such map splits.  Hence the trace of `M` in `X` is a direct
summand and one may write

```text
X=M^r direct-sum X_0,       Hom_A(M,X_0)=0.                (1.3)
```

The image of `phi` lies in `M^r`, so (1.1) splits as

```text
(V,X,phi)=(V,M^r,phi) direct-sum iX_0.                    (1.4)
```

The full subcategory of triples `(V,M^r,phi)` is the module category of the
rank-two hereditary species

```text
H_Delta=[ k      Delta ]                                  (1.5)
        [ 0      Delta ],
```

up to the harmless choice of the opposite convention on `Delta`.  Explicitly,
`Hom_A(M,M^r)=Delta^r`, and (1.2) is a `k`-linear map into that right
`Delta`-space.  Thus every indecomposable `T`-module is either an old
indecomposable `iX` or one of the indecomposables of `H_Delta` not already
represented by its old simple `M`.

This is stronger than the general one-point subspace-category description:
injectivity of `M` makes the subspace problem an actual isolated rank-two
component at the level of indecomposable objects.

## 2. The finite-type wall is exact

The valued Cartan matrix of (1.5) has off-diagonal valuations `(d,1)`.  With

```text
C=[ 2  -d ],       D_0=diag(d,1),
  [ -1  2  ]
```

the symmetric matrix `C D_0` has determinant `d(4-d)`.  The hereditary-artin
finite-type theorem therefore says

```text
H_Delta is representation-finite <=> d<=3.              (2.1)
```

The exact source and imperfect-field scope are recorded in
`2026-07-11-1824-radicial-marked-descent-cage.md`, Section 4.  No result from
that note other than the independently cited hereditary-artin classification
is needed here.

By (1.4), if `A` and `H_Delta` are representation-finite, then their finite
union supplies every indecomposable of `T`, so `T` is representation-finite.
Conversely, `mod H_Delta` is a full subcategory of `mod T`, and an infinite
family of its indecomposables remains an infinite family over `T`.  This proves
(0.2).

When `d=2` or `3`, `Delta` is automatically a field: if `Z` is its center,

```text
dim_k Delta=[Z:k] (degree_Z Delta)^2,
```

and the square factor must be one.  Thus the explicit `B2/G2` rank-two
calculations apply with no commutativity assumption omitted.  Their Q-side
new-object states form a chain of `h(d)` states, while their old simple `M`
is an independent Q toggle.  On the S side, the chain has `h(d)` states
starting with the old simple `M`, and the new simple is an independent toggle.

## 3. Exact Q product

Let `s=(k,0,0)` be the new simple injective.  Every new indecomposable other
than `s` has injective adjoint (1.2); otherwise a kernel splits off a copy of
`s`.  Its structure map is also epic onto its old component `M^r`; otherwise
the semisimple cokernel is a direct summand and splits off copies of the old
module `M`.  Hence every genuinely mixed indecomposable `Z` has

```text
coker(phi_Z)=0.                                          (3.1)
```

The exact old-slice trace formula for a one-point extension is therefore

```text
Fac_T(add C) intersect i(mod A)
 =i Fac_A(add C_old)                                     (3.2)
```

for every selected family `C`: mixed modules create no old quotient shadow.

Could old modules change which mixed objects are generated?  A map
`iX -> (V,M^r,phi)` has image in the old component.  It factors through a
finite sum of copies of `M`, because its image is a semisimple module in
`add M`.  In the exact rank-two Q calculation, selecting the old simple `M`
is an independent toggle: adding it never changes the closure among the new
objects.  Therefore no old `X` changes that closure either.

It follows that a Q-closed subcategory of `T` is uniquely a Q-closed old
subcategory together with one of the `h(d)` initial states of the new-object
chain.  The rank is additive, so there is a ranked product

```text
L_Q(T) = L_Q(A) times C_(h(d)),                           (3.3)
```

where `C_h` denotes the `h`-element chain of closed states.  This proves the
first formula in (0.4).

The factorization statement in the preceding paragraph includes maps from
arbitrary direct sums.  Images of all old summands are contained in the
trace supplied by copies of `M`, and the rank-two chain was computed by sums
of all Hom images; no one-generator quotient test is used.

## 4. Exact S product after isolating the free old coordinate

The simple injective `M` is a free coordinate of `L_S(A)`, independently of
its endomorphism division ring.  Here is the direct-sum proof.

Let `D` be S-closed and let `Y in add D`.  For a submodule

```text
N subset Y direct-sum M^r,
```

the intersection `K=N intersect M^r` is a sum of copies of `M`.  It is
injective, hence splits from `N`; a complement embeds into `Y` and belongs to
`add D`.  Thus adjoining `M` preserves S-closure.  Conversely, an embedding
of `M` into a sum of indecomposables different from `M` would split and
contradict Krull--Schmidt.  Hence deleting `M` also preserves S-closure.

Write

```text
L_S^0(A)={D in L_S(A): M notin D}.
```

Then

```text
R_S(A;q)=(1+q) sum_(D in L_S^0(A)) q^|D|.              (4.1)
```

For a genuinely mixed indecomposable `Z=(V,M^r,phi)`, the exact old S-shadow
is its entire old component `M^r`.  Thus selecting any mixed type forces the
single old isomorphism class `M` and no other old object.  Moreover, (3.1)
implies that every map from a mixed object to an old object is zero: such a
map factors through `coker phi_Z`.  Consequently old selected targets cannot
alter the joint-kernel closure among the mixed types.

For each `D in L_S^0(A)`, the choices involving `M` and all mixed types are
exactly the `h(d)` states of the rank-two S chain:

```text
empty,
{M},
{M, first mixed},
...,
{M, all mixed}.                                         (4.2)
```

The new simple `s` is an independent S toggle by the same injective-splitting
argument.  Hence

```text
R_S(T;q)
 =[h(d)]_q (1+q) sum_(D in L_S^0(A)) q^|D|
 =[h(d)]_q R_S(A;q),                                    (4.3)
```

proving the second formula in (0.4).  The joint-kernel statement is exact for
maps to arbitrary direct sums: their components are precisely the maps used
in the rank-two chain and the old maps vanish by (3.1).

## 5. Dual coextension and campaign consequence

Passing to opposite algebras turns a one-point coextension by a simple
projective into a one-point extension by a simple injective.  The endomorphism
division ring has the same `k`-dimension, and vector-space duality exchanges
Q and S.  Thus (0.2)--(0.4) hold verbatim for the dual peel.

This strengthens the source/sink minimal-counterexample cage.  Over an
arbitrary field, not merely an algebraically closed one, a representation-
finite simple-injective source attachment is always one of the three valued
peels

```text
A2: [3]_q,       B2: [4]_q,       G2: [6]_q,             (5.1)
```

and preserves OP exactly.  A minimal OP counterexample therefore cannot have
a source whose attaching module is simple injective, even when its residue
division algebra is nonsplit or purely inseparable.  Dually, it cannot have
the corresponding simple-projective sink.

The result does not address a nonsimple injective attaching module or a hard
nonhereditary `B2/G2` coupling.  Those remain the genuine imperfect-field
boundary described in `2026-07-11-1824-radicial-marked-descent-cage.md`.

## Adversarial audit

1. **Direct sums:** Q uses the full trace and S the full joint kernel.  The
   rank-two `B2/G2` chains themselves contain direct-sum generation steps.
2. **Old/mixed coupling:** the two possible couplings are disposed of
   separately: `coker phi=0` kills mixed-to-old Q shadows and mixed-to-old
   maps; every old-to-mixed image factors through the maximal old contributor
   `M`, whose Q coordinate is certified independent in the rank-two system.
3. **Finite type:** the equivalence (0.2), not only necessity, follows from
   the actual decomposition (1.4) of every module.
4. **Field scope:** `Delta` is not assumed split.  The dimensions `2,3`
   force it to be a field; dimension at least four is excluded by the valued
   finite-type theorem.
5. **No target-strength residue:** (0.4) is a scalar factor theorem proved
   independently of OP for `A`; it is a genuine peel, not a renamed boundary
   identity.

## Proposed ledger changes

1. Upgrade the simple-injective compensation theorem from split residue
   `[3]_q` to the exact valued statement (0.2)--(0.4): the only finite factors
   are `[3]_q,[4]_q,[6]_q`.
2. Add the dual simple-projective coextension theorem.
3. Strengthen the source/sink counterexample cage over arbitrary fields: a
   minimal counterexample cannot have a simple-injective source attachment or
   simple-projective sink attachment, regardless of residue splitting.
4. Keep nonsimple/hard `B2/G2` boundary couplings open; no global OP theorem is
   claimed.
