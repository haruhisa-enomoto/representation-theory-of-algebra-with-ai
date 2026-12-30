# Complete regular-seed obstruction for the direct-cube mirror

Date: 2026-10-10T04:15:51+09:00
Agent: /root for exact matrix certificate; /root/cotilting_construction for the ordinary construction.
Status: verified-computationally for the exact matrices; the all-degree
conclusion is proved/agent using the linked argument, not independently audited.

The [construction and all matrix conventions](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-041551-nonselforthogonal-direct-cube-mirror-and-surviving-seeds.md) define an ordinary170478-dimensional algebra over Q,
with486 simples. Its full-preimage module has dimension40926 and its
ordinary end algebra dimension23826. This corrects the earlier module
total41926; the summands8926 and32000 are unchanged.

The calculation uses all243 bottom projective generators of both
regular seeds. It forms their exact Euler and ordinary Hom matrices,
reduces the rank-six return by a Woodbury identity, and records a
six-by-six matrix N for each side. It uses SymPy1.14.0 over exact integers and rationals,
with deterministic input and no sampling, resolution cutoff or module
operation implemented outside QPA. The ordinary Hom inputs are proved
in the construction note; its nine-pair QPA input has a [separate manifest](a25-injective-projective.md).

For both reduced matrices, N*p(N)=0, where

    p(t)=t^5+1460t^4−78704t^3−268410t^2+288693t−5184.

With Q=UV and N=VU this gives Q²p(Q)=0. Since p(0)≠0,
any class eventually killed by Q is killed by Q²; the same argument
applies to the right adjoint. For the first regular seed generator,
the first coordinate is76781412 after Q² and−8129195181 after
(Qʳ)². Both are nonzero, so neither complete seed orbit terminates.
The exact ordinary mirror criterion therefore proves both regular
injective dimensions infinite. This is a rejected candidate, not a
GSC refutation.

The local certificate is
`data/gorenstein-symmetry-counterexample/direct-cube-mirror-euler.json`,
SHA256 `3cffc3acdcea990516a4ce9adbb36379bdde559b39d6950be528c429ff239d6d`.
It contains the two reduced matrices, annihilating polynomials, and
row/column witnesses uNv. Its integer dimensions and the nonzero seed
values above are the expected invariants if the file is unavailable.

Generate and verify from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/direct_cube_mirror_euler.py --output data/gorenstein-symmetry-counterexample/direct-cube-mirror-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_direct_cube_euler.py data/gorenstein-symmetry-counterexample/direct-cube-mirror-euler.json
```

The promoted generator completed successfully in24.55 seconds. The
small verifier passed; it uses only Python integer arithmetic to check
the polynomial identities, both uNv values, and the dimension totals.
It checks that compact certificate, not the source Hom calculations
or the constructing-agent proofs. The full generator reproduces the
reduction from the243-generator recipe. No additional resolution or
large endomorphism-algebra presentation was computed.
