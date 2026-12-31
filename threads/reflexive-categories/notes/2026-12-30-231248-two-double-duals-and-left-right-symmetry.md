# The comparison of the two double duals and left–right symmetry

Date: 2026-12-30T23:12:48+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check. No priority claim.

Fix any finite-dimensional algebra A over a field k and allow modules
of arbitrary dimension. Write D=Hom_k(−,k), *=Hom_A(−,A) and use
the opposite ring for * on left modules. There is a natural comparison

    c_X : DDX → X**,         c_X(λ)(f) = (DDf)(λ) ∈ DDA = A.

For finite X it is evaluation after identification with DDX. In
arbitrary dimension, even an infinite free module usually fails to
be isomorphic to its regular double dual by evaluation. The source
DDX matters.

## Statement

The following are equivalent. Each can also be imposed over Aᵒᵖ.

1. Every **finite** right module lies in the extension and summand
   closure of A, DA and ΩDA.
2. Every **arbitrary** right module N with Ext¹_A(N,A)=Ext²_A(N,A)=0
   is projective.
3. Every arbitrary right X with c_X invertible is projective.
4. Every arbitrary right X whose maps to DA and ΩDA all factor
   through projectives is projective.
5. The universal algebra of null-homotopies of the map of perfect
   complexes in [claim 81](2026-12-30-230409-ref-rigidity-from-the-first-four-regular-injectives.md)
   is zero.

In (2)–(4) testing countably generated modules suffices. For finite
modules alone these three conditions characterize ref-rigidity and
the resulting condition is strictly weaker. In particular, for a
ref-rigid algebra failing (1), the analogous obstruction on the
opposite side is present too.

## Proof

The [extension generation argument](2026-12-30-230409-extension-generation-and-the-finite-restriction.md#1-which-modules-are-seen-by-the-homotopy)
and [arbitrary-module comparison](2026-12-30-230409-extension-generation-and-the-finite-restriction.md#3-the-two-conditions-on-the-universal-family)
give (2) ⇔ (5) ⇔ **left** generation. The proof that a nonzero
universal algebra supplies N in (2) uses its right regular module
restricted to A. This is countably generated since the algebra is
finitely generated over k. The [two lifting obstructions](2026-12-30-231248-two-covers-and-the-missing-almost-split-sequences.md#1-the-defects-of-the-two-covers)
give (3) ⇔ (4). We prove symmetry by passing from (2) to (3) and
then to (2) over the opposite ring.

Here are three elementary facts used for infinite modules.

* For any projective P, the dual P* is projective on the other side.
  On free modules this uses A^I ≅ k^I ⊗_k A for a product, since
  A has finite dimension. Also c_P is an isomorphism by the
  lifting test in (1) of the preceding note, or directly on free modules.
* If Ext¹_A(Y,A)=0 then Ext¹_A(Y,P)=0 for every projective P.
  Products of copies of A preserve the vanishing by applying
  Hom to a projective resolution of Y. A direct sum of copies of A
  is a summand of the product by splitting k^{(I)}⊂k^I.
* Projectivity of DDX implies projectivity of X. Indeed
  Tor₁^A(DDX,A/J) ≅ DD Tor₁^A(X,A/J) by a resolution of A/J by finite
  projectives and exactness of DD. With the latter Tor zero, lifting
  the semisimple top of X gives a projective cover with kernel
  equal to its own radical, hence zero by radical nilpotence.

Suppose (2) fails. Choose a nonprojective N with both vanishings
and form

    0 → X → P₁ → P₀ → N → 0

with Pᵢ projective. If X were projective the vanishings would
successively split the two presentations by the second fact above.
The dual sequence

    0 → N* → P₀* → P₁* → X* → 0

is exact. Applying * once more identifies X** with the kernel of
P₁**→P₀**. Applying DD instead to the first sequence gives DDX as
the corresponding kernel. Naturality of c and its invertibility on
projectives prove that c_X is invertible. Thus (3) fails. For countably
generated N the original Pᵢ and X can be taken countably generated.

Conversely take a nonprojective X with c_X invertible. The module X*
cannot be projective since then X**≅DDX would be projective, contrary
to the third fact. Take a projective presentation Q₁→Q₀→X→0 and put

    0 → X* → Q₀* → Q₁* → N' → 0.

Here N' is the cokernel. The middle modules are left projectives and
N' is nonprojective since otherwise X* would be projective. After
applying * the portion Q₁**→Q₀**→X**→0 is exact by naturality of c
and comparison with the DD of the original presentation. Continuing
the resolution on the left shows Ext¹ and Ext² of N' into the left
regular module vanish. Thus (2) fails on the left. This step uses
neither finite presentation of X nor a duality of all modules by *.

Applying the arguments on both sides gives a cycle of implications
among the failures of (2) and (3) for A and Aᵒᵖ. This proves all
equivalences and both countable reductions, without requiring that
the dual of a countably generated module be countably generated.
The finite test and [strictness example](2026-12-30-230409-extension-generation-and-the-finite-restriction.md#4-strictness)
complete the proof.

## Canonical implications

Generation by the regular module, its k-dual and the first syzygy
of that dual is left–right symmetric. It detects the same two lifting
obstructions as ref-rigidity with the quantifier enlarged just to
countably generated modules. The two canonical exact structures from
the right and left projective resolutions of DA are therefore ordinary
simultaneously.
