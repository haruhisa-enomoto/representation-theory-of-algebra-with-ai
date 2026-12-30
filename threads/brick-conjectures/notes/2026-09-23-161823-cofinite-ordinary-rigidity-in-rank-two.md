# Cofinite ordinary rigidity forces brick finiteness in rank two

Date: 2026-09-23T16:18:23+09:00
Agent: /root
Status: proved/agent

## Theorem and scope

Let A be a finite-dimensional algebra over an algebraically closed field
k of arbitrary characteristic. Suppose A has exactly two isomorphism
classes of simple modules. If the number r of isomorphism classes of
bricks B with Ext^1_A(B,B) nonzero is finite, then A is brick-finite and

```text
number of bricks of A <= 2r+4.                            (1)
```

In particular, the ordinary rigid-brick finiteness conjecture holds for
algebras with at most two simple modules. For one simple module every
brick is simple: a nonsimple module has a nonzero nonscalar endomorphism
obtained by mapping a simple top quotient into its socle.

The theorem concerns ordinary self-extension vanishing, not tau-rigidity.
No minimal brick-infinite quotient, faithfulness, projective-dimension
bound, finite global dimension, or absence of infinite semibricks is
assumed. We may pass to a basic algebra without changing the counts.
Use finite right modules; the statement for left modules follows by
applying the same argument to the opposite algebra.

The full conjecture, with an arbitrary number of simples, remains open
in this campaign. This is a positive partial result, not campaign completion.

## Fixed dimensions and boundary morphisms

Call A brick-discrete when every fixed dimension has only finitely many
bricks up to isomorphism. The theorem's hypothesis implies this property.
Indeed, a rigid module has an open orbit in its representation variety:
the tangent space modulo the orbit tangent space is Ext^1(M,M), so its
vanishing makes the orbit open. There are only finitely many irreducible
components in a fixed dimension, hence only finitely many rigid orbits.
Adding the globally finite set of nonrigid bricks proves brick-discreteness.
This implication works in arbitrary characteristic; no converse from
open orbits to rigidity is used.

We recall and prove the precise boundary consequence needed below.
Let T be a torsion class, let D label one of its lower covers, and let
U label one of its upper covers. The minimal-extension and
minimal-coextension descriptions of the labels give

```text
Hom(D,U)=0=Ext^1(D,U),
every nonzero map U -> D is monic or epic.                (2)
```

For the last assertion, every proper quotient of U belongs to T and
every proper submodule of D belongs to F=T^perp. The image of a map
that is neither monic nor epic would belong to T intersect F=0.
For Ext vanishing, a nonsplit sequence 0->U->E->D->0 would put E
in both T and F by the two minimality properties. Hom vanishing is
torsion-pair orthogonality.

If dim Hom(U,D)>=2, then (2) produces infinitely many bricks of one
dimension. Here is the monic case explicitly. For any nonzero g:U->D,
write C_g=coker g and q_g:D->C_g. Applying Hom(D,-) and using (2)
gives Hom(D,C_g)=k q_g. Therefore any map C_f->C_g induces a scalar
multiple of q_g after composition with q_f. A nonzero such map forces
im f=im g, hence f and g differ by a scalar since U is a brick.
For f=g the same argument gives End(C_g)=k. Thus a projective line
of maps gives pairwise Hom-orthogonal brick cokernels. The epic case
is the dual argument with kernels. All maps have the same type because
their source and target dimensions are fixed; an isomorphism would
contradict Hom(D,U)=0. The resulting dimensions are fixed as well.

Consequently, for a brick-discrete algebra,

```text
dim Hom(U,D)<=1                                         (3)
```

at every torsion class. This is the fixed-dimension consequence of the
previous morphism-pencil theorem, rather than an assumption that there
are no infinite semibricks of unbounded dimensions.

## The rank-two mutation graph

Let V be a nonzero proper functorially finite torsion class. Standard
support tau-tilting and two-term simple-minded correspondences attach
a two-term simple-minded collection X(V) with two objects to V. Its
unshifted part generates V as a torsion class; the underlying modules
of its shifted part generate V^perp as a torsion-free class.

Both parts must be nonempty, since V is neither 0 nor mod A. Thus

```text
X(V)={D_V,U_V[1]},      V=T(D_V).                        (4)
```

There is exactly one downward mutation L(V) and one upward mutation
H(V). The corresponding labels are D_V and U_V, respectively. These
mutations are covers even in the full torsion lattice. In particular,
if L(V)=W is nonzero, then

```text
U_W=D_V.                                                (5)
```

Different nonzero proper vertices have different bricks D_V because
V=T(D_V). This injectivity is crucial for counting nonrigid vertices.
No connectedness assertion about an infinite mutation graph is needed.

Suppose L(V)=W is nonzero. Left mutation of (4) at D_V takes a minimal
left Filt(D_V)-approximation U_V->E_V. The new collection has the
shifted object D_V[1] and the unshifted object D_W. Asai's mutation
formula therefore gives the exact sequence

```text
0 -> U_V -> E_V -> D_W -> 0,       E_V in Filt(D_V).     (6)
```

The approximation is monic: its alternative, an epimorphism, would
give two shifted objects and hence the zero torsion class, whereas
W is nonzero.

