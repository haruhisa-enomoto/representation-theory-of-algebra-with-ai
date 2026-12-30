# When a large brick is simple in a wide interval

Date: 2026-12-25T11:28:59+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Use arbitrary right modules over a ring. In Tors the classes are
closed under quotients, extensions and arbitrary set-indexed sums.
All operations below use classes defined by the stated properties,
with the usual large-category convention. One can equivalently work
in a larger universe. A torsion class has a radical, the sum of all
its submodules in a given module, with torsion-free quotient. For
U⊆V in Tors the heart is V∩U^⊥, and the interval is wide when the
heart is closed under kernels, cokernels and extensions in modules.
All perpendiculars use Hom. Let H be a brick.

## Three levels of the classical statement

1. There is always a cover

       M = {}^⊥H  ⋖  M ∨ Tors(H).

   Indeed all proper quotients of H are in M by brickness. A torsion
   class properly containing M contains a nonzero image in H. Taking
   the extension by the corresponding quotient shows it contains H.
   Dually J=Tors(H) has lower cover J∩M, since proper submodules of H
   receive no nonzero maps from H or from J. Both hearts contain H.
   Compare the [large irreducibles argument](../../brick-semibrick-bicompact/notes/2026-12-22-040929-arbitrary-orders-of-completely-irreducible-large-torsion-classes-inside-one-brick.md).
2. If one uses quotient- and extension-closed classes with only finite
   sums required, the analogous cover at M always has wide heart
   Filt(H), using finite filtrations. Its upper endpoint is
   Filt(M∪{H}), by taking images of filtrations in quotients. The
   same cover proof applies. In M^⊥ any nonzero map from H is monic
   and has cokernel in M^⊥. For the latter assertion, the inverse
   image of a nonzero M-submodule of the cokernel would admit a
   nonzero map to H, since it is a nonzero submodule of an M-free
   object. The map restricts nontrivially to H and hence splits
   the inclusion, putting a nonzero M-submodule in the original
   object. This proves the heart formula by induction. Finite
   filtrations by one brick are wide by the finite-step argument below.
   They are the smallest wide subcategory containing H.
3. With arbitrary sums required, even existence of *some* wide interval
   with simple H has a further condition. A wide **cover** requires
   a second condition.

## An exact test at a prescribed lower endpoint

