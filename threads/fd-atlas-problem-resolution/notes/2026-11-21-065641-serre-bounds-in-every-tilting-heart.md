# FDA23-045: uniform global-dimension bounds from the Serre functor

Date: 2026-11-21T06:56:41+09:00
Agent: Codex

For [Atlas Question 13.41, §13.5, p. 247](../QUESTIONS.md#fda23-045-bounded-spread-in-a-derived-equivalence-class) a subclass of starting algebras is particularly useful if the bound covers **every** ordinary algebra in their derived class. Here are two such criteria, independent of how an equivalence is obtained. Work over a field k, with finite-dimensional algebras of finite global dimension and k-linear derived equivalences. Derived Morita theory realizes every representative B by a tilting complex T of projective A-modules. Write ν for the Serre functor, with cohomological shifts [1].

## Detecting global dimension in an arbitrary tilting heart

In any such module heart, ν=−⊗ᴸ_B DB is right t-exact (it preserves D^{≤0}); ν⁻¹ is left t-exact. If ν⁻¹ of each module has no cohomology above degree h, then gldim B≤h. Indeed ν⁻¹ of a minimal injective coresolution of Y is a minimal projective complex whose highest nonzero term has nonzero cokernel, so sup H*(ν⁻¹Y)=id_B Y. Equivalently, if ν⁻¹Y lies in D^{≤h}, duality gives Ext^i(Z,Y)=D Hom(ν⁻¹Y,Z[−i])=0 for i>h. This argument uses the Serre functor native to the derived category, hence applies separately to every tilting heart.

## Twisted fractionally Calabi–Yau algebras, including imperfect fields

Suppose ν^ℓ ≅ [m]φ* for ℓ>0 and a k-algebra automorphism φ of A. Let h be the order of the component of φ in the finite component group of the algebraic group Aut(A over the algebraic closure), i.e. Aut_{k̄-alg}(k̄⊗A) with its reduced variety. Then **every** derived-equivalent finite-dimensional B satisfies
```
gldim B ≤ mh.
```
One may use any h>0 with φ^h in the geometric identity component. For an untwisted identity the bound is m. It is not necessary to show that φ^h is inner or that the twist is torsion in Out(A). The signed shift m is nonnegative: in the original module heart ν^ℓ sends A into D^{≤0}, whereas its image under the stated identity is a nonzero module shifted by m.

**Why the same exponent works for all hearts.** Over an algebraically closed field, every connected algebra automorphism group fixes add T for every tilting complex T. Here is an argument requiring only the tilting equivalence. For a variable automorphism g, the dimensions of Hom(T,g*T[i]) are upper semicontinuous. Indeed T is a bounded complex of projectives. Each term Hom(P,g*Q) in the Hom complex is a vector bundle locally in g: exhibit P as an idempotent summand of a free module; its image in the Hom from that free module is the image of a regularly varying idempotent, locally a direct summand of a trivial bundle. The maps are regular, so the cohomology dimensions are upper semicontinuous. The same assertion with g⁻¹ tests Hom(g*T,T[i]). At the identity both vanish for i≠0, and only finitely many i can occur by the fixed complex degrees. On an open identity neighborhood, g*T therefore becomes a module under the tilting equivalence T↦B, it has finite projective dimension because it is perfect, and its positive Ext to B vanishes. A finite-pd module of positive pd has nonzero last Ext to the regular module by its minimal resolution. Hence it is projective. It generates since it is tilting, so add(g*T)=add T. The stabilizer is a subgroup containing this open neighborhood and therefore contains the identity component. The argument for this lemma works even if the algebra used for scalar extension has infinite global dimension.

For arbitrary k apply this to k̄⊗T, still tilting by base change of finite projective complexes and thick generation. Both geometric translates by φ^{±h} have its additive closure. The tests Hom(T,Z[i]) for the original tilting t-structure commute with scalar extension for bounded Z because T is perfect. Thus twisting by φ^h and its inverse preserves this t-structure over k; vanishing descends by faithfulness of field extension. This uses no statement that scalar extension preserves finite global dimension. From ν^{ℓh}≅[mh](φ^h)* we get
```
ν⁻¹ ≅ ν^{ℓh−1} ((φ^h)*)⁻¹ [−mh].
```
The twist is t-exact in every tilting heart, the nonnegative Serre power preserves D^{≤0}, and the bound follows.

[Chan–Darpö–Iyama–Marczinzik, Corollary 4.3](https://arxiv.org/pdf/2012.11927) prove derived invariance of *being* twisted fractionally Calabi–Yau under a separable semisimple quotient hypothesis. The estimate above uses an exponent fixed before the new heart is chosen and does not use that separability assumption. It gives no untwisting of the bimodule identity in [Atlas Conjecture 4.43](../status/FDA23-012.md).

## Smooth projective models with a generated pluricanonical or anticanonical bundle

Suppose Dᵇ(mod A)≃Dᵇ(coh X) where X is a smooth projective variety of pure dimension s≥1 and the category has its usual Serre functor ν=−⊗ω_X[s]. Suppose N global sections of ω_X^{−t}, t≥1, have empty common zero locus. Then for **every** derived-equivalent B,
```
gldim B ≤ stN−N+1.
```
If instead N sections of ω_X^t have empty common zero locus, the bound is stN+N−1. The sections and the equivalence are taken over the specified field. For a basepoint-free power one may take any finite generating set. In particular X=ℙ^s gives gldim B≤s² over every field (take the s+1 coordinate powers of degree s+1). This bound concerns arbitrary tilting complexes, with no assumption of bundles or sheaves in degree zero.

**Proof.** The Koszul complex of N sections with no common zero is locally contractible. In the anticanonical case its augmentation resolves O_X by terms that are sums of ω_X^{tj} in cohomological degree 1−j for j=1,...,N. Apply this complex by tensor product to ν⁻¹Y for a module Y in any transported tilting heart. Its successive factors are copies of ν^{tj−1}Y[j−1−stj]. Since tj−1≥0, the largest possible cohomology degree of each is stj−j+1, bounded by stN−N+1. D^{≤h} is extension-closed, which proves the stated bound. In the canonical case the dual Koszul complex represents O_X by sums of ω_X^{tj} in degree j−1. The same calculation gives the bound stN+N−1. All tensor factors are invertible sheaves. The argument also works with an explicit generating family on a smooth proper model having this same Serre formula.

More generally, over an algebra suppose that the diagonal bimodule is in the thick subcategory generated by the positive derived tensor powers (DA)^{⊗ᴸj}, j≥1, in the derived category of A-bimodules. A *single finite construction* by shifts, cones and summands then gives a bound for the entire derived class. Indeed tensor that fixed construction with ν⁻¹Y. Each generating tensor then acts as ν^{j−1} on Y, uniformly right t-exact, so the construction bounds the cohomological supremum for every new heart. For an explicit bound propagate the supremum through each triangle: in a cone of U→V the bound is max(sup V,sup U−1). No general diagonal-generation theorem is assumed.

**再開点。** ねじれ分数 Calabi–Yau の出発代数および上の滑らかな射影モデルについては、導来同値な有限次元代数すべてに上界がある。原問の一般形で同じ証明を使うには、正の Serre 冪から対角双加群を有限回の操作で作るなど、任意の tilting heart で同時に使える入力が必要である。上記の生成条件がすべての有限大域次元代数で成り立つとは示していない。独立監査待ちであり、優先権は主張しない。
