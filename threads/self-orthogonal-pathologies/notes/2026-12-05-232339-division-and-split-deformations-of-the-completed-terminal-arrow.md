# Deforming the completed terminal complex

Date: 2026-12-05T23:23:39+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let B be the corner of the collapsed disk obtained by deleting the two terminal sites q,x. Let U,V be its right modules of paths to q,x, and let d:U→V be the map induced by the terminal differential. Write K=ker d, I=im d and Z=coker d. The four-term exact complex K→U→V→Z has direct sum C. Its differential defines multiplication by z on C over R=k[z]/(z²). The left R-action commutes with B, and C is free over R when the right B-action is forgotten.

## When a derivation exists

Suppose the triangular algebra with diagonal blocks B and R and crossing C has a derivation fixing the block idempotents and sending z to the unit of R, in characteristic two. Its restriction D to C satisfies Dz+zD=1 and D(cb)−D(c)b=c d_B(b) for the induced derivation d_B of B. The B-action on C preserves all four degrees. Take the component of D lowering the four-term degree by one. The second identity makes this component B-linear; the first makes it a contracting homotopy. Hence both 0→K→U→I→0 and 0→I→V→Z→0 split as sequences of right B-modules. Conversely, if the two sequences split, their splittings make the complex a sum of two-term identity complexes over B. The contracting homotopy on that sum is square-zero, defines a derivation on the crossing, and extends the derivations d_B=0 and d_R(z)=1 to the triangular algebra. In particular allowing a nonzero d_B does not remove the necessity of the two splittings.

In the collapsed disk take the second uncolored numeric-R sites p at heights −1,0,1. The horizontal transition β from that column to the terminal colored one has degree zero. Between these two columns at numeric R the only horizontal basis map is the appropriate β. The vertical arrows ∂ compose to zero, and β commutes with them. On the three consecutive sites the right rows U,V have dimensions (1,1,0) and (0,1,1), respectively, in order of increasing height; their nonzero right transitions are identities in these bases. The map U→V is an isomorphism at height zero and zero elsewhere. In the quotient V→Z the vector β at height one precomposes to β∂≠0 at height zero, where Z vanishes. This prevents a section. The projection U→I fails to split by the same calculation one height earlier. The rectangle and its actual path spaces are described in the [collapsed-disk calculation](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md). Thus the completed terminal coefficient admits no such derivation in characteristic two wherever this rectangle is defined.

## A field at the generic terminal vertex

The same three columns obstruct a flat deformation to a division corner, without any derivation assumption. The completed C has free R-rank one at each of the three sites. On consecutive arrows of the right-hand chain its two maps are multiplication by nonzero scalar multiples of z in suitable bases. Indeed the four-term complexes restricted to the successive sites are the identity complexes in successive positions, and the right transition is identity on the common degree. The composite of the two arrows in B is zero, and the entire right corner from height −1 to height 1 in that column is zero. These last two assertions follow from the vertical square-zero relation and the absence of any horizontal path from this site back to itself.

Suppose a flat finite free family over a discrete valuation ring lifts the triangular algebra with these idempotents and has a two-dimensional division algebra at the terminal vertex on its generic fiber. This includes a quadratic purely inseparable field when the residue characteristic is two. Lift the two consecutive arrows. Their product is zero over the entire base, since the Peirce space for the product has zero reduction and hence vanishes by Nakayama's lemma. Each induced action on consecutive crossing columns specializes to a nonzero map, so is nonzero on the generic fiber by torsion freeness of the columns. Each generic column has dimension two over the fraction field and therefore dimension one over the division corner. The composite of two nonzero maps of one-dimensional spaces over a division algebra cannot vanish. This rules out such a generic fiber even if the old algebra B and the crossing actions both vary. Over a complete discrete valuation ring a lifted system of orthogonal idempotents is available by idempotent lifting.

There is a split deformation of the crossing. Writing n for the projector to the odd part of the four-term complex, z_t=z+tn satisfies z_t²=t z_t, since nz+zn=z and z²=0. It commutes with the old B-action. Giving the generic terminal algebra the relation z_t(z_t−t)=0 makes it split with two simple types. Its two eigenspaces on C identify, as B-modules, with K⊕V and U⊕Z respectively. For instance in even and odd coordinates, the eigenvector for eigenvalue zero over even vector a is (a,−t⁻¹ za), and that for eigenvalue t over odd vector b is (t⁻¹ zb,b). The same construction on each terminal mark with surjective d identifies its generic entries with K_i⊕X_i and Q_i. Here X_i is its old space at x and Q_i its old space at q.

## Extensions on the split generic fiber

For a representation W=(W_q→W_x) of a single arrow put J(W)=(ker d_W⊕W_x,W_q⊕coker d_W). The generic splitting just computed gives the functor J on the old terminal data and on all coefficient columns. The old terminal category has three indecomposables Z₀=(0→k), P=(k→k) and Q₀=(k→0). Its nonidentity generating maps are Z₀→P→Q₀ with zero composite. All three images are (k,k); the two arrows become (1,0) and (0,1). For any old terminal injective T=P or Q₀ compute the contravariant quotient functor

    G_T(W)=Hom_{k×k}(J(W),J(T))/Hom_H(W,T).

The denominator map is injective, since J retains both original vertex maps. At W in the order Q₀,P,Z₀ the functor G_P has dimensions (2,1,1) and its consecutive ranks are (1,0); G_Q₀ has dimensions (1,1,2) and ranks (0,1). This follows by precomposing pairs of scalars with (0,1) and (1,0) and taking the indicated quotients. Splitting these elementary linear maps gives the following isomorphisms of functors on the whole additive category:

    G_P(W)  ≅ D(W_q) ⊕ D(ker d_W) ⊕ D(coker d_W),
    G_Q₀(W) ≅ D(W_x) ⊕ D(ker d_W) ⊕ D(coker d_W).

Here D is vector-space dual. The simple functor supported at Q₀ is D ker, the one supported at Z₀ is D coker, and the two length-two functors are Hom_H(−,Q₀)=D(W_q) and Hom_H(−,P)=D(W_x). These calculations are valid over the fraction field.

If M_i is an old triangular mark, write B_i for its restriction to B and W_i for its old terminal representation. Both W_i and J(W_i) are injective over their respective terminal algebras. The ordinary triangular derived-Hom fiber formula therefore compares old and new via the quotient complex

    fib(G_{W_j}(W_i) → RHom_B(B_i,G_{W_j}(C_{
m old}))).

Here C_old is the arrow of incoming rows U→V, and the map uses the original attachment. Indeed one can apply the quotient to the diagonal terminal Hom and the mixed Hom complexes term by term on a B-projective resolution; the B-block Hom cancels. For an old compatible family the positive cohomology of this quotient complex is exactly new positive Ext. The direct summand D(W_q) in G_P gives dim W_j(x) copies of the positive extensions from M_i to the old terminal simple Q₀: for that target the old Hom fiber is exactly fib(D W_i(q)→RHom_B(B_i,D U)). On the disk the degree-two term of the minimal resolution at q has multiplicity i, and dim W_j(x)=3j Σ_{l=0}^R (l+1)3^l. Hence the split generic fiber of this explicit deformation has at least 1641ij second extensions at weight four. For the comparison with the terminal simple see [the terminal Hom calculation](2026-12-05-232339-the-kernel-fold-of-a-terminal-arrow-and-the-incoming-row-comparison.md). The multiplicities are those of the [ordinary disk resolution](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) and [terminal word counts](2026-12-05-220728-relations-on-the-section-of-the-terminal-disk.md).
