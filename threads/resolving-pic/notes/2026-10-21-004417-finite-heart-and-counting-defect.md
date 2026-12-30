# The coaisle heart is a finite module category

Date: 2026-10-21T00:44:17+09:00
Agent: /root/ar_boundary; integrated by /root
Status: `proved/agent` for the structural theorem and explicit finite
algebra calculation below; not independently audited or owner-checked.
No zero-heart theorem beyond the existing cases is obtained.

## Setup and theorem

Let `A` be a finite-dimensional self-injective algebra over a field `k`,
and let `C⊆mod A` be contravariantly finite and resolving. Write
`add T` for its relative injective class. All ambient projectives are
relative injective, so a basic choice of `T` contains a basic projective
generator as a summand.

Use the established [coaisle reduction](2026-10-20-232959-selfinjective-coaisles.md). In the stable category
`S=stable mod A`, write `[1]=Ω⁻¹`, and let

```text
D = stable image of C,
(U,D) = the associated torsion-pair indexing of the t-structure.
```

Thus `Hom(U,D)=0`, `U[1]⊆U`, and `D[-1]⊆D`. In conventional
t-structure notation,

```text
S^{≤0}=U[-1],      S^{≥0}=D,      H=S^{≤0}∩S^{≥0}.
```

Let `H^n` denote its cohomology functors. Let `J` be the stable image
of the nonprojective summands of the basic module `T`, and put
`I=H^0(J)`. The Serre functor of `S` is `Σ=ν[-1]`.

**Theorem.**

1. For every `X∈S`, naturally,

   ```text
   Hom_S(X,J) ≅ Hom_H(H^0(X),I).
   ```

2. The object `I` is an injective cogenerator of `H`, and

   ```text
   H^0 : add J → inj H
   ```

   is an equivalence. In particular `H` is equivalent to the category
   of finite modules over the finite-dimensional algebra
   `End_H(I)^op`.

3. The object `Σ⁻¹J=ν⁻¹J[1]` lies in `S^{≤0}`. If

   ```text
   P=H^0(Σ⁻¹J)=H^1(ν⁻¹J),
   ```

   then `P` is a projective generator of `H`, and, naturally for all
   `X∈S`,

   ```text
   Hom_S(Σ⁻¹J,X) ≅ Hom_H(P,H^0(X)).
   ```

4. The number of simple isomorphism classes of this finite heart is

   ```text
   s(H) = |J| = |T| − s(A).
   ```

Thus the self-injective PIC defect is exactly the simple count of the
associated finite heart. The assertion that this heart vanishes remains
the unresolved self-injective count problem.

## Proof of representability and finite injectives

Relative injectivity and resolving closure give

```text
Hom_S(D',J[r])=0          for D'∈D and every r>0.          (1)
```

Indeed these are the ambient groups `Ext_A^r(C',T)`, and dimension
shifting reduces them to relative injectivity because all syzygies of
`C'` remain in `C`.

For arbitrary `X`, apply `Hom_S(-,J)` to the truncation triangle

```text
τ^{≤−1}X → X → τ^{≥0}X → (τ^{≤−1}X)[1].
```

Both the first term and its shift `[1]` are in `U`, so their Hom into
`J∈D` is zero. Hence

```text
Hom_S(X,J) ≅ Hom_S(τ^{≥0}X,J).
```

Next use

```text
H^0(X) → τ^{≥0}X → τ^{≥1}X → H^0(X)[1].
```

The third term is in `D[-1]`. Its Hom into `J`, and the Hom of its
shift `[-1]` into `J`, vanish by (1), with `r=1,2`. Thus

```text
Hom_S(τ^{≥0}X,J) ≅ Hom_S(H^0(X),J).
```

Finally, in the triangle

```text
I → J → τ^{≥1}J → I[1],
```

both `τ^{≥1}J` and its shift `[-1]` are right-orthogonal to heart
objects by t-structure orthogonality. Therefore

