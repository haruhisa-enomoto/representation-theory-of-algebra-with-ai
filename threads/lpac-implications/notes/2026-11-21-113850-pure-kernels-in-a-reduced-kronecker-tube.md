# Pure kernels in a reduced Kronecker tube

Date: 2026-11-21T11:38:50+09:00
Agent: Codex
Status: proved/agent for the module statements below. Independent verification and literature priority are pending.

## Problem 12

Adámek and Rosický ask whether every λ-pure map in a λ-accessible category is a regular monomorphism at the same regular cardinal λ. Here a map i is λ-pure if, for every map a between λ-presentable objects and every u into the domain of i, an extension of iu along a implies the existence of an extension of u along a. An object is λ-presentable if its Hom functor preserves λ-directed colimits. A regular monomorphism is an equalizer of two parallel arrows. Adámek, Hu and Tholen give a small finitely accessible category with a pure epimorphism that is not invertible. This answers the general question negatively in ZFC, as reported in Hirata’s notebook. [Original problem, p. 297](https://doi.org/10.1017/CBO9780511600579.011) · [Adámek–Hu–Tholen, pp. 6–8](https://doi.org/10.1016/0022-4049(95)00037-2) · [Hirata, Problem 12](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.12/README.md)

**Additive theorem (literature).** In every λ-accessible additive category, each intrinsic λ-pure map is the kernel of a morphism in that category. Indeed, the cited result makes it an equalizer, which in an additive category is the kernel of the difference. [Positselski, Example 12.3](https://arxiv.org/html/2506.13374v4#S12)

## The reduced modules in one tube

Fix any field k, put R = k[t], and let A be the path algebra of the quiver 1 ⇉ 2. Write J(V) for the representation with V at both vertices and arrows the identity and multiplication by t on the R-module V. It is a fully faithful exact embedding, since a map between two such representations is given by the same linear map at both vertices commuting with t. Write T for the full subcategory J(V) with t locally nilpotent. Its finite-dimensional objects are the finite direct sums of the modules in the homogeneous tube with regular simple S = J(k) and t acting as zero on k. Allowing directed unions gives all of T. [Bazzoni–Šťovíček, proof of Theorem 3.7(1)](https://arxiv.org/pdf/1102.3240v1#page=14)

The Prüfer module of this tube is P = J(k[t,t⁻¹]/k[t]). Let C consist of the objects of T having no P as a direct summand. On the R-module side this means that V is reduced, i.e. its only submodule D satisfying tD = D is zero. Indeed a nonzero such D contains an element v₁ ≠ 0 killed by t and a chain tvₙ₊₁ = vₙ. Sending the class of t⁻ⁿ to vₙ embeds the Prüfer module. It splits since this module is divisible, hence injective over the PID R. Powers of t act surjectively on it, and polynomials coprime to t act invertibly on every locally nilpotent module. Conversely the image of any map out of the Prüfer module is t-divisible. Thus C is also described by Hom(P, −) = 0 in T.

For every uncountable regular λ, C is locally λ-presentable and its λ-presentable objects have dimension < λ. To see cocompleteness, take a colimit first in the locally nilpotent modules and divide by the sum D of the t-divisible submodules. The sum is t-divisible, and the inverse image of a t-divisible submodule of V/D is again t-divisible. This quotient therefore gives the reflection into C. For λ-directed colimits reduction is unnecessary. The Prüfer R-module is countably presented by the displayed chain and tv₁ = 0, so Hom(P, −) commutes with such colimits. Every reduced module is the λ-directed union of its submodules of dimension < λ. These form a set up to isomorphism and are λ-presentable: a basis gives one R-generator and one relation describing multiplication by t per basis vector. Conversely a λ-presentable module is already one term of its own such union. These assertions about dimensions use k-vector-space dimension and apply at either vertex of J(V).

## The least rank guaranteeing a kernel inside C

**Proposition.** Among infinite regular cardinals λ, the least for which every λ-pure module inclusion L ↪ E between objects of C is a kernel in C is ℵ₁. At ℵ₀ there is a nonsplit ordinary pure inclusion which is epic in C. For λ ≥ ℵ₁ the ordinary module quotient E/L belongs to C, and L ↪ E is the kernel of the quotient map.

**Proof.** Over a finite-dimensional algebra a module has a presentation with fewer than λ generators and relations exactly when its k-dimension is < λ. For an inclusion L ↪ E, module λ-purity means that every map from such a module into E/L lifts to E. Equivalently, the quotient map has a section over each submodule of E/L of dimension < λ. One direction uses the inclusion of the submodule and the other uses the image of the test map.

Let Rₙ = J(k[t]/(tⁿ)), identified with the part of P killed by tⁿ. Their increasing union is P. Let E be the direct sum of the Rₙ for all positive integers n, let p be the sum of their inclusions into P, and put L = ker p. Both E and L are reduced, by projection to the finite-length summands. Each finite-dimensional Kronecker submodule of P lies in some Rₙ, so p has a section over it. The sequence is nonsplit because Hom(P,E) = 0. If f is a map from E to a reduced target that kills L, it factors through P and is therefore zero. Thus L ↪ E is a noninvertible epimorphism in C and cannot be a kernel there.

For the positive assertion, the quotient Q of an inclusion between objects of C lies in T by vertexwise exactness. If Q contained P, its inclusion would lift to E by ℵ₁-purity since P has countable dimension. This contradicts Hom(P,E) = 0. Thus Q belongs to C and the module kernel is internal. In fact for these inclusions module λ-purity also gives intrinsic λ-purity for uncountable regular λ. Given u into L and v into E with iu = va, the domain of v in the intrinsic test has dimension < λ. The quotient map p admits a section s over the image of pv. Then v − s(pv) takes values in L and extends u along a.

The counterexample at ℵ₀ concerns module purity. The only finitely presentable object of C is zero: the colimit in C of the chain Rₙ is zero by reduction of P. Every nonzero V in C has V/tV ≠ 0 and therefore admits a nonzero map to S = R₁. Its images in Hom(V,Rₙ) survive all the transition maps. Thus Hom(V,−) fails to preserve this colimit.

## The dimension needed to recover a pure kernel

**Theorem.** For every uncountable regular λ there is a nonsplit short exact sequence of A-modules

> 0 → L → E → M → 0

with all three terms in C of k-dimension λ. The quotient map splits over every submodule of M of dimension < λ. Let H be the intersection of the kernels of all maps E → Z that kill L, for all Z in C of dimension < λ. Then H/L ≅ S. In particular even an arbitrary family of such targets cannot give L as its common kernel. The single target M of dimension λ realizes L.

**Construction.** Work with locally nilpotent R-modules and apply J at the end. For each ordinal β let W(β) have basis the finite strictly decreasing sequences of ordinals starting at β, including the root vector rβ indexed by the one-term sequence. Multiplication by t deletes the last ordinal, and t kills the root. These are the equal-characteristic Walker modules. Their height calculation and their use in the Kronecker tube are classical. [Bazzoni–Šťovíček, Construction 1.7, Lemma 1.8 and §§2–3](https://arxiv.org/pdf/1102.3240v1)

For an R-module V define F(0,V) = V and F(γ+1,V) = tF(γ,V), taking intersections at limit ordinals. For W(β), the γth subspace is spanned by the sequences whose last ordinal is ≥ γ. At a successor stage each basis vector ending strictly above γ has a child ending at γ. At limits one intersects subspaces spanned by subsets of a fixed basis. In particular the βth subspace of W(β) is k rβ and the next is zero, so W(β) is reduced. For any reduced Z of dimension < λ, the filtration reaches zero before λ. Indeed, until zero is reached every successor inclusion is strict, since equality gives a t-divisible submodule. Vectors chosen one from each successive difference are linearly independent, so λ strict successor inclusions are impossible.

Take M = W(λ), let E be the direct sum of the W(β) for β < λ, and let p map each summand into M by replacing its initial ordinal β by λ. These images are nested with union M. Regularity of λ puts every collection of fewer than λ basis vectors in one image. The same holds for every subspace of dimension < λ, by taking the supports of a basis. After applying J, one does this at both vertices, so even a small ambient Kronecker submodule lifts into one summand. Let L = ker p. The dimensions of E and M are λ. The differences between the roots in the summands β > 0 and the root in summand 0 give λ independent vectors in L. Every map M → E kills rλ since its components in W(β) do, by the height calculation. Thus p has no section. All three terms are reduced. The preceding proposition and the lifting argument give λ-purity both in Mod A and in C.

Every map W(λ) → Z with Z reduced of dimension < λ kills rλ, since maps preserve the height filtration. Conversely, killing the root gives a direct sum decomposition

> W(λ)/k rλ ≅ ⨁ (W(β) | β < λ).

The summand indexed by β consists of the sequences with second ordinal β. Projection onto any summand yields a map to a reduced module of dimension < λ, and these projections separate elements modulo the root. Hence the common kernel in M is exactly k rλ. Pulling it back along p and applying J proves H/L ≅ S.

**Corollary.** No set of objects of C suffices as targets to recover all ℵ₁-pure kernels by intersections. Choose λ strictly larger than the dimensions of all members of the proposed set and apply the theorem. If targets from T are allowed, the single Prüfer module suffices. For every nonzero element of a locally nilpotent quotient, its cyclic submodule embeds in the Prüfer module, and injectivity extends that map to the whole quotient. In particular a set of targets in T suffices for all these kernels between reduced modules exactly when one of the targets has a Prüfer summand.

## Canonical implications

In the reduced part of a homogeneous Kronecker tube, ℵ₁ is the exact rank at which module purity guarantees an internal kernel. At every uncountable regular λ the common kernel obtained from all smaller reduced targets can exceed a nonsplit λ-pure submodule by exactly one regular simple. This gives an unbounded target dimension requirement in ZFC.
