# Common support and a finite Weyl boundary search

Date: 2026-09-23T00:04:07+09:00
Agent: /root
Status: proved/agent for the support reduction and numerical exclusion;
verified-computationally for the specified finite Hom--Ext search over Q

## Restricting a bicompact pair to its common support

Let A be a basic finite-dimensional algebra over a field. Suppose
(T,F)=(T_A(M),F_A(N)) is a bicompact torsion pair. The support of a
module means the set of its simple composition-factor types. Put

    S=supp(M) intersect supp(N),
    e=sum of the primitive idempotents indexed by S,
    B=A/A(1-e)A.

The restriction of (T,F) to mod B is bicompact, and is functorially
finite if and only if (T,F) is functorially finite. The empty-support
case means the zero algebra and the zero module category.

Here B is a vertex quotient, not the corner eAe. No annihilation of
both generators by A(1-e)A is assumed.

Indeed, support does not increase under factors, submodules or
extensions. Thus every object of T is supported on supp(M), and every
object of F is supported on supp(N). If nonzero X in T and Y in F have
the same Grothendieck class, their supports coincide and lie in S.
Both are therefore B-modules. Conversely, an equal-class pair in the
restricted halves remains one in mod A, because the Grothendieck group
of mod B embeds on the surviving simple basis.

Consequently the original pair is numerically disjoint if and only if
the restricted pair is numerically disjoint. Claim 82's quotient
restriction gives bicompactness of the latter, with its explicit finite
generators. Asai's numerical criterion now gives the stated equivalence
of functorial finiteness.

The criterion is in Sota Asai, *Bicompact torsion classes and conjectures
on brick infinite algebras*, arXiv:2604.04505v1, source
`bicompact_tors1_arXiv1.tex`, lines 915--1059. It applies over arbitrary
fields. The quotient restriction is proved in
[the quotient-detection note](2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md).

In particular, if Asai's assertion holds for every proper vertex quotient
of A, every counterexample over A must have both M and N sincere, for
every choice of its two finite generators. This also follows from
Claim 16: a missing vertex in F puts its projective in T, and the dual
statement applies to a missing vertex in T. The common-support argument
identifies a specific quotient retaining the numerical obstruction.

## The algebra and the finite pool

For the rest of this note k is algebraically closed of characteristic
zero. Use right modules, traversal-order path products and row matrices.
Let A have quiver

    1 --e1,x1--> 2 --e2,y2--> 3 --e3,x3--> 4

and relations

    x1 e2 e3 - e1 e2 x3 = 0,
    x1 y2 e3 - e1 y2 x3 - e1 e2 e3 = 0.

This is the 24-dimensional Weyl-localization algebra in the earlier
[matched-controller test](2026-09-08-083522-weyl-localization-controller-obstruction.md).
Write S_i, P_i and I_i for its simple, indecomposable projective and
indecomposable injective modules. The tested pool consists exactly of

    S1,S2,S3,S4, P1,P2,P3, I2,I3,I4,
    tau S1, tau S2, tau^-1 S2, tau S3, tau^-1 S3, tau^-1 S4,
    tau^-1 P2, tau^-1 P3, tau I2, tau I3.

The duplicates P4=S4 and I1=S1 are omitted. No assertion is made that
this contains all rigid bricks or all translates of the standard modules.
The [computation record](../../../results/brick-semibrick-bicompact/weyl-boundary-pool.md)
gives the dimension vectors, program, field and output manifest.

**Finite exclusion.** There is no bicompact non-functorially-finite
torsion class whose two canonical semibricks are contained in this pool.

The computation establishes that all 20 modules have End=k and
Ext^1(M,M)=0, and computes all their mutual Hom and Ext^1 dimensions.
These calculations over Q commute with extension to k. The defining
algebra is split, so the minimal presentations defining tau also commute
with that extension. The 20 distinct dimension vectors distinguish the
modules.

There are exactly 96 semibricks in the pool: 1,20,48,26,1 of sizes
0,1,2,3,4 respectively. Among ordered pairs (D,U) of these semibricks,
698 satisfy Hom(D,U)=Ext^1(D,U)=0. Of these, 659 have a displayed
nonzero pool module X with

    Hom(D,X)=0=Hom(X,U).

Such a pair cannot be the canonical boundary of a bicompact class:
canonical generation gives T=T(D), F=F(U), whereas the displayed
vanishings would put X in both halves. The search stores an individual
witness for each of these 659 pairs.

Of the 39 survivors, 38 have a proper common support. Every proper
vertex quotient of A is hereditary: each defining relation uses all
four vertices, so deleting any vertex leaves a path algebra with no
relations. Asai's hereditary theorem and the common-support reduction
therefore exclude these 38 pairs as counterexamples. This argument
does not assert that they all define torsion pairs.

The remaining pair is

    D={I2, tau^-1 S4},       U={P3, tau S1}.

It is excluded numerically in the next section. This completes the
finite exclusion. It is not a solution of Asai's conjecture for A,
let alone for arbitrary algebras.

## The remaining pair has a numerical separator

On vertices 1,2 the relevant Kronecker modules have dimensions

    I2=(2,1),       tau S1=(3,2).

On vertices 3,4 they have dimensions

    tau^-1 S4=(2,3),       P3=(1,2).

All are zero on the other two vertices. Set

    theta=(3,-5,5,-3).

Every nonzero quotient of either lower module has positive theta-value;
every nonzero submodule of either upper module has negative theta-value.
Here is a direct verification that includes all submodules and quotients,
not just the finite search pool.

For I2, the two maps k^2 -> k are the coordinate projections. A
quotient with target dimension one is the whole module; a nonzero
quotient with target dimension zero has dimension (a,0), a=1 or 2.
Their values under (3,-5) are positive.

For tau^-1 S4, take the maps k^2 -> k^3 sending (a,b) to (a,b,0)
and (0,a,b). The two images of every nonzero source vector are
independent. A quotient of source dimension one therefore has target
dimension at most one. A quotient of source dimension two has target
dimension at most three, and source dimension zero forces the zero
quotient. Thus every nonzero quotient has value 5q_3-3q_4>0.

For tau S1, take the maps k^3 -> k^2 sending (a,b,c) to (a,b)
and (b,c). A submodule with target dimension zero is zero. A submodule
with target dimension one has source dimension at most one: the inverse
images of a fixed target line under these two maps intersect in a space
of dimension at most one. Target dimension two permits source dimension
at most three. Thus every nonzero submodule has value 3s_1-5s_2<0.

For P3, the two maps k -> k^2 have independent images. A submodule
with nonzero source is the whole module, of value 5-6=-1. The other
nonzero submodules are supported at vertex 4 and have negative value.

The middle arrows are zero on both direct sums D and U. A quotient
of their lower direct sum, or a submodule of their upper direct sum,
therefore decomposes over the two vertex blocks. Alternatively, its
intersections with the summands give filtrations by their respective
quotients or submodules. These strict inequalities persist under finite
sums and extensions. Hence

    theta(X)>0 for every nonzero X in T(D),
    theta(Y)<0 for every nonzero Y in F(U).

These two classes are numerically disjoint. If they form a bicompact
torsion pair, Asai's criterion makes it functorially finite. Thus this
last survivor cannot refute the conjecture either.

## Canonical implications

Claim 82 gains reflection through the common-support vertex quotient.
The specified Weyl pool is closed as a counterexample search: every
candidate has either a concrete finite common-orthogonal witness, a
proper hereditary common-support quotient, or the displayed numerical
separator. Larger canonical labels and other algebras remain untested.
No eligible full conjecture is resolved.
