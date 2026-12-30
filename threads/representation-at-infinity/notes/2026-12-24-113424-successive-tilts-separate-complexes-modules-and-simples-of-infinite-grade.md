# Successive tilts separate complexes, modules and simples of infinite grade

Date: 2026-12-24T11:34:24+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

All algebras are finite dimensional over a field k. Use left
modules unless a side is indicated. Call X in Dᵇ(A-mod) of
infinite grade if RHom_A(X,A)=0. Write 𝒪(A) for these objects.
For X nonzero its width is the highest minus the lowest degree
of its cohomology. Put

    w(A)=minimum width of a nonzero X in 𝒪(A),

with value ∞ for an empty minimum. A module of infinite grade
is a failure of left Strong Nakayama if nonzero. A simple
module of infinite grade is a failure of left Generalized
Nakayama, since Ext from a simple detects the corresponding
indecomposable injective in the minimal injective resolution
of the left regular module.

## 1. The separation

**Theorem.** Given A and any r≥1, construct ordinary algebras

    B₀, B₁, …, B_r, B_{r+1}

in one derived equivalence class. Each passage to the next is
given by a tilting module of projective dimension at most one.
Their categories of complexes of infinite grade are all equivalent
to 𝒪(A). More precisely,

    w(B_j)=w(A)+r−j        (0≤j≤r),       w(B_{r+1})=w(A).

For j<r there is no nonzero left module of infinite grade.
For j=r there is one exactly when there is one over A, but
no left simple has infinite grade. For j=r+1 the modules of
infinite grade correspond to those of A, with the same
dimensions, and simples correspond as well.

Thus if A admits a simple of infinite grade one gets

    algebra          left Strong Nakayama       left Generalized Nakayama
    B₀,…,B_{r−1}            true                          true
    B_r                     false                         true
    B_{r+1}                 false                         false

Such A exist over every field, for example by the
[asymmetric cycle construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md) (take opposites
if needed). The assertion for a given A is independent of
that existence result. In particular **each** fixed-side
predicate fails to be derived invariant, even for passage by
a single ordinary tilting module of projective dimension one.
The corresponding right-sided examples follow by taking
opposites. We make no assertion that the opposite side of
a displayed algebra has the same truth values.

The [stable category formula](2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md) gives a second
description. With such A the least positive projective
dimension of an ∞-torsionfree **right** module successively
takes the values r+1,r,…,1,1. The final change from a module
to a simple is invisible in that list.

## 2. A line of injectives

Write D for k-duality. Start an injective resolution of the
**right** regular module and stop with its r-th cosyzygy W:

    0 → A → I⁰ → I¹ → ⋯ → I^{r−1} → W → 0.

Let C be the path algebra on 0→1→⋯→r modulo all paths of
length two. Use covariant arrows for left modules. Write P_i
for the projective and S_i for the simple at i. For i<r
the projective P_i has identity between positions i,i+1
and is also injective. We have P_r=S_r and S₀ is injective.
The resolutions obtained from the exact sequences

    0 → S_{i+1} → P_i → S_i → 0             (i<r)                         (1)

show that C has finite global dimension.

Use the displayed resolution, with the initial A removed, as
a C–A bimodule V. Its components at 0 through r−1 are the Iⁱ
and the component at r is W. **As a left C-module V is
injective.** Indeed, splitting the complex over k writes it as
disks at successive pairs of indices and a copy of S₀ for each
basis vector of A. This splitting is not required to preserve
the A-action.

Put

    B = ( A   0 ),           e and f the two block idempotents.
        ( V   C )

Write iY=(0,Y) for the inclusion of C-modules and take
E=Be. Every left complex over B has an old part X, a new
part Y, and a structure map V ⊗ᴸ_A X → Y. Let

    J X = E ⊗ᴸ_A X = (X,V ⊗ᴸ_A X,1).

**Claim.** J restricts to an equivalence 𝒪(A)→𝒪(B), with
inverse old restriction. For X in 𝒪(A),

    V ⊗ᴸ_A X ≃ S_r ⊗ₖ X[r]                  in D(C),                     (2)

where on the right only the underlying complex of k-spaces
of X is used.

Indeed, Iⁱ ⊗ᴸ_A X=0 for every term since DA ⊗ᴸ_A X is
dual to RHom_A(X,A). The short exact sequences defining
the successive cosyzygies give W ⊗ᴸ_A X≃X[r].
Inclusion of the last vertex gives (2). Thus J X is bounded
finite. For any bounded finite Z=(X,Y,a) there is a triangle

    J X → Z → i cone(a) → .

