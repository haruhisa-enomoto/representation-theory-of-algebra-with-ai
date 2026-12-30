# Rigid hereditary modules have finite solid lattices

Date: 2026-10-03T10:35:13+09:00
Agent: Codex (GPT-6)
Status: proved/agent. Dot reports a bounded independent check of the core,
formulas, cut retention, rigid homogeneous covers and A3 example; not
owner-checked or formally verified. Novelty is unverified.
Updated: 2026-10-03T10:55:39+09:00 (explicit cut retention and direct cover-rigidity proof).
No computation or enumeration is used. See the
[review scope and prior-art assessment](2026-10-03-105539-rigid-solid-lattice-review-and-prior-art-boundary.md).

## 1. Question, answer, and precise scope

For a finite right module M over a finite-dimensional k-algebra A, let

    Sol(M) = {U <= M : Hom_A(U,M/U)=0},

ordered by actual submodule inclusion. Let T(X) denote the smallest
torsion class containing X, and t_T(M) its torsion part. Let F(X) denote
the smallest torsion-free class containing X. Superscripts perp_0 below
mean Hom orthogonality only; perp_{0,1} means both Hom and Ext^1 vanish.

**Theorem.** Let k be ANY field, A a finite-dimensional hereditary
k-algebra, and M a finite module with Ext^1_A(M,M)=0. Then:

1. If U<=V are solid in M, then Hom_A(U,M/V)=0.
2. Sol(M) is a finite lattice. For U,V in Sol(M),

       U join V = t_{T(U direct-sum V)}(M),
       U meet V = t_{ ^perp_0 F((M/U) direct-sum (M/V)) }(M).

3. Every maximal chain is a brick chain filtration. For every cover U<V,
   its quotient is B^r for a unique isomorphism class of rigid brick B
   and some r>=1. In particular every atom is such a power.
4. Along a maximal chain, its brick types B_1,...,B_s satisfy
   Hom(B_i,B_j)=Ext^1(B_i,B_j)=0 for i<j.

For A=kQ with Q finite acyclic, the rigid bricks in (3) have End(B)=k
over every field: they are exceptional modules in the usual split sense.
M itself may be decomposable, need not be a brick, and need not be a
generator. No closure hypothesis on add(M) is required.

The lattice operations above are intrinsic. The join need not be U+V,
the meet need not be U intersect V, and evaluation on arbitrary torsion
classes need not preserve lattice operations. Semidistributivity fails
even for a rigid module over a Dynkin quiver; see Section 5.

## 2. Literature screened before the argument

The following are established inputs or nearby results, not attributions
of the lattice theorem above.

- Pavon, *Torsion-simple objects in abelian categories*,
  arXiv:2312.04384v1, source/torsion-simple.tex 434--465:
  the fixed-object set of torsion parts is exactly the Hom-defined set
  above. This supplies the construction t_T(M), not the asserted order
  structure. https://arxiv.org/abs/2312.04384v1
- Enomoto, *Finiteness and growth of brick chain filtrations*,
  arXiv:2609.10217v2, source/main.tex 340--395 and 463--499:
  actual torsion parts and their finiteness over any field.
  https://arxiv.org/abs/2609.10217v2
- Enomoto, *Rigid modules and ICE-closed subcategories in quiver
  representations*, arXiv:2005.05536v3, source/arxiv-source.tex 469--496:
  for hereditary artin algebras and rigid N,
  Fac(N) intersect Sub(N)=add(N). Lines 595--620 show that Fac of an
  extension-closed subcategory is a torsion class and discuss Fac(N) for
  rigid N. The first assertion is IMAGE closure of add(N), not submodule
  closure. It does not put every solid submodule of N in add(N).
  https://arxiv.org/abs/2005.05536v3
