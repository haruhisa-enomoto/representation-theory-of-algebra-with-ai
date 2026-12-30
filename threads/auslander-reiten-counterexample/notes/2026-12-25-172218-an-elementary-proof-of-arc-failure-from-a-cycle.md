# An elementary proof of ARC failure from a cycle

Date: 2026-12-25T17:22:18+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a self-contained version of the [double mapping
cylinder construction](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md) for ordinary modules.
It assumes projective resolutions of quiver representations,
the long exact sequence of Ext and Yoneda products, as in
a first course based on Auslander, Reiten and Smalø.
The topological language is optional.

Use finite-dimensional algebras and finite left modules
over a field k. The Auslander–Reiten conjecture says that

    Extⁱ_Γ(K,K) = Extⁱ_Γ(K,Γ) = 0     for all i>0

forces K to be projective. We construct Γ and a
nonprojective K passing both tests. Take q=2 in
characteristic zero. Any unit q of infinite multiplicative
order works, including in positive characteristic.

We give two choices for the first step. With a periodic
complex of length eight the proof uses just **vanishing**
at the first few projectives. With a single differential
the same proof works with **exactness** instead. The
argument for vanishing through §6 is independent of §7.
Section 8 counts the projectives in the resulting resolution.

## 1. One question on a hereditary algebra

Take two parallel arrows, or more generally a connected
finite acyclic quiver Q with just one undirected cycle.
Choose a vertex p and a cycle edge a. Write C=kQ, and
let X_u have k at every vertex with the arrow a acting
by u, all others by 1. Write [U,V] for the list of Ext
groups, including Hom in degree zero.

To find Hom(X_u,X_v) take one scalar at every vertex
and write one equation for every arrow. After removing
a the edges form a tree. All scalars must agree on
the tree, leaving the equation (u−v)c=0. In the usual
projective presentation for a quiver, the matrix with
these rows has kernel Hom and cokernel Ext¹. It is
square. Higher groups vanish by heredity. So

    [X_u,X_v]=0  for u≠v,         [X_u,X_u]=k in degrees 0,1 only.

Multiplying the action on a by q gives an exact symmetry
σ of C-mod. Set A=X₁. We will use [σʲ A,A]=0 for j>0.

### Put the modules in one resolution

Take any period l≥1. For §§1–6 take l≥8. The algebra R has modules
given by a cyclic list of l representations of Q, with maps

    U₀ → U₁ → ⋯ → U_{l−1},               σU_{l−1} → U₀,

such that every two successive maps compose to zero.
At the junction apply σ to the map entering U_{l−1}
before composing. This means an ordinary complex
continued with the twist. At l=1 it is a square-zero
differential commuting with all arrows except a, where
U(a)d=q dU(a). Morphisms respect the maps. These
relations give a finite-dimensional algebra, since
the extra maps can be moved past quiver arrows and
two consecutive extra maps are zero.

Our module M is A in layer zero and zero elsewhere.
In particular there is a line eM at vertex p in layer
zero, where e denotes the corresponding idempotent.
We claim

    [M,M]=k in degrees 0,1 only,             Ext^{>1}(M,R)=0.            (1)

For l≥8 we have in addition, for a minimal projective
resolution P_• of M with cover P₀,

    [M,P_j]=0                       for j=0,1,…,6.                      (2)

To see all of this at once, write C' for the product
of l copies of C. Write T for rotation of the layers
with σ applied as one passes from the last to the first.
Thus an R-module is a C'-module U and a map TU→U
whose composite with its T-translate is zero. Let
J V be the free such module on V. It has underlying
V⊕TV, with the extra map identifying the first term,
after applying T, with the second, and killing the
second. A map from J V is specified by a C'-map from V.
Thus J is exact and takes projectives to projectives.

Take a projective resolution Q₁→Q₀ of A in layer zero.
An R-projective resolution of M has in position j

    ⊕_{r+i=j} J Tʳ Q_i,                       i=0,1.                   (3)

Use the presentation differential with sign (−1)ʳ, and
from r to r−1 identify the first summand with the second
summand of the preceding free module, killing the rest.
The two kinds of maps anticommute. The latter maps
pair off identical terms, leaving Q₁→Q₀ in the first
summands at r=0. This proves exactness.

