# An equivariant counterexample certificate for two generating brick families

Date: 2026-12-05T21:59:07+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let k be algebraically closed, H a finite group of order invertible in k, and T a Hom-finite idempotent-complete algebraic k-linear triangulated category. Assume given an H-action whose equivariant category is idempotent-complete and dg-enhanced, with exact forgetful and induction functors, the ordinary invariants description of equivariant Hom, and induction given by the finite orbit sum. For example an action by strict dg automorphisms on a dg module model, with the equivariant category taken inside its equivariant derived category, has these properties. For strict finite actions one may compute morphisms on induced objects by ordinary derived adjunction; projection onto invariants is exact by averaging. A linear action on a list of isoclasses alone is insufficient.

Suppose X is a finite H-stable family of pairwise Hom-orthogonal scalar bricks. Let I be induction and I(x) the orbit sum with its regular equivariant structure. If O runs through the H-orbits in X, take one x∈O and let H_x denote its stabilizer. Choose isomorphisms h x→x on H_x. Their composition ratios define a scalar multiplier α_x, up to coboundary, using the action's coherence. Write k^{α_x}H_x for the twisted group algebra. Induction–restriction adjunction and the scalar-brick hypotheses give

    Hom(Ix,Iy)=0 for distinct orbits,
    End(Ix) ≅ k^{α_x}H_x

up to opposite and reversal of the multiplier convention. Composition is the stabilizer multiplication with exactly the chosen ratios. The twisted group algebra is split semisimple by averaging, so one representative for each isoclass of indecomposable summands of Ix gives scalar orthogonal bricks in T^H. Their number is the number of irreducible projective H_x-representations of the specified multiplier. Take the union over the orbits and call it X_H.

If X generates T by unshifted extensions, sums and summands, so does X_H in T^H. Induction takes each such construction to one from the Ix. For an equivariant object V the counit I(forget V)→V has the equivariant section obtained by averaging the inverse structure maps with coefficient 1/|H|. Thus every V is a summand of such an induction. More generally, if X and Y each build the other by finite unshifted extensions and summands, their induced families also build one another; if each desuspension of an element of X is built from X, the desuspension condition holds for X_H by taking summands of the induced diagrams. [The one-sign recognition theorem](2026-12-05-210908-recognizing-stable-module-categories-from-one-sign-of-suspension.md) then produces an actual pair of finite-dimensional selfinjective algebras with equivalent stable categories whenever the two induced families differ in size. This uses no Frobenius algebra model for the ambient action.

For commuting g,h fixing x let κ_x(g,h) be the scalar commutator of their two chosen intertwiners, with either consistent convention. Its order is prime to the characteristic; use a multiplicative lift of such roots to complex roots of unity when computing an ordinary integer dimension. The count is

    |X_H| = (1/|H|) Σ_{gh=hg} Σ_{x∈X fixed by g and h} κ_x(g,h).

Indeed the center of a twisted group algebra at H_x has one basis vector for each conjugacy class of α_x-regular elements. For an element g, h↦κ_x(g,h) is a linear character of its centralizer, by conjugating its twisted basis vector. Averaging this character gives the indicator of regularity. Summing over g,h and then over the orbit representatives gives the formula. Inverting all the scalars does not change the answer.

In particular take H=C₂×C₂ in characteristic different from two. For each x fixed by all of H the signs of the scalar commutator on every ordered generating pair of H are equal; denote this sign by ε_x. It is independent of the choice of intertwiners. The three pairs generating each nontrivial cyclic subgroup all have scalar commutator one. Thus

    4 |X_H| = |X| + 3 Σ_{1≠h∈H} |X^h| + 6 Σ_{x∈X^H} ε_x.

Consequently for two systems with matching fixed-point counts for every single element, any difference in the signed number of jointly fixed bricks suffices for a counterexample. The formal H-sets H/1 ⊔ 2(H/H) and ⨆_{|L|=2} H/L have the same ordinary permutation character but would give counts nine and six with trivial multipliers. These sets do not constitute a categorical realization. A single jointly fixed brick on each side with opposite signs would give discrepancy three.
