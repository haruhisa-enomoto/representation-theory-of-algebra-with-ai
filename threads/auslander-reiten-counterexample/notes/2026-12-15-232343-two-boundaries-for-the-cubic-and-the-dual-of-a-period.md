# Two connecting homomorphisms for the cubic and the dual of a period

Date: 2026-12-15T23:23:43+09:00
Agent: OpenAI Codex
Status: proved/agent. These are direct arguments for existing results, without independent proof audit or owner check.

The standalone handbook
at `c39d07794` uses the same cubic three times. The join produces a
self-extension, a Hochschild cocycle lifts it, and the boundary for
insertion evaluates to it. Here are short comparisons that retain the
actual cocycle (5.5), including its sign. The last two sections explain
how to read the dual of the periodic resolution and the tensor test
from triangles already in the book.

We use finite right modules over finite-dimensional algebras over a field
k, and write ⊗ for tensor over k. We assume familiarity with projective
resolutions, derived functors and the long exact sequence of a triangle.
In bar cochains use the convention ∂f = f d from §5.2. The connecting
map on cochains lifts a cocycle and takes its coboundary. A different
triangle convention may change the sign of a connecting homomorphism.
The cochain comparison for (7.2) below gives equality with its stated sign.

## 1. Obtain the cubic by extending a cochain from the overlap

This is a direct proof of Theorem 5.6
using the module sequence (4.3). Compare the
course proof by bimodule extensions
and the [six-word test](2026-12-15-220317-direct-tests-for-the-two-circle-construction.md).
The calculation works entirely with right module cochains after the
Hochschild cocycle has been defined.

Let Vᵢ be the mapping-torus circles over Rᵢ, with Δᵢ the derivation
projecting onto the second arrow. Put R₀ = R₁ ⊗ R₂, V₀ = V₁ ⊗ V₂.
The join T has diagonal blocks R₁,R₂,R₀ and off-diagonal blocks
W₁ = R₁ ⊗ V₂, W₂ = V₁ ⊗ R₂ from the two sources to vertex 0.
For s in T use the following notation on the second arm.

    s ↦ [ p(s)  w(s) ]      P(s) = Δ₂(p(s)),
        [  0    r(s) ]      D(s) = (1 ⊗ Δ₂)(r(s)),    Q(s) = (Δ₁ ⊗ 1)(r(s)).

Here 1 in a tensor of maps denotes the identity map. In particular
w(st) = p(s)w(t) + w(s)r(t). Write B(w) = (1 ⊗ Δ₂)w on W₂.
The product rule on the second arm is

    B(w(st)) = P(s)w(t) + p(s)B(w(t)) + B(w(s))r(t) + w(s)D(t).      (a)

The book's normalized cochain η(s,t,h) = −P(s) w(t) Q(h) is a
Hochschild cocycle. Indeed P,w,Q are derivations into R₂,W₂,R₀,
respectively, with their bimodule structures induced by p and r.
In the bar differential of their product, expanding the three
interior faces by the product rule cancels successive terms, including
the two outer actions. This check is needed even when evaluation on X
is known to be a module cocycle.

Let Uᵢ = iᵢVᵢ, U₀ = i₀V₀ and X be the join. Thus U₂ has components
(y,m) in V₂ ⊕ V₀ with (y,m)s = (y p(s), y w(s) + m r(s)).
The short exact sequence

    0 → U₀ ──(1,−1)──→ U₁ ⊕ U₂ ──sum──→ X → 0

induces a short exact sequence of cochain complexes in the reverse
direction. In fact, the normalized cochains computing Extⁿ_T(Y,X) have
terms Homₖ(Y ⊗ (T/k1)^{⊗n}, X), exact contravariantly in Y.
Its connecting homomorphism is the one in (4.7) up to convention.

The overlap cochain is c(m;s,t) = m D(s) Q(t) with values in V₀ ⊂ X.
Use zero on the first arm and the following cochain on the second.

    H((y,m);s,t) = (y B(w(s)) + m D(s)) Q(t).                        (b)

This extends c from the second copy of the overlap. Its form comes from
differentiating the whole second arm with Δ₂ before taking the
overlap component. Thus the restriction of (0,H) along (1,−1) is −c.

For clarity put A((y,m),s) = y B(w(s)) + m D(s). By (a) and the
product rule for D, for z = (y,m) we have

    A(zs,t) − A(z,st) + A(z,s)r(t) = −y P(s) w(t).

The last two faces in ∂H use Q(th) − Q(t)r(h) = r(t)Q(h).
Consequently

    (∂H)(z;s,t,h) = −y P(s) w(t) Q(h) = z η(s,t,h).

On U₁ the evaluated cochain is zero, since W₂ acts there by zero.
It follows both that c is closed and that the evaluated cubic is the
connecting image of −c in the cochain convention above.

