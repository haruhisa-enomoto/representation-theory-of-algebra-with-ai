# Excluding the two growing marks together over the 191-dimensional algebra

Date: 2026-12-26T18:56:44+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use the [191-dimensional construction](2026-12-26-185644-growing-crossed-marks.md) with the scalar
auxiliary idempotent e. Its two marked modules do not belong to
the core of one complete hereditary pair. The argument uses the
[positive Tor theorem](2026-12-26-185644-tor-rigidity-for-the-growing-marks.md) and applies over any field.
It makes essential use of the evaluation embedding into
Φ W ⊗ Dₖ W, with no extra auxiliary summands.

Write X=X₁⊕X₂ and keep the three pencils a,t,b with spaces
Z₀,Z₁,Z₂,Z₃ as in the positive Tor note. Denote complementary
indices by j=3−i. For a B-module Z put

    ℓ(Z)=dim Z₀−2 dim Z₁,       r(Z)=dim Z₃−dim Z₂,
    cᵢ(Z)=rank tᵢ,              c₁₂(Z)=rank (t₁,t₂)ᵗ,
    pᵢ(Z)=dim Hom(Rᵢ,Z_a),      sᵢ(Z)=dim Hom(Sᵢ,Z_b),
    qᵢ(Z)=dim Ext¹(Sᵢ,Z_b),     dᵢ(Z)=cᵢ(Z)+c₁₂(Z).

Use column vectors for quantities indexed by i. Thus q−s=r
componentwise, and cᵢ≤sᵢ. Recall D=[[2,1],[1,2]].

## Right orthogonality

For Y an A-module set

    m=dim eY,    M=B ⊗_A Y,   β:M→Wᵐ,   L=coker β,
    J=ker(Y_old→Wᵐ),          K=ker β.

Here the action of Dₖ W gives the map on the old component, which
factors through M by the zero reverse product. Assume first
Ext_A^{>0}(X,Y)=0. We prove

    dᵢ(L)=−3r(L),             dᵢ(J)=pᵢ(J)−ℓ(J),
    ℓ(L)−3r(L)=ℓ(J)−3r(J)+p₁(J)+p₂(J),                        (1)
    p(L) ≥ D(s(J)−c(J))   if c₁₂(J)=c₁(J)+c₂(J).

Write Hⁿ(Z) for the vector of dimensions of Ext_A^n(Xᵢ,Z).
The ordinary B calculation uses the fiber of

    RHom(Rᵢ,Z_a) → ⊕ₖ Ext¹(Rᵢ,Rₖ) ⊗ RHom(Sₖ,Z_b)[−1]

by canceling the target evaluation. Its map on first cohomology
has rank dᵢ. Indeed Ext¹(Rᵢ,Z_a) is represented by a pair of
vectors of Z₁ for the arrows aⱼ,z modulo their simultaneous
image from Z₀. The first vector is acted on by tᵢ, the second
by both tᵢ,tⱼ, by projecting extensions onto the indicated
coordinate labels. Thus the B dimensions in degrees 0 through 3
are p, p−ℓ−d, Ds−d, Dq. Explicitly the first two components of
the crossing map to the i-th label are represented by tᵢ on
the aⱼ and z vectors. The remaining component to the j-th label
is tⱼ on the z vector, since modulo the two distinct coordinate
directions only z remains.

In the crossed bar the only differential runs from inner degree
zero to the preceding column in inner degree three. By (1) of
the growing construction, and the vanishing of Φ on third
extensions of the marks, its rank from column n≥1 equals Dⁿ z
for a vector 0≤z≤p. To see this let zₖ be the rank of the map
from Hom_B(Xₖ,Z) to Ext¹(Sₖ,Z_b) obtained by pushing forward
the first self-extension of Sₖ on the b-component. Under the
description of η by the tensor bases, precomposition with η
uses this very map on each copy, tensored with the corresponding
basis element of Ext¹(Rᵢ,Rₖ). No other insertions survive.
Consequently

    H⁰=p,                 H¹=p−ℓ−d,
    H²=D(p−z+s)−d,         H³=D(p−ℓ−d+q−z),
    Hⁿ⁺²=D Hⁿ  for n≥2.

The coinduction map Y→Homₖ(eA,eY) has kernel J and cokernel L
and its target has zero derived Hom from X. Its two-step sequence
therefore gives H¹(J)=0 and Hⁿ(L)=Hⁿ⁺²(J) for n≥0. In particular
H²(L)=D H⁰(L) and H³(L)=D H¹(L). Thus q(L)=z(L) by invertibility
of D on rational vectors, and d(L)=D(s(L)−q(L))=−3r(L).
Subtracting H¹(L)=H³(J) from H⁰(L)=H²(J) gives the third equality
in (1). Finally if c₁₂(J)=c₁(J)+c₂(J), then d(J)=D c(J), so
the last inequality follows from H⁰(L)=H²(J).

## The left orthogonality conditions

Also assume Ext_A^{>0}(Y,X)=0. Write T_n=Tor_n^A(B,Y), n≥1.
These are sums of marks by the positive Tor theorem. In the
hyper-Ext spectral sequence there, d₂ is an isomorphism

    Hom_B(T₁,Xᵢ) → Ext²_B(M,Xᵢ),

since these are the only possible partners in their two positions.
The Tor triangle gives a complex

    0 → T₂ → Φ M → Φ Wᵐ → Y_old → M → 0

