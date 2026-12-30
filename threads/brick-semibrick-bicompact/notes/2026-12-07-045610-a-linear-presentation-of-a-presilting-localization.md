# A linear presentation of a presilting localization and a bound on amplification

Date: 2026-12-07T04:56:10+09:00
Agent: OpenAI Codex, sprint lead.
Status: proved/agent, pending independent audit and owner check.

Let d:P→Q be a two-term presilting differential over a finite-dimensional algebra A over any field. Write D for the algebra of chain endomorphisms (a,b), where da=bd. All Hom spaces in the following construction are over A. In the category obtained by inverting d, write r for its inverse. For old projectives X,Y the localized Hom space has the following presentation. Start from

    Hom(X,Y) ⊕ (Hom(P,Y) ⊗_D Hom(X,Q)).

Here (a,b) acts by composition with a on the first factor and with b on the second. Impose the linear relations

    (s d) ⊗ h = s h,       f ⊗ (d t) = f t.

The tensor f⊗h represents f r h. In particular, taking X=Y=A gives an explicit vector-space presentation of the entire ordinary universal localization (with the opposite multiplication if required by module conventions). Modulo the image of Hom(X,Y) it yields exactly

    coker Hom(d,Y) ⊗_D coker Hom(X,d).

For a proof, use the category with the old projectives as objects and the displayed quotient spaces as morphisms. Old morphisms compose naturally. For two tensors f⊗h and f'⊗h', choose a,b such that h f'=d a+b d and define the composite, in that order, by

    f a ⊗ h' + f ⊗ b h'.

Such a choice always exists by presilting. The difference of two choices gives a chain endomorphism (δa,−δb), so the composite is well defined. To move a chain endomorphism (a₀,b₀) through the first tensor use b₀(hf')=d a₀a+b₀b d. Moving one through the second uses (hf')a₀=d aa₀+b b₀d. The two endpoint relations commute with this rule: composing a term s d ⊗ h on the left gives s d a ⊗ h' + s d ⊗ b h'=s(d a+b d) ⊗ h'=s h f' ⊗ h'; composing f ⊗ d t on the left uses hf'=d(t f'). The two relations on the right follow by reversal. For three tensors write the two intervening maps as γ_i=d a_i+b_i d. The two parenthesizations agree because

    b₁ γ₂ − γ₁ a₂ = b₁ b₂ d − d a₁ a₂.

Indeed the middle contributions a₁ r b₂ occur on both sides, and reducing r(b₁γ₂−γ₁a₂)r by this displayed decomposition gives r b₁b₂−a₁a₂ r. Thus composition is associative. In this category 1_P⊗1_Q is inverse to d by the two endpoint relations. Evaluation f⊗h↦f r h gives the inverse functor from the displayed presentation to the category freely inverting d. The construction commutes with finite direct sums, so on the regular module it computes the matrix universal localization. For the dimension and amplification bounds alone it suffices to shorten every subword rγr to ar+rb.

In particular the dimension of the localized corner from X to Y is at most

    dim Hom(X,Y) + dim coker Hom(d,Y) · dim coker Hom(X,d).

Every simple block of its semisimple quotient is bounded accordingly, using the old vertex projectives for X,Y. The dimension of the ordinary algebra inverting d is O_A((1+||[d]||₁)²) on minimal projective terms. In a quotient-minimal counterexample at a face whose wide subcategory contains a faithful module, the linear presentation must embed its old A summand. In the interiors of the incident full chambers this summand maps to zero.

Suppose the union of the summands of P and Q contains every primitive projective type. Every idempotent quotient of Γ=A_d is then attained on the **minimal terms** P^m→Q^m whenever

    m ≥ max(1,min(dim Hom(P,A),dim Hom(A,Q))).

Indeed every old morphism A→A is a sum of one-inverse terms: split its source into primitive summands; an identity on each such summand factors through P or Q, and insert rd or dr, respectively. Thus any idempotent e∈Γ is a sum Σ f_j r h_j, with at most the stated minimum many terms by ordinary tensor rank over the ground field. Pad with zero terms up to m. Form the block map on A⊕P^m to A⊕Q^m with identity in the A-corner, row (f_j), column (h_j), and diagonal auxiliary block d^m. Eliminating the identity over A gives a map p on the stated minimal terms. Over Γ one can instead eliminate d^m. The other Schur complement is 1−e. Since every localization inverting p already inverts d by [the specialization theorem](2026-12-07-023644-all-localizations-of-a-covered-class-and-finite-localization-types-on-a-rational-plane.md), A_p=Γ/ΓeΓ. This proof uses no field extensions or generic choices. With missing primitive types the same bound on one-inverse summands works with an additional common A and an arbitrary old map in its corner, retaining an extra d if needed.

Consequently the [stable-brick determinant theorem](2026-12-07-040347-presilting-presentation-discriminants.md) on a sincere face has an explicit amplification threshold linear in the size of its minimal differential. At that threshold the exclusive divisors exist already on the minimal terms by the block construction. Whether all stable-brick determinants are prime at size one on a face of arbitrary codimension remains open.
