# The little finitistic dimension of stable Auslander algebras of Nakayama algebras

Date: 2026-12-31T20:17:09+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Let A be a basic connected split nonsemisimple Nakayama algebra over any field. Use finite right modules. Let G contain each indecomposable once and put B=End(G) modulo maps factoring through projectives. Write findim for the supremum of finite projective dimensions in finite modules, and fG for the supremum of finite injective dimensions of nonzero projectives in the convention of [Claim 3](../CLAIMS.md#3-gorenstein-symmetry-and-dimension-classification-for-stable-auslander-algebras).

**Theorem.** The little finitistic dimensions of B and its opposite agree. For A of finite global dimension they equal gl.dim B as computed by the projective injective dimensions in Claims 2–4. If gl.dim A is infinite, let f=findim A. Extend the right projective lengths cᵢ periodically to ℤ and write γ(i)=i+cᵢ. On the stabilized image of γ it advances by r places in the inherited order. Here r≥2. The common value is

    3f       if f is even,
    3f+1     if f is odd and r=2,
    3f+2     if f is odd and r≥3.

Thus the difference from fG(B) is exactly one in the last case and zero otherwise. In particular the previously unverified assertion findim B=findim Bᵒᵖ=5 for coKupisch [4,4,4,3] holds over every field.

The example is in Giatagantzidis–Hartung–Jain–Marczinzik–Rubey–Schmitz, [arXiv:2611.14057v1](https://arxiv.org/abs/2611.14057v1), `main.tex` lines 1437–1444. They attribute the values five to a QPA enumeration. We give an argument independent of representation type of B. Source inputs throughout retain their scope in the [November audit](2026-11-11-230937-stable-auslander-gorenstein-paper-audit.md).

## Image and height

Assume gl.dim A=∞, so A is cyclic. Write E=γʰ(ℤ) for the stabilized image, h minimal, and list E as …<e₀<e₁<… . It is periodic. Its increasing bijection γ has γ(eᵢ)=eᵢ₊ᵣ for a fixed integer r. The [simple endpoint test](2026-12-31-201247-counting-cyclic-nakayama-algebras-of-finite-global-dimension.md#circular-words-and-the-end-of-pruning) gives r≥2. Every integer enters E within h steps. A vertex has height h for h≥1 exactly when it is still outside E after h−1 steps. The doubly infinite paths are precisely the r orbits on E. The floor through a point t of E consists of x with γʰ(x)=γʰ(t). Indeed equality of two later images can be cancelled on E.

The opposite has the same r. For clarity let g be the right adjoint of γ on ℤ. Its h-th image consists of the last points bᵢ of the fibers (γʰ)⁻¹(eᵢ). Since γ(x)≤bᵢ iff γ(γʰ(x))≤eᵢ, one has g(bᵢ)=bᵢ₋ᵣ. And g(j)=j−dⱼ for the right injective lengths dⱼ by the interval description. Thus g has r components as well. The opposite resolution map is obtained by reversing that order.

We use the following precise consequences of the source, including its passage to the opposite (lines 496–527, 1138–1200, 1328–1431, 1706–1727 and 1750–1812).

- f is the same for A and Aᵒᵖ. For h≥1 it is 2h if some height-h x lies strictly **before** the point t of E on its floor, and 2h−1 otherwise. This is the source's coresolution formula applied to Aᵒᵖ. Its coresolution function is γ with the integer order reversed, so a right vertex there is x<t here. For h=0 the algebra is self-injective and f=0.
- Bᵒᵖ is isomorphic to the stable Auslander algebra of Aᵒᵖ, via transpose. By [Claim 3](../CLAIMS.md), fG(B)=fG(Bᵒᵖ) equals 3f for even f and 3f+1 for odd f. This is a lower bound on both little finitistic dimensions by k-duality.
- For r=2 the cited Gorenstein criterion gives finite regular injective dimensions on both sides of B. In this case findim B=fG(B) by the usual finite-projective-dimension test against B. Indeed the last nonzero differential in a finite minimal projective resolution cannot induce a surjection onto the dual of its nonzero last term, since surjectivity would split that differential. Thus finite pd is bounded by the right regular injective dimension. Duality supplies the opposite bound from fG(Bᵒᵖ).

It remains to prove the upper bounds 6h and, for odd f, 6h−1, and to attain the latter when r≥3.

## Projective resolutions by triples

Write H(U)=Hom(G,U) modulo maps through projectives. The functor H identifies the stable module category with the projectives of B by additive Yoneda. For an arbitrary B-module take a projective presentation induced by Y→Z. Add a projective cover of Z to Y to make this an actual epimorphism, and denote its kernel by X. A projective resolution has terms in degrees 3s, 3s+1, 3s+2 given by

    H(ΩˢZ),      H(ΩˢY),      H(ΩˢX),

and the two maps within each triple come from the corresponding syzygies of the given maps, up to sign. This resolution need not be minimal.

Here is the exactness argument. For a short exact sequence X→Y→Z, the stable representables are exact at H(Y), since a composition to Z factoring through a projective can be subtracted off using a lift to Y. Pull back along P_Z→Z. The pullback is X⊕P_Z and gives the rotated sequence ΩZ→X⊕P_Z→Y. Thus the last map is the preceding inclusion modulo projectives. Iterating gives all terms. For the maps, take a lift t:P_Z→Y. The new first map is the restriction of t to ΩZ into X, up to sign. On rotating again, lift the cover of Y to X⊕P_Z using any lift of Y→Z between covers as second component. Its restriction gives Ω(Y→Z) up to sign. Applying this to successive rotations gives the two maps in every triple. Projective summands added to covers vanish under H.

The minimal resolution is a termwise summand of this resolution, by splitting contractible summands using projective covers. Consequently if the finite projective dimension is D>0, a nonzero indecomposable summand of the term in degree D has a radical monomorphism into the term in degree D−1 (after choosing summands appropriately). Conversely a summand surviving in the complex modulo the radical detects nonzero Tor with B/rad B in its degree.

## Obstructing the last monomorphism

Use half-open intervals [a,b) with a<b<γ(a) for nonprojective indecomposables, up to simultaneous translation by the rank. For a map from [a,b) to [u,v) use all translates of the target. A basis modulo projectives consists of the layer maps with

    u ≤ a < v ≤ b < γ(u).                                      (1)

Indeed a choice of a layer for the top determines the map. The left inequalities express existence and annihilation by the source relation. It factors through the target's cover exactly when b≥γ(u), by lifting to the same layer of that cover. A factorization through any projective lifts to this cover. These descriptions work on linear combinations because different layers of a fixed endpoint label are linearly independent.

The syzygy is [b,γ(a)), and each second syzygy applies γ to both endpoints, as long as the interval survives. Hence in degrees ≥6h both endpoints belong to E, and in degree 6h−1 for h≥1 the end belongs to E and the start belongs to γʰ⁻¹(ℤ).

Let [a,b) have both endpoints in E. Denote by c the predecessor of b in E and by d the predecessor of γ(a) in E. Then a≤c<b≤d<γ(a). There is a nonzero stable map

    [c,d) → [a,b)

by (1). It is killed by **every** radical map to an interval with both endpoints in E. For an individual layer in (1), either v<b, so v≤c and the composite is zero, or u<a, so γ(u)≤d and the composite factors through a projective if nonzero. The remaining possibility u=a and v=b is the identity layer and has coefficient zero in a radical map. Thus a radical monomorphism out of H([a,b)) into a sum of such projectives is impossible. Indeed the nonzero test map is seen by H. This excludes D>6h.

Now suppose f is odd. The argument still works for v in E and u in γʰ⁻¹(ℤ). For u<a one needs only γ(u)<γ(a). Equality would give u=γʰ⁻¹(x) outside E by injectivity on E, with x of height h. Take t in E with γʰ⁻¹(t)=a. Then x<t and γʰ(x)=γʰ(t), contradicting the odd case of the height formula. This excludes D=6h. In particular the argument includes all h=0 cases by the first bound.

## Attaining the odd bound for r≥3

Take f odd and r≥3. There exists u in γʰ⁻¹(ℤ) outside E. Its image is γ(eᵢ) for a unique eᵢ. The previous odd-case argument shows that u>eᵢ, and monotonicity gives u<eᵢ₊₁. Choose i and u with u the first such point after eᵢ in the image. Take j minimal with γʰ⁻¹(j)=u. Then

    γʰ⁻¹(j−1)=eᵢ,             γʰ(j−1)=γʰ(j)=eᵢ₊ᵣ.

Take p minimal with γʰ(p)=eᵢ₊₂, so γʰ(p−1)=eᵢ₊₁. We have p<j−1 since r≥3 and γ(p−1)>j since γʰ(p−1)>u. The following ordinary interval sequence therefore exists, with all terms nonprojective:

    0 → X=[p,j) → Y=[p−1,j) ⊕ [p,j−1) → Z=[p−1,j−1) → 0.

The maps are inclusion and quotient, with one minus sign. Exactness follows on the layers. Consider the B-module presented by H(Y)→H(Z).

After 2h syzygies the maps X→[p,j−1) and [p−1,j)→Z are isomorphisms in the stable category. Indeed the indicated pairs of endpoints have the same γʰ-images, and the resulting intervals are respectively [eᵢ₊₂,eᵢ₊ᵣ) and [eᵢ₊₁,eᵢ₊ᵣ), both nonzero and nonprojective. The induced maps are the identity layers up to sign. To check this last point, lifting a layer in (1) between the two projective covers sends the generator to layer a−u, and its restriction sends the syzygy generator to layer b−v. Two restrictions thus give the layer for the γ-images. A lost map at an earlier step would require either an empty or projective interval or a failed strict inequality in (1) at that step. Such failure persists to the indicated endpoint comparison by monotonicity. Equivalently one can apply the two layer formulas to each of the quotient maps with equal starting point.

The two isomorphisms persist under further syzygies. Every triple from degree 6h onwards is therefore split exact, since the map onto the right-hand term is an isomorphism on the first middle summand, and the map from the left-hand term has isomorphic projection to the other. The composition is zero. The incoming differential at the preceding term from degree 6h is zero by surjectivity onto that degree, so the resolution truncates at 6h−1.

In that last degree the projective is indexed by [u,eᵢ₊₂). It is nonzero since u<eᵢ₊₂<γ(u). The preceding middle summands have intervals [u,eᵢ₊₁) and [eᵢ,eᵢ₊₂). The first has different length and the second has top in E, whereas u lies outside the periodic set E. Neither is isomorphic to the last term. The outgoing map is radical, so the last term survives and D=6h−1.

This completes the common formula. For the specific coKupisch [4,4,4,3], the right projective lengths are [3,4,4,4] by the path-length test (source lines 398–414). The image of γ is exactly the integers not congruent to 0 modulo four. They are all shifted by four. Thus r=3 and h=1. The omitted vertices lie after the point on their floor, giving f=1 and hence findim B=findim Bᵒᵖ=5. The same proof works with n≥4, one projective length n−1 and all other lengths n.

## Canonical consequence

The audit's withheld numerical statement is proved without enumeration. More generally the computed difference between the finitistic Gorenstein dimension and the ordinary little finitistic dimension is always zero or one in this class. This is a statement about these stable Auslander algebras, without any restriction on representation type of B itself.