We can detect c on just two words. In R₀ put
x = (b₁−a₁) ⊗ 1, y = 1 ⊗ (b₂−a₂), and let m = u₁ ⊗ u₂ in V₀, where
uᵢaᵢ = uᵢbᵢ = vᵢ. Then xy = yx, both x and y annihilate X, and

    c(m;y,x) − c(m;x,y) = v₁ ⊗ v₂ ≠ 0.

Any module coboundary gives zero on this difference. The first and
last faces act by zero and the middle faces cancel. By (4.7) the
connecting map is an isomorphism, so η_X generates Ext³_T(X,X).
Only the two words on the overlap are needed. No assertion that their
difference is a cycle in a free resolution is involved.

The same calculation explains the one-lift sufficiency in the
course edition.
Given any self-extension of V₁ in degree one, write its off-diagonal action as f(u,a),
so f(u,aa′) = f(ua,a′) + f(u,a)a′. Replace right multiplication by Q(h)
on W₂ and V₀ by the operation

    (u ⊗ z) · Q(a ⊗ b) = f(u,a) ⊗ zb

on the R₀-component of h, with z in R₂ or V₂, respectively. This
operation satisfies the same product rule, commutes with the left
R₂-action on W₂ and is compatible with V₂ acting on W₂. Thus the
Hochschild and module differential calculations above still hold.
Under the adjunction at vertex 0, c is the composition, up to sign, of the
extension in the second variable followed by the extension in the first.
In the R₀-bar resolution we lift the cocycle m D(s) through the second-coordinate
section of the extension in the first variable. The first two faces
have zero first coordinate and the last face gives exactly c(m;s,t).
For the adjunction one can use the unnormalized R₀-bar resolution.
Its induction to T maps to the module bar resolution of U₀ by viewing
the inside letters in the corner and using e₀ as outer right coefficient
on generators. This chain map lifts the identity, and its pullback
restricts c to the indicated words. By the external product isomorphism
(4.4), the composite is nonzero
when both input classes are nonzero. For circles (4.7) then applies.
This variant is unnecessary for the graded family.

## 2. Read the boundary of insertion on the cone itself

In §7.5
the cone B of insertion I:C[2] → C resolves T by
Proposition 7.6 in characteristic zero. The coefficient sequence (6.3)
and the lift (6.6) are

    0 → T ─λ→ E = F ⊗ G ─μ→ J → 0,      μβ = α,      ∂β = λη.

Here D denotes k-duality, F = T, G = DT, λ is left multiplication, and the product of
(a,j),(b,l) in T′ = T ⊕ J is (ab, al + jb + α(a,b)).
On any free T-bimodule resolution of T, the connecting map
HH²(T,J) → HH³(T,T) is computed by lifting through μ and taking
the coboundary. Thus on the ordinary bar resolution it takes [α] to [η].

There is a direct comparison q:B → Q(T). Project each
letter by L → T and send the shifted summand of B to zero. This is
well defined on the normalized relative bar because the two scalar
idempotents map to 1 and 0. The projection respects products, and all
insertions contain F and G, which project to zero. Hence q is a chain
map lifting the identity. It induces the usual comparison isomorphism
by the comparison theorem for projective resolutions.

Here C is the relative bar model for T ⊗ᴸ_L T. Write b(g,t) = ε(t) on B₃ = C₃ ⊕ C₀ for the cochain (7.2). Keep the
projection φ:B₂ → E of (7.7), given by [f|g] ↦ f ⊗ g and zero on T′|T′.
Since d_B(g,t) = dg + I t and w = −z, the identities (7.8) say

    ∂(−φ) = λ b.                                                       (c)

It remains to compare the two J-valued cochains. On B₁ put
p([(a,j)]) = j and extend T-bilinearly. On the two types of words,

    (∂p)[(a,j)|(b,l)] = al − (al + jb + α(a,b)) + jb = −α(a,b),
    (∂p)[f|g]         = −μ(f ⊗ g).

In particular μ(−φ) = q⁎α + ∂p. Thus −φ is a lift of a representative
of [α] on B, and (c) gives [b] = [η]. This proves (7.2) with the
handbook's sign, without the comparison h in (7.9).

Equivalently, choose a T-bilinear lift p̃ through μ, possible since B₁
is free. Then −φ − q⁎β − ∂p̃ takes values in λ(T), and its coboundary
equals λ(b − q⁎η). Pulling back along the injection λ gives an explicit
coboundary between b and q⁎η. This uses injectivity of λ on coefficients
only. It would be invalid to infer that λ induces an injection on HH³.

## 3. Dualizing one period gives the other period

