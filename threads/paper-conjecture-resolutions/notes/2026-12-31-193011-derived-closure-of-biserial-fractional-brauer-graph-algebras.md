Date: 2026-12-31T19:30:11+09:00
Agent: Codex (constructing subagent /root/coxeter)
Status: proved/agent. No independent audit or owner check.

# Derived closure of biserial fractional Brauer graph algebras

## Statement and conventions

Let $k$ be algebraically closed, in arbitrary characteristic. If a basic
finite-dimensional algebra $B$ is derived equivalent to a biserial
fractional Brauer graph algebra $A$, then $B$ is again a biserial
fractional Brauer graph algebra.

This is Conjecture 1.3 of Bohan Xing, arXiv:2605.27738v1, TeX lines
452–458 and 471–478. We work with right modules and multiply paths
in traversal order. It suffices to treat connected algebras, since the
indecomposable factors of the projective homotopy categories correspond
under an equivalence. Write $B=\operatorname{End}(T)$ for a basic tilting
complex over $A$. No connectedness of the tilting mutation graph will
be used.

The first step strengthens the [cyclic descent theorem](2026-09-13-105917-xing-cyclic-cover-reduction.md)
to closure for admissible sources. The cyclic grading in that theorem
lifts to an integral grading, which allows a torus argument on the ordinary
Brauer graph algebra. For a non-admissible source a different integral
grading gives an admissible cover. We keep track of its cyclic deck
action through the equivalence, first on the graph and then on arrows.
In particular we must deal with order-two stabilizers even in
characteristic two.

We use Xing's conventions from TeX lines 546–628 and 637–688. Write
$\rho$ for the successor permutation of half-edges and $d_v$ for
the positive degree of a graph vertex $v$. Write $N=\rho^{d_v}$ on
the half-edges at $v$, also using $N$ for the induced permutation of
edges. We take the direction in which the socle path starting at
the quiver vertex $e$ ends at $Ne$. Thus $N$ may be the inverse of
a Nakayama permutation in the functor convention. All half-edge orbits
have the same length $r$, and
$$
 \operatorname{val}(v)=r o_v,\qquad d_v=F_v o_v,\qquad
 \gcd(F_v,r)=1.                                                   \tag{1}
$$
The last equality follows from $o_v=\gcd(d_v,\operatorname{val}(v))$.
A source is admissible if all edge orbits have length $r$. Otherwise
$r=2m$ and some edge orbits have length $m$, with $N^m$ interchanging
the two half-edges of each such edge.

A nontruncated half-edge at $v$ gives an arrow $a$ from its edge to
the edge of its successor. Its socle path is
$s_a=a\,\rho a\cdots\rho^{d_v-1}a$. In the Gabriel presentation
we omit the arrows at truncated vertices ($d_v=1$). There are the
zero relations on wrong continuations and on paths beyond the socle,
and the two socle paths at a common starting edge agree when both
are present. In particular the idempotents, the proper nonempty
successor paths of lengths $<d_v$, and one socle vector for each
starting edge are a basis. This follows directly since the only
identifications of surviving paths are those between socle paths.

An edge with both ends truncated forces the whole connected algebra
to have a single edge orbit under $N$, by the successor formula at
both ends. More generally, whenever the Nakayama permutation is
transitive on the quiver vertices, $B\cong A$. Indeed $B$ is
self-injective and the Serre functor on the perfect category of $A$
permutes the summands of $T$ by intertwining. We use Xi–Zhang,
arXiv:2310.04012v3, TeX lines 328–340 and 445–453, also for
conjugacy of the vertex permutations. A minimal representative of
$T$ has each of its terms invariant up to isomorphism under the
Nakayama functor, so its two extremal nonzero terms contain a
common indecomposable projective. In positive amplitude the map
between these terms given by the identity on such a summand would
give a non-nullhomotopic morphism to a nonzero shift, since the
differentials are radical. Thus $T$ is a shift of the basic projective
generator. We can exclude this case, and also use the argument on
connected components of covers below.

## 1. Two facts about gradings

Use an ordinary integral grading of an algebra fixing the primitive
idempotents in degree zero. Every bounded complex $U$ of finite
projectives with $\operatorname{Hom}_{K}(U,U[1])=0$ admits an
integral grading of its terms for which the differential has
weight zero.

Indeed, in the category of complexes in the finite interval of
degrees under consideration every self-extension is termwise split.
Its off-diagonal differential gives a map to the shift, and changing
splittings changes that map by a homotopy. Thus the self-extension
space is zero. Equivalently this is rigidity as a module for the tensor
product with a directed line algebra with radical square zero. The
general linear group orbit of this module is open in its representation
variety. For this last fact, the tangent space of the relation scheme
consists of derivations with values in the endomorphisms of the vector
space, and the orbit tangent space consists of inner derivations. The
quotient is the self-extension space, as seen by upper triangular
extension matrices. The stabilizer is smooth since it is the unit
group of an endomorphism algebra. Equality of the tangent spaces
therefore gives openness. The torus twisting by the given grading
preserves the orbit, since the stabilizer of the isomorphism class
is an open subgroup of the connected torus. The torus lifting
proposition of Rouquier, arXiv:1008.1971v1, TeX lines 1963–1976,
now supplies the grading. Graded projectivity also follows by lifting
a homogeneous basis of each term modulo the homogeneous radical and
using the ordinary projectivity of the term.

