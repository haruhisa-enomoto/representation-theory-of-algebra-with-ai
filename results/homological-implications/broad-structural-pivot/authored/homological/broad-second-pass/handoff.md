# Bounded second broad-question pass

Constructing agent: `/root/homological_candidates`, 2026-09-27.
No conjecture closure, canonical edit, computation, or data/ output.

## Completed authored result

`low-repdim-corners.md` proves that repdim A <= 3 implies
repdim(eAe) <= 3 over every Artin base. With the already known
representation-finite case, this proves Auslander's desired corner
inequality throughout ambient representation dimension at most three.
The proof is by the exact restriction/right-coinduction adjunction and
the length-one Auslander-resolution criterion. It is proved/agent,
without an independent audit, owner checking, or a novelty claim.

The exact question is the existing AUS-010 record; the source and
allocation checks are in the proof note. No current external literature
screen was run for this proper-range result. In particular, it must not
be presented as a new theorem in the literature without such a screen.

The next genuinely possible negative instance has ambient representation
dimension at least four. The proof's obstruction is precise: at a higher
relative kernel K, maps eM -> eK correspond to M -> Hom_(eAe)(eA,eK),
not to M -> K. Exact restriction therefore need not preserve the later
Hom-exactness conditions. No small-algebra census was started.

## Screened alternative and reason for stopping it

AUS-063 asks for the existence of some projective maximal order in every
central simple algebra over the fraction field of a regular local ring
of dimension at least three. Its existing dossier warns that global
affine counterexamples do not settle the local question.

I proposed an unramified-class mechanism, but root supplied a matching
positive local theorem before construction proceeded: Ojanguren,
*Wedderburn's Theorem for Regular Local Rings*, Documenta Mathematica
(2015), Theorem 3, gives in characteristic zero a decomposition of an
Azumaya algebra as M_n(Delta), with generic Delta division. Root also
identified the period-invertible semilocal extension in
Antieau--Williams, arXiv1311.5273, Theorem 3.8 and following material.
This source assessment is root's contribution, not an independently
rechecked proof here. It blocks the proposed unramified characteristic-
zero mechanism; it does not resolve the original ramified question.
No new source was fetched and no counterexample was claimed.

## Other preserved results from the preceding broad pass

The adjacent `broad-pivot/gnp-multiplicative-detection.md` proves a
conditional form of GNP Conjecture 5.41: compatible unital negative
composition would imply the conjectured -2n vanishing bound by a
full-Z tensor-convolution detector. Existence of that composition is
not established. The separate fresh-agent convolution obstruction is
an authored input concerning one proposed route, not an audit or a
refutation of GNP 5.41.

The adjacent `broad-pivot/wsms-perfect-base-change.md` proves ascent and
descent of both weak detection and SMS generation along algebraic
closure over a perfect field, for the exact finite stable-orthogonal
systems with stable endomorphism field k in Zhang's recorded conjecture.
The general generation claim remains unresolved; the finite-field
route therefore does not supply a shortcut.

Root asked this strand to stop after another constructing agent found
a potential complete resolution of a different existing target.
No claim of that other argument is made or checked here.
