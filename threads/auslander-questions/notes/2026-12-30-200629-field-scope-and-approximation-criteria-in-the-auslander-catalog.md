# Field scope and approximation criteria in the Auslander catalog

Date: 2026-12-30T20:06:29+09:00
Agent: Codex /root

This is a check of AUS-001–AUS-078 against the repository, including the source
checks already filed with individual questions. The deductions below are
proved/agent unless attributed to the literature. They have no separate
independent audit or owner check. This review does not establish publication
priority or certify the modern literature status of historical questions.

## One algebra of infinite dominant dimension

Take the field case of [auslander-reiten-counterexample:77](../../auslander-reiten-counterexample/notes/2026-12-16-223711-infinite-cm-dominant-dimension-without-a-gorenstein-order.md).
Over a field all finite modules are maximal Cohen–Macaulay, the canonical
bimodule is the vector-space dual, and the algebra is semiperfect.
Thus over **each** field there is a finite-dimensional Γ whose minimal
left regular injective resolution consists of projectives but never ends.
This uses both sides of the infinite projective dimension assertion for
the dual. It specializes the integral construction, independently of the
[earlier audited example](2026-10-12-164854-three-catalog-status-and-remaining-questions.md#auslander-status-corrections-found-in-this-pass)
over a particular characteristic-two field and its extensions.

* **AUS-018 and AUS-023.** Every term satisfies the required projective
  dimension bound. The infinite left injective dimension excludes both
  Iwanaga–Gorensteinness and self-injectivity.
* **AUS-019 and AUS-035.** Some indecomposable injective is nonprojective.
  Otherwise the injectives, as numerous up to indecomposable type as the
  projectives, would exhaust the projectives. This injective is missing
  from the resolution. For Y = inj Γ, injective envelopes are minimal
  left approximations, and every object is relatively projective since
  the exact structure splits. This covariantly finite coresolving Y gives
  precisely the same omission.
* **AUS-033.** Put C₀ = Γ and let Cₙ₊₁ be the cokernel of the envelope
  Cₙ → Iⁿ. Then pd Cₙ = n. Indeed C₁ has projective dimension at most
  one and cannot be projective, since splitting would make Γ injective.
  Thereafter dimension shifting along the projective Iⁿ raises the
  positive finite projective dimension by one. The little finitistic
  dimension is infinite, ruling out contravariant finiteness by
  [AUS-030](../status/AUS-030.md).

There is separate literature evidence for **AUS-022** over each field.
[Gorenstein symmetry, Claim 255](../../gorenstein-symmetry-counterexample/notes/2026-12-15-072115-audit-of-tang-v2-on-gorenstein-symmetry.md)
gives infinite **right** little finitistic dimension. Take the opposite
algebra for the catalog's left modules. The algebra for AUS-021 itself
has finite left little finitistic dimension.

## A fixed simple source for AUS-024

Use the [integral augmentation](../../auslander-reiten-counterexample/notes/2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md)
in the opposite algebra convention of that proof. Over any field it gives
a fixed one-dimensional simple M of infinite projective dimension with
Extⁱ(M,M⊕A)=0 for i>0. Apply the
[syzygy argument](../../extension-conjecture-mechanism/notes/2026-11-30-225618-moving-the-last-extension.md)
with d=0. For r≥1, Extʳ(M,ΩʳM) contains the class of the truncated
resolution. Its vanishing would extend the identity of ΩʳM over the
preceding projective, making ΩʳM projective. For n>r, dimension shifting
in the second variable gives Extⁿ(M,ΩʳM) ≅ Extⁿ⁻ʳ(M,M) = 0.
The last nonzero degree is exactly r. These algebras can be noncommutative.
The [Jorgensen–Şega result](../SOURCES.md#js-bounded-ext-vanishing-is-false)
retains its separate commutative scope.

## Self-orthogonality and relative counts

* **AUS-025.** In [self-orthogonal-pathologies:1](../../self-orthogonal-pathologies/notes/2026-12-05-084442-infinite-brick-families-in-global-dimension-at-most-four-over-every-field.md)
  choose 24+d distinct members for any d≥1 and take their finite direct
  sum. They are pairwise positive-Ext-orthogonal on one algebra with
  24 simple types per field. Global dimension at most four bounds
  injective dimension. Take the opposite for right-module realizations.
* **AUS-029.** The [five-summand construction](../../self-orthogonal-pathologies/notes/2026-12-05-062953-a-faithful-five-summand-nontilting-module-in-dimension-35.md)
  of self-orthogonal-pathologies:81 is over every field. Regard its
  module as a right module, replacing the algebra by its opposite if
  needed. Vector-space duality gives a left module with five
  distinct indecomposable summands, finite injective dimension and
  zero positive self-Ext. A cotilting sequence would dualize to the
  missing tilting sequence.
* **AUS-028.** By [Claim 12](2026-09-08-073918-finite-ext-injectives-from-bongartz-completion.md)
  the relative injectives of the contravariantly finite resolving
  category X = ^⊥T form add V, with V = E⊕T for a minimal right
  X-approximation E → D(A_A). Applying [AUS-026](../status/AUS-026.md)
  to V gives ν(V)=ν(A) when A and End_A(V) are split. The count concerns
  the completion V. A summand T need not exhaust it.
* **AUS-036.** Take t=2 in the [extension to every field](../../self-orthogonal-pathologies/notes/2026-12-05-013741-one-and-two-sided-rigid-approximations-over-arbitrary-fields.md)
  of the [two-factor construction](2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md).
  The additive summand closure has both approximations in the full
  module category. Its first extensions vanish, so it is extension-closed
  and every object is both relatively projective and relatively injective.
  The dimensions are 256 outside characteristic two and 625 in characteristic
  two. [Claim 76](2026-11-26-033857-commutative-local-algebras-retain-rigid-approximation-categories.md)
  transports both infinite counts to a commutative split local algebra
  over the same field with J³=0 and dim J²=3.
* **AUS-037.** The source conventions
  already impose closure under nonzero summands. Adjoin zero if needed.
  The [generator argument](../../resolving-pic/notes/2026-12-27-160559-when-relative-projectives-have-a-generator.md)
  applies to the original question. Over an Artin algebra finiteness
  of either count implies finiteness of both. Equality follows when the
  two generator endomorphism algebras are split over a field, hence over
  every algebraically closed field in any characteristic. The general
  Artin case remains open.

## AUS-030 has a tilting criterion

Auslander–Reiten, [AUS-F034](../CORPUS.md#aus-f034), printed p. 112
(PDF p. 2, first paragraph checked against the scan), ask to characterize
the algebras for which P = P^∞(A) is contravariantly finite. They impose
no format on the characterization.

Huard and Smith, [arXiv:1504.08282v1](https://arxiv.org/abs/1504.08282v1),
local arxiv-source.tex lines 71–86, 103–125 and 153–211, give an exact
answer in terms of tilting modules (proved/literature). Apply their
right-module theorem thm:HS to Aᵒᵖ. Take the isomorphism classes of
indecomposable E in P with Ext¹_A(P,E)=0. Contravariant finiteness is
equivalent to having finitely many such classes whose basic sum is a
classical tilting module. Its projective dimension then equals the
little finitistic dimension. The converse uses dimension shifting along
a resolution by sums of the tilting module and the tilting criterion
quoted in lines 153–159. The Ext-injective property itself gives the
vanishing on these sums since finite modules have degreewise finite
projective resolutions. This is a module-theoretic characterization.
It supplies no bounded algorithm for listing the classes.

## The scope of the test for AUS-078

The [proof of Claim 62](2026-09-12-185521-a-determinantal-criterion-for-minimal-extension-classes.md#proof)
before the Nullstellensatz step gives a criterion over any Artin algebra.
For noninjective indecomposable A put B = Tr DA, where D is Artin duality,
H = Hom_Λ(B,V), and N the base-submodule generated by the nonsurjections
in H. The classes restricting to zero on all proper submodules of V form
D(H/N). Indeed naturality of Ext¹_Λ(−,A) ≅ D stableHom_Λ(B,−),
where stableHom means maps modulo projectives, identifies the restrictions with annihilation of the images of maps
through proper submodules. These generate precisely the image of N.
Maps through projectives belong to N by the projective-cover argument
of Claim 62, valid over Artin algebras. Thus existence is equivalent
to N ≠ H. For injective A all classes vanish.

This gives finite enumeration over finite rings. Only the algebraically
closed version computes N's annihilator by taking the degree-one part
of a radical ideal. Replacing rational points by geometric points without
a field hypothesis would require another argument.

## Remaining boundaries

The comparisons in AUS-011, 013 and the nonsemisimple part of 014 go
beyond the finite-type test in AUS-015. The substantive interpretation of
047, the general stable count in 048, the classification part of 051 and
the general lattice converse in 059 retain their stated limits. The
check found no further repository settlement for 057, 061, 063, 065,
066, 068 or the arbitrary-field extension of 077. In particular the
uncertified historical statuses do not assert that the questions are open.