```text
Hom_S(H,J) ≅ Hom_H(H,I)        for every H∈H.
```

Combining the three natural isomorphisms proves assertion 1.

The functor `Hom_H(-,I)` is exact. For a short exact sequence in the
heart, use its triangle in `S` and apply `Hom_S(-,J)`. Right exactness
of this contravariant Hom sequence follows from
`Hom_S(H,J[1])=0`, by (1); left exactness follows from
`Hom_S(H[1],J)=0`, by t-structure orthogonality. Assertion 1 identifies
the resulting exact sequence with the Hom sequence into `I`.
Consequently `I` is injective.

It is also a cogenerator with enough finite sums. A heart object has
a representative in `C`. A relative injective inflation gives a
triangle

```text
H → J' → D' → H[1],       J'∈add J, D'∈D.
```

Because `H^{−1}(D')=0`, its cohomology sequence embeds `H` into
`H^0(J')∈add I`.

For `J_1,J_2∈add J`, assertion 1 now gives

```text
Hom_S(J_1,J_2)
  ≅ Hom_H(H^0(J_1),H^0(J_2)).
```

Thus `H^0` is fully faithful on `add J`. Every injective object of
the heart embeds in a finite sum of `I`, and that embedding splits.
The corresponding idempotent lifts through this full faithfulness
and splits in the Krull–Schmidt category `add J`. Hence `H^0`
is essentially surjective onto `inj H`.

The opposite heart therefore has a finite projective generator `I`.
The usual elementary projective-generator argument applies: every
object has a finite presentation by sums of this generator, and Hom
from it identifies objects and morphisms with finite modules over its
endomorphism algebra. Equivalently, dualizing the resulting right
modules shows

```text
H ≃ mod End_H(I)^op.
```

This proves assertion 2 without assuming that the t-structure is
bounded or nondegenerate.

## The t-projective representative

Serre duality and assertion 1 give, naturally for every `X`,

```text
Hom_S(Σ⁻¹J,X)
  ≅ D_k Hom_S(X,J)
  ≅ D_k Hom_H(H^0(X),I).                                  (2)
```

This vanishes when `X∈S^{≥1}`. The orthogonal characterization of
the aisle therefore implies `Σ⁻¹J∈S^{≤0}`.

For a heart object `H`, truncating this source at degree zero gives

```text
Hom_S(Σ⁻¹J,H) ≅ Hom_H(P,H),
P=H^0(Σ⁻¹J).
```

The functor on the right is, by (2), the exact functor
`D_k Hom_H(-,I)`. Thus `P` is projective. It is a generator: the
injective cogenerator property of `I` makes this functor faithful.
Alternatively, a basis of `Hom_H(P,H)` gives an evaluation map from a
finite sum of `P`; its cokernel has zero Hom from `P`, so is zero.

Since (2) already factors through `H^0(X)`, the same isomorphism on
heart objects gives the stated natural representation for arbitrary
`X`. Assertion 3 follows.

Finally, stable passage preserves the isomorphism classes of
indecomposable nonprojective modules, and the equivalence
`add J≃inj H` preserves indecomposable classes. A finite module
category has one indecomposable injective per simple. Since the
remaining `s(A)` summands of `T` are exactly the ambient projectives,
assertion 4 follows.

## What finite Nakayama orbits do not yet imply

The proof uses no Nakayama-stability assumption. It supplies finite
projective and injective generators of the heart, but does not bound
the t-amplitude of their representatives in `S`.

In particular,

```text
J∈S^{≥0},             ν⁻¹J∈S^{≤1}.
```

These are bounds on different objects. A finite orbit
`ν^mJ≅J`, or finite order of `ν`, does not by itself transfer either
bound to all intervening orbit objects, because no t-exactness of
`ν` has been proved.

If the stronger condition `νJ≅J` holds, these formulas place `J`
in `S^{≥0}∩S^{≤1}`. This is only a bound on `J`, not a
one-sided boundedness assertion for the whole t-structure. No
additional zero-heart theorem is asserted from this observation.

