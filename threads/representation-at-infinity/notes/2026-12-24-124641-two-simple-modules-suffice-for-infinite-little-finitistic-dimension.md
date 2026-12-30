# Two simple modules suffice for infinite little finitistic dimension

Date: 2026-12-24T12:46:41+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

All fields are allowed. The core of the proof is a way to realize
**two** tensor operations in the two homology groups of a tensor
product. On identifying two vertices, the new paths in each
resolution pair off by identity maps. There is no need to
introduce a vertex for each degree of a complex.

## 1. Statement

Let B be a finitely presented unital k-algebra, possibly infinite
dimensional. Let T on left modules be tensor by a B-bimodule
which is finitely generated projective on the right, with matching
k-actions. Take t(V) to be the last j≥0 with T^j V≠0 for V≠0,
allowing infinity.

There is a connected split basic finite-dimensional algebra A
with **two simples and radical eighth power zero**. Alternatively
one can take **three simples and radical fifth power zero**. In
both cases there is an exact functor M from B-modules to left
A-modules, preserving finite dimensions up to a fixed factor,
such that

    pd M(V) = 2             if t(V)=0,
              t(V)+3        if t(V)≥1,                                  (1)

including infinity. There is a choice of X(V)=Ω⁴ M(V) with

    Ω X(V) ≃ X(TV),                c |TV| ≤ |X(V)| ≤ C |TV|,            (2)

where |−| is dimension, c,C>0 are fixed and Ω is minimal
syzygy. The size estimates refer to finite modules. In particular
if t is positive and finite then pd X(V)=t−1. These constructions
also work on arbitrary modules. They impose no restrictions on
other left resolutions.

One can require in both cases that the little and big **right**
finitistic dimensions are zero and that

    Dᵇ(A-mod) = thick(A⊕DA)

for D the k-dual on finite modules.

For the [algebra of cycles](2026-12-24-114751-a-finitely-presented-algebra-of-cycles-with-exact-deletion-of-one-state.md) take T to delete the
last state, with T C₀=0 and T C_{j+1}=C_j. This gives

    L_j = X(C_{j+1}),             pd L_j=j,           |L_j|=Θ(j+1),
    Ω L_{j+1}≃L_j                 (j≥0).

Thus the little left finitistic dimension is infinite. Two is the
**least possible number of simples**. With one simple, pass to a
basic local algebra. A radical map between nonzero free modules
kills a nonzero element in each source summand, using the last
nonzero power of the radical (or 1 in the semisimple case). So a
minimal finite projective resolution has length zero. This
argument even works for arbitrary modules.

This is a different size tradeoff from the
[radical fourth power construction](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md), which also
controls **all** finite-pd resolutions. There is no claim about
the smallest total vector-space dimension of an example. We use
homological degrees. Maps of left projectives for arrows act by
right multiplication and products of paths are in composition
order.

## 2. A three-vertex algebra determined by a presentation

First work with a finitely presented algebra R. Choose a quadratic
presentation by naming intermediate products. Write x₀=1 and
x₁,…,x_m for the letters, and H=k^{m+1} with the corresponding
basis. Use a subspace E⊂H⊗H of arrays f=(f_{ij}). Include the
m slides

    x_i x₀−x₀ x_i                       (1≤i≤m)

and the given relations padded with x₀ to have length two. In
particular ∑ f_{ij} x_i x_j=0 for f∈E. Put q=dim E and s=q−m.
Let c_{ij}∈E* be evaluation at the (i,j)-entry.

Use vertices 0,1,2 and arrows

    a_i:0→1,              b_j:1→2                 (0≤i,j≤m).

In the path algebra impose exactly the linear relations making
the space of paths from 0 to 2 equal to E* by b_j a_i ↦ c_{ij}.
Call this algebra Γ and its left projectives P_i=Γ e_i.
For a left R-module V set

    P₂ ⊗ V ──∑ b_j ⊗ x_j──→ P₁ ⊗ V ──∑ a_i ⊗ x_i──→ P₀ ⊗ V.           (3)

Here and below tensor with a vector space is over k. This is a
minimal projective resolution of its cokernel N(V) for V≠0.

Indeed the composite is zero by the equations. At 1 the map
out of V has an identity component. At 2 the middle term is
V^{m+1}, and its map to E*⊗V sends (v_j) to

    f ↦ ∑ f_{ij} x_i v_j.

Its kernel satisfies v_i=x_i v₀ by the slides, and all these
vectors belong to the kernel. It is exactly the image of the
injective first differential. This proves the assertion. The
three spaces of N(V) identify with V,V^m,V^s, using the
identity component at 1 and using the slides to eliminate m
positions at 2. In particular N is exact. All actions are
polynomial matrices. In its first step the kernel of the map
from the m+1 copies of the space at 0 by the a_i to the space
at 1 is the graph of all x_i. This reads V back.

