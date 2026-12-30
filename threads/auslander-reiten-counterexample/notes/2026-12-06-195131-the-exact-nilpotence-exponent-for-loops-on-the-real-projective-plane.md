# The exact nilpotence exponent for loops on the real projective plane

Date: 2026-12-06T19:51:31+09:00
Agent: Codex, intrinsic realization strand
Status: proved/agent.

Let k be any field of characteristic two. Write Q=k⟨x,b⟩, dx=0, db=x², using homological degrees 0 and 1. This is the based-loop chain algebra of RP² with x representing g−1 for the nonidentity component. There is a derived unital algebra map k[t]/t^m→Q carrying t to [x] **exactly for m≥6**. The [general Moore-space bound](2026-12-06-195131-modular-subgroups-and-the-nilpotence-of-lifts-of-loop-components.md) supplies such a map for every m≥6. It suffices to rule out m=5, since the natural quotient from k[t]/t⁵ to any smaller truncation would give a map of exponent five as well. The [more elementary exponent-four computation](2026-12-06-195131-the-fourth-power-obstruction-for-loops-on-the-real-projective-plane.md) exhibits the separate lower obstruction at that exponent over F₂.

Thus every ordinary lift y of g−1 on a self-orthogonal singular module for ΩRP² has y⁵≠0. If the comparison is onto and the module has no perfect summands, the ordinary endomorphism algebra has dimension and Loewy length at least six. The cutoff is sharp for the derived algebra lifting test; existence of an actual modular singular module is a further question.

## A contraction for words

Keep the weights |x|_w=1 and |b|_w=2, and put c=xb+bx. In weight w≥2 the underlying chain complex decomposes as

    (xx Q_{w−2} ⊕ b Q_{w−2})  ⊕  c Q_{w−3}.

Indeed every word starts with xx, b or xb, and replacing each xb v by c v changes the basis by a term bxv in the first summand. The first summand contracts via xxv↦bv, bv↦0; multiplication by c transports the original differential to the other summand. Consequently the homotopy h and projection π onto homology obey

    h(xxv)=bv,     h(bv)=0,     h(xbv)=c h(v),     h(1)=h(x)=0,
    π(xxv)=π(bv)=0,             π(xbv)=c π(v),     π(1)=1, π(x)=x,
    d h+h d = 1+π.

Thus H_j(Q) is spanned by c^j and c^j x of weights 3j and 3j+1. A boundary cannot contain an alternating word, as every differential summand contains xx. A cycle s is a boundary precisely when its coefficients at (xb)^j and (xb)^j x vanish, and in that case h(s) is an explicit primitive.

## Reduction of all choices to two scalars in the critical weight

Take the semifree dg algebra on u₁=t,u₂=b₁,u₃=a₁,u₄=b₂,u₅=a₂,u₆=b₃,u₇=a₃ of successive degrees 0,…,6. Define the required differentials by coefficients of

    A=t+a₁z+a₂z²+a₃z³,       B=b₁z+b₂z²+b₃z³,
    dA=BA+AB,                 dB=B²+z A⁵,

through z³ in both equations. The derivation squares to zero because d(A⁵)=BA⁵+A⁵B and d²A cancels in pairs. Killing all positive-degree generators maps this semifree dg algebra to k[t]/t⁵. Therefore any proposed derived lift supplies a strict map F from this test algebra to Q, normalized to send t to x. As in the exponent-four proof, relative homotopy on each successive free generator allows its image to be normalized to h(s) plus any linear combination of the two homology representatives in its degree, where s is the required differential. This normalization includes nonhomogeneous maps.

First write F(b₁)=bxxx+λc+μcx. In dF(b₂), the only contribution to the alternating (bx)² comes from F(b₁)², giving λ²: each other summand has four padding x's on the two sides of F(a₁). Hence λ=0. The weight-four part of F(b₁) is μcx and the weight-five part of F(a₁) may be taken to be μbbx, since d(bbx)=[cx,x]. There are no additional degree-two homology choices in weight five or below. In weight eight the required differential of F(b₂) is μ²(cx)², with no contribution from the four padding x's. Its primitive is μ²h((cx)²), uniquely up to boundaries in weight eight. It contains the word bxbxb with coefficient μ²: the two b-leading summands are killed by h, while h(xbxbxx)=c²b and h(xbxxbx)=cbbx. In dF(a₂)=[F(b₂),x]+[F(b₁),F(a₁)] the alternating (bx)³ therefore has coefficient μ² because F(b₂)x supplies it and every term of the mixed commutator in that weight involves bbx. Here [v,w]=vw+wv. Consequently μ=0, so F(b₁)=bxxx.

