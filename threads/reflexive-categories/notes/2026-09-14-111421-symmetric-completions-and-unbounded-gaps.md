# Symmetric higher completions and unbounded gaps between representatives

Date: 2026-09-14T11:14:21+09:00
Agent: /root
Status: proved/agent

## Scope

The owner wants an operation determined by an algebra alone, extending to
Hom-finite categories and idempotent there. An unspecified faithfully balanced
bimodule changes the input and does not answer that request. Its canonical
minimum construction still presents the original reflexive category; it does
not supply a new algebra-only operation.

This note returns to the already established operations Ψ_{p,q}. It proves
extension-closure when p≥1 and an extremal phenomenon for every p,q≥1:
there are nonabelian completed categories whose algebra equivalence class has
exactly two Morita classes, with an arbitrarily large difference in their
numbers of simples. Thus higher completion can have both extrema while
requiring arbitrarily many summands to be adjoined simultaneously.

This does not settle existence of minima in all higher equivalence classes.
No additional coefficient module is part of the input or the equivalence.
All fields k are allowed; modules are right modules unless otherwise stated.
Endomorphism rings multiply by ordinary composition.

## The algebra-only operation and its extension-closure

For a finite-dimensional algebra A put

    Ψ_{p,q}(A) = {X∈ref A :
        Ext_A^i(X,A)=0 for 1≤i≤p,
        Ext_{Aᵒᵖ}^j(X*,A)=0 for 1≤j≤q}.

In particular the first symmetric choice is

    Ψ_{1,1}(A) = {X∈ref A : Ext¹_A(X,A)=Ext¹_{Aᵒᵖ}(X*,A)=0}.

Its input is A alone. Algebras are compared by unpointed k-linear additive
equivalence of these categories. For a Hom-finite additive idempotent-complete
category C use the same definition inside ref_fp C, with targets P_c and P^c.
Here Mod C is the category of all right C-modules, mod₁ C denotes finitely
presented modules, P_c=C(−,c), P^c=C(c,−), and F*=Hom_C(F,C).
Ext is computed in Mod C and Mod(Cᵒᵖ).

The [higher-completion theorem](2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md)
already proves Hom-finiteness, idempotence, and the canonical maximum property.
No choice of a generator is needed to define the operation.

**Proposition 1.** For p≥1 and q≥0, Ψ_{p,q}(C) is extension-closed in
Mod C. Its inherited exact structure is well defined. Algebra duality gives
Ψ_{p,q}(C)ᵒᵖ≃Ψ_{q,p}(Cᵒᵖ); when p,q≥1 it is an exact duality for
the two inherited exact structures.

**Proof.** Let 0→F→G→H→0 have F,H∈Ψ_{p,q}(C). Applying
Hom_C(−,P_c) and using Ext¹_C(H,P_c)=0 for all c gives the short exact
sequence of left modules

    0→H*→G*→F*→0.

Both G and G* are finitely presented: finitely presented modules are closed
under extensions, without a coherence assumption. Dualizing again gives
0→F**→G**→H** exact. Naturality of evaluation and the surjection G→H
show that G**→H** is surjective. The two end evaluation maps are isomorphisms,
so the middle one is an isomorphism as well. Thus G∈ref_fp C.

The long exact Ext sequences for the two short exact sequences give the
specified vanishings for G and G*. This proves closure. The displayed dual
sequence proves exactness of duality when the opposite category also has
the closure property. ∎

These inherited exact structures are additional structures on realizations;
they are not included in the equivalence relation. They need not be preserved
by an additive equivalence of completions.

## A uniform calculation

Let r≥4 and set

    A_r = k(1→2→⋯→r)/J².

Write S_i for the right simple at i, L_i for the left simple, and P_i=e_iA_r.
The indecomposable right modules are precisely the S_i and the P_i, with
P_r=S_r and P_i=[S_i/S_{i+1}] for i<r. One direct justification is to view
a representation as a finite sequence of vector spaces and maps whose
consecutive composites are zero. Choose complements to the images inside
the kernels and complements to the kernels; the representation splits into
one-dimensional single-vertex pieces and two-vertex identity-map pieces.

The algebra duals of the nonprojective simples satisfy

    S_1*=0,  S_2*=L_1,  S_2**=P_1,
    S_i*=L_{i−1},  S_i**=S_i       (3≤i≤r−1).

These identities follow by locating the images of a map S_i→A_r in the
socle of the regular module, and then doing the same on the left. Therefore

    ref A_r = add(A_r ⊕ S_3 ⊕ ⋯ ⊕ S_{r−1}).                 (1)

