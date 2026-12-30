# A perfect-kernel obstruction to Kronecker fixed objects

Date: 2026-10-10T00:16:54+09:00
Agent: /root/adjoint_construction; assembled by /root.
Status: `proved/agent`; not independently audited or owner-checked.
This is a new construction boundary. It does not claim that an object with
zero Grothendieck class is zero.

## 1. Statement and precise scope

Let K_2 be the ordinary split two-arrow Kronecker algebra over any field k.
Let H:Perf(K_2)→Perf(K_2) be an enhanced exact functor represented by a
perfect bimodule kernel. If H induces zero on K0, then

    H(N)=N implies N=0.                                         (1)

In particular there is no nonzero periodic object, even up to suspension:
apply (1) to a shifted positive power of H. The perfect-kernel hypothesis
is part of the statement. No assertion about arbitrary nonenhanced exact
functors is used.

The same theorem holds for Fourier–Mukai functors with perfect kernel on
P1 times P1. Under the standard enhanced equivalence

    Perf(K_2) = Perf(P1),

these are the relevant bimodule functors. A bounded perfect Kronecker
bimodule can be resolved by finite sums of projective bimodules; transporting
them through the tilting equivalence constructs the corresponding finite
complex of external products on P1 times P1. Thus the geometric kernel
scope includes the finite enhanced factorizations used in this campaign.

Primary source for the equivalence: A. A. Beilinson, *Coherent sheaves on
P^n and problems of linear algebra*, Functional Analysis and Its Applications
12 (1978), 214–216, DOI10.1007/BF01681436. Use the theorem and diagonal
resolution on printed page215, specialized to n=1. The local catalog
record is `references/external/beilinson-coherent-sheaves-projective-space-1978.json`;
the already prepared primary-source derivative is
`references/derived/text/beilinson-coherent-sheaves-projective-space-1978.txt`,
page2. No new PDF extraction was performed. The elementary curve facts
used below are also explained in the proof.

## 2. Killing one point forces finite source support

Work first over an algebraically closed field. Write a perfect-kernel
functor as

    H(M)=R p_2*(K tensor^L p_1*M),
    K in Perf(P1 times P1).

For a closed point q, H(O_q) is exactly the derived restriction of K to
{q} times P1, viewed on the second factor. If it vanishes, derived Nakayama
implies that the support of K misses that whole fiber. The projection of
the support to the first P1 is closed, since the projection is proper.
It is therefore a proper closed subset of P1 and hence finite. Thus

    H(O_q)=0 for one q implies K has finite source support.       (2)

This is where properness of the target curve matters. A kernel with
generic nonzero source fiber cannot have a zero fiber at an isolated point.

Suppose (2) holds, and consider a torsion sheaf

    T_(p,l)=O_(P1,p)/(t^l),      l>=1,

at a point p, with t a local parameter. Isolate the source-support component
at p by restricting to an affine neighborhood containing p and no other
source-support points. Let L be its derived pushforward to the target.
The kernel has coherent cohomology supported on a finite thickening of
p times P1, so this pushforward is bounded coherent, and t acts nilpotently
on its cohomology. The two-term local resolution of T_(p,l) gives

    H(T_(p,l))=Cone(t^l:L→L).                                   (3)

If the left side has torsion cohomology, then L has torsion cohomology too.
Indeed at the generic point of the target, (3) says that the nilpotent
endomorphism t^l is an isomorphism on every cohomology group of L. Those
groups must be zero.

For a target point x and a complex with torsion cohomology, define its
local Euler length by

    ell_x(V)=sum_i (-1)^i length_(O_(P1,x)) H^i(V)_x.

Additivity in the triangle (3) now gives the separate identities

    ell_x(H(T_(p,l)))=0 for every target point x.                 (4)

This is stronger than zero total length or zero class in K0(P1).

It already excludes the suggested triangular action at two distinct points:

    H(O_p)=O_p direct_sum O_q[1],       H(O_q)=0.

The second equality forces (2), while the first has local Euler length1
at p and -1 at q, contradicting (4). This exclusion does not even require
H_*=0. A point-selection kernel can instead produce a Tor pair at the
same point, whose two local contributions cancel; that familiar doubling
does not supply the proposed triangular action.

## 3. Finite fixed objects separate recurrent and transient summands

Suppose H(N)=N for a nonzero object N. The category is Krull–Schmidt, so
write N as a finite sum of pairwise nonisomorphic indecomposables T_i with
positive multiplicities d_i. Each H(T_i) is a sum of members of the same
finite list. Its multiplicity matrix M has nonnegative integer entries and

    M d=d.

The elementary graph argument from the [A2 construction](2026-10-10-000910-coupled-a2-corrections-and-phantom-cones.md) applies without
assuming that the ambient category has finitely many indecomposables.
Every cyclic strongly connected component of M is a permutation cycle.
It has no incoming edges from other components, by summing M d=d around
that cycle. All remaining vertices lie in an acyclic subgraph with no
paths into the cycles. Their objects are killed by one common power of H;
call them transient. For every cyclic, or recurrent, T_i, some common
positive power satisfies

    H^a(T_i)=T_i direct_sum Z_i,                                (5)

where Z_i is a sum of transient objects. At least one recurrent summand
exists. For completeness, the cyclic-component assertion follows because
M d=d bounds every component's spectral radius by1, whereas a strongly
connected integer graph with a branch or an edge multiplicity greater
than1 has at least two closed walks of some common length and spectral
radius greater than1.