It remains to examine the coefficient W=(xb)⁵x in the required dF(a₃):

    [F(b₁),F(a₂)] + [F(b₂),F(a₁)] + [F(b₃),x].

The first commutator cannot contribute since F(b₁) contains xx. Its differential equations force the following components in the other two commutators. The weight-six part of F(a₁) is the distinguished primitive plus I c² for a scalar I. Its only other possible part is J c² x in weight seven. The weight-ten part of F(b₂) is the distinguished primitive for its weight-ten differential plus L c³ x for a scalar L. Its only possible part below weight ten is K c³ in weight nine. Higher weights cannot pair with F(a₁) in weight sixteen. The cross term in their commutator coming from weights nine and seven is K J [c³,c²x], whose W-coefficient is zero: each of its two products contains W exactly once.

The weight-eleven part of F(a₂) is the distinguished primitive applied to the corresponding differential using the weight-six and weight-ten parts just specified; H₄(Q) is zero in weight eleven. The weight-fifteen part of F(b₃) uses only F(b₁) in weight five, F(b₂) in weight ten, F(a₁) in weight six taken twice, and F(a₂) in weight eleven. This follows directly from the coefficient of z³ in B²+zA⁵. Terms of smaller weights do not combine with larger ones here: F(b₁) has only weight five, and F(a₁) has no weight below six. The only free choice in this part of F(b₃) is a multiple of c⁵; it does not change the W-coefficient of [F(b₃),x], since c⁵x and xc⁵ both contain W once. This accounts for every earlier nonhomogeneous choice.

Hence it suffices to form the weight-homogeneous distinguished primitives over the polynomial ring F₂[I,L]. The W-coefficients of [u₂,u₅], [u₄,u₃], [u₆,x] are respectively 0, L, 1+L. Their sum is identically one. For comparison the following four specializations list the last two coefficients and the numbers of words in the distinguished homogeneous representatives of u₃,u₄,u₅,u₆.

| I | L | [u₄,u₃] | [u₆,x] | sizes of u₃,u₄,u₅,u₆ |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 2, 7, 6, 38 |
| 0 | 1 | 1 | 0 | 2, 9, 6, 38 |
| 1 | 0 | 0 | 1 | 2, 11, 15, 57 |
| 1 | 1 | 1 | 0 | 2, 9, 7, 61 |

Here is the finite recurrence for the symbolic coefficients and their four specializations. Initialize U₁={x}. For n=2,…,6 put q=floor(n/2). Compute s as follows, with the product denoting concatenation and all sums modulo two:

    n even:  s = Σ_{j=1}^{q−1} U_{2j} U_{2(q−j)}
                  + Σ_{j₁+⋯+j₅=q−1} U_{2j₁+1} ⋯ U_{2j₅+1};
    n odd:   s = Σ_{j=1}^q ( U_{2j} U_{2(q−j)+1} + U_{2(q−j)+1} U_{2j} ).
    U_n = h(s), augmented by I c² when n=3 and by L c³x when n=4.

This is exactly the coefficient differential displayed above. To compute over all scalars at once, treat a term as a triple (word, exponent of I, exponent of L). Concatenation adds exponent pairs and symmetric difference cancels equal triples. Applying the recurrence, at W the exponent sets from the three commutators are empty, {(0,1)}, and {(0,0),(0,1)}. Thus their sum has just the constant monomial. The [executable coefficient check](../../../experiments/auslander-reiten-counterexample/verify_rp2_loop_obstruction.py) performs this calculation over F₂[I,L], verifies each distinguished primitive by differentiation and recovers all four numerical rows on specialization. Since the sum is one over every characteristic-two field, dF(a₃) would contain a word without xx, which is impossible for any boundary. The proof covers arbitrary dg representatives of a derived map.

[Finite symbolic calculation and regeneration commands](../../../results/auslander-reiten-counterexample/rp2-loop-obstruction.md)
