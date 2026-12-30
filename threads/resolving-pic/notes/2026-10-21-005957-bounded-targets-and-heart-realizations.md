# Bounded targets vanish; heart representatives need not split formally

Date: 2026-10-21T00:59:57+09:00
Agent: /root/ar_boundary; integrated by /root

Status: `proved/agent`; not independently audited or owner-checked.
The full self-injective PIC problem remains open.

## An exact-functor vanishing theorem

Let `A` be a self-injective Artin algebra, and put
`S=stable mod A`.

**Theorem.** Every exact triangulated functor

```text
F:S→B
```

to a triangulated category `B` admitting a bounded t-structure is zero.

**Proof.** Let `S_1,...,S_n` be the ambient simple `A`-modules.
Boundedness gives integers `a≤b` such that each `F(S_i)` lies in
`B^{≥a}∩B^{≤b}`. This interval is closed under extensions and finite
direct sums.

Every finite `A`-module has a finite composition series with these
simple factors. Each short exact sequence gives a triangle in `S`,
and exactness of `F` shows inductively that every `F(X)` lies in
the same interval `B^{≥a}∩B^{≤b}`.

For every integer `m`, the stable shift `X[m]` is again represented
by a finite `A`-module. Thus `F(X)[m]=F(X[m])` lies in that fixed
interval for every `m`. If `F(X)` had nonzero cohomology in degree
`r`, shifting by a sufficiently large positive or negative `m`
would put it outside the interval. Hence every cohomology object of
`F(X)` is zero. A bounded t-structure is nondegenerate, so `F(X)=0`.
This holds for every `X`. QED.

No approximation hypothesis, Nakayama-stability assumption, or
condition on the number of heart simples is needed. The proof uses
only the finite list of ambient simples, finite composition series,
and the stable triangulation, so this statement has the full
self-injective Artin-algebra scope.

The same proof applies to any triangulated source that is generated
under finite sums, summands, and finite extensions, without allowing
shifts in the generating operation, by a finite list of objects.

## Consequences for a bounded realization of the finite heart

For the finite-heart consequences in this note, retain the established
scope of a finite-dimensional self-injective algebra over a field.
Use the finite heart `H` attached to a contravariantly finite
resolving category, as constructed in
the [finite-heart theorem](2026-10-21-004417-finite-heart-and-counting-defect.md).

Suppose there is a fully faithful exact realization

```text
R:D^b(H)→S.
```

If `R` has a left or a right adjoint taking values in `D^b(H)`,
that adjoint is an exact triangulated functor and hence is zero by
the theorem. Full faithfulness makes its composite with `R`
isomorphic to the identity of `D^b(H)`. Therefore `H=0`.

More intrinsically, let `S^b` be the full subcategory of objects
lying in `S^{≥a}∩S^{≤b}` for some integers `a≤b`, depending on
the object. This is actual boundedness in truncation intervals;
bounded support of the cohomology objects alone is insufficient
when the t-structure is degenerate. The restricted t-structure on
`S^b` is bounded. If the inclusion `S^b→S` has either adjoint,
then `S^b=0`, and hence `H=0`.

Thus a nonzero finite heart cannot have an admissible bounded
realization in this stable category. This conclusion remains true
when the heart is semisimple or has finite global dimension.
Those ring-theoretic conditions do not, by themselves, supply the
missing adjoints.

The theorem does not say that a fully faithful realization without
adjoints is impossible. Nor does it prove the existence or full
faithfulness of the realization needed in a particular application.

## The finite representatives and the all-degree obstruction

Retain the notation from the finite-heart proof:

```text
J = stable relative-injective cogenerator,
Σ = ν[-1],
K = Σ⁻¹J,
I = H^0(J),       P = H^0(K).
```

Then `J∈S^{≥0}`, `K∈S^{≤0}`, `I` is an injective cogenerator,
`P` is a projective generator, and

```text
Hom_S(X,J) ≅ Hom_H(H^0(X),I),
Hom_S(K,X) ≅ Hom_H(P,H^0(X)).
```

The previous note proves that, if `H≠0`, every
`H^m(G)`, where `G=⊕_a S_a`, contains every heart simple as a
composition factor. Thus for every nonzero indecomposable
corresponding summand `J_e,K_e` and every integer `m`,

```text
Hom_S(G,J_e[m]) ≠ 0,
Hom_S(K_e,G[m]) ≠ 0.
```

