# Changing the period in a join of two circles

Date: 2026-12-25T12:11:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The construction in brief

Start with two modules having just a scalar identity and one
degree-one self-extension each. The input includes conditions on
the regular dual given below. Call the two classes x,y. The join
compares the two endomorphism rings inside their tensor product.
The comparison misses xy. This accounts for the class of degree
three in the [ordinary join](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md).

Here is a way to kill that class at the same time as forming the
join. Give both modules a two-periodic resolution in a new variable.
In one of the two functors into the tensor product, **change the
period t by the two-extension xy**. Then

    (t+xy)^m − t^m = m xy t^{m−1}.

This accounts for all the missing classes in characteristic zero.
The operation on the algebra is the Baer sum of two two-extensions.
The algebra, the functors, the module and the syzygies are all
ordinary. The proof uses complexes for bookkeeping of the regular
test. Compare the [path proof via a cubic Hochschild class](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md)
and the [characteristic image on a join](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md).
The three linked results have status proved/agent. We give all
the arguments needed here.

## 1. Statement

Use finite left modules over finite-dimensional algebras over a
field k. Write O_R(U,V)=RHom_R(U,V), Uᵛ=O_R(U,R) and

    I_R(U,V) = Uᵛ ⊗ᴸ_R V.

All cohomological degrees are allowed. The regular height of U is
at most h if Extⁱ_R(U,R)=0 for i>h. A circle in this note is a
module M over R such that

    Ext*_R(M,M)=k·1 ⊕ k·x,   |x|=1,      I_R(M,M)=0,                   (1)

with finite regular height. A lift of x is a bimodule extension
of R by R whose tensor with M represents x. Such an extension is
split on each side separately.

**Theorem.** Use circles M₁,M₂ over R₁,R₂, with generators x,y.
Assume only x has a specified lift. One obtains an ordinary
algebra Γ and a module C. Over a field of characteristic zero
the module C is exceptional and

    I_Γ(C,C)=0,                Extⁱ_Γ(C,Γ)=0  for i>h,
    h = 1+max(h₁+h₂, h₁+1, h₂+1),

where the h_i are nonnegative upper bounds on the two heights.
Thus Ωʰ C is a nonprojective module with zero positive Ext both
to itself and to the regular module. One can also obtain an
ordinary algebra with a one-dimensional injective simple of
infinite grade. The same height and I calculations work in
arbitrary characteristic. In characteristic p the construction
leaves positive self-extensions in arbitrarily high degrees.

When both heights are at most one, the third syzygy always works
in characteristic zero. The two inputs can coincide.

## 2. A two-extension is a periodic diagram

Let D be the path algebra of 0→1→0 with both length-two paths
zero. Write S=S₀ and P_i=D e_i. The exact sequence

    0 → S → P₁ → P₀ → S → 0                                           (2)

represents t. By splicing, Ext*_D(S,S)=k[t], |t|=2. The two
projectives are the two injectives in reverse order, so S has
regular height zero.

For any algebra B an exact sequence of B-modules

    0 → W₀ → L₁ → L₀ → W₀ → 0                                         (3)

defines a right D action commuting with B on L=L₀⊕L₁. Use the
two middle maps of the periodic repetition, from L₁ to L₀ and
from L₀ via W₀ to L₁. This specifies the action by requiring
that tensor with L turn the maps between the projectives in
the periodic resolution into those maps. Conversely the two
right-arrow maps have zero composites and the periodic complex
is exact. Splitting their images off as vector spaces decomposes
the right module into copies of the two right D-projectives.
In particular L⊗_D S=W₀, and the period (2) is sent to (3).

Suppose also that the entries in (3) carry a commuting right R
action and that W₀ and the inner image W₁ are right R-projective.
Then L is right R⊗D-projective. The same splittings can be chosen
right R-linear, so the summands are external products of W₀,W₁
with the respective right D-projectives. Here and below ⊠ denotes
external tensor product over k.

## 3. Give the two arms different periods

Use

    A₁=R₁⊗D,       A₂=R₂⊗D,       A=R₁⊗R₂⊗D,
    U₁=M₁⊠S,       U₂=M₂⊠S,       W=M₁⊠M₂⊠S.

