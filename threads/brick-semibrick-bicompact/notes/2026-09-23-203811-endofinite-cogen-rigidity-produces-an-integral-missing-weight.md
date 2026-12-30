# Endofinite cogen-rigidity produces an integral missing weight

Date: 2026-09-23T20:38:11+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field,
of arbitrary characteristic. Use left modules. For an A-module N, write

```text
f_N = cogen N
    = {finite-dimensional modules embedding in a finite sum of copies of N}.
```

A grain is an indecomposable pure-injective module N satisfying
Ext^1_A(f_N,N)=0. This is equivalent to the large tau-inverse-rigidity
condition of Angeleri Hugel--Laking--Sentieri and Schlegel. A generic
module is an infinite-dimensional indecomposable module of finite length
over its endomorphism ring.

**Theorem.** If A admits a generic grain, then its g-vector fan misses an
integral point and mod A contains an infinite semibrick. In particular,
an E-finite algebra has no generic grains, and an algebra whose every
finite-dimensional wide subcategory is functorially finite has no generic
grains.

More precisely, put B=A/Ann_A N and E=End_A N. For finite B-modules M,
the expression

```text
theta_N([M]) = length_E Ext^1_B(M,N) - length_E Hom_B(M,N)       (1)
```

defines an integral linear form on K_0(mod B). Its numerical torsion
pair is exactly

```text
bar T_(theta_N) = {M in mod B : Hom_B(M,N)=0},
F_(theta_N)     = cogen_B N.                                  (2)
```

Here bar T_theta consists of modules all of whose quotients have
nonnegative theta-value; F_theta consists of modules all of whose
nonzero submodules have strictly negative theta-value. If N is generic,
theta_N is outside the g-vector fan of B. Every lift of theta_N through
K_0(proj A) -> K_0(proj B) is outside the g-vector fan of A.

There is no commutativity or central-finiteness assumption on E or its
residue division ring. The theorem does not assert a fixed-dimension
brick family, nor the existence of a generic grain for every brick-infinite
algebra.

## Passing to a faithful module

The A- and B-endomorphism rings of N coincide. Pure-injectivity is
unchanged when a module annihilated by Ann_A N is regarded over B:
systems of linear equations on these modules have the same solutions.
Moreover, a B-extension that splits as an A-extension splits as a
B-extension. Thus

```text
Ext^1_B(cogen_B N,N) -> Ext^1_A(cogen_A N,N)
```

is injective, and N remains a grain over B. Its endolength and its
infinite k-dimension are unchanged.

The module N is faithful over B. Since B is finite-dimensional, finitely
many evaluation maps B -> N have zero common kernel. Combining them
embeds B in a finite sum of copies of N. In particular B belongs to f_N.

The category f_N is closed under submodules and extensions. For the
extension assertion, push out an extension of X by Y, with X,Y in f_N,
along an embedding Y -> N^r. The resulting extension splits because
Ext^1_B(X,N)=0, and its middle term embeds in a finite sum of copies of N.
Thus f_N is a torsionfree class in the finite-length category mod B.
Its associated torsion class is

```text
t_N = {M in mod B : Hom_B(M,N)=0}.
```

Indeed every finite image of a map into N belongs to f_N, and every
member of f_N embeds in a finite sum of copies of N.

Every first syzygy of a finite B-module belongs to f_N: it is a submodule
of a finite projective, and B belongs to f_N. Consequently

```text
Ext^2_B(M,N) = Ext^1_B(Omega M,N) = 0                         (3)
```

for every finite M. This also gives id_B N <= 1 by the injective
dimension form of Baer's criterion. Only (3) is needed below.

## The integral Euler functional

Postcomposition makes Hom_B(M,N), and functoriality makes Ext^1_B(M,N),
left E-modules. Choose a projective resolution of M whose terms are
finite. Each Hom_B(P_i,N) is a direct summand of a finite sum of N, so
has finite E-length. The Hom and Ext groups in (1), being subquotients
of these modules, therefore have finite E-length too.

Apply Hom_B(-,N) to a short exact sequence of finite modules. The
resulting sequence of Hom and first Ext groups terminates at Ext^1
by (3). Additivity of E-length proves that (1) is additive on short
exact sequences. Hence it defines an integral homomorphism on
K_0(mod B). After a basic Morita reduction, the classes of the ordinary
simples identify this with an integral weight in K_0(proj B).

If 0 != X belongs to f_N, then Ext^1_B(X,N)=0 and Hom_B(X,N) != 0.
Thus theta_N(X)<0. Every nonzero submodule of X also belongs to f_N,
so f_N is contained in F_(theta_N).

If Y belongs to t_N, then Hom_B(Y,N)=0, and theta_N(Y)>=0. This holds
for every quotient of Y, since t_N is quotient-closed. Thus t_N is
contained in bar T_(theta_N).

Both inclusions are equalities. If M is not in f_N, its nonzero torsion
submodule t_N(M) has nonnegative theta_N-value, which excludes M from
F_(theta_N). If M is not in t_N, its nonzero torsionfree quotient has
strictly negative theta_N-value, which excludes M from bar T_(theta_N).
This proves (2).

