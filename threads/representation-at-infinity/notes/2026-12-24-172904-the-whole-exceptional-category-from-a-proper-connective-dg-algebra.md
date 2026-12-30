# Choosing the category first, with any nonpositive dg endomorphism algebra

Date: 2026-12-24T17:29:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A construction of counterexamples can start with the
category one wants to see on the exceptional resolutions.
Here the input can be any idempotent complete algebraic
triangulated category with a dg enhancement, finite total
graded maps between any two objects and a silting object.
Silting here means a generator under shifts, cones and
summands with no positive self-maps. We also describe what
happens when imposing symmetry on the output algebra.

## 1. Statement

Use right dg modules for the input and finite left modules
for the output. Write D for duality over the field k.
Let E be any unital proper connective dg algebra over k.
Thus H*(E) has finite total dimension and is zero in
positive degrees. Use the category

    𝒫=per E=thick(E)

of perfect dg modules. It has finite total graded maps
by the assumption on E. The case of a category in the
introduction reduces to this one by taking the dg
endomorphism algebra of the generator. Indeed dg Yoneda
is fully faithful on its shifts, hence on their cones
and summands, and reaches all perfects.

There is a connected ordinary algebra B, CM-free on both
sides, with equivalences

    𝒫 ≃ 𝒪(B) → ℰ(B).

Here 𝒪 means all bounded finite complexes with zero
derived regular dual, ℰ all objects of the singularity
category with bounded derived regular dual and the second
arrow is projection. On the right ℰ is zero. The first
embedding is enhanced. In particular if E has nonzero
cohomology, a shift of its free module gives a nonprojective
M with zero positive regular and self-Ext. Its graded
endomorphisms in the singularity category are H*(E),
including multiplication. Every counterexample to
Auslander–Reiten on the left arises up to projectives from
a **presilting** object of 𝒫, subject only to the degree
condition of §3. Presilting drops the generation condition.
An appropriate shift of **every** nonzero presilting object
works.

There is also a connected symmetric algebra R. The objects
in its stable category with eventually vanishing positive
self-Ext form a thick subcategory 𝒲. This entire category
is specified by 𝒫 with its dg enhancement as follows.

* Its objects have data X∈𝒫 and a functional
  ξ∈D Hom(X,X[−2]). Isomorphism is isomorphism of
  these data, with the functionals transported by
  conjugation. There is a conservative exact reduction
  functor to 𝒫 with an exact section j taking ξ=0.
* For M,N in 𝒲 with data (X,ξ),(Y,η), there is a
  natural long exact sequence, Hⁱ(X,Y)=Hom(X,Y[i]),

      ⋯→ D H^{−i−1}(Y,X) → Hom(M,N[i]) → Hⁱ(X,Y)
                         → D H^{−i−2}(Y,X) → ⋯ .                     (1)

  For two zero functionals it splits. Section 4
  specifies the entire category, including composition
  and triangles.
* Inside 𝒲 one has

      thick(jE) ≃ per(E ⋉ DE[1]).

  This is all of 𝒲 if Hⁱ(E)=0 also for i<−1. In
  general it can be strictly smaller.
* Outside 𝒲 every nonprojective has exponentially
  growing high Ext into every nonprojective. Thus
  **all** the self-extension exceptions, even those
  requiring an arbitrarily late cutoff, are captured
  by this description.

For acyclic E one can use a semisimple output on both
sides. Below take H⁰(E) nonzero. The earlier results
used in the construction all have status proved/agent.

## 2. How to select a dg category using two ordinary modules