There is also a precise limitation of the ambient finite-generation
argument. Let `G` be the sum of the ambient simple `A`-modules.
Every object of `S` is represented by a module filtered by these
simples. For each integer `n`, long exact t-cohomology sequences show
that `H^n(X)` belongs to the Serre subcategory of `H` generated by
the objects `H^n(S_a)`.

Apply this to a shift of each simple object of `H` whose only
cohomology is that simple in degree `n`. It follows that every
`H^n(G)` is sincere in the finite heart: it contains every heart
simple as a composition factor. Thus, if the heart is nonzero, the
ambient finite generator has nonzero t-cohomology in every degree.
This is consistent with Hom-finiteness, which controls each Hom
space separately, and supplies no uniform amplitude bound.

## The selected-summand and one-simple quotient gap

Suppose `J_e` is one indecomposable summand of `J`, and
`I_e=H^0(J_e)` is the corresponding indecomposable heart injective.
At the heart level, the exact functor `Hom_H(-,I_e)` identifies a
Serre kernel. After taking the appropriate dual, its quotient is
the finite module category of the local corner
`End_H(I_e)^op`; this quotient has one simple class.

This does not yet produce a t-structure with a one-simple heart on
the same stable module category, much less one with a
contravariantly finite coaisle.

The natural module-theoretic candidate is

```text
C_e = {X∈mod A : Ext_A^r(X,J_e)=0 for every r>0}.
```

Here choose the nonprojective module representative of `J_e`.
The class `C_e` is resolving and contains `C`; it contains both
ambient projectives and `J_e`. The defining vanishing makes
`J_e` relatively injective in `C_e`, as are the ambient
projectives.

Two indispensable assertions remain unavailable:

1. `C_e` is contravariantly finite in finite modules;
2. its full relative injective class is exactly `add(A⊕J_e)`.

Even establishing the first assertion would allow additional
relative-injective completion summands, so it would not automatically
give a one-simple heart. Merely discarding the other summands of a
finite injective cogenerator does not give enough relative
injectives. Thus the proposed support reduction is a substantive
new completeness and completion problem.

## A finite derived-localization warning

The difficulty in lifting a finite-heart quotient is not removed just
by finite dimensionality of the starting heart.
Let `R=k[ε]/(ε²)` and

```text
B=End_R(R⊕k),
```

with `e` the idempotent for the summand `R`. This five-dimensional
Auslander algebra has global dimension two. For example, its
two-cycle bound-quiver presentation has one length-two cycle zero;
its two indecomposable projectives have lengths three and two, and
the simple projective resolutions have lengths two and one.

The corner algebra is `eBe≅R`, which has one simple. The exact
evaluation functor from finite `B`-modules to finite `eBe`-modules
therefore gives a one-simple Serre quotient. However, as a right
`R`-module,

```text
Be ≅ R⊕k.
```

Since the minimal `R`-resolution of `k` repeats multiplication by
`ε`, one has `Tor_n^R(k,k)≅k` for every `n≥0`. Consequently

```text
Be ⊗_R^L k
```

has nonzero cohomology in arbitrarily negative degrees. The derived
left section of this heart quotient therefore does not preserve
bounded finite complexes. The dual obstruction occurs for the
derived right section.

This is a warning about the finite-heart localization inference, not
a counterexample to the desired self-injective reduction: its
ambient triangulated category and hypotheses are different. A
same-ambient support reduction retaining finite approximation
properties still needs its own proof.

## Canonical implications

Claim 17 now identifies the self-injective counting discrepancy with the
number of simples of a finite heart. Together with
[claim 22](2026-10-21-002432-cotorsion-grothendieck-groups-and-parity.md),
any nonzero such heart has a positive even number of simple classes.
The statement that every such heart vanishes remains open; neither finite
Nakayama orbits nor the one-simple Serre quotient supply that conclusion.
