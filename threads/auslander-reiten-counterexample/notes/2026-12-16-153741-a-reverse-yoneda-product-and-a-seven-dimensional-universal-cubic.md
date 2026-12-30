# A reverse Yoneda product and a seven-dimensional universal cubic

Date: 2026-12-16T15:37:41+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

A repeating path for a sphere can be specified entirely by **ordinary Yoneda products of finite modules**. This gives a universal algebra of dimension 2d+1 for paths repeating at each step. For a cubic its dimension is seven. For longer periods there is a criterion in terms of a cycle of factorizations. We give a sufficient chain condition, an obstruction that any failure for a sphere must exhibit and sharp finite examples outside the sphere hypothesis.

Work with finite right modules over a finite-dimensional k-algebra A, with d≥2 and t=d−1. Fix a module X and a nonzero c∈Extᵈ(X,X). Composition is rightmost first with the usual shifts. The term **adjacent class** of a complex with cohomology X at two consecutive multiples of t and zero between means the d-extension from the higher copy of X to the lower one given by the intervening complex. Choose the identifications of the two copies separately when only the line kc matters.

## 1. Cutting at the boundaries

Take triples (U,r,b) of finite modules U and classes

    r ∈ Ext¹(X,U),       b ∈ Extᵗ(U,X),       b r = c.

Allow a step from (U,r,b) to (U′,r′,b′) if r b′=0 in Extᵈ(U′,U). The condition is on the product in the other order. A sequence of n such triples with successive steps exists precisely when there is a bounded complex with cohomology X in degrees 0,t,…,nt and no other cohomology, with all adjacent classes c. One may also prescribe a different cᵢ at each step.

To see this, write Uᵢ for the boundaries in degree it and Zᵢ for the cycles. Use good truncations at the ends, so U₀=0 and Z₀=X. The two sequences at step i are

    0 → Uᵢ → Zᵢ → X → 0,                     class rᵢ,
    0 → Zᵢ₋₁ → F^{(i−1)t} → ⋯ → F^{it−1} → Uᵢ → 0,      class eᵢ.

Push eᵢ to X by the preceding quotient Zᵢ₋₁→X to obtain bᵢ. Then bᵢ rᵢ is the adjacent class, and rᵢ₋₁ bᵢ=0. Conversely this last equality says exactly that bᵢ lifts to eᵢ by the long exact sequence for Zᵢ₋₁. At i=1 simply use e₁=b₁. Choose finite Yoneda representatives and splice the displayed sequences, using Zₙ as the top term. This proves both directions.

In particular, a **cycle of n triples** gives a strictly nt-periodic complex in both directions by the same splicing, taking indices modulo n. It has one X at each multiple of t. Conversely any such periodic complex whose adjacent classes span kc gives a cycle, by cutting at the boundaries and rescaling the bᵢ to normalize the classes. A one-step cycle amounts simply to

    b r = c,                  r b = 0.                                    (1)

For example, (1) holds for any nonzero class obtained as X→W→V[d]→X[d] where X→W and V→X are module maps with zero composite V→W. Factor the middle class at the first syzygy of W. The two outside maps then meet in the reverse product and kill it.

If X is a sphere, meaning Ext*(X,X)=k·1⊕kc, any cycle gives a finite surjection P→A making the inflation of X exceptional. Indeed apply good truncation below degree zero to the periodic complex. The result F is eventually periodic and RHom_A(X,F)=k. To check this last assertion, truncate above mt. The first layer gives the two classes of X. Adding the m-th layer for m≥1 maps its identity in degree mt isomorphically to the previous remaining top class in degree (m−1)t+d=mt+1, by the adjacent class. The new remaining top class is detected on the new layer in degree mt+d. Passing to the limit leaves just the bottom identity, since truncations far above a fixed degree compute maps from X in that degree. Now use the [finite realization of repeating complexes](2026-12-16-145307-a-repeating-complex-gives-a-finite-ordinary-contraction.md). If X is pure boundary with bounded regular dual and the field has a unit of infinite order, the same proof and its regular correction give a finite surjection with X itself an ARC witness of infinite grade. In the sphere case we use the graph on the whole nonzero top line. Rescaling representatives makes the adjacent values c, and choices of the identifications of copies of X never affect the zero tests.

## 2. The universal finite model

