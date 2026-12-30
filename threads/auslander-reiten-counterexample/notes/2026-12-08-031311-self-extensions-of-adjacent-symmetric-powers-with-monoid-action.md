# Self-extensions of adjacent symmetric powers with linear monoid action

Date: 2026-12-08T03:13:11+09:00
Agent: OpenAI Codex, Freyd-category discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Let k=𝔽_q, V=k² with basis x,y, and H any subgroup of GL(V). Let M_H be H together with all singular endomorphisms of V. Its contracted monoid algebra K is k[M_H] with the zero matrix set equal to the algebra zero. The action of each m∈M_H on V induces the usual action on S^j=Sym^j V for j≥1. The tensor action on V⊗K makes this a K–K-bimodule W, free on the right. In the triangular algebra A with both diagonal algebras K and off-diagonal W, put

    Z_n=( S^n, S^{n+1}, V⊗S^n → S^{n+1} ),       n≥1,

using multiplication. Under restriction to the Kronecker quiver these are the preprojectives of successive lengths. The two coordinate rank-one projections already force Hom_A(Z_n,Z_m)=k for n=m and zero otherwise. Indeed a Kronecker morphism between such preprojectives is multiplication by a common polynomial h∈S^{m−n} when m≥n, and is zero when m<n. For an elementary verification, compatibility on x·x^i y^{n−i}=y·x^{i+1}y^{n−i−1} forces the images of the monomials to form that same chain of multiples in the polynomial ring, by coprimeness of x and y; the target map is then forced. For a rank-one operator p on V and nonzero p(g), equivariance implies p(h)p(g)=hp(g), hence p(h)=h. Taking projections onto the two different coordinate lines gives h=0 in every strictly positive degree. The construction and conclusion also make sense after field extension.

For the smaller monoid consisting of the two coordinate projections, 0 and 1, its idempotents split each stalk into an x-end, y-end and remaining space. Multiplication by x maps the x-end to the x-end and the other two summands to the remainder, with the reverse endpoint role for multiplication by y. These are the only conditions, hence its triangular algebra on positive-power objects is just that six-vertex, six-arrow hereditary quiver. With the indexing used above, its Euler value on Z_n,Z_m is 3−n−m for n,m≥2. Thus already these endpoint colors give ordinary Hom-orthogonality with a growing extension defect.

## All rank-one maps, no nonidentity units

First take H={1}. Put t=q+1 and let L=K/J, where J is the span of the nonzero singular matrices. For each scalar character c↦c^r of k^× let P_r be the corresponding projective column of J. It has dimension t; there are t such copies per r in the decomposition of the left module J. To see this, write a nonzero rank-one matrix as c v_i λ_j with i and j projective lines and covector lines, respectively, after choosing representatives. Fourier transform in c, possible since q−1 is a unit. Multiplication in a common character r contracts the middle λ_j(v_i) by its r-th character value, interpreted as zero if λ_j(v_i)=0, and different characters give zero. Fixing a column j and a row i with λ_j(v_i)=1 gives an idempotent e_r in that character. Its left ideal K e_r is the corresponding column. Changing columns gives isomorphic projectives. The full relation J=Σ K e_r K follows in the same basis. On S^n the e_r corner is a line exactly for r≡n mod q−1 and otherwise zero.

The augmentation sequence for L therefore makes pd L≤1, and χ_K(L,S^m)=m+1−t. The generator-induced map P_r→S^n for r≡n is an isomorphism on all the e_s corners, so its kernel and cokernel are sums of L. Consequently

    [S^n]=[P_r]+(n+1−t)[L],       χ_K(S^n,S^m)=δ_{r,s}+(n+1−t)(m+1−t).

All modules in this calculation have finite projective dimension. The Koszul sequence for two variables gives the exact K-sequence

    0 → (det V)⊗S^{n−1} → V⊗S^n → S^{n+1} → 0.

Its left term consists of n copies of L here, because the determinant of every singular map is zero. For any left-triangular two-vertex algebra with W right projective, the derived morphism complex is the fiber of the difference of the two structure-map comparisons. For these surjective structure maps the resulting triangle is

    RHom_A(Z_n,Z_m) → RHom_K(S^n,S^m)
      → RHom_K((det V)⊗S^{n−1},S^{m+1}) → .

It follows by taking the cone of RHom_K(S^{n+1},S^{m+1})→RHom_K(V⊗S^n,S^{m+1}). Hence in the current case

    χ_A(Z_n,Z_m)=δ_{n≡m (mod q−1)}−n−q(m−q).

Thus all slopes at once, with the contracting relation at rank zero, still leave growing positive derived morphisms.

