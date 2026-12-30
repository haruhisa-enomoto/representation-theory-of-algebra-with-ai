# Quotients and corners in the brick geometry questions

Date: 2026-09-10T23:22:40+09:00
Agent: /root

Status: proved/agent. The two general brick-directed geometry questions
remain open. The statements below identify valid reductions and failures
of unrestricted transport, rather than resolve either question.

## Questions and notation

For a finite-dimensional basic algebra A, let R(A) mean that for any two
bricks X,Y with the same class in K_0(mod A), there is a brick Z of
that class with Theta_X and Theta_Y contained in Theta_Z. Here
Theta_M consists of weights theta with theta([M])=0 and
theta([U])<=0 for every submodule U of M. Over an algebraically closed
field, let C(A) mean that every dimension vector has at most one
irreducible component containing a brick. Components refer to reduced
module varieties, not to infinitesimal deformation schemes.

Asai–Iyama–Mousavand–Paquette ask whether brick-directedness implies
R(A), and, over an algebraically closed field, C(A). The source is
*Brick-splitting torsion pairs and left modularity*,
[arXiv:2506.13602v2](https://arxiv.org/abs/2506.13602v2), local TeX
lines 1370–1373 and 1430–1444; the full local source path is recorded
in the [preceding note](2026-09-10-231355-brick-limits-and-two-simple-supports.md).
The notation R(A), C(A) in this note does not include brick-directedness
as a hypothesis. This distinction matters in the examples below.

Modules are right modules and paths are written in traversal order.
The statements about regions work over every field unless a field
restriction is stated.

## Deleting vertices preserves the assertions

Let e be a sum of primitive vertex idempotents and B=A/A(1-e)A. Then
R(A) implies R(B), and C(A) implies C(B).

For R, inflate two equal-class B-bricks to A and extend their dimension
vector by zeros on deleted vertices. A witness Z of that same dimension
vector is necessarily supported on the retained vertices, and hence is
a B-module. Inflation does not change submodules or endomorphisms.
Weights on deleted vertices are unrestricted for X, Y and Z, so the
ambient inclusions of regions are exactly the required inclusions on B.

For C, the representation variety of B at beta is exactly the
representation variety of A at beta extended by zeros. The brick loci
also agree. This is an identification of the varieties themselves,
not just an inclusion of their sets of modules.

Vertex-deletion quotients of brick-directed algebras remain
brick-directed, since inflation is fully faithful. Thus these are valid
reductions inside the source questions. In particular one can always
replace a proposed counterexample by the quotient on the support of
the dimension vector under consideration.

## Quotients annihilating every brick preserve both assertions

Suppose I is an ideal annihilating every finite-dimensional brick of A,
and let B=A/I. Then I is contained in rad A, since all simple modules
are bricks. Inflation identifies the complete brick collections of A
and B, preserving dimension classes, submodules, Hom spaces and
semistability regions. Therefore

    R(A) iff R(B),
    A is brick-directed iff B is brick-directed.

Over an algebraically closed field, inflation also gives a bijection
between the brick components at each dimension vector. Consequently
C(A) iff C(B).

Here is the component argument. Embed Rep_B(alpha) as a closed
subvariety of Rep_A(alpha), and let U be the brick locus of the latter.
Endomorphism dimension is upper semicontinuous, so U is open. The
hypothesis says U is contained in Rep_B(alpha). If an A-component D
meets U, its nonempty open subset D intersect U is dense in D; hence
D is contained in Rep_B(alpha). Maximality as an irreducible subset
of Rep_A(alpha) then makes D a B-component. Conversely, take a
B-component E containing a brick and an A-component D containing E.
The preceding argument puts D inside Rep_B(alpha); maximality of E
therefore gives E=D. This proves the claimed bijection without any
assertion about tangent spaces.

The hypothesis is familiar from the comparison of g-fans: Aoki,
Higashitani, Iyama, Kase and Mizuno, *Fans and polytopes in tilting
theory I: Foundations*, arXiv:2203.15213v4, local
`references/items/arxiv/2203.15213v4/source/arxiv-source.tex`,
lines 2074–2094, characterize it by preservation of the g-fan for
ideals inside the radical. The region and component arguments here
are direct and do not infer geometry from equality of g-fans.

In particular, put I equal to the intersection of the annihilators
of all finite-dimensional bricks. Passing to A/I preserves both
questions and brick-directedness. In the quotient this intersection
is zero. It is enough to intersect finitely many brick annihilators:
successively choose one that strictly decreases the current
intersection, which can happen only finitely often in a
finite-dimensional vector space. Thus the reduced algebra has a
faithful finite direct sum of bricks. This does not say that it has
a faithful individual brick, or that it is minimal brick-infinite.

If I is generated by central nilpotent elements, it annihilates all
bricks: each such element acts as a nilpotent endomorphism of a brick,
and a division ring has no nonzero nilpotent elements. The same
argument applies to generic bricks. For this central-nilpotent
case, generic bricks correspond under inflation with their
endomorphism division rings and endolengths unchanged. No assertion
that an arbitrary ideal annihilating all finite bricks must annihilate
generic bricks is used.

## An arbitrary quotient can destroy the conclusion

Assume k is algebraically closed. Let H=kQ for the quiver

    a:1→2,       b:2→3,       c:1→3.

All representation varieties of H are affine spaces, so C(H) holds.
The [generic-component lemma](2026-09-10-224353-brick-components-and-maximal-semistability-regions.md)
then proves R(H). Put B=H/(ab).

At dimension (1,1,1), the preceding note proves that B has exactly
two brick orbits, represented by

    X: (a,b,c)=(1,0,1),       Y: (a,b,c)=(0,1,1).

They lie in the two different components of the variety ab=0 and
have incomparable regions. Thus both C(B) and R(B) fail.

One can see exactly which ambient witness was lost. The H-brick
Z=(1,1,1), with all three arrows nonzero, has region

    theta_1+theta_2+theta_3=0,   theta_1>=0,   theta_3<=0.

It contains both Theta_X and Theta_Y. But ab acts nontrivially on Z,
so Z is not a B-module. Knowing that both inputs are annihilated by
an ideal does not force an ambient common-region witness to be
annihilated by it.

Neither H nor B is brick-directed: the maps X→Y with components
(1,0,1) and Y→X with components (0,1,0) form a brick cycle in both.
This example therefore does not disprove quotient descent with a
brick-directed ambient hypothesis. It rules out unrestricted descent
of C or R and leaves that additional hypothesis to be used in any
proposed stronger reduction.

## A corner lift need not preserve equality of dimension vectors

Let H be the path algebra of the diamond

    a:1→2,       b:2→4,       c:1→3,       d:3→4,

and put e=e_1+e_4. The corner eHe is the Kronecker algebra, whose
arrows are the paths ab and cd. Its bricks X and Y with these path
values (1,0) and (0,1) both have corner dimension vector (1,1).

Their intermediate extensions to H have dimension vectors

    cX: (1,1,0,1),       cY: (1,0,1,1).

Indeed these are the thin path modules on 1→2→4 and 1→3→4. Both
have top S_1 and socle S_4, restrict to the stated corner modules,
and have no nonzero submodule or quotient supported on the deleted
vertices. The [intermediate-extension characterization](2026-09-10-215114-corners-and-top-socle-supports.md)
therefore identifies them with cX and cY. A corner brick with both
path values nonzero instead has intermediate-extension dimension
(1,1,1,1): all four arrows can be taken nonzero with the prescribed
path values, again with top S_1 and socle S_4.

Thus full faithfulness and stability transport under intermediate
extension do not make it a fixed linear operation on dimension
vectors. In particular equal corner dimensions alone do not permit
applying the ambient equal-dimension region question to cX and cY.
This example concerns the functorial step; it makes no counterexample
claim about the source's brick-directed hypotheses.

## Rigidity is a separate issue

Even the brick-preserving quotient above need not preserve ordinary
self-extensions. For A=k[epsilon]/(epsilon^2), every finite brick is
the simple S and epsilon annihilates it, but

    Ext^1_A(S,S) = k,       Ext^1_(A/(epsilon))(S,S) = 0.

The nonsplit sequence 0→S→A→S→0 gives the first nonzero class;
the standard one-generator periodic resolution computes its dimension
as one. The quotient is k, giving the second equality. This also
explains why preservation of reduced brick components is not
preservation of the module schemes or their tangent spaces.

The resulting valid geometry reductions are support quotients and
ideals annihilating every brick. They do not justify a reduction to
minimal brick-infinite quotients, arbitrary corners, or ordinary
rigidity. Both full source questions and the campaign goal remain open.
