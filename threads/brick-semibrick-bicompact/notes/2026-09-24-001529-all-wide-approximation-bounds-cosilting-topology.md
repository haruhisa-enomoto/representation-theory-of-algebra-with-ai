# All-wide approximation bounds the topology of cosilting sets

Date: 2026-09-24T00:15:29+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field
of arbitrary characteristic, and let n be its number of simple module
classes. Use left modules. Assume P(A): every wide subcategory of mod A
is functorially finite.

A grain is an indecomposable pure-injective module N satisfying
Ext^1_A(cogen N,N)=0. A set Z of indecomposable pure-injectives is
cogen-rigid if Ext^1_A(cogen Z,Z)=0. Here cogen uses finite-dimensional
submodules of finite direct sums. Two points of a topological space are
indistinguishable if they belong to exactly the same open subsets. The
Kolmogorov quotient identifies such points; it is a T_0 space.

**Theorem.** The following conclusions hold under P(A).

1. Every closed cogen-rigid subset of Zg A has at most n points in its
   Kolmogorov quotient and at most 2^n closed subsets. The same bounds
   hold for every closed rigid set of two-term injective complexes in
   the cosilting correspondence.
2. The finitely presented part of every associated large HRS heart has
   at most 2^n Serre subcategories. Every strict chain of such Serre
   subcategories has at most n steps.
3. If N is an infinite-dimensional grain, its Ziegler closure contains
   a minimal nonempty closed set K consisting of infinite-dimensional
   grains. Either K has at least two points, all topologically
   indistinguishable, or K={G} and a product of copies of G has a
   nonzero direct summand with no indecomposable direct summand.
   In the second case this summand is pure-injective and cogen-rigid.

Consequently the all-wide implication holds for any A whose Ziegler
spectrum is T_0 and whose module category has no nonzero superdecomposable
pure-injective module. Here superdecomposable means having no nonzero
indecomposable direct summand. Both additional conditions can be restricted
to the cogen-rigid closed sets and product classes used in the proof.

These are a topological restriction and a conditional positive result.
Neither additional condition has been deduced from P(A), so the full
Angeleri Hugel--Sentieri question remains open.

## Nested intervals determine strict wide inclusions

For torsion classes u contained in t, put

    W[u,t] = t intersect u^perp,

where perpendicular means Hom-orthogonality in mod A. Consider nested
intervals

    [u',t'] contained in [u,t].

Thus u is contained in u', and t' is contained in t. Consequently
W[u',t'] is contained in W[u,t]. Moreover, equality of these two
subcategories forces equality of the intervals.

To prove the latter assertion, write W for their common value. For any
X in t, its torsion sequence with respect to u has the form

    0 -> u(X) -> X -> Q -> 0,

