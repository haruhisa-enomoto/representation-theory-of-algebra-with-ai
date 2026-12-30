# Filling the mapping torus at its homotopy fixed points

Date: 2026-12-16T15:14:23+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a coordinate-free recipe for the [last ARC gluing space](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md). Given an endomorphism f of X take the mapping torus M_f. Put

    T_f = { (v,γ) | γ is a path from f(v) to v }.

Each such pair gives a loop in the mapping torus, going up the cylinder and back by γ. Fill this whole family of loops, that is, take

    R(f) = M_f ∪ʰ_{T_f × S¹} T_f                                         (1)

with the other map projection. For f equal to the q-th power on B=BS¹,

    R(f) ≃ P_q.

In particular this is the homotopy pushout whose cochains give the endomorphisms of the marked extension. The space of homotopy fixed points is crucial. When q=1 it is the free loop space B×S¹. Using only the constant loops loses the derivative. When q=2 it is contractible, and the construction is the same filling as for [doubling on S¹](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md), performed on BS¹. On S¹ itself the homotopy fixed points for doubling are also contractible. For the zero power on B the mapping torus retracts up to homotopy to its vertical circle, and filling contracts it.

## 1. A square with two sections

Here is a general verification and a version allowing partial filling. Take a space T with map g:T→X and a specified homotopy f g≃g. Let

    Z = X ∪ʰ_T X

using g twice. Give Z two maps x,y to X. Use id,id with constant homotopy for x, and id,f with the specified homotopy for y. Then

    X ∪ʰ_Z X ≃ M_f ∪ʰ_{T×S¹} T,                                          (2)

where the loops on the right use that homotopy. To see this, commute the two homotopy pushouts. More explicitly, the two cylinders of the copies of X in Z give two parallel edges with common vertices X,X. Their union is the mapping torus after contracting the first edge to a vertex space X. For each point of T the cylinder of the joining interval in Z is a square. Its two opposite edges run up those two cylinders, its remaining sides are the constant path and the given homotopy. Thus a family T×D² is attached by exactly the displayed loops. These are models for the homotopy pushouts by using mapping cylinders for the attaching maps. This proves (2).

Take now integers a,b and put q=1+ab. Use the unit circle bundle

    T=S(L^a) → B

of the a-th power of the universal complex line. A unit vector in L^a trivializes L^{ab} by its b-th power, so it specifies a homotopy [q]g≃g for the power [q] on B. The two halves of Z in (2) give the two disk bundles of

    Z_a=ℙ(1⊕L^a),      δ=c₁(tautological line),        y=x+bδ.            (3)

Here x denotes projection and y classifies L tensored with the b-th power of the tautological line. Indeed the two charts have zero sections with tautological lines 1 and L^a. On their common unit circle the identification is by the unit vector, precisely the clutching above. Negative exponents use dual lines. The original Z=ℙ(L⊕L^q) is the case a=q−1,b=1, by tensoring the two summands by L.

For b=1 the family T→T_{[q]} is an equivalence. The difference of the two maps B→B in the group model is [q−1]. Thus a homotopy fixed point is a point with a trivialization of that power of the line, giving exactly its unit circle bundle. For a≠0 this is Bμ_{|a|}, the classifying space of the cyclic roots of unity, by the transitive action on the circle with that stabilizer. For a=0 it is B×S¹. This proves (1) and includes all signs.

Write P(a,b) for the space in (2) with (3). When a=1, T is contractible, so P(1,q−1) always fills just the basepoint loop. When b=0, both maps in (3) are projection. The result is fibrewise suspension of the S²-bundle, equivalently the sphere bundle of the real bundle ℂ⊕L^a over B, by stereographic projection on each complex line. In particular P(0,0)≃B×S³, whereas P(0,1) is the 3-connected cover of S³.

There is an exact comparison to the full filling. The b-th power of the vector T→T_{[q]} induces P(a,b)→P(ab,1). Its pointed homotopy cofiber is

    Σ² cofib( S(L^a) → S(L^{ab}) ).                                      (4)

Indeed take the cofiber of the map of the two pushouts on the right of (2). The mapping torus does not change. Stably the result follows by splitting off the projection from T×S¹. For the space assertion directly collapse the common mapping torus in both mapping cylinder models. In a pushout of M_f with T×D² this quotient is T₊∧S². The cofiber of the original map is equivalent to that of the quotient map since the intervening common cone on M_f is contractible. This proves (4), with disjoint basepoints in the intermediate comparison. For a,b nonzero the map in (4) identifies with inclusion of the order |a| roots into the order |ab| roots on classifying spaces. Thus the correction between filling one loop and filling all fixed points is exactly a suspended cyclic-group calculation.

## 2. A difference operator with its two parameters separated

Over every commutative ring R the projective bundle formula gives

    H*(Z_a)=R[x,δ]/(δ²−a xδ),           y=x+bδ,              |x|=|δ|=2.

In particular yδ=q xδ. As a bimodule over the endpoint polynomials this is generated by 1,δ with relations

    (y−x)1=bδ,                      (y−q x)δ=0.                           (5)