For the cyclic group $H=\mathbb Z/r$, two $H$-gradings on the same
indecomposable complex in the homotopy category, with respect to
the same algebra grading, differ up to graded isomorphism by a
shift of weight. Indeed decompose an isomorphism and its inverse
into homogeneous maps. The decomposition passes to homotopy classes.
At least one opposite-weight composite is a unit by locality of the
endomorphism ring. Its two factors are isomorphisms by
indecomposability. The inverse of a homogeneous isomorphism can be
taken homogeneous of the opposite weight. This works when the
characteristic divides $r$.

For a cyclic grading of a basic algebra $D$ with the vertex
idempotents in degree zero, use its covering category $D\# H$.
An arrow of weight $q$ from $e$ to $f$ lifts from $(e,i)$ to
$(f,i+q)$. Modules are equivalently graded $D$-modules, and
weight shifts give the deck action. We use two elementary
consequences.

* If $U$ is tilting with graded indecomposable summands, the sum
  of all weight shifts of these lifts is tilting over $D\#H$.
  Vanishing follows by decomposing maps and homotopies by weight.
  For generation use the exact functor sending a module to the
  direct sum of its copies in all weights, with homogeneous algebra
  elements mapping a copy to the corresponding shifted copy.
  This takes a gradable object to the sum of its graded shifts and
  takes the regular module to the regular module of the cover.
  The lifted summands are pairwise nonisomorphic if the grading
  lifts integrally on the algebra and the summands and the original
  tilting complex is basic. A homogeneous self-isomorphism of
  nonzero shift on an ungraded indecomposable is impossible here
  for a grading coming from an integral grading: decompose the
  isomorphism further by integral weights. One component must be a
  unit by locality, whereas a homogeneous endomorphism of nonzero
  integral weight is nilpotent by finite weight support.
  We use basicness in this assertion only for integral lifts.
* The endomorphism algebra of this lifted tilting object is the
  cover of $\operatorname{End}(U)$ with the induced grading on maps,
  with a simultaneous reversal of the sheet labels if required by
  the convention for shifts. This is the homogeneous Hom
  decomposition with its composition law. The deck action is
  exactly reindexing the shifted summands. In particular the
  original algebra of endomorphisms is the orbit algebra.

All coverings of endomorphism algebras used here have homogeneous
radical. For an integral grading this follows by torus invariance,
and remains true on reduction modulo $r$. For a basic graded algebra
with homogeneous radical and vertex idempotents of degree zero the
radical lifts to the radical of its cover, since the lifted ideal is
nilpotent with semisimple quotient. The same holds for radical
powers and socles by the multiplication rule. In particular a full
indecomposable projective upstairs has the same dimension as the
corresponding projective downstairs.

## 2. Admissible sources

Suppose $A$ is admissible. Its basic orbit algebra $R$ under $N$
is the ordinary Brauer graph algebra of the quotient graph with
multiplicities $F_v$ (Xing, TeX lines 1080–1089, or directly the
orbit paths). Choose a representative of each vertex orbit.
Every arrow of $R$ has a weight modulo $r$ given by its displacement
on lifting to $A$, so that $A$ is this cyclic cover of $R$.
Every socle path has weight one, by the choice of $N$. This grading
lifts to an integral grading with constant socle weight $L$. Choose
a common multiple $L$ of all the $F_v$ with $L\equiv1\bmod r$,
possible by (1). At $v$ the sum of the arrow weights around its
cycle is $F_v^{-1}\bmod r$. Choose integral representatives summing
to $L/F_v$, changing one representative by a multiple of $r$.
The distinct cycles use disjoint arrow sets. Omitted truncated
arrows cause no restriction. All relations are homogeneous.

Use the [cyclic descent theorem](2026-09-13-105917-xing-cyclic-cover-reduction.md).
The Serre orbits on the summands of $T$ have length $r$. The
push-downs of one representative per orbit form a basic tilting
complex $U$ over $R$. The algebra $S=\operatorname{End}_R(U)$ in
the homotopy category is a basic ordinary Brauer graph algebra
derived equivalent to $R$, by Antipov–Zvonareva,
arXiv:1908.09645v3, TeX lines 123–125. Moreover $B$ is the cover
of $S$ given by the cyclic grading on maps of the pushed-down
summands, and its Nakayama permutation is a generator of the
deck action, with the same direction on every orbit.

By section 1, grade each summand of $U$ integrally. Its reduction
modulo $r$ gives the existing cyclic grading up to a weight shift
and isomorphism. Adjust the integral shifts separately. Consequently
the cyclic grading of $S$ is the reduction of an integral grading,
up to an algebra isomorphism preserving the chosen idempotents.
Here and below we identify complete primitive idempotent systems
by conjugacy. The local case for $R$ has already been excluded by
the transitive Nakayama argument. Thus the connected graph for $S$
has at least two edges.

