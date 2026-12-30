# The large perpendicular has enough injectives, but they are not closed under coproducts

Date: 2026-10-11T19:18:04+09:00
Agent: OpenAI coding agent
Status: proved/agent; deductions from the constructing-agent semibrick, not independently audited or owner-checked

## Scope and outcome

Serves: the owner's request to investigate large module categories and
unbounded derived consequences, including telescope questions. This is a
directed investigation inside the existing thread, not a new campaign.

Let C be the fixed characteristic-zero algebra and let L_n, n>=0, be the
finite left modules of [the construction](2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md).
The inherited input is

    Hom_C(L_m,L_n)=delta_(m,n) k,
    Ext_C^a(L_m,L_n)=0 for all a>0.                      (1)

All modules in this note may be arbitrarily large. Put

    E_big={X in Mod C : Ext_C^a(X,L_n)=0 for all a>0,n},
    F=E_big^{perp_1}.

The finite part E_big intersect mod C is exactly the earlier E, which
[does not have enough injectives](2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md).
In contrast:

- E_big is definable and resolving, and (E_big,F) is a complete hereditary
  cotorsion pair. Thus E_big HAS enough relative injectives.
- Every admissible embedding of C into a relative injective of E_big has
  an infinite-dimensional middle term.
- Set T=direct_sum_n L_n, P=product_n L_n, and U=P/T. The sequence
  0->T->P->U->0 is a nonsplit pure exact sequence in E_big. P and every
  L_n are relatively injective, but T is not.
- The cotorsion pair is not of finite type. It is not a module-telescope
  counterexample: its right class F fails even coproduct closure.

These are algebraic proofs, not bounded computations. No data files were
produced, and no literature-novelty claim is made.

## 1. Definability of the large perpendicular

Write D=Hom_k(-,k), applied to arbitrary vector spaces where appropriate.
For any finite right C-module N and any left C-module X, tensor-Hom
adjunction and exactness of k-duality give

    D Tor_a^C(N,X) ~= Ext_C^a(X,DN).                     (2)

In particular

    X in E_big iff Tor_a^C(DL_n,X)=0 for all a>0,n.      (3)

Only VANISHING is transported back through D here. We do not identify an
infinite vector space with its double dual.

Each DL_n has a resolution by finitely generated right projectives in
every degree. Hence each functor Tor_a(DL_n,-) commutes with products and
filtered colimits. For products, tensor the degreewise finite resolution
and use exactness of products of modules. The same Tor functors take pure
short exact sequences to short exact sequences: a pure exact sequence is
a filtered colimit of split short exact sequences, and Tor commutes with
filtered colimits.

It follows that E_big is closed under products, filtered colimits, pure
submodules and pure quotients. In particular it is definable. Long exact
Ext sequences show that it is resolving: it contains projectives and is
closed under extensions, summands and kernels of epimorphisms.

## 2. Completeness and enough relative injectives

Here is the deconstructibility argument, to make the set-size hypothesis
of the cotorsion-pair theorem explicit. Choose an infinite cardinal
kappa>=|C|. Every module has small pure submodules containing any given
subset of cardinality at most kappa. Iterating this construction in
quotients gives a continuous pure filtration whose successive quotients
have cardinality at most kappa. If the original module is in E_big, so
are those quotients, by pure-submodule and pure-quotient closure.

Let S be a set of representatives of the modules in E_big of cardinality
at most kappa, including C. Every E_big-object is S-filtered. Conversely,
all S-filtered modules belong to E_big: use extension closure at successor
stages and filtered-colimit closure at limit stages. Thus

    E_big=Filt(S).

This class is also closed under direct summands and contains C. The
Eklof--Trlifaj theorem therefore makes (E_big,E_big^{perp_1}) a complete
cotorsion pair. Since E_big is resolving, the pair is hereditary by
syzygy dimension shifting.

A checked source for this precise application is Leonid Positselski,
*A relative version of Bass' theorem about finite-dimensional algebras*,
arXiv:2507.15425v4, local `source/bass-rel.tex`, lines 345--398:
Eklof's lemma, the Eklof--Trlifaj theorem, and the corollary for a
summand-closed deconstructible class containing the regular module.
These are standard cotorsion-pair results, not new claims about C.

For every X in E_big, completeness supplies

    0 -> X -> I -> X' -> 0,
    I in F, X' in E_big.

Extension closure puts I in E_big as well. Thus I is a relative injective
of E_big, and

    Inj(E_big)=E_big intersect F.

This proves enough injectives.

