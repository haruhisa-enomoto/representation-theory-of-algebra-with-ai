# Thread: proof of the Auslander--Gorenstein conjecture

Status: resolved (target refuted over every field by `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`)
Active mode: none
Last updated: 2026-12-30 (all-field refutation sync)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Campaign mandate: [CAMPAIGN.md](CAMPAIGN.md)

## All-field consequence — December 2026

[`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C and its Lean 4 formalization [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1) (`IntegralARC.Challenge.symmetricTachikawaRefutation`) construct over **every field `k` (including every finite field)** a non-self-injective finite-dimensional `k`-algebra `Γ_k` of infinite dominant dimension. Its minimal injective coresolution has only projective terms (`pd I^i = 0 ≤ i`), hence satisfies the Auslander condition, while a finite such coresolution would split from its last term backwards, so `id(Γ_k) = ∞`. This refutes the universal Auslander–Gorenstein target over every field (earlier Dec 8 `proved/agent` `F₂` witness in [`auslander-reiten-counterexample:1`](../auslander-reiten-counterexample/CLAIMS.md) and Oct 7 `F₂(q,H₁,H₂)` witness below).

## Audited external resolution — 7 October 2026

The unrestricted Auslander–Gorenstein conjecture is refuted over k=F₂(q,H₁,H₂) and its extensions; see the [audit and field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). That October argument uses transcendental scalars. The F₂ counterexample comes from the separate December construction above.

## Paper attribution — 1 October 2026

Recent ARC results are restricted to stated algebra classes. Shen’s symmetry theorem requires the Auslander condition, and Li’s weak-Gorenstein theorem requires virtual Gorensteinness. None is a general resolution of this campaign.

Statement and version comparisons: [arc](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arc); [gorenstein](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#gorenstein). Proofs were not audited in this update.

## Owner direction

On 2026-09-25 the owner selected the Auslander--Gorenstein conjecture as a
positive target, authorized reuse of this thread, and requested a goal and
an immediate attack. The owner then clarified that any convenient field
or field assumptions may be chosen: F_2, Q, algebraically closed
characteristic 3, finite fields, or another choice. The current target is
the full conjecture for all finite-dimensional algebras over the chosen
field(s); a proof over C is not required.
The thread retains its existing path and earlier finite-stage evidence;
the stronger finite-stage statement is an optional route, not the current
completion requirement.

The campaign is proof-oriented. Examples or computations may test proposed
lemmas or diagnose a proof gap. No counterexample campaign or manuscript
editing is authorized here. The exclusions in standing research conventions apply.

## Target and conventions

All modules are finite right modules unless a side is stated. For the
minimal injective coresolution

```text
0 -> A_A -> I^0 -> I^1 -> ...,
```

the Auslander condition means `pd_A I^i <= i` for every `i >= 0`.
Prove that every finite-dimensional k-algebra satisfying this condition
has finite self-injective dimension on both sides, for a field or nonempty
class of fields chosen during the campaign.

The finite condition `n`-Gorenstein means the same inequalities for
`0 <= i < n`; it and the full condition are left--right symmetric.
For a right module M, `grade_A M = inf{i >= 0 | Ext_A^i(M,A) != 0}`,
with the infimum of the empty set equal to infinity. Write I(S) and P(S)
for the injective envelope and projective cover of a simple S.

## Current theory map

- The initial working field is F_2. [Claim 1](CLAIMS.md) shows that a full
  proof there also covers every algebraic extension, including overline F_2.
  This field choice is revisable within the mandate.
- The December finite-field ARC construction and the fixed-field Nakayama implication give a counterexample over F₂, as above. The [implication map](../homological-implications/LEDGER.md) records the universal relationships.
- Shen's criterion, arXiv:2607.17497v2, gives
  `pd_A I(S) = grade_A S` for every simple S under the full Auslander
  condition, allowing infinity on both sides. The finite-stage version
  controls only simples of grade below the chosen stage.
- If all simples have finite grade, every indecomposable injective has finite
  projective dimension, and Auslander-condition Gorenstein symmetry gives
  the target. The remaining issue is exclusion of simples of infinite grade.
- The finite-grade injectives form a finite set, so their projective
  dimensions admit a common finite bound. This alone does not imply that
  the regular injective coresolution terminates.
- The implication thread already develops this route through canonical
  tilting modules, exact grade, and corner algebras; see
  [`classical-conjecture-campaign` claims 23 and 53--56](../classical-conjecture-campaign/CLAIMS.md#23-finite-pd-modules-under-the-auslander-condition-and-injective-cuts).
  These are existing prerequisites, not fresh progress in this campaign.
  The current source and route audit is
  [the field-descent note](notes/2026-09-25-222215-field-descent-and-the-finite-field-counting-boundary.md).
- [Claim 4](CLAIMS.md#4-descent-to-the-union-of-the-finite-grade-supports)
  supplies an actual descent in the unequal-support case. In the left-module
  notation T=D(eA), with f the finite-id projective support, every corner
  gAg containing both e and f retains the full Auslander condition, both
  supports, and all retained simple grades. Taking g=e union f preserves
  an unequal-support obstruction. The
  [generator-cogenerator reduction](notes/2026-09-26-050920-zero-parameter-support-reduction-through-generator-cogenerators.md)
  makes a universal proof of e=f at d=0 and e union f=1 sufficient for
  the full campaign, using the audited universal TC1 equivalence. It
  suffices to consider End_R(N)^op with N a basic generator of
  add(R direct_sum DR) and Ext_R^{>0}(DR,R)=0. Its supports select the
  projective and injective R-types, so equality is exactly the missing
  self-injectivity of R. The
  [scalar-center reduction](notes/2026-09-26-065415-scalar-center-reduction-and-the-central-thickening-boundary.md)
  restricts a universally sufficient class further to center k and a
  primitive h in e intersection f with hAh=k, using a one-point ARC
  transfer and the audited three-fold construction. These are
  equivalent-strength reformulations; support equality at an individual
  algebra still does not settle its matched generator problem.
- [Claim 11](CLAIMS.md#11-tate-groups-of-cyclic-induction-and-the-limit-of-syzygy-shifts)
  computes every stable Ext degree between the cyclic induced copies.
  The mixed vanishing used in the three-fold reduction extends to
  all integer degrees, but the opposite direction retains the groups
  D Tor_n(M,M*), where M*=Hom(M,A). Even allowing separate arbitrary
  syzygy or cosyzygy shifts, the full cyclic orbit is self-orthogonal
  exactly when all these positive Tor groups vanish. The
  [cycle-sum proof](notes/2026-09-26-071549-tate-groups-of-cyclic-induction-and-the-syzygy-shift-obstruction.md)
  shows that shifts cannot repair the existing symmetric-completion
  obstruction. Neither vanishing nor nonvanishing of those groups
  is proved for a general full ARC input.
- Known reductions through finite finitistic dimension, weak Gorensteinness,
  approximation, and syzygy stability are in
  [homological-implications:53--61](../homological-implications/CLAIMS.md#53-auslander-condition-weak-gorenstein-reformulations).
  None supplies the missing finiteness unconditionally.
- In the symmetric-generator case A=End_Gamma(Gamma direct_sum M),
  [claim 3](CLAIMS.md#3-second-tor-of-the-stable-quotient-of-a-symmetric-generator)
  identifies the ordinary quotient B=A/AeA by projective factorizations:
  `Tor_2^A(B,B)=DB`. This holds without self-orthogonality. Under positive
  self-orthogonality, A satisfies the full Auslander condition and all
  positive corner Tor vanishes, but this degree-two obstruction over A
  persists whenever B is nonzero. Making the ordinary quotient
  homological already requires proving B=0 in this hard case; see
  [the evaluation proof](notes/2026-09-25-234347-the-second-tor-of-a-gendo-symmetric-quotient.md).
- [Claim 5](CLAIMS.md#5-diverging-syzygies-of-rigid-regular-orthogonal-modules)
  shows that a nonzero infinite-grade quotient B=A/AeA has rigid,
  nonrepeating syzygies whose dimensions and Betti numbers tend to
  infinity over every field. In the symmetric-generator case under
  positive self-orthogonality of N, a Frobenius quotient B has
  self-Ext algebra B^op[t;sigma], with t
  of degree two and sigma induced by its Nakayama automorphism.
  The [coefficient criterion](notes/2026-09-26-012628-frobenius-quotients-and-the-coefficient-finiteness-criterion.md)
  identifies finite generation of Ext_A^*(B,A/rad A) over this
  algebra exactly with pd_A DA<infinity. Thus it cannot hold in
  the hypothetical nonzero case. Over a finite field a power of t
  is central, but centrality does not supply that finiteness.
  Polynomial self-Ext alone supplies neither bounded Betti numbers
  nor periodic syzygies.
- The purported passage from the full Auslander condition to
  Co-Gorensteinness is not an established theorem: either side of
  Co-Gorensteinness is already equivalent to the desired conclusion on
  this stratum. The
  [transpose proof and source correction](notes/2026-09-25-224115-co-gorenstein-gap-and-transpose-witness.md)
  repair the old implication-map edge in homological-implications:52.
  A hypothetical missing simple S yields Tr S of projective dimension
  one on the opposite side, with an actual infinite projective
  coresolution and Ext^1(Tr S,A)=S.
- [Claim 2](CLAIMS.md) supplies finite analogues over every field:
  exceptional bricks of projective dimension one and simple first
  regular Ext can have arbitrarily long finite projective coresolutions,
  already over Auslander-regular algebras. Their exact maximal length
  is proved in the [tensor construction](notes/2026-09-25-230144-exceptional-transposes-with-long-finite-coresolutions.md).
  For m>=3 their [perpendicular categories](notes/2026-09-26-014116-transpose-tilting-and-the-perpendicular-reduction-boundary.md)
  fail the Auslander condition already in degree zero, and their
  exact inclusions lose a nonzero second Ext group. Neither these
  finite properties nor an arbitrarily long finite torsionfree window
  suffices for an induction through perpendicular categories.
- [Claim 6](CLAIMS.md#6-the-trace-quotient-of-the-transpose-perpendicular)
  identifies the actual perpendicular algebra for X=Tr B, where B
  is a right infinite-grade idempotent quotient: it is eAe/J with
  J a nonzero radical ideal. In the symmetric-generator case this
  is (Gamma/tr_(Omega M)(Gamma))^op. The
  [trace-quotient proof](notes/2026-09-26-020037-the-trace-quotient-of-the-transpose-perpendicular.md)
  gives a strictly smaller algebra, but does not establish its
  Auslander condition or preservation of an obstruction. The corner
  quotient Gamma->Gamma/tr_(Omega M)(Gamma) has nonzero Tor_1;
  it differs from the ring epimorphism realizing the perpendicular
  category. [Claim 7](CLAIMS.md#7-centralizer-criterion-for-perpendicular-ext-preservation)
  now characterizes higher Ext preservation: with K=Omega M and
  E=End_Gamma(K), it requires both surjectivity of the action map
  Gamma->End_E(K) and vanishing of Ext_E^{>0}(K,K).
  The second-Ext defect is exactly the cokernel of that action map.
  The [centralizer calculation and finite family](notes/2026-09-26-023207-centralizers-and-the-transpose-perpendicular-ext-defect.md)
  show failure of both Auslander inheritance and second-Ext
  preservation with arbitrarily long finite self-orthogonality
  windows, even in this symmetric-generator setting. The failure
  persists along the [whole syzygy orbit](notes/2026-09-26-031436-periodic-traces-and-brick-syzygies-in-the-exterior-cover.md):
  the ordinary endomorphism rings remain k and the trace ideals
  repeat, while the syzygy dimensions and second-Ext defects grow.
  Thus repetition of ideals over a finite field does not provide
  repetition of these rigid modules. The actual all-degree
  hypothesis remains unresolved.
- [Claim 8](CLAIMS.md#8-finite-self-extension-detection-over-graded-symmetric-algebras)
  gives positive finite tests when Gamma is symmetric and nonnegatively
  graded with Gamma_0 of finite global dimension. The
  [graded Cartan and finite-window proof](notes/2026-09-26-040846-stable-brick-detection-with-finite-global-dimension-in-degree-zero.md)
  and [projective-factor duality](notes/2026-09-26-040059-projective-factor-duality-and-stable-brick-detection.md)
  force a nonprojective module with semisimple stable endomorphism
  algebra to have a positive self-extension within an explicit bound.
  This includes stable bricks even when their ordinary endomorphism
  rings have projective-factor radicals. This covers the symmetric
  trivial extension of every algebra R of finite global dimension.
  The [relative graded argument](notes/2026-09-26-053753-relative-graded-detection-and-projective-restrictions-to-trivial-extensions.md)
  also handles a self-injective degree-zero algebra when both Gamma
  and M restrict projectively to it, using a relative Cartan matrix.
  For T(R) with R self-injective, projectivity of M over R suffices
  for full self-orthogonality to imply projectivity over T(R), without
  any endomorphism hypothesis. An explicit relative resolution has
  bounded kernel dimensions; over finite fields it gives a finite
  self-Ext detection bound. Neither restriction projectivity nor
  such an upper bound is established for arbitrary witnesses. Induction
  from a symmetric R into T(R) preserves a hypothetical obstruction,
  whose induced module would fail both new module hypotheses.
  When Gamma_0 is semisimple, modules
  generated in one internal degree also have a finite projectivity
  test. The [small-layer consequences](notes/2026-09-26-043433-small-layer-self-extension-tests-and-homological-embeddings.md)
  give dimension-independent tests for modules annihilated by Gamma_+
  and, in the degree-one-generated semisimple-degree-zero case, modules
  killed by the radical squared. These tests also apply to stable
  syzygies and cosyzygies. In particular, they give a 2s+1 test for every
  module over a split symmetric algebra with radical cubed zero. The
  stated graded-algebra tests work over every field without splitness;
  the last consequence constructs its grading using splitness. A remaining
  indecomposable fully self-orthogonal
  obstruction must have a nonzero radical in its stable endomorphism
  algebra. No reduction of general witnesses to these module classes,
  or of general symmetric algebras to this graded class, is proved.
  The [heart-construction audit](notes/2026-09-26-045132-finite-heart-obstruction-to-stable-brick-extraction.md)
  rules out treating simple objects in the Chen--Xi heart as finite
  replacement modules: over a symmetric algebra, every nonzero heart
  object has no finite-module representative. Finiteness of the canonical
  heart truncation is itself equivalent to the required projectivity.
- [Claim 9](CLAIMS.md#9-self-extension-descent-through-central-polynomial-extensions)
  gives quantitative self-Ext descent through central polynomial
  extensions, with no degree loss for central 2-power root extensions
  in characteristic two. Its
  [rigidity argument](notes/2026-09-26-062342-rigidity-over-central-polynomial-deformations.md)
  also makes every rigid R[t]/(f)-module a summand of an induced module
  for any monic central f. If the lower coefficients are nilpotent,
  every rigid module is induced from a unique R-module. This also
  holds for central p-power root extensions over perfect fields.
  All finite ARC tests, starting in degree one, are equivalent whenever
  f splits over the residue fields of the block centers, in particular
  for every central monic f over an algebraically closed field.
  The earlier central truncated classification in every characteristic
  is already part of
  [classical-conjecture-campaign:88](../classical-conjecture-campaign/CLAIMS.md#88-rigid-modules-and-arc-under-toral-truncated-extensions).
  These transfers apply to TC2 when R is self-injective. They still
  require the base conjecture. The canonical endomorphism quotient
  does not satisfy the splitting argument's dimension equality:
  Hom_A(DA,B)=0 whereas dim Hom_A(A,B)=dim B. No central polynomial
  presentation or corresponding descent for general algebras is proved.
- [Claim 10](CLAIMS.md#10-self-orthogonality-and-arc-under-formal-central-thickenings)
  gives an actual central-quotient descent when A_n=Lambda/t^n Lambda
  for a finite free central k[[t]]-algebra Lambda. Reduction to A_1
  bijects modules with self-Ext vanishing through any q>=2, preserving
  projectivity and regular-Ext vanishing. Thus all such finite ARC
  tests and all-degree ARC are equivalent. For n>=2 a full obstruction
  would descend with both dimensions divided by n. The
  [lifting and comparison proof](notes/2026-09-26-063922-self-orthogonality-and-arc-under-formal-central-thickenings.md)
  uses the checked Auslander--Ding--Solberg theorem and requires no
  symmetry or finite global dimension of Lambda. The quotient need
  not have an algebra section. Claim 4's scalar-center class cannot
  itself have such a presentation with n>=2: a central k[t]/(t^n)
  embeds in the center, and n divides every corner dimension. Thus
  this descent needs a further obstruction-preserving replacement
  to reach that universally sufficient class. A compatible formal-order
  lift for an arbitrary central nilpotent quotient is also unproved.
  An [explicit Frobenius family](notes/2026-09-26-073714-frobenius-degeneration-and-uniform-tests-on-its-thickenings.md)
  now places every split basic self-injective R in the generic fiber
  of a finite free order with radical-cube-zero special fiber, preserving
  the Cartan matrix. Every finite thickening at zero satisfies a
  self-Ext projectivity test through 3s+1, or 2s+1 when R is symmetric,
  independently of the thickness. This does not prove the test for R:
  every lattice in a hypothetical generic self-orthogonal obstruction
  must have nonzero torsion self-Ext in a degree at most one higher
  than the finite test. The finite-level groups can stabilize in
  dimension while disappearing after localization. Eliminating this
  torsion or constructing a self-orthogonal lattice remains unproved.
- Klász proves the stronger `(4s-2)`-Gorenstein implication for monomial
  algebras, where s counts simple types (arXiv:2508.06957v1, `main.tex`,
  lines 2505--2528). The proof cuts to Nakayama algebras; that reduction
  has not been extended to general algebras.
- The Auslander--Reiten-map characterization is proved over arbitrary
  fields; see
  [homological-implications:56](../homological-implications/CLAIMS.md#56-auslander--reiten-map-characterization-theorem).
  Applying it requires finite projective dimensions of all injectives,
  which is part of the current missing conclusion.

## Current opportunities

- Use the all-degree hypothesis to study the finite-grade injective support
  and its complement, without imposing the stronger bound `4s-2`.
- For unequal left and right finite-grade supports, work after the proved
  descent to their union. A universal proof of equality already suffices
  on the d=0 generator-cogenerator family just identified, even with
  center k and a primitive k-corner in the support intersection. The
  two canonical corners there are both isomorphic to R; their
  isomorphism does not force the two sets of primitive labels to agree.
- Seek an upper bound, even along an infinite subsequence, on the dimensions
  of the actual regular cosyzygies. Their dimensions must tend to infinity
  if the resolution does not terminate, over every field and separately
  for every surviving primitive projective. The
  [Noetherian module-variety argument](notes/2026-09-25-231713-bounded-size-modules-and-growth-of-canonical-cosyzygies.md)
  proves this stronger scope. Finite-field counting alone provides no
  upper bound and does not force recurrence.
- Any tilting, grade-filtration, or corner argument must go beyond the
  already recorded reductions and their unresolved completion or Tor step.
- Investigate the special transpose obstruction just described. An
  argument must use the simple first-Ext module and the full Auslander
  condition; infinite transpose-torsionfreeness alone is the unresolved
  Co-Gorenstein step, not a way around it.
  For an arbitrary infinite-grade simple S, self-orthogonality of Tr S
  would require Ext^1(S,S)=0, which has not been established. The
  transpose of the whole infinite-grade idempotent quotient is partial
  tilting with an explicit completion. Claim 6 identifies its
  perpendicular algebra as a quotient of the corner by a radical
  trace ideal. Claim 7 identifies the separate centralizer and
  self-Ext conditions for higher Ext preservation in the symmetric
  case; none is supplied by a uniform finite window.
  Preservation of the Auslander condition and of a non-Gorenstein
  obstruction both remain unproved.
- Test proposed termination mechanisms against the infinite-dominant-
  dimension case, which is already the classical Nakayama obstruction.

## Durable obstruction from the earlier attack

The earlier finite-stage campaign stopped at an uncontrolled high-grade
sector: finite-level duality, the AR map, and the minimum-tilting chain did
not force omitted simples into the controlled window. Its source audit is
preserved in
[the finite-window obstruction note](notes/2026-08-07-004433-finite-window-obstruction.md).
That was the basis for the 2026-08-07 pivot; the owner has now resumed this
thread with the full conjecture as its target.