### A maximal torus for ordinary Brauer graph algebras

In the algebraic group of automorphisms of $S$ fixing its vertex
idempotents, the identity component of the group of standard
diagonal arrow scalings is a maximal torus. To prove this let $D$
be that diagonal torus. The available integral weights in $D$ are
all assignments in which the sum around each nontruncated graph
vertex times its multiplicity is constant. This follows immediately
from the presentation. For a cycle containing at least two arrows,
one can vary two weights oppositely on that cycle alone. It follows
that the weight space of any arrow on such a cycle is spanned by
that arrow alone. Indeed a path of its weight must use that cycle,
and its count vector differs from the arrow's count vector by a
constant on the cycle. Nonnegativity forces that constant to be
nonnegative. Positive integral weights, obtained by a common
multiple of the socle path lengths, force the constant to be zero.
Socle paths have the common weight, distinct from an arrow's.

An arrow on a one-arrow cycle is a loop at a leaf of multiplicity
at least two. Its edge has another end of valency at least two by
connectedness and nonlocality. Any extra path at that idempotent of
the loop's weight must run around the other end, and is shorter
than its socle path. An automorphism commuting with $D$ already
scales the arrow starting there along the other end. Right
multiplication by that arrow extends each such extra path to
a distinct nonzero successor path, whereas it kills the loop.
Thus the automorphism cannot add such a path to the loop. This
proves that every larger torus containing $D$ is diagonal and
hence equals $D$.

By conjugacy of maximal tori in connected linear algebraic groups,
the integral grading of $S$ can therefore be put in standard
diagonal form. In particular the standard arrows can be chosen
homogeneous for the cyclic grading. Their socle paths have the
same weight, a generator of the cyclic group, since on the cover
their displacement is the Nakayama permutation. Use this displacement
as the cyclic generator.

### Lifting the presentation

Lift each half-edge arrow with its sheet index and the successor
prescribed by the lifted end of that arrow. This gives a successor
permutation. For each lifted graph vertex keep the original socle
path length $d_v$. The permutation $\rho^{d_v}$ shifts the sheet
by the common generator on both half-edges of each edge, so the
required compatibility with the edge involution holds. Truncated
arrows can be restored with that same displacement and degree one.
Each graph vertex of $S$ has a single lifted cycle: if its
multiplicity is $F$, then $F$ times the displacement around the
cycle is a generator and so the displacement itself is a generator.
The lifted relations are exactly the defining scalar-free
fractional Brauer graph relations. This proves admissible closure,
and also shows that the lifted graph vertices correspond bijectively
to those of $S$ and have valencies multiplied by $r$.

The argument uses the integral lift from the original standard
grading. An arbitrary cyclic grading on a Brauer graph algebra need
not admit this lift, as the counterexample to unrestricted ascent
in the cyclic descent note illustrates.

## 3. An admissible cover of a non-admissible source

Now let $r=2m$ and suppose there is a short edge orbit, of length
$m$. On the original quiver assign integral weights constant on
each $N$-orbit of arrows. Choose $L$ as in section 2. At $v$ let
the sum on one complete list of the $o_v$ orbits be $L/F_v$.
Since $\rho$ acts cyclically on these orbits, every socle path has
weight $L$ and every full turn around $v$ has weight $rL/F_v$.
These rules can also be imposed on omitted truncated arrows.
Reducing modulo $r$ gives a cover
$$
 \widetilde A=A\#(\mathbb Z/r).
$$
As in the preceding lifting construction this is a fractional
Brauer graph algebra, now with $r$ distinct copies of every graph
vertex because full turns have weight zero modulo $r$. Its deck
generator $\delta$ acts freely both on graph vertices and on quiver
vertices. The lifted Nakayama permutation sends
$(e,i)$ to $(Ne,i+1)$, so has order $r$ freely on quiver vertices.
Thus every component is admissible. The deck group is transitive
on components by connectedness of the base.

Grade the summands of $T$ integrally and lift as in section 1. The
lifted basic tilting complex $\widetilde T$ has endomorphism algebra
$C$, a cyclic cover of $B$. By section 2 each of its components is
an admissible fractional Brauer graph algebra with the same
Nakayama orbit length $r$. Its reduced ordinary Brauer graph algebra
is derived equivalent to the corresponding reduction for
$\widetilde A$. The deck generator, also denoted by $\delta$,
permutes the chosen primitive idempotents of $C$ freely. It
corresponds to deck reindexing on $\widetilde T$. In particular
on the projective Grothendieck groups the equivalence intertwines
both the deck and the Nakayama permutations. This also holds for
the matching of components.

If one reduced component has just one quiver vertex, then each
component does, by deck transitivity. The transitive Nakayama
argument shows that $\widetilde T$ is a stalk up to shift on
each component, and the shifts agree by deck transitivity.
Consequently $T$ itself is a shift of a projective generator:
forgetting the grading gives a direct sum of copies of $T$.
We exclude this case in what follows.

