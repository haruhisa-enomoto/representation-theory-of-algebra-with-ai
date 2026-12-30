# The new meshes are the radical layers of induced defects

Date: 2026-12-16T11:05:22+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Use the finite extriangulated hypotheses of
[the categorical proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). Let B ⊆ C be closed under both
deflations and inflations, with the inherited extriangles. Use the
symmetrically normalized mesh matrix K of C with arrows in degree one
and pairs in degree two. Let S be its Schur complement on B, eliminating D = ind C ∖ ind B
as in [the restriction theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md). The following results identify
the outputs of that theorem.

Take an AR extriangle of B

    a → M → y ⇢

and regard it as an extriangle of C. Let F be its contravariant defect
in C, i.e. the cokernel of C(−,M) → C(−,y). Write ℓ for its Loewy
length, the least j with rad^j F = 0. Then:

1. The column of S at y has its unique positive term of positive
   degree at **a = τ_B y**, of degree **ℓ + 1**. The negative terms,
   summed without their degrees and with the usual valuation scaling,
   give precisely the multiplicities of M.
2. F is a brick with simple top at y and simple socle at τ_C⁻¹ a.
   Its radical and socle filtrations coincide in reverse:
   rad^j F = soc^{ℓ−j} F. The eliminating column records all its
   radical layers. The eliminating row records the dual defect.
3. More generally induction embeds the abelian defect category of B
   as a wide subcategory of the defect category of C. The two
   descriptions by perpendicularity in §2 apply to the entire image.
4. The [intrinsic categorical bijection](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md) is the
   [periodic sorting bijection](2026-12-16-104941-what-the-reflections-remember-about-restriction.md), with the same matching of
   omitted vertices after forgetting degrees.

The identification in item 1 concerns matched columns and, dually,
matched rows. We do not identify the remaining block from injectives
to projectives with the irreducible maps in B. The boundary quotient
removes that block.

## 2. A wide subcategory of defects