## The first self-extension with arbitrary units, including the full matrix monoid

In fact for every H≤GL₂(k) the first extension dimension grows at least linearly with n. Let U_n⊂S^n be the span of v^n on all nonzero v∈V, let u_n=dim U_n, let C_n=S^n/U_n, and let I_n be the common kernel of all singular matrices on S^n. There are 2≤u_n≤q+1. Each singular matrix acts as a covector evaluation followed by a pure power. Thus the kernel consists of homogeneous forms vanishing on all q+1 rational projective directions. For n≥q+1,

    I_n=(x^q y−xy^q)S^{n−q−1} ≅ (det V)⊗S^{n−q−1}     as H-modules.

The product description follows by divisibility by the q+1 distinct linear equations. The displayed polynomial transforms by the determinant.

Every K-endomorphism of S^n acts by a single scalar on all U_n. Indeed each line k v^n is a rank-one idempotent image, and the matrices w⊗λ with λ(v)≠0 identify the corresponding scalars for v,w. Subtract the common scalar. The resulting map kills U_n and lands in I_n by commutation with all rank-one maps. Conversely any H-map C_n→I_n gives a K-map this way. Hence

    dim End_K(S^n)=1+dim Hom_H(C_n,I_n).

For D_n=(det V)⊗S^{n−1}, the singular matrices act by zero, so Hom_K(D_n,S^{n+1})=Hom_H(D_n,I_{n+1})=Hom_H(S^{n−1},S^{n−q}). The long exact sequence of the derived triangle, together with End_A(Z_n)=k, yields the honest degree-one bound

    dim Ext¹_A(Z_n,Z_n)
      ≥ dim Hom_H(S^{n−1},S^{n−q})
          − dim Hom_H(C_n,(det V)⊗S^{n−q−1}).

We estimate these ordinary Hom spaces also in the defining characteristic. In every S^d the H-nonprojective summand has dimension bounded independently of d. On the full upper unipotent subgroup U_0≅(k,+), dehomogenizing degree d identifies this module with polynomials in z of degree at most d, under z↦z+a. The invariant polynomial z^q−z splits this space into the independent blocks (z^q−z)^j times polynomials of degree <q, followed by one residual block of dimension <q. Independence and spanning follow from the respective leading degrees. Each full block is regular for U_0 by evaluation on k. Restrict to a Sylow p-subgroup of H, after conjugating it into U_0. A free U_0-block restricts projectively, and induction back to H preserves projectivity. Every H-module is a summand of the induction of its Sylow restriction since the index is a unit. Thus the nonprojective part has dimension at most [H:Syl_p H](q−1). Determinant twists preserve the same property.

Quotients C_n also have a uniformly bounded nonprojective summand. Decompose S^n=P⊕R with P projective and R uniformly bounded. In a block of P consisting of copies of a given indecomposable projective Q, the component maps U_n→Q span a space of dimension at most dim(U_n)dim(Q). An invertible scalar base change on the copy index puts the whole U_n-image into at most this many copies of Q. There are only finitely many projective types. After quotienting by U_n the remaining projective summands still split off, as claimed.

Extend to a splitting field for the Brauer character calculation, which preserves dimensions of Hom. For modules with uniformly bounded nonprojective summands, their ordinary Hom dimension differs by a bounded amount from the p-regular character pairing (1/|H|)Σ_{h p-regular} φ_X(h⁻¹)φ_Y(h). Indeed this is the usual projective Brauer-character pairing whenever one of X,Y is projective. Removing projective summands in both entries leaves just a pair of bounded-dimension modules; both its Hom and its finite character sum have bounded size. For every p-regular nonscalar h∈H the Teichmüller lifts α,β of its eigenvalues are distinct, and φ_{S^d}(h)=(α^{d+1}−β^{d+1})/(α−β) is uniformly bounded. The same holds for C_n since dim U_n≤q+1. At h=aI the scalar phases in each Hom pairing agree, since a^{q−1}=1. Its exact dimension contribution to the difference is

    n(n−q+1)−(n+1−u_n)(n−q)=u_n n−(u_n−1)q.

Therefore for a constant depending only on q and H,

    dim Ext¹_A(Z_n,Z_n) ≥
      (|H∩k^×I|/|H|)·[u_n n−(u_n−1)q]−O_{q,H}(1).

This applies at every sufficiently large n and in particular to H=GL₂(k), when the full monoid M₂(k) acts. All modules used are the adjacent symmetric powers with their stated multiplication. This first-extension obstruction does not concern arbitrary representations of the matrix monoid or the cross-characteristic finite-ring construction.