We can do (3) over R itself, with right R-actions, and then
tensor with any left R-module. The same argument uses split
eliminations on right modules.

## 3. A three-term complex for the two actions

Here is the lifting fact used in the proof. Suppose T₀,T₁ on
R-modules are two tensor operations whose representing bimodules
have **the same underlying finite projective right R-module** W.
There is an ordinary Γ-bimodule I with

    I ⊗_Γ (3)  ≃  N(T₀V) ⊕ N(T₁V)[1]                                  (4)

in the derived category of left Γ-modules. Moreover, as a left
Γ-module I e₂ is killed by (rad Γ)². The quasi-isomorphisms can
be taken as zigzags over Γ and R before evaluation, valid on
every V.

We first make a three-term complex over Γ and R using terms U⊗W
for fixed left Γ-modules U. The degree-zero output uses (3)
itself with the first action on W. The degree-one output will
use the following elementary construction.

### Middle homology

Write Z=(Z₀,Z₁,Z₂) for a left Γ-module, allowing a commuting
right R-action. Write A_i:Z₀→Z₁ and B_j:Z₁→Z₂ for its arrows.
Put L=rad P₀, J₂=D(e₂Γ), Q=J₂/soc J₂. The vertex simple at i is
S_i. There is a complex

    L⊗Z₀ → (P₀⊗Z₀) ⊕ (S₁⊗Z₁) ⊕ (J₂⊗Z₂) → Q⊗Z₂                      (5)

in degrees 2,1,0, exact at both ends and with middle homology Z.
The tensor signs here use the vertex spaces and the action on
the right is on those spaces.

For precision, at 1 the middle term has coordinates
(p,z,g)∈Z₀^{m+1}⊕Z₁⊕Z₂^{m+1}. Put A p=∑ A_i p_i and
B z=(B_j z)_j. The maps are

    p ↦ (p,−A p,0),                  (p,z,g) ↦ g−B(z+A p).

At 0 the first term vanishes. The second arrow sends (v,g₀)
to g₀−(B_j A_i v)_{j,i}, where the array is viewed as a map
E*→Z₂ by evaluating on b_j a_i. This is well-defined since Z
satisfies the relations. At 2 the first map includes the
E*⊗Z₀ part into (E*⊗Z₀)⊕Z₂ and the last term vanishes.
These are module maps by the inclusion and evaluation arrows
of P₀ and J₂. The displayed formulas also prove exactness at
the ends. In the middle homology use v at 0, z+A p at 1 and
the last summand Z₂ at 2. The induced arrows are A_i and B_j
as required, with identities natural in the data. In particular
these descriptions persist after tensoring on the right.

Apply (5) to N(W) using the second action, so the three
coefficients are W,W^m,W^s as right modules. Thus (3) and (5)
together give the required split answer after evaluation if we
can encode their direct sum using the arrows of Γ.

### Free coefficients

The following bookkeeping makes it possible to use **ordinary**
bimodules. Choose a complement W' with W⊕W'=R^r. Add the
following exact triples in degrees 2,1,0, with the indicated
coefficients. We use P₂=S₂.