Fix U∈Tors and write F=U^⊥. Apply the cokernel definition from
[Enomoto, Monobrick](https://arxiv.org/abs/2005.01626v3)
(TeX,
lines 862–883) to this large torsion-free class:

    W(F) = {Z∈F : coker(Z→Y)∈F for all Y∈F and all such maps}.

Let C consist of the modules admitting an ordinal filtration by H,
using unions at limit ordinals. Put V=U∨Tors(H). The following are
equivalent.

1. Some wide interval with bottom U has H simple in its heart.
2. H∈F, all proper quotients of H belong to U, and C⊆W(F).
3. [U,V] is wide with heart C, in which H is the unique simple
   up to isomorphism.

Under these conditions **some wide cover with bottom U and simple
H exists iff [U,V] itself is a cover**, equivalently iff

    Hom(Y,H) ≠ 0 for every nonzero Y∈C.                           (1)

In particular failure of (1) rules out a wide cover at *any* bottom.

Proof. Suppose the larger interval [U,V'] works and write W=V'∩F.
The heart is closed under sums since sums embed into products.
Wideness gives closure under directed unions by the sum-cokernel
description of colimits, so C⊆W. For a proper quotient of H,
divide out its U-radical. The remaining quotient lies in W and
must be zero by simplicity. Moreover W⊆W(F). Indeed for Z∈W and
a map Z→Y∈F its image belongs to W. If Y/im has a nonzero
U-submodule, its inverse image lies in W by extension closure of
V' and subobject closure of F. The cokernel of the image inclusion
in this inverse image would be in both W and U, impossible.
This proves 2.

Under 2 every nonzero map H→Y with Y∈F is monic. Thus C is wide
with H its only simple type by the
[transfinite filtration criterion](../../brick-semibrick-bicompact/notes/2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md).
For clarity the argument works over any ring. A nonzero map H→Y∈C
lands first in a successor step of a filtration. Indeed one nonzero
element of H detects containment in each stage by applying monicity
to the quotient by that stage, still in C. Projection onto the first
such factor gives a nonzero endomorphism of H. Quotienting by the
image deletes exactly one step. For a map between filtered objects
factor out the images of successive source stages. At a successor
the induced map out of H is zero or deletes one target step. At
limits the kernels on each original factor are increasing unions
of submodules each zero or the whole factor, so each surviving
factor is still H. The induced filtrations on kernel, image and
cokernel have factors zero or H. Splicing gives extension closure.
Every nonzero filtered object contains a copy of H, which gives
the simple assertion. With finite filtrations the first successor
step exists automatically, proving the finite assertion above.

Certainly C⊆V∩F. Every nonzero Y in V∩F receives a nonzero map
from H, since otherwise {}^⊥Y contains U and H and hence V.
Take a copy of H and continue in the quotient. At each stage the
submodule built so far belongs to C, including at limits. Its
inclusion has cokernel in F by 2, and the cokernel is still in V.
The process exhausts Y since its submodules form a set. Thus 3
holds, and 3 implies 1.

Any cover as in 1 has upper endpoint V by minimality. Under 3 an
intermediate torsion class strictly containing U contains a nonzero
Y∈C by dividing out the U-radical of a member outside U. If (1)
holds, Y maps onto H by simplicity and wideness, proving equality
with V. Conversely failure gives U⊊U∨Tors(Y)⊆V∩{}^⊥H⊊V.

## The finite-type case and the original ordinary join label

If F is closed under directed colimits, condition 2 just says that
H is almost torsion at U. In other words H∈F, every proper quotient
is in U, and for every embedding of H in a member of F the cokernel
lies in F. To check sufficiency, C⊆F by induction. For a map from
a filtered object to Y∈F divide Y by the images of successive stages.
At a successor the map from H is zero or monic with cokernel in F.
At a limit use closure under directed colimits. This proves C⊆W(F).

For a right brick H over an Artin algebra put s={}^⊥H∩mod A
on the right. The [ordinary join label](2026-12-23-135035-one-opposite-side-brick-for-an-ordinary-join-irreducible.md)
on the left, when M(H) is directed, is D(s^⊥∩mod A). Take

    U = Gen s,      F=s^⊥ in all right modules.

Here Gen means quotients of sums, equivalently directed unions of
finite s-submodules. This is a torsion pair by the argument in the
linked proof. F is closed under directed colimits by finite
presentation. Hence when H is almost torsion the desired interval
is [Gen s,Tors(s∪{H})], as in
[brick-semibrick-bicompact:199](../../brick-semibrick-bicompact/notes/2026-12-22-040808-large-torsion-classes-generated-by-infinite-simples-over-the-finite-lattice.md).
For infinite H both endpoints restrict to s. Indeed any finite
quotient of H is proper and lies in s, so V is contained in
{}^⊥(s^⊥∩mod A). The same restriction holds for the cover at M in
the first paragraph for **any** infinite H: finite quotients of H
have zero Hom to H by brickness and finite quotients of modules of
M are again in M. These large intervals are distinct constructions
from the arrow in the ideal completion.

In particular a single almost torsion representative exists when
the directed finite monobrick has a countable cofinal subset. More
generally the aligned-embedding case of the single-brick proof works.
Indeed in both constructions the maximal object H over E has H/E
in U, all proper quotients in U and H in F. For H⊆Y∈F the inverse
image P of any U-submodule of Y/H has P/E in U, so maximality gives
P=H. Thus H is almost torsion. Over a finite-dimensional algebra,
even without a single such representative, all almost torsion
simples at s jointly recover s by the
[joint-test theorem](../../brick-semibrick-bicompact/notes/2026-12-22-040104-ordinary-irreducibles-via-joint-hom-tests-on-almost-torsion-semibricks.md).
For a non-complete label these simples are infinite. Claim 199 gives
the wide interval using that entire semibrick. It does not imply
that any one of them realizes every test.

## Why a wide cover is stronger

If Ext¹(H,H)≠0 and Ext²(H,−)=0 then (1) fails. Start with Y₁=H.
Given Y_n with Hom(Y_n,H) generated over End H by an epimorphism
p_n, form an extension of H by Y_n pushing out by p_n to a fixed
nonsplit self-extension of H. This is possible by Ext² vanishing
on ker p_n. The connecting map on Hom(Y_n,H) is injective since
End H is a division ring. Thus every map Y_{n+1}→H factors through
the new projection p_{n+1}:Y_{n+1}→H. The union of this tower is
a nonzero H-filtered module with no nonzero map to H.

Both the positive interval result and this obstruction occur at a
single ordinary non-complete join label, as shown in the
three-arrow example below. A second representative of the very
same label fails even the wide interval condition.

## The same finite tests with opposite behavior for wide intervals

Use the three-arrow Kronecker algebra over any field k, taking the
opposite if needed to read representations as right modules. We use
the first-boundary construction of
[brick-semibrick-bicompact:81](../../brick-semibrick-bicompact/notes/2026-11-28-073222-two-large-kronecker-embeddings-with-the-regular-modules-between-them.md).
Here are the precise inputs. Write P_i for the preprojectives starting
with the sink simple. Finite modules split into a sum of preprojectives
and a module in s, the class with no preprojective summand. There are
no maps from s to the preprojectives, and all proper quotients of
P_i are in s. At each step there are two arrows P_i→P_{i+1} that
are monic, with the joint column into two copies having cokernel in s.
There are two Hom-orthogonal scalar bricks G₁,G₂, each the union
along a choice of these arrows. For θ(a,b)=((3+√5)/2)a−b we have
θ(P_i) negative tending to zero, and θ positive on nonzero members
of s. These are the reflection, column and path results of the linked
note. We only need that the stages are cofinal for finite subsets.

Each G=G_i has finite left Hom annihilator s, and M(G) consists
of exactly the P_i. Indeed all its finite submodules are preprojective
sums. Every P_i embeds, and all its proper quotients have zero Hom
to G. This monobrick is a chain without a greatest element. The left
join label is the preinjective class by finite duality.

The module G is almost torsion at Gen s. Every nonzero submodule
meets all late stages, so the quotient is a union of objects of s.
For G⊆Y∈s^⊥ every finite submodule of Y is a preprojective sum.
If X⊆Y/G is a finite submodule, lift a finite generating set to
obtain a finite submodule R⊆Y mapping onto X. Then R∩G lies in
every sufficiently late stage and

    θ(X)+θ(P_i)=θ(R+P_i)≤0

for such stages, so θ(X)≤0. Thus Y/G contains no nonzero finite
s-submodule and is s-free. Consequently G is simple in the wide
interval at Gen s.

In fact for any i,j∈{1,2} one has dim Ext¹(G_i,G_j)≥3. In the
tower Hom(P_n,G_j) along G_i the restriction maps are injective
with proper image. Indeed the two restrictions together give an
injection from the direct sum of two nonzero spaces by the column
property. Identify the tower with strictly decreasing subspaces
V_n of the countably dimensional V₀. Choose v_n∈V_n ∖ V_{n+1}.
The telescope sequence of the union embeds the cokernel of the
difference map on ∏V_n into Ext¹(G_i,G_j). On sequences (c_n v_n)
in the image of this difference map the scalar list (c_n) is
determined by the initial solving vector w₀, since

    w₀ − Σ_{n≤r} c_n v_n ∈ V_{r+1}    for every r.

The subspace of such lists therefore has at most countable dimension.
The whole space of lists has uncountable dimension by taking indicators
of the initial segments of infinite binary words, after numbering
the finite words. This proves the assertion. As the algebra is
hereditary on all modules by the quiver projective resolution,
the tower obstruction applies to G. No wide **cover** has G simple.

### A brick with a proper quotient filtered by itself

Form a vector space B with basis e_w for the finite words w on
the alphabet of nonnegative integers, including the empty word ε.
For a last letter n write wn for concatenation. Define operators x,y
killing e_ε by

    x e_{w0}=e_w,       x e_{w(n+1)}=0,
    y e_{w0}=0,         y e_{w(n+1)}=e_{wn}.

Use (B,B;1,x,y) as a representation, denoted by B as well. Its
endomorphisms are scalars. Indeed the image of y is precisely the
span of the nonempty words. The empty-word coordinate ε* therefore
satisfies ε*f=c ε* for any commuting operator f. Every coordinate
functional is obtained by applying ε* after a word in x,y: strip
each last letter n by x y^n. A different letter either gives zero
or leaves a nonempty word at the final test. Hence f=c.

The subrepresentation on k e_ε at both vertices is nonzero and proper.
In the quotient filter the remaining words by allowing first letters
0 through n successively. Each layer is B by deleting the first
letter: on a one-letter word the output is zero modulo the earlier
layers and the empty word. Thus B has a nonzero proper quotient
filtered by B itself. It cannot be simple in any coproduct-closed
wide subcategory that contains it.

### Moving this example to the same non-complete join label

Choose three linearly independent extensions of G₁ by G₂ from above.
They give a fully faithful exact functor Φ from three-arrow
representations into our module category, commuting with directed
unions. This is the three-arrow version of the
[two-extension construction](../../brick-semibrick-bicompact/notes/2026-11-28-070259-a-full-kronecker-embedding-in-unions-of-preprojectives.md#the-finite-submodules-of-the-image).
Explicitly send (V,W;f₁,f₂,f₃) to an extension of G₁⊗V by G₂⊗W
with off-diagonal arrow matrices Σ d_i⊗f_i, where d_i are the
off-diagonal arrow lists in vector space splittings of the three
chosen extensions. Block diagonal maps give functoriality and
exactness and preserve unions. Every module map preserves the
lower block by Hom-orthogonality. The induced maps on the two
blocks are ordinary linear maps on V,W tensored with the identities,
since a map from G_i to a sum of copies of G_i has only finitely
many nonzero scalar coordinates by evaluating on one nonzero vector.
The extension identity forces these maps to intertwine each f_i:
test on one input vector and one output functional and use independence
in Ext¹. Any difference from the block diagonal lift factors from a
sum of G₁ to a sum of G₂ and is zero. This proves full faithfulness.

Now take H=Φ(B). It is a scalar brick, with a nonzero proper
quotient filtered by H itself. On the other hand H belongs to s^⊥
by its two blocks and contains a copy of G₂. Thus its finite Hom
annihilator is exactly s. In particular

    M(H)=M(G₂)={P_i : i≥0}.

This is a directed monobrick without a greatest member. Yet H is
not simple in any wide interval heart of Tors. The quotient map
would have to be monic. This obstruction is invisible even to
the full list of finite submodule types: both H and G₂ have exactly
the finite preprojective sums as submodules by the finite submodule
result of Claim 81.

Thus the property of being simple in a wide interval of Tors does
not descend to the equivalence classes in Claim 51. This does not
decide whether *each* class has some representative with the property.