The underlying coherent indecomposables on P1 are line bundles O(n) and
the torsion sheaves T_(p,l). Every derived indecomposable is a shift of one
of these. Here are the elementary inputs behind that description. Coherent
sheaves on the smooth curve form a hereditary category, so bounded derived
objects split into shifted cohomology sheaves. A coherent sheaf is the sum
of its torsion and a vector bundle, since Ext1(bundle,torsion)=0. A vector
bundle splits into line bundles: choose a line subbundle O(a) of maximal
degree, apply induction to the quotient, and use H1(O(-1))=0 to see that
every quotient summand O(b) has b<=a; the remaining extension groups
H1(O(a-b)) vanish. Torsion modules over the local discrete valuation ring
split into the displayed cyclic modules. Consequently every indecomposable
here has a nonzero K0 class, although sums of their shifts can have class0.

Two additional generation facts will be used.

* A nonzero torsion sheaf T_(p,l) generates the whole point tube at p.
  Multiplication by t has kernel and cokernel O_p; its cone is
  O_p direct_sum O_p[1], since the category is hereditary. Thus O_p is
  in its thick closure, and all T_(p,n) follow by finite extensions.
* A line bundle together with any nonzero torsion sheaf generates
  Perf(P1). They give O_p and the adjacent line bundle through
  0→O(n-1)→O(n)→O_p→0. Two distinct line bundles also generate:
  a section of their quotient bundle with distinct simple zeros gives
  a sum of point sheaves as its cone. Finally two consecutive line
  bundles generate by the diagonal resolution, or Beilinson's n=1 theorem.

These assertions concern thick closures, so they apply to kernels of a
fixed power of an exact functor.

## 4. A zero-K0 fixed object leads to a local-length contradiction

Assume now H_*=0. If there were no transient summands in section3, (5)
would give H^a(T_i)=T_i, contradicting its nonzero K0 class. There is thus
at least one transient object.

First suppose a transient object is a shifted line bundle L. The generation
facts show that no other transient underlying sheaf type can occur:
another line bundle of different degree or a torsion sheaf would make a
common H-power kill all of Perf(P1), contrary to H^nN=N. Thus all transients
are shifts of that same L. Formula (5) and H_*^a=0 give

    0=[T_i]+c[L]

for an integer c. If T_i is a different line bundle, rank and degree make
this impossible; if it is torsion, rank first forces c=0 and degree then
gives a contradiction. T_i cannot be a shift of L because L is transient.
Therefore no transient line bundle exists.

All transients are consequently torsion. The rank in (5) forces all
recurrent objects to be torsion too. A recurrent point p cannot also
support a transient object: a power killing a transient sheaf at p kills
its whole point tube, hence that recurrent object as well.

Choose a power J=H^a large enough that it kills all transient objects,
fixes each recurrent summand modulo transients as in (5), and kills the
skyscraper at at least one transient point q. The latter follows from the
point-tube generation fact. Powers of perfect-kernel functors are still
perfect-kernel functors. By (2), a kernel for J has finite source support.

Take a recurrent summand and remove its common suspension, writing its
underlying sheaf as T_(p,l). Formula (5) becomes

    J(T_(p,l))=T_(p,l) direct_sum Z,

where Z is a sum of suspended torsion sheaves at transient points different
from p. Its local Euler length at p is exactly l>0. But J kills O_q and
its displayed output is torsion, so (4) says that same local Euler length
is zero. This contradiction proves (1) over an algebraically closed field.

The argument never replaces class-zero objects by zero. It allows arbitrary
finite sums of shifts, and the last contradiction takes place separately
at the recurrent support point.

## 5. Field extension and the correction consequence

For a perfect-bimodule endofunctor of the split two-arrow Kronecker algebra
over any field k, extend scalars to an algebraic closure. K0 remains Z²,
with its basis given by the two vertex simples or projectives, so the zero
matrix H_* remains zero after extension. A nonzero finite perfect object
remains nonzero by faithful flatness, and a fixed-object isomorphism remains
an isomorphism. The extended functor has a perfect kernel. The preceding
contradiction therefore proves (1) over k as well. No assertion that a
phantom itself retains zero K0 after base change is needed for this step.

Let P be a smooth proper enhanced category with K0(P)=0, A an
autoequivalence, and let

    a:P→Perf(K_2),       b:Perf(K_2)→P

be finite enhanced functors so that their compositions have perfect
kernels. For any natural map A→b a, its cone U is conservative. Indeed
UY=0 would give a nonzero fixed object aY for

    H=a A^(-1)b,

whose K0 action factors through zero. If aY=0, the same isomorphism already
forces AY=0. This also handles a map b a→A. When the adjoints preserve
perfect objects, the argument applies to the adjoint correction as well.

Thus genuine differential coupling through the ordinary two-arrow
Kronecker category cannot supply a killed seed for this construction.
This extends the previous arbitrary-factorization A2 obstruction. It does
not address wild r-arrow Kronecker categories for r>=3, more general dg
intermediate categories, nonperfect kernels, or a correction that does
not factor through the stated finite category.

No algebra-engine computation, data output, or canonical edit was performed
for this argument. Only the already prepared Beilinson primary-source
derivative was read; the new support and fixed-object proofs are the
constructing-agent contribution.

## Canonical implications

The arbitrary-factorization correction boundary now includes the ordinary
two-arrow Kronecker category. Wild Kronecker and general dg intermediates
remain outside this result. No counterexample to GSC is supplied.