The rest of the proof descends the presentation of $C$ to its
deck orbit $B$. It is important to distinguish the graph vertices
(successor cycles) from the quiver vertices (edges).

## 4. The exceptional double-arrow cycle

Call a Gabriel arrow short if its socle length is two and long if
the length is at least three. If two short arrows of $C$ are
parallel, from $e$ to $f$, their successors are two short arrows
from $f$ to $Ne$, and the process continues. Since each vertex
has at most two arrows in and out, the whole connected quiver is
a directed cycle with double arrows and radical cube zero. The
same holds on every component by deck transitivity. Its number
$q$ of vertices satisfies $q/\gcd(q,2)=r$ since $N$ shifts by
two. Hence $q=2r$. By (1) each successor cycle has length $2r$,
since $r$ is even and $d=2$. There are two successor cycles,
each passing once through every edge.

The element $\delta^m$ preserves each component on the source
side because a lift of an edge on a short orbit is sent by
$\delta^m$ to its $N^m$-translate in that same component. Each
component contains such a lift. Thus it also preserves every
component on the target side. On the directed cycle of length
$2r$, this fixed-point-free involution on the quiver vertices is
the half-turn $N^m$. Intertwining on the Grothendieck group
now gives $\delta^m=N^m$ on all quiver vertices of $\widetilde A$.
It follows that every original edge of $A$ is short in the sense
of orbit length, so each is a loop paired by $N^m$ and the
connected original graph has one vertex.

In this situation the covering degree of each connected component
over $A$ is two. Indeed the two half-edges of every edge are
opposite on the single cyclic order, since $N^m$ has order two
on the half-edges. Their two arrows have the same endpoint and
the same weight. Following the cyclic order once around the
quiver, half a turn around the graph vertex, has weight $m\bmod r$
because this takes a half-edge to its opposite just as $m$ socle
paths do, and the weight of a full turn is zero modulo $r$.
This proves the degree assertion directly. Hence the component
stabilizer has order two on both sides.

It follows that $B$ has a directed cycle of $r$ vertices with
two arrows at each step, radical cube zero and socle products
given by nondegenerate bilinear pairings between successive
two-dimensional arrow spaces. Indeed radical layers and
multiplication lift to those of the cover. At each start the
product space has dimension one, and we choose its basis freely.

Choose bases successively so that the matrices of all pairings
except the last are identity matrices. Call the last matrix $M$.
Since $r$ is even the freedom left in $M$ is similarity and an
overall nonzero scalar. Explicitly a basis change $G$ in the first
arrow space propagates alternately by $G^{-{\rm t}}$ and $G$,
up to scalar factors from changes of socle basis. The final matrix
therefore changes by $G^{-1} M G$ up to scalar. On doubling the
cycle the last matrix becomes $M^2$ up to these same operations:
after the first $M$ choose the next basis change $M^{-1}$ and
propagate through the identity pairings. But on the cover the two
successor cycles give bases with every pairing the identity.
Consequently $M^2$ is scalar.

Over the algebraically closed field, $M$ is similar up to scalar
to either the identity or the transposition matrix. Indeed normalize
its square to the identity. In characteristic different from two
use the two eigenvalues, and in characteristic two a nonscalar
involution has the unique size-two unipotent Jordan form. Both
possibilities are scalar-free fractional Brauer graph presentations:
take the two arrows at a step as half-edges paired at their source,
use the bijections to the next step given by the permutation
matrices as successor, and give every cycle degree two. The
successor squared respects the edge pairing, all wrong products
are zero and the two surviving products at each start coincide.
This resolves the exceptional case.

## 5. Recognizing graph automorphisms

We may assume no pair of short arrows of $C$ is parallel.
Every algebra automorphism permuting the vertex idempotents then
induces a permutation of the half-edges preserving the edge
pairing, the successor and the degrees.

For details let $J$ be the radical. Use the product on $J/J^2$
with values in $J^2/(J^3+\operatorname{soc}C)$, meaning the quotient
by the intersection with the indicated sum. Its left and right
kernels are both the span of the short arrows. On quotienting by
that span the long arrow lines are intrinsic. At each source,
left multiplication by a linear combination of long arrows has
rank equal to the number of its nonzero coefficients, because
their distinct successors give distinct surviving length-two
paths. Thus the lines are the rank-one locus. The short lines
are individually determined by their endpoints. The successor
of a long arrow is detected by the same product. A short arrow
and its image annihilate $J^2$ on both sides, so the product of
images of two short arrows reads just their short coordinates.
In fact the higher terms in an image also annihilate $J^2$ and
the short leading term kills all higher terms. Thus short successors
are recognized as well.

