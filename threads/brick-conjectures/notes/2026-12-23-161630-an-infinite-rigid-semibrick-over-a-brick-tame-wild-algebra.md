# An infinite rigid semibrick over a brick-tame wild algebra

Date: 2026-12-23T16:16:30+09:00
Agent: Codex
Status: proved/agent

Let k be algebraically closed of characteristic zero. There is a basic
connected 16-dimensional k-algebra A and a sequence of finite left bricks
Z_n, n≥1, such that

    dimvec Z_n = (4n+2,4n+2),
    Hom_A(Z_n,Z_m)=0        for n≠m,
    Ext¹_A(Z_n,Z_m)=0       for all n,m.

The algebra is wild and **not strictly wild**. This answers the strict
version of [Mousavand's MathOverflow question, part 2](https://mathoverflow.net/questions/513923/infinite-semibrick-consisting-of-rigid-modules)
negatively. The same question is listed in [the Brick Lodge
inventory](../MOUSAVAND-QUESTIONS.md#does-an-infinite-rigid-semibrick-force-wildness).
We do not settle necessity of ordinary wildness.

In fact all bricks of A admit rational one-parameter coverage in each
dimension. Every positive even dimension contains infinitely many
bricks, yet there is only one generic brick, of endolength two. The example uses elementary affine transformations of a
Kronecker parameter. A single additional map fixes two parameters in
the desired modules. The idea of using a bipartite graph on the two
regular spectra is inspired by [Tang's elliptic correspondence](https://hexagonmath.org/2612.00551v1)
(lines 1579–1723 in the source)
and the [square-zero extension construction](2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md).
The proof here needs no elliptic curve or classification of tame algebras.

## The algebra

Write H for the path algebra of the Kronecker quiver 1⇉2 with arrows
acting forward in our convention. For z∈k let R_z=(1,z) on the two
lines and let R_∞=(0,1). Write D for vector-space duality. Fix a cube
root q of 2, and put

    s(y)=q y,       t(y)=q(y+1),       c=q/(1−q).

In particular s(0)=0 and t(c)=c. The field has characteristic zero
so q has degree three over ℚ. For a pencil (v,w) let

    S(v,w)=(v,qw),       T(v,w)=(v,q(w+v)).

These twists by algebra automorphisms act as the identity on morphism
pairs. Form the H-bimodule and the split square-zero extension

    N = S(H) ⊕ T(H) ⊕ (R_0 ⊗_k D R_c),       A=H⋉N.

The right action on the first two summands is induced by right
multiplications on H. Each summand has dimension four. Thus dim A=16,
and the simples are those of H. For finite H-modules U we have

    N⊗_H U = S(U) ⊕ T(U) ⊕ (R_0 ⊗_k D Hom_H(U,R_c)).          (1)

Indeed the first two assertions hold on free modules and presentations,
and the last follows by duality.

## All bricks

For a brick Z not annihilated by N, set V=NZ and U=Z/V. As in the
square-zero construction, the action is given by an H-epimorphism
b:N⊗_H U→V and the underlying extension of U by V. Necessarily

    Hom_H(U,V)=0,

since any such map gives a square-zero endomorphism through Z→U and
V→Z. Apart from one simple-projective to simple-injective exception,
the two pencils are regular with disjoint spectra. In all cases Z is
split over H. Here is the verification. Use the ordinary Kronecker
Hom table
at lines 325–448, or the standard preprojective, regular and
preinjective matrices.

* The twists preserve each preprojective and preinjective type, so
  those summands of U contribute nothing through the twists. Neither
  a regular pencil nor R_0 maps to a preprojective. Thus V has no
  preprojective summand.
* If U has a preprojective summand, every regular summand in V is
  impossible. To reach a preinjective in V by either term of (1),
  U must have a preprojective or regular summand. A regular summand
  maps nontrivially to every preinjective. The preprojective case has
  one exception in the Hom table, from the simple projective to the
  simple injective. The last term in (1) must be checked in this case.
* More explicitly, if V has any preinjective, all contributions can
  only come from R_0 via that exceptional pair, with U containing the
  simple projective P₀ and V a sum of the simple injective I₀.
  The other possible summands of U satisfy Hom_H(U,I₀)=0, hence
  are also P₀ since this Hom detects the first vertex. Thus here
  U=P₀^a and V=I₀^b. The underlying H-extension splits by projectivity
  of U. There is just one matrix k^a→k^b from the last term, since
  Hom_H(P₀,R_c) and Hom_H(R_0,I₀) are lines. Brickness and surjectivity
  force a=b=1. This gives a single exceptional brick.
* Outside that exception V is regular and U has no preprojective.
  Its regular part U₀ is nonzero because preinjectives do not contribute
  to (1) acting into V. The spectra of U₀ and V are disjoint and
  Ext¹_H(U₀,V)=0. Hence Z splits over H as U₀⊕Z₁ where Z₁ is the
  preimage of the preinjective part U₁, killed by N. If U₁≠0,
  a nonzero map U₀→U₁ lifts to Z₁ and extends by zero to a
  square-zero A-endomorphism. This proves the assertion in the
  regular case.

For the rest of the proof we use only disjoint regular spectra.
Between such objects whenever Hom_H(U,V′)=0 too, all A-maps are
pairs of H-maps (f:U→U′,g:V→V′) satisfying

    gb = b′(1⊗f).                                           (2)

In fact V maps into V′ and the remaining off-diagonal block U→V′
is zero. For these objects the H-splitting is unique.

On a regular block with finite parameter y write the pencil as
(1,y+Y) where Y is nilpotent, using the same letter for a scalar
and its multiple of the identity. Use (1,x+X) on the V side.
The first two summands of (1) give maps only along the edges

    y → x=s(y),             y → x=t(y),

satisfying Xb_e=q b_eY. The point ∞ cannot occur in a connected
regular brick with V≠0 since both twists fix it and the spectra are
disjoint. The last term in (1) gives a single possible additional edge

    y=c → x=0,             Xb_e=0=b_eY,

since D Hom_H(U,R_c) is the quotient at c by Y, and the image of
R_0 in V lies in the kernel of X at 0. The matrix of this last edge
is viewed as a map from the whole y-space killing Y. This convention
makes (2) ordinary intertwining on every edge, in addition to
intertwining the vertex nilpotents.

The bipartite graph with these y and x labels, using nonzero edges, is
connected for a brick. The ordinary edges form parts of doubly infinite
paths indexed on the y side by y+ℤ. Consecutive y-labels differ by one
and the only common neighbor of y and y+1 is q(y+1).
The additional edge joins distinct paths since c∉ℤ.
It cannot cause branching. The edge 0→0 given by s and the edge
c→c given by t are always forbidden by disjointness. Thus every
finite connected support is a path.

The vertex maps Y at the y's and q⁻¹X at the x's give a nilpotent
endomorphism by (2), including the additional edge. They vanish.
We are left with a brick representation of an oriented path and
therefore with the ordinary thin interval, all spaces one-dimensional
and all occurring edge maps normalizable to one.

For any fixed dimension the paths involving the additional edge have
only finitely many choices. Every other path with V≠0 is determined
by its shape, an initial y and the direction of the successive steps.
The labels are affine functions of y. Disjointness and distinctness
delete at most finitely many values in a nonempty such family.
On this open set the matrices of H and the edge maps construct an
algebraic family over the affine line. Indeed on the two twisted
summands the intertwiners have both components equal to the indicated
edge scalar, and the third summand acts by zero. The parameter can
be taken as the first y in increasing integer steps. It is recovered
uniquely from the set of y-labels by taking the one whose predecessor
is absent. Thus there are no repetitions. Finally the H-bricks themselves
have the usual Kronecker coverage. This proves rational brick-tameness.

For even dimension 2h, take an interval of h vertices with no
additional edge. At h=1 use R_y itself. Otherwise take the first h
vertices in the sequence of y and x labels

    y, q(y+1), y+1, q(y+2), y+2, …

where the x-labels occur in even positions. Disjointness holds on a
cofinite open since q≠1. Each x receives a surjective arrow and the
thin path gives a brick. Thus every positive even dimension occurs
in a family. In fact there are exactly two such families up to their
images for every h≥2. List consecutive segments in the doubly
infinite word

    …, x=qy, y, x=q(y+1), y+1, x=q(y+2), …

in that order. The first vertex can have either type. For odd h
the numbers of x and y vertices distinguish the images. For even h
the positions of the x labels relative to the y labels distinguish
them, since the initial y of the y-progression is intrinsic and the
smallest x under steps of q is either qy or q(y+1). No other
nonconstant families occur by the classification. For odd dimensions
there are only finitely many bricks in each.

## The only generic brick

We record the infinite-dimensional calculation separately. A generic
brick is infinite over k but of finite length over its division ring of
endomorphisms. For such a Z with V≠0 the H-pencils U,V are finite over
this division ring. By [the decomposition over division rings](2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md#which-pencils-can-occur)
they are, over k, sums of copies of finitely many finite Kronecker
types and the generic pencil J=(1,z) on k(z). In (1) keep the last
factor as D R_c ⊗_H U. This commutes with sums and is zero on J since
Hom_H(J,R_c)=0 (multiplication by z−c is invertible). Each twist takes
J to J by change of variable. Thus J in U gives no contribution to b
by Hom_H(U,V)=0. No finite regular summand can reach a J in V.
The same Hom table argument works on all the other summands.
In the exceptional pair P₀,I₀ a single matrix of arbitrary size has
no infinite brick by splitting its kernel and image.

In the regular case, split off the regular part of U supported at
finitely many points as before. It is nonzero. The preinjective
summands of U are excluded by exactly the lifting argument above,
even in the presence of copies of J. The extension of copies of J
by V splits by the Sylvester equation in the cited decomposition
argument, since the latter has finite spectrum and bounded Jordan
sizes. Thus such copies would split off over A and cannot occur.
This leaves regular pencils with finite point supports. At c the
tensor D R_c ⊗_H U is still the quotient by the nilpotent operator,
by taking sums of the finite-block calculation. The same nilpotent
endomorphism forces every operator to vanish. A representation of
a finite Dynkin path has no infinite bricks, for instance by
[Sentieri's theorem](https://arxiv.org/abs/2209.05696v2),
source lines 423–427. Consequently no generic brick has V≠0.
If V=0 the decomposition gives only J, whose endomorphism ring is
k(z). It has endolength two.

## Nested paths

For n≥1 take a central edge c→0. On the left append 2n edges,
starting at x=0 and going through

    y=−1, x=−q, y=−2, x=−2q, …, y=−n, x=−nq.

On the right append 2n edges starting at y=c and going through

    x=qc, y=c−1, x=q(c−1), y=c−2, …, x=q(c−n+1), y=c−n.

The left endpoint is a sink, the right endpoint a source. Use the thin
interval and all edge maps one. The spectra are disjoint even **across
the whole sequence**. The y's are −j for j≥1 and c−i for i≥0.
The x's are −lq and q(c−l) for l≥0. Equality within a side of the
displayed path would give j=lq or i=(l+1)q. A cross equality gives
a nonzero polynomial in q over ℚ of degree at most two after multiplying
by 1−q. Neither is possible. The two y-progressions are distinct
since c∉ℤ, and likewise for the x-progressions. There are no extra
edges between the selected vertices, by the integer-step description.

These data define Z_n on the split pencil U⊕V. The action maps onto
V since each x is incident to an ordinary edge and the corresponding
map between regular simples is an isomorphism after twisting. Each y
is also incident to an ordinary edge. The two twists send distinct
labels to distinct labels separately. Thus the submodule killed by N
is exactly V. In detail, if an element projects to a nonzero element
of U on one y-block, choose an incident twist. Under the map
U→S(U) or U→T(U) induced by the element 1 of the underlying twisted
bimodule, this component is unchanged as a vector. It survives in
the x-component with no other contribution from that twist.

The two sides each have 2n+1 regular simples, giving the asserted
vector. By (2) the endomorphism ring is k. Between nested intervals
a morphism is scalar on the common interval. From shorter to longer
the outgoing edge at the short right endpoint forces this scalar to
vanish. In the reverse direction the incoming edge at the short left
endpoint does so. This proves both Hom vanishings.

## All first extensions split

Take any extension 0→Z_m→W→Z_n→0. Write U_i,V_i for the two
parts of Z_i. The submodule NW maps onto V_n and intersects Z_m
precisely in V_m. Indeed the intersection contains V_m and is killed
by N, so the preceding annihilator calculation applies. Thus putting
V=NW and U=W/V gives short exact sequences on both U and V.
The pencils are regular with the same disjoint sets of possible
parameters and are split from one another by the Kronecker Ext table.
The uniqueness of the splitting identifies the original sequence with
its sequence of edge data and vertex nilpotents.

Each vertex in the common interval now has multiplicity two, with a
possible nilpotent operator, and every other vertex has multiplicity
one. Every common edge matrix is triangular with diagonal entries one
in bases respecting the sequence, so is invertible. This holds for
the additional edge too, since we use the matrix on the full space
killing the vertex nilpotent and (2) for the inclusion and projection.
In particular its two endpoint nilpotents vanish. Propagating along
the common edges by Xb_e=q b_eY kills all the others.

We therefore have a short exact sequence of ordinary representations
of the larger oriented path. In this hereditary category the Euler
pairing from either thin interval to the other is zero for unequal
lengths. With h shared vertices there are h−1 internal edges and
one more edge from the support of the first to that of the second.
For identical intervals the Euler value is one. These are exactly the
Hom dimensions computed above, so the Ext¹ spaces vanish. A splitting
of path representations gives an A-splitting by (2).

## Wildness and strict wildness

The radical-square-zero quotient has two loops at each vertex coming
from the two twists. Indeed modulo J_H N+N J_H each twisted regular
bimodule contributes one diagonal line at each vertex. Keep those
loops and one original arrow 1→2. For any pair of endomorphisms X,Y
of a finite vector space W take W⊕W at both vertices. All arrows
go from first copies to second copies, killing second copies. Use
(1,X) at vertex one, (1,Y) at vertex two and 1 on the connecting
arrow. This is a representation embedding of the free two-generator
algebra. The construction is exact and given by a bimodule free of
finite rank over that algebra. The radical equals the second copies.
Every morphism induces the same intertwiner on all four layers, and
every such intertwiner lifts diagonally. The kernel ideal is square-zero.
This proves reflection of isomorphisms and preservation of
indecomposability, hence wildness.

For strict wildness one would have a fully faithful exact k-linear
functor from the three-arrow Kronecker category. Its two-parameter
family of pairwise nonisomorphic bricks with arrow values (1,u,v)
would give an algebraic family of the same kind in one dimension
vector. Indeed tensor with the image of the regular module realizes
the functor by presentations, and its projectivity on the tensor side
gives polynomial matrices after decomposition into vertex projectives.
See also the convention and construction
lines 254–261. If the base-change group has dimension g, the orbit
saturation of this plane has dimension g+1 since every stabilizer has
dimension one. Finitely many curves of bricks and individual exceptions
have saturation of dimension at most g. The coverage already proved
rules this out.