If D_V is rigid, Filt(D_V)=add(D_V). Since End(D_V)=k, a minimal
left approximation into this category has target D_V^h with
h=dim Hom(U_V,D_V). Sequence (6) makes h positive, while (3) gives
h<=1. Thus E_V=D_V and

```text
dim D_V = dim U_V + dim D_W > dim D_W.                   (7)
```

Now assume W=L(V) and Z=L(W) are both nonzero. If D_V and D_W
were both rigid, applying (7) first at V and then at W, with (5),
would give

```text
dim D_V > dim D_W,
dim D_W = dim D_V + dim D_Z > dim D_V,
```

a contradiction. We have proved the local rule

```text
D_V and D_(L(V)) rigid  ==>  L(L(V))=0                  (8)
```

whenever L(V) is nonzero. The rule is valid for every brick-discrete
two-simple algebra, without the global cofinite-rigidity hypothesis.

## Counting vertices and bricks

Call a nonzero proper vertex bad when D_V is nonrigid, and let m be
the number of bad vertices. Equation (4) makes m<=r.

There are at most two vertices V with L(V)=0: the zero vertex has
exactly two mutations. There are at most two further proper vertices
V with L(L(V))=0, since each nonzero proper vertex has only one
upward mutation. These are the at most four exceptional vertices
next to the bottom of the mutation graph.

For every remaining rigid vertex V, (8) says that L(V) is bad.
The assignment V->L(V) is injective because every bad vertex has
only one upward mutation. There are therefore at most m+4 rigid
proper vertices, and at most

```text
2m+4 <= 2r+4                                           (9)
```

nonzero proper functorially finite torsion classes in total. Adding
0 and mod A makes the whole support tau-tilting set finite. The
Demonet--Iyama--Jasso finiteness theorem now implies brick finiteness.

In this finite situation every brick is left finite. Its torsion closure
is a nonzero proper vertex: if T(B)=mod A, the singleton semibrick
{B} and the two ordinary simples would correspond to the same torsion
class, contrary to the semibrick correspondence. By (4), B is exactly
that vertex's D_V. Thus bricks are in bijection with the nonzero
proper vertices, and (9) proves (1).

The constant four cannot be lowered. For the two-vertex algebra with
arrows a:1->2 and b:2->1 and relations ab=ba=0, the only bricks are
the two simples and the two indecomposable projectives. All four are
rigid. Its indecomposables are exactly those four modules, by the
length-two Nakayama classification; the simples have no self-Ext
because the quiver has no loops. Hence r=0 and equality holds in (1).

## Source audit and limitations

The following primary-source inputs were checked in their local TeX.

- Asai, *Semibricks*, [arXiv:1610.05860v5](https://arxiv.org/abs/1610.05860v5),
  `arxiv-source.tex`: lines 801--889 give the semibrick and torsion
  correspondences; 1158--1210 give the mutation degree and cover
  property; 2537--2575 give cardinality two and the two parts of the
  simple-minded collection; 2914--2960 give the approximation formula
  and incoming/outgoing labels; 3070--3095 identify these labels with
  those in the support tau-tilting graph.
- Demonet--Iyama--Jasso, *Tau-tilting finite algebras, bricks and
  g-vectors*, [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6),
  `content.tex`, lines 1010--1139: finiteness equivalence and left-finite
  brick correspondence. The fixed-dimension argument above does not
  identify ordinary rigidity with tau-rigidity.
- Barnard--Hanson, *Pairwise Compatibility for 2-Simple Minded
  Collections II*, [arXiv:2010.08645v3](https://arxiv.org/abs/2010.08645v3),
  `final_version.tex`, lines 473--513: the minimal-extension and
  minimal-coextension properties for arbitrary torsion classes.

The pencil proof is the previously audited agent argument in
[`2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md`](../../brick-semibrick-bicompact/notes/2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md).
The present proof removes the minimal-counterexample and faithful-module
assumptions from the earlier rank-two chain argument, and uses the
fixed dimension of its pencils to deduce ordinary rigid-brick finiteness.

The source of the full ordinary rigidity conjecture is
Mousavand--Paquette, *Brick infinite algebras admit infinitely many
non-tau-rigid bricks*, [arXiv:2606.27063v2](https://arxiv.org/abs/2606.27063v2),
`Version_August2026.tex`, lines 439--441. A September 23 forward-citation
lookup for that source was incomplete: Semantic Scholar returned HTTP
429 and OpenAlex supplied no exact-title match. Focused public searches
did not identify a matching rank-two resolution. This records discovery
limits and makes no priority claim.

The argument does not extend merely by considering rank-two mutation
faces: for more simples, torsion classes can have several positive
labels, and one brick can label many different vertices. The injective
count in (4) is then unavailable. Local finiteness of all rank-two
reductions would also not by itself prove global finiteness.

## Canonical implications

The ordinary rigid-brick conjecture is now proved/agent for at most two
simple classes, with the sharp additive bound (1) for two classes.
Any counterexample to its full algebraically closed version has at least
three simples. Cofinite ordinary rigidity passes to quotient algebras
and to finite algebra models embedded as wide subcategories, since
inflation or wide inclusion preserves bricks and injects Ext^1.
Thus every such model with at most two simples is brick-finite as well.

The boundary-pencil claim also applies under brick-discreteness alone,
because its output has one fixed dimension. The full eight-node campaign
remains active and unresolved. No computation or data artifact is evidence
for this theorem.
