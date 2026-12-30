# A compactified Jacobian behind the integral axes and the cubic path calculation

Date: 2026-12-16T14:00:05+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The parameter in the [q-de Rham description of the last extension](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md) has a geometric interpretation. A line bundle of degree zero on a genus-one curve has no cohomology unless it is trivial. What is the same test at a singular point of the compactified Jacobian? In the family below the **flat limits of all its positive powers** are acyclic. The original integral axes sit exactly there.

For terminology and the genus-one models compare [Kass, Singular curves and their compactified Jacobians](https://arxiv.org/abs/1508.07644v1), local TeX `references/items/arxiv/1508.07644v1/source/CompactJacobian.tex`, especially lines 471–553 on the generalized Jacobian and the nodal example. The gluing, power laws and dg comparison used here are given explicitly. No representability theorem for a relative compactified Jacobian is required.

## 1. One curve and its degree-zero sheaves

Work first over R=ℤ[q], or over any commutative ring by substitution. Put a=1−q. On the affine line with coordinate s take the length-two divisor

    B=R[s]/(s(s−a)).

Identify this divisor with a single section, meaning use the subring R+s(s−a)R[s] of R[s] and keep the point at infinity of the projective line. It has generators x=s(s−a), y=s x, with relation

    y²−a x y=x³.

Indeed R[s] is free on 1,s over R[x] and the subring is R[x]⊕yR[x]. Thus the projective curve C is the plane cubic with that affine equation, smooth at infinity, and the finite map ν:ℙ¹→C is its normalization on every field fibre. The common image o is a node at a≠0 over a field and a cusp at a=0, also in characteristics 2 and 3, as follows from the two branch parameters or the subring k[s²,s³]. For example at infinity the parametrization has homogeneous coordinates [v(u²−auv):u(u²−auv):v³] for s=u/v.

In B let w=1−s. For each n≥0 use the sheaf F_n on C given by pairs

    (f,g)∈ν_* O_{ℙ¹} ⊕ O_o,               f|_B = wⁿ g.                  (1)

Thus F₀=O_C. Projection onto f is injective since wⁿ has constant coefficient one. The difference of the two sides gives a surjection to the sheaf of B at o, with kernel F_n. It is surjective because restriction to B from the normalization is surjective as a map of sheaves. The sequence stays exact after any change of base and all terms are flat over R. Each F_n on a field fibre is torsion free of rank one, with χ=1+1−2=0 and hence degree zero. Multiplying pairs gives maps F_n⊗F_m→F_{n+m} with unit O_C.

On the open set where q is invertible, w is a unit of B with norm q. The sheaves are the line bundles obtained by gluing with wⁿ. This is also clear on stalks since a lift of the unit is a unit on the semilocal normalization at o. Thus F_n=F₁^{⊗n} there, and (1) gives a flat extension of all these powers across q=0. On a field fibre the parameters of degree-zero line bundles are B^×/k^×. Indeed the pullback to ℙ¹ is trivial and so is the restriction to o, and changing trivializations rescales the gluing unit. Conversely trivializations give (1) by tensoring the normalization sequence of O_C with the line bundle. Equivalently compare Euler characteristics in that sequence to see that the pullback has degree zero.

* If q≠0,1, the two values of w are 1,q. The group is multiplicative and the class is q.
* If q=1, the parameter is the linear coefficient of a unit of constant term one in k[s]/s². It adds under multiplication. The class is −1.
* At q=0 the two values of w are 1,0. For every positive n the sheaf is ν_* O_{ℙ¹}(−[s=1]). This description works even over ℤ. At the node over a field the fibre modulo the maximal ideal has dimension two, one from each branch, so it is not locally free. It gives the degree-zero boundary point, and all F_n with n>0 are acyclic.

In the last case the multiplication maps need not be isomorphisms. Products of n sections vanishing at the second point vanish to order n. Replacing (1) by the torsion-free quotient of the tensor power at the boundary would give ν_*O(−n[s=1]) instead, changing the answer. We are specifying a simultaneous extension of the powers along this family, without asserting a tensor group law on arbitrary torsion-free sheaves.

## 2. The algebra of sections

Use weight n for F_n. Take the unit R alone in weight zero and take RΓ(C,F_n) for n≥1, raising cochain degrees by 2n. The result with the multiplication above has an associative dg model quasi-isomorphic to

    Ω_q = R⟨t,c⟩/(t c−q c t, c²),        |t|=2,   |c|=3,   dt=c.

In particular this is the entire derived self-algebra of the two-point extension in the split quadratic family F=(r y−x)(y−s x), q=rs. Here the letters in F are the endpoint coordinates, independent of the local coordinate names in §1. Under the sphere hypotheses of [the recognition lemma](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md#2-a-recognition-lemma-for-a-path-calculation) it also gives the twisted cubic calculation. The omission of H¹(O_C) in weight zero is essential to both comparisons.

To see this multiplicatively, resolve (1) by the two sheaf terms in degrees zero and one, with d(f,g)=f|_B−g wⁿ. Multiply pairs componentwise, put products of two degree-one terms equal to zero and act on the degree-one term on the left through g wⁿ and on the right through f|_B. The difference formula is Leibniz. These resolutions together are a sheaf dg algebra receiving the original pairs, and have no higher cohomology term by term. Global sections therefore give the stated multiplication. For example one can insert a Čech resolution on the two standard affine charts of the cubic with their affine intersection, with the ordered cup product. In weight n≥1 the resulting two terms after taking sections are

    R⊕R → B,                       (f,g) ↦ f−g wⁿ.

Since s²=a s, one has wⁿ=1−[n]_q s. Send t to (1,1) in weight one and c to s in weight one. Then d t=c and t c=q c t by w s=q s. Modulo this subalgebra the two-term quotient in every positive weight is the identity on a copy of R. This proves the comparison universally.

Thus in the last extension the failure in weight n is exactly the scheme on which F_n becomes trivial, with equation [n]_q and its full multiplicity. For q invertible away from the cusp this tests qⁿ=1. At the cusp it tests n=0 in the base. At q=0 none of these failure loci meets the section, even in mixed characteristic. Over a field algebraic over a finite field, every element of its multiplicative group is torsion, as is every element of its additive group. The noninvertible specialization therefore has a precise role in this family.

## 3. A coordinate-free version for the other binary quadratics

Over a field let Z⊂ℙ¹ be any divisor of length two avoiding both coordinate points. Pinch Z to a point on ℙ¹ by the same subring construction. After trivializing O_Z(1) by x, the two vectors xⁿ,yⁿ are 1,(y/x)ⁿ in H⁰(Z,O_Z). For n≥1 the binary quotient in degree n is H⁰(Z,O_Z(n)) by the ideal sequence on ℙ¹. Hence [the power separation test](2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md) is the nontorsion test for the class of y/x in H⁰(Z,O_Z)^×/k^×. The gluing calculation is valid for nonsplit nodes as well. When a reduced divisor meets a coordinate point the corresponding boundary computation applies, using the split family after a scalar normalization of its two linear factors. The double coordinate point is excluded here. It already fails separation in degree two.
