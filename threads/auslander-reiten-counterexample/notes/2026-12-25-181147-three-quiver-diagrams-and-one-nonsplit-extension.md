# Three quiver diagrams and one nonsplit extension

Date: 2026-12-25T18:11:47+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This is a construction of counterexamples to the
Auslander–Reiten conjecture (ARC) using only ordinary
modules. Start with a connected acyclic quiver whose
underlying graph has a single cycle, for example

    • ⇉ •.

Use q=2 in characteristic zero, or any unit q of
infinite order over a field k. The construction will
give a finite-dimensional algebra Γ and a nonprojective
left module K with

    Extⁱ_Γ(K,K) = Extⁱ_Γ(K,Γ) = 0             for every i>0.

After choosing the input, use just these three quivers,

    • → • ← •,          • → • ← •,          • → • ← • → • ← • → • ← •.

A vertex now carries a module. On an arrow apply the
specified exact functor to the module at the tail,
then take a map into the module at the head.
All the algebra constructions use tensor products and
these diagrams. All three Ext calculations use the
same exact sequence. The choices in the construction
are given in §§1–2 and the proof follows in §§3–6.
Sections 7–8 give generalizations. Section 9 counts
projectives and gives a bound for all modules.

This version keeps the end maps of [the double
mapping cylinder](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md) and
uses the [join as a diagram of three modules](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md).
All connecting functors here are exact. In particular
neither adding a vertex with row dual to a specified
module nor restricting to a corner of an algebra is
needed. The repository references have status proved/agent.

## 1. The input

A representation of Q consists of spaces at its
vertices and maps along its arrows. Pick a cycle
edge a, and any vertex p. Write A_u for the
representation with k at every vertex, value u on a
and value 1 on the remaining arrows. Let σ multiply
the map on a by q. Thus σA_u=A_{qu}.

Use as R the algebra of cyclic complexes of six
representations with the last arrow twisted,

    U₀ → U₁ → U₂ → U₃ → U₄ → U₅,           σU₅ → U₀.

Require each consecutive composite to be zero. At
the last join apply σ to the incoming arrow first.
Our R-module M has A₁ at layer zero, zero elsewhere.
Let e be evaluation at p in layer zero, so eM=k.
We use six layers so that vanishing for the first
five projectives is visible immediately. In §7 we
also give the version with just one differential.

Here and below [U,V] lists all Ext groups including
Hom in degree zero. We need only the following facts,
writing P_j^M for the terms of the minimal projective
resolution and starting with the cover P₀^M,

    [M,M]=k·1 ⊕ k·x,    |x|=1,           Ext^{>1}(M,R)=0,
    [M,P_j^M]=0                              (0≤j<5).                     (1)

### Why these facts hold

Removing a leaves a tree. Thus all vertex scalars of
a map A_u→A_v agree. The last equation is (u−v)c=0.
There are as many arrows as vertices. In the ordinary
projective presentation for a quiver the square matrix
of these equations has Hom as kernel and Ext¹ as
cokernel. Higher groups vanish by heredity. Hence
different parameters give zero in every degree,
whereas at equality there is one line in each of
degrees zero and one.

Write C for the product of six copies of kQ, and T
for rotation to the next layer with σ at the return.
An R-module is a C-module V with a map TV→V whose
iterate is zero. Freely adjoining the differential
to V gives J V with underlying V⊕TV, taking the
twisted first summand identically to the second and
killing the second. This also describes the finite
algebra, the square-zero extension of C by T(C).
The functor J is exact and takes projectives to
projectives, by adjunction to forgetting the extra map.

Use A=A₁ at layer zero. For the projective presentation
D₁→D₀ of A over C take the resolution of M with terms

    ⊕_{r+i=j} J Tʳ D_i,                        i=0,1.

Along i take the presentation with sign (−1)ʳ. To
decrease r by one take the identity from the first
summand into the second summand at r−1 and zero on
the other part. These maps anticommute. The latter
identities cancel in pairs leaving the presentation
of A, proving exactness.

