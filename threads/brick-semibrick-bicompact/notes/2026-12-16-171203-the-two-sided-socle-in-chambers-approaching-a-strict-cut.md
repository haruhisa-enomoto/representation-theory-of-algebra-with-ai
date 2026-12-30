# The two-sided socle in chambers approaching a strict cut

Date: 2026-12-16T17:12:03+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use left modules over a finite-dimensional algebra B over
algebraically closed k. Write |−| for k-dimension and D for duality.
A lower sequence at the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
consists here of functorially finite torsion classes v⊂t which
eventually contain each fixed member of t. Take the corresponding
basic tilting modules M, put N=τM, and use Γ=End_B(M) with composition
as multiplication. In fact the tilting and Hom(M,B)=0 assumptions
hold eventually. Indeed DB∈t and B∈f=t^⊥. Lower sequences exist
by using full chambers sufficiently close to the strict separator
from strictly below, as in [Claim 103](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).

Use the simple objects of the **varying** finite heart

    H_v = v^⊥[1] * v,        T_i for i∈+,   U_j[1] for j∈−.

The summand idempotents e_i of Γ correspond to the simple right
Γ-modules under Hom(M,−) from this heart. In particular T_i∈v,
U_j∈v^⊥. There is no assumption that the U_j lie in f or that
all these labels are relative simples of the limiting cut.

## Conclusions

Write J=rad Γ and I={x∈Γ : Jx=xJ=0}. Then

    e_j I e_i ≅ Hom_B(τT_i,U_j)                 (i∈+, j∈−),        (1)

and every other component of I vanishes. This part holds at any
classical tilting chamber with Hom(M,B)=0. Along a lower sequence
**all** the |T_i| and |U_j| tend to infinity, and for one constant
c>0 and all sufficiently late chambers,

    dim e_j I e_i ≥ c |T_i| |U_j|               (i∈+, j∈−).        (2)

There are both signs. Thus the two-sided socle is large on
every one of these pairs. Already a single square-zero ideal
obtained from a fixed pair at the limiting cut accounts for
the lower bounds simultaneously.

## The socle calculation

The projective generator M and injective cogenerator N[1] of H_v
correspond to the right regular and its injective counterpart.
Indeed νM=N[1] by Hom(M,B)=0 and projective dimension at most one.
The sum of the simple quotients of M in H_v is its quotient
by the images of the radical endomorphisms. Ordinary H⁰ is
right exact on H_v. The intersection of the kernels of the
radical endomorphisms of N[1] is its heart socle and H⁻¹ is
left exact. Thus as B-modules, with the indicated idempotent
coordinates,

    M/JM = ⊕ T_i,            {x∈N : Jx=0} = ⊕ U_j.              (3)

Here Γ acts on N by translation. For each T∈v the same
translation gives an isomorphism

    Hom_B(T,M) ≅ Hom_B(τT,N).

Indeed maps through projectives on the left and through injectives
on the right vanish by Hom(T,B)=0 and Hom(DB,N)=0. The latter
follows by applying Hom(DB,−) to the shifted Nakayama resolution.

Right annihilation by J is exactly factorization out of the first
object of (3). On the i-component with i∈+ this leaves a map
T_i→M. Left annihilation by J now says that its translate has
image in the second object of (3). This proves (1). Nonzero top
and socle in (3) ensure the two signs, since N cannot be zero.

## Sizes and maps at lower chambers

Every nonzero map from a member of v to T_i is surjective by
simplicity in H_v and right exactness of H⁰. Dually every nonzero
map from U_j to a member of v^⊥ is injective. These give the
ordinary relative-simple tests at v.

In any bounded size there are only finitely many possibilities
for chamber labels, even without global E-finiteness. Each is the
unique stable brick at a weight in the relative interior of its
mutation facet, by the one-simple silting reduction. Such a
weight has a sign pattern on the finitely many possible vectors of
bounded size. This pattern decides stability for every module
of the bounded size. Thus two different isomorphism types cannot
use the same pattern.

Suppose first that T recurs as a positive simple along a subsequence.
Every proper submodule of T belongs to f by the eventual membership
of fixed objects of t in v. So T is a positive label at the limit.
A longer positive label P surjects onto T with nonzero kernel in f.
Eventually P∈v and the map P→T is a monomorphism in H_v since its
cone is the shift of that kernel. This contradicts simplicity of T.

