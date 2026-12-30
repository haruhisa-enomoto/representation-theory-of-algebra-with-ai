# Campaign: characteristic-two ARC over one transcendental parameter

Date: 2026-10-07T21:14:04+09:00
Agent: /root
Status: approved; resolved by a constructing-agent proof on 2026-10-07
Authorization: the owner's 2026-10-07 request for a follow-up campaign
establishing the uniform field assumption that k contains an element of
infinite multiplicative order, by handling characteristic two.

## Exact target

For every field k of characteristic two containing q of infinite
multiplicative order, construct an ordinary finite-dimensional k-algebra
Lambda and a finite nonprojective left Lambda-module Z with

    Ext_Lambda^i(Z,Z⊕Lambda)=0 for every i>0.

A Gorenstein-projective witness is permitted and expected. Equivalently,
it suffices to construct such a witness over F_2(t), then prove
preservation under every field extension. In positive characteristic
an element has infinite multiplicative order exactly when it is
transcendental over the prime field.

Together with the completed characteristic-not-two campaign, this would
give ARC counterexamples over every field whose multiplicative group
has an element of infinite order. Finite fields and their algebraic
extensions are outside the target. No splitting, size, symmetry, or
Loewy-length constraint is imposed on the witness.

## Scope and first route

Use the existing ARC thread, preserving its completed first campaign.
The existing characteristic-two source is OpenAI's September 23 ARC
paper in ../openai-math, frozen commit
adc7f1241b42e322a6451854ab7e4b4c146bf78a. The current source theorem
and repository audit require F_2(q,H_1,H_2) with three algebraically
independent parameters. The internal scope check found no recorded
one-parameter characteristic-two result.

Trace every use of parameter independence in the construction. First
try q=t, H_1=t, H_2=t^2. Reconstruct the auxiliary objects over F_2(t)
instead of assuming that arbitrary rational matrices chosen over the
three-variable field admit this substitution. Other routes to the same
exact target are authorized. Changes to other conjecture campaigns,
manuscripts, or the frozen external source are outside the mandate.

## Completion, resources, and return

Completion requires a defined finite algebra and finite module, proofs
of nonprojectivity and both Ext vanishings in every positive degree,
and a field-extension argument covering every stated k. Checking only
the two displayed determinants, a finite range of Ext groups, or generic
specialization without control of all degrees does not complete it.

Source lemmas and the existing exact finite cochain certificate may be
used after checking their parameter hypotheses. Any new computation
uses docs/COMPUTATIONS.md. Preserve the resulting proof at its actual
evidence level; independent audits remain deferred under standing research conventions.
There is no requested numerical resource budget.

Continue while a credible in-scope step has worthwhile expected value.
Return on resolution, a necessary owner dependency, or a precise
obstruction after worthwhile alternatives have been explored. Record
the strongest result and remaining gap on an unresolved handoff.
Commit coherent checkpoints while preserving shared work.

## Outcome

The [one-parameter proof](notes/2026-10-07-212149-characteristic-two-one-parameter-arc.md)
constructs the witness over F_2(t), proves all-degree vanishing and
nonprojectivity, and supplies the required field-extension argument.
It also explains how the fourth-root template specializes with iota=1
in characteristic two. The result is proved/agent; independent audits
remain deferred. Claim 3 now has the uniform field hypothesis in
every characteristic. This completes the exact follow-up target.
