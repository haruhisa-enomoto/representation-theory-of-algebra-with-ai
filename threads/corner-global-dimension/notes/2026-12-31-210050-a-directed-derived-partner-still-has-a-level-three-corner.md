# A directed derived partner still has a level-three corner

Date: 2026-12-31T21:00:50+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

For CGD-027(b) one might try to embed the six-simple Boundedness
examples into global dimension two by passing to the shifted
coefficient simples and using inverse Serre duality on one block.
The resulting ordinary algebra is directed. Nevertheless five
of its six projectives already have endomorphism algebra of corner
global dimension **exactly three**. This obstructs even embeddings
taking just those five objects to projectives (up to a common
shift). The general embedding question is unaffected.

Work with the [six-simple weighted-trace algebra](../../self-orthogonal-pathologies/notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md)
with r≥4 marks over any field admitting its scalar choices. In
particular r≥7 applies to the Boundedness counterexamples.

## The change of generators

Use the coefficient algebra, covariant diagrams and dg gluing of
the cited construction. In its coefficient derived category take the
objects L_i=S_i[i] in the order s,u,v, numbering from zero. The
minimal projective resolutions of the three simples show that the
only nonzero Hom between them occurs in degree zero, and they
generate. Their linear category B has arrows s→u of multiplicity r
and u⇉v, and the products through each first arrow form a line at
a distinct slope. Indeed the first extensions are dual to the arrows
and the second extensions dual to the quadratic relations. The
product pairs the two arrow duals with the two-letter coefficients
of each relation. This follows by lifting the functional on the
first arrows across the radical presentation and reading its values
on the relation generators in degree two. For the old relations
(c−λₗb)aₗ the resulting pairs are (−λₗ,1). Changing the common
arrow basis gives (1,λₗ).

Write H for the Kronecker category on u,v and M=B(s,−)|H=⊕ₗRₗ,
where Rₗ has arrows (1,λₗ). Put M_i=M(i) for i=u,v. We write
D for vector-space duality. In the glued category take the source
columns T_j=V(L_j) and the pure targets A_i=Q(Θ L_i)[1], with Θ
the coefficient inverse Serre functor. Each block has ordinary
morphism category B and there is no Hom in any degree from T to A.
The crossing from A_i to T_j is the two-term complex

    B(i,j) → D B(j,i) ⊕ D Hom(σ*L_j,L_i)

in degrees zero and one, with Hom on the right taken in the
coefficient derived category. This follows from the defining cone
of the crossing, inverse Serre duality and the source-column
adjunction. These calculations are compatible with compositions.
Indeed the two dg diagonal categories are formal by truncating
their Hom complexes at degree zero and projecting to cohomology.
Under this identification each of the two bimodules in the
displayed morphism is concentrated in degree zero before taking
the two-term complex. A derived morphism of degree zero between
ordinary bimodules is an ordinary bimodule map. The cone therefore
computes the crossing with the indicated actions. On restricting
to i=u,v the second dual is another D B(j,i) with its usual actions,
by adjunction since σ fixes both Kronecker simples and arrows.

For i=u,v let E_i=(D M_i)² and N_i=T_s⊗D E_i. Use the universal
triangles

    N_i → W_i → A_i → N_i[1]

corresponding to the identity tensor of E_i=Hom(A_i,T_s[1]).
For i=s use the same recipe with E_s=Hom(A_s,T_s[1]), which is
one-dimensional. Indeed at (s,s) the map k→k² is nonzero by the
trace on the source vertex of S_s. In particular each W_i has
zero Hom to every shift of T_s. For each T_j the connecting map
Hom(N_i,T_j)→Hom(A_i,T_j[1]) is onto. On the Kronecker part this
is the evaluation of (D M_i)² on the paths s→j followed by j→i,
modulo the crossing differential. The path pairing gives all the
required functionals. For j=i it is nonzero on each branch, and
for j=u,i=v this uses the two independent slope vectors. For i=s
only j=s is needed.

Thus W_i→T_j has only degree-zero Hom. Applying Hom to the same
triangles, using vanishing into T_s, gives the original B among
the W_i, and Hom(T_j,W_i) just reads Hom(T_j,N_i). These six
objects generate by the triangles, so their sum is tilting. The
ordinary linear category is directed in order

    T_s, W_s, W_u, W_v, T_u, T_v.

We work below with its full subcategory Λ omitting W_s. Algebras
of linear categories are taken with traversal-order multiplication,
so representable right modules are covariant. This convention may
take the opposite of an endomorphism algebra, which preserves both
dimensions used here.

## The crossing on five objects

For i=u,v and j=u,v the spaces Λ(W_i,T_j) form the H-module

    Y_i = ker[ P_i ⊕ (D M_i)²⊗M → I_i² ],

where P_i=H(i,−) and I_i=D H(−,i). The first map is the
two-term crossing differential. The second sends φ⊗m at j
to the functional x↦φ(M(x)m) on H(j,i), branch by branch. This
kernel description is obtained directly from the triangle, or from
the complex with the N_i term adjoined to degree zero. Composition
with T_s→W_i evaluates the second component by the corresponding
vector of D E_i. For a Kronecker arrow x:u→v, precomposition along
W_u→W_v acts on elements with first component zero by

    (D M(x))²⊗1 : (D M_v)²⊗M → (D M_u)²⊗M.