with the following correction at Φ Wᵐ: the homology there is
T₁. More precisely, if N=ker(Φ Wᵐ→Y_old), we have

    0 → T₂ → Φ M → N → T₁ → 0.

The map Φ M→Φ Wᵐ is Φ β. Indeed on projective columns this
is the original embedding by evaluation, and naturality of
the map extends the formula by right exactness of Φ M.
It follows by exactness of Φ that

    T₂=Φ K,          0 → T₁ → Φ L → R → 0,
    0 → R → J → K → 0,                                         (2)

where R is the image of Φ Wᵐ in Y_old.

Since Φ K is a sum of marks, K is a sum of marks too. Its four
spaces have equal dimension, and its three pencils are generically
invertible. Indeed if x+t y has a nonzero rational kernel, the
same holds for F(x)+t F(y): after scaling the last block row
by t⁻¹, the matrix is I⊗x+Π⊗y where Π has nonzero entries 1,t,1
at (1,2),(2,3),(3,1), respectively. This is restriction of
scalars from the field with a cube root of t, valid also in
characteristic three. The corresponding transpose assertion
follows by transposition. Thus the direct splitting in the
positive Tor note applies to K with no endpoint dimensions left.

## The rank contradiction

Suppose Y is indecomposable and different from the old projective
P₀=A e_{a0}. This projective is the coinduced injective Homₖ(eA,k).
Indeed its auxiliary component is one-dimensional and its map to
W on the old component is the identity, since the embedding of
U e_{a0} into I e_{a0} is an isomorphism by evaluation at the
generator. If the map to Wᵐ on vertex a0 were nonzero, some
P₀→Y would act nontrivially on its simple essential auxiliary
socle and split off P₀. Hence the image Z of β has zero component
at a0. Set

    u=dim Z₁,      b=r(Z),      γᵢ=cᵢ(Z),      γ=γ₁+γ₂,
    hᵢ=[K:Xᵢ],    h=h₁+h₂,     l=dim L₃.

Here the brackets count direct summands. We have r(L)=−b and
ℓ(L)=2u−5m. Since L is a quotient of Wᵐ, its two crossing maps
use separate input coordinates in Wᵐ and retain independent
row spaces in the quotient. Thus c₁₂(L)=c₁(L)+c₂(L), and (1)
gives cᵢ(L)=b. Each tᵢ in Wᵐ has rank m. In particular γᵢ≤m−b,
and the kernel of either of the two maps from L₀ induced by a₁
and a₂ has dimension at most m−b. For the latter assertion use
that the corresponding tᵢ aᵢ in Wᵐ has rank m and that tᵢ(L)
is generated by this composition. Hence pᵢ(L)≤m−b.

On the a block the quotient M_a→Z_a splits because Z_a is
projective, so dim Hom(M_a,Rᵢ)=u+hᵢ. Also cᵢ(M)=γᵢ+hᵢ,
since the intersection of the i-th crossing image with K₂ is
exactly its i-th part by the other arrow relation. Therefore

    [T₁:Xᵢ]=dim Ext²_B(M,Xᵢ)=u−γᵢ.

The independent row spaces of both crossings persist from L to
Φ L by the displayed middle-pencil rule, with each rank becoming
3b. In passing to R in (2), cᵢ falls by u−γᵢ since the intersection
of the i-th crossing image with the mark submodule in vertex b0
is precisely its i-th part. Independence persists by taking
subspaces of the original row spaces. On passing to J each rank
increases by hᵢ and independence persists. Indeed the new
quotient K is generated at vertex a0, and the images of lifts
under a₁ and a₂ give complementary lifts of the two parts in
vertex a1. The other crossing kills each such lift. We obtain

    cᵢ(J)=3b−u+γᵢ+hᵢ,        c₁₂(J)=c₁(J)+c₂(J),
    ℓ(J)=8u−15m−γ−h,          r(J)=−3b.

Substitute into the two equalities in (1) involving J. From
dᵢ(J)=pᵢ(J)−ℓ(J) one gets

    pᵢ(J)=9b+5u−15m+γᵢ+hᵢ,

while the other equality gives

    p₁(J)+p₂(J)=10m−6u+γ+h−6b.

Thus 2u+3b=5m. In particular, using the injection T₁→Φ L on
the last vertex,

    3l ≥ 2u−γ ≥ 5m−3b−2(m−b)=3m−b.                          (3)

In the opposite direction the gap sᵢ−cᵢ of Φ L is at least l.
Indeed the source of its last pencil has dimension 3(l+b).
Either arrow has rank at most 2l by the matrix rule, and the
corresponding crossing rank is 3b. The gap cannot decrease
on taking the quotient R: sᵢ can drop by at most the multiplicity
u−γᵢ by left exactness of Hom(Sᵢ,−), while cᵢ drops by exactly
that number. On passing to J the hᵢ additional crossing images
are additional independent vectors in the tested kernel modulo
the old space. Hence sᵢ(J)−cᵢ(J)≥l. By the last inequality of (1),

    m−b ≥ pᵢ(L) ≥ 3l.

Together with (3) this forces m=0.

Thus every indecomposable core summand except P₀ would be zero
at e. The auxiliary projective Ae cannot embed into a sum of
these and P₀. Indeed every map from Ae to a module zero at e
is zero, and every map to P₀ kills the nonzero image of the
off-diagonal Φ W acting on e(Ae), since that action in P₀
vanishes. This contradicts the relative injective cogenerator
property of a complete core.
