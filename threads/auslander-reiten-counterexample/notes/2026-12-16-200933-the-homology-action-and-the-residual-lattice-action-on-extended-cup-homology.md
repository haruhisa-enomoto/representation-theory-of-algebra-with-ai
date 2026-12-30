# Actions of the coefficient lattice and first homology in the exterior model

Date: 2026-12-16T20:09:33+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [lattice description of fully twisted infinity](2026-12-16-191408-the-fully-twisted-infinity-complex-as-a-lattice-action.md) yields maps as well as groups. Let Y be a closed connected oriented three-manifold, with torsion spinᶜ structure and the orientation system giving a trivial lattice action on the fully twisted homology. Write L=H¹(Y;ℤ), S=ℤ[L], R=ℤ[U,U⁻¹], u=U⁻¹ and a the alternating integral triple form. Use the sign ε∈{1,−1} from that description. In homological grading |u|=2. In writing F(ι) we compose contractions in the displayed order of letters, with ι_i of degree −1.

## 1. All ordinary coefficient modules

Up to shift the fully twisted complex is **chain homotopy equivalent** over S and R to

    P = ( S⊗R⊗Λ L,          Σ_i(g_i−1)ι_i + A(εu a)(ι) ).                    (1)

Here g_i are a basis of L written multiplicatively in S. Thus for any S-module N, the twisted infinity complex is obtained up to homotopy by replacing S by N in (1), with the indicated actions. This includes arbitrary torsion or sign coefficients.

Indeed the proof of [the periodic normal form](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md) gives a quasi-isomorphism from the model to the fully twisted complex. Its cone is acyclic, periodic and termwise free over S. This ring has global dimension at most rank(L)+1. To see the bound, resolve its diagonal over S⊗_ℤ S by the regular sequence of differences of corresponding group variables, regular by successive Laurent substitutions. As right S-modules this resolution is split. Tensor it on the right with any S-module D. The resulting terms are sums of S⊗_ℤ D, each of projective dimension at most one by freeness of S over ℤ and global dimension one of ℤ. This gives the claimed bound.

In an acyclic complex of projectives over this ring each cycle is projective. It is an arbitrarily high syzygy of another cycle. Choose splittings in two consecutive degrees and translate by U, giving a contraction commuting with U and S. This proves (1) and preservation under all the indicated coefficient changes, with no flatness condition on N.

## 2. The exterior action on untwisted groups

On the specialization with trivial lattice action the action of ζ∈H₁(Y;ℤ) modulo torsion is induced by **ordinary contraction** ι_ζ on (1) with every g_i=1. Here ζ denotes the functional on L given by evaluation.

For the Floer input use [Ozsváth and Szabó, Holomorphic disks and three-manifold invariants, properties and applications](https://arxiv.org/abs/math/0105202v4), local `references/items/arxiv/math-0105202v4/source/twisted2.tex` lines 78–99. The action on untwisted chains is obtained by applying to the fully twisted differential the pairing g^h↦ζ(h). This pairing is the derivative δ at the augmentation, with δ(s t)=δ(s)aug(t)+aug(s)δ(t). Equivalently put g^h=1+ζ(h)τ with τ²=0. For a chain equivalence f between free models, taking the τ coefficient of d′f=f d gives

    (δd′) f₀ − f₀ (δd) = (δf) d₀ − d′₀ (δf),

where subscript zero means specialization. Thus f₀ intertwines the operations on homology **for every ζ simultaneously**. In (1) only the linear term in the group variables contributes. This proves the assertion. An overall translation of the grading or sign convention for the exterior action may change the uniform sign. All the higher odd differential terms anticommute with these contractions.

## 3. A residual action by exterior exponentials

Let H⊂L be any subgroup, possibly of nonprimitive image. Set N=ℤ[L/H]. The complex of §1 specializes to a model over R with homology computed by

    ( R⊗Λ H,        A(εu a|_H)(ι) ).                                      (2)

For λ∈L the residual action of λ+H on this homology is induced by

    exp(−εu b_λ)(ι),       b_λ(h,h′)=a(λ,h,h′)    for h,h′∈H.                (3)

Use exterior divided powers in (3). In particular the formula is valid on integral torsion. The choices of a lift in (3) all give the same homology action. Unlike the degree −1 action of §2, these are actions of group elements of degree zero.

Indeed changing coefficients to N is taking coinvariants by H. On the original free model these compute the derived coinvariants, also seen directly by regarding (1) as a finite cell module over ℤ[H]⊗R. By naturality in the additive coordinate we get (2), taking coinvariants in the normal form for H. To read λ, pull back the full lattice action along

    H ⊕ ℤ → L,          (h,m) ↦ h + m λ.

It is important that the normal form commutes with arbitrary lattice homomorphisms in its additive coordinate. The form now splits as a|_H+x b_λ with x the final dual letter. Taking derived H-coinvariants retains the last generator action, and [the calculation of one generator](2026-12-16-200834-the-monodromy-of-one-lattice-direction-is-the-exterior-exponential.md#2-the-generator-on-partial-cochains) gives (3). For clarity about derived functors in this argument, the Koszul resolution for the H-augmentation is finite. Tensoring with it preserves the quasi-isomorphism for the pulled-back action and is equivariant for the remaining generator. Augmentation gives the direct coinvariants on each of the termwise H-free inputs.

These identifications on the homology of (2) can be used simultaneously. Fix one equivalence for restriction to H. Any choice obtained using an additional λ differs by an automorphism in the derived category of the restricted lattice system. In its H-normal form the automorphism is represented by an exterior element of total degree zero acting by contractions, by [the comparison on maps](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md#1-the-objects-and-coordinates) and localization. It commutes with (3). Overall even shifts use U. Thus the resulting action is independent of the comparison on the common model. The calculation works also by itself for the periodic lattice systems, without any Floer input.

For example λ∈H implies exp(−εu b_λ) acts as the identity on (2), though killing a first derivative alone would not justify discarding its divided powers. When λ has order m modulo H we get (exp(−εu b_λ))^m=1 on (2), including in the presence of m-torsion.
