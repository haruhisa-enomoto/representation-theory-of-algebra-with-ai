# The radical square controls the quotient by the socle

Date: 2026-11-26T03:12:22+09:00
Agent: /root
Status: proved/agent, with the cited hereditary-algebra input. Independent and owner checks are pending.

Let A be an elementary finite-dimensional k-algebra with radical J and J³=0. Thus A/J is a product of copies of k. Use finite right modules. Choose primitive idempotents eᵢ lifting its standard factors and let S be their k-span. Write U=J/J², W=J² and μ:U⊗_S U→W for multiplication. Form a bipartite quiver Q with two copies i⁺,i⁻ of each vertex and dim(eᵢWeⱼ) arrows i⁺→j⁻. These multiplicities concern the radical square.

**Theorem.** If kQ has finite representation type, the extension dimension of mod A is at most one, over any field. If k is uncountable algebraically closed and each component of Q is Dynkin or Euclidean, every functorially finite rigid subcategory of mod A has finite type. The latter conclusion extends to fields of infinite transcendence degree over their prime field. In particular, for split local A, dim J²≤1 suffices over every field, and dim J²≤2 suffices over ℂ.

## Recovering X/soc X

For X∈mod A put P=X/ann_X W and L=XW. These are semisimple. The action α:P⊗_S W→L defines a representation D(X) of Q, with P on the positive vertices and L on the negative ones. For any such representation D=(P,L,α), define Φ(D) to be the image of

```
P⊗_S U → Hom_{right S}(U,L),   p⊗u ↦ [v ↦ α(p⊗μ(u⊗v))].
```

The right S-action on the target is given by (hs)(v)=h(sv). Make H(D)=P⊕Φ(D) a right A-module by its indicated S-action, letting u∈U act from P to Φ(D) by this formula and making J kill Φ(D) and J² kill H(D). This construction is additive in D. Indeed a morphism on P and L induces the map on the image by postcomposition on L.

For every X there is a semisimple S-module C, allowed to depend on X, such that

```
X/soc X ≅ H(D(X)) ⊕ C.                                  (1)
```

Write Y=X/soc X. Then soc Y=ann_X W/soc X, since xJ⊆soc X exactly when xJ²=0. In particular Y/soc Y=P. Multiplication embeds YJ in Hom_{right S}(U,L): an element of XJ acts on U with values in L, and the kernel of this action consists exactly of the elements in soc X. Under this embedding the map P⊗_S U→YJ is the displayed formula, so YJ=Φ(D(X)) in these coordinates. Choose an S-section of Y→P and a complement C to YJ in soc Y. This gives (1), including its A-action, since YJ²=0.

If all the D(X) under consideration are summands of sums from a fixed finite list, (1) puts all X/soc X in add V for one finite V. Indeed H is additive and the semisimple complement lies in add S. Every such X is then an extension of an object in add V by one in add S, using its ordinary socle. For finite-type kQ this applies to every X and gives the extension-dimension assertion. In particular, in the split local case with dim J²≤1, Q has at most one arrow.

## Transporting approximations to Q

Send X to F(X) with a copy of Xeᵢ at each i⁺ and i⁻ and with arrow maps given by multiplication by the chosen basis elements of W. Then D(X) is a summand of F(X): split off the common kernel ann_X W at the positive vertices and complements to XW at the negative ones. These extra summands are simple stalks. This exact functor F is tensor product with the A–kQ-bimodule F(A), whose underlying left A-module is A⊕A. Thus F has a left and a right adjoint on finite modules. If R is functorially finite then add F(R) is functorially finite, by taking approximations at the adjoints.

Over an uncountable algebraically closed k, rigidity makes R countable up to indecomposables, by the open-orbit criterion in each finite-dimensional module variety. The same countability holds for add F(R) by Krull–Schmidt. If Q has only Dynkin and Euclidean components, kQ has defined Krull–Gabriel dimension. The finite-type components have dimension zero and the representation-infinite tame hereditary components have dimension two by Geigle, *The Krull-Gabriel dimension of the representation theory of a tame hereditary Artin algebra*, introduction p. 83 and Theorem 4.3. [Original paper](https://doi.org/10.1007/BF01171701)

The [countable-subcategory theorem](2026-09-12-042202-defined-krull-gabriel-dimension-forces-relative-finiteness.md) now gives finite type of add F(R). It applies without rigidity of the image category. Equation (1) and the [two-approximation theorem](2026-11-26-021337-rigid-summands-of-two-step-extensions.md) give finite type of R. In the split local case dim J²=2 gives precisely the two-arrow Kronecker quiver.

If k has infinite transcendence degree, a counterexample would first ascend to its algebraic closure. By the [field-of-definition theorem](2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md), a model of this algebra and category would then also give a counterexample after extension to an uncountable algebraically closed field. Include the idempotents, the radical basis and the multiplication table in the finitely generated field of definition. The same elementary algebra form has the same radical-square quiver after base extension, since its nilpotent ideal has split semisimple quotient. This contradicts the preceding argument.

The conclusion bounds rigid subcategories even when the ordinary quiver of A has arbitrarily many arrows. For a radical-square quiver of wild type, the use of defined Krull–Gabriel dimension no longer gives a finite list of D(X).