On mapping to M the identity steps contribute zero.
The r-th contribution to Extʲ is Ext_C^{j−r}(TʳA,A).
The layers are disjoint or we compare A_{q^{r/6}}
with A₁. Only r=0 survives. On mapping to J V the
contributions to the first summand at r cancel
those to the second at r+1 by the equivalence T.
Precisely, the maps to the second summand at r=0
form a subcomplex and the quotient is a sum of cones
of isomorphisms. This gives

    Extⁱ_R(M,J V)=Extⁱ_C(A,TV).

Thus the regular bound is one. In positions j<5
the free generators of the displayed resolution lie
in layers 0 through 4. The next layer never has index zero.
This proves the last assertion of (1), also on
passing to a minimal resolution.

## 2. Drawing the algebra and its two modules

For algebras R,S, modules on R⊗S carry commuting
actions of R and S. In particular for modules U,V
on the two factors we can use U⊠V, their tensor
product over k with these actions. In all diagrams
morphisms are the maps at vertices commuting with
the structure maps.

### The first quiver forms a join

Let A now denote the algebra of the diagrams

    R           →         R⊗R         ←           R
    U           →          Z          ←           V.

The actual maps into Z are U⊠M→Z and M⊠V→Z.
Call the following module L,

    M           →         M⊠M         ←           M,

using identities for both maps after applying the
arrow functors.

### The second quiver joins two branches at a point

Let W be the algebra of diagrams

    R           →           k         ←           R
    U           →           B         ←           V,

where the actual maps are eU→B←eV. Call the module
with M,k,M and identity maps P. There are two exact
functors G₁,G₂ from R-modules to W-modules,

    G₁(U) = ( U,        eU,       M⊗ₖeU ),
    G₂(U) = ( M⊗ₖeU,    eU,       U     ),

in the displayed order, with identity maps on the
indicated spaces after identifying eM=k. Thus
G₁(M)=G₂(M)=P. The functors agree on our module.
They will have independent effects on its first
extension.

### The third quiver compares the two branches

Set D=A⊗R, H=A⊗W. Use these exact functors,

    I : R-mod → D-mod,                   I(U)=L⊠U,
    F_i : D-mod → H-mod,                 F_i=1⊠G_i.

The latter means apply G_i keeping the commuting A
action. Put N=L⊠M and B₀=L⊠P. Thus I(M)=N and
F₁(N)=F₂(N)=B₀.

The algebra Γ has modules given by the following
zigzag. The second line lists the vertex algebras,
the third the arrow functors.

    0    →    1    ←    2    →    3    ←    4    →    5    ←    6
    R         D         D         H         D         D         R
         I         id        F₁        F₂        id        I

The module with all maps identities after applying
these functors has entries M,N,N,B₀,N,N,M. Cut it
at the arrow 2→3 into the two complementary parts

    X       M         N         N         0         0         0         0
    Y       0         0         0         B₀        N         N         M.

Use the same identities within the two supports.
All other maps are zero.

This specifies ordinary finite-dimensional algebras.
Indeed for an arrow i→j, write A_i,A_j for its
algebras and F for its functor. The off-diagonal
block is F(A_i), with right A_i action obtained by
applying F to right multiplications. The functor is
tensor with this bimodule, first on free modules
and hence on presentations. Take the indicated
diagonal blocks and these off-diagonal blocks.
There are no two consecutive arrows in any of the
three quivers. Thus the product of off-diagonal
blocks is always zero.

### The module for ARC

Let Ω be the kernel of a projective cover over Γ.
Take the middle term K of any nonsplit short exact
sequence

    0 → Ω⁵ Y → K → Ω⁸ X → 0.                                           (2)

The space of extension classes is **one-dimensional**.
All nonsplit choices are isomorphic. The difference
8−5 is the degree of the join class. Equivalently
first take a nonsplit extension of Ω³X by Y and
then take its fifth syzygy.

## 3. One calculation for all three quivers

For a quiver of the shapes above write J_i U for
induction at i. It puts U at i and F_a U at the
heads of its outgoing arrows a, with the natural
structure maps. It is exact by exactness of the
functors, and takes projectives to projectives by
adjunction to the exact evaluation at i. For any
diagram V there is a short exact sequence

    0 → ⊕_{a:i→j} J_j F_a V_i → ⊕_i J_i V_i → V → 0.                     (3)

