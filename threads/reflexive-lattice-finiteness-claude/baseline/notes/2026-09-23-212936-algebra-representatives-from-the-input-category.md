# Recognizing algebra representatives directly from the input category

Date: 2026-09-23T21:29:36+09:00
Agent: /root
Status: proved/agent

## The distinction between realization and equivalence

The owner asks how to determine whether a given Hom-finite Krull–Schmidt
category C has a finite-dimensional algebra in its reflexive-equivalence
class. Categories are essentially small, additive, idempotent complete and
k-linear. The target is

    ref_fp C ≃ ref A for some finite-dimensional k-algebra A.       (1)

This is weaker than requiring C itself to be equivalent to ref A.
In particular, if C has finite additive type, (1) is automatic:
for an additive generator T, C≃proj End_C(T).

The result below applies the earlier support and completeness mechanisms
directly to C. The new categorical leastness theorem supplies necessity
on C, without first constructing ref_fp C. No literature-priority claim
or general decision algorithm is asserted.

Use P_X=C(−,X), P^X=C(X,−), D_k=Hom_k(−,k), and F*=Hom_C(F,C).
Write mod₁ C for finitely presented modules. The category ref_fp C
requires F and F* finitely presented and evaluation F→F** invertible.
The category ref_lf C instead requires F and F* pointwise
finite-dimensional and the same evaluation condition. Hom-finiteness
gives the natural inclusion ref_fp C⊆ref_lf C.

## The injective condition on C

For an indecomposable U define the standard injectives

    I_U=D_k P^U ∈ Mod C,      J_U=D_k P_U ∈ Mod(Cᵒᵖ).

Consider the first two terms of the minimal injective resolutions of
every representable, in the large module categories:

    0→P_X→I_X⁰→I_X¹→⋯,
    0→P^X→J_X⁰→J_X¹→⋯.

Say that C has finite injective support if all these terms are finite
sums of standard injectives, and only finitely many indecomposable labels
U occur across all X and both sides. Both clauses matter. In particular,
simply counting the labels of standard summands while ignoring other
injective summands is insufficient.

Let Σ(C) be exactly that finite label set when the condition holds.
Put G=⊕_{U∈Σ(C)}U and B=End_C(G).

## General recognition on the input

**Theorem.** For nonzero C, the following are equivalent:

1. C satisfies (1).
2. C has finite injective support and ref_lf C=ref_fp C.

When these conditions hold, B=End_C(⊕Σ(C)) is the canonical basic
minimum algebra of the class, and restriction to add G gives the
equivalence ref_fp C≃ref B.

**Necessity.** Choose an identification ref_fp C≃ref A, and let B₀
be the canonical basic reflexive minimum of A. By claim 81, the Yoneda
image of C in ref B₀ contains proj B₀. Thus

    proj B₀ ⊆ C ⊆ ref B₀.                              (2)

The finite-support copresentation argument applies to every such
intermediate category: injective copresentations of its objects in mod B₀
produce copresentations of its representables by the standard injectives
labelled by projective B₀-modules. Algebra duality gives the same
assertion on the other side. In particular C has finite injective support.

Restriction and coinduction along proj B₀⊆C identify ref_lf C with
ref B₀, sending M to Hom_{B₀}(−,M)|C. Under the chosen identification
of ref_fp C with ref B₀, this same functor is restricted Yoneda, and
its values are precisely the objects of ref_fp C. Thus every object
of ref_lf C belongs to ref_fp C.

The support equality in claim 46 identifies Σ(C) in (2) with all
indecomposable projective B₀-modules, since B₀ is already minimal.
Consequently End_C(⊕Σ(C))≅B₀.

**Sufficiency.** The embedding and conjugacy arguments of claim 34 use
only finite injective support to give

    H=C(G,−): C→ref B,       proj B⊆H(C)⊆ref B,
    ref_lf C≃ref B.

If ref_lf C=ref_fp C, this is exactly the desired equivalence (1).
The minimum assertion follows from the necessity argument. ∎

This is a characterization by support and finite presentation. Equality
ref_lf C=ref_fp C means every locally finite reflexive module has both
itself and its conjugate finitely presented. It is not the requirement
that these modules be representable, which would characterize C itself
as ref B under finite support.

## With weak kernels and weak cokernels

**Corollary.** If C has weak kernels and weak cokernels, then

    C has an algebra representative in its reflexive-equivalence class
    ⇔ C has finite injective support.                   (3)