We need exact tensor functors F_i:A_i-mod→A-mod taking U_i to W.
Let F₂ put M₁ in the first slot. For F₁ use (3) with

    W₀=R₁⊠M₂⊠S,

viewed on the left over A and on the right over R₁. Denote the
lift of x by δ. In this bimodule category choose (3) of class

    1⊠1⊠t + δ⊠y⊠1.                                                     (4)

We next give the choice of middles, important for the regular
test. It is just addition of two extensions after arranging a
common last surjection.

Represent y by 0→M₂→Y→M₂→0. Put

    V=M₂⊠S,      P=Y⊠P₀,         K=ker(P↠V).

Use L₀=R₁⊠P. Thus W₁=R₁⊠K. Use the maps K→M₂⊠S₁ and
K→M₂⊠S on the kernels of the verticals in the two diagrams

    P  →  M₂⊠P₀                 P  →  Y⊠S
    ↓         ↓                 ↓        ↓
    V  =      V                 V  =     V .

The right-hand vertical maps have kernels M₂⊠S₁ and M₂⊠S.
Use the following two extensions of W₁ by W₀.

* Pull back R₁⊠M₂⊠(0→S→P₁→S₁→0) along the first kernel map,
  tensored with R₁.
* Pull back δ⊠V along the second kernel map tensored with R₁.

Take their Baer sum for L₁. Splicing with W₁→L₀→W₀ gives (4)
by naturality of splicing. Use the product convention in which
the δ-extension is on the left. The other sign convention
changes x to −x throughout.

The right projectivity in §2 holds since W₀,W₁ are free on
the right over R₁. Set F₁=L⊗_{A₁}−. It is exact and on modules
of the form Z⊠S it is naturally Z⊠M₂⊠S. After tensoring (4)
with M₁ over R₁ the period thus goes to t+xy. On the two graded
endomorphism rings the functors act as

    F₁ : x ↦ x,   t ↦ t+xy,              F₂ : y ↦ y,   t ↦ t,            (5)

where we identify Ext*_A(W,W) with Λ(x,y)⊗k[t] by tensoring
projective resolutions. The symbols x,y here give the exterior
algebra, including square zero in characteristic two.


## 4. A single comparison

Let Γ be the triangular algebra with diagonal blocks A₁,A₂,A
and entries F_i A_i from i to the last block. In other words a
module is a triple Z₁,Z₂,Z with maps F_i Z_i→Z. Use C given by

    U₁, U₂, W,              both maps the identifications above.

Write J_i for induction from a block, with index 0 for A. All
these functors are exact by right projectivity, and take projectives
to projectives. There is a short exact sequence

    0 → J₀ W → J₁ U₁ ⊕ J₂ U₂ → C → 0.                                  (6)

On the last block the injection is (1,−1). Applying Hom into C,
including higher Ext, yields by adjunction the comparison

    (k⊕kx)[t] ⊕ (k⊕ky)[t] → Λ(x,y)[t],
            (a,b) ↦ F₁(a)−F₂(b).

Indeed the maps from the induced resolutions use the two
structure maps, so on Ext these are precisely (5). In odd
degrees the images x t^m and y t^m form a basis. In degree
2m>0 the images up to sign are

    t^m + m xy t^{m−1},          t^m.

They form a basis exactly when m is nonzero in k. In degree
zero only the common scalar is in the kernel, and the map is
onto. The long exact sequence proves the self-Ext assertions,
including classes in degrees 2m,2m+1 for every m>0 divisible
by the characteristic in prime characteristic.

## 5. Why the regular test survives

There are two checks. First the regular height is finite. For
J_i U_i with i=1,2, adjunction computes the regular dual by
testing U_i against A_i. This gives height at most h_i. For
J₀ W we test W against

    A,                F₂ A₂,                 L=F₁ A₁.