At a head j the first map places a vector into its
own arrow summand and subtracts its image in V_j.
The last map adds these images to the vector in V_j.
This gives exactness at every vertex. Consequently for
maps to another diagram U use the matrices in each
degree m

    ⊕_i Extᵐ(V_i,U_i) → ⊕_{a:i→j} Extᵐ(F_a V_i,U_j),                    (4)
    (b_i) ↦ (U_a F_a(b_i) − b_j V_a)_a.

Products are written right to left. Indeed for m=0
this is adjunction and for higher m the same formula
follows by naturality of (3), or by resolving each
term. In degree m one gets the kernel of (4), with
the cokernel in degree m−1 as subspace of Extᵐ(V,U).
We will use that the connecting map on a cokernel
is natural in both variables. For products with a
higher extension, this means using the corresponding
end actions, up to the sign of the connecting map.
For a direct check resolve (3) by the cone of a lift
of its first map. A product on either side is induced
by the maps on the two terms of (3), provided by
applying its exact functors to the extension. Moving
the product across one connecting sequence gives
only the usual sign. Equivalently in the long exact
sequences of a short exact sequence of diagrams
the two connecting maps commute up to sign, by the
two possible Yoneda splicings.

We also use that [U⊠V,U′⊠V′]=[U,U′]⊗[V,V′] with
degrees added. Tensor projective resolutions over k.
This gives a projective resolution by splitting
complexes over k into their homology and contractible
pairs. Apply Hom on the projectives and split again.

### The join and the two branches

For L the calculation reduces to

    [M,M] ⊕ [M,M] → [M,M]⊗[M,M],          (b,c) ↦ b⊗1−1⊗c.

Indeed the common middle endomorphism in (4) removes
the diagonal of the two arrow terms. The only missing
class is x⊗x. It gives one more degree by (3). Thus

    [L,L]=k·1 ⊕ k·z,                       |z|=3.                       (5)

For P the same calculation uses just k on the right,
subtracting values on eM. Hence

    [P,P]=k·1 ⊕ k²,

where the last summand lies in degree one and the
first in degree zero. Projection to the two branches
reads the two coordinates. In particular

    G₁(x)=(x,0),                            G₂(x)=(0,x).                 (6)

Indeed taking e on an extension splits it as an
extension of vector spaces.


## 4. The three Ext lists that matter

In (4) from X to itself only the first three
vertices contribute. Since vertex 2 maps identically
to vertex 1, its class is determined by that at 1.
Likewise the class at 1 must be I of the one at 0.
Every arrow pair in (4) is attained by solving
successively for the entries at 1 and 2. The same
works backwards on the last three vertices of Y,
and the entry at 3 is then determined by the arrow
from 4. From Y to X every term is zero. From X to
Y only the arrow from 2 to 3 contributes, giving

    [X,X]=[Y,Y]=[M,M],                   [Y,X]=0,
    Ext^{j+1}(X,Y)=Extʲ_H(B₀,B₀)        (j≥0),        Hom(X,Y)=0.

In particular the dimensions are

    degree               0   1   2   3   4   5   higher
    X to X or Y to Y     1   1   0   0   0   0     0
    X to Y               0   1   2   0   1   2     0                    (7)

by (5),(6) and B₀=L⊠P. In degree four of the
second row take the class corresponding to z⊠1.
By (4) its two products with the first extensions
of X and Y come from applying F₁I and F₂I to x.
In degree five they therefore form the two columns

    z⊠(x,0),                          z⊠(0,x),                           (8)

up to signs. They give a basis.

### The regular bounds

The following table gives upper bounds for degrees
from each module to projectives.

    R       M            1
    A       L            3
    W       P            1
    D       N            4
    H       B₀           4
    Γ       X,Y          5

Indeed each projective is a summand of a sum of
vertex inductions of projectives. For A in (4)
the only extra targets at the head are products of
a projective with M. All tests there stop at two.
For W the head is over k. The next two rows follow
by tensor products. For Γ the extra targets are

    L⊠R,          D,            A⊠G_i R.

