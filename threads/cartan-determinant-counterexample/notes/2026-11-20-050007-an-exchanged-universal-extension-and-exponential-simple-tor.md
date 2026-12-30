# A loopless ordinary endomorphism algebra with two negative exchange sectors

Date: 2026-11-20T05:00:07+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Let Z be the commutative four-loop algebra of the five-generator construction, with relations J⁴=0, x_ix_(i+1)=x_(i+2)³ and opposite products zero. Here indices run from 1 to 4 cyclically. Denote by g the algebra involution swapping axes 1,3 and 2,4. Write V=J/J², p=δ₁, q=δ₃, r=δ₂, s=δ₄ in V*, with δ_i the coordinate form. Put T_i=Z/J^i.

**Result.** There is a basic generator over Z with 26 summands (including Z itself; T₁ and T₂ omitted) whose ordinary endomorphism algebra has no Gabriel loops, full Cartan determinant +1, and determinants −1 on both the half-turn's fixed and anti-invariant lattices. It has two independent primitive arrows in each direction between one exchanged pair, with all their reciprocal compositions zero, giving at least 4ⁿ simple Tor classes in degree 2n. For the particular exchanged pair constructed below, *every* anti-negative choice of the accompanying cyclic Loewy-two modules and truncations has that same Tor obstruction.

## Cyclic quotients and the noncyclic pair

For a nonzero subspace P⊂V* write C_P=Z/(J²+P⊥), with top k and radical P*. A Loewy-two module with a chosen top complement T and radical S can be described by the four maps T→S, viewed as a four-arrow Kronecker representation. In the modules used below their images jointly span S and their joint kernel on T is zero. A module map consists of a Kronecker morphism on the top and radical spaces, and an independent arbitrary linear map from the source top to the target radical. This follows by writing the module map in blocks, using its preservation of the radical.

Consequently dim Hom(C_P,C_Q)=dim Q + [Q⊂P]. The only top-preserving part is the cyclic quotient map. On any g-stable list of distinct cyclic modules the term dim Q vanishes on the anti-invariant subspace. The remaining inclusion matrix is unitriangular by dimension (on orbits as well). The individually fixed T_i give no anti coordinates, so arbitrary purely cyclic Loewy-two selections have anti determinant +1.

Write U=C_(kp), W=C_(kq). Construct E with top and radical both k³: on x∈V the top vector (a,b,c) acts into the radical as

    (a p(x), a r(x)+b q(x), a s(x)+c q(x)).

Let F=gE, defined by swapping the four linear forms. Thus E is an extension of U by W² in the Kronecker category, with the two independent extension classes r,s modulo ⟨p,q⟩. In fact Ext¹_Kr(U,W)=V*/⟨p,q⟩ by the two-scalar coboundary formula. A morphism E→W would have to annihilate that pair of extension classes when restricted to W², hence vanishes. A morphism E→U is scalar on the quotient. An endomorphism of E preserves W² since Hom_Kr(W,U)=0. Its matrix on W² must carry the extension vector (r,s) to its scalar multiple dictated by U; hence the matrix is that same scalar times identity. The lift of these end actions is unique since Hom_Kr(U,W)=0. This proves End_Kr(E)=k, and by symmetry End_Kr(F)=k. Every Kronecker morphism E→F factors through U→U², since Hom_Kr(E,W)=0. Thus the two cross-Kronecker Hom spaces both have dimension two. The Z-Hom block has diagonal 10 and off-diagonal 11 after adding the nine arbitrary top-to-radical maps. E and F are distinct absolutely indecomposable modules with scalar residue.

For later use put e(P)=number of coordinate lines in P and d(P)=dim P. The additional cross dimensions are

    dim Hom_Z(E,C_P)=3d(P)+[P=kp],
    dim Hom_Z(C_P,E)=3+2[q∈P]+[p∈P and P+kq=V*].                    (1)

For the first identity, a Kronecker map to C_P restricts to zero on W² unless P=kq, and at that exception Hom_Kr(E,W)=0. The remaining possible map factors through U and exists only at P=kp. For the other identity, the top generator can map to (a,b,c) precisely when the three forms ap, ar+bq, as+cq belong to P. With a=0 this gives the middle term, and an a≠0 solution exists exactly in the last stated case. The identities for F are their translates. For T₃ and T₄, the annihilators of J² in the targets are J/J³ and J², respectively. Each is a direct sum of the four coordinate line modules, by the pure-power multiplication table. In particular Hom(E,T₃) and Hom(E,T₄) have dimension 13, and Hom(C_P,T₃) and Hom(C_P,T₄) have dimension 4+e(P). Conversely Hom(T_i,E)=6 and Hom(T_i,C_P)=1+d(P) for i≥2.