The first two heights are at most h₁+h₂ and 1+h₂ by external
products. For L, once the right R₁ action is forgotten the
second summand defining L₁ is split, since δ is split on the
left. Thus L₁ on the left is the pullback in the first summand.
The first kernel map above is onto with kernel M₂⊠P₀. Hence
there is a left A-module exact sequence

    0 → R₁⊠M₂⊠P₀ → L₁ → R₁⊠M₂⊠P₁ → 0.

Also L₀=R₁⊠Y⊠P₀. Since Y is an extension of M₂ by M₂ this
gives height at most h₁+1 against L. Now (6) gives the stated
height for C.

Second we show I_Γ(C,C)=0. We can test all pairs of the three
induced terms in (6) since I is exact on triangles separately
in each variable. Write B_i for the block with B₀=A, and use
Z_i=U_i and Z₀=W. Induction and restriction identify each test
with

    O_{B_i}(Z_i, e_i Γ e_j) ⊗ᴸ_{B_j} Z_j.                              (7)

Indeed the regular dual of the first induction is computed
against e_i Γ and the second induction selects its j component.

For diagonal entries one of the factors is I_{R_i}(M_i,M_i)=0
by (1). For i=0,j=2 there is a factor I_{R₂}(M₂,M₂). For
i=0,j=1, first tensor O_A(W,L) with M₁ over R₁, retaining the
right D action for subsequent tensor with S. To see the first
tensor vanishes we can forget that right D action. As a left A,
right R₁ bimodule, L is built by extensions from terms

    R₁⊠Z,           Z=P, K or V,

using 0→W₀→L₁→W₁→0. On each such term the first tensor has a
factor I_{R₁}(M₁,M₁). This proves the vanishing, and all other
off-diagonal entries are zero.

The external product uses no boundedness claim for the self-Ext
of S. For finite modules, tensor the bounded-above finite-term
projective resolutions to compute Hom into the module targets.
Each diagonal is finite. For the derived tensors one can resolve
the module on the other side and use direct-sum totalization.
This rearranges external products even for unbounded complexes,
and a zero factor over a field remains zero. The forgetful step
in (7) is valid since zero cohomology is detected over k.

## 6. From the comparison to ordinary modules

For completeness use the defect of evaluation

    Q(Z,Z') = cone( I_Γ(Z,Z') → O_Γ(Z,Z') ).

It is exact in each variable and vanishes if either entry is
a bounded complex of finite projectives. For a free module this
is evaluation on the free generator, and one passes to summands,
shifts and finite cones. Set N=Ωʰ C. Since the first h projectives
disappear under Q we have

    Q(N,N) ≃ Q(C,C) ≃ k

in characteristic zero. Hence N is nonprojective. By the height
bound Nᵛ has cohomology only in degree zero. Thus I_Γ(N,N) has
no positive degrees. The evaluation triangle gives
Extⁱ_Γ(N,N)=0 for i>0. This proves ARC fails directly.

For the extra assertion put B=End_Γ(Γ⊕N)ᵒᵖ and let e select
Γ. The cone of multiplication

    Be ⊗ᴸ_{eBe} eB → B

is Q(N,N) at the remaining corner, with all other entries
acyclic. Indeed the positive vanishings identify the four
ordinary Hom entries with their derived versions, and the
product is evaluation, with source and target indices in the
opposite order for left modules. The cone is thus a simple line
S in degree zero. Its e part is zero. Mapping this triangle
into S gives O_B(S,S)=k. Further

    O_B(S,B) ≃ O_{eBe}(eS,eB)=0,

because B→RHom_{eBe}(eB,eB) by precomposition identifies B
with that coinduced left module, using again the positive
vanishings. Finally adjoin a source with projective radical S.
The new simple is injective and one-dimensional. The radical
sequence shows it has zero regular dual, by the vanishing into
the old projectives and the isomorphism k→O_B(S,S) for the new
one. It cannot be projective. This is the ordinary version of
[the corner argument](2026-12-25-115112-a-moving-exceptional-object-gives-infinite-grade-without-lifting-a-predecessor.md#2-a-two-by-two-matrix).

In positive characteristic (6) instead gives Q(C,C) nonzero
in arbitrarily high degrees. The same triangle and the bounded
regular height show that no syzygy of C removes this problem.