## The missing integral point and infinite semibrick

For a grain N, functorial finiteness of cogen N forces N to be
finite-dimensional. This is the lemma labelled `lem: ff tau` in
Angeleri Hugel--Laking--Sentieri, *Torsion pairs via the Ziegler spectrum*,
arXiv:2403.00475v1, source `ALS_part_1_final.tex`, lines 1083--1097.
It applies to every grain, not only those already corresponding to a
finite brick.

For clarity, the mechanism is that N is an indecomposable injective in
the exact category lim f_N. A functorially finite torsionfree class has
a finite cosilting model, so its corresponding closed set of such
indecomposable injectives is a finite set of finite-dimensional modules.

Our N is infinite-dimensional. Thus f_N, and hence t_N, is not
functorially finite. On the other hand, any weight in a two-term
presilting cone has both numerical torsion pairs functorially finite.
By (2), theta_N cannot belong to such a cone.

Asai, *Bicompact torsion classes and conjectures on brick infinite
algebras*, arXiv:2604.04505v1, Theorem `Thm_Demonet_infin`, source
`bicompact_tors1_arXiv1.tex`, lines 1201--1240, now supplies an infinite
semibrick S in mod B with t_N=T_B(S). Inflation preserves Hom spaces,
so S is also an infinite semibrick in mod A.

The quotient map on projective Grothendieck groups is surjective.
Moreover, base change of a two-term presilting complex along A -> B
is again presilting. One can see the latter directly: maps between
the reduced finite projective terms lift to maps before reduction,
and the equation expressing each such map as a sum of homotopies
survives reduction. Therefore a rigid lift of theta_N over A would
make theta_N rigid over B, a contradiction. This proves the assertion
about every lift. Equivalently, one may use that E-finiteness passes
to quotients.

Finally, Filt_A(S) is a wide category with infinitely many simple
isomorphism classes. A functorially finite wide category in mod A
has a finite projective generator and only finitely many simples.
Thus the all-wide approximation hypothesis excludes the situation
of the theorem.

## Source checks and boundary examples

The identification of a grain with an indecomposable pure-injective
cogen-rigid module is Schlegel, *Infinite tau-tilting theory*,
arXiv:2606.23297v1, source `preprint.tex`, lines 285--315 and 387--405.
Its notion of large tau-inverse-rigidity uses maps with finite-length
image; replacing it with ordinary vanishing of all Hom maps would
change the hypothesis. The same paper's lines 699--735 extract a
generic brick from a generic grain. That extraction is not needed
for the proof above.

The numerical torsion-pair convention and presilting-cone property
are in Asai--Iyama, *Semistable torsion classes and canonical
decompositions in Grothendieck groups*, arXiv:2112.14908v3, source
`arxiv-source.tex`, lines 504--518 and 720--753. Quotient inheritance
of E-finiteness appears at lines 2185--2217. The current arXiv
histories of this paper and Asai 2604.04505 were checked on September
23; the cited versions are current.

For the two-arrow Kronecker algebra and its usual generic module
N=(k(t),k(t);1,t), with arrows from vertex 1 to vertex 2, E=k(t).
Formula (1) gives theta_N=(1,-1). Its strict torsionfree class is
the preprojective class, agreeing with (2). This weight is the
usual missing rational direction. For the finite injective cogenerator
N=DB, (1) is strictly negative on every nonzero finite module, and
(2) gives the pair (0,mod B); the assertion that the weight is missing
uses infinite-dimensional indecomposability essentially.

There is also a firm obstruction to extracting a generic point from
an arbitrary cosilting boundary. Over a connected wild hereditary
algebra let p be the finite preprojective class. It is a torsionfree
class with no nonzero finite Ext-injective: for each indecomposable
preprojective P, the Auslander--Reiten formula gives
Ext^1(tau^- P,P) != 0, and tau^- P is still preprojective. Thus p is
not functorially finite, and its cosilting closed set is nonempty
and has only infinite-dimensional points. Nevertheless lim p contains
no generic module, by Ringel, *Generic representations of wild
quivers*, arXiv:1307.5400v1, source `arxiv-source.tex`, lines 69--76.
This is a checked literature obstruction, not a counterexample to a
campaign conjecture. It rules out arbitrary-boundary extraction
without using additional hypotheses such as E-finiteness.

## Canonical implications

The large-module direction now has a direct route to a missing
integral g-vector and an infinite semibrick. Once a generic grain
is obtained, no specialization of a noncommutative generic brick
is required for these two conclusions.

The remaining global step is to force a generic grain in the
residual brick-infinite E-finite case, or under the stronger
all-wide approximation hypothesis. Ziegler compactness supplies
infinite-dimensional points but not endofiniteness; the wild
hereditary example shows why choosing an arbitrary nonfinite
cosilting class does not solve that step. None of the eight full
campaign targets is resolved by this theorem.
