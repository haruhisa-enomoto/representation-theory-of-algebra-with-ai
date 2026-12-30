# Resolution campaign: Hom order and virtual degeneration

Date: 2026-09-13T14:55:50+09:00
Agent: /root
Status: complete; FDA23-066 refuted by agent proof

## Owner mandate

On September 13 the owner authorized a new resolution campaign on an
autonomously selected FD Atlas question, explicitly excluding open-ended
questions, and requested an agent-set goal and immediate work. The goal is
to resolve one currently nonclosed exact Atlas statement by a complete proof
or certified counterexample produced in this campaign. Precise questions and
problems are eligible under this explicit mandate. Selection and in-pool
pivots are authorized; a literature-only settlement requires reselection.

This is a standalone Atlas campaign. It does not replace the separate union
program or change its historical allocation and resolution totals. The older
[`CAMPAIGN.md`](CAMPAIGN.md) preserves the completed FDA23-047 campaign.
Existing source exclusions and separately allocated classical and brick work
are respected. No new thread or manuscript work is part of this mandate.

## Exact target

FDA23-066, Question 15.8 in the frozen December 29, 2023 Atlas, pp. 295–296:
for every algebraically closed field k, every finite-dimensional k-algebra A,
and all finite-dimensional left A-modules M,N with dim M=dim N, does

dim_k Hom_A(M,X) ≤ dim_k Hom_A(N,X) for every finite-dimensional X

imply the existence of a finite-dimensional A-module Z such that N⊕Z lies
in the Zariski closure of the change-of-basis orbit of M⊕Z?

The reverse implication is known. A proof must preserve the full field and
algebra scope. One certified counterexample over an algebraically closed
field suffices to refute the universal statement. The initial construction
work may use C without narrowing the positive target.

## Starting evidence and first route

The [September 10 source audit](notes/2026-09-10-195243-hom-order-pivot-and-finite-exact-certificates.md)
checks the source and records the preceding unresolved attack. The ledger,
claim catalog, note search and settled-conjecture index contain no exact
resolution; the preceding union session explicitly stopped this attack.

[Claim 9](CLAIMS.md#9-constructibility-forces-bounded-virtual-degeneration-certificates)
gives a finite-exact-certificate characterization and a constructibility
obstruction. Its [evidence note](notes/2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md)
also excludes the previously tested projective-to-regular quantum-exterior
families. Those families will not be treated as fresh counterexample leads.

The first route compares matrix-rank inequalities with the exact-functor
criterion, seeking either a finite certificate forced by all Hom tests or a
necessary inequality for virtual degeneration that those tests miss.
Derksen–Klep–Makam–Volčič, arXiv:2109.09418v2, source lines 735–804,
is the matrix-pencil starting point; its ordinary-degeneration counterexample
does not refute virtual degeneration.

The September 13 forward-citation query for Smalø–Valenta,
DOI 10.1080/00927870500542838, completed at both Semantic Scholar and
OpenAlex (three records each; three merged records, including two versions
of one work). The leads concern submodules/composition series and finite
field extensions. This is discovery coverage, not a mathematical resolution.
The original Bongartz source's larger citation neighborhood was checked in
the linked September 10 audit, with its recorded provider limitations.

## Completion and return conditions

Only a complete audited proof of the exact statement or a certified
refutation completes the goal. A finite calculation, a proper subclass,
an equivalent reformulation, an unbounded-size conjecture, or discovery of
an existing resolution does not. Any computational counterexample must
include its mathematical proof, certificate and verification program.

Continue while credible in-scope work has worthwhile expected value.
Checkpoint coherent results and precise obstructions. An unresolved return
must identify the remaining gap and why the current routes have diminishing
expected value or require owner input. There is no owner-imposed token or
computation budget. The agent goal remains active until actually resolved.

## Resolution

Completed: 2026-09-13T17:03:56+09:00.
[Claim 14](CLAIMS.md#14-hom-order-does-not-imply-virtual-degeneration)
refutes the exact target over C. The [proof](notes/2026-09-13-170356-hom-order-without-virtual-degeneration.md) constructs
1164-dimensional modules over a 53-dimensional algebra. All Hom
inequalities follow from the total homology of four complexes, whereas
a coherent-sheaf Hom functor on an elliptic curve excludes every common
stabilizer. The evidence status is proved/agent, not owner-checked.

The [verification record](../../results/fd-atlas-problem-resolution/2026-09-13-elliptic-hom-obstruction.md)
contains exact commands and a machine-readable certificate of all
projective presentations and endpoint dimensions. The mathematical
proof, rather than the finite Hom screen, establishes the universal
comparison and nondegeneration. The Atlas resolved count rises from
11 to 12 of 70. The separate union's historical totals are unchanged.

The campaign's earlier criteria and bounded diagnostics remain in the
linked evidence of Claims 10–13 and the committed notes and results.
They are not counted as additional resolutions. The final proof uses
neither an unbounded-certificate family nor multiplicity cancellation.
