# The simple return for finite collections of glued point modules

Date: 2026-11-20T06:28:05+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

**Status.** Proved/agent over every field. Let M be the common fourteen-object four-axis generator. Let P=L⊕gL⊕A⊕gA, and write ε:P→k for the sum of the four top maps. Its kernel K belongs to add(M). In K write r₁,r₂ for the two first radical vectors in the socle, r₃,r₄ for the other two first radical vectors, and u=x₁r₃, v=x₃r₄ for the square vectors. Put Y=K/ku, Y′=K/kv and Q=K⊕Y⊕Y′. Each joint nonzero point e gives the module

    Eₑ = Q/kℓₑ,    ℓₑ=(u+v,pₑ,qₑ),

where pₑ is a nonzero linear combination of r₁,r₂,r₃ in Y and qₑ is a nonzero combination of r₁,r₂,r₄ in Y′. Each vector is taken up to a separate nonzero scalar. For a finite set I of distinct projective points, let G=M⊕⊕ₑ Eₑ, Γ=End(G), and F=Hom(G,−) as a right Γ-module. Using G before removing duplicate copies of K is harmless by Morita equivalence.

Let aₑ,bₑ say that the physical r₁ or r₂ coordinate, respectively, occurs in at least one of pₑ,qₑ. Let cₑ,dₑ say that the r₃ coordinate of pₑ or r₄ coordinate of qₑ, respectively, is nonzero. Write hₑ for their Boolean disjunction and put

    χₑ = aₑ+bₑ+1−hₑ,       I₀={e∈I | cₑ=dₑ=0}.

Then the minimal second syzygy of F(k) has a direct summand F(k) with multiplicity at least

    m = Σₑ∈I₀ χₑ.

In particular m≥2 as soon as I meets the product of projective lines on the two physical socle directions r₁,r₂. For the points on this product χₑ=2 when both vectors lie on the same physical coordinate axis, and χₑ=3 otherwise. The higher even syzygies contain at least mⁿ copies in degree 2n. Other points can be adjoined anywhere in the joint nonzero class space.

## Two presentations over Γ

We use the all-field Hom calculations from the four-axis class-space stratification. The exact sequence K→P→k is Hom-surjective at the last term from M and Q. Each projection πₑ:Q→Eₑ is Hom-surjective from M and Q. For f:Q→Q, the Y- and Y′-components of f(ℓₑ), modulo their square layers, belong to kpₑ and kqₑ respectively. These assertions hold also where Eₑ splits as K and a fifteen-dimensional indecomposable. The evaluation ranks of Hom(Q,P) and Hom(Q,K) on ℓₑ are aₑ+bₑ+2 and 1+hₑ. In the first formula the four components of P contribute aₑ,bₑ,1,1. In the second, the image consists of k(u+v) together with ku if cₑ=1 and kv if dₑ=1. The ranks and Hom-surjectivity used here are recorded in the determinant stratification and the nonsemisimple-mediator calculation.

For e≠f every Eₑ→E_f factors through π_f. Indeed, lift its composite with πₑ to b:Q→Q. One has b(ℓₑ)=λℓ_f. A nonzero λ would give kpₑ=kp_f and kqₑ=kq_f by the branch evaluation statement, contrary to distinctness. Consequently b kills ℓₑ and factors through Eₑ. For e=f, subtract λ times the identity. This proves that End(Eₑ) modulo maps factoring through πₑ is one-dimensional. The identity survives since otherwise πₑ would split, and Q has no simple direct summand.

It follows that Sₑ=coker F(πₑ) is a simple Γ-module, supported just on the associated new indecomposable. On the e-object its evaluation is k. If Eₑ has its old K summand, evaluation on that summand is zero. We have an exact sequence

    0 → F(k) → F(Q) → F(Eₑ) → Sₑ → 0.                         (1)

There is a second exact sequence

    0 → F(K) → F(P) → F(k) → D → 0,     D ≅ ⊕ₑ Sₑ^{χₑ}.       (2)

To see this, evaluation of D on M is zero. Interpoint maps and the radical at each new point factor through Q in the preceding description, and all maps Q→k factor through P. Thus D is a sum of the indicated simples. To compute its multiplicity, lift Eₑ→k after composition with πₑ to a map f:Q→P. Its value on ℓₑ belongs to K. Changing the lift changes this value by evaluation of Hom(Q,K) on ℓₑ. Conversely every f:Q→P gives a map Eₑ→k since ℓₑ lies in the radical of Q and εf kills that radical. The induced map lifts from Eₑ to P precisely when the value class vanishes. Therefore χₑ is the difference of the two evaluation ranks stated above.

## The split second syzygy

For e∈I₀ the inclusion k→Q in (1) factors through K³. Use the vectors u+v, the lift of pₑ to the span of r₁,r₂ in K, and the corresponding lift of qₑ in K for k→K³. These three vectors are in the socle. The second map is the identity and the two quotient maps K→Y,Y′ on the three coordinates. In particular F(k)→F(Q) factors through a projective Γ-module, since K is a summand of G.

Take a projective epimorphism R→F(Q), set B=im(F(Q)→F(Eₑ)), and compose R→B. Its kernel is the pullback of R→F(Q) along F(k)→F(Q). The latter map lifts to R by its projective factorization, so this pullback is F(k)⊕ker(R→F(Q)). Since F(Eₑ) is projective, it follows from (1) that Ω²Sₑ contains F(k) up to projective summands.

In (2) let U=im(F(P)→F(k)). Both F(P) and F(K) are projective, hence pd U≤1. Form the horseshoe resolution for 0→U→F(k)→D→0 using a length-one resolution of U. Its second syzygy maps isomorphically to the second syzygy of D, as the corresponding syzygy of U is zero. Comparing projective resolutions gives Ω²F(k)≅Ω²D up to projective summands. Additivity of minimal syzygies and (1) give the asserted multiplicity bound. Finally k is indecomposable and absent from add(G). Indeed the point modules are absolutely indecomposable of dimension 24 or are K plus an absolutely indecomposable of dimension 15. The regular summand in M makes the restricted Yoneda functor fully faithful on modules, so F(k) is indecomposable and nonprojective. Krull–Schmidt removes the projective summands in the stable comparison without affecting F(k). Iteration proves the higher lower bound.

## Sign consequence

The simultaneous determinant formula is 1+Σₑ(sₑ−1), where sₑ=−4+3(aₑ+bₑ+cₑ+dₑ)−hₑ. A point with sₑ<1 must have a single active coordinate among aₑ,bₑ,cₑ,dₑ. Joint nonvanishing of pₑ,qₑ leaves exactly the common r₁ or common r₂ point, both in I₀ and both with sₑ=−1. Hence every finite collection of joint nonzero points with negative ordinary determinant has infinite global dimension over its ground field. This includes all ordinary determinant −1 tunings irrespective of their other Schur contributions.

The [determinant and joint parameter classification](2026-11-20-062041-all-projective-classes-for-the-nonsemisimple-four-axis-mediator.md) supplies the numerical implication. The two independent-parameter orbit surfaces are treated [separately](2026-11-20-062805-two-independent-parameters-on-the-four-axis-half-turn-surfaces.md).
