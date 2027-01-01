# An infinite family equal to both first Ext-perpendiculars over every field

Date: 2027-01-01T00:57:46+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The answer to Problem 13.48

**Theorem.** Over each field k there is a finite-dimensional symmetric
k-algebra Γ and an additive summand-closed subcategory C of its finite
right modules with infinitely many indecomposable isomorphism classes
such that

    C = {X : Ext¹(C,X)=0} = {X : Ext¹(X,C)=0}.                    (1)

If k contains at least three elements, take Λ to be the tensor product
of two canonical algebras of type (2,2,2,2) with four distinct
k-rational marks on each projective line. Take Γ=Λ⋉DΛ, of dimension
512, with D denoting k-duality. Over F₂ one can view the F₄ example
as an F₂-algebra of dimension 1024.

This answers [FDA23-050](../QUESTIONS.md#fda23-050-infinite-maximal-ext-orthogonal-family)
affirmatively. Take the opposite algebra for left modules and let
M=⊕ᵢMᵢ over one representative per indecomposable in C. Indeed for
finite modules Mᵢ one has

    Ext¹(⊕ᵢMᵢ, ⊕ⱼMⱼ) = ∏ᵢ ⊕ⱼ Ext¹(Mᵢ,Mⱼ)

by finite generation of the terms in their individual projective
resolutions and exactness of products. With a finite module in one
variable the corresponding single sum or product formula gives the
remaining conditions of Problem 13.48, including both directions.

The question asking additionally for functorial finiteness is
different. Our method selects objects that detect each missing
indecomposable by first extensions. It does not supply approximations.
In characteristic zero these particular algebras have **no**
2-cluster tilting subcategory, by the [separate geometric obstruction](2027-01-01-004731-rigid-presentations-and-points-on-kummer-surfaces.md).

The construction is as follows. We begin with an ordered rigid family
in the stable category. It need not satisfy (1). After setting aside
any finite number of its blocks, the unused blocks, together with
their shifts in the corresponding reduction, detect every nonzero
object there. At each step we shift **all** remaining blocks together
in the reduction so that one of them detects the next object on a
countable list. We reserve that block permanently and continue. The
freedom to use the new suspension after each reduction is essential.

## Reducing by finitely many rigid objects

Write T for the stable module category of a finite-dimensional symmetric
algebra. Write [1]=Ω⁻¹ for its suspension and W=[−3]. We use stable
Hom throughout this and the next two sections. The Serre functor is
Ω, so

    D Hom(X,Y) ≅ Hom(Y,X[−1]),
    D Ext¹(X,Y) ≅ Ext¹(Y,WX),       Ext¹(X,Y)=Hom(X,Y[1]).       (2)

Here Ext¹ agrees with ordinary first extensions. One can get the
second duality directly by dualizing the first-extension calculation
with a projective resolution, using D Hom(P,Y)=Hom(Y,P) for finite
projective P, obtaining stable Hom(Y,Ω²X). Shifting gives the first.
All these formulas are over the given field.

Let P denote the additive closure of a finite rigid object, stable under
W and W⁻¹. Thus Ext¹(P,P)=0 and WP=P. Let Z_P be the modules
orthogonal to P in degree one, equivalently in either direction by
(2). We use the reduction

    U_P = Z_P / [P],

where [P] here denotes the ideal of factorizations through P.
Working before the stable quotient, we include the projectives in P.
Then Z_P is extension closed and Frobenius for its inherited exact
structure, with projective-injectives P. In fact a left P-approximation
X→P_X for X in Z_P exists by evaluation, is monic since injectives
are in P, and has cokernel in Z_P by the approximation property.
Dually use a right approximation. This proves the assertions, including
that U_P is a triangulated stable category with the same first
extensions as in T on Z_P. See also [Iyama–Solberg](https://arxiv.org/abs/1608.04179v2),
arxiv-source.tex lines 1096–1210, for these reductions. Write Σ_P for
the new suspension. The sequence just described gives a triangle
in T

    X → P_X → X' → X[1]                                         (3)

with X' representing Σ_P X. Both of its first two maps are
approximations, by the two vanishings on Z_P. We can use stable
approximations in this formula, adding injectives or projectives to
realize them by short exact sequences.

We record the compatibility needed when changing P.

1. W acts on U_P and commutes with Σ_P on isomorphism classes. Indeed
   W preserves Z_P and P and carries (3) to another approximation
   triangle. Minimal left approximations are unique up to isomorphism,
   and adding a redundant summand adds a summand in P to the cone.
   Indecomposable labels outside P in Z_P are unchanged by passage to
   U_P. This follows from Krull–Schmidt, since the endomorphisms
   factoring through P of such an indecomposable are radical.
2. Suppose we also reserve a finite W-stable rigid family Q in U_P.
   Denote representatives in Z_P by the same letter. Then P+Q,
   meaning their additive closure, is again W-stable and rigid in T.
   The reduction U_{P+Q} can be computed **inside U_P** by restricting
   to the first perpendicular of Q there and factoring out [Q].
   Indeed the Ext¹ groups agree, and the two successive ideals give
   exactly [P+Q]. The suspension in this quotient is computed by taking
   a cone on a left Q-approximation in U_P. To see this, the short
   exact sequence for a left (P+Q)-approximation has all terms in Z_P,
   and its triangle in U_P has a left Q-approximation as the first
   map. The cone is unique up to Q summands, by minimality as above.
3. Consequently, applying a power of Σ_P to all remaining objects in
   U_P, including Q, carries the further reduction to the corresponding
   further reduction by the shifted Q. It preserves Hom, W and the
   induced suspension on objects there. For the last assertion use
   that a suspension power sends triangles to triangles and
   approximations to approximations. All comparisons below require
   only the action on isomorphism classes and nonvanishing of Hom.

## An ordered family giving detection in every finite reduction

Suppose there are nonzero objects R_m indexed by all integers m,
satisfying these conditions in T.

* Each add R_m is W-stable. Together all R_m are rigid, and
  Hom(R_l,R_m)=0 if l>m.
* Every finite nonempty sum of distinct blocks has endomorphism
  algebra of finite global dimension. The whole collection generates
  T as a thick subcategory.
* For each finite collection of blocks one can choose m strictly
  below all their indices so that each block P₀ in the collection admits
  triangles in T

      R² → R¹ → K → R²[1],       K → R⁰ → P₀ → K[1]             (4)

  with all Rⁱ in add R_m.

Let P be the additive closure of any finite set of these blocks,
possibly empty. **For every nonzero X in U_P there is an unused m
and an integer a with**

    Hom_{U_P}(Σ_P^a R_m, X) ≠ 0.                                (5)

For P empty this follows from thick generation. Suppose P nonempty
and (5) fails. For every integer j represent Σ_P^j X by X_j with
no P summand. Thus in U_P we have Hom(R_l,X_j)=0 for every unused
l. Also Hom(X_j,R_l)=0 there: indeed (2) still gives the first-Ext
duality in U_P, and

    Hom(X_j,R_l) = Ext¹(X_j,Σ_P⁻¹ R_l)
                 ≅ D Ext¹(Σ_P⁻¹ R_l,W X_j)
                 ≅ D Hom(R_l,Σ_P² W X_j) = 0

in this quotient, using W-stability and commutation. Moreover
Ext¹(X_j,R_l)=0 already in T by the same duality and agreement of
first extensions. For the particular lower block R_m of (4),
Hom(P,R_m)=0, so Hom(X_j,R_m)=0 even in T. By (2) we obtain in T

    Hom(R_m,X_j[−1]) = Hom(R_m,X_j[−2]) = 0.                   (6)

Use (3) in T in the form X_j→P_j→X_{j+1}→X_j[1].
The chosen representatives are possible: take a minimal left
approximation, whose cone cannot contain a P summand, since the
connecting map on it would vanish and the resulting split summand
in the middle term would be redundant.

Applying Hom(R_m,−) gives an injection on the first map by (6).
Consequently Hom(P₀,X_j)→Hom(P₀,P_j) is injective for **each**
reserved block P₀. Indeed a map killed by X_j→P_j vanishes after
precomposition from R⁰ in (4). It therefore factors via K[1], and
Hom(K[1],X_j)=0 by the first triangle of (4) and (6).

Write P_* for the sum of the reserved blocks and B=End(P_*).
Applying Hom(P_*,−) now gives short exact sequences of right B-modules

    0 → V_j → Hom(P_*,P_j) → V_{j+1} → 0,     V_j=Hom(P_*,X_j).

Surjectivity uses X_j∈Z_P. Every V_j is projective since it is a
syzygy of arbitrarily high order over B of finite global dimension.
These sequences therefore splice to a split exact complex. Its
differentials are radical: P_j→X_{j+1}→P_{j+1} factors through an
object with no P summands, and Hom(P_*,−) identifies add P_* with
the finite projectives. A split exact complex of projectives with
radical differentials is zero. Hence all P_j are zero in T. Thus
X_j≅X₀[j] in T and Hom(P_*,X_j)=0. The vanishings
Hom(R_l,X_j)=0 in U_P then hold in T for all unused l as well.
Thick generation forces X₀=0, proving (5).

## Successively reserving blocks

First suppose the field is countable and such a family is given.
List all indecomposable modules, represented by finite matrices.
Start by reserving just the projectives and keeping all the blocks
available in T.

At each finite stage we have reserved a finite W-stable rigid
subcategory P. In U_P the available family consists of infinitely
many nonzero W-stable blocks, jointly rigid and sharing no
indecomposable between distinct blocks. Our invariant is as follows.

* After further reserving **any** finite set of the available blocks,
  including the empty set, the remaining blocks detect all nonzero
  objects in that further reduction by (5), using its suspension.

This holds initially by the preceding section. We may perform either
of two operations. Applying a common power of Σ_P to every available
block preserves the assertion by compatibility 3, applying it also
to the further set in the assertion. Reserving a single available
block preserves it by compatibility 2, since two successive
reservations are a single finite reservation. Upon lifting the new
block to the ambient category we enlarge P by those representatives,
taking additive and summand closure. Rigidity and W-stability follow
from the same compatibility. The other available blocks retain
nonzero, disjoint indecomposable labels by compatibility 1.

At the next indecomposable X on our list, suppose first that X lies
in Z_P outside P. Choose m,a from (5) in the present reduction and
write B_m for the corresponding available block. Apply Σ_P^{a+1}
to **all** available blocks, then reserve the shifted block m.
Indeed

    Ext¹(Σ_P^{a+1} B_m, X) = Hom(Σ_P^a B_m, X) ≠ 0

in U_P, giving a nonvanishing extension in the ambient category.
There is nonvanishing in the other direction as well by W-stability.
If X is already in P or outside Z_P, simply reserve any available
block. At every step the new reservation adds a new indecomposable.
The union C of the increasing subcategories is rigid and infinite.
Each indecomposable outside C was excluded at or before its step by
a nonzero first extension in both directions with C. This proves (1).

## An elementary model for the ordered family

We give a construction valid in arbitrary characteristic. It uses
the usual canonical tilting collection on a weighted projective
line, realized here with a sheaf of orders so that even the case of
weight divisible by the characteristic is explicit. Assume for now
that k has four rational marks on its projective line.

On L=ℙ¹ over k let D₀=p₁+⋯+p₄ be their sum. Take the sheaf of
algebras and its left module columns

    A = ( O         O ),          L_I(B) = ( O(B)                  ),
        ( O(−D₀)    O )                   ( O(B − ∑_{i∉I}pᵢ)     )

where I is any subset of {1,2,3,4} and B is a divisor. Use an integer
a in place of B to denote a choice of divisor of degree a. A column
is locally projective: at pᵢ it is locally the second column of A
if i∈I and the first otherwise. Elsewhere the two are isomorphic.
The sheaf of A-linear maps is

    Hom_A(L_I(B),L_J(C)) = O(C−B−∑_{i∈I∖J}pᵢ),                (7)

as multiplication by rational functions. This follows by checking
the inclusions on both components, since generically the modules are
simple columns for a matrix algebra. Derived Hom between the columns
is therefore computed by the cohomology of (7), with composition
induced by multiplication.

Set

    T_a = L_∅(a) ⊕ (⊕ᵢ L_{ {i} }(a)) ⊕ L_∅(a+1).

In (7) all the degrees for this collection are ≥−1, so T_a has no
positive self-extensions. Its endomorphism algebra A₁ is the canonical
algebra at the four marks. Besides identities the maps are the
two maps on each arm of length two and the maps from the first
vertex to the last. The latter form the two-dimensional space of
linear forms with the four composites vanishing at p₁,…,p₄
respectively. These data specify all the relations. In particular
the dimension is 6+8+2=16.

All columns are in the thick subcategory generated by T_a. For
L_∅(b) this follows from the Euler sequences on L tensored with
L_∅(0). For general I use the short exact sequences

    0 → L_∅(b) → L_I(b) → ⊕_{i∈I} Sᵢ → 0,                    (8)

where Sᵢ is the quotient of L_{ {i} }(a) by L_∅(a), a simple at
pᵢ. We also need the length bound that **every column of degree
b≥a+1** occurs as the cone of a map between sums of summands of
T_a. For L_∅(b) use the sequence

    0 → O(a)^{b−a−1} → O(a+1)^{b−a} → O(b) → 0

tensored with L_∅(0) (the consecutive monomial relations for a
basis of homogeneous forms of degree b−a−1). For Sᵢ this follows
from (8) at a with I={i}. Cones represented by two-term complexes
in degrees −1 and 0 of summands of sums of T_a are closed under
extensions. Indeed the functor from the bounded homotopy category
of add T_a to the bounded derived category of coherent A-modules is
fully faithful, first on objects in add T_a with all shifts by the
Ext calculation, then on their complexes by triangles. In the
homotopy category an extension is represented by the cone of a
chain map from the quotient shifted by −1 to the subobject, again a
complex in these two degrees. This proves the length bound via (8).

Write K for a canonical divisor on L and put

    w L_I(B) = L_{Iᶜ}(B+K+∑_{i∈I}pᵢ).

Applying w twice returns the original column up to isomorphism, since
2K+D₀ has degree zero. For columns F,G the sheaf of maps G→wF
is the dual of that of maps F→G tensored with O(K), by (7).
The identification is by multiplication into the sheaf of maps
F→wF, which is O(K). Consequently wF[1] represents the Serre
dual for F in this thick subcategory. Indeed composition and the
trace H¹(O(K))→k give the perfect pairings on columns with all
shifts by ordinary Serre duality. The same map then yields a perfect
pairing on every object generated by them, by the exact sequences of
Hom for triangles and passage to summands.

Now take two such marked lines with orders as above, possibly with
different marks, and form the external product order on ℙ¹×ℙ¹.
Use subscripts on T_a only for the degree, with the two positions in
⊠ specifying the marked lines. Let Λ=A₁⊗ₖ A₂ denote the tensor
product of the two endomorphism algebras. Then

    Dᵇ(mod Λ) ≅ thick(T₀ ⊠ T₀)

inside the derived category of coherent modules for the product
order. Indeed Künneth computes maps between external columns by
tensoring the two graded Hom spaces (equivalently take the product
Čech complexes for (7)). Thus the external collection has no higher
self-extensions and has endomorphism ring Λ. Its bounded homotopy
category embeds fully faithfully as above, giving the assertion since
Λ has finite global dimension. For the latter, the vertices are
directed in each coordinate and one can induct on the ordered
vertices to bound projective dimensions of simples. All external
columns are in this thick subcategory by (8) and the exact external
product over a field. For external columns F⊠G the Serre functor ν
corresponds to

    ν(F⊠G) ≅ (wF⊠wG)[2].

This follows from the same composition pairing using Künneth on
both lines. Put V=ν[−2]. In particular V² fixes the isomorphism
classes of external columns. Finally, each F⊠G with both degrees
at least a+1 has a complex in degrees −2 through 0 of summands of
sums of T_a⊠T_a, by tensoring the two-term presentations.

For m in ℤ define

    H_m = T_{8m} ⊠ T_{8m},          E_m = H_m ⊕ V H_m.

Within one E_m there are no first extensions. For the terms in
different halves use Serre duality, since

    Hom(H_m,V H_m[1]) ≅ D Hom(H_m,H_m[1]) = 0,

and V² fixes H_m. The same argument in degree zero, using the
vanishing in degree two of H_m against itself, shows that the two
halves have no maps between them. Each half thus has endomorphism
algebra Λ. When l>m the line degrees in E_l, between 8l−2 and
8l+1, exceed those in E_m by at least five. In the forward direction
the sheaf (7) on each line has positive degree. In the reverse
direction it has negative degree. Hence Künneth gives

    Hom(E_l,E_m)=0,        Hom(E_l,E_m[1])=Hom(E_m,E_l[1])=0.

In particular the endomorphism algebra of any finite set of blocks
is directed with residue field k at each vertex, and has finite
global dimension by induction on the vertices. For any finite set
of blocks choose a lower index m. The three-term presentations
above with a=8m give exactly (4) in this derived category for each
higher block, by truncating the presenting complex into its last
term and the two preceding terms.

## Passage to the stable category

Use Γ=Λ⋉DΛ with Λ in degree zero and DΛ in degree one. This is
symmetric by the form sending a product to evaluation of its dual
part at 1. There is an exact functor

    Π : Dᵇ(mod Λ) ≅ stable graded mod Γ → stable mod Γ

given by Happel's equivalence followed by forgetting the grading.
The grading shift corresponds to ν[1]. For these conventions see
[Chan–Darpö–Iyama–Marczinzik](https://arxiv.org/abs/2012.11927v4),
arxiv-source.tex lines 499–520, 864 and 894. Equivalently the
equivalence uses degree-zero inflation of modules, as described
in the separate geometric obstruction. We have

    Hom(ΠX,ΠY[i]) = ⊕_{j∈ℤ} Hom(X,νʲY[i+j]).

Indeed ordinary maps of the underlying modules split into homogeneous
components. Maps through projectives form a homogeneous ideal, since
a factorization through an ungraded free module splits into
components through grading shifts of the graded free module.
Conversely all such graded factorizations are projective after
forgetting the grading.

For X,Y external columns and i=0,1 the right side has only j=0,
since the other terms have degree 3j+i outside the cohomological
range 0 through 2. Thus R_m=ΠE_m retain all the preceding
calculations of ordinary Hom, endomorphism algebras and first Ext.
They satisfy (4) by exactness. Moreover ΠV≅Π[−3], so each add R_m
is W-stable as required. They thickly generate: H₀ corresponds to
the regular Λ-module, which generates all of Dᵇ(mod Λ), and the
images of the simple Λ-modules are all the simple Γ-modules by
inflation. This verifies all the hypotheses of the countable
construction.

## Passing to arbitrary fields

For any field k with at least three elements let F be a countable
subfield containing the coordinates of the chosen marks. Choose
a countable algebraically closed extension L of F of infinite
transcendence degree over F. The construction above can be run over
L **with all the blocks defined over F**. First the initial blocks
are defined over F by the displayed constructions. More explicitly,
take their bounded projective complexes over F and extend scalars.
The columns identify with their extensions by exactness of base
change. Happel's equivalence for these complexes uses degree-zero
inflation on projectives, cones and passage to the stable category,
all commuting with field extension. This last compatibility can
also be read off from the realization by degree-zero inflation in
the graded singularity category. Thus take representatives over F
and extend them to L.

At any finite stage P is the additive closure over L of extensions of
finitely many F-modules. For an available block with an F-model use
an F-basis of maps into their sum, including the regular Γ-module,
to construct its left approximation over F. This remains an
approximation after scalar extension, by base change for Hom. Its
cokernel models the suspension in the reduction. The dual right
approximation models its inverse. Minimality is unnecessary since
extra summands already reserved disappear in the reduction.
Consequently every new reservation can be made by adding the scalar
extension of an F-module. The choice of **which** index and power
to use may depend on a tester over L. No field of definition for
the testers is required. Write C_L=add{Dᵢ⊗_F L} for the resulting
infinite family of (1), with Dᵢ these modules over F.

Set C_k=add{Dᵢ⊗_F k}. Rigidity follows from base change for Ext.
We use that for finite modules Y,D over any field, Y belongs to add D
if and only if its identity lies in the linear span of compositions
Y→D→Y. This linear condition is preserved **and reflected** by any
field extension. If C_k had only finitely many indecomposables, a
finite sum D of the Dᵢ would suffice to generate it after extension
to k. Each Dᵢ would therefore belong to add D already over F,
contradicting infinitude over L.

Given a finite module X over k in either perpendicular to C_k,
take a finitely generated field F⊂K⊂k over which its action matrices
are defined. Embed K in L over F using a transcendence basis and
algebraic closure. By Ext base change the corresponding L-module
lies in the same perpendicular over L, hence in C_L. It is in
the additive closure of the extension of some finite sum D of the
Dᵢ. Descend that membership to K by the linear condition and then
extend to k. This proves (1). Finally, restriction of the scalar
structure of the F₄ algebra to F₂ gives the very same category of
finite modules and exact sequences. Symmetry over F₂ follows by
composing the symmetric form with the field trace. This handles
the remaining field.
