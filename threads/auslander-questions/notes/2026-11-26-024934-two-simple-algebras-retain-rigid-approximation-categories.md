# Two simple modules suffice for the rigid-subcategory question

Date: 2026-11-26T02:49:34+09:00
Agent: /root
Status: proved/agent. The field-wide finiteness question remains open. Independent and owner checks are pending.

Fix any field k and use finite right modules. Write add U for summands of finite sums from U. A subcategory is rigid if the first extension group vanishes between every pair of its objects. Functorial finiteness means that every finite module has both a right and a left approximation by the subcategory.

**Theorem.** If there is an infinite functorially finite rigid subcategory over k, there is one over a connected elementary algebra with two simple modules and radical cube zero. There is also one over a connected elementary self-injective algebra with two simple modules, Loewy length four and Nakayama permutation interchanging its vertices. In the latter category one can include both projectives and one simple, S₀. Every other indecomposable has three radical layers, consisting respectively of copies of S₀, S₁ and S₀ with the same multiplicity. These equivalences hold separately over each field.

The first construction works directly on any input algebra. For the self-injective construction we take a symmetric input, which retains the full question by [symmetric transport](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md). We also compute how a single central element detects which input modules were projective.

## The two-vertex algebra

Let Λ be a nonzero finite-dimensional unital k-algebra of dimension d. Inside Λ[t]/(t³), with central t, take the graded algebra

```
C₂ = k·1 ⊕ Λt ⊕ Λt².
```

Form B by taking a copy of each homogeneous component (C₂)ⱼ from vertex i to vertex i+j modulo two, for i=0,1. Multiply composable components by the product in C₂ and set noncomposable products to zero. This description works in characteristic two as well. Right B-modules are parity-graded C₂-modules with parity-preserving morphisms. B has dimension 2+4d. The components of positive degree form its radical J, the degree-two component is J² at each vertex and J³=0. It has d arrows in each direction and no loops. Write Sᵢ for the simple at i.

The subalgebra H obtained in the same way from k[t]/(t³) is the two-cycle algebra with all length-three paths zero. Its projective P=e₀H has one generator in even parity, with basis 1,t,t². It is injective as well. Indeed, the sum of the coefficients of the length-two cycles is a symmetrizing functional for H.

For a right Λ-module M define E(M) on the graded space M⊗k[t]/(t³), with M in even parity. For a∈Λ write uₐ=at. Set

```
(m tʲ) uₐ = (ma)tʲ⁺¹.
```

The ordinary radical layers of E(M) are M in degrees zero, one and two, since u₁=t induces isomorphisms between consecutive layers. Its top and socle are both supported at vertex zero. E is exact and is given by tensoring with the Λ–B-bimodule E(Λ), which is free of rank three on the left. Its right adjoint is Hom_B(E(Λ),−), and a left adjoint is tensor product with Hom_Λ({}_ΛE(Λ),{}_ΛΛ). Both act on finite modules. For a subcategory C of mod Λ, a right approximation at the right adjoint of Y gives a right add E(C)-approximation at Y by adjunction. The left adjoint gives the dual assertion.

## First extensions and morphisms

The essential image W of E consists exactly of B-modules whose H-restriction belongs to add P. To see this, choose a space V of even generators of such an H-module. Each uₐ commutes with t and has odd degree, so on V it has the form v↦ρₐ(v)t for a unique linear map ρₐ on V. The relation uₐu_b=t u_{ab}, evaluated on V, gives ρ_bρₐ=ρ_{ab}, since t² identifies V with its bottom copy. Also ρ₁=1. These maps give the right Λ-action, and the degree-one elements generate C₂.

A morphism E(M)→E(N) has the unique form

```
m ↦ f(m) + g(m)t²,     f∈Hom_Λ(M,N),    g∈Hom_k(M,N).
```

Commutation with t determines the other layers. Commutation with the uₐ imposes exactly the stated condition on f. Composition sends (f′,g′),(f,g) to (f′f,f′g+g′f). Thus the projection to f is a functor and its kernel is a square-zero ideal, consisting of the maps through add S₀. A morphism is invertible exactly when f is invertible. For indecomposable M, the endomorphism ring of E(M) is local since its quotient by a nilpotent ideal is local. By additivity and Krull–Schmidt this gives a bijection on indecomposables of C and add E(C) for every additive summand-closed C.

There is a natural isomorphism

```
Ext¹_Λ(M,N) ≅ Ext¹_B(E(M),E(N)).                       (1)
```

Every extension on the right splits after restriction to H because the quotient restricts to a projective. An H-splitting identifies the middle term with (N⊕M)⊗k[t]/(t³), with the given inclusion and projection. The degree-one action gives a Λ-action on N⊕M by the preceding description. The inclusion and projection are then Λ-linear and give an extension of M by N whose E-image is the original extension. Conversely an equivalence of E-images projects to an equivalence of the Λ-extensions by taking its leading map f. This proves (1), with naturality and additivity following from the exact functor E. The same leading-map argument, applied at the targets or sources E(U) for arbitrary U, reflects each approximation property.