A long arrow is carried modulo $J^2$ to a nonzero multiple of
its indicated image plus possibly a parallel short arrow. Degrees
are preserved: if the image cycle had greater socle length,
applying the automorphism to a socle word of the original length
would give a nonzero proper successor path modulo the socle and
the next radical power, a contradiction. Apply the inverse for
the other inequality. At a vertex with just one outgoing arrow,
the missing truncated half-edge is uniquely determined, and its
successor is the corresponding missing half-edge at $Ne$.
Automorphisms commute on labels with $N$, since $Ne$ is determined
by the socle at $e$. This proves the assertion and gives a
well-defined graph action of the deck group.

## 6. The deck action is free on graph vertices

This is the point where the fact that the cover came from a tilting
complex matters. Fix corresponding components of $\widetilde A$ and
$C$, with stabilizer generated by $\Delta=\delta^c$ of order $p=r/c$.
The stabilizer contains $\delta^m$, as in section 4, so $p$ is even.
The reduced graphs have the same graph vertices as the respective
upstairs graphs, since $N$ rotates the half-edges within each vertex.
The action of $\Delta$ on them is well defined by section 5.
On the source graph vertices it is free.

Work rationally on the projective Grothendieck group with its
Euler form. On the $N$-invariant subspace take the basis of orbit
sums. Its form is $r$ times the Cartan form of the reduced ordinary
Brauer graph algebra: summing over one orbit in a Hom space gives
the Hom space in the orbit category and summing over the second
contributes the factor $r$. On both sides this construction uses
the presentations from sections 2 and 3. The equivalence preserves
the form and intertwines the actions by $\Delta$ and $N$. In
particular $\Delta$ has the same permutation character on the two
sets of reduced edges.

For an ordinary Brauer graph the Cartan matrix is $D^{\rm t} W D$,
where $D$ is the unsigned vertex-edge incidence matrix, counting
a loop twice, and $W$ is diagonal with entries the multiplicities.
Indeed, around each incident half-edge count paths up to and
including its socle length. Each target half-edge occurs once per
turn. Counting the two socle paths twice at the original edge
compensates for the missing length-zero path, also if a truncated
arrow is restored. Thus the form modulo its radical affords just
the representation on $\operatorname{im}D$, since $W$ is positive
definite over the rationals.

This image is the whole graph-vertex space in the nonbipartite
case. In the bipartite case it lacks the line of the two-coloring
with signs $+1,-1$. This follows by solving $D^{\rm t}z=0$ on
a connected graph. The two reduced graphs have equal numbers of
vertices, equal multisets of multiplicities and the same bipartiteness
by Antipov–Zvonareva, arXiv:1908.09645v3, TeX lines 117–125. We
have excluded one-edge reductions. Consequently the target action
on graph vertices is free in the nonbipartite case by taking traces
of nonidentity group elements.

In the bipartite case the source action of $\Delta^{p/2}=\delta^m$
interchanges the two colors. Indeed it fixes a reduced edge coming
from a short orbit, and acts freely on graph vertices. So $\Delta$
also interchanges the colors. If the target action interchanges
colors too, traces on the missing lines agree for every power and
the target action is again free.

Suppose the target action preserves colors. Then $\Delta$ fixes
exactly two target graph vertices by the same trace calculation.
This requires $p=2$, since otherwise $\Delta^2$ is nonidentity
and can fix no vertices. Also $\Delta=\delta^m$ fixes a reduced
edge on the target by the equality of permutation characters on
reduced edges. Preserving colors, it fixes the two half-edges of
that edge. Since it commutes with successor and edge pairing, it
fixes the entire connected reduced graph. Thus the reduced graphs
both have exactly two vertices, joined by $o\ge2$ parallel edges,
and all reduced edges are fixed on both sides.

It follows that all edge orbits of $A$ are short: $\delta^m$ fixes
the reduced edge of a lift $(e,i)$ exactly when $N^m e=e$ on the
base. Hence $A$ has one graph vertex as in section 4, and
$\Delta=N^m$ on the lifted source quiver vertices. This identity
holds on the target quiver vertices as well, by intertwining.
The two source graph vertices in the chosen component are copies
of the single base vertex and so have equal $F$ in (1). The same
holds on the target by the multiplicity invariant. Therefore all
socle lengths on both sides are $d=oF$, with $F$ odd. On each side
the two successor cycles on the edges have length $ro$. In the
source component the cyclic orders agree: $\Delta$ exchanges graph
vertices, acting on edges by $N^m$, which commutes with each order.

### Excluding the two-vertex exception for $d=2$

Here $o=2$ and $F=1$. Each successor order permutes the two
$N$-orbits of edges, and its square is $N$. On the complex
eigenspace of $N$ for $\lambda=\exp(2\pi\mathrm i/r)$ the two
successor operators, in orbit Fourier bases with suitably chosen
origins, therefore have matrices
$$
 R_1=\begin{pmatrix}0&1\\\lambda&0\end{pmatrix},\qquad
 R_2=\begin{pmatrix}0&\lambda^j\\\lambda^{1-j}&0\end{pmatrix}
