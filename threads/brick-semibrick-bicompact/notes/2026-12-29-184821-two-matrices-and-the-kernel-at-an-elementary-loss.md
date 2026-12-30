# The two matrices of a loss and a family of extensions over the adjoining algebra

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Work over an algebraically closed field on the sufficiently late
part of the [elementary exhaustion](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md).
Denote the current base by B for this calculation and use the
induced sign pair (t,f). Thus

    B ↪ W ↠ S,           δ:W→Homₖ(U,T),       ker δ=B,

where S is the new genuine stage and δ is the surjective universal
derivation. The positive supplier T and negative supplier U are
W-modules. Every label with W-action factors through S.
All modules in the formulas below are finite. We use p for absolute
weight, with the strict separator transported by restriction.

Let N be a negative B-label of least p among **all** B-labels
lost at this step. Use its [two surviving labels](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md)
and write

    0 → N → X → P → 0,              i:N→X,      q:X→P,

so q is a B-map failing W-linearity and hom_B(X,P)=1. Here
the uniform length and equal-class tests are those over the
original base. A B-map is a map over the original base and
q already spans that Hom space by the
[deviation tests](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md)
at S. Likewise the fixed-label joint evaluations used below hold
over the original base and apply to any B-independent list.

The [subspace calculation](2026-12-29-184821-subspace-quotients-of-the-minimum-loss-and-all-their-maps.md) by the geometry discovery
agent also obtains the second exact sequence below and determines
the maps between all its projections.

## Two sequences with kernel N

Use the [induction formula](2026-12-20-053849-the-induction-of-a-lost-label-as-a-pullback.md)
at this loss. It gives e>0 and two independent lists of W-maps

    h_j:X→U,           p_j:T→P,           1≤j≤e,

such that, writing h:X→Uᵉ for the column and a:Tᵉ→P for the row,

    q w_X − w_P q = Σ p_j δ(w) h_j = a δ(w)ᵉ h.                   (1)

The superscript e on a map here denotes a diagonal sum. Put

    H=f(W⊗_B N),             c=h i:N→Uᵉ.

The following two rows are exact over B.

    0 → N → H  → Tᵉ → 0,                  z:H→Tᵉ,
    0 → N → Uᵉ → K  → 0,                  b:Uᵉ→K.                 (2)

Here both middle terms belong to f, both last terms belong to t,
and all four have W-actions. In the first row H=X×_P Tᵉ over B,
with W-projection π:H→X, qπ=az and

    z(wy)−w z(y)=δ(w)ᵉ hπ(y).

In the second row K contains P over W and b h=q as a map to
this submodule. With this convention

    b(wu)−w b(u)=a δ(w)ᵉ u.                                     (3)

Every nonzero t-submodule of K contains P, and for every surviving
positive label V,

    Hom_W(V,K) ≅ Ext¹_B(V,N)

by pullback of the second row. In particular **each** of the e
independent embeddings h_j i:N→U kills the whole of Ext¹_B(V,N)
by pushout. By the first row, Hom_B(N,Y)≅Hom_W(H,Y) if Y is a
surviving negative label, and also for a surviving positive label
of sufficiently large dimension with this step fixed. For the last
assertion the fixed torsion radical of W⊗_B N has no maps to Y,
by the ordinary dimension and positive label test.

### Proof of the second row

Use the [coinduction calculation](2026-12-29-184821-representing-extensions-at-the-stage-of-minimum-loss.md) with W in place of S.
Its use of extension comparison is valid since the label pair
lifts first to the genuine stage S and then to W, by the elementary
step comparison. In that calculation take C=Hom_B(W,P),
L₀=C/P, K₀=C/X. Over B we have

    L₀=Hom_B(W/B,P)=Hom_W(T,P)⊗U,

using δ and the positive-source test. This identification is
W-linear. Indeed a pure tensor p⊗u corresponds to the element
v↦pδ(v)u of ker ε, where ε evaluates at 1. Right translation
by w followed by subtraction of the copy of ε in P gives
v↦pδ(v)wu by the derivation identity. Under this identification
X→L₀ is x↦Σ p_j⊗h_j(x) by (1). Write L₀=Uᵉ⊕Uᵐ by completing
the list of p_j to a basis. The displayed copy of X lies in Uᵉ
via h.

