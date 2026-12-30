# Twisted translation, a Wang sequence and the return of ordinary digits at roots of unity

Date: 2026-12-16T13:53:31+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

## 1. The two behaviours

Let T be a finite-dimensional algebra over a field, σ an automorphism and X a nonzero finite left module with X^σ≅X. Use the coefficient T ε with εa=σ(a) ε and |ε|=1−t for t≥1. Take a class

    η∈HH^{t+1}(T,T_σ),           σ·η=λ η,              λ∈k^×,

where σ acts by σ on output coefficients and σ⁻¹ on the inputs. The eigencondition is on the **class**. For η=0 one may take λ=1. Use the square-zero stage A=T⊕T ε with μ_{t+1} given by a normalized representative of η times ε. For t=1 this means the ordinary extension with multiplication defect η. Write

    O=REnd_T(X),         P=REnd_A(X) on the inflation,        Q=(−1)^t λ.

These are also the two endomorphism algebras for an ordinary quotient whose derived quotient has just T in degree zero and T_σ in degree 1−t with the given transferred class, for t≥2, as in [the regular calculation](2026-12-16-134854-no-syzygy-of-an-inflation-along-the-regular-periodic-quotient-can-witness-arc-in-positive-characteristic.md#1-the-two-pieces-of-the-derived-quotient).

* If every [n]_Q=1+⋯+Q^{n−1} is nonzero (n≥1), there is a Wang triangle O→P→P[−t]→O[1] on complexes. In particular P has no positive cohomology exactly when H*(O) consists of End_T(X) in degree zero and one copy of it in degree t+1, generated there as a left module by the characteristic value of η using the specified twist identification.
* In characteristic p>0 if Q has finite order h, H*(P) is unbounded. No syzygy of the ordinary inflation is an ARC witness. More precisely let m be the geometric Loewy length of T. For every a≥0 with p^a≥max(2,dimₖ X) there exists j with

      th p^a ≤ j ≤ 3(th+1)(p^{2m}−1)p^a+1,          Hʲ(P) ≠ 0.           (1)

Thus the obstruction at roots of unity applies regardless of the original self-Ext. In particular it includes this eigenclass setting over algebraic extensions of finite fields. It is stronger in the number of allowed cohomology groups than the [two-row calculation for twisted spheres](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md), and uses the stated lift hypothesis. We do not assume that every twisted Hochschild class is an eigenclass, or that every module is fixed by the twist.

## 2. A skew polynomial translation on cochains

Let π:T→Endₖ(X) denote the action, and choose g with g π(a) g⁻¹=π(σ(a)). In unreduced bar cochains put

    W=(A[1])^∨,        P=Endₖ(X) ⊗ Tₖ(W)

as a graded algebra. As in [the bar description](2026-12-16-134854-no-syzygy-of-an-inflation-along-the-regular-periodic-quotient-can-witness-arc-in-positive-characteristic.md#2-translation-in-both-parities) the differential on the tensor factor is dual to the suspended bar operations, with an additional graded commutator with the representation element encoding the endpoint actions. Denote the T-dual letters by W₀ and the ε-dual letters by W₁, of degrees 1,t respectively.

There is a dg automorphism α of P acting by conjugation by g on matrices and on W by dualizing the following A∞ automorphism of A. Its linear part is

    a ↦ σ⁻¹(a),             b ε ↦ λ σ⁻¹(b) ε.

It may have a correction with t inputs from T and output in T ε. For t=1 this correction is added to the linear part. Indeed the only defect of the displayed substitution is the difference between λ σ⁻¹η(a₁,…,a_{t+1}) and η(σ⁻¹a₁,…,σ⁻¹a_{t+1}). After applying σ on coefficients this is a Hochschild coboundary by the hypothesis. The morphism equation for the correction is precisely this coboundary equation up to sign, since products with two ε vanish and η and the correction vanish on inputs in T ε. Thus a normalized primitive with the appropriate sign supplies the correction. The map is invertible by triangularity, and on dualizing, the only extra terms send W₁ to words on W₀. The representation element is fixed after conjugation by g, so α preserves the full differential.

Use a variable u of degree t, with zero differential, in the skew polynomial ring with

    u f = (−1)^{t|f|} α(f) u            (f∈P homogeneous).

There is a dg algebra map ρ:P→P[u;α] fixing matrices and sending each w∈W to

    w + w(sε) g⁻¹ u.                                                   (2)

Indeed g⁻¹u commutes with matrices and the substitution commutes with the representation commutator since u graded commutes with the representation element. For the internal bar differential only binary products containing a single ε contribute a possible defect. With b₂(sa,sb)=(−1)^|a| s(ab), up to overall sign, the coefficient in question at an input a∈T is proportional to

    (−1)^t b₂(sε,s σ⁻¹(a)) + b₂(sa,sε) = 0.

Moving the inserted variable past the degree-one letter accounts for (−1)^t and σ⁻¹. The signs from graded dual evaluation agree for the two orders. Higher operations and the multiplication defect at t=1 only add W₀ words, hence create no further terms. This proves (2).

On P[u;α] extend α by α(u)=λu. Then ρ intertwines α with this extension by (2), including the W₀ correction words. Multiple translations therefore act in rings with u_j u_i=Q u_i u_j for j>i, each variable acting by the displayed skew rule on P. Two successive translations on P give substitution by the sum of the two variables, as is seen on the generators. Equivalently, as complexes we have a coaction by the coalgebra H_Q with basis uⁿ and coproduct

    Δuⁿ = Σ_{i=0}^n {n choose i}_Q uⁱ ⊗ u^{n−i}.

The Gaussian binomial is defined by expansion with the displayed commutation rule, which also proves coassociativity using three variables. We require no commutative Hopf algebra on this vector space.

The skew polynomial rings in r variables form the cosimplicial algebra for the normalized cobar. The cofaces translate the coefficient at the beginning, split a variable by addition in the middle, or include an unused last variable. Codegeneracies set a variable to zero. Each is an algebra map by the commutation relations and the intertwining property. In particular the Alexander–Whitney cup product is available. We claim

    O ≃ Cobar(P,H_Q,k).                                               (3)

Use the weight filtration of [the untwisted case](2026-12-16-134854-no-syzygy-of-an-inflation-along-the-regular-periodic-quotient-can-witness-arc-in-positive-characteristic.md#2-translation-in-both-parities), counting W₁ letters and total powers of the u_i. The correction in α lowers weight. On the weight-graded calculation A has split binary product. The cohomology of its marked bar in weight r is Ext*_T(X,X) shifted up by rt, with the r-th power of the cochain

    U(b ε)=π(b) g

representing the generator over the original Ext. Indeed this cochain identifies the first coefficient tensored over T with X with X itself. The coefficient is invertible and projective on both sides. In weight r the intervening strings of T-inputs resolve the r balanced tensors, leaving the original derived Hom with source (T_σ)^{⊗_T r}⊗_T X. This follows by taking the ordinary two-sided bar at each string, with the outer T inputs computing derived Hom. The cut product applies the r identifications in succession, giving the asserted generator in every weight. On this page α(U)=λU and ρ(U)=U+u. Thus the powers with inflated coefficients placed on the left give the regular cofree coaction. The counit contraction of its cobar and finite filtrations in each degree give (3), including multiplication by the map from invariant cochains.

## 3. When no quantum integer vanishes

Rescale uⁿ by dividing by the product [1]_Q⋯[n]_Q. The resulting coalgebra has coproduct given by all cuts with coefficient one. Its truncated words give a cofree resolution of the trivial left comodule of length one, by the map deleting the last letter (sending the empty word to zero). Thus (3) is the fibre of P→P[−t] given by extracting one letter, with the shift sign if necessary. This proves the triangle, with the first map inflation.

Equivalently, the actual degree-zero cycles V=End_T(X) inside P carry trivial coaction. The induced map on cobars from V has source cohomology V and V raised by t+1, by this resolution. It is an equivalence exactly when V→P is one. Indeed on any nonzero bounded-below cone the first cohomology survives in cobar length zero by positivity of the letters. The length-one class of u maps to the characteristic class of η up to the uniform sign, since before passing to the weight page the only internal differential of U is the characteristic cochain and its reduced coaction is u. Multiplication on the left by V gives the test in §1.

## 4. A finite order brings back the additive direction

Suppose now char k=p and Q has order h. For h>1 the intermediate Gaussian coefficients vanish in Δu^h by the product formula with nonzero denominators below h (equivalently the Gaussian recursion). For h=1 use u itself. In the skew variables u₁^h,u₂^h are commuting, and commute also with both original variables. Hence expanding the exponent hr+s with 0≤s<h shows that H_Q as a coalgebra is the tensor of the block below h and the ordinary binomial coalgebra on u^h. This works in either parity of th. Apply the argument of [the recurrence theorem](2026-12-16-134641-positive-self-extensions-recur-after-an-exterior-hochschild-deformation-in-characteristic-p.md) to the 2m digits starting at a of this second coalgebra. We give the changes to that proof.

First pass to an algebraic closure. Write d=th, W=(p^{2m}−1)p^a. The block coalgebra A′ consists of powers u^{hi} with i on the chosen digits, of weights i and degrees di. All other exponents are killed by the coalgebra projection. As before assume a gap from d p^a through 3(d+1)W+1 and take the low subcomodule through degree d p^a−1. The algebra C of block words with scalar coefficient embeds in the cobar since the product there is concatenation with the totalization signs. There is a C-bimodule retraction on the low subcomodule cobar. In the proof with ordinary variables there are now two additional effects from moving a block past a coefficient.

* A positive coaction exponent of the low coefficient is strictly less than h p^a. Added to a multiple of h p^a it is killed by the block projection. This is independent of all scalar commutation factors.
* At exponent zero the selected coefficient functional must be invariant under α^{h p^a} on matrices. Indeed the total exponent of the first block word is a multiple of h p^a. Such a functional taking 1 to 1 exists since g^{h p^a} is diagonalizable over the algebraic closure. A p^a-th power kills all nontrivial Jordan parts for p^a≥dim X. In a diagonalizing basis take one diagonal entry. It is applied only in degree zero so no extra degree sign survives.

The retraction is thus compatible with both actions. As before we obtain C→O→C₀ in the derived category of C-bimodules with composite the truncation at weight 3W.

For clarity on parity, use the following conventions for the resolution F=A′⊗C in §3 of the recurrence theorem. For homogeneous letters use

    d_C[b] = −Σ (−1)^|b₁| [b₁][b₂],
    d_F(b⊗w) = Σ (−1)^|b₁| b₁⊗[b₂]w + (−1)^|b| b⊗d_C w.

The first sum uses the reduced coproduct, the second omits degree zero on its right. These are the cobar suspension signs, obtainable by moving the one-degree shifts through the preceding internal letters. The same contraction ε(b)u⊗w on b⊗[u]w works by cancellation. The first-factor coproduct action of the graded dual, with the graded opposite if needed, still gives a quasi-isomorphism into End_C(F) by composing with the augmentation. The dual of the block is commutative as an **ungraded** ring, with digit exponents less than p. In fact graded dual signs give only the symmetric factor (−1)^{d²ij} on weights i,j, removable by rescaling weight i by (−1)^{d² i(i−1)/2}. Call the digit operators x_i,y_i in pairs.

When d is even use x_i−t_i y_i as before. For d odd all selected operator degrees are even at p=2 since a≥1. At odd p and odd d use instead

    x_i²−t_i y_i².

These are even commuting operators. Each derivative is nonzero in the endomorphisms of the corresponding two-cell complex, since y_i² is outside this ideal. To see it after a field extension send x_i to √t_i times y_i in the truncated polynomial ring on y_i. The tensor of the m classes is still nonzero. As each power used is at most p−1, the weight loss on either side in the matrix contraction is at most W. The rest of the finite weight proof applies unchanged and gives (1). The final syzygy assertion follows by the same dimension shifting as for the regular coefficient.