The [three test modules Z_j](2026-10-11-185853-perpendicular-injectives-surjective-arrow-obstruction.md#2-three-monomorphisms-of-c-projectives)
from the finite-category proof also lie in E_big. Testing against them
forces surjective t-arrows on every relative injective I of E_big. The
same image argument shows that every nonzero I->L_n is an epimorphism.
If C->I has cokernel in E_big, then Hom(I,L_n)->Hom(C,L_n) is surjective
for every n. A finite-dimensional I is therefore impossible. Completeness
has supplied genuinely infinite-dimensional injective embeddings; it has
not repaired the finite category by finding a missed finite injective.

## 3. An explicit product/sum defect

Put

    T=direct_sum_(n>=0) L_n,
    P=product_(n>=0) L_n,
    U=P/T.

The inclusion T->P is pure: any finite system of linear equations with
constants in T that is solvable in P is solvable after truncating its
solution to the finite union of the coordinate supports of the constants.
Consequently T,P,U all belong to E_big, by Section 1 and (1).

Every L_n is relatively injective in E_big by its definition. Products
of these modules are also relative injectives: for X in E_big,

    Ext_C^a(X,P)=product_n Ext_C^a(X,L_n)=0, a>0.

Thus P belongs to Inj(E_big).

We next compute the maps needed to show that T does not. For each m,
finite presentation of the right module DL_m gives

    DL_m tensor_C P
       ~= product_n (DL_m tensor_C L_n) ~= k.           (4)

The last equality follows from (1) and finite-dimensional tensor-Hom
duality. Applying tensor-Hom adjunction to (4) identifies

    Hom_C(P,L_m)=k,

with basis the coordinate projection P->L_m. Also

    Hom_C(T,L_m)=Hom_C(L_m,T)=Hom_C(L_m,P)=k.             (5)

Every map P->T therefore has scalar diagonal components. Only finitely
many of those scalars can be nonzero, since otherwise a tuple with a
nonzero vector in each corresponding coordinate would have image of
infinite support. Hence restriction along T->P identifies

    Hom_C(P,T)=direct_sum_n k
          -> Hom_C(T,T)=product_n k                    (6)

with the usual inclusion. It misses id_T. Therefore 0->T->P->U->0 does
not split. Since U belongs to E_big, T is not relatively injective.
More quantitatively, its long exact Hom sequence gives a monomorphism

    (product_n k)/(direct_sum_n k) -> Ext_C^1(U,T).      (7)

In particular T is not pure-injective, despite being self-orthogonal:
Ext_C^{>0}(T,T)=0 follows by taking products in the first variable and
using the degreewise finite resolutions of L_n in the second variable.

## 4. The reduced product is invisible to each individual L_n

The source/target maps in (5) induced by T->P are isomorphisms. Moreover,

    Ext_C^{>0}(L_m,T)=Ext_C^{>0}(L_m,P)=0,
    Ext_C^{>0}(T,L_m)=Ext_C^{>0}(P,L_m)=0.

For the first equality involving T use degreewise finite projective
resolutions of L_m; for P use exactness of products. For Ext(P,L_m), use
(2), the analogous product calculation for every Tor degree, and (1).
The two long exact sequences now give

    Hom_C(L_m,U)=Hom_C(U,L_m)=0,
    Ext_C^a(L_m,U)=Ext_C^a(U,L_m)=0 for all a>0,m.        (8)

Yet U is nonzero and (7) shows Ext_C^1(U,T)!=0. Orthogonality to every
individual L_n in the SECOND variable therefore does not extend to their
infinite coproduct. In particular, with all-positive Ext perpendiculars,

    {}^perp T is strictly contained in {}^perp P=E_big,  (9)

although these two classes have the SAME finite-dimensional part. For
finite X, Ext_C^a(X,-) commutes with coproducts, proving the latter claim.
This distinction matters when specifying the large version of a finite
perpendicular.

## 5. The module telescope boundary

Every L_n belongs to F, but T does not, by (7). Thus F is not closed
under coproducts or filtered colimits of its objects. In particular the
cotorsion pair (E_big,F) is not of finite type: a right class defined by
Ext-one tests from finite C-modules is closed under coproducts.

This is NOT a counterexample to the telescope conjecture for module
categories. Its relevant hypothesis is closure of the right cotorsion
class under direct limits. See Jan Stovicek, *Telescope conjecture,
idempotent ideals, and the transfinite radical*, arXiv:0802.2189v2,
local `source/arxiv-source.tex`, lines 155--175, Conjectures A and B.
Our example explicitly fails that hypothesis. No assertion about the
stable module category of a selfinjective algebra follows either: C has
not been assumed selfinjective.

## Canonical implications

Record the change from finite to arbitrary modules: the finite
perpendicular still lacks enough injectives, while E_big has enough,
necessarily using infinite-dimensional modules to embed C. Record the
nonsplit product/sum sequence, the strict distinction (9), and the failure
of coproduct closure for relative injectives. Keep module-telescope
claims within the scope explained in Section 5. The unbounded-derived
consequences are developed in the companion note of this checkpoint.