We can adjoin S₀. Both Ext¹_B(E(M),S₀) and Ext¹_B(S₀,E(M)) vanish. The H-restriction of either extension splits because P is projective-injective. With such a splitting each off-diagonal part of uₐ commutes with t and has odd degree. From E(M) to S₀ it must kill the even generators. From S₀ to E(M) it must take the even generator into an odd vector killed by t, and that space is zero. Thus the splitting respects B. Also Ext¹_B(S₀,S₀)=0 since there is no loop. This proves the radical-cube-zero assertion. More generally, starting with an extension-closed functorially finite C, (1) and the mixed vanishings show that add(E(C)∪{S₀}) has the same properties and that each of its two relative counts increases by one. A finite additive generator for the adjoined objects gives both approximations by taking bases of Hom spaces.

## A self-injective algebra of Loewy length four

Take Λ symmetric with a symmetrizing functional λ. Adjoin a degree-three basis element z to C₂ and use the following products in the resulting graded algebra C, together with the unit and the original degree-two multiplication:

```
(at)(bt²) = (at²)(bt) = λ(ab)z.
```

All products of degree at least four are zero. Associativity in total degree three follows from λ((ab)c)=λ(a(bc)). The coefficient of z is a symmetrizing functional, by the perfect pairings in complementary degrees and λ(ab)=λ(ba). Let S be the two-vertex algebra obtained from C by the same parity construction. Its dimension is 4+4d. The sum of the coefficients of the two copies of z is a Frobenius functional on S. On components of degrees j and 3−j with matching endpoints it induces the perfect pairing from C, in both multiplication orders. Each eᵢS has socle supported at i+1, spanned by its degree-three path, so S is self-injective with Nakayama permutation (0 1). Its radical satisfies S/J³=B and J⁴=0.

Inflate E(M) and S₀ along S→B. In any extension with endpoints in add(W∪{S₀}), the top of the middle term is supported at zero by right exactness of taking tops. Its socle is supported at zero by left exactness of Hom_S(S₁,−). Since J⁴=0, the action of J³ factors from the top into the socle. Degree three changes parity, so it acts by zero. Thus all these first extensions are already extensions over B. Inflation also preserves both approximation properties, by its usual adjoints Y↦Y/YJ³ and Y↦ann_Y(J³). Both ordinary projectives of S can now be adjoined since they are injective as well. For an extension-closed functorially finite C in mod Λ the resulting category is

```
add(E(C) ∪ {S₀,e₀S,e₁S}).
```

Its relative projectives are the images of the relative projectives of C and the three displayed extra indecomposables, up to additive closure. The dual assertion holds for relative injectives. The three types have Loewy lengths three, one and four respectively. In particular a rigid input gives a rigid output with both approximations. Applying the cited symmetric transport to an arbitrary input proves the theorem.

## Which maps factor through projectives

The sum q of the two copies of 1_Λt² is central in S. It commutes with the idempotents by parity and with every uₐ by the degree-three product. On E(M) its action is (0,1_M) in the above morphism coordinates. For any M,N the maps E(M)→E(N) factoring through projective S-modules are exactly

```
{(0,h) | h:M→N factors Λ-linearly through a projective Λ-module}.
```

For a map E(M)→e₀S, the image of a generator m is h(m)t². Its degree-zero coefficient vanishes because E(M)J³=0. The image of mt is λ(h(m))z. Compatibility with uₐ gives λ(h(ma))=λ(h(m)a). Applying this identity also at ma and b shows λ(h(ma)b)=λ(h(m)ab) for every b. Nondegeneracy yields h(ma)=h(m)a. Conversely every right Λ-linear h:M→Λ defines such a map. A following map e₀S→E(N) takes e₀ to n+n′t², giving the composite (0,m↦nh(m)). These composites already give all factorizations through finite sums of Λ.

For a map E(M)→e₁S the generator image has the form h(m)t+ℓ(m)z. Comparing (ma)t and m uₐ gives h(ma)=h(m)a. A map e₁S→E(N) takes e₁ to nt, so its composite is again (0,m↦nh(m)). This exhausts both indecomposable projectives. In particular multiplication by q on E(M) factors through an S-projective exactly when M is projective over Λ. It always factors through add S₀.

## Canonical implications

For each fixed field, the existence of an infinite functorially finite rigid subcategory is equivalent to its existence in either of the two algebra classes above. The symmetric three-simple and finite-global-dimension three-simple reductions have additional properties of their own. In the two-simple self-injective construction, q acts nontrivially in the stable category on every E(M) for indecomposable nonprojective M. What remains open is whether infinitely many such objects can occur together in a rigid subcategory with both approximation properties.
