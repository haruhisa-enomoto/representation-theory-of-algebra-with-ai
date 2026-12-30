# Improve the current ARC dimension

Date: 2026-10-09T22:45:53+09:00
Agent: /root
Status: stopped by owner on 2026-10-10; target below 7708 unresolved

The owner stopped this campaign on 2026-10-10. The best recorded ARC
dimension remains 7708; no smaller construction was obtained. The mandate
and route descriptions below are historical and do not authorize further work.

## Owner mandate

After the dimension-7708 construction, the owner again explicitly requested:
"set the same goal and continue." The new baseline is 7708. Construct a
finite-dimensional algebra A over a suitable field and a finite
nonprojective module M such that

    dim A < 7708,
    Ext_A^i(M,M direct-sum A)=0 for every i>0.

Any justified strict improvement meets this target. The old 5000 threshold
is not a cutoff for pursuing a valid route. Completion requires a concrete
finite construction, a justified ordinary-algebra dimension, nonprojectivity,
and both all-degree Ext vanishings. A smaller auxiliary object or finite
vanishing window is insufficient.

Field and construction choices remain free within the existing ARC thread.
Use Python QPA; GAP is permitted only if a defect in the Python version is
established. No such defect has been found. Independent mathematical audits
remain deferred. No numerical resource budget was imposed. This mandate does
not authorize manuscript edits or another conjecture campaign. Preserve
shared work and commit coherent durable checkpoints.

## Starting record and outcome

The previous instance of this mandate was completed by the
[extendable row quotient](notes/2026-10-09-214034-arc-8536-extendable-row-quotient.md):
ARC dimension 8536 over Q, eight vertices, and a displayed witness of
dimension 110; symmetric Tachikawa II dimension 17072. The proof is
proved/agent and the row embedding has an exact Python-QPA certificate.
Full final action matrices remain unexpanded.

The [compatible quotient construction](notes/2026-10-09-222659-arc-7708-compatible-quotients.md)
achieved the previous target: ARC dimension **7708**, with eight vertices and
the same displayed 110-dimensional witness. The symmetric Tachikawa II
consequence has dimension **15416**. Two 1152-dimensional eligible pieces
embed compatibly with a 324-dimensional intersection, removing 1980
dimensions from the earlier 9688-dimensional algebra. A finite rational
derived comparison certifies compatibility; the complete-resolution quotient
criterion supplies all-degree vanishing.

The proof and indexed construction are proved/agent. The
[Python-QPA certificate](../../results/auslander-reiten-counterexample/arc-7708-quotient.md)
records the exact finite checks. Full final action matrices remain
unexpanded, and independent audits remain deferred. This is a strict
improvement, not a minimum theorem.

The renewed investigation first tests whether the corner admits additional
eligible subbimodules beyond the compatible 1980-dimensional sum. In
particular, the already certified small arrow extension can detect products
J_l tensor J_r whose socle images are independent of that sum. Other valid
structural reductions remain within scope.

The [below-5000 mandate](CAMPAIGN-ARC-BELOW-5000.md) remains superseded and
unresolved. [ACTIVE.md](ACTIVE.md) records the reduction checkpoint and
remaining discriminators.