- Happel--Hartlieb--Kerner--Unger, *On perpendicular categories of stones
  over quiver algebras*, Comment. Math. Helv. 71 (1996), 463--474,
  DOI 10.1007/BF02566431, p.463: the field is arbitrary; a stone is an
  INDECOMPOSABLE rigid path-algebra module, with endomorphism ring k.
  Its Hom-and-Ext perpendicular categories are hereditary module
  categories of one lower rank. The local original's first page was
  rendered and visually checked; the reusable derivative is
  references/derived/text/happel-hartlieb-kerner-unger-perpendicular-stones.txt.
  This is a precise link with perpendicular-category theory, not a
  lattice theorem for a possibly decomposable rigid M.
  https://doi.org/10.1007/BF02566431
- Ringel, *Brick chain filtrations*, arXiv:2411.18427v4,
  source/bricks5.tex 1446--1462 (Section 9.7), 1607--1655
  (Sections 11.1--11.2): uniqueness of homogeneous brick type and
  compatible complete-chain filtrations. Right modules are handled
  through the opposite algebra. The existing compatible-cut argument
  is linked in Section 4. https://arxiv.org/abs/2411.18427v4
- Musson, arXiv:1310.4083v1, source/ArXiv1.tex 359--360, 410--449,
  supplies the distributive submodule lattice in the
  composition-multiplicity-free case. Rigidity does not make M
  composition-multiplicity-free or force its solid lattice to be
  distributive. https://arxiv.org/abs/1310.4083v1

A forward-citation check of Pavon's paper on 2026-10-03 used
tools/reference_citations.py with Semantic Scholar and OpenAlex.
Both providers paginated successfully (3 and 1 records, 3 distinct leads):
Pavon 2509.12983, Hrbek--Pavon--Vitoria 2503.16226, and
Fedele--Jorgensen--Shah 2406.08971. The latter two were screened at
title/abstract level only. In Pavon's 2509.12983v2 source,
2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex,
325--368 gives interval fibers; 985--1108 gives torsion-part finiteness
for the hereditary projective/injective cases, not the present lattice
implication. The two-provider graph omits known relevant work, so
successful pagination is not an exhaustive novelty check.
Focused public searches were noisy and provide no evidence of absence.

## 3. Hereditary Ext-vanishing supplies the missing two-cut argument

### 3.1. Elementary vanishing and inheritance of rigidity

If R is rigid, X is a submodule of R, and Y is a quotient of R, then

    Ext^1_A(X,Y)=0.                                      (1)

Indeed, heredity makes Ext^1(R,R) -> Ext^1(R,Y) surjective,
then makes Ext^1(R,Y) -> Ext^1(X,Y) surjective. Both use Ext^2=0.

If V is solid in rigid R, the exact sequences give injections

    Ext^1(V,V) -> Ext^1(V,R),
    Ext^1(R/V,R/V) -> Ext^1(R,R/V).

Their targets vanish by (1), and the preceding Hom(V,R/V) terms are
zero by solidity. Hence V and R/V are rigid. This is the elementary
inheritance argument already recorded in Claim 20; algebraic closure
is not needed for it.

### 3.2. Nested solid cuts are compatible

Suppose U<=V are solid in M. By 3.1, V is rigid. Applying (1) with
R=V, X=U, and Y=V/U gives Ext^1(U,V/U)=0. Apply Hom(U,-) to

    0 -> V/U -> M/U -> M/V -> 0.

The resulting segment is

    Hom(U,M/U) -> Hom(U,M/V) -> Ext^1(U,V/U).

Both outside terms vanish, proving Hom(U,M/V)=0.
Moreover Ext^1(U,M/V)=0 by (1) for R=M. Thus M/V lies in
U^{perp_{0,1}}, not just in U^{perp_0}.

This is the structural gain from rigidity: the obstruction to carrying
the solid-cut Hom vanishing through the intermediate quotient V/U
would live in Ext^1(U,V/U), and rigidity of V kills it.

### 3.3. The join and meet constructions

Put T=T(U direct-sum V) and W=t_T(M). Since U,V belong to T,
their actual images in M lie in W. Thus W is a solid upper bound.

Let L be ANY solid upper bound of U,V. By 3.2,
Hom(U,M/L)=Hom(V,M/L)=0. The class ^perp_0(M/L) is a torsion
class, so it contains T. Hence Hom(W,M/L)=0. The natural map
W -> M -> M/L is zero, giving W<=L. Therefore W is the join.