$$
for some $j\bmod r$. We may use the transpose of the Euler matrix
so that columns count paths from the indicated starting edges.
Its operator on this eigenspace is $I+R_1+R_2+\lambda I$.
Its determinant divided by $\lambda$ is
$$
 2\cos(2\pi/r)-2\cos(2\pi j/r).
$$
The sign is preserved by the equivalence. Indeed the orbit Fourier
bases can be normalized to be orthonormal, and a real change of
Grothendieck basis intertwining the permutation operators gives
congruence by $H^*$ and $H$ on the indicated eigenspaces. This
multiplies the determinant by $|\det H|^2$. These calculations
concern the integral Cartan data, also in positive characteristic.

On the source $j=0$, so the sign is negative. This forces $j=0$
on the target too. The primitive root distinguishes all shifts
modulo $r$, so the two cyclic orders agree. This gives parallel
short arrows, already treated in section 4.

### Excluding the two-vertex exception for $d\ge3$

On the source component the automorphism $\Delta N^{-m}$ fixes all
quiver vertices and exchanges the two graph vertices. It cannot
lie in the identity component of the automorphism group. Indeed
the connected component acts trivially on the finite set of
intrinsic arrow lines, up to inner changes of idempotents. More
explicitly, along automorphisms acting trivially on the simples
one can conjugate the moved idempotents back locally by units:
near the identity use $\sum_e g(e)e$ to conjugate $e$ to $g(e)$.
The ambiguity in such choices fixes each idempotent and acts by
endpoint scalars on $J/J^2$. Hence the finite permutation of
lines is locally constant. Inner automorphisms are in the identity
component since the unit group is connected.

On the target component the corresponding automorphism $\Delta N^{-m}$
fixes the two graph vertices and every quiver vertex. It acts
diagonally on the arrow lines modulo $J^2$, all arrows being long.
Its order in the outer automorphism group divides two: $\Delta$
has order two, $N^r=1$ and the Nakayama class is central among
outer automorphisms by uniqueness of a Nakayama automorphism
up to inner conjugacy.

We show that this target automorphism is in the identity component.
All relations are homogeneous in path length here. Conjugating by
the length torus and letting its parameter tend algebraically to
zero connects the automorphism to its diagonal linear part. In
detail, the higher terms of an arrow image acquire positive powers
of the parameter. At zero the remaining diagonal map is invertible,
and preserves the relations by specialization. We need only check
that the component group of diagonal scalings has odd order.

Write $E$ for the $ro$ edges and $\rho_1,\rho_2$ for the two cyclic
orders. For each cycle form the integral map on $\mathbb Z^E$
sending an assignment to its sums on the length-$d$ words starting
at each edge. Its image is
$$
 \left\{z:\ \sum_{e\in O}z_e
       \text{ has the same value in }F\mathbb Z
       \text{ for every }N\text{-orbit }O\right\}.
$$
Indeed a column sums to $F$ on each orbit and differences of
consecutive columns generate all the differences of unit vectors
at $e$ and $Ne$, since $\rho_i^d=N$. The two maps therefore have
the same image. The difference of the two maps on the direct sum
has cokernel with torsion of order $F$, by taking the orbit sums.
Its multiplicative kernel is exactly the diagonal scalings,
by the socle relations. Smith normal form shows their component
group has order dividing $F$. Since $F$ is odd, an automorphism
whose square is inner and which lies in a component represented by
a diagonal scaling must be in the identity component.

This contradicts derived invariance of the identity component of
the outer automorphism group. For precision, use a standard
equivalence from the lifted tilting complex, on the chosen
components. Conjugation carries the deck outer class to the deck
outer class since on the tilting summands it is reindexing and on
maps it is exactly the lifted action. It carries the Nakayama class
to the Nakayama class by Serre duality, taking consistent generator
directions. A standard autoequivalence taking the regular module
to itself is given by the corresponding automorphism up to inner
action: its two-sided complex has cohomology only in degree zero
and the other action is read from endomorphisms of the regular
module. Thus the two outer classes under discussion correspond
under conjugation, which identifies the identity components by
Rouquier, arXiv:1008.1971v1, TeX lines 1439–1458. This excludes
the last exception and proves freeness on graph vertices.

## 7. Simultaneous choice of arrows on the cover

We now have a standard admissible presentation for $C$ with an
action of $\delta$ on its graph, free of order $r$ both on graph
vertices and on edges. The automorphism of the algebra itself
need not preserve the standard arrows. We will choose actual
arrow representatives permuted by $\delta$ so that wrong
continuations are zero. The length-two socle products require
care in this step.

In the following calculations, a path along a graph vertex $v$
means one following its successor cycle. Every proper nonempty
successor path belongs to just one such cycle. At each graph
vertex in a set of orbit representatives keep the original arrows.
Choose the arrows for its translates by applying the corresponding
power of $\delta$ to these elements of $C$. Denote the choices by
$A_a$, indexed by the original arrows $a$. This is consistent by
freeness on graph vertices and $\delta^r=1$. Within any one cycle
these choices come from a single automorphism, so all relations
involving only that cycle are preserved. The choices form a basis
modulo $J^2$: the long part of $A_a$ in the arrow space for a long
$a$ is a nonzero multiple of $a$, and short arrows have only
their own short direction.