The tests from N to L⊠R stop at four by (1),(5).
The tests from B₀ to A⊠G_i R also stop at four.
Indeed [P,G_i R] stops at one by (4) for W. On its
branches one tests M to R and to copies of M.
Thus (4) at Γ gives the last bound, allowing one
more for the cokernel.

## 5. Why these calculations survive the syzygies

Here is a useful way of checking the shifts before
constructing any actual projective covers.

In each quiver call the displayed nonzero modules at
its vertices the assigned modules T_i. Thus each
arrow functor gives F_a T_i=T_j. Given a number n,
test the following for each vertex and each arrow,
including the identity at a vertex as an arrow.

    [T_j, F_a(P_l^{T_i})]=0             for 0≤l<n,       a:i→j.         (9)

If (9) holds, then for any two diagrams U,V with
entries either zero or the assigned modules,

    [U,P_l^V]=0                         for 0≤l<n.                      (10)

Indeed resolve the terms of (3) for V by their
induced resolutions and take the cone of a lift of
the injection. This produces a resolution of V
whose l-th term is a sum of J_i P_t^{T_i} with
t=l or l−1. For maps from U to each such induction
use (4). Its vertex and arrow terms all vanish
by (9), since each nonzero entry of the induction
is one of those targets and each source of a test
is the assigned module. Any projective resolution
contains the minimal one as a direct summand, so
this proves (10).

Check (9) with n=5.

* For A the arrow targets have one projective
  from the resolution of M and another factor M.
  The identity test on M⊠M uses the tensor resolution.
  In each case (1) kills a factor in the required
  positions. Thus (10) gives [L,P_l^L]=0 there.
* For Γ the identities on M,N,B₀ have (9) by (1)
  or the preceding calculation on L. The arrows
  labelled I retain M in its resolution, while F_i
  **retain L in its resolution**. Thus the same
  factors prove (9) for every arrow. For example
  the summands of F_i on the tensor resolution of
  N have the form P_t^L⊠G_i(P_u^M), t+u=l. We need
  no vanishing test for the second factor.

This is why the two copies of D on each side of H
are useful. An arrow inserting L leaves the last
factor unchanged. An arrow changing the last factor
leaves L unchanged. There is no arrow composing the
two. In particular the proof at W never asks for
(9) at the scalar vertex.

### Ordinary dimension shifting

For U,V in {X,Y} and r>0, r+s>5 the consecutive
connecting maps give isomorphisms

    Extʳ(U,V) → Ext^{r+s}(U,ΩˢV).                                      (11)

At the step l<s the two degrees tested against P_l^V
are r+l and r+l+1. For l<5 use (10). For l≥5 use the
regular bound since r+l>5.

Put X′=Ω⁸X, Y′=Ω⁵Y. Apply (11) with r>0, shifting
the source afterwards by the usual dimension shift.
The results for i>0 are

    Extⁱ(X′,X′) = Extⁱ(X,X),                Extⁱ(Y′,Y′) = Extⁱ(Y,Y),
    Extⁱ(X′,Y′) = Ext^{i+3}(X,Y).                                      (12)

The connecting maps respect the two products in (8).
In detail, if δ_X and δ_Y are the exact sequences
defining the two syzygies, then each transported
class satisfies

    new class · δ_source = δ_target · old class

with products in composition order, so this follows
from associativity. Also [Y′,X′]=0 including Hom.
The resolution of X uses no vertices past 3 by (3).
For Y take a projective resolution on vertices 4,5,6
and attach at 3 the value of F₂ at 4, with identity
arrow. This operation is exact, left adjoint to
restriction to the three vertices, and takes
projectives to projectives. Its syzygies are
therefore generated at vertices 4,5,6, also on
taking minimal summands. This proves the vanishing
by adjunction.

## 6. The conclusion

In view of (7) and (12), Ext¹(X′,Y′) is a line.
Nonzero multiples differ by an automorphism of Y′.
Write w for the class of (2). For i>0, the maps

    Extⁱ(X′,X′) ⊕ Extⁱ(Y′,Y′) → Ext^{i+1}(X′,Y′)
                    (a,b) ↦ w a − b w                                 (13)

