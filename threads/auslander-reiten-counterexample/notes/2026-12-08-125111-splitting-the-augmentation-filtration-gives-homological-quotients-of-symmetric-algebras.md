# Degenerating the regular bimodule gives homological quotients of symmetric algebras

Date: 2026-12-08T12:51:11+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent over every field, without independent or owner check.

Let A be a finite-dimensional augmented algebra whose scalar M=k satisfies REnd_A(M)=k and RHom_A(M,A)=kh in degree zero, where h is a central augmentation socle element in ker ε. The [normalized scalar example](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) supplies one A over every field. Fix any augmented finite-dimensional algebra R, put m=ker ε_R, and regard J=k⊕m as an R-bimodule with the direct sum actions (the scalar action on k and the usual ideal action on m). Form the ordinary rings

    P=A×_k R,      E=T(P)=P⋉Pᵛ,       Q=R⋉Jᵛ.

There is a homological surjection E→Q. The regular Q is nonprojective and self-orthogonal over the symmetric algebra E, and its stable endomorphism ring is the dual numbers, independent of R. If R is split local this witness is indecomposable. The dimension formulas are dim E=2(dim A+dim R−1) and dim Q=2 dim R. The ring Q is the special fibre of an explicit flat degeneration of T(R) obtained by splitting the augmentation filtration of its regular bimodule.

## The homological quotient

Identify P=k·1⊕I_A⊕m, with the cross products of I_A and m equal to zero. Let π:P→R kill I_A. Its annihilator for right multiplication by I_A is the subspace kh⊕m=J inside P. It is an ideal, and both actions on it factor through π. In particular the actions on its two summands split as stated. By restriction to A, P=A⊕m with m scalar. Derived induction k⊗ᴸ_A P=R identifies π as homological. Its adjunction, and the exact augmented sequence for A, give RHom_P(R,P)=J in degree zero. For details see the [ordinary fiber-product calculation](2026-12-08-124206-a-scalar-fiber-product-prescribes-any-augmented-ordinary-endomorphism-ring.md). The homomorphism

    ρ:E→Q,            (p,φ)↦(π(p),φ|_J)

respects products by the bimodule observation and is onto. Evaluation gives R⊗ᴸ_P Pᵛ≃Jᵛ, as dualizing a degreewise finite projective resolution of the right module R identifies this tensor product with the dual of RHom_P(R,P). On ordinary tensors the identification is restriction along J↪P, with multiplication by the R coefficient. Consequently the natural map R⊗ᴸ_P E→Q is an isomorphism of right E-modules, induced by multiplication in Q. Using it twice gives

    Q⊗ᴸ_E Q ≃ R⊗ᴸ_P Q ≃ Q.

The last map is multiplication because π is homological and Q, restricted to P, is inflated from R. Thus ρ is homological and every positive self-extension of the regular Q vanishes over E.

## Projective factors and degeneration

The kernel of ρ is I_A⊕J^⊥ in P⊕Pᵛ. Its two-sided annihilator in E is J⊕Rᵛ, where Rᵛ↪Pᵛ is pullback along π. To verify inclusion, use I_A J=J I_A=0, the vanishing of functionals in J^⊥ on the two-sided ideal J, and the vanishing of the extended functionals Rᵛ on I_A. The symmetrizing trace identifies this annihilator with Qᵛ, and both displayed spaces have dimension dim Q, giving equality. The ideal of endomorphisms of the regular Q factoring through projectives is its image under ρ. In the splitting J=kh⊕m this image is exactly m⊕mᵛ in Q=R⊕(kh)ᵛ⊕mᵛ. Every such element occurs as the composite Q→E→Q. The quotient is k⊕(kh)ᵛ with square-zero radical. This gives the claimed stable end ring, nonprojectivity, and hence infinite projective dimension over symmetric E. Indecomposability in the split local case follows since Q is a square-zero extension of the local R by Jᵛ.

