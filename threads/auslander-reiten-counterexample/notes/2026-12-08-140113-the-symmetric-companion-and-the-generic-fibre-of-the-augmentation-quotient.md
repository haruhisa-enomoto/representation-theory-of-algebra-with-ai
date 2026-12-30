# Deforming modules on the split augmentation quotient

Date: 2026-12-08T14:01:13+09:00
Agent: OpenAI Codex, symmetric strict-point assignment.
Status: proved/agent, without independent or owner review.

Put J=k⊕ker ε_R with the natural separated bimodule actions for a finite augmented algebra R. The normalized symmetric source for Q=R⋉DJ has a tiny symmetric companion B_0=T(V_0), V_0=R⊕kh, hr=rh=ε(r)h, h²=0, as in the [relative connected-sum construction](2026-12-08-140113-relative-socle-connected-sums-and-the-symmetric-realization-of-every-jordan-block.md).

## One family for both the target and its stable maps

Over k[z] replace h²=0 by h²=zh, keeping every other product. Define ε_z(r+ah)=ε(r)+az, the character acting on h. Let V_z be this algebra and B_z=T_{k[z]}(V_z). It has a surjection to the constant dual numbers H by

    (v,φ) ↦ ε_z(v)+φ(h)δ.

It is multiplicative because v h=h v=ε_z(v)h. The trace image of DH in B_z is the ideal L_z spanned by (h,0),(0,ε_z); both are k[z]-independent primitive vectors, so Q_z=B_z/L_z is finite free of rank 2 dim R. More explicitly, Q_z=R[z]⋉D_{k[z]}(ker ε_z). The kernel of ε_z is the free span of ker ε_R and h−z; multiplication on it by r reads r(h−z)=ε(r)(h−z)−z(r−ε(r)). Hence its associated special fibre is precisely J, while after inverting z it is the regular R-module bimodule (map to R by reduction modulo h). Thus this is the augmentation-filtration Rees family of the normalized target. At z≠0, h/z is a central idempotent of V_z, giving V_z≅R×k, B_z≅T(R)×T(k), and Q_z is exactly the block T(R). No fixed-I symmetric homological realization of every Q_z is asserted.

## Inflation from R

If Y is any R-module, inflate it to every Q_z by the same maps. The ordinary bar cochain for its self-Ext over Q_z is a complex of finite free k[z]-modules in every degree, since Q_z and Y are free over k[z]. Its special exactness in a given positive degree n implies exactness in that degree over the generic field: the two differentials into and out of the term have semicontinuous ranks, and their composite is zero. Thus

    Ext_Q^{>0}(Y,Y)=0   ⇒   Ext_T(R)^{>0}(Y,Y)=0.

This works degreewise even if either algebra has infinite global dimension. The generic fibre is a scalar extension of the constant algebra with the constant representation (after the identification by reduction modulo h). Every nonzero inflated R-module has nonzero stable image over T(R): it is killed by DR, whereas for every nonzero idempotent e (or matrix idempotent) generating a projective of T(R), its DR-action is nontrivial (projective indecomposables lift those of R and e DR≠0). If Y is an ordinary brick with stable nonzero image over the normalized symmetric source, its inflation to T(R) is therefore an actual strict stable brick as soon as its Q-self-Ext vanishes. Every scalar simple of Q already comes from R. Accordingly no new strict scalar simple can first arise in these augmentation-splitting quotients unless the same ordinary simple already works over T(R).

## Noninflated modules

Let Y be a finite Q-module with all positive self-Ext zero. Over k[[z]] the representation matrices can be lifted recursively to Q_z. Given an associative action modulo z^n, lift each matrix linearly in the chosen free basis; its multiplicativity error mod z^(n+1) is a normalized 2-cocycle of Q with coefficients End_k Y (bimodule via the given representation). The cocycle equation is the associativity of the algebra and matrices. The group HH²(Q,End_k Y)=Ext²_Q(Y,Y) vanishes, so correcting the linear lifts gives an action modulo z^(n+1). Its limit is finite free by using the same basis of Y. The analogous normalization at degree one shows End_Q(Y) lifts: given a lift of an endomorphism modulo z^n, its failure to commute with the matrices one order later is a 1-cocycle in the same coefficient module and Ext¹=0 removes it. The ordinary end ring over k[[z]] is therefore a free module with that specialization, and has the same dimension on the generic fibre. All positive self-Ext vanish after passing to k((z)) by the finite free relative bar argument degree by degree.

Using B_z on the same module, the rank of the space of projective factors cannot go down generically. The symmetric trace identifies the space of ordinary prefactors in a fibre with Y⊗_{B_z} DY, dual to End_{B_z}(Y). Since the latter endomorphisms equal those over Q_z on each fibre, the rank is constant by the preceding lifting. Over the DVR the prefactor module is a cokernel of relations, and equality of generic dimension and special dimension makes it free. Evaluation into the lifted End ring therefore has weakly larger rank generically. In particular if Y was a stable brick over the normalized symmetric source E, then it was a stable brick over B_0, and its generic fibre over T(R) is either projective or a stable brick. A dimension vector incompatible with projectives of T(R) rules out the first alternative. For a one-dimensional module this incompatibility always holds. For arbitrary Y no claim is made that a generically projective lift can never specialize to a nonprojective rigid object.

Over an algebraic closure of k((z)) the generic module is rigid; if it remains nonprojective and absolutely stably Schur there is a module over an algebraic closure k' of k with the same properties. In the fixed dimension representation variety of the constant algebra T(R), vanishing of Ext¹ makes the orbit open in its component: derivations describe its tangent, inner derivations describe the smooth change-of-basis orbit (the stabilizer is the units of its linear end algebra), so the ambient space is smooth of orbit dimension at the point. Irreducible components after extension from algebraically closed k' are the scalar extensions of the original ones, and their k'-points remain dense after this extension. The open orbit contains one of those points. Together with the tensor-norm descent this reduces finite-field consequences of such a lift to the genuine stable-brick case.
