Date: 2026-09-01T21:18:19+09:00
Agent: codex

# Second method-led selection pass: the stabilization wall

## Outcome

No conjecture is allocated after the second target-selection pass.  The pass
found no exact open conjecture for which a credible easy-to-middle
Xi--Zhang transfer survives the hypotheses.  The recurrent obstruction is
now precise: the construction has sparse morphisms only after maps through
projectives have been removed and syzygy has been inverted.  Ordinary Ext,
self-injective stable categories, and reversible orbit constructions retain
exactly the information which Xi--Zhang need to lose.

This is a return checkpoint under the campaign contract, not a claim that no
future Xi-derived counterexample exists.  It closes the direct targets found
in two method-led passes and prevents the campaign from continuing by
unrelated general methods.

## Literature corrections

Two initially plausible targets were already closed.

- The finite-dimensional primitive-idempotent statement in Ingalls--Paquette,
  *Homological dimensions for co-rank one idempotent subalgebras*,
  arXiv:1405.5429v2, is proved in that paper.  Their broader Conjecture 4.13
  is proved for semiperfect noetherian rings by Klapproth,
  arXiv:2111.03311v3, TeX lines 203--215 and 583--592.
- The conjecture that a singularity category of an Artin algebra has no
  nonzero silting object is already a theorem: Chen--Li--Zhang--Zhao,
  arXiv:2301.01897v2, TeX lines 224--258.  Xi--Zhang refute the stronger
  presilting statement, not this silting theorem.

The Ringel brick-chain target was excluded before this pass because it is
already settled in this repository; see
[`paper-conjecture-resolutions: brick-chain filtration`](../../ringel-brick-chain-filtrations/notes/2026-08-12-202140-brick-chain-filtration-finiteness-over-fields.md).

## The ordinary-Ext wall

Evidence status: proved/agent.

The Finitistic Auslander Conjecture of Wei, arXiv:0802.1085v3, TeX lines
1087--1130, was the strongest apparent ordinary-homological fit.  The Xi
parameter orbit seemed at first to offer Ext groups whose last nonzero degree
could be moved arbitrarily far.  This is false: the sparse calculation is a
stable-Hom calculation, not an ordinary-Ext calculation.

Here is the exact obstruction.  Use Xi--Zhang's notation for a polynomial
`F` of degree `n>=2`, the algebra `A_F`, the elements `h_a`, and the cyclic
modules `N_a=A_F/A_F h_a`.  Put `a_j=F^[j](a)`.  Splicing the exact sequences

```text
0 -> N_{F(c)} -> A_F -> N_c -> 0
```

gives a projective resolution of `N_a` whose degree-`j` differential is right
multiplication by `h_{a_j}`.  Applying `Hom_{A_F}(-,N_b)` gives the cochain
complex whose corresponding differential is left multiplication by
`h_{a_j}` on `N_b`.

As a vector space,

```text
N_b = K·1  +  E/K h_b,
```

and the radical-square part `W` acts as zero.  Left multiplication by `h_c`
is zero when `c=b`; otherwise it has rank one and kernel `E/K h_b`, of
dimension `n`.  Therefore, for every `d>=1`,

```text
dim Ext^d(N_a,N_b)
  = dim ker(h_{a_d}·-) - dim im(h_{a_{d-1}}·-)
  >= n-1 > 0.
```

Thus every pair in the natural Xi family has nonzero ordinary Ext in every
positive degree.  The projective-factor maps producing this persistent
`n-1`-dimensional part disappear in stable Hom, and the remaining
one-dimensional transition is then killed in the singular colimit when
`F'=0`.  That two-stage loss is the counterexample mechanism itself.

Consequently, the direct Xi family cannot produce finite but unbounded
Auslander bounds.  Repairing it would require a different ordinary-Ext
construction rather than a transfer of the audited example, so the
Finitistic Auslander target is released.

## Reversible-category wall

The following targets all require syzygy or the relevant dynamics to be
reversible, which prevents the Xi transition from dying.

- The Periodicity Conjecture, arXiv:2012.11927v4, requires an invertible
  bimodule twist.  The map `a -> F(a)` in the derivative-zero example is
  deliberately noninvertible.
- The finite weak-simple-minded-system conjecture in
  arXiv:2509.24184v2, TeX lines 2250--2254, concerns stable categories of
  self-injective algebras.  There syzygy is already an autoequivalence, so it
  cannot kill a nonzero stable morphism under iteration.
- Stable-equivalence versions of the Auslander--Reiten conjecture require an
  equivalence of whole stable categories, whereas Xi--Zhang only obtain loss
  after passing from a non-self-injective stable category to its syzygy
  localization.  No standard self-injective or Gorenstein realization
  preserves the derivative-zero collapse; this agrees with the first-pass
  Gorensteinization obstruction.
- Booth's singular-generator conjecture, arXiv:1911.09626, requires a
  commutative Gorenstein realization.  In that setting syzygy on maximal
  Cohen--Macaulay modules is again invertible, and the standard realization
  routes either erase the Xi object or retain its ordinary self-extensions.

These are method incompatibilities, not resolutions of the conjectures.

## Brick terminology and framing traps

The Xi algebra is local.  Every nonsimple indecomposable finite-length module
has a nonzero square-zero endomorphism obtained by composing a simple quotient
with a simple submodule, while a decomposable module is already not a brick.
Thus the only ordinary brick is the simple module.
Passing modulo projectives can kill such endomorphisms, so the Xi family does
produce many stable-category bricks.  No eligible conjecture found in the
pass asserts that these must be ordinary bricks.

In particular, the Chindris--Kinser--Weyman conjecture as stated in the
Mousavand--Paquette survey, arXiv:2508.11789v1, TeX lines 792--824, is not
about stable-category bricks.  Its term `stably-discrete` refers to
zero-dimensional King-stability moduli.  A King-stable module is already an
ordinary brick, so the local Xi algebra satisfies the known implication from
brick-discrete to stably-discrete and gives no counterexample.

The natural one-point framing of `N_a` has the opposite problem.  As recorded
in the first selection pass, it kills the nilpotent ordinary endomorphisms but
simultaneously gives the whole family one common King stability weight.  It
therefore supports the Stable Brick Conjecture rather than refuting it.

## Remaining selection verdict

The other direct candidates examined in this pass were the singular
generator conjecture, the stable Auslander--Reiten conjecture, periodic orbit
category density, weak simple-minded-system completion, and the finitistic
Auslander conjecture.  Together with the targets released in the first pass,
they exhaust the credible exact conjectures located by the following Xi
features:

- controlled polynomial syzygy orbits;
- derivative-zero transition maps;
- stable-to-singular loss of information;
- arbitrarily large orthogonal exceptional families; and
- one-point framing of local cyclic modules.

No target remains for which an explicit witness and an all-scope failure
certificate are both visible without discarding the Xi mechanism.  The
campaign therefore returns unresolved at the selection stage.  A renewed
attack needs either a new exact conjectural lead whose conclusion is stated
inside a nonfaithful stabilization, or owner authority to relax the method
restriction.

## Canonical implications

- No conjecture is allocated.
- The Finitistic Auslander Conjecture is released from the Xi-transfer pool by
  the all-degree ordinary-Ext obstruction above.
- Periodicity, weak simple-minded systems, stable equivalence, and Booth's
  generator conjecture are released in their direct reversible-category
  forms.
- The CKW `stably-discrete` conjecture is excluded as a terminology false
  lead, not resolved.
- The two method-led passes have exhausted the currently credible direct
  Xi-transfer targets, triggering the campaign's unresolved return condition.