### Terms from a different cycle

Consider $A_a$ with $a:e\to f$ on the graph vertex $v$. Expand in
the original path basis. Besides a possible socle component, any
path in the expansion on another graph vertex $w$ must be of
length $d_w-1$. For a short $a$ this follows because $A_a$ kills
$J^2$ on the right. In fact any shorter path can be extended by
two arrows and a shortest such term cannot cancel in that
product. The same conclusion holds for a long $a$ by the following
argument.

Suppose there is a shortest term $u$ on $w\ne v$ of length
$l\le d_w-2$. Its next arrow $b$ starts at $f$ on $w$ and is
long. Use the **same** automorphism as for $A_a$ to take the image
of the original arrow mapping to the long line of $b$. This image has nonzero leading
coefficient along $b$, by section 5. The product with $A_a$ must
vanish, since the preimages are on different cycles. But the
proper path $u b$ occurs with nonzero coefficient. Indeed any
contributing prefix must be on $w$ and of length at most $l$,
and the shortest choice forces it to be $u$. This is impossible.

Thus all products $A_a A_b$ between distinct cycles are zero
except possibly socle terms. A nonzero such product requires
$$
 a:e\longrightarrow f,\qquad b:f\longrightarrow Ne
$$
on distinct graph vertices $v,w$. In this situation $e$ and $f$
are incident to both $v$ and $w$, since $Ne$ has the same graph
endpoints as $e$. There is at most one such $b$ for $a$. For
every pair with these endpoints on distinct graph vertices,
whether or not the product vanishes, define the assignment $\tau a=b$, and let $\mathcal D$ be its
domain. It is a permutation of $\mathcal D$ because
$\tau b=Na$, where $Na$ is the successor translate of $a$
starting at $Ne$ and ending at $Nf$. In particular
$$
 \tau^2=N,\qquad \tau\delta=\delta\tau
 \quad\text{on }\mathcal D.
 \tag{3}
$$
For $a\in\mathcal D$, the only possible proper path in $A_a$
along the other graph vertex $w$ is the path $u_a$ of length
$d_w-1$ immediately preceding $b=\tau a$, starting at $e$.
For $a\notin\mathcal D$ there is no such term. This follows from
the preceding length assertion and uniqueness of continuation.
The case $d_v=d_w=2$ in (3) would give two parallel short arrows
from $e$ to $f$, and has been excluded.

### The correction equations

Write $U_a$ for the word $u_a$ using the chosen $A$ representatives
on $w$. It has nonzero coefficient on $u_a$ (for length one this
is the short line, and otherwise use the leading proper path).
It annihilates $J^2$ on both sides and satisfies $J U_a J=0$,
since these statements hold for a penultimate path and all its
arrows were translated by one automorphism. Moreover
$\delta U_a=U_{\delta a}$.

Change the choices to
$$
 A'_a=A_a+x_a U_a\quad(a\in\mathcal D)
$$
and leave the others unchanged. These are still a basis of the
arrow space: only a long arrow can change modulo $J^2$, and only
by a short term. The condition $A'_a A'_{\tau a}=0$ is linear
in $x_a,x_{\tau a}$ since at least one of $U_a,U_{\tau a}$ is
in $J^2$ and the other kills $J^2$. Each such product is in the
socle. One way to see this last assertion is that a product with
a penultimate correction has radical products zero on both sides,
whereas a product of the original chosen arrows on distinct
cycles was already in the socle.

The equations have a solution on the cover. For every $a$ choose
$x_a$ to kill the coefficient of $u_a$ in $A'_a$. There are then
no terms on a different cycle except socle terms. Indeed every
path in $U_a$ starts at $e$, with just the two possible graph
vertices $v,w$. On $w$ the only possible nonsocle term is $u_a$,
by annihilation of $J^2$ and the specified endpoints. Products
between the two different cycles now vanish.

A deck-invariant solution exists without averaging. Every
$\tau$-cycle has length $2r$ since $\tau$ alternates two distinct
graph vertices and $N$ has order $r$ freely on arrows. No two
distinct members of the same cycle have the same deck orbit.
Indeed, if $\tau^j a=\delta^s a$ with $j$ even, $\delta^s$ fixes
a graph vertex and is the identity. If $j$ is odd it interchanges
the two graph vertices of the pair, so $\delta^{2s}$ fixes a graph
vertex and is the identity. Then $\tau^{2j}a=a$ by (3), impossible
since $r$ is even. Thus the deck group acts freely on the set
of $\tau$-cycles. Keep a solution on one cycle per orbit and
translate it to all the others. The equations are carried to one
another by $\delta$, and each equation uses only one cycle.

For clarity, the translated choices preserve all the other
relations that are needed:

* A wrong continuation between different cycles that does not
  belong to (3) remains zero. In fact any term on a different
  cycle in a corrected arrow is still a penultimate term or a
  socle term. Thus a nonzero cross product would be in the
  socle, forcing the endpoints in (3).