Apply [ordinary realization](../../auslander-reiten-counterexample/notes/2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md#1-ordinary-realization)
to Eᵒᵖ. Obtain an ordinary finite-dimensional C and an
enhanced fully faithful exact functor i from right dg
E-modules into left C-complexes. It preserves underlying
cohomology, inflated on C→H⁰(Eᵒᵖ). Write T for the
sum of representatives of the simple right H⁰(E)-modules
viewed in degree zero. Put Y=iT in C-mod.

Take f a sum of primitive idempotents of C picking out
the simple types not among those of Y. In detail, choose
one idempotent for the projective cover of each unwanted
type. Then on bounded finite C-complexes L the two tests

    fL=0 in the derived category,                 RHom_C(L,Y) bounded    (2)

select exactly i𝒫. Indeed the first says that every
cohomology has only the allowed composition factors.
These L are precisely the image of all proper E-modules.
In one direction use the cohomology formula. For the
other use composition series and truncation, since the
image is closed under cones by full faithfulness and
contains the allowed simples. The heart and truncation
statements for E use the nonpositive dg representative
obtained by good truncation in degree zero.

For a proper right E-module X one has

    X perfect    ⇔    RHom_E(X,T) bounded.

The forward implication holds on E and is closed under
the perfect operations. For the reverse, let u be the
highest nonzero cohomology degree of X. Lift a projective
cover of H^u X over H⁰(E) to a map P[−u]→X with P
in add(E). This is possible by splitting the corresponding
idempotent on a sum of copies of E, and by evaluating
maps from E. Complete to a triangle with cone X'.
The highest degree drops strictly, unless X'=0. In
maps to T[−u] the arrow is an isomorphism by truncation
and the projective cover. For j>−u we get

    Hom(X',T[j]) ≃ Hom(X,T[j]),

including the first degree after −u by that isomorphism.
If the process did not stop, successive highest degrees
v would force nonzero Hom(X,T[−v]) with −v arbitrarily
large. This proves the test, and hence (2).

## 3. Ordinary and symmetric outputs

Use [the prescription construction](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra)
on C with the module Y and adjoin just the first test
of [selection](2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#2-why-one-more-row-suffices)
for W=fC. To spell out the combination, the main
algebra is A=K⊗C for the isolated simple S in K with
marked right projective pK=k p. The basic right test
V_* on A, with DA as a summand, selects S⊠L for all
bounded finite C-complexes in the singularity category,
and permits only perfects in the right-hand test.
Adjoin to V_* both

    pK ⊠ DY,                 (K/rad K) ⊠ fC.

On S⊠L bounded tensor by the first of these rows says
RHom_C(L,Y) bounded. For the second, the tensor of
K/rad K with S has unbounded negative cohomology, so
boundedness is exactly fL=0, and in this case that
row gives zero. Hence (2) describes the entire list.

Taking the sink with these rows gives B, with the
assertions of §1 by [the induction and cut formulas](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#5-passing-to-the-sink).
CM-freeness follows by [the shift argument](2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs).
More explicitly X∈𝒫 occurs in the stable category
of modules with vanishing positive regular Ext
precisely when

    H^{<0}X=0,                Hom_E(X,T[i])=0 for i>0.                  (3)

These two conditions express nonnegative cohomology
on the old vertices and on the sink, respectively.
The category is full on these objects, with stable
and positive maps as in 𝒫. Sufficient shifts [−n]
give both conditions since maps from a perfect to T
are bounded. This proves the claims about presilting.

With the same rows use [the symmetric construction](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0).
The comparison by [the category of pairs](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#1-a-category-of-pairs)
gives the object data and (1) on the stable subcategory
where the forward growth coefficient vanishes. The
opposite test still gives only perfects, so the
backward coefficient is positive on all nonprojectives.
By the exponential estimate all other objects fail
every finite cutoff. For those on the list, (1) and
finiteness of the total graded maps of 𝒫 give eventual
vanishing for every pair. This proves exactly the
description of 𝒲. Reduction detects zero, hence is
conservative. The enhanced maps from 𝒫 to the old
derived category in this discussion use X↦S⊠iX,
whose image gives zero maps to every perfect there.

## 4. A dg description independent of the output algebra

Use a small dg model 𝒞 of 𝒫 closed under shifts and
cones, and put

    B(X,Y)=D𝒞(Y,X)[1]

as a dg bimodule. Here the letter B denotes a bimodule
only within this section. First take the square-zero
extension 𝒞⋉B with the usual shifted dual actions.
Add for each X the objects (X,z) with z a closed
element of degree one in B(X,X). The graded maps
are unchanged. Replace the differential on maps
from (X,z) to (Y,w) by

    ∂(f,b)=(df, db+w f−(−1)^j f z)                   in degree j.      (4)

The square is zero by closedness and the square-zero
product, and composition is the ordinary product of
the extension. Shifts and mapping cones use the
usual matrix formulas. For a closed degree-zero
(f,b) the underlying cone is that of f, with the
two shifted diagonal twists and b in the off-diagonal
block of the new twist. Closedness of this block
matrix is exactly (4). One can equivalently take
the pretriangulated closure for these formulas.

The degree-zero homotopy category of this construction
is 𝒲 as a triangulated category. We supply the
identification, since a list of isomorphism classes
and dimensions alone would not determine this result.

First the construction is invariant under objectwise
quasi-isomorphism of the bimodule, also allowing
zigzags. Indeed each map complex is filtered by the
bimodule and the base complex. The induced functor
is quasi-fully faithful on them. Every degree-one
class lifts up to cohomology, and changing z by
a boundary gives an isomorphism using (1,b).
Likewise one may use a quasi-equivalent base dg
category with the pulled-back bimodule. Essential
surjectivity in this case follows by transporting
a degree-one cohomology class over an isomorphism
in the base homotopy category. The isomorphism
lifts by (4) since its obstruction is the difference
of the transported classes. Lifts of inverse maps
are inverse up to an ideal of square zero, so the
lifts are isomorphisms. For the dual bimodule compare
the pulled-back dual with the dual of the base map
complexes by dualizing the quasi-isomorphism.
These functors on cones, or their extensions to
pretriangulated closures, preserve the triangulated
structures.

Now use as 𝒞 projective representatives over A of
the old image S⊠iX from §3. This is a dg model of
𝒫: the enhanced embedding is fully faithful and
the image is generated by the image of E. One may
equivalently use dg Yoneda on that generator. For
resolutions P,Q the complex of all maps is
quasi-isomorphic to the complex of tail maps,
by zero maps to perfects. In detail the cohomology
map is projection to singular maps, which is an
isomorphism in every degree here.

In [the tail construction](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#2-complexes-on-a-tail)
the dg category on the induced resolutions over R
is the square-zero extension of these tail maps by
the tail maps P→DA⊗_A Q. Its modified differentials
are (4) and every object of 𝒲 occurs. For clarity
one may keep only the chosen P: changing a reduced
tail by an isomorphism transports the functional,
and lifting it gives the same stable object by the
category of pairs. A cocycle on a tail is realized
by cutting sufficiently far into that tail. The
complexes of maps in the resulting category are
precisely maps on tails, which compute the stable
category, with triangles given by cones.

Pull back the coefficient bimodule to the complexes
of all maps over A. There it is quasi-isomorphic
as a bimodule to D𝒞(Y,X)[1] by [the tail trace
pairing](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#3-tail-duality).
Indeed use the diagram of finite-support maps to
all maps there for each pair P,Q. Composition on
either end by an arbitrary full cochain preserves
finite support, and cyclicity of the graded trace
gives the bimodule maps with the same signs as
in [the one-object calculation](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#5-a-dg-version-for-objects-lifted-from-the-derived-category).
The cone on the upper row projects to the tail
complex with contractible kernel, and the dual
tail complex shifted by one maps to the cone on
the lower row by the inclusion of the kernel in
the dual sequence. The dual of the quasi-isomorphism
from all maps to tail maps finishes the zigzag.
Thus the invariance just proved applies to all
objects and all compositions. This gives (4) as
claimed.

## 5. How far the zero section generates

Taking z=0 on the free generator in §4 gives the
dg endomorphism algebra E⋉DE[1], up to the same
quasi-isomorphisms. Hence the claimed thick
subcategory follows by dg Yoneda. If H^{<−1}(E)=0,
let (X,ξ) be any nonzero object of 𝒲 in the
notation of §1. Use the projective-cover step
P[−u]→X of §2. This arrow lifts from j(P[−u])
to the given object, because its obstruction group
in (1) is dual to

    Hom(X,P[−u−2]) = 0.

The source has cohomology in degrees ≤u and the
target in degrees ≥u+1. Reduction takes the cone
to the next object of the terminating procedure
in §2. Thus induction on those steps shows every
object belongs to thick(jE). The [example with ε in
degree −2](2026-12-24-173011-one-endomorphism-and-the-first-positive-self-extension.md#2-when-does-the-zero-lift-generate)
gives strict inclusion in the next amplitude.