are isomorphisms. At i=1 use (8) and in higher
degrees both sides vanish. At i=0 the identity
of X′ already hits w.

To check that this suffices, apply Hom(−,X′) to (2).
This identifies [K,X′] with [X′,X′] by [Y′,X′]=0.
Applying Hom(−,Y′) shows that Ext^{i+1}(K,Y′) is
Ext^{i+1}(X′,Y′) modulo the second column of (13)
for i≥0, since the next second column is injective.
Thus in Hom(K,−) the connecting map out of Extⁱ(K,X′)
is the first column modulo the second. It is onto
at i=0 and invertible for i>0. This proves

    Extⁱ(K,K)=0    (i>0).

The regular bound in §4 gives Extⁱ(K,Γ)=0 for i>0
by (2) and dimension shifting. Restrict to 4,5,6.
This takes projectives to projectives, since there
are no incoming arrows from the other vertices.
There K restricts to the restriction of Y′. If K
were projective, Y′ would be projective by induction
from these same vertices, contrary to Ext¹(Y′,Y′)=k.
This proves ARC failure.

The nonsplit extension of Ω³X by Y corresponds to
the class z⊠1 in (7). Take its horseshoe resolution.
The off-diagonal terms are radical since the
projectives for X are generated at 0,…,3 and those
for Y at 4,…,6. So it is minimal. The fifth syzygy
is an extension as in (2) with class transported
by (12), by the commutative diagram of the horseshoe.
This proves the alternative prescription. In particular
one can construct the class solely by tensoring x
with itself, the two connecting sequences and ordinary
dimension shifting.

## 7. One differential, arbitrary regular bound and the exact row

The proof so far is complete for §1. Here are wider
hypotheses. Use any finite R-module M with

    eM=k,       [M,M]=k·1 ⊕ k·x,      |x|=1,       Ext^{>h}(M,R)=0.

Set b=max(h,1), n=3b+2. Replace 5,8 in (2) by
n,n+3. Either of the following conditions suffices,

* [M,P_j^M]=0 for 0≤j<n, or
* in each degree i the row
  ⋯→Extⁱ(M,P₁^M)→Extⁱ(M,P₀^M)→0 is exact.                            (14)