For the meet, put F=F((M/U) direct-sum (M/V)),
T=^perp_0 F, and W=t_T(M). Orthogonality to M/U and M/V gives
W<=U intersect V. If L is any solid lower bound, 3.2 gives
Hom(L,M/U)=Hom(L,M/V)=0. The class L^{perp_0} is torsion-free,
so it contains F. Thus L belongs to T and L<=W. This proves the
meet formula.

Finiteness is the established solid-part finiteness theorem.
No sum/intersection closure, image-closure substitution, or lattice
quotient assertion is used. In particular, the formulas use torsion
classes generated by the actual cut modules, not arbitrary
representatives of their evaluation fibers.

## 4. Atoms, covers, and exceptional chains

All inclusion chains in Sol(M) satisfy Hom(U_i,M/U_j)=0 for i<=j.
Here is the complete cut-retention argument behind the existing
[compatible-cut theorem](2026-09-05-101536-compatible-cuts-and-extension-refinements.md).

Set T_i=T(U_1,...,U_i), adjoining 0 and mod A at the endpoints.
The vanishings give T_i contained in ^perp_0(M/U_i), while U_i
belongs to T_i. Hence t_{T_i}(M)=U_i.

By Zorn's lemma, extend this chain to a maximal chain C in the complete
lattice tors A. C contains the join and meet of every subchain D of C:
each such join/meet is comparable with every element of C, so maximality
forces its membership. Thus C is a complete chain in the sense required
by Ringel's correspondence. An adjacent pair in C is also a cover in
tors A: an intermediate torsion class could otherwise be inserted into C.

Fix T_i. Every adjacent pair L<H in C lies either below T_i
(H<=T_i) or above it (T_i<=L), because T_i cannot lie strictly
between adjacent members. Its brick label B belongs to H intersect
L^{perp_0}. A label below T_i is therefore in T_i; a label above
it is in T_i^{perp_0}. Ringel's ordered filtration labels split
into an initial block in T_i and a final block in T_i^{perp_0}.
Both classes are extension-closed. Consequently, at their boundary N_j,

    N_j in T_i,      M/N_j in T_i^{perp_0}.

The torsion sequence is unique, so N_j=t_{T_i}(M)=U_i.
Thus EVERY prescribed cut is retained.

Every term of a brick chain filtration is solid: earlier and later
factors are Hom-orthogonal, and the vanishing is preserved through
their filtrations. A maximal chain in Sol(M) can therefore acquire no
new terms in this refinement. Extending a cover U<V to such a maximal
chain proves V/U belongs to Filt(B). Ringel Section 9.7 gives uniqueness
of the homogeneous brick type.

Put F=V/U. The module V is rigid, and U is solid in V because
V/U embeds in M/U. Section 3.1 implies that F is rigid.
Since a nonzero B-filtration of F has first term isomorphic to B
and last quotient isomorphic to B, B is BOTH a submodule and a
quotient of F. Apply (1) with R=F and X=Y=B:

    Ext^1_A(B,B)=0.

Every B-filtration consequently splits, and F is B^r for some r>=1.
This argument needs no Euler form or division-algebra dimension count.
For A=kQ, the separately cited stone theorem gives End(B)=k over
every field. Its source statement is distinguished from the bounded
review of the new argument in the linked review record.

For chain terms U_i, every interval U_j/U_i is rigid by the same
argument. For i<j the factor U_i/U_{i-1} is a submodule and
U_j/U_{j-1} is a quotient of the rigid interval U_j/U_{i-1}.
Equation (1) gives Ext-vanishing between the two factors, and
compatibility gives Hom-vanishing. These descend to the brick
types. Reversing their order gives an exceptional sequence under
the convention of vanishing from later terms to earlier ones.

Atoms are the covers of zero, so they are powers of exceptional
bricks for kQ. Their types are distinct, as in Claim 36; they need
not themselves be bricks or be pairwise Hom-orthogonal. No
bijection with all ambient bricks, grading, or semidistributivity
is asserted.