A recurring U[1] similarly requires U∈f with all proper quotients
in t. Use [Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
on the opposite side, or its dual bound on Ext¹ into a fixed
negative, to take a positive label P with Ext¹_B(P,U)≠0 and
θ[P]<−θ[U]. Eventually P∈v and a nonzero P→U[1] in H_v is
epic. Its kernel is the ordinary extension of P by U and lies
in v. Its θ-value is strictly negative, a contradiction.
Thus the minimum size diverges.

Write X for any of T_i,U_j. For each fixed T∈t and V∈f we have
Hom_B(T,X)=0=Hom_B(X,V) eventually. Indeed use membership of
T in v and the surjection and injection tests above. In
particular all X eventually lie in K by taking V=N₀ for
K={}^⊥N₀. For each fixed pair P,U of positive and negative
labels at the limiting cut we have, uniformly,

    hom(X,P) ≥ c_P |X|,               hom(U,X) ≥ c_U |X|           (4)

with positive constants. For U∈K these are precisely the two
[basis arguments](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#proportional-embeddings-and-quotients)
at t∩{}^⊥P and t∨Tors(U), which only need the two eventual
vanishings on X. Explicitly if a normalized Hom dimension tends
to zero along a subsequence, the class of test modules with this
vanishing limit is closed under extensions and respectively
submodules or quotients. It contains f together with P, or t
together with U. At the indicated functorially finite chamber,
the two terms of the presentation formula for evaluation on X
are therefore o(|X|) for every summand. This is impossible for
a basis. For U outside K one may first embed it into a fixed
negative label in K, using Claim 95, and use the simultaneous
embedding version of (4) for that label.

In detail every nonzero X→P is epic eventually. All proper
submodules of P are in f, so the assertion for U_j follows from
the injection test applied to the image, and that for T_i from
torsion orthogonality. Every nonzero U→X is monic eventually as
well. Each proper quotient of U is in t, and in fact
all of them are in v eventually. To see uniformity one may use
the full chambers approaching θ from below, where positivity
on these quotients and all their quotients is a finite vector test.
For an arbitrary lower sequence choose a single fixed lower chamber as
above, and use eventual membership of its finite generator in v.
For X=T_i now apply the surjection
test to the image, and for X=U_j use orthogonality.

Consequently some fixed positive multiple of |X| copies can be
taken simultaneously for (4), giving an epimorphism to copies
of P and a monomorphism from copies of U. Indeed for U the
evaluation on any nonzero vector is injective on the Hom space.
If r disjoint copies have been chosen, the locus of maps whose
images meet their sum has dimension at most r|U|+|U|−1 by
projectivizing that vector. Use duality for P.

## One square-zero ideal

Take a fixed elementary pair P,U at the limiting cut and
0≠h:τP→U as in
[Claim 92](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md).
Thus h corresponds to a nonzero bimodule map
α:P⊗ₖD U→F/B. Eventually P∈v. For each d:U→N there is a
unique a_d:P→M corresponding by translation to d h.
Use the two-sided ideal of Γ spanned by

    a_d c,       c:M→P,             d:U→N.                          (5)

It is an ideal by naturality. It has square zero since each
c a_d is an endomorphism of the brick P and P is not a summand
of M eventually. Indeed τP has nonzero t-radical by the
[translate test](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md#the-ordinary-torsion-class).
This fixed nonzero radical belongs to v eventually, whereas
τM∈v^⊥.

For a positive i and negative j restrict c to maps through
M→T_i, and d to maps through U_j→N. By (1) the maps (5)
then belong to e_j I e_i and correspond to

    T_i → P  giving c',       U → U_j  giving d',
    d' h (τc') : τT_i → U_j.                                    (6)

Choose the c' and d' as components of joint surjections and
injections from (4). All the maps (6) for the pairs of components
are independent. To see this, precompose α with c'⊗D d'. The
resulting bimodule maps are independent because the joint
tensor map is onto the corresponding sum of copies of P⊗D U.
They are still independent after applying the connecting map
into Ext¹ from T_i along B→F→F/B on the left, since T_i∈t
and Hom(T_i,F)=0. More explicitly this gives maps

    D U_j → Ext¹_B(T_i,B).

Dualizing and composing with the canonical surjection
τT_i→D Ext¹_B(T_i,B) gives exactly (6), by naturality of
the [connecting calculation](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-bimodule-extension-is-an-algebra).
The maps to U kill the ambiguity in the translate since
Hom(DB,U)=0. This proves (2) simultaneously for all pairs.

## Scope

The chamber simples used here need not be the simple modules of
a finite stage in F. The socle is for basic endomorphism algebras,
without weighting by multiplicities in an interior weight.