## The uniform anti-sector and Tor tests

On the anti lattice of a selection containing E,F and arbitrary g-stable cyclic Loewy-two modules, restrict the cyclic inclusion matrix to signed orbit differences, writing its unitriangular block as B. The row from E−F to cyclic differences is zero unless U,W are selected; if they are, its only entry is 1 at the orbit represented by U, by (1). The U-row of B is the unit coordinate row, since its only nonzero subspace in the list contained in kp is itself. Its row in B inverse is therefore the same. The cyclic-to-E opposite entry on this orbit is −2. Schur elimination proves

    det_anti = −1  if U,W are absent,
    det_anti = +1  if U,W are present.

The result is unchanged by any of T₂,T₃,T₄, all fixed (T₂ is the full-space cyclic quotient if it has already been listed).

When U,W are absent, no map from E to any selected cyclic quotient has a nonzero Kronecker component by (1). In particular every map E→C_P kills the top modulo the radical of C_P. Also maps E→T_i have image in JT_i: for i≥3 the image is annihilated by J², and for i=2 this follows from the cyclic formula at P=V*. A further map from any such intermediate to F therefore has top-zero composite. Radical endomorphisms of E and F are top-zero as well. Hence every two-factor radical composite E→F has zero induced map on the top. The two independent Kronecker morphisms through U→U², whose induced top maps are independent, survive as primitive arrows; the same holds in the reverse direction. Choose these actual four maps with zero off-diagonal top-to-radical blocks. Every successive pair of opposite maps composes to zero since the return map out of F factors through W, killing its U² submodule, and dually on E. The relative simple bar words choosing any of the two arrows at each step are cycles. Projection to the radical-square-zero quotient gives distinct independent tensors with zero differential. Thus simple Tor at the E vertex in degree 2n has dimension at least 4ⁿ for every n≥1. This is an ordinary unbounded Tor certificate without a twisted trace argument.

## An explicit signed unit

All subsequent subspaces are over ℚ. Take T₃,T₄,E,F and the following 22 cyclic modules.

* Two fixed hyperplanes P_±=⟨p,q,r±s⟩.
* The hyperplane P′ cut out by z₃+z₂+2z₄=0 in the coordinates of V*, and its translate gP′. The first contains precisely the coordinate line kp and the second precisely kq.
* For each integer 1≤a≤9 let D_a be spanned by p+q+a(r+s) and p−q+a(r−s), and set H_a=⟨p+q,r+s,p−q+a(r−s)⟩. Take both fixed modules C_(D_a),C_(H_a).

The only strict inclusions among these 22 subspaces are D_a⊂H_a. Indeed D_a has one plus and one minus eigenline, with distinct minus lines as a varies. Its minus and plus lines both involve axes 2,4, so it lies in neither P_+ nor P_−. The form cutting P′ is nonzero on its plus line (value 1+3a), which gives the same exclusion for gP′. Neither D_a nor H_a contains a coordinate line, because the projections of a coordinate line to the minus eigenspace are proportional to p−q or r−s. All displayed hyperplanes are distinct. None of the cyclic lines U,W occurs. The anti determinant is thus −1. The direct sum carries the order-two action by transporting E↔F and the two moved hyperplanes, and using the canonical action on each fixed cyclic quotient and truncation. This realizes the permutations by an actual algebra involution on the endomorphism algebra.

Here is a compact fixed-lattice determinant calculation. First subtract the T₃ row from the T₄ row. The only nonzero entry in the difference is 1 in the T₄ column, since their cyclic-source maps to targets killed by J³ have the same dimensions and their maps into T₄ have dimensions 12 and 13. Delete this unit pivot. In the remaining matrix collapse E,F to their orbit. Its own entry is 21, its row into T₃ is 13 and the T₃ row into it is 12. On a cyclic orbit its row contains 3d times the orbit size, while the T₃ row contains (d+1) times that size. Define

    c(d)=(d+1,3d,−d)ᵀ,
    h(P)=dim Hom(C_P,E)+dim Hom(C_P,F),
    R(P)=(4+e(P),h(P),1),
    B₀=[[9,12,0],[13,21,0],[0,0,1]].

