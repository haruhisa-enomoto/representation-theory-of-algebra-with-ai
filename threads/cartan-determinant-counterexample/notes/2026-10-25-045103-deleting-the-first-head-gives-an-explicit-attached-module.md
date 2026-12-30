# The a-head kernel in the semisimple extension family

Date: 2026-10-25T04:51:03+09:00
Agent: /root/field_reductions
Status: `proved/agent` over Q, not independently audited or owner-checked.
This is a source-map addendum to
`2026-10-25-045103-all-semisimple-first-extensions-have-explicit-pushouts-and-full-evaluators.md`.
The repaired relative X cover is separately owned by the graded agent.

Use its nonzero extension pair kappa=(kappa_c,kappa_d) in K=S2^t.
There is an actual map U_kappa->S1 selecting the a_N head and
killing b_N, the coefficient row, all terminal vectors, and K.
Put B_ahead(kappa) equal to its kernel. It has coefficient row
J_N=(T,T,T), directed vectors b_N at vertex one and b_Na' at
vertex two, the additional terminal vectors a_Na',a_Nc,a_Nd,
and the full K. Thus

    dimvec B_ahead(kappa)=(d,d+1,d+4+t).

Its inherited defining products are

    b_N J(u)=J_N(xu),
    b_N c=J_N,2(1)+kappa_c,
    b_N d=J_N,2(y)+kappa_d.

The coefficient multipliers of a_Na',a_Nc,a_Nd are respectively
1,f,h. The map P1->U_kappa with head a_N is monic on R1=rad P1:
it is the identity on the coefficient row, and maps its three
independent directed terminal vectors to the three just displayed.
Its image lies in B_ahead(kappa). Therefore there is the literal
ordinary exact sequence

    0 -> R1 --a_N--> B_ahead(kappa) -> V_kappa -> 0,

where

    V_kappa=(0,kb,kba'+K),
    b a'=ba',       b c=kappa_c,       b d=kappa_d,
    V_kappa J_c=0.

If K=span(kappa_c,kappa_d)+K_unused, the unused complement is an
actual inflated direct summand of B_ahead(kappa), just as it is
of U_kappa. No splitting of the displayed R1 extension is asserted.
In particular neither an R1 direct summand nor H-exactness of this
sequence is used to replace the new kernel by the former ordinary
X-cover kernel. Any such relative statement requires its own source
lifts in the changed evaluator.

Source provenance: frozen scratch SHA256 `28dd98552240aef2b622c9d6402cc1c24592e2ad03c0f30006583ee5a87c7a40` before date and reference normalization.
