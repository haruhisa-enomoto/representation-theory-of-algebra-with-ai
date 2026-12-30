# One projective bimodule complex for both families of simples

Date: 2026-12-14T13:58:37+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be basic finite-dimensional over ℂ, (C,V) a complete hereditary
pair of finite left modules, T its basic core and B=End_A(T)^op. Use
the [counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
(Y,Z) over B. In particular the right B pair (DZ,DY) has core T, with
D the complex vector-space dual. Use cochain complexes. Bimodule
products below mean tensor over the intervening algebra.

A **core resolution** of M here means a complex on add T with only
degree-zero cohomology M, the image in degree n belonging to V for
n≤0 and to C for n≥1. For right B-modules replace V,C by DY,DZ.
Minimal means all differentials are radical. For an individual finite M
the minimal complex is unique up to isomorphism.

There is a complex Q of finite projective B–A bimodules, generally
unbounded in both directions, with these properties.

* TQ and QT have cohomology A and B respectively in degree zero only,
  as bimodules. They split as complexes with that cohomology on the
  right A and left B sides respectively.
* TQ M is a core resolution for every finite left A-module M, and N QT
  is a core resolution for every finite right B-module N.
* Take Q minimal over the enveloping pair B ⊗ A^op. For the simple
  left A-modules and simple right B-modules, these core resolutions
  are then minimal. Thus if Qⁿ has multiplicity matrix q_n on
  B e_j ⊗ e_a A, the multiplicity of T_j in degree n for the a-th
  A-simple is (q_n)_(j,a). This is also the multiplicity of the a-th
  right core summand e_a T in degree n for the j-th right B-simple.
  In particular q₀ records the [middle multiplicities](2026-12-14-135621-two-term-models-and-middle-core-multiplicities.md).
* The negative part ending in Q⁰, augmented to its cokernel, resolves
  a bimodule U projective on each side. For the projective dual complex
  Q^∨ over the same enveloping algebra, with degrees reversed and factors
  exchanged, the negative part through degree zero likewise resolves a
  bimodule U' projective on each side. Both UU' and U'U are projective
  bimodules over the respective algebras.
* Put p=s(A), i=s(B), h=(i−p)/2. At each degree n use the images
  **in** degree n on the two families of simples. Sum, over the input
  simples, the multiplicities of that same simple in the image for
  its own resolution. Denote the sums by a_n for A and b_n for right B.
  Then

      a_n−b_n = (−1)^n h       for n≤0,
      a_n−b_n = (−1)^(n−1) h   for n≥1.                         (1)

Thus if the counts are unequal the rank comparison reverses strictly
at every step along either infinite tail.

## Constructing the complex

Use the [exact special functors](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
in sequences G → F → Id and Id → E → H. Form the following complex
of functors on finite left A-modules,

    ... → F G² E → F G E → F E → E H → E H² → ...               (2)

with F E in degree zero. Use the epimorphism to Gⁿ E and its inclusion
in the preceding cover on the left, and the quotient to Hⁿ and its
inclusion in E Hⁿ on the right. Across the middle take
F E → E → H → E H. The two images adjacent to the middle term are
G E and H, and the quotient of E by Id is H. This is a core resolution
on every input. For example F on V takes values in add T by extension
closure of V, and E on C similarly takes values there. All terms and
image functors are exact. Each term is therefore represented by a sum
of T_j ⊗ e_a A by rigidity, as in the exact special functors note.

Evaluate at A and apply Hom_A(T,−) degreewise. This gives the desired
complex Q of projective B–A bimodules prior to minimizing. Evaluation
identifies TQ with (2) at A, naturally as bimodule complexes. All images
and cohomology there are projective as right A-modules by exactness
of the tensor functors. Hence TQ splits on the right. For every input M
we also have Q M = Hom_A(T,(2)(M)), by the description of the terms.
In (2) at T all image terms are in add T, since both approximations of
a core object split and stay on the core. Thus (2) there splits over A
and QT has cohomology B only at zero, with its regular bimodule structure
by naturality. This gives the splitting on the left B side too.

For the uniqueness assertion, in any individual core resolution the
quotient of the middle term by the incoming image belongs to V, by
coresolving closure, and the middle kernel belongs to C by resolving
closure. These give a special V-preenvelope and a special C-precover of
M respectively. If the complex is minimal, the preenvelope is minimal.
Indeed a redundant summand gives a split summand in the outgoing image
also in V, hence in add T. It lifts to the middle term by projectivity
in V, and its inclusion into the next term splits by injectivity in C.
This contradicts radicality. The argument for the precover is dual.
The middle term now covers the preenvelope target by a core deflation
in V. This cover and all successive covers on the negative tail must
be minimal, since a redundant summand lifts along the preceding core
deflation. The dual assertion applies on the positive tail. These
minimal choices determine the whole complex by splicing the resolutions
of the special preenvelope and its cokernel. This also gives existence
without functoriality.

## Verification for right B-modules

Write U=Hom_A(T,E(A)), so TU=E(A). In degrees ≤0 the complex Q,
augmented from Q⁰ to U, is a projective bimodule resolution. Exactness
follows by applying Hom_A(T,−) to the deflations in V in (2).
The bimodule U is projective on both sides, maps all modules into Y
and maps C into projectives by the [trace pairing note](2026-12-12-065537-trace-pairing-of-bimodules.md).
All its successive syzygies U_s, with U₀=U, have the same properties.
Indeed the sequences split on each side, and Y is resolving. On C
the surjections onto projectives split.

At T the terms of this augmented resolution give the negative part
of QT, with augmentation to UT. In particular the images in degrees
n≤0 are the corresponding U_(1−n) T. After applying N ⊗_B − the
images still have this form with the factor N on the left. All these
modules belong to DY. In fact

    D(N U_s T) ≅ Hom_A(T,Hom_B(U_s,DN)) ∈ Y.

The inner module belongs to V because U_s sends a projective resolution
of every C-object to a projective resolution of a projective module.
The same argument applies to N U T.

For n≥1 the images in QT are

    K_n = Hom_A(T,Hⁿ(T)),

by split exactness on the core. Each is left projective over B.
For every Y₀=Hom_A(T,V₀) in Y,

    K_n Y₀ ≅ Hom_A(T,Hⁿ(V₀)),       Tor^B_(>0)(K_n,Y₀)=0.      (3)

Indeed choose a resolution of V₀ by add T with kernels in V. Applying
Hom_A(T,−) gives a projective resolution of Y₀. Tensoring this resolution
with K_n agrees termwise with applying Hom_A(T,Hⁿ(−)) to the original
one, by naturality on add T. The latter functor is exact on V since H
is exact and takes V to add T. This proves (3), including projectivity
of its degree-zero value.

Consequently D(N K_n)=Hom_B(K_n,DN) belongs to Z. To check this, tensor
a projective resolution of Y₀ with K_n and use (3) and adjunction.
Thus the images on the positive side are in DZ as required. For n=1
the inclusion B → UT used at the middle is precisely Hom_A(T,η_T)
from the [right preenvelope construction](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md),
where η is the given map Id → E.

## Minimizing and reversing

Split off all contractible projective bimodule disks from Q. This
works also for the unbounded complex. Modulo the radical choose source
complements to the cycles in each degree and lift the complements to
projective summands. Their images under the differential together with
the chosen complements in the following degree give a degreewise split
sum of disks, by their independent tops. It is contractible, hence splits
as a complex by extending its contracting homotopy degreewise and using
the resulting chain retraction. The quotient has radical differentials.

Every property about images, splitting, and core resolutions passes to
the complement since the removed disks stay disks with core terms.
On tensoring the minimal Q with a left A-simple the matrices of
differentials are radical over B, since the radical of the enveloping
algebra is the sum of the two radical ideals in the factors. The analogous
assertion holds for a right B-simple. The equivalence between projectives
and core terms preserves radical maps. This proves the multiplicity
assertions.

For the dual complex Q^∨ take the termwise projective dual over
B ⊗ A^op, use the opposite side with the factors exchanged, and reverse
degrees. In particular B e_j ⊗ e_a A becomes A e_a ⊗ e_j B. For a
finite left B-module L one has the natural identification

    DT Q^∨ L ≅ D((D L) Q T),                                   (4)

using the ordinary reversal of degrees for vector-space duals. It
suffices to use the displayed external projectives, where the perfect
pairing is the product of the two evaluation pairings and is natural
for the matrix entries of every bimodule map. Thus (4) is a core
resolution for (Y,Z), and the analogous right A statement follows
from TQ.

We detail why the two augmented resolutions have the product assertion
also after minimizing. In any of these complexes the middle quotient
by the incoming image defines an exact functor into the right class:
all images commute with input tensor by the one-sided splittings.
On objects in the left class the quotient lies in the core by the
special preenvelope property. Applying Hom from the core generator
gives an exact functor into the left class of the counterpart, taking
the left class to projectives. Its bimodule is the cokernel of the
negative differential into degree zero of the projective complex,
by exactness of Hom from the core on the right class. The negative
tail is exact by the same argument. The bimodule is right projective
by exactness and left projective by evaluation on the regular module.
This applies to Q and to Q^∨, giving U and U' in the assertion, with
U now denoting the minimal version. Each composite takes all modules
to projectives. A right projective bimodule with projective simple
columns is projective as a bimodule by lifting those columns, as in
the exact special functors note. This proves the product assertion.

## Counting both tails

Let d be the p-by-i dimension matrix of T. In degree n the total of
the diagonal composition multiplicities on the simple inputs for A
is tr(d q_n). For the right B inputs it is tr(q_n d), the same integer.
Splitting each term into its incoming and outgoing images and the
degree-zero cohomology in the ordinary Grothendieck group gives

    a_n+a_(n+1)+δ_(n,0) p = b_n+b_(n+1)+δ_(n,0) i.

At the middle quotient the two functors are tensor with TU and UT
on left A and right B respectively. Their traces are p+a₁ and i+b₁.
The right B trace is the projective left B trace since the actions
are transposes by the projective-simple pairing. The trace formula
therefore yields

    (p+a₁) − (i+b₁) = (p−i)/2.

Indeed the middle preenvelope after removing disks is still an exact
special preenvelope as used there. Alternatively removing any one
disk affects both trace sums by the same amount. The recurrence now
gives (1).

## Canonical implications

A single omission of either entire tail in these minimal resolutions
suffices for the count. More generally (1) requires a strict alternating
sign at all consecutive interior positions of either tail in an unequal
pair. The two unbounded complexes cannot be evaluated by a finite Euler
sum without a further argument.
