# Gorenstein-projectives as representations with coefficients in the category of a space

Date: 2026-12-16T14:49:03+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let k be a field, Y a based simply connected closed oriented smooth
manifold of dimension a, and B=C_*(ΩY;k) in nonpositive cochain
degrees. Write

    𝒱_B = D_fd(B),             𝒬_B = per B / 𝒱_B

for left modules. The quotient is the enhanced Verdier quotient.
It is Hom-finite and (a−1)-Calabi–Yau by Poincaré duality and the
[Serre criterion](2026-12-16-144716-the-domain-and-image-of-serre-duality-in-the-singularity-category.md). Take the [CM-free
parameters](2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md) for the initial construction and the
[Poincaré product](2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md) for Y, increasing d if
necessary. The dg algebra of the initial construction is T.
Put U=T⊗B, c=d+a, and let R_Y be the resulting ordinary algebra with
finite left and infinite right regular injective dimensions. Recall
that its left singularity category is 𝒮_Y≃per U / D_fd(U).
Denote the stable category of **all finite** Gorenstein-projective
left R_Y-modules by 𝒢_Y.

View T as a dg category on its vertices. Write Rep(T,𝒟) for coherent
left representations in a k-linear enhanced category 𝒟. Thus a vertex
is assigned an object, a degree-zero arrow a map, and negative
generators can specify homotopies and higher homotopies. Mapping
complexes are derived natural transformations. Equivalently these
are T-modules in the category of right dg modules on 𝒟 whose values
at vertices are representable, with the derived module convention.

**Theorem.** There is an enhanced equivalence

    𝒢_Y  ≃  Rep(T,𝒬_B).                                              (1)

In the middle category 𝒮_Y this is exactly the full subcategory
represented by modules perfect on restriction to B. For such a module
P the equivalence simply sends all the vertices and arrows to the
quotient over B. Moreover for E perfect over B, at vertex i,

    RHom_{𝒮_Y}(T e_i ⊗ E,P) ≃ RHom_{𝒬_B}(E,P_i).                     (2)

With v the shifted right Serre embedding for T and v_B=v⊗id, the
right Serre functor of (1) is v_B[c−1], pairing even against 𝒮_Y.
For the one-step matrix T₀ it acts on the vertex objects by

    (𝕊P)_i ≃ ⊕_j P_j[c−1]^{(T₀)_{ij}}.                              (3)

For an initial power use that power of T₀. The functor includes the
substitution on arrows. Every nonzero object of (1) has only finitely
many successive left Serre duals, even in 𝒮_Y.

In particular for a point (1) vanishes. For Y=S^{p+1} it is the
**entire** [Laurent category](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md) of T-modules perfect
over the graded algebra k[t,t⁻¹] with |t|=−p. Every finite
Gorenstein-projective without projective summands is periodic, of
period dividing 2p, or dividing p if p is even or char k=2. In
particular in this family all the nonprojective indecomposable
Gorenstein-projectives have almost split sequences ending at them
in their exact category, with no backwards-infinite chain of
successive Auslander–Reiten predecessors in the direction of inverse
translation. The analogous assertion about triangles holds in (1)
for every Y.

## 1. Why precisely the B-perfect objects occur

