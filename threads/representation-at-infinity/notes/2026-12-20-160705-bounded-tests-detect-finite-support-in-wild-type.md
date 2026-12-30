# Bounded tests detect finite support in wild type

Date: 2026-12-20T16:07:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A=kQ for a finite connected acyclic wild quiver over an
algebraically closed field. Use the notation of the
[segment](./2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md) and its
[category of arrows](./2026-12-20-153410-the-category-on-the-open-segment-is-a-category-of-arrows.md).
Write F for the abelian category of finitely presented covariant
k-linear functors on finite modules and set

    N = N_{h₊} ∩ N_{h₋}.

These are the tests of size zero at an interior point of the
segment. Fix a regular component C. Write S_j=τʲS for its
quasi-simples and X[a,b] for its indecomposables, with X[j,j]=S_j.

**Theorem.** For every G in N there is a well-defined integer

    b_C(G) = eventual dim G(X[a,b])       as a→−∞, b→+∞.

It is independent of the choice of S. It comes from an exact
k-linear functor ω_C:N→vect k given by eventual evaluation, once
compatible mesh maps are chosen. These functors together detect
precisely the finite-length objects of F. That is,

    b_C(G)=0 for every C   ⇔   G has finite support on indecomposables.

On any one component the dimensions of a test in N are bounded,
with a bound allowed to depend on C. Conversely, boundedness on
one family with a→−∞, b→+∞ and a+b fixed forces membership in N
by the interior limit. The same holds for size sublinear in |X[a,b]|
on such a family.

## 1. A presentation on the regulars

Write P,R,I for preprojectives, regulars and preinjectives and
allow finite sums. Put B_L=Hom(L,−). On R each G in N has a
presentation by a regular short exact sequence

    0 → L → M → W → 0,             L,M,W in R,
    G|R ≅ coker(B_M → B_L)|R.                                       (1)

The epimorphism on R is induced by an actual map B_L→G in F.
In particular on R we have natural maps

    Hom(L,Z) ↠ G(Z) ↪ Ext¹(W,Z) ≅ D_k Hom(Z,τW).                      (2)

Here D_k is vector-space duality. The composite pairs maps
L→Z and Z→τW by applying the linear form of the extension to
their composite.

To prove (1), present G by a map u:E→E' with
G=coker(B_{E'}→B_E). In the two hearts the projected maps
p_±u are monomorphisms by the description of the endpoint
quotients. For a map of torsion-free modules in either tilt,
this means an ordinary injection with torsion-free cokernel,
as follows by taking tilted cohomology of its cone.
In particular the P-block of u is injective with preprojective
cokernel. Against a regular Z it accounts for the entire
Hom(E_P,Z) by Ext vanishing, and does not affect Hom(E_R,Z).
The I-blocks contribute nothing. This leaves L=E_R→M=E'_R.
It is injective by the plus condition. Its cokernel embeds
in coker(p₊u) by injectivity on P. It therefore has no I summand
and as a quotient of M has no P summand either. This proves (1).
Conversely a cokernel as in (1) belongs to N by the two projections.

Every G in N vanishes off a finite list of transjectives among
the transjectives. This follows from eventual vanishing on the
finitely many preprojective and preinjective ends in the proofs
of the two endpoint quotients. Also G(S_j)=0 for |j| sufficiently
large in each component, either by those quotients or by (2)
and the [Hom bounds](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).

## 2. Constant values and canonical maps after a choice of meshes

For a fixed C put g_j=dim G(S_j). Let κ_{u,v} be the multiplicity
of X[u,v] in L−M+W in the split Grothendieck group. Both families
have finite support. The mesh identity gives

    dim G(X[a,b]) = Σ_{a≤j≤b} g_j − Σ_{a≤u≤v<b} κ_{u,v}.              (3)

This proves boundedness, stabilization in both variables and

    b_C(G) = Σ_j g_j − Σ_{u≤v} κ_{u,v}.                              (4)

We give some details about the maps since stabilization will
also be used on morphisms. Choose a commuting grid of irreducibles
with inclusions decreasing the left endpoint and projections
decreasing the right endpoint. Each elementary square is an almost
split sequence, with one sign changed for commutativity and the
empty interval interpreted as zero. The dimension vectors in the
mesh identity and irreducibility give the indicated mono and epi
directions.

Here is one construction of the grid. Starting from a finite
triangle of intervals with endpoints in [l,r], extend first to
the new right endpoint r+1. Complete meshes ending at X[a,r]
in order of increasing a from l to r. The old summand map from
X[a+1,r] is prescribed when present. The other summand map can
be chosen at the first step and is then supplied by the previous
mesh. The two together are minimal right almost split, since
they give bases of the incoming irreducibles. Take the kernel
maps with the required signs. Dually add a new left endpoint
using minimal left almost split maps in order of decreasing
right endpoint of their sources. Iteration gives the grid.
Each square is a pullback and pushout, so by pasting,

    0 → X[t+1,b] → X[a,b] → X[a,t] → 0                              (5)

is exact for a≤t<b, with the indicated composites as maps.

For a sufficiently negative, applying G to X[a+1,b]→X[a,b]
gives a surjection by the first map of (2) and Hom(L,S_a)=0.
For b sufficiently positive, G takes X[a,b]→X[a,b−1] to an
injection by the second map of (2) and Hom(S_b,τW)=0.
Deep enough in both variables these maps are isomorphisms by (3).
Commutativity identifies all the vector spaces there. Taking
their common value gives ω_C. Equivalently take the colimit
along the inclusions and then the inverse limit along the
projections, both eventually constant at the relevant end.
For a finite diagram a common rectangle works, proving exactness
and naturality. Translation of tests by precomposition with τ
preserves b_C, since it shifts both endpoints.

## 3. Detecting finite support

For a fixed cut j write

    r_j = eventual dim G(X[j+1,b])     as b→+∞,
    l_j = eventual dim G(X[a,j])       as a→−∞.

By (3),

    r_j + l_j = b_C(G) + Σ_{u≤j≤v} κ_{u,v}.                          (6)

Assume every b_C(G) is zero. All the sums on the right of (6)
are then nonnegative. Yet, writing s_j for the vector of S_j
in its respective component, we have

    Σ_C Σ_j (Σ_{u≤j≤v} κ_{u,v}) s_j = dimvec L − dimvec M + dimvec W = 0.

The sum is finite. Positivity forces each coefficient to vanish.
In particular both one-sided limits vanish at every cut.
Only finitely many components contain an interval with κ nonzero.
On any other component (4) kills every g_j, hence (3) kills
every value. On one of the finitely many remaining components,
(3) is already at the corresponding one-sided limit whenever
one endpoint goes beyond the finite range of all indices in (3)
on its own side. Intervals wholly beyond this range give zero
directly. Thus the support on regulars is finite.

The converse is immediate. Finite support is equivalent to finite
length in F. Indeed each simple is a representable modulo its
radical by almost split theory, supported at one indecomposable.
Conversely the sum of the dimensions on finite support strictly
decreases under proper quotients. All finite-length tests lie
in N. Hence the family (ω_C)_C is jointly faithful on the Serre
quotient N/fl F by exactness and the test on images.