* A wrong continuation within one cycle is unchanged. Such a pair
  uses two different half-edges of the same graph vertex at the
  intermediate edge. That edge is a graph loop, so neither arrow
  is eligible for the correction, which requires two distinct
  endpoints there.
* Words of length at least three are unchanged since each correction
  annihilates $J^2$ on both sides and $J U_a J=0$. A length-two
  socle word on a short cycle is unchanged as well. Corrections
  to short arrows belong to $J^2$, and short arrows and their
  images annihilate $J^2$.

Consequently the corrected arrows are deck-equivariant, have the
required zero relations and have nonzero socle words. By projection
to $B$ they give a presentation with the fractional graph on deck
orbits, possibly with scalar factors in the socle relations.
Explicitly, the deck action respects the edge involution and the
successor, and no two paired half-edges can be in the same orbit
by freeness on edges. The degrees descend and $N=\rho^{d_v}$
commutes with the pairing downstairs. There are no further
relations: in the proposed presentation each projective is spanned
by its idempotent, proper successor paths and a single socle
vector. Their number is exactly the dimension of the corresponding
lifted projective, also the dimension of the projective downstairs.
The arrows generate since they are a basis modulo radical square.
Finally $N$ has orbit length $r$ on every downstairs arrow, since
upstairs $N$ preserves the graph vertex and no nonidentity deck
element does.

## 8. Removing the remaining scalars

We use the original derived equivalence once more. It supplies a
Nakayama automorphism of $B$ whose $r$th power acts trivially on
the arrow space, even when a tilting summand has a stabilizer.

Indeed let $\mathcal S$ be the Serre functor on the perfect category
of $A$ given by twisting, chosen strictly periodic of order $r$ by
the explicit formula in Xing's TeX lines 620–628. Choose an
isomorphism $\theta:T\to\mathcal S T$ matching the summands along
their permutation. The composite
$$
 (\mathcal S^{r-1}\theta)\cdots(\mathcal S\theta)\theta
$$
induces scalars on the summands modulo the radical of
$\operatorname{End}(T)$. These are equal around each orbit, since
cyclic rotation gives conjugate maps under the specified
identifications. On an orbit of length $l$, rescaling one component
of $\theta$ multiplies the scalar by the $(r/l)$th power of the
rescaling. Choose roots in $k$ to make every scalar one. The
Serre trace paired with $\theta$ gives a Frobenius functional on
$\operatorname{End}(T)$, and the conjugated Serre action or its
inverse is a Nakayama automorphism, exactly as in the cyclic
descent theorem. Its $r$th power is inner by a unit congruent to
one modulo the radical, hence is the identity on the arrow space.
The automorphism permutes the primitive idempotents of the
summands, which we also use for the deck orbit presentation.

Use now the path basis from section 7 and the Frobenius functional
$\lambda$ zero off the socles and nonzero on each socle line.
Write $c_a=\lambda(s_a)$. This functional is Frobenius because
the socles of the projectives are pairwise nonisomorphic simples
and every nonzero right ideal meets the socle. In the convention
$\lambda(xy)=\lambda(y\eta(x))$ its Nakayama automorphism has
$$
 \eta(e)=Ne,\qquad \eta(a)=\frac{c_a}{c_{\rho a}}Na.
$$
Indeed the only basis path giving a nonzero pairing with $a$
on the left is its complementary successor word, and moving
$a$ around that word gives the socle path at $\rho a$.

The two Nakayama automorphisms differ by conjugation by a unit
which fixes the primitive idempotents, since their permutations
are the same. Modulo radical square this only changes the arrow
coefficients by ratios of vertex scalars. By rescaling $\lambda$
separately at each starting vertex we can therefore arrange that
the displayed $\eta$ agrees on the arrow space with the automorphism
coming from $\theta$. Explicitly, conjugation by a unit of residue
$u_f$ at $f$ multiplies the coefficient for $a:e\to f$ by
$u_{Ne}/u_{Nf}$, obtained by multiplying the socle functional
at $e$ by $u_{Ne}$.

It follows that the product of the coefficients of $\eta$ along
each $N$-orbit of arrows is one, since every such orbit has size
$r$. Rescale the arrows around each orbit so $\eta$ acts by the
pure permutation $N$. Applying the displayed formula to these new
arrows shows that the values of $\lambda$ on their socle words
are constant around each successor cycle. A common rescaling of
the arrows of each such cycle, by a $d_v$th root of the inverse
value, makes every socle word have value one. At each common
starting vertex the two socle words now coincide. This is exactly
Xing's scalar-free presentation.

## Canonical implications

The admissible and non-admissible cases together prove Xing's
Conjecture 1.3 over every algebraically closed field. The cyclic
descent note's counterexample to ascent for unrestricted gradings
remains valid. Here integral liftability and equivariance of the
deck action on Grothendieck groups come from the actual tilting
complex. No restriction on the characteristic or on the mutation
component has been imposed.
