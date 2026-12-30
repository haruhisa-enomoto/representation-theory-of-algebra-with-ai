# Cubing the defining ideal suffices to lift the whole degree-zero algebra

Date: 2026-12-14T03:16:26+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

This is a uniform bound for [ARC-Q04](../QUESTIONS.md#arc-q04). The [full comparison theorem](2026-12-14-023710-all-ordinary-to-singular-comparison-maps-with-finite-cohomology.md), claim 134, realizes a given proper connective dg algebra E with the ordinary endomorphism algebra of a finite model in degree zero. That algebra could a priori depend on every negative degree of E. The following theorem gives one fixed ordinary algebra for *all* dg algebras with the same H⁰. It is the module and its ordinary endomorphism algebra that we bound, not the ambient algebra.

## Statement

Let k be a field, S a finite-dimensional separable k-algebra (one may just take S=k), F=T_S(V) the tensor algebra of an S-bimodule, I a two-sided ideal, and R=F/I. Write B=F/I³. For a unital cochain dg algebra E equipped with a unital map F→Z⁰E killing I in H⁰, the induced map B→H⁰E lifts up to quasi-isomorphism. More precisely, there exist unital dg algebra maps

    B ← P → E

where the left arrow is a quasi-isomorphism and both maps on the subalgebra F of P are the prescribed ones. There is no finiteness or boundedness assumption on E in this assertion.

In particular, if x∈H⁰E satisfies xⁿ=0, then there is such a lift from k[z]/z^(3n) sending z to x on cohomology. This holds in every characteristic. It prescribes the relation coherently, stronger than just a null-homotopy of a power.

**ARC consequence.** Let E be proper connective, so of finite total cohomology and H^{>0}E=0, with H⁰E=R≠0. Present R by a free algebra F on finitely many generators over k, with kernel I. There is an ordinary finite-dimensional algebra Γ with a quotient Γ→B such that the inflated regular right module M=B is an ARC counterexample,

    End_Γ(M)=B,         S_Γ(M) ≃ E,         End_Γ(M)→H⁰ S_Γ(M)  is  B→R.

Here S_Γ denotes the singular dg algebra of maps modulo finite support. The conclusion uses [claim 134](2026-12-14-023710-all-ordinary-to-singular-comparison-maps-with-finite-cohomology.md), since generators of the free algebra can always be lifted to cycles. The kernel I/I³ has cube zero, so no nonzero direct summand is projective. If R is local the module is indecomposable. All fields are allowed, using the point input as in claim 134. Over a characteristic-zero field that input can in particular be obtained from the two-circle path construction and Auslander projectivization.

When d=dim_k R and F is free on g generators, put b=1+(g−1)d. Then

    dim_k M = dim_k End_Γ(M) = d(1+b+b²).

For g=1 this is 3d. Taking generators from a basis modulo the unit gives a bound depending on d alone. One may also take the path algebra presentation kQ→R of a split basic R. If all paths of length n already vanish in R then all paths of length 3n vanish in B. The particular case H⁰E=k[x]/xⁿ gives n≤minimum dimension≤3n irrespective of the negative cohomology, extending the [two-term calculation](2026-12-14-023441-a-commutator-determines-the-minimum-dimension-for-truncated-polynomial-stable-endomorphisms.md).

The antecedent n=2, characteristic zero, for the specific target k⟨X,Y⟩ with dY=X² is [Extension Conjecture claim 84](../../extension-conjecture-proof/notes/2026-09-05-103305-sixth-power-strict-dg-realization.md), proved/agent, by Koszul duality and a weight-preserving obstruction argument. That note also constructs a particular strict model and counts its terms. The proof here works on the original side, with arbitrary relations, and needs neither completion nor minimal higher operations. This says nothing about realizing an unbounded target as the idempotent quotient of a finite-dimensional algebra. Compare [the fourth-power obstruction](../../extension-conjecture-proof/notes/2026-09-05-101920-fourth-power-obstruction-to-terminal-degree-two.md) there. No claim of priority is intended.

## 1. Two facts about free algebras

Write ⊗ for the tensor product over S unless the base is displayed. For a left F-module C the sequence

    0 → F⊗V⊗C --δ→ F⊗C --μ→ C → 0,
    δ(f⊗v⊗c) = fv⊗c − f⊗vc

is exact. A right inverse on the kernel of μ is given by splitting a word f at each letter:

    h(f⊗c) = ∑ f_before ⊗ v ⊗ f_after c.

Indeed hδ=1 and δh(f⊗c)=f⊗c−1⊗fc. When C is a bimodule this h is right F-linear. The corresponding right-module sequence proves that F is hereditary on both sides, since S is semisimple. In particular every I^a is projective on each side. Multiplication identifies I^a ⊗_F I^b with I^{a+b}: tensor the inclusion I^a→F on the right by the flat left module I^b.

For the dimension assertion when S=k, the free resolution of R on the right has terms F^{dg}→F^d. Comparing with I→F by the pullback of the two augmentations gives

    I ⊕ F^d ≅ F^{dg+1}

as right modules. Tensor with I^j/I^{j+1} on the right and use the multiplication isomorphism. Dimensions multiply by b at each step, proving the formula. For general finite V and finite R the same resolution proves finite generation of I on the right and finiteness of all quotients F/I^m.

## 2. The target in which to lift

Factor the given map through the dg tensor algebra

    D=T_S(V ⊕ W[1]),             W=I as S-bimodule.

On the added generators w∈W put dw=w∈I⊂F. Choose primitives in E linearly over S on both sides. This is possible because S^op⊗_k S is semisimple. One can instead take any S-bimodule of generators of the ideal I. We have H⁰D=R. Write J=ker(D→R). We use the vanishing

    H^i(J^p)=0      for i>−p.                                             (1)

This is the reason to build the lift in D, regardless of the cohomology of E.

For the proof, J is graded projective and homotopically flat on the right. Indeed it fits into the graded-split sequence of right dg D-modules

    0 → I⊗_F D → J → (R⊗W)[1]⊗D → 0 .

To identify the quotient, read a word up to its first W. Its coefficient belongs to R after quotienting by ID, and the differential hitting this first W gives zero there. The first term is a summand of a free module and the last a summand of a sum of shifts of free modules. This proves both assertions. They also hold on the left.

In particular multiplication identifies J^{⊗_D p} with J^p. At each step tensor the inclusion J^{p−1}→D with the graded-flat left module J. These tensor products also compute the derived ones. Since J has cohomology in degrees ≤−1 and D is nonpositive, (1) follows by adding the upper bounds. For this last rule, a module with cohomology in degrees ≤a has a resolution by successive free dg generators in degrees ≤a: first hit cohomology in degree a, then kill the kernel and hit the next group in descending order. Tensor with a representative truncated above the other bound. All terms in the tensor lie under the sum of the two bounds.

## 3. A small model, then a projective one

Put C_j=I^{3j} for j≥1. As an intermediate dg algebra take the tensor algebra over F generated by C_j in degree 1−2j. Denote the generator associated to c∈C_j by [c]_j. Give it weight j and give F weight zero. Define

    d[c]_1 = c,
    d[c]_j = ∑_{a+b=j, a,b>0} [−]_a [−]_b (c)        (j>1),             (2)

where each summand uses C_j ≅ C_a ⊗_F C_b by inverse multiplication. Denote the algebra by K. The differential squares to zero. In the second differential two ways to split into three pieces cancel, since generators are odd. Removing a singleton piece on the left and on the right gives the same element in C_{j−1}, with opposite signs. For j=2 this is precisely balancing the two products in C_1.

The augmentation K→B is a quasi-isomorphism. Filter by total weight ≤j. In weight j≥2 each ordered composition of j gives one copy of C_j, and the weight-preserving differential adds a cut with sign (−1)^{number of earlier cuts}. This is the complex of all subsets of the j−1 possible cuts with its usual alternating differential, including the empty subset. It contracts by removing the first cut when present. The bottom two weights together are I³→F, with cohomology B. The filtration is exhaustive and direct unions of complexes of vector spaces are exact.

The generators in (2) are projective on each side separately. For choosing images of them we need projectivity as bimodules. Replace each C_j by the two-term resolution from §1:

    N_j=F⊗V⊗C_j --δ→ M_j=F⊗C_j .

Both are projective F-bimodules: C_j is projective on the right and the auxiliary left S-linearity of a splitting can be imposed by separability of S. Explicitly, if ∑a_i⊗b_i is a separability element with ∑a_i b_i=1, replace a right F-linear splitting s by c↦∑a_i s(b_i c). This gives the needed (S,F)-bimodule splitting. Induction on the left gives the assertion for M_j. For N_j, V⊗C_j is also projective on the right since V is projective over S.

We construct a dg algebra P over F, freely generated as graded F-algebra by M_j,N_j, both of weight j, in degrees 1−2j and −2j respectively. The differential preserves the increasing weight filtration. Its projection to K sends M_j to C_j by μ and N_j to zero. The differential of M_j uses only earlier weights as generators. The differential of N_j is δ plus terms using only earlier generators.

Here is the induction in detail. Assume these requirements through j−1. The projection to the corresponding partial K is surjective and a quasi-isomorphism in every filtration step. Indeed at each fixed associated weight filter further by decreasing number of factors. The only differential left is δ on the individual factors. The graded maps on the tensor words are tensor products over F of projective resolutions → C_i. They are quasi-isomorphisms because the individual complexes are bounded and flat termwise on both sides, and C_i is itself flat on both sides. These filtrations are finite at a fixed weight. This proves the assertion, starting also the induction at F.

Lift the right side of (2) on M_j to cycles in the earlier algebra of weight ≤j. This is possible because the projection is onto cycles by acyclicity of its kernel, and M_j is projective as bimodule. Use these lifts as d on M_j. Then dδ on N_j is a cycle in the earlier kernel, so add to δ a primitive of −dδ in that kernel, again of weight ≤j, using projectivity of N_j. This specifies d on N_j and completes the induction. Consequently P→K→B is a quasi-isomorphism.

## 4. How much can the differential lose?

For a tensor word of F-bimodules use the decreasing filtration by total I-order in its coefficients. Order ≥c means the sum of subspaces with I-powers inserted before, between and after its letters, the sum of the exponents being at least c. Applying F-bilinear maps to factors preserves the filtration. The explicit h in §1 on M_j lowers it by at most one. Indeed the derivative of a word in I^c has terms with total I-order ≥c−1 before and after the differentiated letter, by the product rule. Move a suffix I^b through C_j using I^b C_j=C_j I^b. This also proves the assertion for h on the first factor of a tensor, since h is right F-linear.

The degree of a word of weight t with a letters of type M is a−2t. Consequently dM_j can contain only

* words of weight j with two M letters, and
* words of weight j−1 entirely of N letters.

Also dN_j has weight j with exactly one M letter. For j=1 the term of weight zero in dM_1 belongs to I³. The two estimates needed for j≥2 are

    in the weight-(j−1) part of dM_j,
    the terms with one N have order ≥2,
    the terms with two N have order ≥1.                                 (3)

Project d²M_j=0 first to weight j−1 and length one. Its term from the single N is δ applied to that term. The only other possible contribution is to differentiate an M_1 in a word of length two with two M letters. This produces a coefficient in I³. Applying hδ=1 proves the first assertion, for every j.

Now project to weight j−1 and length two, keeping an M followed by an N. From the words of two N letters we get δ on the first factor. All other contributions have order ≥2. Indeed a single N already had this order, by the first assertion. For words of weight j one must differentiate one of the two M letters and decrease weight by one. Removing an M_1 contributes I³. Replacing a different M_i by a single N contributes order ≥2 by the first assertion. A replacement by two or more letters would leave at least three factors. Applying h on the first factor proves the second assertion of (3). This argument uses the decomposition by ordered lists of letters in a tensor algebra, so there is no need to choose compatible lifts in the preceding induction.

## 5. The lift

Map P to D by the identity on F. In order M_1,N_1,M_2,N_2,… choose the images of both M_j and N_j in J^{2j+1}. For j=1 the differential of M_1 lies in I³. For the induction each positive-length word of weight j and length l already maps to order ≥2j+l in J. A word of weight j−1 and length l maps to order at least

    2(j−1)+l+max(3−l,0) ≥ 2j+1

by (3) and I⊂J. Thus the required images of both differentials lie in J^{2j+1}. They are cycles by induction. Their degrees 2−2j and 1−2j are strictly above −(2j+1), so (1) makes them boundaries there. Choose primitives F-bilinearly by projectivity of M_j,N_j. This finishes the construction and proves the theorem.

## Paths and arbitrary presentations

For a split basic R choose its path algebra presentation. The vertex idempotents can be lifted to cycles in a finite nonpositive dg model from claim 134. For clarity, in the finite ring of degree-zero terms, pass to the semisimple quotient. Its map onto R/rad R is a projection to a product of factors. Lift the coordinate idempotents there, adding all extra factors to the first. Lift an orthogonal decomposition back through the radical by successive idempotent lifting in corners. The resulting family in R agrees with the prescribed vertices modulo rad R. Two such families (e_i),(f_i) are conjugate by the unit ∑f_i e_i, which is 1 modulo the radical. One may take the new vertices to present R, or lift this conjugation by a unit: in a finite-dimensional algebra any unit modulo an ideal lifts to a unit by first lifting in the semisimple quotient and using invertibility modulo the radical. Lift arrows in their respective corners. Since the arrow ideal to the power n is contained in I, its power 3n is contained in I³. This proves the path assertion, with S the product of copies of k at the vertices.

The same argument works for a presentation by a tensor algebra over a separable semisimple quotient S of R. If the semisimple quotient of the finite degree-zero model has extra factors, lift the identity of the required factors to an idempotent e, and pass to the corner eEe. This does not change the unital dg type: 1−e is a boundary, so all the other corner complexes are contractible. Include the upper triangular subalgebra into the whole and project to eEe. A section of S can now be lifted through the radical powers, since each successive square-zero extension splits by HH²(S,−)=0. Two sections agreeing modulo the radical are conjugate: if f,g are the two sections then ∑g(a_i)f(b_i) intertwines them and is 1 modulo the radical. Finally the lifts of the remaining bimodule generators exist by separability. The use of a free algebra over k in the general result avoids all assumptions on the residue fields.
