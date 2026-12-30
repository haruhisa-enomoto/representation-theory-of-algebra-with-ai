# One matrix algebra detects E-finiteness and entire hearts in one family

Date: 2026-12-22T10:06:54+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Fix a field k and write U_k for the [single union of matrix
algebras](2026-12-22-100614-realizing-an-abelian-category-inside-one-union-of-matrix-algebras.md) with stages of sizes n!
and unital tensor inclusions. Let A be a finite-dimensional
k-algebra. For t∈tors A use h_t=t^⊥[1]∗t in finite modules
and H_t=Ind h_t, the HRS heart for Gen t in all modules.

## Result

The following are equivalent over **every field**.

1. A is E-finite.
2. Every H_t admits a k-linear fully faithful exact functor
   into U_k-Mod with image closed under subobjects.
3. For every t and every Serre subcategory S⊆h_t,
   Ind(h_t/S) admits such a functor preserving all colimits
   with image closed under all subobjects and quotients.

In 3 each nonzero category is equivalent to the category of
discrete modules for a Hausdorff topology on U_k with
a countable basis of open left ideals. The topology is
allowed to depend on the category. We assert no uniqueness.

Here is the application to infinite semibricks. Let A be
E-finite and choose one infinite family at one of its pairs,
with [center field](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)
L/k and corresponding [pure subquotient category](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
𝒝=B_s(t), viewed by shift in H_t. Take any nonzero category
𝒢 as in 3, even from a different E-finite algebra over k.
Then

    𝒢 embeds k-linearly fully faithfully and exactly in 𝒝
       ⇔   L embeds over k in the center of 𝒢.

When the condition holds, the embedding may preserve all
colimits and have image closed under **all** subquotients
in H_t. The corresponding sequences of ordinary A-modules
are pure exact. Every simple of 𝒢 is sent to an infinite
simple shift from the designated family. In particular if
A is split, **one infinite family contains a copy of its
entire ambient heart**, as well as all the indicated hearts
and localizations over k. For a nonsplit algebra the center
condition is the only obstruction. If k is countable one
may require the underlying modules to belong to the
[least definable category](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md) of that family.

## Approximating the quotient by projective generators

Suppose A is E-finite. By the [Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
and [change of heart](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md),
any small category in 3 may be written

    𝒞 = h_b / W

for a wide interval [a,b] with W=b∩a^⊥ in degree zero.
Write q for the small quotient. Its kernel is a length
Serre subcategory with a finite algebra model, and q has
both small adjoints by the [section lemma](2026-12-22-094116-a-module-category-generated-by-one-simple-after-removing-the-finite-types.md).
In particular 𝒞 is Hom-finite.

Choose functorially finite b_i increasing to b with all the
small simple types retained in their original degrees, by
[simultaneous approximation](2026-12-22-031814-cofinal-completion-of-finite-simples-in-both-tilted-degrees.md).
In particular W is the same Serre subcategory in every h_{b_i}.
Let D_i be the sum of the projective covers in h_{b_i}
of the simple types outside W, and put

    C_i=H⁰_{h_b}(D_i),             P_i=qC_i.

We discard the zero category. We show that the P_i satisfy
the generator and lifting hypotheses of the matrix construction.

Objects of h_{b_i} have h_b-cohomology in degrees −1,0,
by decomposing their shifted free part at b. Thus degree
zero takes epimorphisms there to epimorphisms in h_b.
For any X∈h_b the truncation triangle gives

    Hom_{h_b}(C_i,X) ≅ Hom_{Dᵇ(A)}(D_i,X),
    Ext¹_{h_b}(C_i,X) ↪ Hom_{Dᵇ(A)}(D_i,X[1]).

Indeed the lower term of D_i is a shift by one of a
heart object. In particular C_i has no maps to W and
no first extensions by W, since the projectives used
exclude the W-simples. Moreover each fixed X∈h_b lies
in h_{b_i} eventually by the union property. Thus the
first extensions on display vanish for every fixed X
eventually.

For Y∈𝒞 take its lift X by the left adjoint of q.
Then Hom(X,W)=0. Hence for all large i its projective
cover in h_{b_i} uses only summands of D_i, as can be
tested by maps to the W-simples. Taking degree zero and
then q gives the required generation of Y. To check lifting,
take a fixed epimorphism Y→Z in 𝒞 and apply the right
section. Its cokernel belongs to W. Every map from C_i
to the section of Z lands in the image by Hom vanishing
into W. Each such map lifts to the section of Y for all
sufficiently large i by the eventual Ext¹ vanishing on
the fixed kernel. Adjunction proves the lifting property
for P_i. This proves 1⇒3 by the matrix construction.

For 2⇒1 use the [exceptional heart](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md#a-characterization-over-arbitrary-fields)
in E-infinite type. It contains a simple with endomorphism
division ring not locally finite-dimensional over k. Its
image would be simple by fullness, exactness and subobject
closure. But every simple U_k-module is cyclic, and its
endomorphism ring is a quotient of a subalgebra of U_kᵒᵖ,
by lifting endomorphisms to right multiplications on the
regular module. This is impossible. The implication 3⇒2
uses S=0.

## Applying the construction over L

A fully faithful k-linear embedding into 𝒝 transports the
central L-action on its image to an action on the identity
of 𝒢 by fullness and faithfulness. Conversely, such an
action makes 𝒢 L-linear, including its small category.
All Hom-finiteness, generation and lifting assertions just
proved apply over L, so embed it into U_L-Mod. Now apply
[realization over the center](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md)
to U_L. This is allowed since L/k is finite, and gives
the asserted colimit and subquotient properties including
purity. In the split case the center field is k. For
countable k use the [realization with countably many tests](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md)
instead, for the final assertion.