In fact Uᵉ/X belongs to t. Otherwise there is a nonzero map to
a negative label Y, by taking a shortest nonzero quotient in f.
Thus there are maps d_j:U→Y, not all zero, with Σ d_j h_j=0.
The independent maps spanning the d_j are jointly monic by
[ordinary joint evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md).
For this use that U is sufficiently long over the original
base and Y∈f there. Now independence of the h_j gives a
contradiction. Thus the term L of the coinduction calculation is
exactly Uᵉ. Formula (3) follows from its deviation formula. The
remaining assertions about K follow there as well, using that a
negative B-label of weight less than p(N) survives by minimality.
The first row, including the stated defect formula, is the
induction calculation cited above.

## The space of composites

For a matrix M∈Mat_e(k) define

    v_M = b M h π − a M z : H → K,                                (4)

where the second term takes values in P⊆K and M acts on copy
indices. Then (4) induces a linear isomorphism

    Mat_e(k)/k·1 ≅ ker[ Hom_W(H,K) → Ext¹_B(N,N) ].                (5)

The arrow on the right restricts to N and takes the boundary of
the second row of (2). In particular for a sufficiently long
surviving positive label V with both mixed products zero at N,V,
**every** composite H→V→K of W-maps has this form. Indeed its
boundary is the pullback along N→V of the class in Ext¹_B(V,N)
represented by V→K. This last application only needs vanishing
of that product.

For (5), the deviations cancel by (3) and the first row, so
v_M is W-linear. Its restriction to N is b M c. If this vanishes
then M c factors through c:N→Uᵉ. As N is a brick, independence
of the entries of c gives M scalar. Scalars give zero by the
pullback description. Conversely take v in the indicated kernel.
Its restriction lifts to a B-map N→Uᵉ, which extends to a W-map
ℓ:H→Uᵉ by induction since U∈f. Then bℓ−v=g z with g:Tᵉ→K
a B-map, automatically W-linear by the source sign. Its image
lies in P. Indeed, modulo P, b is W-linear and bℓ−v kills N,
which generates H over W. Comparing the deviations gives

    a δ(w)ᵉ ℓ(y) = g δ(w)ᵉ hπ(y)                (y∈H, w∈W).

Since δ is onto, the associated identity of tensors is

    Σ p_j ⊗ ℓ_j = Σ g_j ⊗ h_j π.

Independence of the h_j π and of the p_j now gives ℓ=M hπ
and g=aM for a matrix M over k, as required.

## The simultaneous images

Write m=e²−1. If m>0, the extension classes over W of X by P
given by the cocycles

    w ↦ a M δ(w)ᵉ h

span a subspace of dimension m in the kernel of restriction to
Ext¹_B(X,P). Indeed to be inner a cocycle must be implemented
by a B-map X→P, hence by a multiple of q. Now use (1),
independence of the two lists and surjectivity of δ.

For each nonscalar M the W-image of v_M is an extension of X
by P of the corresponding class up to sign. More generally,
if M₁,…,M_l are independent modulo scalars, the sum of the
images inside K fits into

    0 → P → Σ im v_Mi → X^l → 0

over W, with one class per column. To see this, identify
K/P=Uᵉ/hX. The columns M_i h:X→Uᵉ taken modulo hX are jointly
monic by joint injectivity of the h_j:X→U in the target U.
Indeed in each coordinate a relation in U separates into
the independent copies of X. This gives the tensor product
of X with the coefficient relation among 1,M₁,…,M_l, so all
its coefficients vanish. Also b M_i h is a B-linear lift of
each column, and (3) computes its deviation. The resulting
extension on the preimage of the column has the asserted
class up to sign. Finally v_M on ker π is −aM on ker a.
This is epic to P since a and aM are independent maps Tᵉ→P,
and joint ordinary epicity applies to the positive target P.
Thus the indicated images each contain P.

The extensions for two different lines in Mat_e(k)/k·1 are
Hom-orthogonal bricks over W. Indeed Hom_W(P,X)=0 by signs
and Hom_W(X,P)=0 by (1) and hom_B(X,P)=1. A map of middle
terms therefore gives two scalars and is determined by them.
Compatibility is precisely the equality of the corresponding
scalar multiples of the extension classes. This produces an
infinite semibrick over W when e≥2.

All these middle terms restrict to X⊕P over B. They need not
descend along W↠S. Even if they do, the equal-class test on
B alone does not rule them out. Whenever v_M factors through
a surviving label its image does descend, as it is a subquotient
of a module factoring through S.
