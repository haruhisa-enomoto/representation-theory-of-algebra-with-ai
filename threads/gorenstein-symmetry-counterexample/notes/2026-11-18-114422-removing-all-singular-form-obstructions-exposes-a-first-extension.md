# Removing all singular-form obstructions exposes a first extension

Date: 2026-11-18T11:44:22+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

There is a 1104-dimensional replacement for the
[balanced Tor enlargement](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md) in which every singular exterior
form passes the test on the top at vertex three. The right regular
module still has infinite injective dimension, and a first extension
at vertex zero proves infinite left regular dimension. The construction
can use independent rational parameters or their function field in
characteristic zero.

## What the exterior-form test requires

Keep T,K,P and the pullback 0→K→U→V→0 of the preceding construction,
with g:V→P. Write g₃:V₃→P₃ for its top component. For a nonzero
exterior form x set D_x and T_x to be its two action matrices in
the return representation and T, respectively. They are two-by-two
matrices related by T_x=adj(D_x)ᵀ. On the quadric det D_x=0 in
the projective space of exterior one-forms, the old F term has

    P₃/xP₄ = (k²/im D_x) ⊗ (k²/im T_x),

a line. A necessary condition for a finite left regular side is
injectivity of ker(x:V₃→V₂)→P₃/xP₄ for every point of this quadric.
Indeed if a nonzero top vector v were killed by x and mapped into
xP₄, the associated map B_x→V→P would factor through Γ e₄. The
map Ext³(V,J e₀)→Ext³(B_x,J e₀) is surjective for any such top
vector, without a linear presentation assumption on V. To check
this, lift B_x→V to the projective covers at vertex three. The
nonzero top vector gives a nonzero x multiple at vertex two of the
cover, hence a nonzero top of the first syzygy. Lifting again and
multiplying by x gives a nonzero top at vertex one of the second
syzygy, since x²=0. The third lift takes the last generator of the
resolution of B_x to a nonzero vector at vertex zero in the third
syzygy of V. This syzygy is supported at zero, so every cochain
on that generator extends. The third cokernel for B_x is coker D_x,
which is nonzero. The [column test](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md) gives the necessity.

## A replacement satisfying that condition at every point

Let Λ be the exterior algebra on the four old exterior forms. Build
V by inducing finite graded Λ-modules W with their tops placed at
vertex three, using E⊗_Λ W. In the normal form W⊕sW, contraction
with the s-coordinate anticommutes with left exterior multiplication.
For example x(s w)=d₀(x)w−s(xw). Thus it contracts RHom(N(W′),V)
for every old Lie input W′. All the W below are concentrated in
degrees zero through two, so induction fits the old vertices 3,…,0.

Take the following six summands of W.

- Twice use the exterior algebra on three linear forms, truncated
  above degree two. Its Hilbert vector is (1,3,3). The kernel of
  the restriction of old exterior forms is a line k a. Choose two
  distinct such lines on det D_a=0.
- Twice use the full exterior algebra on two forms as in V₃(D).
  Its vector is (1,2,1). Choose directions at which the two
  intersections of the killed pencil with the quadric are distinct
  from the two lines already chosen and from each other. These
  are the two nilpotent directions for each semisimple axis, so
  axes with disjoint eigenlines give the stated choices.
- Twice use a module with four top vectors and five degree-one
  vectors, with higher degrees zero. Its four arrow matrices form
  a general five-by-four linear matrix A(x). It is generated at
  the top since the four images span the degree-one space.

The six vectors sum to (12,20,8). Hence V has the same old vector
(8,28,32,12,0) as before. On the first four summands the kernel
at the top is a line only at their indicated, disjoint quadric
points. For either five-by-four pencil, at a fixed quadric point
its value ranges over all five-by-four matrices as the parameters
vary. Rank at most three has codimension two, and rank at most
two has codimension six. The quadric has dimension two. By the
incidence dimension bound a general pencil drops rank at only a
finite set of its points and stays of rank at least three everywhere
on it. Two general pencils never drop rank at the same point, by
the codimension-four condition at a fixed point. Their exceptional
points also avoid the four previously chosen finite sets. Thus at
every quadric point the combined top kernel has dimension at most
one, and it is nonzero only at finitely many points.

Choose g₃ as a general linear map V₃→P₃. At each of those finitely
many points the requirement that the kernel line have nonzero
image in P₃/xP₄ omits a proper hyperplane. This proves the
injectivity for every singular x at once. These finitely many
avoidances can be made over an infinite rational function field
or on a nonempty rational open set.

The six summands introduce no split kernel coefficient into X.
Here are the details of this assertion. The four cyclic summands
have only scalar endomorphisms, and killing spaces can be chosen
incomparable in pairs, including each of the two killed lines
against each of the two killed planes. Thus there are no maps
between distinct cyclic summands. Maps into either matrix pencil
from a cyclic summand vanish since that pencil has full rank at
a specified nonzero form killed on the cyclic top. A map in the
other direction vanishes since all exterior quadratics kill the
pencil but some exterior quadratic is nonzero on the cyclic top.
The two general pencils have scalar endomorphisms and zero Hom
between them. One specialization witnessing these open conditions
uses the same first two matrices, the inclusions of k⁴ in the
first and last four coordinates of k⁵. Simultaneous intertwining
of these two inclusions forces both matrices of a map to be scalar,
by the successive overlapping coordinates. Distinct third matrices
then force the scalar between the two pencils to vanish. All these
statements persist after induction because the top generates and
all exterior images of the top remain in W.

A pencil summand has zero in old row zero, so it admits no nonzero
map to I₀⁴. For a cyclic summand with killed line k a, a lift of
its top must lie in aΛ¹⊗k⁴ inside E₂⊗k⁴. Left annihilation by a
forces the exterior part to be divisible by a, and the killed
exterior cubes exclude an a s term. Images under π of these
two-forms belong to aP₄, from the formula
D_a⊗T_b−D_b⊗T_a for a b. The chosen top map avoids that subspace.
For the two-form exterior algebras a lift has image in xP₄ for
either of the singular forms in the killed plane, by the same
two-form formula. Choose the top maps on the pencil summands also
nonzero. Each summand's map is therefore nonliftable. The
idempotent argument for U in the [balanced construction](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md)
excludes every split summand of the added kernel.

## The first extension

For either truncated three-form summand with killed line k a,
before truncation its induced module at vertex three is B_a.
Truncating its exterior cubic kills a single copy of the old simple
S₀, giving 0→S₀→B_a→V_g→0. Multiplying that cubic by s would
lie below vertex zero. Since B_a is generated at three and J e₀
is supported at 1,0, Hom(B_a,J e₀)=0. Consequently the two
functionals in Hom(S₀,J e₀) inject into Ext¹(V_g,J e₀).

Meanwhile Hom(K,J e₀)=0. The rows of K at 2,1,0 are the full
E₃,E₄,E₅ with four coefficient copies, because the old F term
tensored with T has no rows there. Row two generates both lower
rows. A map to J e₀ must vanish on every row at least two and
hence vanishes everywhere. The two first extensions on V_g
therefore survive under pullback to U and restrict to zero on K.
The [column test](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md) at a=0, j=1 forces the left regular
dimension to be infinite. The old right endpoint still proves
infinite right dimension, since V is contracted on all Lie inputs.
The graded determinant is one and the middle ideal extension
remains nonsplit.

## Canonical implications

The rank condition on the entire exterior quadric can hold alongside
linear multiplicity, determinant one and absence of split kernel
coefficients. A cubic relation reaching the old socle can nevertheless
supply a first extension into J e₀. The first and third column
conditions are independently relevant to this enlargement.