The two relations form an injective presentation matrix over R[x,y], by its monic determinant in y. Its cokernel is free on 1,δ over R[x] by reduction in y. The [two-column argument](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md#2-the-algebra-and-the-marked-category) therefore applies verbatim, choosing cocycles for both generators and primitives for (5). It gives the associative algebra

    C*(P(a,b);R) ≃ R⟨t,c⟩/(tc−qct,c²),       dt=b c,    dc=0,              (6)
                  |t|=2,     |c|=3.

In the triangular complex with differential f(x)−g(y), take t=(x,y) and c=−δ in the crossing of degree one. In each positive weight n complement their two terms by (xⁿ,0) and xⁿ in the crossing. Those form an acyclic pair and the remaining differential on tⁿ is b[n]_q c t^(n−1). Constants give the unit. This also verifies (6) algebraically at arbitrary a,b∈R. The map to the full filling induces identity on t and multiplication by b on the crossing generator of (6), as is also seen from (3) by taking the fibrewise power map of projective lines. Take its constant second section version for b=0. Thus (4) accounts for division by b, including over ℤ.

The two distinguished choices are

    a=1, b=q−1      ordinary difference           qⁿ−1,
    a=q−1, b=1      divided difference           [n]_q.

The act of **filling the remaining fixed points divides the difference by q−1**. At q=1 this means the specialization after division, and gives n. For a topological interpretation of divisibility at a fixed integer one uses (4), which also makes sense for b=0.

## 3. All these marked diagrams occur over ordinary finite algebras

We give the realization since b can be a nonunit. The mixed module in (5) then need not be cyclic. Work over R=ℤ[a,b] and allow arbitrary base change. Use the [two-cycle and line construction](2026-12-16-115551-ordinary-realization-of-every-mixed-coordinate-ring-at-polynomial-endpoints.md#3-periods-acting-on-complexes) with one period x at the source and one period y at the target. This construction uses the earlier polynomial point of infinite grade. It produces finite projective algebras and modules over the ground ring. For any fixed integral a,b they are finite free over ℤ.

Use the finite cell module L′ over S=R[x,y] with generators 1,δ of degrees 0,2 followed by u,v of degrees 1,3 and

    du=(y−x)1−bδ,             dv=(y−q x)δ.

Its cohomology is (5). Use L′⊗_S Π in the period construction. The cellular order now differs from the order by degree, so two checks in that argument require care.

First truncate the complex below zero as there. On forgetting the output algebra its terms are projective over the input algebra A₂. Its complex is homotopy equivalent on that side to a finite projective complex in degrees 0 through 3. Indeed Π resolves the projective input G₂A₂ and is bounded above with projective terms, so is split onto that input. Our complex is the cone of the matrix of the two relations, between sums of shifts of Π. Replace each copy by its degree-zero input. The cone is homotopy equivalent to the cone of the induced matrix by the splitting and the usual homotopy for a square commuting up to homotopy. Equivalently restrict to the degree-zero representatives and project after applying the matrix. Only the constant entry −b can remain. The resulting finite complex has one projective summand for each cell in its specified degree. In particular the original complex is contractible below zero in the sense that the identity there equals dH+Hd from a homotopy inverse comparison. On the image of the differential into degree zero, dH is the identity by the degree −1 equation. Thus this image is a projective direct summand of the degree-zero term. Taking the cokernel there gives the required truncation with projective input terms and split discarded tail. It commutes with all base changes and tensoring by input modules. The final regular factor is untouched, as in the cited construction.

Second, use the [map on Hom complexes](2026-12-16-115551-ordinary-realization-of-every-mixed-coordinate-ring-at-polynomial-endpoints.md#5-the-mixed-maps) from L′ taking l to the map l⊗d′. It remains a quasi-isomorphism by the filtration first by 1,δ and then u,v. The two endpoint actions agree on **both** generators. For 1 and for δ the corresponding inclusions of shifts of Π into the tensor complex are natural maps of bimodule complexes, since both cells are closed. Thus the argument by the natural map on the initial cell applies to each separately, with an even shift. These two cells generate (5).

The same four-vertex line and triangular algebra therefore give two endpoints X,Y with polynomial end rings and infinite grade, zero maps backwards, and the desired mixed complex shifted up one degree. On choosing the degree-one unit extension C the comparison by the free presentation (5) gives

    RHom(C,C) ≃ (6),                       RHom(C,regular)=0.

Here the mixed complex of the ordinary modules and the mixed cochains on Z_a compare via the same free presentation, exactly as in §2, preserving the unit class. This realizes the marked diagram including its actions. No algebra of infinite size enters the ordinary output.

The extension is exceptional exactly when b and every [n]_q are units. Equivalently over a nonzero finitely generated commutative ℤ-algebra it is exceptional exactly when q=1+ab is nilpotent. Indeed every residue field at a maximal ideal is finite, so a nonzero q there has either nontrivial finite order or q=1, in either case forcing some zero quantum integer. Such a ring is Jacobson, so q lies in the nilradical. Conversely a nilpotent q forces ab=q−1 and every [n]_q to be units. In particular over ℤ the only possibilities are (a,b)=(−1,1),(1,−1). This is a rigidity statement within this two-parameter marked family.