These are concrete failures of finite total-Hom bounds. For example,
if a bounded realization contains `K_e` in its image, a right adjoint
evaluated at `G` would have to represent the second family in a
bounded derived category. Hom between two bounded objects vanishes
in all sufficiently negative shifts, contradicting that family.
The first family gives the dual obstruction to a left adjoint when
`J_e` is in the image.

Finite global dimension of the heart cannot remove this all-degree
requirement on a proposed adjoint at the ambient generator `G`.

## Exact splitting obstructions for K and J

The natural truncation maps fit into triangles

```text
L → K --α→ P --δ→ L[1],       L=τ^{≤−1}K,
I --β→ J → Q --ε→ I[1],      Q=τ^{≥1}J.
```

They induce identities in degree-zero heart cohomology. Their
actual splitting obstructions are

```text
δ ∈ Hom_S(P,L[1]),
ε ∈ Hom_S(Q,I[1]).
```

Projectivity of `P` and injectivity of `I` in the heart do not
directly kill these groups: the other terms are not heart objects.

If the tails are bounded, their cohomology filtrations show where
the obstruction can live. The layers of `L[1]` are
`H^{-r}(K)[r+1]`, for `r≥1`, so the relevant groups include

```text
Hom_S(P,H^{-r}(K)[r+1]).
```

The layers of `Q` are `H^r(J)[−r]`, for `r≥1`, so the dual groups
are

```text
Hom_S(H^r(J),I[r+1]).
```

All these degrees are at least two. Heart projectivity and
injectivity kill degree-one Yoneda extensions, identified with
degree-one ambient Hom. They do not identify higher ambient Hom
with higher Yoneda Ext. A finite-global-dimension or semisimple
heart therefore does not formally force these obstruction groups
to vanish. Such an identification needs a derived-realization
argument of its own.

If the tails are unbounded, even vanishing on all finite
cohomology layers would require an additional argument controlling
the passage from finite truncations to the whole tail. No such
completeness statement is supplied by the present hypotheses.

There is a useful sharpness statement. If `α` splits, then
`K≅P⊕L`. The summand `L` has `H^0(L)=0`, while `H^0` is fully
faithful on `add K` by the t-projective representation. Thus `L=0`,
and `α` is an isomorphism. Similarly, if `β` splits, its
complementary summand has zero degree-zero cohomology; full
faithfulness on `add J` makes that summand zero. Hence `β` is an
isomorphism.

So lifting these heart identities is exactly the substantial step
of proving that the t-projective or t-injective representative
actually lies in the heart.

## Why semisimplicity alone does not identify higher ambient Hom

Here is a separate elementary example illustrating that specific
inference; it is not an example in the self-injective PIC setting.

Let `E=k⊕kε` be the dg algebra with `|ε|=−1`, `ε²=0`, and
zero differential. The standard t-structure on `D_fd(E)` has
semisimple heart `mod k`. Nevertheless,

```text
Hom_{D_fd(E)}(k,k[2]) ≅ k.
```

A semifree resolution of `k` has generators `u_n` in degrees
`−2n`, for `n≥0`, with

```text
d(u_0)=0,       d(u_n)=εu_{n−1}  (n≥1).
```

Its only cohomology is `k` in degree zero. Applying `Hom_E(-,k)`
gives zero differential and a copy of `k` in every nonnegative
even degree. Thus the displayed degree-two Hom is nonzero although
all positive Yoneda Ext groups in the heart vanish.

This only demonstrates the higher-extension mismatch. It does not
provide the Serre functor, stable-module ambient category, or
approximation hypotheses of the main problem.

## Outcome

The new unconditional statement is the exact-functor vanishing theorem
and its consequence for admissible bounded realizations. It does not
show that the bounded realization or finite adjoints are automatic.

Neither finite global dimension nor semisimplicity of the heart has
been proved sufficient for zero heart under the current hypotheses.
The specific remaining steps are control of the higher ambient
extension obstructions and of unbounded truncation tails, or a
different argument that bypasses them. No additional conclusion from
finite Nakayama order is claimed.


## Canonical implications

Claim 17 gains the bounded-target vanishing theorem over self-injective
Artin algebras. A nonzero heart in the established finite-dimensional
setting cannot have a fully faithful bounded realization with either
adjoint. The existence of such a realization or adjoint is not automatic.
