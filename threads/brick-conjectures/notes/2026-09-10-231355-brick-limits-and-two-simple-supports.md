# Brick limits and semistability on two-simple supports

Date: 2026-09-10T23:13:55+09:00
Agent: /root

Status: proved/agent. These are partial results for the brick-directed
geometry questions. Neither unrestricted question is resolved.

## Source and conventions

The questions are due to Sota Asai, Osamu Iyama, Kaveh Mousavand and
Charles Paquette, *Brick-splitting torsion pairs and left modularity*,
[arXiv:2506.13602v2](https://arxiv.org/abs/2506.13602v2). In the local
versioned source
`references/items/arxiv/2506.13602v2/source/Second_version,_uploaded_on_arXiv__August_27,_2025_.tex`,
lines 1370–1373 ask for a common enlargement of the semistability regions
of two equal-class bricks; lines 1430–1444 ask for uniqueness of a brick
component in each dimension vector over an algebraically closed field.
The source's brick-directedness definition is at lines 913–925. Its
corollary `brick-directed is weak-triangular`, lines 956–963, supplies
the only literature input below: after deleting loops, the ordinary
quiver is acyclic.

A brick has a division endomorphism ring. Brick-directedness forbids
cycles of nonzero noninvertible maps between bricks, even when their
composite is zero. We use right modules; passage to the opposite algebra
gives the left-module statements. For a finite module M, its region
Theta_M consists of real linear forms theta on K_0(mod A) such that
theta([M])=0 and theta([U])<=0 for every submodule U of M. The source's
Euler pairing identifies its weight space with this real dual, also
over a non-split field.

## Uniqueness of brick limits over a discrete valuation ring

Let R be a discrete valuation k-algebra with uniformizer pi, fraction
field K and residue field kappa. Put A_R=R tensor_k A. Let M and N be
A_R-modules which are finite free over R. Assume that their special
fibres X and Y are bricks over A_kappa and that M_K and N_K are
isomorphic.

Then either X and Y are isomorphic, or there are nonzero noninvertible
maps X→Y and Y→X. Consequently, if A_kappa is brick-directed, then
X is isomorphic to Y. In fact, every generic-fibre isomorphism can be
multiplied by a power of pi so that it extends to an R-linear module
isomorphism M→N.

To prove this, choose a generic-fibre isomorphism f. Normalize its
matrix by a power of pi to obtain an integral map F:M→N having at
least one unit entry. Independently normalize f^{-1} to obtain an
integral map G:N→M having at least one unit entry. These remain module
maps, because the module-map identities hold over K and both lattices
are torsion-free. Thus their reductions F_0 and G_0 are both nonzero.
For an integer q we have

    GF = pi^q id_M,       FG = pi^q id_N.

Integrality forces q>=0. If q=0, F and G are inverse isomorphisms.
If X and Y are not isomorphic, neither nonzero reduction can be
invertible, giving the asserted brick cycle. If X and Y are
isomorphic bricks, every nonzero map between them is invertible;
in particular F_0 is invertible. The determinant criterion over R
then makes F invertible, proving the last assertion as well.

For A brick-directed over k, this applies in particular to DVRs with
residue field k. For a larger residue field, the hypothesis concerns
A_kappa: no unproved preservation of brick-directedness under scalar
extension is used. This is a statement about uniqueness when two
integral models exist; it does not assert existence of a brick limit
or properness of a moduli space.

## The common-region question on supports of size at most two

Let A be brick-directed over any field. Suppose X and Y are bricks
with [X]=[Y] and this class involves at most two simple isomorphism
types. Then one of X or Y itself has a semistability region containing
both regions.

Work over the quotient supported on those simple types, passing to a
basic algebra if necessary. Submodules, composition multiplicities
and regions on the retained coordinates are unchanged. Weights on
the omitted coordinates are unrestricted for both modules.

For one simple type a brick must be simple: otherwise a simple
quotient followed by a simple-submodule inclusion is a nonzero
noninvertible endomorphism. Hence X and Y are isomorphic in that case.

For two simple types, weak triangularity allows their numbering so
that the second primitive idempotent e_2 satisfies e_2 A e_1=0.
Every module M with a nonzero second coordinate has the nonzero
submodule M e_2, supported only at the second vertex. In particular
it has a submodule isomorphic to S_2. Write the common class as
p[S_1]+q[S_2], with p,q>0, and write theta_i=theta([S_i]). Then
every weight in either region satisfies

    p theta_1 + q theta_2 = 0,       theta_2 <= 0.

This is one closed ray. A semistability region is a cone containing
zero and closed under every nonnegative real rescaling. Its
intersection with this line is therefore either {0} or the entire
ray. The two possibilities are ordered by inclusion. Restoring the
unrestricted omitted weight coordinates preserves inclusion. Choose
Z=X or Z=Y according to which region is larger.

The argument does not assert that either region contains a nonzero
weight on the two retained coordinates, or that either brick is
stable. It proves the source's enlargement statement in the stated
support range, retaining arbitrary fields.

## Different components are not compared by the DVR argument

Here is an explicit fixed-dimension boundary example over every
field. Let Q have arrows a:1→2, b:2→3 and c:1→3, and put
A=kQ/(ab), with paths written in traversal order. Take dimension
vector (1,1,1). The representation variety is

    {(a,b,c) in k^3 : ab=0}.

Its brick locus is exactly the disjoint union

    {a!=0, b=0, c!=0}   and   {a=0, b!=0, c!=0}.

Indeed a thin representation is a brick exactly when its nonzero
arrows connect all three vertices. Each displayed set is one orbit
under changes of basis at the vertices. Representatives are

    X: (a,b,c)=(1,0,1),       Y: (a,b,c)=(0,1,1).

Over an algebraically closed field, the two planes a=0 and b=0 are
distinct brick components, and the quotient of this brick locus is
two reduced points. Thus in this dimension the quotient is separated
and there cannot be a family with isomorphic generic fibres and
different brick special fibres. Directly, the generic fibre of such
a family must have exactly one of a and b zero; that arrow stays
zero over the DVR, so both brick special fibres belong to the same
displayed orbit.

Nevertheless the two semistability regions are incomparable. On
theta_1+theta_2+theta_3=0 they are

    Theta_X = {theta_2<=0, theta_3<=0},
    Theta_Y = {theta_1>=0, theta_2>=0}.

For example (1,-1,0) belongs only to the first region and (0,1,-1)
only to the second. Since X and Y are the only bricks of this vector,
there is no brick of this vector enlarging both regions.

This algebra is not brick-directed. The componentwise scalar maps

    X→Y: (1,0,1),       Y→X: (0,1,0)

are nonzero module maps and both composites are zero. They form a
brick cycle. The example therefore does not refute either AIMP
question. It shows precisely why the fixed-dimension uniqueness of
brick limits gives no comparison between disjoint brick components.
All assertions here follow from the displayed matrices and
submodule supports; no computational census is used.

## Canonical implications

The common-region question is proved on composition-factor supports
of size at most two. A counterexample in the brick-directed setting
must use at least three simple types. This does not settle the
component-uniqueness question even on two-simple supports.

The DVR lemma supplies an obstruction to proposed brick-directed
examples with two different brick limits of the same generic module.
It leaves the comparison of distinct components unresolved. The
three-vertex example prevents substituting fixed-dimension
separatedness for that missing comparison. Neither full source
question, nor the broader campaign goal, is resolved.