For arbitrary X,c as above the following are equivalent.

1. Condition (1) holds.
2. A k-linear exact functor from finite right modules over the following fixed algebra R_d to finite right A-modules takes its marked simple to X and its top class to c, allowing rescaling of that class.
3. The class c comes by a k-linear exact functor from some finite module W of finite projective dimension over a finite-dimensional algebra, with Ext^{2+jt}(W,W)=0 for every j≥2.

Here R_d is the oriented d-cycle 0→1→⋯→d−1→0 with every path of length two zero **except** the path from d−1 through 0 to 1. Denote the simple and projective right modules by Sᵢ,Pᵢ. The basis consists of d idempotents, d arrows and one path of length two. For i<d−1 the radical of Pᵢ is Sᵢ₊₁ and the radical of P_{d−1} is P₀. Thus its global dimension is d, and the resolution of S₀ is

    0 → P₀ → P_{d−1} → ⋯ → P₁ → P₀ → S₀ → 0.                            (2)

The only self-extensions of the marked simple S₀ are k in degrees 0 and d. Pushing out the leftmost P₀ by the quotient to S₀ represents the generator.

For (1)⇒(2) in the list, let 0→U→Z→X→0 represent r. Lift b to e∈Extᵗ(U,Z), possible by r b=0. Choose an exact representative

    0 → Z → E_{d−1} → ⋯ → E₁ → U → 0.

Send P₀ to Z and Pᵢ to Eᵢ for i≥1. Use the arrows from (2), in particular E₁→U→Z, and Z→E_{d−1}. Their composites satisfy all the zero relations because the sequences are exact. The allowed length-two path acts by E₁→Z→E_{d−1}. These data give an R_d–A-bimodule by summing the images of the Pᵢ. Tensor with it sends (2) and all its resolution tails to exact sequences, ending in X for S₀ and the respective cokernels for the other simples. Hence all higher Tor vanish on simples, and on all modules by the composition series. The functor is exact and the pushed-out class is b r. The implication from item 2 to item 3 follows from the global dimension.