Mapping to M kills the maps changing r. The contribution
in position j from r is Ext^{j−r} over C' from Tʳ A
to A. Only multiples r of l can contribute, and r>0
then compares σ^{r/l} A with A. This proves the first
part of (1). Mapping to J V gives

    Extⁱ_R(M,J V)=Extⁱ_{C'}(A,TV).                                      (4)

Indeed the maps to the second summand at r=0 form the
indicated subcomplex. In the quotient the maps into
the first summand at r are identified with those into
the second at r+1 by the symmetry T. These pairs cancel.
This proves the other part of (1).

In (3) the projectives in positions 0 to 6 are free
on layers 0 to 6. For l≥8 the next layer is never
zero. Thus (4) gives (2), also on passing to a minimal
resolution. This explains the freedom to take any
sufficiently long period.

## 2. The diagram and the module

We specify algebras by describing their representations.
In products take one diagram in each coordinate and
require all operations in different coordinates to
commute. This gives the tensor product of the algebras.
Use U⊠V for the representation obtained by putting the
tensor products of the respective spaces at pairs
of vertices. For such objects Ext is the tensor
product of the two lists, adding degrees. Indeed
tensor their projective resolutions over k and use
Hom on each pair of projectives. Over a field the
homology of a tensor product is the tensor product
of the homologies, by splitting each complex into
its homology and pairs joined by the identity.

* **A cone B.** To an R-module V add a vector space
  V_t at a sink and an R-map V→M⊗V_t. This means a
  compatible family of maps from the layer-zero spaces
  to V_t, killing the incoming differentials. Take
  L with V=M, V_t=k and the identity map.
* **The boundary H₀.** In the square B×B omit the
  corner (t,t). Use r for restriction to H₀. Put
  D₀=L⊠L and E₀=rD₀. Topologically this models the
  boundary of a product of two cones on a circle.
* **The two branches W.** Use two R-modules V₁,V₂
  and two linear maps eV₁→V_o←eV₂ into one vector
  space at o. Put P=(M,M,k) with identity maps.
  The functor G₁ sends U to (U,M⊗eU,eU) with
  identity maps into eU. Use G₂ with the two branches
  interchanged. Thus G₁ M=G₂ M=P.

All these are ordinary finite-dimensional algebras.
For instance B has diagonal R,k and off-diagonal
block the vector-space dual of M, since specifying
a map M*⊗_R V→V_t is equivalent to the indicated
R-map. Taking the boundary means restricting to the
sum of all other vertex idempotents.

Our end algebra D is B⊗B⊗R. Our middle algebra H
is H₀⊗W. Use the exact functors F_i from D to H
given by restricting the first two coordinates by r
and using G_i in the last coordinate, retaining
the other actions. Put

    N=D₀⊠M,              F₁ N = F₂ N = E₀⊠P = U₀.

A representation of the final algebra Γ consists of
D-modules V,V' at the two ends and an H-module Z
in the middle, with H-maps

    F₁ V → Z ← F₂ V'.

Equivalently it has three diagonal blocks D,D,H and
two other blocks F₁D,F₂D in the last row. Their right
actions are obtained by applying each functor to right
multiplications, since exact functors here are given by
tensoring with their values on a free generator, by
using free presentations.

Make two complementary diagrams

    X=(N,0,0),             Y=(0,N,U₀),

listing the ends first, with the identity from F₂N
in Y. For l=1 these have just constant lines on the
indicated supports, with all extra differentials zero.
Write Ω for the kernel of a projective cover over Γ.
Choose a nonsplit sequence

    0 → Ω⁶ Y → K → Ω⁹ X → 0.                                            (5)

**This is the counterexample.** The space of extension
classes is a line and all nonsplit choices give the
same module up to isomorphism. Equivalently first take
a nonsplit extension of Ω³ X by Y and then take its
sixth syzygy. We prove both assertions.

## 3. Why these diagrams occur

### The boundary contributes a single class in degree three

L is the injective at t. Indeed Hom to L is dual to
evaluation at t by the rule for the map into M⊗V_t.
Let S be the simple at t, which is projective, and
M⁰ the extension of M by zero there. Then

    0 → S → L → M⁰ → 0.

Restriction to R takes projectives to projectives,
with exact right adjoint extension by zero. Hence
[L,M⁰]=[M,M] whereas [L,L]=k in degree zero. In
the long exact sequence the identity maps to the
identity, leaving

    [L,S]=k in degree two only.

Thus [D₀,D₀] is k in degree zero and [D₀,S⊠S] is k
in degree four. Restricting away from the double
sink again takes projectives to projectives with
exact right adjoint extension by zero. The sequence

    0 → S⊠S → D₀ → E₀ extended by zero → 0

gives

    [E₀,E₀]=k·1 ⊕ k·c,                |c|=3.                            (6)

This accounts for the difference 9−6 in (5).

For regular Ext the bound for L is two. Indeed a
B-projective has a submodule supported at t, a sum
of copies of S, with quotient a projective over R
extended by zero. Use (1). For D₀ and E₀ the bound
is four, using the tensor product and the same
sequence at the double sink. For E₀ test against
restrictions of projectives, since these contain
all boundary projectives.

### The two branches separate the two actions

Denote a nonzero class of [M,M] in degree one by x.
For P on W we have

    [P,P]=k in degree zero and k² in degree one only.

To see this, induce M from each branch, which means
putting M there, k at o and the identity arrow.
The sum maps onto P with kernel k at o. The branch
inductions are exact and take projectives to projectives
by adjunction to restriction. Thus for maps into any
W-module V one uses the long exact sequence comparing

    [M,V₁] ⊕ [M,V₂] → V_o.

The arrow at zero subtracts the two induced maps
at the centre. For V=P it is onto. This proves the
formula, including that projection to the branches
reads the two coordinates in degree one. Consequently

    G₁(x)=(x,0),                    G₂(x)=(0,x).                         (7)

On the other branch one took e of the extension,
where it splits as vector spaces.

Against W-projectives or against G_i of R-projectives
the bound for P is one. Indeed restriction of a
projective to either branch is projective. For G_i
the extra branch uses copies of M, so (1) handles
every case.

### Two tables

Write J₁,J₂ for induction from the ends, J₀ from the
middle. Thus J₁ V=(V,0,F₁ V) with identity arrow,
J₂ V=(0,V,F₂ V) and J₀ Z=(0,0,Z). These three
functors are exact and take projectives to projectives,
again by adjunction to evaluation. We have

    0 → J₀ U₀ → J₁ N → X → 0,           Y=J₂ N.                         (8)

The self-Ext lists of X and Y both equal [N,N]=[M,M],
by mapping (8) into X and by induction for Y. All
maps from Y to X including higher Ext vanish. Mapping
(8) to Y gives [X,Y] with degrees raised by one
from [U₀,U₀], since [J₁ N,Y]=0. Thus (6) and the
two branches give the first table of dimensions.

    degree                 0   1   2   3   4   5   higher
    [X,X] or [Y,Y]         1   1   0   0   0   0      0
    [X,Y]                  0   1   2   0   1   2      0

In degree four use the generator corresponding to
c⊠1. Its products by the two degree-one classes
give a basis in degree five by (7). Indeed (8) is
natural in the module on the left end, so splicing
the connecting sequence transports its action by F₁.
The action from the right end acts on its middle
entry by F₂. In both cases on the first two coordinates
the identity stays the identity. Signs from the order
of connecting maps do not affect independence.

The second table bounds Ext into Γ.

    source                 J₁ N    J₂ N    J₀ U₀     X     Y
    upper bound              6       6        6       7     6

In fact for the ends one tests N into D. In the
middle one tests U₀ into H,F₁D,F₂D, since these are
the middle entries of the three kinds of projectives.
Use the just proved bounds of four in the first two
coordinates and at most two in the last. Then use (8).

## 4. What happens to the first seven projectives

For a module V write P^V_j for the j-th projective
in its minimal resolution. Here l≥8. We will show

    [A',P^V_j]=0        for 0≤j≤6,                                      (9)

whenever A' is J₁ N, J₂ N or J₀ U₀ and V is X or Y.

First take minimal resolutions of L and M. Restricting
the one for L to R gives a minimal resolution of M.
Indeed each old indecomposable projective stays the
corresponding indecomposable and S disappears. Maps
in the radical stay in the radical on surviving terms,
since the old projective corners are unchanged.

In particular, for C_j=P^L_j with j≤6 the exact sequence

    0 → S⊗(C_j)_t → C_j → (P^M_j)⁰ → 0

shows that [L,C_j] comes entirely from its submodule
at the sink, by (2). The tensor product of the
resolutions of L is minimal, since every differential
is radical. Upon applying r, it remains minimal for
the same sink reason. In each position j≤6, mapping
from D₀ into that projective before applying r gives
exactly the maps into its submodule at the double
sink, including all Ext. This follows by tensoring
the two isomorphisms just proved. The quotient thus
receives zero, and adjunction gives

    [E₀,P^{E₀}_j]=0                       for j≤6.                        (10)

Now take tensor resolutions for N and U₀. In low
positions maps from N to its resolution vanish by
the M factor, using (2). Maps from U₀ to its resolution
vanish by the E₀ factor, using (10). The latter works
also for maps to F_i applied to the resolution of N.
Its first factor is exactly the restricted resolution
of D₀, the one for E₀. There is no need for G_i to
preserve projectives.

Induce these resolutions. For Y this suffices. For
X use (8), lifting the map of its first two terms to
their projective resolutions. The ordinary mapping
cone resolves X, with terms

    J₁ P^N_j ⊕ J₀ P^{U₀}_{j−1},                                         (11)

omitting the second term at zero. Indeed it has the
first resolution as a subcomplex, with quotient the
resolution of the kernel shifted one step, so the
homology sequence gives X at zero and nothing else.
By adjunction the preceding vanishings give (9).
The cone is minimal, since induction of the minimal
resolutions preserves radical maps and the extra
component of its differential runs between projectives
generated at different blocks. The same argument
shows that the induced resolution of Y is minimal.

## 5. Splicing with the syzygy sequences

Splicing s steps of the resolution of V at the target
gives an isomorphism

    Extʳ(A',V) → Ext^{r+s}(A',Ωˢ V)               if r≥0 and r+s>6,     (12)

for the pairs in (9). In fact (9) makes each of the
first seven connecting maps invertible. At step j≥7
the degrees r+j and r+j+1 are already above the second
table for A', so the same conclusion holds. This is
the only use of (9).

Apply (12) to (8) as follows. Put X'=Ω⁹X, Y'=Ω⁶Y.
For i>0 the three isomorphisms we need are

    Extⁱ(X,X)   ≃ Extⁱ(X',X'),
    Extⁱ(Y,Y)   ≃ Extⁱ(Y',Y'),
    Ext^{i+3}(X,Y) ≃ Extⁱ(X',Y').                                       (13)

Here is the verification. Shift the target by 9,6,6
respectively, then use the ordinary dimension shift
at the source. For X to X use (8) in the source.
The J₀ U₀ term has zero maps into X. At the new
target Ω⁹X the two degrees needed for that term
are i+8,i+9, still zero by (12). So use (12) with
source J₁ N. For Y to Y apply (12) directly. From X
to Y again use (8), this time with zero J₁ N term.
After splicing, its two degrees i+8,i+9 are zero
by (12). Use the connecting isomorphism from the
J₀ U₀ term one degree lower.

These isomorphisms respect the two products in the
first table, up to signs. Indeed write δ_V for the
sequence defining the chosen syzygy of V. For a class
α in (13) its image α' is characterized by

    α' δ_source = δ_target α,

writing the first operation on the right. This gives
compatibility by associativity. Moreover [Y',X']=0,
including Hom. The syzygies of Y are induced from
the second end by its exact induction, and the
syzygies of X are zero at that end by (11).

## 6. Why the last extension has no positive self-extensions

By (13) the extension space in (5) is a line. If z
is a nonzero class, the maps using its two products

    Extⁱ(X',X') ⊕ Extⁱ(Y',Y') → Ext^{i+1}(X',Y')

are isomorphisms for i>0. At i=1 the two columns
are a basis by (7),(13). For i>1 both sides vanish.
At i=0 the identity already hits z.

For detail, applying Hom(−,X') to (5) identifies
[K,X'] with [X',X'] since [Y',X']=0. Applying
Hom(−,Y') shows for i≥0 that Ext^{i+1}(K,Y')
is Ext^{i+1}(X',Y') modulo products with Extⁱ(Y',Y').
Here one uses the injectivity of the second product
in degree i+1. Thus the connecting map

    Extⁱ(K,X') → Ext^{i+1}(K,Y')

is the first product modulo the second. It is onto
at zero and invertible in positive degrees. Applying
Hom(K,−) to (5) proves Ext^{>0}(K,K)=0.

The second table and dimension shifting give
Ext^{>0}(K,Γ)=0 from (5). If K were projective its
second end would be D-projective. That end is Ω⁶N,
by the induced resolution of Y. Since induction
preserves projectives this would make Y' projective,
contrary to Ext¹(Y',Y')=k by (13).

Finally the nonsplit extension of Ω³X by Y has
class given by the degree-four generator of the
first table. Take its horseshoe resolution. Each
term is the sum of the corresponding projectives
for Y and Ω³X. All cross terms are radical since the
projectives of Y are generated at the second end and
those for X at the first end and the middle. Thus
this resolution is minimal. Its sixth syzygy fits
into (5) with the transported class. Indeed lifting
the extension through each pair of projective covers
gives the equality with the two δ's above up to
sign, by the commutative diagram of the horseshoe.
This proves the other description of K.

## 7. Using one differential

Now take l=1. We explain the only modification to
the proof. In place of (2) we have an exact row in
each degree i≥0,

    ⋯ → Extⁱ(M,P^M_1) → Extⁱ(M,P^M_0) → 0.                               (14)

To see this, apply (4) to (3). The maps decreasing r
kill the second summand used in (4), so they act by
zero. The remaining maps in the row are the pairs

    Extⁱ_C(A,σ^{r+1} Q₁) → Extⁱ_C(A,σ^{r+1} Q₀).

Both are isomorphisms for i=0,1 by [A,σ^{r+1} A]=0,
the reversed order of the test in §1. For i>1 both
terms vanish. This proves (14). It is independent
of the projective resolution by comparison homotopies.
For arbitrary l replace σ^{r+1} by T^{r+1} and C by C'
in the same calculation. Either the layers are disjoint
or a positive power of σ occurs, so (14) still holds.

### Exactness for the boundary

In §4 use again the sequence at the sink for C_j,
now for all j. Applying [L,−] gives short exact sequences

    0 → [L,S]⊗(C_j)_t → [L,C_j] → [M,P^M_j] → 0.

Indeed the module sequence is pulled back from
S→L→M⁰ tensored with (C_j)_t along the defining
map of C_j. The connecting map first uses maps
P^M_j→M. Any such map lifts to P^M_0. By (14)
every class into P^M_0 comes from P^M_1, hence
has zero image on composing to M. This proves
the short exact sequences.

As in §4, tensor this calculation twice, using the
inclusion on the left to take out the double sink.
The row for E₀ into its resolution is therefore
exact. Indeed it is the quotient of the tensor
square of the middle rows by the tensor square of
the left rows. Replacing one factor at a time gives
two successive quotients, each with one factor (14).
The tensor product over k with an exact row is exact.
One may use the direct sums for the splittings of
each fixed Ext degree here and in the rest of §4.

Thus (9) becomes **exactness of all the rows**
Extⁱ(A',P^V_•). In the tensor calculations either
(14) or the boundary row suffices. For (11) use its
subcomplex and quotient. The sequence of resolutions
is termwise split, so taking any Ext row gives a
short exact sequence of complexes.

### Why this is enough

We prove (12) again. Write B_j=ΩʲV. Splicing uses
the short sequences B_{j+1}→P^V_j→B_j. To prove
surjectivity start with a class at B_s. Lift it
back one step by r+s>6. At B_j for 0<j<s the
obstruction to lifting further is the image in

    Ext^{r+j}(A',P^V_{j−1}).

That image is a cycle since the next differential
kills B_j. By row exactness it comes from P^V_j.
Subtract the image of such a preimage in the group
at B_j. This kills the obstruction without changing
the next class. Continue down to B₀.

For injectivity follow the images of a class at B₀.
If the image at B_{j+1} is zero, the one at B_j
lifts to Ext^{r+j}(A',P^V_j). This lift is a cycle
since the class came by a connecting map, or because
the row ends here when j=0. It is a boundary, hence
its image at B_j is zero. Descend from j=s−1 to
j=0. This proves (12), including the r=0 case, and
finishes the single-differential proof by §§5–6.

### Scope of the argument

The proof from §2 works over **any field** for any
module M satisfying (1), dim eM=1 and (2) or (14).
Only positions 0,…,6 of (14) are needed since the
obstruction and lift groups above vanish in degrees
greater than six. For a regular bound h instead of
one, set n=3 max(h,2). Use positions 0,…,n, replace
6 by n and 9 by n+3. Indeed in §3 the bounds for
the boundary and branches become 2 max(h,2) and
max(h,2) respectively. The proof thereafter uses
only the resulting bounds n,n+1. Exactness in low
positions suffices for the tensor and quotient
arguments because all resolution indices are
nonnegative. For the boundary one uses the indicated
two successive quotients, each exact in this range.
This includes [the module in the lowest degree over
every field](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules),
which satisfies the vanishing version.

For the proof history compare [the shifting lemma](2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md#2-the-elementary-shifting-lemma)
and [the calculation after deleting a corner](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#rows-after-deletion).
The more general [branch criterion](2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md#2-algebraic-form-and-the-exact-test-for-the-maps)
allows a single positive extension in higher degree
and uses a weaker combined test on the resolutions.
These references have status proved/agent.

## 8. How the Betti numbers change

The elementary proof identifies all the terms of
the minimal resolution of K. In the split basic case
write b_V(z) for the series whose coefficient at
z^j counts indecomposable projectives with multiplicity
in position j. This coefficient is also the sum over
simples S of dim Extʲ(V,S), by minimality. All the
algebras in the cycle example are split basic since
the diagonal vertex simples are scalar and the
remaining ideals modulo these vertices are nilpotent.

Write B(z)=b_M(z) in the following formulas. They
apply as well to the other split basic inputs of
§7 with a primitive e. From which indecomposables
survive restriction and the sink tests in §3 we get

    b_L = B+z²,                 b_{E₀}=(B+z²)²−z⁴,
    b_P = 2B+z.

Indeed products of minimal resolutions are minimal.
Restricting from D₀ to E₀ removes just the projective
at (t,t), whose multiplicities are [D₀,S⊠S].
The kernel at o in the presentation of P gives
the z term since the two inductions are generated
off o. The two resolutions in §4 thus give

    b_Y = (B+z²)² B,
    b_X = b_Y + z ((B+z²)²−z⁴)(2B+z).

The horseshoe of (5) is minimal by the disjoint
generating blocks again. Therefore

    [z^j] b_K = [z^{j+n+3}] b_X + [z^{j+n}] b_Y.                         (15)

Here [z^j] means the coefficient of z^j. Thus growth
of order (j+1)^s for b_M, with fixed s≥0, gives
growth of order (j+1)^{3s+2} for b_K. Indeed the
triple convolution has this upper bound by counting
terms, and for the lower bound take the first two
indices between j/4 and j/3. All expressions after
the subtraction of z⁴ have nonnegative coefficients.

For the graph of §1 let u be its number of sources.
The top of A has one line at each of these sources.
A minimal projective presentation therefore has u
generators and u relations. To see the latter count,
the usual quiver resolution has one vertex term per
vertex and one edge term per edge. The numbers agree
and passing to the minimal presentation cancels
equal numbers. With this presentation (3) is minimal.
Indeed the extra differential maps land in the
square-zero ideal and the presentation maps are
radical. Thus for every period above

    B(z) = u(1+z)/(1−z).

Formula (15) gives a quadratic polynomial in j with
leading coefficient 16u³. To see polynomiality even
at j=0, the two sums use coefficients of shifts
z^t B^i with t≤5 and 1≤i≤3 at indices at least six.
The coefficient of B^i at each positive index is a
polynomial of degree i−1 by the binomial expansion.
In particular the bounded Betti numbers of the
twisted complex become quadratic in this construction,
even for the Kronecker quiver.
