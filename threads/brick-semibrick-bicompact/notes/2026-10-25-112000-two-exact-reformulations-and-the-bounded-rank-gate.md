# Two exact reformulations of finite-size uniqueness, and the bounded-rank gate

Date: 2026-10-25T11:20:00+09:00
Agent: pi (deepseek-v4.1-flash, high reasoning)

Status: logical claims corrected; the conjecture remains open; no new
class result claimed.

Correction (OpenAI coding assistant, October 25): the converse in
Reformulation 1 is not established, and the bounded-rank assertion (G)
is equivalent in strength to Enomoto, by Claim 60 and the vacuous converse.
The implication ordering and claims of strictness below must not be used.
See the [explicit correction](2026-10-25-111735-finite-size-target-and-bounded-rank-correction.md).
The original argument is retained below with its provenance.

## Purpose

The owner asked for a proof of the full finite-size uniqueness implication,
not another corner class. This note records the two exact reformulations that
a general proof should aim at, and the single lemma that currently blocks it.
Neither reformulation is a resolution; they are the correct targets.

## Conventions

A is a nonzero finite-dimensional algebra over an algebraically closed field,
n is its number of simple classes, U(A) says the simples are the unique
n-element semibrick. For a brick B, T_B and S_B are the sets of simple types
in its top and in its socle. Bricks are ordinary (endomorphism ring k).

## Reformulation 1: semibrick size

By the recorded Proposition 2 of
[finite-size semibricks and the brick-discrete boundary](../../brick-conjectures/notes/2026-09-10-212235-finite-size-semibricks-and-the-brick-discrete-boundary.md),
U(A) implies that every semibrick has at most n elements. Hence

    U(A) => brick-finiteness    is equivalent to

    (T)  brick-infinite  =>  some semibrick has at least n+1 elements.

Proof of the equivalence. If (T) holds and A is brick-infinite, a semibrick
with n+1 members has n+1 distinct n-element subsets, at most one of which can
be the simple semibrick, so U(A) fails. Conversely if U(A) fails, some
n-element semibrick is not the simples, so if additionally A is brick-infinite
then (T) holds as stated. So the two failures coincide.

Consequently the target sits strictly between second brick Brauer--Thrall and
Enomoto in the recorded implication graph:
`second BT => ... ` gives infinitely many bricks of one dimension, Enomoto
gives an infinite semibrick, and (T) asks only for n+1 orthogonal bricks. A
proof of (T) need not construct an infinite semibrick.

## Reformulation 2: the bounded-rank gate

Recorded Claim 60: if a family F of pairwise nonisomorphic bricks has the
property that every nonzero cross Hom space contains a map of rank at most r,
then F is a union of at most 2^{|S_r|} semibricks, where S_r is the finite set
of bricks of dimension at most r; over an algebraically closed field an
infinite such family forces an infinite semibrick.

Combining with Reformulation 1, (T) follows from

    (G)  brick-infinite  =>  there is an infinite family of pairwise
         nonisomorphic bricks whose nonzero cross Hom maps have bounded rank.

(G) is a genuine gate: it replaces "produce n+1 orthogonal bricks" by
"produce one infinite family with a rank bound". The two gates are not
equivalent; (G) is sufficient for the target and is strictly stronger than
(T) in general.

## Where the current machinery stops

Every mechanism in the thread either
(i) is class-local (a framing, a corner dimension, a radical condition), hence
can exclude configurations but cannot prove a statement quantifying over all
algebras; or
(ii) proves (G) under a structural hypothesis (uniserial input, truncated
corner, bounded old alphabet), which is exactly how Claims 137--150 close
classes.

The only global reduction recorded is Claim 148: brick-finite is equivalent to
finitely many stable dimension rays, and E-finiteness is known to exclude
rational accumulation only in rank two. So the two live routes to the target
are:

1. prove `E-finite => finitely many stable dimension rays` with irrational
   accumulation handled: this proves Demonet and hence the target;
2. prove (G) for an arbitrary brick-infinite algebra: this proves the target
   directly, without Demonet.

Route 2 has no recorded progress at all, and it is the weaker requirement. A
first concrete subproblem is therefore: for a brick B and a family of bricks
mapping to or from B, find a uniform rank bound forced by the absence of an
infinite semibrick. The recorded obstruction is Claim 38/39: faithful open
bricks can have quadratic radical growth, so no rank bound follows from
faithfulness alone.

## Canonical implications

No ledger consequence beyond the working map: this note fixes the two exact
targets of a general attack. Nothing here is a resolution, and the thread's
current opportunities list already points at route 1 through Claim 148.
