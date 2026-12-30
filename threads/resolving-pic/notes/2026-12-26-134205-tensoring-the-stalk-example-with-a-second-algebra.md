# Adding all projective stalks over a second factor

Date: 2026-12-26T13:42:05+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

This investigates the ARC proposal of
/root/winding and uses /root's
[graded cover and rank test](2026-12-26-111027-rank-test-for-added-stalks.md).

Work over ℂ with basic finite dimensional algebras R,E. Write D for
the Cartan of R and W for that of E, with columns of left projectives.
Let L be a simple R-module at vertex a. Assume the rational matrix D
has vectors v,w satisfying

    D w = Dᵗ w = e_a,         D v = Dᵗ v,
    w_a = 0,                  v_a = 1.                          (1)

Let A be the m-layer periodic trivial extension of R⊗E, m≥2. At layer
zero put J=L⊗E, the sum of the stalks L⊗P_j for the indecomposable
projectives P_j of E. Consider the proposed basic core T=A⊕J of a
complete hereditary pair in finite left modules.

**Theorem.** If T occurs as core, then

    rank W = s(E)/2,           ker W ∩ ker Wᵗ = 0.              (2)

In particular W is congruent over ℂ to a direct sum of 2-by-2
nilpotent Jordan blocks. The conclusion concerns ordinary Cartans
even if E has no useful grading. This improves the rank obstruction
for these markers by allowing arbitrary endomorphisms between them,
including singular pencils W+zWᵗ.

Assume in addition that J is the regular module of the quotient E
obtained by retaining precisely the marker vertices, and that the
first and second projectives after the cover in a minimal resolution
of J have no top at these vertices. Then not all marker simples
can lie in the right class V. In particular E must admit a nonprojective
finite right module with an infinite exact coresolution by finite
projectives.

## Reduction to one matrix

Use the [congruence theorem](2026-12-26-134205-congruences-for-the-two-cartans.md) over ℂ. For a selfinjective
base with p simples, if d is the ambient Cartan rank and c the rank of
the composition columns of T, then the Hom matrix of T has rank
c+h and the intersection of its two kernels has dimension p−c,
where 2h=s(E). Both identities hold generically for the grading in
which each step has degree one. For the second identity take the stack
of the graded Hom matrix and its transpose with t inverted. On finite
cyclic covers Fourier decomposition pairs a frequency with its inverse
in this transpose. Both the rank of that stack and the rank of the
composition columns are sums of specialized ranks. Divide the identities
by the cover degree and take the limit as in the graded cover argument.
Only finitely many specializations differ from the generic ranks.

Write k=s(E), R₁ for the forward cyclic permutation of the layers, and
use the field ℂ(t) with star given by transpose and t↦t⁻¹. Condition
(1) splits off from D the symmetric plane on v,w with matrix [b,1;1,0],
where b=vᵗDv. Replacing v by v−bw/2 gives b=0. The plane has a common
left and right orthogonal complement, which lies in ker e_aᵗ.
Consequently the ambient graded Cartan on the plane is [0,Q;Q,0] with

    Q=Iₘ⊗W+t R₁⊗Wᵗ,          Q*=t⁻¹ R₁⁻¹ Q,

suppressing identity factors. The complement does not interact with
the stalks. By the same graded projective and injective calculation
as in the stalk test the relevant part of the graded Hom matrix is

        [ 0   Q   U ]
    H = [ Q   0   0 ],          U=e₀⊗W,       V₁=t Uᵗ R₁.
        [ V₁  0   W ]

Here e₀ is the first layer coordinate. The other ambient block has
the same right kernel as its star, by the selfinjective formula
already used for Q. It cancels from the two identities.

## Kernel computations

Put K=ker Q, F the subspace of ℂ(t)^k obtained by projecting K to
layer zero, and u=dim WF. Each layer projection gives F, since the
cyclic permutation preserves K. In particular WF=WᵗF by the equations
defining K. The increase c−d of the rectangular rank on adjoining the
stalks is u. In fact it is the rank of U paired with the left kernel
of Q. The latter is the transpose of K with t inverted, so the increase
is dim WᵗF=u.

We need a constant subspace L₀⊆ℂ^k. Take all polynomial solutions
x(z) of (W+zWᵗ)x(z)=0 and span all their coefficients. We have

    WL₀=WᵗL₀,                 L₀ᵗ W L₀=0,               F⊆L₀,   (3)

extending scalars when needed. The first assertion follows coefficient
by coefficient, including the two end equations. For two polynomial
solutions at independent variables z,y, their pairing x(z)ᵗW x'(y)
equals zy times itself by the two equations, so is zero. Finally Q
splits by Fourier decomposition into W+tζ Wᵗ for m-th roots ζ.
Clearing denominators in their rational kernels proves the last
assertion. It follows that U x₀ lies in im Q whenever x∈K, by pairing
against the left kernel and using (3).