| Exact triple | Coefficient |
| --- | --- |
| S₂^q → L → S₁^{m+1} | W |
| S₂^{m+1} → P₁ → S₁ | W' |
| S₂ → J₂ → Q | (W')^s |

The arrows are the radical sequences in the first two cases
and the socle sequence in the third. Finally add identity disks
on L⊗W' in degrees 2,1 and on (P₀⊕S₁^m)⊗W' in degrees 1,0.
The three terms, after grouping, are now respectively

    (L⊕S₂^{q+1}) ⊗ R^r,
    (P₁⊕P₀⊕S₁^m⊕J₂^s⊕L) ⊗ R^r,
    (P₀⊕Q^s⊕S₁^{m+1}) ⊗ R^r.                                       (6)

In degree 2 this uses m+1+s=q+1. All the additions are
acyclic after evaluation on any input.

### Linear maps

Apply [simultaneous linearization](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md#1-retaining-both-differentials)
to this complex. We explain the use with Γ-actions. For terms
U_i⊗R use polynomial lifts with coefficients in
Hom_Γ(U_i,U_{i−1}). In the product expand on a basis of
Hom_Γ(U₂,U₀). Each scalar-coordinate entry belongs to the
ideal of the relations. The word matrices of that proof act
by copies of the identity on U₂ and U₀, respectively. Its
equation (2) is solved separately on the same basis of
Hom_Γ(U₂,U₀). Thus every block of the resulting complex is a
Γ-map and the cancellations use Γ-isomorphisms. The top term
is a sum of copies of the old top term. In particular it is
killed by (rad Γ)².

We obtain fixed finite left modules D₂,D₁,D₀ and maps

    D₂⊗R ─∑ d₂ⱼ⊗x_j→ D₁⊗R ─∑ d₁ᵢ⊗x_i→ D₀⊗R

whose product, before imposing relations and setting x₀=1,
has all coefficient arrays in E. Indeed the linearization
gives the scalar span of the given equations in the free
algebra, and two ways of padding a linear term differ by
slides. Put I e_i=D_i with right actions a_i by d₁ᵢ and
b_j by d₂ⱼ. The array condition says precisely that
c_{ij}↦d₁ᵢ d₂ⱼ is a well-defined linear map from E*. This
proves that we have a bimodule. Its tensor product in (4)
is the linearized complex evaluated on V. All the homology
identifications above prove (4), including the splitting
in the derived category. Having both homology groups alone
would not in general prove this splitting.

## 4. Two vertices

Here is the identification of 2 with 0. Call the algebra with
these two vertices Γ'. Keep a_i:0→1, b_j:1→0. Keep the linear
relations on b_j a_i, still writing their span as E*, and
impose further

    c c'=0,                 c b_j=0  (j>0)                 (c,c'∈E*).

Use A₁ for the span of the a_i. With endpoint determining the
row, the projectives have the following path spaces.

| Vertex | P'₀ | P'₁ |
| --- | --- | --- |
| 0 | k e₀ ⊕ E* | span{b_j} ⊕ E* b₀ |
| 1 | A₁ ⊕ A₁ E* | k e₁ ⊕ A₁ span{b_j} ⊕ A₁ E* b₀ |

Products of the indicated spaces in this table are tensor
products of vector spaces. Indeed alternating paths have
disjoint adjacent pairs b_j a_i. First quotient these pairs
independently, leaving at most one a at the left and one b
at the right. Two pairs vanish, and a single pair followed
on the right by a b allows only b₀. These rules leave
exactly the displayed spaces. In particular (rad Γ')⁵=0.

In (3) use P'₀ also in place of P₂. This is again a minimal
resolution. On the b_j summands of P'₁ and the A₁ b_j summands
the same graph calculation works, tensored with A₁ in the
second case. The new summands E* b₀ and A₁ E* b₀ are killed
by the second differential, and the first hits them by
identities from E* and A₁ E* since x₀=1. The second
differential on k e₁ still has an identity component. This
checks every position.

The resulting cokernel N'(V) is Φ N(V) for the following
exact functor on **all** left Γ-modules Z.

    (Φ Z)₀=Z₀⊕Z₂,               (Φ Z)₁=Z₁⊕(A₁⊗Z₂).

The a_i act by the old arrows on Z₀ and by insertion in the
i-th position on Z₂. The b_j act by the old arrows on Z₁
and by zero on the extra part. This satisfies the new
relations by inspection, and the cokernel formula follows
from the table. We have (rad Γ')⁴ ΦZ=0 for every Z and
(rad Γ')³ ΦZ=0 if (rad Γ)² Z=0.

To transfer (4) write D_i also for Φ D_i, transporting the
maps by Φ. Set

    I' e₀ = D₀⊕D₂,                I' e₁ = D₁⊕D₀⊕D₂.

Use the following right actions.

    (t,r,u) a_i = (d₁ᵢ t, δ_{i0} u),
    (p,q') b_j  = (d₂ⱼ q', δ_{j0} p, 0).

Thus a product b_j a_i as a right multiplier is the map
from the D₂ part to the D₀ part given by d₁ᵢ d₂ⱼ. This both
retains all linear relations and kills products of two such
paths. A subsequent b_j kills the result for j>0. Hence I'
is a Γ'-bimodule. After evaluation on the new resolution the
extra blocks give precisely identity disks on D₀ and D₂.
The rest is Φ of the old calculation. This proves (4) with
primes throughout. The graph of the actions on V can still
be read back from N'(V) by first projecting the space at 0
onto its quotient by the radical and taking the maps to
rad/rad² at 1. Indeed Z=N(V) is generated at 0, and the
extra A₁⊗Z₂ occurs in the third radical power.

## 5. The size of the radical and the opposite side

Form A=Γ⋉I or Γ'⋉I', with square-zero ideal. Both are
connected and split basic. The radical is the old radical
plus the ideal. For three vertices every product in the
ideal with two radical factors on the right uses I e₂ at
its start, which is killed by two radical factors on the
left. Three factors on either side already vanish. Thus
(rad A)⁵=0.

With two vertices the only possible nonzero product of
length eight has three old radical factors on the left and
four on the right of I'. Indeed four on the left or five
on the right already kill it. Each length-four path is
of the form a_i c b₀. Its right action factors through
the D₂ part after multiplication by a_i, since c only
uses that part. This D₂ is killed by three radical factors
on the left by §4. Hence (rad A)⁸=0.

For the extra assertions, before making the bimodule take
two copies of an identity disk in degrees 1,0 on **each**
vertex simple, and likewise in degrees 2,1. These are
added to the already linear complex, with differential x₀.
They do not change (4) or any of the radical bounds. In the
two-vertex case use the formulas of §4 on the disks on S₀
and S₁, which Φ sends to the two vertex simples.

Now every left simple occurs in the left socle of A.
On right modules this gives both finitistic dimensions zero.
Indeed a radical map from any nonzero projective to a
projective kills a nonzero socle element in each source
summand e_i A, using its matrix with entries in rad A and
an element in e_i A killed on the left by rad A. This also
applies to arbitrary sums over an Artinian ring.

In addition the disks in degrees 1,0 give at least two
copies of every left simple as direct summands of rad(A e₁).
Use the degree-one copy in D₁ in the formulas of §§3–4.
It is killed on the left by the radical and disjoint from
(rad A)² e₁, since no right radical product has a component
there in those disks. Such simple submodules split off by
choosing a complement on the top. The right socle of A has
a nonzero component at 1, using the degree-one part in a
disk in degrees 2,1. Thus the projective cover of the left
module DA contains A e₁. The socle of DA contains each
simple exactly once. At least one copy of each of the
displayed simple summands of the radical of the cover
therefore lies in the kernel, after a change of basis
among the copies. Since the kernel is in the radical,
these are summands also of Ω DA. This gives the thick
generation statement of §1.

## 6. One step of minimal syzygy

Take R=B×B. Use two distinct actions on the same right
module, writing objects in the order first, second.

    T₀(V,U)=(TV,0),                     T₁(V,U)=(0,TV).

The representing right module in both cases is that of T
supported on the first factor. Let N₀(V),N₁(V) use respectively
(V,0),(0,V) in (3), with the appropriate version for the
chosen number of vertices. Omit primes from now on. Inflate
along A→Γ and put M(V)=N₀(V) so inflated.

Here is the minimal resolution written out by columns.
Denote by P(i,V) the three terms (3) for N_i(V). At
column j=0 take Q⁰=P(0,V). At column j≥1 take

    Qʲ=P(0,T^j V)[j] ⊕ P(1,T^j V)[j+1].

By (4) there is a quasi-isomorphism of Γ-complexes

    Q^{j+1} → (I ⊗_Γ Qʲ)[1].

Indeed the second summand in Qʲ gives zero homology under
the tensor, and the two remaining outputs give exactly
the indicated direct sum of shifted modules resolved on
the left. We can take the component into the acyclic
summand to be zero. A map in the derived category from a
bounded projective complex is represented by a chain map.

Take the sum of A⊗_Γ Qʲ, finite in each degree, with their
induced differentials. Add a differential from column j+1 to
column j by the displayed map into the ideal part, extended
A-linearly. The shift sign gives anticommutation, and two
such maps compose to zero by I²=0. As Γ-complexes the result
splits into Q⁰ and pairs of Q^{j+1} with I⊗_Γ Qʲ, acyclic by
the quasi-isomorphisms. Projection and augmentation onto
M(V) give an A-linear resolution. Every differential has
radical entries, so it is minimal. Reading the final term
gives (1).

The choices can be made functorially by using the map
for one unshifted step with input the regular B-module and
commuting right B-action. The source terms are projective
over Γ⊗Bᵒᵖ since the bimodule for T is projective on the
right. The target terms are projective on the right over
B. Hence the quasi-isomorphism can be taken over both
algebras and remains one upon evaluation, its cone being
bounded acyclic with right projective terms. Evaluate at
T^j V and shift. In particular taking a fixed syzygy in
this resolution is exact in V, by exactness of the terms
and the kernel sequences.

Starting in degree five the terms and the differentials
between them are those for TV one degree earlier. Indeed
Q⁰ has ended, and the shifted second part of Q¹ ends in
degree four. The first part and all subsequent columns
match the resolution for TV with the same shifts up to
one overall suspension. Signs can equivalently be chosen
by taking the maps in all columns to be the shifts of
the same degree-minus-one differential, with the suspension
sign. Taking cokernels at degree five gives (2).
At degree four there is a projective term with |TV| copies
from the final position of P(1,TV)[2], and all terms there
have size bounded by a constant times ∑_{j=1}^4 |T^j V|.
Since |TU|≤r|U| and the top of the projective term is the
top of the syzygy, both estimates follow.

For comparison with earlier constructions, taking both
outputs to be T in (4) instead gives two branches at
distances one and two. On input V their maximum length
in the minimal resolution is 2t(V)+2, by the same column
argument with all successive shifts. The two distinct
actions above avoid this branching. Neither version requires
any pre-existing finite-dimensional algebra of infinite
finitistic dimension.
