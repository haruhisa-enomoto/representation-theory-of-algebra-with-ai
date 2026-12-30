# Thread: Exact structures

Status: resolved (initial audit resolved, `proved/agent` 2026-12-16)
Active mode: none
Last updated: 2026-12-16T10:54:24+09:00 by Codex /root
Claim catalog: [CLAIMS.md](CLAIMS.md)

## Owner direction

On 2026-12-16, after reporting a possible counterexample, the owner asked
“So could you audit rump's proof, and also possible counterexample without maximum exact structure?”
and then “new thread about exact structure please”.

## Current theory map

Order Quillen exact structures by inclusion of conflations. A maximum
contains every structure. A maximal element has no strictly larger one.

The [audit and counterexample](notes/2026-12-16-104247-rump-and-two-incompatible-kronecker-exact-structures.md) refute both unrestricted
corollaries on p. 84 of Rump (2011). Deleting one isomorphism class
from finite-dimensional Kronecker representations gives incompatible
exact structures over every field. Weak idempotent completeness still
suffices for a maximum by [Crivei’s Theorem 3.5](notes/2026-12-16-105051-crivei-weak-idempotent-completeness-audit.md).
The cancellation argument passes audit independently of Rump’s claim.

The [corrected classification](notes/2026-12-16-104247-serre-classification-via-the-idempotent-completion.md) uses Serre subcategories
of defects on the idempotent completion, subject to extension closure
of the original category. This corrects the n=1 entries for
[ENO-050 and ENO-051](../enomoto-questions/STATUS.md#eno-050).
The higher result [enomoto-questions:8](../enomoto-questions/CLAIMS.md#8-representable-defects-classify-higher-exact-structures)
concerns n≥2 separately. The counterexample and corrected classification are proved/agent, without
independent audit or owner check.

For skeletally small weakly idempotent complete categories, the
[direct extension of Enomoto’s Theorem 2.7](notes/2026-12-16-105424-enomoto-classification-under-weak-idempotent-completeness.md)
also gives existence without either maximality theorem. Keep actual
representables in the definition of C₂. The summand lemma for C₂ can
fail under this weaker hypothesis and is unnecessary for the classification.
