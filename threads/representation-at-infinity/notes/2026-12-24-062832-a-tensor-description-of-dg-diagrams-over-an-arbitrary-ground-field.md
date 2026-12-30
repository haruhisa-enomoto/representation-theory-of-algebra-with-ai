# A tensor description of dg diagrams over an arbitrary ground field

Date: 2026-12-24T06:28:32+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use a finite-dimensional algebra A over any field k. Let J=rad A,
S=A/J, and 𝒟_A be the natural dg enhancement of Dᵇ(A-mod) on
finite left modules. Fix any small k-linear dg category 𝒞.
This extends the [map calculation for a split basic source](2026-12-24-062029-the-maps-between-dg-modules-on-the-bounded-category.md)
without a choice of vertex algebra. It gives a dg comparison
and will be used to take a dual of 𝒟_A and its quotients.

## 1. The category on the coefficient side

Let 𝒫(A,𝒞) have as objects right dg 𝒞-modules M with a commuting
right A-action satisfying the following.

* M is projective as a **graded** module for the two actions
  together, that is a retract on graded modules of a sum of
  shifts of h_Y⊗ₖ A with h_Y=𝒞(−,Y).
* The reduction M/MJ is homotopically projective for the right
  S and 𝒞 actions together. This means that maps respecting both
  actions into any objectwise acyclic module are null-homotopic,
  also with shifts.

Use the usual dg complexes of all maps respecting both actions.
In particular no localization at quasi-isomorphisms of M is made.
Both conditions are preserved by shifts and cones. Write 𝒟dg
for the dg category of derived diagrams on 𝒟_A with values in
right dg 𝒞-modules, modeled by homotopically projective diagrams.
Use small skeletons and a larger universe for module categories.

**Theorem.** There is a quasi-equivalence, allowing zigzags,

    𝒟dg ≃ 𝒫(A,𝒞).                                                      (1)

The correspondence on ordinary bounded complexes X and homogeneous
A-linear maps is

    X ↦ M⊗_A X,                                                        (2)

including on maps in M, with the usual tensor signs. In particular
quasi-functors from 𝒟_A to 𝒞 correspond to objects for which
(2) is quasi-representable on every X. If 𝒞 is pretriangulated
and H⁰(𝒞) is idempotent complete it suffices to test this on S,
by thick generation.

## 2. Evaluating free attachments

Use the [absolute bar model](2026-12-24-055354-exact-windows-and-ranks-with-prescribed-error-in-a-dg-quotient.md#3-recovering-a-complex-over-a-nonsplit-algebra)
𝒯 for 𝒟_A. Its graded maps X→Z are the tensor algebra on A^*
in degree one tensored with all k-linear graded maps X→Z.
The differential uses multiplication, actions and internal
differentials as in the cited proof. Restrict to diagrams F
resolved by free attachments with pieces shifts of

    𝒯(X,−)⊗ₖ h_Y.

They give a full dg model of 𝒟dg by [the free resolutions](2026-12-24-062029-the-maps-between-dg-modules-on-the-bounded-category.md#2-evaluation-on-the-regular-module).
In detail the inclusion into homotopically projective diagrams
is a quasi-equivalence since a quasi-isomorphism between such
objects is a homotopy equivalence. Extension along an equivalence
of dg models on resolved diagrams preserves free attachments
and has objectwise quasi-isomorphic unit, hence is quasi-fully
faithful by adjunction and essentially surjective as there.

Evaluation M_F=F(A) defines a dg functor to 𝒫(A,𝒞). Indeed
the formula

    M_F⊗_A X → F(X),          m⊗x ↦ (−1)^{|m||x|} F(j_x)m,              (3)

for j_x:A→X given by x∈X homogeneous, is an isomorphism by
the same graded coordinate argument as for the absolute bar
model. On graded modules each attachment splits and each free
piece at A is graded free for both actions together. Its reduction
is the corresponding free piece evaluated at S. The complex
𝒯(X,S) splits as a complex of right S-modules into projectives
with zero differential and contractible pairs, by semisimplicity
of S. After tensoring with h_Y these are homotopically projective
over the two actions. Extend homotopies successively over the
attachments to get the second requirement on M_F.

## 3. The right adjoint on the bar model

For M in 𝒫(A,𝒞) use the diagram on 𝒯

    H_M(X)=Hom_{Aᵒᵖ}(𝒯(X,A),M),

with the dg action in X by signed precomposition. The Hom uses
products, taken at each Y of 𝒞. This is the ordinary dg right
adjoint to evaluation with the right A-action. Explicitly a
homogeneous joint map v:F(A)→M of degree r corresponds to the
transformation whose component on x∈F(X) evaluated on u:X→A
is

    (−1)^{|u||x|} v(F(u)x),

where x is homogeneous at a test object of 𝒞. The signs come
from interchanging x and u. Equivalently curry the evaluation
𝒯(X,A)⊗F(X)→F(A) followed by v. The inverse evaluates at 1_A.
This is an isomorphism of Hom complexes by the dg action and
unit laws, including the graded right 𝒞-action on the internal
Hom.

On the ordinary dg category of bounded A-complexes there is
a natural quasi-isomorphism

    H_M(X) → M⊗_A X                                                     (4)

given by contracting with 1_X under
𝒯(X,X)=𝒯(X,A)⊗_A X. Indeed 𝒯(X,A) is bounded below with
terms finite free as right A-modules, and M(Y) is termwise
right A-projective. The proof by [product totalization](2026-12-24-062029-the-maps-between-dg-modules-on-the-bounded-category.md#3-why-evaluation-gives-every-map)
applies word for word with the absolute bar model. The dual
of 𝒯(X,A) resolves X via 1_X, as seen by testing with Dₖ A.
Tensoring this resolution with M(Y) using products computes
ordinary tensor with X by solving downwards along the bounded-
above acyclic cone. This last point is essential for unbounded
M(Y). Naturality on homogeneous maps follows from the length-zero
coordinate formula. For the transformation adjoint to v the
composite with (4) is v⊗1_X under (3). This follows by expanding
1_X=Σ u⊗x as in the same product calculation. In particular for
X=A the map (4) is evaluation at 1_A.

For a resolved G take M=M_G. The adjoint G→H_{M_G} of 1_{M_G}
is a quasi-isomorphism by (3)–(4). Applying Hom from a resolved
F and using the dg adjunction proves quasi-full faithfulness of
evaluation.

Finally for arbitrary M in 𝒫(A,𝒞), take a free attachment resolution
F→H_M. Its adjoint v:M_F→M is a homotopy equivalence respecting
both actions. Indeed by (3)–(4) the reduction v⊗_A S is a
quasi-isomorphism. On the cone the reduction therefore contracts
for both actions by the second requirement of Section 1. Lift
a contracting homotopy as a graded map on the cone by the first
requirement. Its commutator with the differential is a chain
endomorphism equal to 1 modulo J, hence invertible by nilpotence.
Composing the lift with this inverse contracts the cone. This
proves density and (1). The same adjunction and (4) identify
the comparison on (2), without choosing any splitting of A→S.