This is the counit, read on the two blocks, and makes sense
even if the tensor is unbounded below. Mapping to Bf=iC
shows that for Z of infinite grade we have
RHom_C(cone(a),C)=0. Since DC is perfect over C by finite
global dimension, mapping to DC gives zero too, forcing the
cone to be zero. For a module of the form J X, maps into
E recover precisely RHom_A(X,A) and maps into iC vanish.
The claim follows by adjunction and restriction.

## 3. Changing the position of the one simple

In B-mod use

    T_j = E ⊕ i(P₀⊕⋯⊕P_{r−1}) ⊕ i S_{r−j}          (0≤j≤r),
    B_j = End_B(T_j)ᵒᵖ.

In particular T₀=B and B₀=B. Each T_j is tilting. All terms
are perfect, since i takes projectives to projectives. By
(1) they generate the perfect category. The positive Ext
groups among the included C-modules are zero by projectivity,
injectivity and the absence of positive self-Ext for a simple
on this line. There are no maps from E to those terms in any
degree. To check positive Ext into E use

    RHom_B(iY,E) ≃ RHom_C(Y,V)

and injectivity of V over C. These facts prove the assertion.

We use the equivalence RHom_B(T_j,−). Recall the short argument:
the derived endomorphism algebra of a perfect generator with
no nonzero-degree self-maps is quasi-isomorphic to its ordinary
endomorphism algebra by truncation. The adjoint pair of the
generator gives an equivalence on the unbounded categories,
by checking the unit and counit on the generators and using
coproducts. It preserves the bounded finite subcategories since
having finite total maps from a chosen perfect generator is
independent of that generator. It preserves 𝒪 since the test
is vanishing of all maps to perfects.

By (2), the image of J X for X in 𝒪(A) has the following
components, as complexes of k-spaces:

    at E                        X,
    at the iP_i for i<r         0,
    at i S_{r−j}                X[r−j].

Indeed the last entry uses RHom_C(S_{r−j},S_r), which is
one line in degree j by (1). The shift convention is
Hⁱ(X[s])=H^{i+s}(X). Thus the width increases by precisely
r−j and both the old and new parts of any nonzero object are
nonzero. These are disjoint sums of primitive summands of a
basic generator, allowing repetitions of old indecomposable
projectives for general A. In particular no simple occurs
among the modules of infinite grade. To see this also for
nonsplit A, i S_{r−j} is indecomposable and is not isomorphic
to any summand of E by old restriction.

The passage from j to j+1, j<r, replaces i S_{r−j} by
i S_{r−j−1} using (1). Applying Hom_B(T_j,−) to that
short exact sequence remains exact since Ext¹_B(T_j,i S_{r−j})
vanishes. The new term thus has projective dimension at most
one over B_j. The images of all terms of T_{j+1} are
ordinary modules, and they make a tilting module by the
equivalence.

## 4. The last tilt

The injective resolution gives an inclusion

    a : i S₀ → E

by the image of 1 in I⁰. This is a left approximation by
the other terms of T_r. Indeed Hom_B(i S₀,E) is the kernel
of the first differential of V, identified with the right
regular module A, and a corresponds to 1. Maps to iP_j for
j<r are zero, since their socles are at j+1.

Let H=coker a. Replace i S₀ in T_r by H to obtain T_{r+1}.
This is again a tilting module. In detail, for K a sum of
the unchanged terms, applying Hom(−,K) to

    0 → i S₀ → E → H → 0                                               (3)

kills all positive Ext from H to K by the approximation.
Applying Hom(K,−) kills positive Ext from K to H. For self-Ext
use Extⁱ(H,E)=0 and Extⁱ⁺¹(H,i S₀)=0 for i>0, the latter by
(3) in the first argument. Generation follows from (3).
Applying Hom(T_r,−) again gives the tilting module of
projective dimension at most one for the step from B_r.

For X in 𝒪(A), precomposition by a gives an isomorphism

    RHom_B(E,J X) → RHom_B(i S₀,J X).

Indeed the target is RHom_C(S₀,V) ⊗ᴸ_A X by perfection
of S₀ over C. The map is induced by A→RHom_C(S₀,V)
given by a, which is invertible by the kernel computation
and injectivity of V. Thus RHom_B(H,J X)=0.

With B_{r+1}=End_B(T_{r+1})ᵒᵖ, only the E component remains,
and this component is X with its original A-action under
the corner identification End_B(E)ᵒᵖ=A. An object of 𝒪
is therefore a module in degree zero exactly when X is.
A module supported only at this corner is simple exactly
when its A-module is simple. This proves the last assertion
and finishes the proof.

In the family in the table the successive tilting modules
have projective dimension exactly one. Indeed a projective
tilting module is a projective generator and hence preserves
both widths and simplicity. Here at each step either the
minimum width or the existence of a simple of infinite grade
changes.