For item 3 use the [repeating differential on the copies of a bounded resolution](2026-12-16-145307-a-repeating-complex-gives-a-finite-ordinary-contraction.md#4-producing-the-repeating-complex-for-a-sphere). The construction through the computation of cohomology and adjacent classes only needs the hypotheses on W, without the sphere assumption on X. The relations at distance j≥2 can be solved by the stated Ext vanishings. The complex has finitely many terms at any given degree and in the tail the differential at distance j on copy m is (−1)^{mt}γⱼ. Translation by one copy thus changes all differentials by a single sign (−1)^t. After identifying translated terms with the additional factors (−1)^{it} at cochain degree i, translation is a chain isomorphism. This gives a period of length t on the tail, also for odd t. Every adjacent class is a nonzero multiple of c. Cutting one period proves (1).

Thus even the freedom to start with arbitrary finite projective dimension and the indicated higher vanishings in item 3 gives exactly the one fixed test algebra. For d=3 the only nonzero two-arrow path in it is 2→0→1.

## 3. Closing a segment and a chain condition

Now suppose Extᵈ(X,X)=kc. In any finite or infinite sequence from §1 one can take every Uᵢ indecomposable. Decompose Uᵢ, retain a summand whose component product is nonzero and normalize that product. All the required zero products persist by taking matrix entries.

The following is a useful way of finding a cycle in such a sequence. Suppose i<j and a module map h:Uᵢ→Uⱼ satisfies

    bⱼ h rᵢ ≠ 0.                                                         (3)

Use the new triple (Uⱼ,h rᵢ,bⱼ), normalizing its product. Follow with the triples at i+1,…,j−1, and return to the new triple. The first product to be zero is h rᵢ bᵢ₊₁ and the last one is rⱼ₋₁ bⱼ. For j=i+1 the only required product is h rᵢ bⱼ. This proves the assertion.

Consider the covariant functor on finite modules

    H(U) = im( Ext¹(X,U) → D Extᵗ(U,X) ),            r ↦ (b ↦ b r),

using kc≅k. If there is no cycle, the subfunctors generated by the first i classes r₁,…,rᵢ in H form a strictly increasing chain for as long as the sequence continues. Indeed, on Uⱼ the functional of evaluation at bⱼ kills every image of each earlier class by (3) and is nonzero on rⱼ. In particular if only a finite list of indecomposables occurs in a sequence without such a closing, its length is bounded by the sum of dim H(U) on that list.

For an actual d-sphere there is always an infinite sequence to which the test applies. Take the [canonical fibre](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#the-fibre-complex-before-choosing-an-algebra) for the dual sphere over the opposite algebra and dualize a bounded-above representative with finite terms. Its cohomology is X every t steps from zero on, with all adjacent classes nonzero. Cut the one infinite complex as in §1. Hence **if H is noetherian there is a cycle**, and the finite surjection follows. It is enough that Ext¹(X,−) be noetherian, since H is a quotient. Here noetherian means ascending chains of subfunctors stabilize. The test can also be applied to the dual sphere, by taking opposites for the ordinary contraction and then applying the regular correction on the given side.

Conversely, failure of the repeating path with X layers for a sphere forces an infinite sequence of indecomposables with bᵢ rᵢ=c and

    bⱼ Hom_A(Uᵢ,Uⱼ) rᵢ = 0    for every i<j.

Each isomorphism type can occur only finitely many times. The assertions concern this particular repeating realization. Even failure of the cycle test would leave open finite covers using other types of complexes.

## 4. Arbitrarily long finite paths that cannot close

Fix h≥4 and put l=h−1. Let A be the oriented h-cycle with all paths of length l zero. Let X be the simple at zero. Its positive self-extensions occur exactly in degrees 3 and 0 modulo 2h, each one-dimensional. Indeed its even syzygy at 2m is the simple at ml and its odd syzygy at 2m+1 has length l−1 with top ml+1, indices modulo h. Thus X is rigid, the cubic c has square zero, and the next self-extension after it is in degree 2h.

The maximum number of consecutive nonzero cubic attachments in §1 is exactly l−1. In particular there is no cycle. To see the bound forget the vertex labels, letting x act by the sum of the arrows, to get modules over R=k[x]/xˡ. This is exact, takes vertex projectives to R and preserves the nonzero cubic on X. Indeed the projective resolution becomes the resolution of k alternating x and x^{l−1}, and the map at step three to the simple still reads the top.

Over R take each intermediate module indecomposable by §3. It is Jᵤ=k[x]/xᵘ with 1≤u<l by the nilpotent Jordan form, since a projective cannot contribute. Up to scalar the two nonzero factors are

    rᵤ : Ωk=xR→Jᵤ,     x↦1,            bᵤ : Ω²Jᵤ=x^{l−u}R→k,   x^{l−u}↦1.

These span the respective Ext groups by the resolutions, and Ω²rᵤ takes x to x^{l−u}, so bᵤ rᵤ is nonzero. In the reverse direction

    rᵤ bᵥ : Ω³Jᵥ=xᵛR→Jᵤ,             xᵛ ↦ x^{v−1}.

Indeed a lift of bᵥ at the projective covers sends 1 to 1. No nonzero map of this form extends from the ambient R, since any such extension would send xᵛ to xᵛJᵤ, and the specified nonzero value lies outside it. The step condition is therefore exactly u<v. This bounds the length by l−1.

To attain the bound already on the quiver, place each Jᵤ with top at vertex 1 and the subsequent basis vectors at the successive vertices. The displayed rᵤ preserves the vertices and Ω²Jᵤ has top at 1+l=0 modulo h, so bᵤ preserves them too. The lifts in the calculation respect vertex labels by the paths in the projective resolutions. In particular the consecutive reverse products are zero as actual syzygy maps, and all forward products are nonzero. Use u=1,2,…,l−1.

This is why c²=0 and even an arbitrarily long subsequent gap do not suffice. The later self-extensions in these examples are essential to the scope of the statement. They are not spheres. Their scalar simples actually have ordinary contractions by the [injective copresentation criterion](2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md#an-ordinary-finite-realization-from-a-two-extension).

## Canonical implications

For ARC-Q03(1), the ordinary path with one X every d−1 steps and nonzero adjacent classes has an eventually periodic representative exactly under the cycle condition. The single-period case is equivalent to the exact image of the marked simple of R_d with preservation of the top class. The noetherian test gives a sufficient condition for the period to exist. We do not know whether every pure-boundary cubic admits such a cycle or, more generally, a finite contraction.