For the degeneration take the R[t]-bimodule L=t k[t]·1 ⊕ m[t] inside R[t], free over k[t] of rank dim R. At t invertible the inclusion identifies L with the regular bimodule. At t=0 its scalar basis element t·1 is killed by the left and right augmentation ideals because t m⊂tL; the other summand is the usual bimodule m. Thus the flat finite algebra R[t]⋉Hom_(k[t])(L,k[t]) has generic fibre T(R) and special fibre Q. This explains directly why the matrix of bimodule dimensions over the two vertex idempotents in the next example remains balanced, although the radical action changes.

## Two targets with elementary constructions

1. For R=k⊕W with W²=0, J=k⊕W has scalar actions through the augmentation. The entire radical of Q is square-zero and has dimension 2 dim W+1. Hence every odd-rank square-zero local algebra over any field is a homological quotient of a symmetric algebra, obtained with a fiber product and a trivial extension of the same A. The stronger [exterior and wedge construction](2026-12-08-114503-a-split-derived-quotient-and-symmetric-homological-quotients-of-all-odd-radical-ranks.md) makes the whole ordinary endomorphism ring of its regular target survive stably. Here the surviving algebra always has dimension two.
2. Take R=k(1→2), a the arrow and the augmentation at vertex 1. Then m=ka⊕ke₂, with a·e₂=a. Dualizing this action in Q produces b:2→1 with ba nonzero, while the dual of the scalar line is a new loop z at 1. The six-dimensional Q has basis e₁,e₂,a,b,z,ba. All further paths vanish, as do all other paths of length two. The right indecomposable projective at 1 has two simple socle summands, generated by a and z, so Q is nonselfinjective. This is exactly the target of the [iterated signed construction](2026-12-08-124407-a-six-dimensional-nonselfinjective-quotient-of-a-symmetric-algebra-in-every-characteristic.md). Its homological realization above uses only the ordinary arrow algebra and A. The signed construction supplies a different source in which ordinary maps between all inflated modules survive stably.

## Why every member generates the same stable category

This construction preserves the entire stable category generated by the witness and its shifts, cones, and summands. Grade P and R in internal degree zero and their dual ideals in degree one. The module X=Q is graded, and its stable degree-zero endomorphism ring H is the dual numbers with δ of internal weight one. Over a symmetric algebra the Serre functor of the stable category is the inverse suspension. Positive vanishing thus leaves only degrees 0 and −1 in the enhanced stable end algebra, and the latter is the bimodule Hᵛ. Its multiplication with H is the dual regular action by naturality of the Serre pairing, and two negative maps multiply to zero by degree.

For completeness use the convention that a map of weight w sends a vector of internal degree i to degree i+w. The trace of T(P) pairs weights adding to 1, so as a graded bimodule its dual is T(P) with all weights lowered by 1. Graded stable Serre duality uses the inverse suspension composed with tensoring by this dual. Hence a degree-zero stable class of weight w pairs with a degree −1 class of weight 1−w. The only weights in degree −1 are therefore 0 and 1. One can use graded complete resolutions, or the orbit of the graded stable dg category under internal shift: for these finite modules the comparison to the ungraded stable category is a cohomology isomorphism on every shift, since stable module maps and projective factorizations split into their homogeneous components.

Choose homogeneous splittings to transfer the graded enhanced end algebra to a strictly unital minimal model over k. In arity ≥4 the cohomological degrees exclude every higher multiplication. The only possible ternary value is m₃(δ,δ,δ); inputs involving the unit vanish by strict unitality, and any negative input would make the output have degree at most −2. Its required internal weight 3 is absent. Thus the enhanced stable endomorphism algebra is formal in all characteristics. The dual regular bimodule of the dual numbers is its regular bimodule. Consequently the model and its cohomological degrees are

    k[δ]/δ² ⊗ Λ(u),              |δ|=0,     |u|=−1.

The equivalence from perfect modules over this algebra identifies the marked thick category of every Q above with that of the [two-dimensional normalized witness](2026-12-08-104133-a-symmetric-algebra-from-one-sphere-over-every-field.md), including for nonselfinjective targets and with no restriction on the field. The same category occurs in the [older infinite-order examples](2026-12-08-112025-intervals-and-all-tate-maps-in-the-stable-auslander-reiten-component.md). This comparison concerns the inflated regular module; it makes no self-orthogonality assertion about arbitrary modules of the quotient.