The fixed determinant is obtained by starting with B₀ and subtracting one matrix c(d)R(P) per physical minimal subspace P in this list. To verify this reduction, in the fixed cyclic block separate the unitriangular incidence matrix ζ from the rank-one term with identical rows d(P)|orbit(P)|. Introduce one final scalar unit pivot, placing a column of ones from cyclic rows to this pivot and the row −d(P)|orbit(P)| back to the cyclic columns, so eliminating the new pivot restores the rank-one term. Instead eliminate ζ first. Its determinant is one and its inverse acting on the cyclic-to-three-column rows R(P) is R(P) on isolated or bottom vertices. On H_a it gives R(H_a)−R(D_a)=0, since both e=0 and h=6. In each surviving term the column c(d) is multiplied by the orbit size, which accounts exactly for the physical multiplicity in the formula.

For P_± one has (e,h)=(2,10), for P′ and its translate (1,9), and for D_a, (0,6). The final three-by-three matrix is

    B₀ − 2 c(3)(6,10,1) − 2 c(3)(5,9,1) − 9 c(2)(4,6,1)

       = [−187  −302  −43]
         [−401  −645  −90]
         [ 138   222   31].

Its determinant is −1. The full determinant is the product of the fixed and anti values, namely +1. The residue divisions of every listed indecomposable summand are scalar, so these are ordinary normalized Cartan determinants in source-row convention (transpose gives the other convention).

## Absence of Gabriel loops

For any proper cyclic C_P its entire endomorphism radical consists of maps from its single top to its radical. If a different selected quotient maps onto it, these all factor through that quotient by lifting the chosen target radical vector. If it maps onto another nonzero selected cyclic quotient, they all factor in the other order by following that quotient with a top-to-radical map into C_P. Thus the eighteen objects in the D_a,H_a chains have no Gabriel loops. For every special hyperplane, (1) gives a map C_P→E or F with nonzero induced top map. Postcomposing with arbitrary top-to-radical maps into C_P produces every radical endomorphism of C_P. The endomorphism radicals of T₃,T₄ factor through each other: maps from T₃ into T₄ can send its generator to any vector of J, and the quotient T₄→T₃ is surjective.

Finally rad End(E) consists of the nine arbitrary maps from its top into its radical. The socle images of maps C_(P±)→E already span the radical of its submodule W², by the two independent choices in (1) with a=0. For P′, the last condition in (1) is satisfied, so one map additionally hits the quotient U on its top and on its radical. The resulting socle images span the entire radical of E. Composing with arbitrary top-to-radical maps E→C_P then spans all nine endomorphisms. The same argument after exchange applies to F. All factors used above are radical maps between nonisomorphic summands. This proves that the ordinary Gabriel quiver is loopless, while the four cross arrows and their vanishing returns give the stated infinite global dimension.

## The same signed unit in characteristic two

There is a uniform version over every field with at least nine nonzero elements, including GF(16). Choose θ with θ²≠1 and nine distinct nonzero scalars a. Replace the two fixed hyperplanes P_± by the two exchanged hyperplanes

    ⟨p,q,r+θs⟩,       ⟨p,q,r+θ⁻¹s⟩.

They contain only the coordinate lines kp,kq and are distinct. Choose P′=ker(z₃+z₂+z₄), with the same half-turn mate. Put

    D_a=⟨p+ar,q+as⟩,
    H_a=ker(−a z₁+a z₃+z₂−z₄).

Each D_a and H_a is fixed by the involution, including in characteristic two. The latter is defined by a form transformed by a scalar −1. All four coefficients of this form are nonzero. Hence neither D_a nor H_a contains a coordinate line, and the two spanning vectors of D_b show D_b⊂H_a exactly when b=a. Since both p,q lie in the two special θ-hyperplanes, their also containing D_a would require r and s separately, which is impossible. The value of the P′-defining form on p+ar is a≠0, so D_a also avoids P′ and, by exchange, its mate. This proves the same incidence table in every indicated field. The representation E and all its Hom and radical computations are unchanged: no division by two was used there.

Although the two θ-hyperplanes now make one moving orbit, their physical contribution to the fixed three-by-three calculation is still precisely 2c(3)(6,10,1). The cyclic part of the integral anti matrix remains unitriangular, so the extra moving orbit does not alter the anti determinant. Consequently both sector determinants over the integral Cartan lattice are −1 and the full determinant is +1. The same arguments prove absence of every ordinary Gabriel loop and exponential simple Tor. This version supplies the half-turn in the modular characteristic itself. The conditions apply to k=GF(16) since its multiplicative group has order 15.