Use finitely presented contravariant functors for mod C and denote by
Def C its Serre subcategory of functors vanishing on the projectives.
These are the contravariant defects, equivalently mod(C/[P]). Indeed
a presentation C(−,V) → C(−,Y) of such a functor gives a deflation
V → Y, by factoring a projective deflation and cancelling. Use
Def Cᵒᵖ for the covariant counterpart. Write Δ_C for the exact
contravariant equivalence between the two furnished by
[Lin's defect duality](https://arxiv.org/abs/2007.15806v1)
(source, lines 591–632).
It exchanges the two defects of the same extriangle, and
Δ_C S_x = S^{τ_C x} in notation for the contravariant and covariant
simples.

For the inclusion j of B use induction j_! on contravariant functors,
and j_!^op on covariant functors. Take a presentation by representables
in B, use the same map between representables of C, and take its
cokernel. This is left adjoint to restriction by Yoneda, and restricting
back gives the original functor, so induction is fully faithful.
It sends defects to defects since B-extriangles are C-extriangles.
Moreover

    Δ_C j_! ≅ j_!^op Δ_B                    on Def B.                 (1)

Indeed, represent a morphism of contravariant defects by a morphism of
extriangles in B, by lifting between the presentations and completing
the square. In both constructions the resulting map on covariant
defects is induced by the first map of the same diagram in C. This
also gives compatibility with changes of presenting extriangles.
Thus induction on defects is exact: both inductions are right exact
and (1) supplies left exactness.

Inside Def C its image has the following two descriptions. Each line
alone is necessary and sufficient, for every x outside B:

    Hom(F,S_x) = Ext¹(F,S_x) = 0                      in mod C,
    Hom(Δ_C F,S^x) = Ext¹(Δ_C F,S^x) = 0              in mod Cᵒᵖ.     (2)

It matters that one tests in the full functor categories, including
simples at the respective boundaries. Indeed the first line says
exactly that the first two representing objects of a minimal projective
presentation belong to B. The second map of the corresponding
extriangle is a deflation with middle in B. Its first term therefore
also belongs to B, proving sufficiency. Necessity follows from the
presentation defining induction. The second line follows by (1).
The first description gives extension closure by the long exact
sequence, so the exact fully faithful image is wide.

Thus the simple defects of B become a family of pairwise Hom-orthogonal
bricks in Def C. At a boundary removal in the categorical recursion,
Def(C⁺) is a Serre subcategory of Def C: the two successive ideal
quotients on its contravariant side kill I and P together. In particular
the common recursive parameters produce a descending sequence of
wide subcategories in one fixed abelian category by alternating these
two constructions.

## 3. Computing the entire induced simple

Use the notation of §1 and write c_x for the length of the residue
division ring at x. Let

    G = K_DD⁻¹,    R = −G K_DB,    L = −K_BD G.

All three are nonnegative. Set h_y = e_y + R_{−,y}, using disjoint
B and D coordinates. We claim

    (h_y)_x = √(c_x/c_y) Σ_{j≥0} [rad^j F / rad^{j+1} F : S_x] t^j.   (3)

The functor F = j_! S_y^B has simple top S_y. Its restriction to B
is S_y^B and hence its radical vanishes on B. All its layers vanish
on P. Let v be the right side of (3), so v_B = e_y. We show

    (K v)_D ≥ 0.                                                      (4)

Here is the slight change to the
[radical-layer calculation, §5](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#5-failure-of-closure-gives-a-finite-column)
needed at the initial vertex. Write V_j for the sum with multiplicities
given by the j-th layer, so V₀ = y, and write [−]_D for discarding
summands in B. In C/[B] the functor rad F has presentation by

    [τ_C y]_D → [θ⁺ y]_D,

where θ⁺ y is the ambient AR middle. Indeed rad F consists of
radical maps into y modulo those factoring through an object b of B
with radical last map b → y, by right almost splitness inside B.
The ambient sink gives surjectivity, and if a composite factors in
the indicated way, lift the radical last map to the ambient sink
and subtract. The weak kernel property gives exactly the displayed
presentation. It is stable under perturbation in the radical squared:
any such perturbation of its map factors through that map with radical
second factor, by the ambient source property after quotienting.

Consequently V₁ = [θ⁺ y]_D, and the induction on presentations in
the cited calculation applies starting with rad F. The functor
rad F and its subfunctors are annihilated by [B], so the radical
filtrations agree with those computed on the quotient. At each step
the relation object is [τ_C V_{j−1}]_D, and reducing the presentation
by the degree-one part can discard some of its summands. This gives

    V_{j+1} ≥ [θ⁺ V_j]_D − [τ_C V_{j−1}]_D             (j ≥ 1),

which proves (4) with the symmetric normalization. No summand in D
is an endpoint of an ambient empty mesh because B is closed both ways.
If the ambient mesh at y itself is empty, both endpoints lie in B
and (3) is immediate.

Now put w = (K v)_D. Then

    v_D = R_{−,y} + G w.

Every column of G has a positive coefficient at a vertex of P by
[§4 of the restriction theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#4-why-paths-from-the-boundary-suffice).
Since v vanishes on P, no nonzero w ≥ 0 is possible. This gives (3).
Dually the row k_a = e_aᵗ + L_{a,−} records the radical layers of
Δ_C F normalized by √(c_x/c_a).

## 4. Recovering translation and Loewy length

The unmatched columns and rows of S are the projectives and injectives
of B by the singleton tests of the restriction theorem. Let the S-pair
ending at y start at b, with degree n. The proof of
[rigidity, §5](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient)
matches the entire eliminating row k_b starting at time zero to the
column h_y ending at time n by the original successor operation.
In particular b at time zero contributes its successor τ_C⁻¹ b at
time two to h_y. This gives a composition factor of F there by (3).
Hence Δ_C F has a composition factor at b. Its restriction to B is
simple at a, so b = a.

If n = 2 the only contributing pair is the ambient pair from a to y.
If n > 2, the last nonzero radical layer of F is exactly the single
copy at τ_C⁻¹ a in degree n−2. Indeed no earlier successor is possible
and k_a starts with coefficient one. The multiplicity is one also
because Δ_C F restricts to a simple at a. Thus ℓ = n−1. All matched
terms of k_a and h_y occur in complementary layer degrees adding to
n−2. For n > 2 the endpoints have c_a = c_y by the integral scaling
in the restriction theorem (the only exception allowed there is an
unchanged original empty pair). The contributing ambient pairs have
equal c at their two ends. The normalized equalities therefore give

    [rad^j F / rad^{j+1} F : S_x]
       = [rad^{ℓ−1−j} Δ_C F / rad^{ℓ−j} Δ_C F : S^{τ_C x}].           (5)

The case n = 2 is immediate. Under an exact duality radical layers
correspond to socle layers. Thus rad^j F and soc^{ℓ−j} F have the
same length and the former is contained in the latter, proving
equality. The socle is simple at τ_C⁻¹ a as asserted.

## 5. Recovering the middle

For an extriangle ξ let [ξ] mean the sum of the two endpoint classes
minus the middle class in the split Grothendieck group. We use the
defect reduction of [Zhou–Zhu, *Auslander–Reiten relations and local
finiteness in extriangulated categories*](https://arxiv.org/abs/2611.16277v1),
source lines 638–769.
Their incoming finiteness holds by finite type. Removing a simple
quotient S_x of the contravariant defect subtracts the AR relation at
x and leaves an extriangle with defect the kernel. Iteration to zero
defect, hence a split extriangle, gives

    [ξ] = Σ_x [F_ξ : S_x] [AR_C(x)].                                 (6)

For the present ξ this is exactly multiplication of (3) by K at
t = 1, with coordinate z scaled by √(c_z/c_y). Indeed the original
column at x represents its AR relation with coordinate z scaled by
√(c_z/c_x). No empty mesh with unequal residue lengths is involved
except the case where the entire relation is that original mesh,
which needs no calculation. Since K h_y restricts to S_{−,y} on B,
(6) identifies the column at 1. Subtracting its already identified
endpoint terms gives the claimed middle multiplicities, even when
a middle summand equals an endpoint. This computation evaluates only
finite columns, never a general inverse at 1.

## 6. Forgetting the grading between steps

We still have to compare the *iterations*. With X = ind B ∖ I_B,
the principal matrix S[X] is polynomial, since each retained row was
matched in S. By §§4–5 and their duals, replacing each arrow degree
by 1 and each pair degree by 2 gives precisely the ordinary matrix
of B⁺. Indeed a surviving pair is exactly a pair whose two ends
survive, by §4 of the categorical proof. Irreducible spaces between
survivors are unchanged by an ideal quotient by other indecomposables,
since maps through those objects already belong to the radical squared.
The same holds for residue division rings.

Here is why this replacement is legitimate. Take a polynomial graded
mesh K satisfying the hypotheses of the restriction theorem. Suppose
the ordinary grading K° just described also satisfies them. Then the
two closure systems and, for each common restriction, the pairs and
total arrow weights on matched rows and columns are independent of
which grading we use.

First, the path test of §§3–4 of the restriction theorem is independent
of the degrees. Give the individual arrows in its expansion two
degrees, (d,1) if the original degree was d. A rotated arrow has
degrees (n−d,1) across a pair of degrees (n,2). Use the very same
expanded arrows and rotations for the ordinary grading, adding the
parallel multiplicities. The relations are homogeneous in both
degrees, and existence of a nonzero path after killing vertices is
unchanged. This proves the closure assertion. It also identifies
which rows and columns are matched after restriction by the
single-vertex deletion tests.

To identify the partners, use the bivariate matrix with these degrees
and variables t,u. All elimination series are well defined. The two
degrees of a nonconstant monomial are bounded by constant multiples
of one another by finiteness of K. Thus forgetting either degree is
locally finite, even for inverse series. The three eliminating matrices
G,L,R are coefficientwise nonnegative in both degrees for a common
restriction. Indeed one may tag summands by both degrees in §3(ii) of
the restriction theorem. Equivalently substitute t = s^N and u = s
for each positive integer N. The path implication there gives the
three signs for every N, without requiring a strict inequality for
the new grading. Each fixed bidegree is isolated from all others of
the same resulting degree for N sufficiently large, by the bounds
just given.

For a matched column y of the restriction, its R-column in the ordinary
grading is polynomial by the endpoint lemma. By nonnegativity so is
the bivariate R-column. Thus the bivariate Schur column itself is
polynomial. Choose N large enough to separate all its bidegrees.
The two-endpoint proof of §5 of the restriction theorem applies to
this substituted matrix, since it only uses the three signs, matching
and valuations. Consequently the bivariate column has at most one
positive nonconstant coefficient, and that coefficient must be 1.
Both projections have a positive nonconstant term. They must use this
same term, without cancellation, so the partners coincide and the
total negative weights agree entry by entry. The row statement follows
by transposition.

Apply this observation to S[X] at each stage. The first restriction
has the right partners by §4 and the right middle terms by §5.
In the next step using the ordinary grading gives the same hull
choices and restriction partners. After the next boundary deletion
the rows again come from matched rows and we can repeat. Thus all
successive ungraded recursive choices and partners agree. This proves
item 4 by [reflection transport and comparison](2026-12-16-104941-what-the-reflections-remember-about-restriction.md). In particular
the occurrence matching, projected to objects, is intrinsic.

## Canonical implications

The new translation pairs, middle multiplicities and degrees in the
restriction theorem have categorical meanings. Induction, together
with the Serre inclusions at boundary deletions, places the common
parameters of [claim 38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
inside the abelian category of defects. The categorical and sorting
proofs give the same bijection.