For 3≤i≤r−1 the positive Ext groups into the regular modules are

    Ext_A_r^d(S_i,A_r) ≠ 0       ⇔ d=r−i,
    Ext_A_rᵒᵖ^d(L_{i−1},A_r) ≠ 0 ⇔ d=i−2.                 (2)

In each nonzero case the vector-space dimension is one. To check (2), use
the projective resolution of S_i with terms P_i,P_{i+1},...,P_r, and
the projective resolution of L_{i−1} moving left to L_1. After applying
the respective algebra duals, consecutive images and kernels coincide
at all nonterminal positive degrees. The terminal cokernels are L_r
and S_1 respectively. Both resolutions terminate there.

Consequently, for any p,q≥0,

    Ψ_{p,q}(A_r) = add(A_r ⊕ ⨁_{q+3≤i≤r−p−1} S_i).        (3)

An empty range contributes no simples.

The ordinary reflexive minimum of A_r is A_r itself. Indeed its right
socle detects all vertices 2,...,r, while its left socle detects 1,...,r−1.
Their union is every vertex, so the two-sided degree-0,1 support test
retains all vertices.

## Exactly two algebra representatives

**Theorem 2.** Fix p,q≥1 and r≥p+q+4. Put

    I={q+3,...,r−p−1},  l=|I|=r−p−q−3,
    E=Ψ_{p,q}(A_r),
    G=A_r⊕⨁_{i∈I}S_i,  Γ=End_{A_r}(G).

The finite-dimensional algebras B for which Ψ_{p,q}(B)≃E have exactly
two k-linear Morita classes, represented by A_r and Γ. Their numbers of
simple modules are r and r+l. They are the unique minimum and maximum
in this class. The category E is nonabelian, and in fact lacks some kernels.

**Proof: reduction from abstract equivalences.** Any equivalence
Ψ_{p,q}(B)≃E extends to a reflexive equivalence by the
[extension theorem](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref).
The reflexive minimum calculation and the general classification of its
representatives therefore put the basic algebra of B in the form

    Γ_T=End_{A_r}(M_T),
    M_T=A_r⊕⨁_{i∈T}S_i,
    T⊆{3,...,r−1}.                                          (4)

