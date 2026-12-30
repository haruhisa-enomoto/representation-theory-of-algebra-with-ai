# One Euclidean profile and the two ends of a homogeneous tube

Date: 2026-12-20T15:03:02+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a connected acyclic Euclidean quiver over an algebraically
closed field k. Write |X| for total dimension, x for a dimension vector,
hom for dim Hom and δ for the positive null root normalized to have
sum one. Use finite representations with arrows acting forward and
[the Hom compactification](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).

## 1. A uniform estimate with one exceptional phenomenon

**Theorem.** The entire boundary is the single point

    h(M) = max(0,⟨m,δ⟩)          for indecomposable M,

extended additively. There is a constant C_Q such that for each
indecomposable X,

    sup_{M≠0} |h_X(M)−h(M)| / |M| ≤ C_Q / |X|.

The size factor for translation is one. Convergence need only be
pointwise when the dimensions stay bounded: for example the distinct
Kronecker regular simples escape every finite list while testing
each against itself gives distance at least 1/4 from h.

**Proof.** Use the Euclidean trisection as in [Lenzing, Hereditary
categories, Theorem 8.2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/tilting.pdf#page=132),
and the uniserial decomposition in [Angeleri Hügel–Hubery–Krause](https://arxiv.org/abs/2604.27528v1),
generic-ART.tex lines 757–767. Use the opposite quiver for right
module conventions. In particular for a regular pair M,X of
indecomposables, hom(M,X)≤|M|: filter M by regular simples and
use the simple regular socle of X. Otherwise at most one of Hom
and Ext¹ is nonzero by the trisection, AR formula and directedness
of each transjective component. For example nonzero Hom between
preprojectives requires the source index in τ^(−i)P to be no
larger than the target index, whereas nonzero Ext requires the
reverse strict inequality by translation. The preinjective argument
is dual.

The Euler square of every indecomposable is at most one: on
transjectives it is one. In a tube the vector is a sum of regular
simple vectors with multiplicities around a cycle differing by
at most one in a single consecutive extra segment. Indeed the
unique composition chain follows the Ext arrows, and these have
multiplicity one by AR duality. Its Euler square is the sum of
the squares of multiplicities minus the sum of consecutive products,
hence zero or one. The full cycle vector has square zero, so lies
on the δ ray by the positive semidefinite affine form. The Euler
pairings of every regular simple with its full cycle vanish in
both orders. Thus ⟨m,δ⟩=0 on regulars.

Positive definiteness on the subspace of vectors with zero sum
gives a uniform bound on x−|X|δ. For nonregular pairs the Hom
dimension is the positive part of the Euler pairing, proving the
estimate by the Lipschitz property of positive part. For regular
pairs use the bound above. Add over the test summands. For fixed M,
among bounded-size indecomposables there are only finitely many
transjectives and objects in exceptional tubes of that size. On
homogeneous tubes the vector is proportional to δ, and only the
finitely many tubes meeting M can give a discrepancy. This proves
the assertion also for arbitrary escaping nets. Translation on
dimension vectors fixes δ, giving the size factor.

## 2. The smaller terms for the two-arrow Kronecker quiver

Let F be the abelian category of finitely presented covariant
functors on finite representations. Fix a homogeneous tube. Choose
coordinates so that

    X_n = (1, λ+z : J_n → J_n),      R=k[z]_(z),       J_n=R/zⁿR,

with z acting by multiplication. At infinity exchange the arrows.
Put Z={G : G(X_n)=0 eventually} and B={G : dim G(X_n) is bounded}.
These are Serre subcategories. The larger B will be independent
of the tube.

**Theorem.** For every G the dimension on X_n is eventually an+b
with a a nonnegative integer and b an integer. Moreover

    F/B ≃ finite-dimensional vector spaces over k(z),
    B/Z ≃ fl R × fl R,

where fl denotes finite-length modules. Thus, below a common
generic size, even the bounded observations have two distinct
parts. They come from taking the bottom and the top of a long
Jordan block. The marked quotient functor remembers the tube:
the kernel of the second arrow minus μ times the first is bounded
and survives exactly for μ=λ in this chart.

### Reducing all tests to a single operator

In F/Z a map is invertible if its kernel and cokernel vanish
eventually. More generally a morphism of the quotient induces
natural maps on all J_n with n sufficiently large, commuting with
all R-maps between them. Use a roof and invert its denominator
there. Agreement in the quotient implies agreement eventually by
a common refinement. The converse follows by taking the image
of the numerator. This is a faithful way of checking equalities.
We will construct the morphisms we need inside the quotient.

Let E be evaluation at the first vertex. The first arrow identifies
E with evaluation at the second vertex in F/Z. We thus have an
endomorphism z of E given by the second arrow minus λ times the
first in these coordinates. Every polynomial in z nonzero at zero
is invertible there, so E has an R-action.

For a finitely presented R-module L define H_L(E) by taking the
kernel of the corresponding matrix on copies of E from a finite
free presentation of L. Lifts of maps give morphisms contravariantly
and evaluation on long blocks gives Hom_R(L,J_n). Independence
of lifts and functoriality follow either from presentation relations
or by faithfulness on the tail.

Every G in F/Z has a presentation

    H_M(E) → H_N(E) → G → 0

induced by an R-map N→M. Indeed for a quiver module U, the
representable Hom(U,−) uses one variable per basis vector of U
at the corresponding vertex, with the arrow intertwining equations.
Replacing the two arrows by 1 and λ+z gives exactly the generator
and relation presentation of an R-module L_U. A morphism of
quiver modules acts by the corresponding combinations on generators
and respects these relations. Apply this to a presentation of G
in F. In particular these identifications are available as actual
maps in F/Z.

### The two finite-length categories

Split M,N into free and torsion parts. The displayed map becomes

    E^m ⊕ H_{M_tor}(E) → E^p ⊕ H_{N_tor}(E)
    (x,y) ↦ (D x + b y, c y),

where D is in Smith form with r nonzero diagonal entries z^a.
There is no map from torsion into a free R-module, explaining
the zero block before applying Hom. On J_n each torsion term has
eventually constant dimension, and every component of b lands
in the bottom bounded number of layers. In each pivot row it
therefore lands in z^a E in the quotient. This proves the
eventual formula with leading coefficient p−r: after removing
the pivot images the remaining torsion map has eventually constant
rank, since identifying J_n[z^d] with R/z^d by multiplication by
z^(n−d) makes its matrices independent of n for a common large d.
The slope divided by two is evaluation at h by a three-term
representable resolution. This proves the claimed independence of B.

If the dimension is bounded, every row is a pivot row. The cokernel
in F/Z then splits as the sum of the T_a=E/z^a E from the pivots
and the cokernel of c. The latter is H_L(E) for
L=ker(N_tor→M_tor): every map L→J_n extends to N_tor for n large,
and every map im(N_tor→M_tor)→J_n extends over M_tor. To see both,
all source modules are killed by a fixed z^d, and J_n[z^d] is
injective over R/z^d for n≥d, being the regular module of the
Frobenius algebra R/z^d. Restriction implements the asserted
cokernel isomorphism. Thus the remaining summands are
S_a=ker(z^a:E→E).

Maps among the T_a are precisely R-maps among the J_a. Indeed
the projections J_{n+1}→J_n identify these tops, forcing the
eventual maps to be constant, and polynomial multiplication with
the required divisibility lifts all of them. Maps among the S_a
are also R-maps among the J_a, using inclusions J_n→J_{n+1}
by multiplication by z to identify the bottoms. Explicitly S_a
has coordinate 1 at z^(n−a). A map J_a→J_b given by z^j has
j≥max(0,b−a) and lifts on S_a by z^(j+a−b). Maps between the
two sorts vanish: long composites of projections are identities
on tops and zero on bottoms, and the inclusions give the opposite
pattern. Naturality forces zero in both directions. This proves
the product equivalence since the full subcategory B/Z of F/Z
consists exactly of these sums.

### The leading quotient

In F/B all torsion terms vanish and each nonzero polynomial in z
acts invertibly on E. Thus every object is a finite sum of E.
To see the endomorphism field exactly, evaluate coherent functors
on the representation (1,λ+z) on k(z), using presentations or
filtered colimits of finite subrepresentations. Evaluation is exact
since it is a filtered colimit of exact evaluations. It gives
finite-dimensional k(z)-spaces by the presentations above, of
dimension precisely p−r by the same matrices over the fraction
field. It therefore induces a faithful functor F/B→vect k(z).
All rational functions act on E in F/B, giving fullness on the
generator and hence everywhere.
