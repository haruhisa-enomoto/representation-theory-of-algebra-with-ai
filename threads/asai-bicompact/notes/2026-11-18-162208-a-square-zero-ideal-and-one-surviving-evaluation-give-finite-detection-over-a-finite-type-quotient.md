# A square-zero ideal and one surviving evaluation give finite detection over a finite-type quotient

Date: 2026-11-18T16:22:08+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let L act on F, put W=F*, and fix a mark Q⊆W with annihilator T⊆F and any target S⊆F⊗A admissible for Q. Use the [ordinary projective-quotient test](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-ordinary-modules-and-the-faithful-quotient). Work geometrically with a subspace J⊂L satisfying

    J²=0,       QJ⊂Q,       dim(Q/QJ)=1,       JL⊆LJ .

Products denote spans of individual products. The ideal I=LJ is two-sided and I²=0. Let Δ=L/I. Choose q∈Q spanning Q modulo QJ.

**Theorem.** If Δ has geometric finite representation type, every such test has finite detection over the original field. No projectivity or cyclicity assumption on W is needed. For the [codimension-two pencil](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-square-zero-operator-in-codimension-two) this applies to J=k j whenever jL⊆Lj and L/Lj is geometrically representation-finite. More generally, for every fixed d a failure satisfying the four displayed conditions has one dense arithmetic open on which no normalized closed-fibre witness has the sums of the dimensions of its distinct indecomposable types bounded by d on both Δ-modules Y[J] and Y/Y[J].

## Uniqueness of the lower evaluation

For every L-module Y the subspace Y[J]=Y[I] is a Δ-module and Y/Y[J] is a Δ-module as well, since I²=0. The common kernel of the Q-evaluations on Y is stable under J. Every nonzero such kernel meets Y[J], by J²=0. On Y[J] its kernel is the kernel of the single evaluation q because QJ kills that module. Thus admissibility is exactly injectivity of q on Y[J].

Put F₀=F[J], a Δ-module, and W₀=W/WJ=F₀*. The restricted target S₀=S∩(F₀⊗A) is admissible for q on this coefficient. The case q|_(F₀)=0 gives no nonzero admissible configuration by the previous paragraph. Otherwise an arbitrary witness on F₀ for the hyperplane ker(q|_(F₀)) would give a finite witness there and hence for F. In particular the [surplus-dimension test on ordinary simples](2026-11-18-161614-every-fixed-hyperplane-gives-finite-detection-with-a-simple-coefficient-module.md#the-finite-decision-on-simple-modules) excludes a simple Δ-module D with the natural map

    m_D:D→W₀⊗_Δ D,                 v↦q̄⊗v

injective but not surjective whenever the generic data lack a finite witness.

We need a consequence of this absence of surplus for the lower modules in every witness. If V is any Δ-module with a hyperplane configuration normalized by evaluation q, let d:W₀⊗_Δ V→V be its map with d m_V=1. For each simple Δ-submodule D⊂V, m_D is injective, hence surjective by hypothesis. Therefore d_w(D)⊂D for all w: use surjectivity to write w⊗v=q̄⊗v′ within W₀⊗D. The successive ordinary socles are submodules for all these operators by applying the same argument to the quotients. The ordinary finite Loewy filtration has semisimple factors made from simples with bijective m_D. The natural map m is additive and its target functor is right exact. Surjectivity thus passes from a submodule and its quotient to their extension, by lifting a vector first on the quotient and then on the submodule. It follows that m_V is surjective, also in arbitrary dimension by the bounded Loewy length and compatibility with direct sums. Since it has a left inverse, it is an isomorphism. In particular all the lower evaluations d_w are forced by V as an ordinary Δ-module; they send v to m_V⁻¹(w̄⊗v).

## Two modules over the quotient and the linear equations

For a witness retract its multiplicity space onto Y[J] along q|_(Y[J]). This scalar epimorphism preserves the absence of maps to S and preserves incoming injectivity by the single-evaluation criterion. Write V=Y[J], Z=Y/V, and split only as vector spaces Y=V⊕Z using the kernel of the normalized evaluation q. Fix the ordinary Δ-actions a_l on V and t_l on Z. With the lower evaluations d_w fixed as above, all remaining data are linear maps B_l,C_w:Z→V:

    l(v,z)=(a_l v+B_l z,t_l z),          eval_w(v,z)=d_w v+C_w z.

Linearity in l,w is imposed throughout. The equations are

    B₁=0,                 B_(ll′)=a_l B_l′+B_l t_l′,
    C_q=0,                C_(w l)=d_w B_l+C_w t_l.

All these equations are linear in the remaining unknowns. The maps B_j for j∈J must be jointly injective on Z, an open condition. Conversely these equations give an L-action and a balanced W-attachment. The stated joint injectivity makes Y[J]=V, so q=projection onto V verifies admissibility. Nonzero multiplicities and absence of maps into S give exactly the witness problem. The latter is full column rank of the ordinary Hom-commutation equations for the two vertex maps into the fixed target. This is open on the solution space of B,C for each shape.

## Uniform arithmetic openness on finite lists

Suppose first that Δ has finite representation type and that the test fails. Spread the data, the square-zero subspace, the relations above, and the finite torsion and torsion-free certificates of numerical overlap which [give geometric finite witnesses on every good closed fibre](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). All the spaces, ideals and quotients in the finite data commute with base change after localization. Spread a complete additive generator of Δ using the [finite-type arithmetic list](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md). Spread also its ordinary simples and localize so the tensor dimensions and ranks of m on each simple and each listed indecomposable are unchanged. Thus the absence of surplus on eligible simples holds on every remaining geometric fibre. For the finite list of modules where m is bijective, its inverse gives the same regular lower operators across that open.

Fix once for each ordered pair of listed indecomposables, with the lower one having invertible m, the linear system for B,C just displayed. Localize once more so the kernels are vector bundles commuting with base change. On arbitrary multiplicities of these lists all the equations split into the corresponding rectangular blocks. Thus the space of solutions for each shape is a vector bundle over the same arithmetic base in every dimension. The two open injectivity tests on a witness have open image there. A normalized finite witness on any geometric closed fibre therefore puts the generic point in that image, giving a geometric finite witness on the original data. This contradicts the failure and proves the assertion over every field by finite scalar descent.

For the bound on the distinct types, the geometric simples of an arbitrary finite Δ and the ranks of their m maps can likewise be fixed on one arithmetic open by spreading a basis of the radical, its nilpotence, and the split semisimple quotient. Suppose both lists of distinct types in a normalized closed-fibre witness have dimension sums at most d. There are finitely many lists of dimension shapes to consider. Parameterize the entire tuple in each such shape by the ordinary representation schemes of Δ. Stratify this finite-type parameter space into finitely many locally closed sets on which W₀⊗_Δ V_i, the bijective m maps on the chosen lower modules, and the kernels of the B,C equations on every pair have constant ranks and the stated base-change properties. After shrinking the arithmetic base all these strata are flat over it by generic flatness; strata with nongeneric image may be removed there. These finite-presentation flat maps are open. Every multiplicity pattern then has its witness open on the associated vector bundle over the appropriate stratum, with open image in the arithmetic base. No such pattern can occur in a failure on this smaller base. This proves the bound without assuming finite representation type.

## Canonical implications

When all but one marked evaluation come from a square-zero action ideal, normalization fixes the operators on the bottom module. This removes products of unknown coefficients from the two-module extension equations. In particular the finite-type quotient case holds even if the square-zero extension and the one-point coextension have wild representation type.
