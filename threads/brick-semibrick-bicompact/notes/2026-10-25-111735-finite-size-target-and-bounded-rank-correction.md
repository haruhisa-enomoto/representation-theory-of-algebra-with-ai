# The finite-size target and the bounded-rank criterion

Date: 2026-10-25T11:17:35+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent logical correction; no conjecture resolved

## The exact target

Let A be a nonzero finite-dimensional algebra over an algebraically closed
field, with n simple-module classes. Let U(A) mean that the ordinary
simples form its unique n-element semibrick. The exact contrapositive of
the target U(A)=>brick-finite is

    If A is brick-infinite, there is an n-element semibrick
    different from the ordinary simples.                         (F)

It is enough to produce n+1 orthogonal bricks, but that is a stronger
conclusion than the one required in (F).

## Correction to the October 25 reformulation note

The note by pi,
[Two exact reformulations of finite-size uniqueness, and the bounded-rank gate](2026-10-25-112000-two-exact-reformulations-and-the-bounded-rank-gate.md),
asserted equivalence with

    Every brick-infinite A has a semibrick of size n+1.             (T)

Its forward argument establishes that (T) implies (F). Its converse
only produces a different n-element semibrick and then asserts the
existence of n+1 members. No enlargement argument is supplied. The
cited Proposition 2 says that U(A) bounds all semibricks by n; its
contrapositive does not reverse this implication. Consequently the
claimed equivalence is unsupported by the recorded argument. This
correction does not assert a counterexample separating (F) and (T),
or claim that no additional theorem could establish equivalence.

The same note placed its target between second brick BT and Enomoto.
The justified order is instead

    second brick BT => Enomoto => (T) => (F).

None of the displayed implications is asserted to be strict.

## The bounded-rank condition has Enomoto's strength

The note's condition (G) asks for an infinite family F of pairwise
nonisomorphic bricks and a fixed integer r such that every nonzero
cross Hom space contains a nonzero map of rank at most r.

Over an algebraically closed field, Claim 60 shows that (G) supplies an
infinite semibrick. Conversely, an infinite semibrick itself satisfies
(G): every cross Hom space is zero, so the condition is vacuous, for
example with r=0. For each fixed algebra, therefore,

    (G) iff A has an infinite semibrick.

The proposed universal implication brick-infinite=>(G) is exactly an
equivalent-strength formulation of Enomoto's conjecture. It remains a
permitted sufficient route to the current goal, but it does not reduce
the obligation to producing a finite competing semibrick. No comparison
of proof difficulty or strictness relative to Demonet follows from the
recorded implication map.

## Consequence for the proof attempt

Retain (F) as the completion target. The
[torsion-chain construction](2026-10-25-111608-torsion-chains-and-two-sided-brick-limits.md)
works with the absence of a semibrick pair in a specific torsion class;
it does not assume the unproved bounded-rank assertion (G). Its two
chains have nonzero cross maps in one direction and unbounded jumps,
so they do not already supply the desired competing semibrick.

## Canonical implications

Mark the affected assertions in the earlier note as corrected and link
this correction from the active route map. The earlier note was not a
catalog claim and changes no established positive class. The eight
general network targets retain their open status. No data file or
computation is associated with this correction.