Theorem 6.7
gives both the right and left exact sequences for T over L. Let v be
the new vertex and e the old corner. For dual bases fᵢ,gᵢ of F,G
write z = Σ fᵢ ⊗ gᵢ. Define the four maps

    a : F ⊗ vL → eL,      b : eL → F ⊗ vL,       b(e) = z,
    c : Lv ⊗ G → Le,      d : Le → Lv ⊗ G,       d(e) = z,

where a,c are multiplication and b,d are the quotient followed by
inclusion in the corresponding period. Under Hom_L(−,L), the duals of
eL and F ⊗ vL identify with Le and Lv ⊗ G since G = DF. Then

    a∨ = d,                    b∨ = c.

Indeed a∨(e) is the inclusion F → Lv, represented by z. For
h:F → Lv corresponding to l ⊗ g, evaluation on z gives
Σ h(fᵢ)gᵢ = lg for dual bases fᵢ,gᵢ. These two identities determine
the maps. The dual complex with ordinary precomposition is therefore

    Le ─d→ Lv ⊗ G ─c→ Le ─d→ Lv ⊗ G ─c→ ⋯ .

Exactness in positive degrees follows from the left period. At degree
zero, H = Hom_L(T,L) identifies by evaluation at 1 with ker d = im c,
the column (J,G). The kernel of c is the image of T by t ↦ tz = zt.
Thus 0 → T → Lv ⊗ G → H → 0 is (8.2). It respects the right T-action
on G and on H by multiplication by lifts in T′, since J² = GJ = 0.
This also agrees with precomposition on Hom_L(T,L). The argument gives
Proposition 8.1
without any T-action on the regular module T′ through the quotient.

## 4. Two consequences of the dual triangle

Write N for the inflation of X and use Y* = RHom(Y,regular module).
For any such X, Theorem 8.4
gives the left L-module triangle `X* → Lv ⊗ DX → N* → X*[1]`.

**The top degree needed for ARC.** Suppose N is self-orthogonal and
Extⁿ_T(X,T) = 0 for n > 3. The degree-two comparison is left L-linear.
Thus Corollary 1.11 and (8.6) give, for M = Ω²_L N,

    Ext¹_L(M,M) ≅ N ⊗_L Ext²_L(N,L) ≅ X ⊗_T Ext³_T(X,T).             (d)

All higher self-extensions and all positive extensions into L vanish.
For the second isomorphism both factors are inflated, so the ordinary
balancing relations over L coincide with those over T.

For the graded circles of the handbook, apply the right exact functor
− ⊗_T Ext³_T(X,T) to the surjection in (4.3). By the first two rows
of Lemma 4.6 we have a surjection

    ⨁ᵢ Vᵢ ⊗_{Rᵢ} Ext¹_{Rᵢ}(Vᵢ,Rᵢ) ↠ X ⊗_T Ext³_T(X,T).

The dual of the i-th source is Hom_{Rᵢ}(Vᵢ,Vᵢ(qᵢ^{dᵢ})) by Proposition 3.9,
where dᵢ is the largest weight of Aᵢ. It is zero by (3.6). In fact the
first arrow forces the two scalar components of a morphism to agree
and the second gives (1 − qᵢ^{dᵢ}) times their common value equal to
zero. Thus (d) vanishes. Theorem 7.7 supplies self-orthogonality of N
and infinite projective dimension in the application. This argument
needs only the two source rows for the last tensor vanishing. The
overlap still matters in proving the upper bound, and the result alone
does not imply isotropy.

**All degrees.** In characteristic zero, set `A = X ⊗ᴸ_T X*` and
`B = N ⊗ᴸ_L N*`, with `X*` bounded above in cohomology. Tensor (8.5) on
the left with N. The projective Lv contributes zero since Nv = 0,
so `B ≃ (C_X ⊗ᴸ_T X*)[1]`, where C_X = N ⊗ᴸ_L T. Apply `− ⊗ᴸ_T X*`
to (7.10) and shift by one. This gives

    B[2] → B → A[1] → B[3].                                           (e)

The triangle for C_X is obtained by tensoring (7.1) with X and needs
no hypothesis on evaluation of η. The upper bound on X* bounds B above
by truncation. Hence A ≃ 0 iff B ≃ 0. In the forward direction B is
two-periodic and bounded above. The reverse direction follows at once
from (e). If Hⁿ(A) has a highest nonzero degree t, Hⁿ(B) has highest
nonzero degree t−1, with H^{t−1}(B) ≅ H^t(A). Indeed if B has highest
degree s then (e) gives H^{s+1}(A) ≅ H^s(B) and zero cohomology of
A above s+1. This recovers the [earlier top-degree comparison](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md)
in the setting of the handbook. For the family in the book (e) gives
the full isotropy assertion, while (d) suffices to finish a board proof.