Write a vector as (x,y,z) in the three groups of coordinates of H.
The equations for its kernel are

    x∈K,          Qy+Uz=0,           W(z−x₀)=0.

Indeed V₁x=−W x₀ by the layer-zero equation. For each x∈K and
z∈x₀+ker W the middle equation is soluble by (3). Thus the increase
of rank on passing from the ambient square matrix to the full square
matrix is exactly rank W, giving

    rank W = h+u.                                                 (4)

In the common kernel of H and H* the only additional equation is

    Wᵗ(z+x₀)=0,

since V₁*=t⁻¹ R₁⁻¹ U. Set b₀=dim(ker W ∩ ker Wᵗ) and let π denote
the quotient by ker W + ker Wᵗ. In characteristic zero the two
conditions on z can hold exactly when π x₀=0, with b₀ free parameters
in z. Hence the common kernel has dimension

    2 dim K − dim πF + b₀.

The common-kernel identity gives 2 dim K−u. As dim πF≤u, we conclude

    b₀=0,       dim πF=u,       F∩(ker W+ker Wᵗ)=0.              (5)

For the last assertion the kernels of W and Wᵗ on F have dimension
dim F−u. Both lie in F∩ker π of precisely that dimension, so coincide
and are zero.

## Excluding a singular pencil

Write s=dim WL₀. The annihilator of L₀ᵗ W has dimension k−s by
(3), and contains L₀+ker W+ker Wᵗ. Therefore by (4),(5),

    k−s ≥ 2(k−rank W)+dim πL₀ ≥ 2(k−rank W)+u = k−u.

But s≥u since F⊆L₀. It follows that WL₀=WF and WᵗL₀=WᵗF after
extending scalars. Every vector in L₀ is thus in both F+ker W and
F+ker Wᵗ. By (5) their intersection is F. This shows L₀=F after
scalar extension. If L₀ were nonzero, some nonzero polynomial kernel
vector would have a nonzero lowest coefficient, which belongs to
ker W. This contradicts (5). Consequently u=0, proving (2).

For the congruence assertion factor W=UVᵗ with both matrices of full
column rank h. The stack of W and Wᵗ has trivial kernel, so the
square matrix with column blocks U,V is invertible. This gives the
claimed congruence.

## The right-class test by deletion

Let f be the sum of all marker idempotents, e=1−f and A₀=eAe.
Suppose that mod E⊆V. The
[deletion theorem](2026-12-26-124637-deletion-with-proper-exact-structure.md)
gives |eT|=p+n for n≥0. Since eT=eA has at most p summands,
eA is basic with exactly p summands and n=0. In particular eV is
coresolving with its ordinary structure and eA is the core for a
complete pair over A₀. Its counterpart over End_{A₀}(eA)ᵒᵖ has
p ambient simples and p−k core summands.

Compute the Cartan matrix of this latter algebra. On rows indexed
by nonmarkers, the Hom dimensions between eP_i and eP_j equal the
old dimensions by projectivity. Here P_i denote ambient A-projectives.
On a marker row, the epimorphism P_i→J_i=L⊗P_i^E has kernel ΩJ_i
with a projective presentation by summands of Ae by hypothesis.
Here eP_i=eΩJ_i, so

    Hom_{A₀}(eP_i,eP_j)=Hom_A(ΩJ_i,P_j).

This follows by applying adjunction to the presentation. By
selfinjectivity we subtract dim Hom_A(J_i,P_j) from the old entry.
Thus the new Cartan matrix is obtained from the old one by subtracting
exactly the block Wᵗ on the step from the preceding layer into the
marker vertex a.

To check its kernels, use the above congruence of W to [0,I;0,0].
Then the ordinary ambient Cartan, up to reordering, is a sum of h
copies of

    [ 0       Iₘ⊗D ]
    [ R₁⊗Dᵗ     0  ].

In the new matrix, just one Dᵗ in each copy of the lower left block
changes to Dᵗ−e_a e_aᵗ. By (1) this has the same left and right
kernels as Dᵗ. Indeed it is Dᵗ(I−w e_aᵗ), also (I−e_a wᵗ)Dᵗ,
and both outside factors are invertible. Therefore the new Cartan
has the same two kernels as the old selfinjective Cartan, in particular
they are equal. The congruence theorem on the counterpart now gives
0≤((p−k)−p)/2, a contradiction.

Finally, if every finite right E-module admitting an infinite exact
coresolution by finite projectives is projective, take X∈C. Applying
Hom_A(−,J) to a projective resolution of X gives such a coresolution
of Hom_A(X,J) since J∈V and every Hom_A(P,J) is right E-projective.
All its successive cycles are projective, so it splits. Tensoring it
with any left E-module Y over E computes Ext_A^*(X,J⊗_E Y), using
finitely generated projectives in the resolution. This gives
mod E⊆V, which is impossible.

## Canonical implications

For the proposed periodic extension with an auxiliary tensor factor,
all its projectives used as stalks at once require both the Cartan
condition and the failure of the projective coresolution test. These
are necessary conditions only.