To prove sufficiency, suppose finite support holds and take F∈ref_lf C.
Under the equivalence with ref B it corresponds to a finite reflexive
module M. Dualizing a finite projective presentation of M* gives
0→M→B^p→B^q. Coinduction makes F the kernel of a map between finite
sums of P_G. Weak kernels make kernels of maps between finitely
presented functors finitely presented, so F∈mod₁ C. The opposite
argument, using weak cokernels, proves F*∈mod₁(Cᵒᵖ). Hence the
finite-presentation condition in the theorem is automatic. Necessity
does not require the weak-kernel assumptions.

This uses the finite-presentation argument already proved in claim 36;
neither Yoneda completeness of C nor a dualizing hypothesis is required
for (3).

## The simple-Ext test for dualizing varieties

Suppose C is a dualizing k-variety: pointwise D_k induces a duality
between mod₁ C and mod₁(Cᵒᵖ). Such a category has weak kernels and
weak cokernels. Define simple functors

    S_U=P_U/rad_C(−,U),       S^U=P^U/rad_C(U,−).

Set

    Σ₀₁(C)={U indecomposable :
      Ext^j_C(S_U,P_X)≠0 or Ext^j_{Cᵒᵖ}(S^U,P^X)≠0
      for some X∈C and j∈{0,1}}.                       (4)

Ext⁰ means Hom. These Ext groups may be computed in the finitely
presented module categories or in the large ones.

**Corollary.** For a nonzero dualizing k-variety C,

    ref_fp C≃ref A for some finite-dimensional A
    ⇔ Σ₀₁(C) is finite.                               (5)

When finite, A_min=End_C(⊕_{U∈Σ₀₁(C)}U).

Indeed every representable in a dualizing variety has a copresentation
by finite sums of standard injectives, obtained by dualizing a finite
projective presentation on the opposite side. Its minimal first two
injectives are summands of those finite sums. Their standard injectives
have essential simple socles, and the differentials in a minimal
injective resolution kill those socles. Consequently (4) is precisely
the union of their labels. Its finiteness is equivalent to finite
injective support, and (3) applies.

The substantive change from claim 36 is the target: here the reflexive
completion of C must be realizable, so the extra hypothesis
ref_fp C=proj C is absent. This is a test on C itself, without computing
its completion or assuming that completion is dualizing.

## Why support alone fails in unrestricted categories

The Kronecker example in claim 42 gives a canonical maximum V with
finite injective support and ref_fp V≃V, but V is not ref B for any
finite-dimensional B. Thus its class has no algebra representative.
It satisfies the support part of the general theorem and fails the
finite-presentation part: a locally finite reflexive functor associated
with an omitted regular module is not representable, and hence not in
ref_fp V. This is the already recorded symbolic obstruction, not a
new computational example.

See [the Kronecker construction](2026-09-13-225050-algebra-representatives-and-finite-injective-support-obstruction.md).

## What is algorithmic

For a category of finite additive type given by finite Hom and composition
data, existence is automatic and an algebra representative is obtained
by taking an additive generator's endomorphism algebra. The earlier
simple-Ext corner test computes its canonical minimum when the required
finite-dimensional algebra operations are effective.

For an infinite category, the statements above are exact homological
recognition theorems, not terminating algorithms. In the dualizing case
one must establish a uniform finite label set over all representables;
examining finitely many objects alone does not establish this. In the
unrestricted case finite presentation of the indicated functors is an
additional global issue. An algorithm needs an effective presentation
of C and a way to certify these uniform assertions. No undecidability
claim is made.

## Canonical implications

Claim 82 records direct recognition from C, its simplification with
weak kernels and weak cokernels, and the degree-0,1 simple-support test
for dualizing C. Claims 34 and 36 remain the stronger realization
statements requiring C itself to be a reflexive category. The new
result combines their mechanisms with categorical leastness, claim 81,
to answer the owner's equivalence-class question directly.

Proof sources:

- [Finite-support embedding and conjugacy](2026-09-13-203841-finite-injective-support-and-realization.md).
- [Weak kernels, dualizing varieties and finite presentation](2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md).
- [Support equality for intermediate categories](2026-09-14-072402-injective-support-for-sub-and-intermediate-categories.md).
- [Categorical leastness of algebra minima](2026-09-23-211850-least-categorical-representatives-and-algebra-minima.md).