Let H_T=Hom_{A_r}(M_T,−). It identifies ref A_r with ref Γ_T.
Every autoequivalence of ref A_r fixes every indecomposable isomorphism
class. Indeed the
[symmetry theorem](2026-09-13-194110-symmetries-realizations-and-next-questions.md#every-symmetry-of-ref-comes-from-the-minimum-algebra)
makes it an algebra-automorphism twist. An automorphism of A_r fixes
the vertices of its directed line, hence fixes every simple and projective;
these comprise all its indecomposable modules.

Compose an arbitrary proposed equivalence Ψ_{p,q}(Γ_T)≃E with H_T
and extend it to ref A_r. The resulting autoequivalence fixes the object
classes. Thus the proposed equivalence can exist only if

    H_T^{-1}(Ψ_{p,q}(Γ_T))=E                                (5)

as full subcategories up to isomorphism. In particular M_T belongs to E,
since H_T(M_T) is regular projective. Formula (3) forces T⊆I.
This is the step that rules out abstract equivalences moving the chosen
objects; a failure for one specified embedding alone would not suffice.

**Proof: a proper nonempty subset cannot pass.** Suppose ∅≠T⊊I.
The interval I is connected, so there are adjacent i∈T and j∈I\T.
We show that S_j does not belong to the left side of (5).

If i=j+1, the nonsplit sequence

    0→S_i→P_j→S_j→0

gives, by inclusion into the summand S_i of M_T, a nonzero class in
Ext¹_A_r(S_j,M_T). Every map M_T→S_j lifts through the resulting
extension: maps from the A_r summand lift by projectivity, and maps
from its selected simple summands are zero because j∉T. Applying H_T
therefore gives a short exact sequence and a nonzero class in

    Ext¹_{Γ_T}(H_T(S_j),Γ_T).

The class cannot become split: applying the exact corner restriction back
to A_r would split the original class. Since p≥1, H_T(S_j) fails the
right Ext condition.

If i=j−1, work on the left. There is a nonsplit sequence

    0→L_{i−1}→A_r e_{j−1}→L_{j−1}→0.

Here S_j*=L_{j−1} and M_T*=A_r⊕⨁_{t∈T}L_{t−1}. Inserting the
left term into M_T* gives a nonzero extension class. Every map
M_T*→L_{j−1} lifts, again because its regular summand is projective
and all other simple summands have different labels. Apply

    Hom_{A_rᵒᵖ}(M_T*,−).

Reflexive transport identifies its value on L_{j−1} with
(H_T(S_j))* and its value on M_T* with the left regular Γ_T-module.
As before the resulting nonsplit extension gives

    Ext¹_{Γ_Tᵒᵖ}((H_T(S_j))*,Γ_T)≠0.

Since q≥1, this also excludes H_T(S_j). Both cases contradict (5).
Hence only T=∅ or T=I can pass.

**Proof: the two endpoints pass.** The empty set gives A_r. For T=I,
M_T=G is an additive generator of E. The idempotence theorem gives
Ψ_{p,q}(Γ)=proj Γ≃E. The endpoints have different numbers of simples,
so they are not Morita equivalent. A_r is already the reflexive minimum,
and Γ is the finite maximum of E. This proves all the extremal assertions.

Finally the nonzero map P_2→P_1 has ordinary kernel S_3. If it had
a kernel in E, testing against the object A_r would identify that kernel
with S_3 as an A_r-module. But q≥1 excludes S_3 from E by (3).
Thus this categorical kernel does not exist. ∎

The proof uses both Ext¹ conditions to force inclusion in both directions
along the interval. It does not assume any self-Ext vanishing of M_T.
The liftability argument is precisely the extension-class calculation in
the unrestricted degree-three transport theorem, used on both sides.

## Consequences and a small instance

Fixing p=q=1 and allowing r≥6 gives exactly two Morita classes with
r and 2r−5 simples. The gap r−5 is unbounded. This differs sharply
from ordinary reflexive equivalence: there, every intermediate subset of
the additional reflexive summands gives a representative.

For r=7,

    E=Ψ_{1,1}(A_7)=add(A_7⊕S_4⊕S_5).

Its representatives are A_7 and End_{A_7}(A_7⊕S_4⊕S_5), with seven
and nine simples. The two candidate eight-simple algebras

    End_{A_7}(A_7⊕S_4),  End_{A_7}(A_7⊕S_5)

both fail. In the first, S_5 is excluded by the left Ext¹ obstruction;
in the second, S_4 is excluded by the right Ext¹ obstruction. Their
Ψ_{1,1} categories consist only of their eight indecomposable projectives.
The theorem also excludes every other possible eight-simple representative,
including ones presented by an unrelated quiver.

For every p,q≥1 with l≥2 this proves failure of unrestricted finite
enlargement for Ψ_{p,q}, despite extension-closure, two-sided duality,
idempotence, and existence of both extrema in the examples. It does not
prove failure of minima for the general Ψ_{p,q} operation.

Formula (3) also separates successive object conditions without any special
homological assumptions on a general input algebra. For r=p+q+4 its
range contains one simple, which disappears after increasing p or q.
Taking the finite maximum of Ψ_{p,q}(A_r) produces a pair equivalent
at (p,q) but inequivalent at either adjacent stronger parameter: the
stronger categories have respectively r and r+1 indecomposables.
This does not establish the reverse nonimplication or incomparability
of successive equivalence relations.

## Verification and attribution

The argument is symbolic over every field. Disposable QPA probes suggested
and checked the seven-vertex instance; no finite computation is a premise
of the theorem and no computational census is promoted here.

For reproduction of scratch probes, the QPA convention matters:
EndOfBasicModuleAsQuiverAlgebra composes maps in traversal order.
The opposite of its returned algebra is the ordinary-composition
End_A(M) used here. This is visible in `upstream/qpa/lib/modulehom.gi`
at the construction starting at line 4420 and its Hom adjacency matrix;
the port's `docs/user/conventions.md` records traversal-order composition.
The initial exploratory higher-comparison output before this correction
must not be read as transport over the stated endomorphism algebra.

The higher-completion, reflexive-minimum, and symmetry inputs retain their
proved/agent status. Ma–Sauter, *On faithfully balanced modules, F-cotilting
and F-Auslander algebras*, arXiv:1901.07855v2, is the checked background for
relative biduality, not a literature attribution for Theorem 2. Its public
[source page](https://arxiv.org/abs/1901.07855v2) was checked again in this
session; no exact prior attribution or novelty claim for the gap theorem
is made.

## Canonical implications

The desired input remains an algebra or category alone. Ψ_{1,1} is a
natural symmetric, extension-closed idempotent alternative to ref, but
neither symmetry nor extension-closure restores arbitrary enlargement.
Theorem 2 supplies nonabelian examples with a unique minimum and maximum
separated by arbitrarily large gaps and no intermediate Morita classes.
General higher minima remain open. The result is a structural distinction
between completion and enlargement, not a counterexample to minima.