For P perfect over U the [fibre test](2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md#3-the-fibre-test)
says that its class is in 𝒢_Y exactly when k⊗_B P represents a
Gorenstein-projective in the initial singularity category. By CM-freeness
this means k⊗_B P is finite-total. Since P restricted to B is bounded
above and locally finite, this says precisely that it is B-perfect.
Indeed H⁰B=k, so vanishing of all but finitely many groups after
tensoring with k detects perfection by the projective cover argument,
or its dual Hom test. Conversely every B-perfect T-module is U-perfect:
apply the finite diagonal of T to build it from the free T-module on
its underlying B-object. This proves the assertion inside 𝒮_Y.

## 2. A localization lemma for representations

The following proof needs only B smooth connective and locally finite,
and T smooth connective and locally finite with a triangular presentation
on **finitely many** vertices and arrows of nonpositive degrees. The
underlying graded category is free and the differential of each arrow
uses earlier arrows. Our T has such a model. Use the finite word
diagonal for L and its dual for Θ_L. Tensor its right side with P_f,
which is a sum of vertex projectives on the right with the strict
matrix action on the left. This gives finite triangular free bimodule
cells over the vertices for M=Θ_L P_f[d−1]. The diagonal filtration
gives the ordering and large d makes the new letters negative.
Adjoining these to L presents T.

For any two T-modules P,Q perfect over B, put P_r=τ_{≤−r}P. This
truncation over U restricts to the same truncation over B, since
restriction is t-exact. The P_r are still perfect on both sides by
smoothness and the finite cones. By the left fractions formula in
the [truncation argument](2026-12-16-144716-the-domain-and-image-of-serre-duality-in-the-singularity-category.md#1-pairings-and-truncations),

    RHom_{𝒮_Y}(P,Q)
      ≃ colim_r RHom_{Tᵉ}(T,RHom_B(P_r,Q))
      ≃ RHom_{Tᵉ}(T,RHom_{𝒬_B}(P,Q)).

Here direct sums over the vertices are understood, with the two
T-actions on the Hom complexes. The first formula is the
diagonal formula for derived transformations, obtained by resolving
the T-action with its two-sided bar complex. The second uses compactness
of the T-diagonal and the same fractions formula over B. The comparison
is induced by the quotient on the vertex objects: the tail arrows are
maps with T-action, inverted in the quotient. This proves full
faithfulness.

Here is the lifting argument for essential surjectivity. Choose
perfect B-representatives E_i of the finitely many vertex objects
in 𝒬_B. Write E_{i,r}=τ_{≤−r}E_i. For each r consider the finite list
of **diagrams** (one per i)

    E_{i,r} ← E_{i,r+1} ← E_{i,r+2} ← ⋯

in B-modules. Let 𝒟_r be the dg endomorphism category of this list,
with derived mapping complexes truncated to degrees ≤0 using cycles
in degree zero. Restriction of diagrams gives 𝒟_r→𝒟_{r+1}. The
following two facts include the compatibility with composition.

* Evaluation at the first term identifies 𝒟_r up to equivalence with
  the connective endomorphism category of the list of E_{i,r}.
  For a finite diagram just add one last arrow at a time. To lift a
  transformation past E_{i,l+1}→E_{i,l} one takes the homotopy pullback
  against

      RHom_B(E_{i,l+1},E_{j,l+1}) → RHom_B(E_{i,l+1},E_{j,l}).

  This map is an equivalence after connective truncation by the
  t-structure, since the removed cohomology is in degree −l.
  The pullback formula uses that a chain is freely generated by
  consecutive arrows. Connective truncation preserves these limits
  when taken into connective complexes. Taking the limit over finite
  diagrams proves the assertion for the entire tail.
* In 𝒬_B all the displayed arrows are invertible, with a compatible
  identification of these diagrams with the constant diagrams E_i.
  Thus there is a compatible comparison from 𝒟_r into the connective
  endomorphism category of the E_i in 𝒬_B. On passing to the filtered
  colimit it is an equivalence. In degrees ≤0 this is just

      colim_r Hom_B(E_{i,r},E_{j,r}[l])
        = colim_r Hom_B(E_{i,r},E_j[l])
        = Hom_{𝒬_B}(E_i,E_j[l]),          l≤0,

  by the t-structure and the fractions formula. These comparisons
  respect the products by construction with diagrams.

One can throughout use derived diagrams and homotopy coherent
functors, or dg models and quasi-isomorphisms on mapping complexes.
For specificity, replace a diagram by a cofibrant diagram of modules
to compute derived maps. The enriched category of such diagrams
computes the indicated endomorphisms. Restriction to a tail and
evaluation induce the derived operations above. On the quotient
diagrams the compatible arrows to the constant diagrams give the
comparison by equivalences.

A representation of the connective T lands in the connective
truncation of the endomorphism category. It therefore lifts to a
𝒟_r for some r. Indeed mapping out of a finite triangular free dg
category with vertices fixed commutes with filtered colimits:
adjoin the arrows successively, each time choosing a primitive
of the prescribed differential, i.e. a homotopy fibre in mapping
spaces. This uses finitely many finite limits. Equivalently the
finite free cells give a cofibrant presentation with finitely many
generators and differential equations. Evaluating at r now gives
the required T-action on the E_{i,r} in perfect B-modules. A coherent
action there is a U-module, for instance by the bar construction on
the action, with those underlying vertex objects. It is B-perfect.
This proves (1). The lifting argument uses connectivity essentially
to preserve all the arrows at a **common** cutoff.

## 3. Testing from the ambient generators

For (2) one cannot simply restrict the source to a perfect B-module.
Instead take the fibre of the quotient on maps. It is the complex of
factorizations through D_fd(U), a derived tensor of the two restricted
Yoneda modules over that category, by the [quotient
formula](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#2-the-graded-maps-in-the-left-quotient).
The finite category is generated by exterior products V⊗W of finite
T and B objects. This follows from the simples and Künneth as in
the Poincaré product. On these products the factors are

    RHom_T(V,RHom_B(W,P)),         e_i V ⊗ RHom_B(E,W).

Now RHom_B(W,P) is finite-total, as P is B-perfect and W finite.
Indeed D RHom_B(P,W)≃RHom_B(W[−a],P) by the perfect diagonal and
Θ_B≃B[−a]. Thus the derived tensor in the variable V evaluates by
Yoneda, leaving RHom_B(W,P_i) and RHom_B(E,W). Tensoring these over
𝒱_B gives exactly the fibre over B. The ordinary maps before taking
the quotient are identified by induction, with the same composition
map. This proves (2).

## 4. Duality and the end of each backward orbit

We have Θ_U[c]⊗−=h⊗id and its fully faithful right adjoint is v_B,
by Poincaré duality. It acts on the underlying B-objects by the row
formula (3) before shift, by the [tensor calculation](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md)
or by adjunction on the vertex projectives. In particular v_B preserves
B-perfection. Apply the [Serre criterion](2026-12-16-144716-the-domain-and-image-of-serre-duality-in-the-singularity-category.md) to get
(3) against all of 𝒮_Y. A left dual in 𝒮_Y of a B-perfect object
must also be B-perfect. Indeed if v_B Q is isomorphic modulo finite
objects to such a representative up to shift, it is B-perfect by
roofs with finite cones. Then Q is B-perfect by the unshifted row
formula, since every vertex occurs.

For a nonzero representation in (1) sum the dimensions of the
degree-zero endomorphisms of its vertex objects in 𝒬_B. The result is
a positive finite integer. Under (3) it increases by at least the
least column sum of T₀ as a factor, simply by counting the diagonal
blocks. Thus there is no infinite sequence of predecessors. Inside
𝒢_Y a left dual would likewise have to be a predecessor, by the
right Serre pairing and Yoneda.

The equivalence for the sphere follows from the [Laurent
calculation](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md#1-laurent-extension), since B-perfect
objects have finite cone on multiplication by t² and conversely.
The period of objects passes to ordinary modules after removing the
projectives. The [almost split triangle argument](2026-12-16-124905-periodic-syzygies-with-exponentially-growing-auslander-reiten-translates.md#2-the-two-ends-of-an-auslander-reiten-triangle)
applies to every indecomposable in (1), as does its realization by
an almost split sequence in the Frobenius category. In particular
the translation there is 𝕊[−1], so the same growth test on vertex
endomorphisms excludes infinitely many inverse translations.