Indeed the lift uses M(x) on the N terms, and the square of
connecting maps commutes by the two-term description. The formula
also follows from restriction to N_u.

Take one of the two branches in the second component. Its kernel
with first component zero is

    K_i = ker[D M_i ⊗ M → I_i].

The off-diagonal terms with dual index h and output R_t, h≠t,
give independent R_t summands. The diagonal terms give

    C_u = ker[⊕ₕ R_h → I_u],     C_v = ker[⊕ₕ R_h → I_v].

At u the respective conditions are zero sum, and zero sum together
with zero weighted sum. At v they are no condition, and zero sum.
Consequently C_u and C_v are the polynomial Kronecker modules of
dimensions (r−1,r) and (r−2,r−1). For a direct identification
evaluate polynomials at the r slopes and scale the h-th coordinate
by the inverse of ∏_{t≠h}(λ_h−λ_t). Lagrange interpolation reads
the sum as the leading coefficient, and after it vanishes reads
the weighted sum as the next coefficient. The two arrows become
inclusion and multiplication by the variable.

Fix a slope l, and set

    C′=ker[C_u→R_l]

by projection to that coordinate. For x the linear combination of
the two Kronecker arrows evaluating to λ_h−λ_l at slope h, the
precomposition above identifies C_v with C′. This is multiplication
by λ_h−λ_l on the coordinates. It is injective by the sum
conditions and onto by dimensions. In particular
Hom_H(C_u,C′)=0 and End_H(C′)=k. Indeed a map of polynomial pairs
of dimensions (m,m+1) to (j,j+1) sends the consecutive monomials
to those monomials times a common polynomial, which must vanish if
m>j and be constant if m=j.

## Unbounded second syzygies

Write h_X=Λ(X,−). For every n≥1 use the map

    h_{W_u}^n → h_{T_s}^n

given by the l-th vector of M_u in the two branch coordinates of
Λ(T_s,W_u)=M_u², with respective coefficient matrices 1 and J,
where J is a single nilpotent Jordan block of size n. Let Z be its
kernel. At W_u the map is injective. At W_v its kernel is x⊗kⁿ
since the two basis arrows evaluate at λ_l and the first matrix
is invertible. All other possibly nonzero spaces of Z are on H.

On H split the projection Y_u→P_u so that the l-th dual
coordinate of the second component is zero in both branches.
Indeed the summands with a different dual index still surject onto
I_u² and P_u is projective. Thus Y_u=P_u⊕K_u² in these
coordinates. On the diagonal polynomial pieces the H-kernel is

    L = { (a,b)∈C_u^n⊕C_u^n : a+Jb∈(C′)^n }.

It is a direct summand of Z|H, since the other output coordinates
are separate. The composition from Z(W_v) along the two copies
of C_v in Y_v has image (C′)^n⊕(C′)^n inside L by the calculation
of x. Identify each C_v with C′ this way.

Restrict all H-maps Z|H→C′ to these two copies. The resulting
space of pairs of functionals on kⁿ is exactly

    { (a*,a*J) : a*∈D(kⁿ) }.

Indeed on L the change of coordinates (a,b)↦(a+Jb,b)
gives (C′)^n⊕C_u^n, and the asserted image follows from the Hom
calculation. Every such map on L extends by zero on the other
summands. Any endomorphism of Z acts on Z(W_v) by a matrix P, so
by naturality its pullback on the two functionals acts by the same
P on both. Preservation of the displayed graph forces PJ=JP.
The only idempotents commuting with a single Jordan block are 0
and 1, since its centralizer is the local polynomial ring k[J].
In a decomposition of Z into indecomposables, one summand must
therefore carry all n dimensions at W_v. These dimensions are
unbounded over every field admitting the original slots. Since Z
is a second syzygy up to projectives, the [necessary finiteness of
second syzygies](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
excludes corner global dimension two.

## The upper bound for the five-object corner

With T_s removed, W_u is a single source over the category on
W_v,T_u,T_v. This three-object category is right torsionless-finite.
In fact its projective radicals are supported on H, in sums of M
and H-projectives, or submodules of such sums, by the Y_v formula.
Submodules of sums of M have finite type by the [marked Kronecker
calculation](../../self-orthogonal-pathologies/notes/2026-12-04-210903-fourth-extensions-and-third-syzygies-in-the-six-simple-trace-algebras.md).
Projective H-summands cause no problem since projection to them
has projective image by hereditariness and therefore splits from
the submodule. As usual every torsionless indecomposable is either
projective or a submodule of a projective radical by splitting off
redundant summands of a projective cover.

The [one-source construction](../../self-orthogonal-pathologies/notes/2026-12-04-165216-one-point-extensions-of-torsionless-finite-algebras-and-boundary-relations.md)
gives level at most two after adjoining W_u. Returning the last
source T_s raises this by at most one. Indeed if the old algebra
is eBe with gl.dim B≤2, replace its new source radical R by
R⊗_{eBe}eB. This restricts to R and has projective dimension
at most two over B, so the enlarged host has global dimension at
most three. This proves c.gldim Λ=3 as claimed.