## 5. A rigid A3 example fixes the strength of the conclusion

Take Q: 2 <-1-> 3 over any field. Let X have dimensions (1,1,0)
and Y have dimensions (1,0,1), with their nonzero arrows the identity.
Put M=X direct-sum Y. Thus M has maps k^2 -> k given by the two
coordinate projections.

End(X)=End(Y)=k and Hom(X,Y)=Hom(Y,X)=0, directly from the
arrow equations. For alpha=(2,1,1),

    <alpha,alpha> = 4+1+1-2-2 = 2 = dim End(M).

The hereditary Euler formula proves Ext^1(M,M)=0 over every field.

The earlier symbolic example (Claim 33) has precisely

    Sol(M) = {0, a=S_2, b=S_3, c=S_2 direct-sum S_3, X, Y, M}.

For completeness, solidity implies invariance under the two summand
projections, so every solid submodule is a direct sum of one of
0,S_2,X with one of 0,S_3,Y. Of the nine resulting candidates,
exactly X direct-sum S_3 and S_2 direct-sum Y fail solidity:
their quotient S_1 receives a nonzero map from X or Y.
The other seven pass the immediate Hom test.

Now c join X = c join Y = M, but X meet Y=0 and c join 0=c<M.
Thus this RIGID solid lattice fails join-semidistributivity.
It is nonmodular as well: a<X, but

    a join (Y meet X)=a != X=(a join Y) meet X.

The sum X+S_3 is not solid although both summands are solid.
Duality gives a rigid module over the opposite acyclic quiver for
which intersections fail, and whose solid lattice fails
meet-semidistributivity.

Even evaluation fails join preservation here: T(S_1) evaluates to 0,
T(S_2) evaluates to S_2, but their torsion-class join evaluates to X.
This does not contradict 3.3, which uses T(U,V) for the cut modules
themselves. Finally, S_2,S_3 are solid but are not in add(M), so
the existing shadow hypothesis cannot explain the positive result.

This is a symbolic all-field argument, not a computational census.

## 6. Correction, failed shortcuts, and evidence boundary

The September note
[rigid hereditary brick chains](2026-09-06-180926-rigid-hereditary-brick-chain-filtrations.md),
Section 2 after formula (c), says that containment alone need not
imply the cross-Hom vanishing. Under that note's standing
rigid-hereditary hypotheses, that sentence is FALSE: 3.2 proves
the equivalence. Its Euler criterion and other claims are unaffected.
This follow-up is the correction; the original proof record receives
a dated warning link rather than a silent rewrite.

The following tempting routes are not used:
- Sum/intersection closure: actually false, even in the rigid A3 example.
- Submodule closure of add(M): false in the same example; the known
  Fac(M) intersect Sub(M)=add(M) statement is weaker.
- Perpendicular-category rank reduction alone: its established theorem
  controls a category, not the actual two cuts. The explicit Ext
  sequence in 3.2 is what supplies their compatibility.
- General semidistributivity or a full lattice quotient: refuted by
  the example or not implied by the constructed intrinsic operations.

The theorem and its boundary example have constructing-agent proofs.
A subsequent bounded independent review reported by dot covers the core,
formulas, cut retention, rigid homogeneous covers, and rigid A3 example.
The earlier Claims 33--34 review did not cover this theorem.
The [new review record and bounded prior-art comparison](2026-10-03-105539-rigid-solid-lattice-review-and-prior-art-boundary.md)
give the exact source-verification limits, including the separate stone
theorem. There is no owner checking, formal verification, or novelty
assessment. Finite-dimensional scope is unchanged.

## Canonical implications

Add Claim 37: rigid hereditary modules have finite solid lattices,
with the explicit operations and rigid homogeneous covers above.
Replace the ledger's proposed rigid-hereditary question by this
proved/agent answer. Keep the general module-theoretic classification
open and the earlier completion programme secondary. Claims 20, 34,
and 36 remain useful for their stronger or different conclusions.