with Q in t intersect u^perp=W. Since u and W are both contained in
t', extension closure gives X in t'. Therefore t=t'. Now apply the
same sequence to X in u'. Its quotient Q belongs to u', but also to
W, which is contained in (u')^perp. Hence Q=0 and X belongs to u.
Thus u=u'. This argument does not need either interval to be wide.

We use the checked rank theorem in Claim 91: under P(A), every wide
category has a finite algebra model, and strict inclusion of wide
categories strictly increases the number of their simple classes.
In particular a chain of wide categories has at most n strict steps.
Its proof uses Claim 96's all-semibricks-left-finite consequence;
functorial finiteness of a single wide category would not suffice.

## Closed rigid sets have bounded height

Use the Angeleri Hugel--Laking--Sentieri correspondence between closed
rigid sets M of two-term injective complexes and wide intervals

    M <-> [u_M,t_M].

The interval consists exactly of the torsion classes whose maximal
rigid sets contain M. Hence M properly contained in M' gives a strict
reverse inclusion of the associated intervals. Their wide categories
satisfy

    W[u_M',t_M'] properly contained in W[u_M,t_M],

by the preceding argument. Every chain of closed rigid sets therefore
has at most n strict steps.

Fix a closed rigid set M. Every closed subset of M is again closed
and rigid in the ambient spectrum. Thus its lattice of closed subsets
has height at most n, where height counts strict steps.

The module version follows without confusing module and derived
Ziegler topologies. A closed cogen-rigid set Z is contained in a
cosilting module set. For each N in Z let mu_N be its minimal injective
copresentation, viewed as a two-term complex. The set

    M_Z = {mu_N : N in Z}

is rigid. The closed-set criterion in Angeleri Hugel--Laking--Sentieri
states that a rigid set M is closed if and only if H^0(M) is closed
in Zg A. It applies to M_Z and to the corresponding sets for every
closed subset of Z. Strict chains of closed subsets of Z thus lift to
strict chains of closed rigid sets of complexes. They also have height
at most n.

## A topological height lemma

Let X be any topological space whose closed-set lattice has height
at most n. Then its Kolmogorov quotient has at most n points.

Indeed, select m points from different indistinguishability classes.
The induced topology on their finite set Y is T_0. A finite T_0 space
has a chain of closed subsets

    empty = Y_0 properly contained in Y_1 ... properly contained in Y_m=Y.

For example, take successive order ideals along a linear extension
of its specialization order. Lift each Y_i to a closed subset F_i
of X. Replacing F_i by the union of F_0,...,F_i makes the lifts
nested while preserving their intersections with Y. This yields m
strict steps of closed subsets of X. Thus m<=n.

Every closed subset of X is a union of indistinguishability classes,
so there are at most 2^n closed subsets. Applying the lemma proves
part 1. The bound is on topological classes, not isomorphism classes
of modules. No T_0 assumption is silently imposed on a Ziegler space.

For part 2, the maximal rigid set associated to a torsion class is
homeomorphic to the injective spectrum of its locally coherent HRS
heart H. Closed subsets of that spectrum correspond to hereditary
torsion pairs of finite type in H, equivalently to Serre subcategories
of fp H. This gives the same cardinality and chain bounds. It does
not assert that fp H is a length category.

## The remaining obstruction in an infinite grain

Let N be an infinite-dimensional grain. Its closure C in Zg A is
closed and cogen-rigid. It contains no finite-dimensional module:
such an indecomposable is an isolated point in Zg A, so it could
belong to the closure of {N} only if it were N itself.

By part 1, C has finitely many closed subsets. Choose a minimal
nonempty one K. It is closed in the ambient spectrum and consists
of infinite-dimensional grains. Minimality says that every point
of K has closure K. Thus all its points are indistinguishable.

If K has at least two points, this is the first alternative. Suppose
instead K={G}. The module G cannot be endofinite: otherwise it is a
generic grain and Claim 139 produces an infinite semibrick. Its
extension category would be wide with infinitely many simple classes,
contradicting P(A).

Krause's Proposition 6.17 says that an indecomposable pure-injective G
is endofinite if and only if {G} is Ziegler-closed and every nonzero
direct summand of a product of copies of G has an indecomposable
direct summand. Applying its contrapositive gives a nonzero
superdecomposable Q in Prod G. Products and summands of pure-injectives
are pure-injective. Moreover G lies in the product class of a
cosilting module C_0. Thus Q belongs to Prod C_0 and is Ext-injective
in Cogen C_0. Since cogen Q is contained in Cogen C_0, we obtain
Ext^1_A(cogen Q,Q)=0, as asserted.

Now suppose Zg A is T_0 and there are no superdecomposable
pure-injective modules. The first alternative is impossible by T_0;
the second is impossible by the decomposition assumption. Therefore
every grain is finite-dimensional. In any cosilting set Z the finite
modules are distinguishable, so part 1 gives |Z|<=n. Its finite
product is a finite-dimensional cosilting module. Thus every torsion
pair in mod A is functorially finite, and A is brick-finite by the
standard tau-tilting finiteness criterion. This proves the conditional
positive assertion.

## Source checks

- Angeleri Hugel--Laking--Sentieri, *Mutation of torsion pairs for
  finite-dimensional algebras*,
  [arXiv:2602.15798v1](https://arxiv.org/abs/2602.15798v1),
  `source/ALS2_arXiv.tex`, lines 994--1000 and 1138--1160:
  the closed-rigid/wide-interval bijection and the completion interval.
  Lines 1059--1082: the module/complex closed-set criterion.
  Lines 523--530: the homeomorphism with the HRS injective spectrum.
  The official version history was checked on September 24 JST;
  v1 is the current arXiv version.
- Angeleri Hugel--Laking--Sentieri, *Torsion pairs via the Ziegler
  spectrum*, [arXiv:2403.00475v1](https://arxiv.org/abs/2403.00475v1),
  `source/ALS_part_1_final.tex`, lines 1177--1203:
  the locally coherent localization and spectral correspondences.
- Schlegel, *Infinite tau-tilting theory*,
  [arXiv:2606.23297v1](https://arxiv.org/abs/2606.23297v1),
  `source/preprint.tex`, lines 340--347: cogen-rigid sets are contained
  in closed cosilting sets, and their closures are cogen-rigid.
- Krause, *The Spectrum of a Module Category*, Habilitationsschrift
  (1997), published in Memoirs of the AMS 149 (2001), no. 707.
  Proposition 6.17 and its proof, printed page 48, were checked in
  the Benson copy `maths-papers/kl/krause_h/the-spectrum-of-a-module-category.pdf`.
  The repository derivative is
  `references/derived/text/krause-spectrum-module-category-endofinite.txt`,
  physical PDF page 52. Proposition 6.22(1), printed page 50, supplies
  isolation of finite-dimensional points. The source uses right
  modules, so apply it to A^op. The preparation metadata records the
  source hash and page map; no assertion about a different typesetting
  is needed.
- The rank input is proved in
  [the strict-rank note](2026-09-08-133640-rank-descent-for-all-wide-ff.md).
  The generic-grain contradiction is
  [the endomorphism-length Euler theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md).

## Canonical implications

The all-wide hypothesis now has a consequence inside the large-module
and functor theories: every compatible closed set has a uniformly
finite topology after indistinguishable points are identified, and
every associated small HRS heart has a finite Serre lattice.

This does not make the compatible set finite as a set of isomorphism
classes, make the heart noetherian, or produce an endofinite point.
The exact residual obstruction is a minimal closed class with more
than one point, or a singleton closed grain admitting a superdecomposable
product summand. Excluding these phenomena from the all-wide hypothesis
is still necessary for this extraction argument to prove the full target.
All eight full campaign targets remain unresolved.