Indeed in §4 the upper bounds for M,L,P,N,B₀ and
X,Y become b,2b+1,b,3b+1,3b+1 and 3b+2, respectively.
The vanishing proof works word for word. The input
[over every field](2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#the-ordinary-algebra-at-the-bottom)
has this vanishing if the number d in that construction
is taken ≥n, since its proof gives zero for every
j<d. For instance take d=n+1.

For the initial quiver of §1 with any number of layers,
including a single square-zero differential, (14) holds.
Use the resolution given there with the corresponding
rotation T. In each regular test the step from r+1
to r acts by zero, because it kills the second summand
used in identifying Ext into a free module. The rest
of the row consists of

    Extⁱ_C(A,T^{r+1} D₁) → Extⁱ_C(A,T^{r+1} D₀).

This is an isomorphism in every degree since
[A,T^{r+1} A]=0 by the same test over the quiver,
now in reverse order. A change of projective
resolution preserves row exactness by homotopy.
Thus one may work throughout with quiver diagrams
having just d²=0 at each vertex of Q, all arrows
commuting with d except the chosen a which satisfies
U(a)d=q d U(a).

### How to shift with exact rows

For clarity we give the details of the slight
extension of [the ordinary splicing lemma](2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md#why-this-is-enough)
needed here. Allow negative r, with Ext in negative
degrees zero. Fix the target V. If U has regular
bound t and the rows Extⁱ(U,P_•^V) are exact for all i,
then the connecting map in (11) is invertible whenever
r+s>t. In fact lift a given class at ΩˢV back one
step by the bound. At ΩʲV, 0<j<s, the obstruction
to a further lift is its image in

    Ext^{r+j}(U,P_{j−1}^V).

This image is a cycle. Subtract the image of a class
at P_j^V supplied by exactness, which leaves the
next connecting image unchanged. The obstruction is
now zero. Continue to j=0. This argument also works
at r+j=0 since Hom to ΩʲV injects into Hom to
P_{j−1}^V. For injectivity trace the successive
images of a class at V. If the next connecting image
is zero, lift the current one to the projective in
that step. Its lift is a cycle by exactness of the
preceding connecting sequence, or trivially at the
initial position. It is a boundary by row exactness
and therefore maps to zero in the current syzygy.
Descending proves injectivity.

There are two closure rules.

* Exactness of the rows for U passes through short
  exact sequences of **targets**, by horseshoe and
  its termwise splittings.
* In a short exact sequence U₁→U₀→U with outer
  zeros, if (11) holds for the first two **sources**
  whenever r+s>t, it holds for U whenever r+s>t+1.
  Compare the five terms of the long exact sequences
  in r−1,r across the two targets. The maps are
  natural in the source and commute with connecting
  maps up to a sign, by splicing. All four outside
  comparisons are invertible, giving the middle one.

### Applying the rules

In the join let S run over the three inductions
of its assigned vertex modules M,M⊠M,M. Each S has

    [S,A] and [S,L] zero above 2b,
    all rows Extⁱ(S,P_•^L) exact.                                       (15)

The bounds use just the vertex tests of §4. To see
exactness resolve the two terms to the left of L in
(3) first. By adjunction any nonzero row to check
is a row for M, or its tensor with another row, using
a resolution in an unchanged coordinate and either
a resolution or the fixed M in the other. Thus one
tensor factor is always (14). The Künneth formula
on the Ext groups is natural for the differentials,
and an exact row stays exact after tensoring over k
and totalizing. The first closure rule gives (15).

Now take as sources over Γ the inductions of

    M at 0,6,           S⊠M at 1,2,4,5,           S⊠P at 3.

Their regular bounds are at most 3b by (15) and
the last column tests of §4. For either target X,Y
the rows into its resolution from any of these
sources are exact. Indeed by the first closure rule
and (3) it suffices to check targets induced from
M,N,B₀ at the indicated vertices. Use adjunction.
At the two ends one has (14). At the D vertices
the target resolution is a resolution of N, or
L times the resolution of M, so the M row suffices.
At the H vertex one has a resolution of B₀, or
F_i on a resolution of N, and the S row in (15)
suffices. All use the same tensor argument.

This proves (11) for these sources when r+s>3b.
Apply the second closure rule first with (3) for L,
tensored by M or P and then induced as appropriate.
This yields (11) for the inductions of M,N,B₀ when
r+s>3b+1. Apply the rule again with (3) for X or Y.
This gives (11) for the required sources whenever
r+s>3b+2, as claimed. The rest of the proof is §§5–6.

## 8. Which inputs and choices can be varied?

Here is a form of the construction that explains the
choice of all three diagrams. It can be used if the
input to the first diagram differs from the input
to the second.

Use M,R,e as in §7. Replace the join L over A by
**any** module over another algebra A such that

    [L,L] has a one-dimensional top class in degree d≥2
    and no class in degree d−1.

Use (2) with n,n+d. Suppose the regular bounds on
M and L are h and h′, respectively. Set

    n = max(h′,d)+max(h,1)+1.

In the vanishing proof it is enough to have
[M,P_j^M]=[L,P_j^L]=0 for j<n. The same proof
works if both modules have all their own rows exact.
For that case use the inductions of M,N,B₀ directly
in the last argument of §7, with L in place of S.
The regular bound on these inductions is n−1, and
one use of the second closure rule suffices.

Use m≥1 branches in W and choose two subsets of the
branches. Each G_i uses U on its chosen branches and
M⊗eU elsewhere, with space eU at the common sink.
The same rule as in (6) gives the two indicator
columns in kᵐ, since first extensions on individual
branches are independent. If their rank is u, the
only possibly nonzero positive self-Ext groups of K
have dimensions

    degree 1       2−u,                 degree 2       m−u.               (16)

To see this, (4) gives [P,P] in degrees 0,1 with
dimensions 1,m. Thus the top two terms of
[L,L]⊗[P,P] have dimensions 1,m in degrees d,d+1,
using the gap at d−1. All lower terms are below d,
so after shifting they do not enter (13).
For arbitrary u one can apply Hom(−,K) to (2).
Inclusion of Y′ identifies [Y′,Y′] with [Y′,K],
and the corresponding quotient onto X′ gives
[K,X′]=[X′,X′]. More explicitly the long exact
sequence for maps from X′ to (2), followed by
that for maps from (2) to K, gives in degree i>0
a short exact sequence with the cokernel of (13)
at i−1 on the left and its kernel at i on the right.
Indeed the connecting map out of [Y′,Y′] sends
b to b w followed by the inclusion Y′→K,
so has image the second column modulo the first.
This proves (16). Nonprojectivity follows as in §6.
In particular the two arrows must act by a basis of
the first extensions at the branches. The two-element
set with the two singletons is the symmetric choice.

The two modules in the join may themselves be
different, each with a scalar identity and just one
first extension, both satisfying the respective
resolution conditions. The tensor comparison in §3
still misses exactly one product. In the row proof
use the inductions at the three vertices just as in
(15), with b enlarged to a common bound. More generally,
for sole positive extensions of degrees a₁,a₂≥1 the
same computation gives a single class in degree
a₁+a₂+1. The corresponding regular bound for the join
is at most 1+2 max(h₁,h₂,a₁,a₂) by (4).
This produces the required gap by operations on
ordinary modules.

The first and second diagrams express the two familiar
operations of joining circles and identifying their
marked points. The zigzag ensures that the operations
are tested in different arrows. Each individual arrow
keeps a factor of the input resolution, even though
the two operations taken together would lose it.
Compare [the failure when the boundary is omitted](../../representation-at-infinity/notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md#4-the-calculation-with-no-boundary-factor).

## 9. The growth of resolutions

Use the cycle of §1, with any period. Let b_U be
the series whose coefficient of zʲ counts projective
summands with multiplicity in position j of a minimal
resolution of U. Write B=b_M, T=b_L, V=b_P. Then

    T = 2B+zB²,                        V = 2B+z,
    b_X = B+(1+z)TB+zTV,               b_Y = B+(1+z)TB,
    [zʲ] b_K = [z^{j+8}] b_X + [z^{j+5}] b_Y.                          (17)

For L the two inductions at the sources cover the
whole diagram, with kernel M⊠M at the sink. For P
the corresponding kernel is k. For X use the sources
0 and 2. The kernel is N at 1 and B₀ at 3. For Y use
4 and 6, with kernel N at 5 only. As in §6 resolving
these presentations by cones is minimal since every
map from a kernel term to a source term connects
distinct vertices. Induction of a minimal resolution
is minimal, by the description of the diagonal
blocks. Tensor products preserve minimality and
multiply the counts since our algebras are split
basic. The horseshoe for (2) is minimal as in §6.

If Q has v sources, B=v(1+z)/(1−z). Indeed A₁ has
top of dimension v. Its quiver presentation has
as many generators as relations, and cancellation
preserves this equality. Thus the minimal presentation
has v of each. Using it in §1 gives a minimal resolution
since the additional maps land in the square-zero
ideal. This proves the formula for B. By (17) the
Betti numbers of K are quadratic with leading term

    24v³j².

Indeed the order-three pole of b_X+b_Y has coefficient
48v³ in powers of 1/(1−z), and the shifts in (17)
are beyond the polynomial parts.

**Every** Γ-module has at most quadratic growth here.
To see this, the simples of R are the vertex simples
on single layers with zero differential. All have
bounded Betti numbers by the resolution in §1.
The tensor products of at most three of them have
Betti numbers O((j+1)²). This bounds all modules
over such tensor powers by composition series and
horseshoe, since the powers are split basic with
these simples. The [triangular resolution bound](../../representation-at-infinity/notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md#1-the-growth-of-all-resolutions-in-a-triangular-diagram)
applies at the A,W stages, also after tensoring with
the remaining factors, and then to Γ. Indeed all
arrow functors are exact, so their bimodules are
projective on the right. The same is true after
tensoring with the identity on any other factor.
The diagonal blocks reduce successively to the
tensor powers just considered. Thus the construction
gives an ARC counterexample attaining the largest
possible order of growth in its algebra.
