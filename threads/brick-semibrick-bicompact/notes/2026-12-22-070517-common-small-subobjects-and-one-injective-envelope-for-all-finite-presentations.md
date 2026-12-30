# Common small subobjects and one injective envelope for all finite presentations

Date: 2026-12-22T07:05:17+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k. Take a maximal
interval I=[u,s] avoiding functorially finite points and put W=s∩u^⊥.
Set

    ℬ=h_s/W,       ℋ=Ind ℬ.

Here h_s=s^⊥[1]∗s is the small tilted heart. The
[change of heart in the quotient](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md#moving-inside-a-wide-interval)
allows any point of I and the corresponding Serre subcategory.
All assertions also hold for ℬᵒᵖ by finite duality followed by
shift and the same change of heart. They thus apply in particular
to the [category of ordinary tests](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md) or its
opposite, using the quotient algebra there.

## Results

1. For each simple S of Ind(ℬᵒᵖ), write D for its endomorphism
   division algebra. For every nonzero X∈ℬ the left exact functor

       L(X)=Hom_{Ind(ℬᵒᵖ)}(Xᵒᵖ,S)

   has countably infinite dimension over D and over k. There is
   a choice of S with D a finite extension field of k. There is
   a countable list of objects of ℬ by which every object of ℬ
   is filtered, and the objects of that list detect zero objects
   of ℋ by Hom from them.
2. For any size λ on ℬ, any finite list of nonzero objects of
   ℬ and any m, each object on the list contains a direct sum of
   m copies of the **same** nonzero object of arbitrarily small
   λ-size. A finite list of sizes is allowed by taking its sum.
3. Any two nonzero objects of ℬ have isomorphic essential
   subobjects in ℋ. Their common injective envelope J is
   superdecomposable, isomorphic to every nonzero summand of
   itself, with simple regular endomorphism ring modulo the
   radical. The matched subobjects may be chosen as countable
   direct sums of arbitrarily small total size.

This gives the common envelope phenomenon of
[Claim 103](2026-12-16-225929-the-maximal-left-ring-of-quotients-and-a-common-injective-envelope.md)
at *every* such quotient, with no need to have a simple ring
epimorphic target. We use a simple on the opposite side to
make actual direct sums in the small category.

## Tests by simples

For the first assertion it suffices by duality to work in ℋ,
with Hom(X,S) on ℬ. By the
[lifting theorem](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md)
all its simples lift to the shifts G[1] of the one group of
infinite almost torsion bricks at s. Endomorphism rings are
preserved, so the assertion about D follows from the
[center field theorem](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md).

Lift X to h_s and remove successive nonzero quotients in W,
replacing the lift by the kernel. Each removal decreases
ordinary degree-zero dimension, so one obtains a lift X₀ with
no nonzero quotient in W. It has no nonzero map into Ind W by
finite presentation. Thus

    Hom_ℋ(X,q(G[1])) ≅ Hom_{H_s}(X₀,G[1]),

where q:H_s→ℋ localizes the large tilted heart. This is the
fraction formula since G[1] is a surviving simple. The nonzero
finitely presented object X has a simple quotient by finite
generation. Thus the displayed group is nonzero for at least
one G. Apply [simultaneous detection](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md#detection-by-one-brick)
to the identity of X₀. This proves the assertion for every G.

The two terms of the canonical sequence of a small heart object
have filtrations by the negative labels shifted by one and
the positive labels, respectively. Use a minimal nonzero
torsion submodule in s and dually a minimal nonzero free
quotient in s^⊥, then take the remaining quotient or kernel.
The images of these factors in ℬ give the countable list
since A is E-finite, so only finitely many bricks have each
dimension. Any nonzero object of ℋ receives a nonzero map
from a finitely presented object. Stop at the first step of
the filtration where the restriction is nonzero.

## A simple as a limit of epimorphisms

We give details in a form that also applies to the next
construction. For S in Ind(ℬᵒᵖ) as above choose a nonzero
epimorphism from a finitely presented object. Its kernel is
the directed union of finitely presented subobjects by local
coherence. Thus

    S = colim A_iᵒᵖ,

where A_i are nonzero in ℬ and the transitions in ℬᵒᵖ are
epic. For a size λ on ℬ these stages become arbitrarily small.

Indeed ℬ is Serre simple and has no simples by the
[heart quotient calculation](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md). For any δ>0
the objects filtered by objects of size <δ form a Serre
subcategory. It is nonzero since a positive lower bound on
nonzero sizes would force length. Hence all objects have
such filtrations, also in the opposite category. Taking the
first piece on which a fixed map to S is nonzero yields
an epimorphism T→S with T finitely presented of size <δ.
In the pullback of this epimorphism along the chosen cover,
take a finitely presented subobject still surjecting onto
that cover. This is possible by taking a map from a finitely
presented object onto a generating part of the pullback
over the cover, then its image in the sum of the cover and T.
The image in the cover of the kernel of projection to T
is a finitely presented part of the original kernel. On
dividing it out, the new cover is a quotient of a subobject
of T. All later stages therefore have size <δ.

If finitely many vectors in L(X) are D-independent, they
give an epimorphism Xᵒᵖ→S^r by simplicity. Represent them
at a common stage. At all sufficiently late stages their
joint representative

    A_i^r → X

is monic in ℬ. Indeed the opposite cokernels form a system
of epimorphisms with zero colimit, and the first cokernel
is finitely generated. The same works for a finite collection
of such lists, proving 2.

One can arrange that these stages carry all the scalars of D
when D is a finite extension field. Start with any finitely
presented cover and tensor its source with D over k, extending
the epimorphism D-linearly. Use the directed family of
D-stable finitely presented subobjects of the kernel, cofinal
by summing translates by a k-basis. All equalities between a
finite number of representatives, including prescribed scalar
combinations, hold at a common sufficiently late stage by
finite presentation.

## Matching essential subobjects

Take nonzero X,Y∈ℬ. Choose a countable D-basis of each of
L(X),L(Y) and fix a summable budget of arbitrarily small
positive total size. Start with zero subobjects in X,Y.
Suppose the previously selected finite sum U in X satisfies
L(X)/L(U)≠0, and likewise on the other side. The space
L(X)/L(U) is then infinite-dimensional. Indeed it injects
into L(X/U) by left exactness. A nonzero vector from it
can be represented by A_i→X monic even modulo U, as just
proved. Hence L(A_i) embeds in the indicated space.

On each side take the span of the next basis element modulo
the previous space, and pad both lists to the same positive
length r using independent vectors modulo that space. Add
one spare independent vector on each side. Lift these vectors
to L(X),L(Y) and choose a common late stage giving monomorphisms
of A_i^{r+1} **modulo** the previous subobjects, with rλ(A_i)
below the current budget. Adjoin just the first r copies on
both sides. The sums remain direct. The selected vectors
belong to L of the new sums, by the structure maps to S on
the opposite side. The spare vector is still nonzero modulo
those spaces by the directness at this stage.

The unions are isomorphic and essential. Indeed any nonzero
subobject of X in ℋ contains a nonzero finitely presented
subobject V by local coherence. A nonzero vector of L(V)
viewed in L(X) belongs to L of a finite selected sum.
Left exactness preserves intersections, so V meets that
sum. This proves essentiality and the envelope assertion.

Every nonzero summand of J meets X, so contains a nonzero
finitely presented subobject and therefore a copy of J.
It is isomorphic to J by the injective absorption argument
of [Claim 174](2026-12-22-022347-spectral-categories-of-arbitrary-countable-algebras-in-a-single-class.md#the-examples-and-cardinal-bounds).
Explicitly for an embedding J→N⊆J onto part of a summand
N, the iterates of a complement of N form a direct sum.
Its tail starting at one splits off N after taking the
envelope and absorbs the complement by reindexing.
Since X⊕X has the same envelope, J≅J⊕J. This proves
superdecomposability. In the Gabriel–Oberst spectral
category, where injectives are taken modulo their radical,
all morphisms split onto their images. Every nonzero image
in this endomorphism ring is isomorphic to the whole
object. Thus the ring is regular and simple.
