# Corrected Euler determinants for the ordered five-site profiles

Date: 2026-11-19T20:24:38+09:00
Agent: /root/endomorphism (raw sixth-leaf calculation), /root/transport (historic incidence and parity replay), /root (scope and record correction)
Status: proved/agent for the contraction; verified-computationally for the finite profiles below. No independent audit or owner check.

The [direct module calculation](2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) corrects the row at D L₆. The diagonal summand q contains L₄ and L₅, so the third right leaf requires a different raw packet pairing. The old bound in [the two-label construction](2026-11-19-154719-leaf-factors-on-both-sides-of-the-five-component-construction.md) only uses D L₄ and D L₅. Inflated left factors at L₆ and ordinary satellite arrows with zero Euler transfer also preserve that calculation. The first incorrect use on the old core occurs in [the three ordered profiles](2026-11-19-164041-three-negative-units-on-an-ordered-five-site-core.md).

| Physical input | Corrected ordinary Euler determinant |
|---|---:|
| Five-site ordered core | −363,788,945 |
| Five-site source output, also the first split-satellite base | −55,131,507 |
| Extra increasing brick | 123,836,155 |
| Single swap | 1,163,427,409 |
| Double swap | 482,912,799 |
| Strict three-swap | −119,416,321 |
| Two increasing submodule outputs | 1,345,098,985 |
| 130 components | 9,238,323,061 |
| 300 components | −13,108,804,501 |
| 195 components, 38 brick exits alone | −294,646,991 |

With a signed satellite the two columns below are the two retained choices of its exterior factors. The final column negates one unused copy of a source-to-sink upper on the indicated edge, with one-based old sites.

| Physical input | Brick exteriors | Projective and source exteriors | Signed unused copy |
|---|---:|---:|---|
| Original | −257,123,857 | 483,908,027 | — |
| Single swap | 2,877,494,077 | −1,006,818,713 | 4->5 gives 3,604,363,839 |
| Double swap | 1,859,392,203 | 4,412,519,367 | 5->3 gives 438,045,151 |
| Strict three-swap | −425,361,869 | −3,795,761,435 | — |

The physical submodule row for D Ī remains (18,−4,0,−3,−3,−3). The correct rows satisfy k_DL6 = k_DT−k_DZ−k_DL4−k_DL5. Thus the former substitution for 2k_Ī in terms of these six rows is invalid. The computation here uses the seventh row explicitly. The former 15- and 5-dimensional reductions, their minors, and the mod-three swap test derived from them do not apply to the corrected Euler matrix. The counts 21/22/21 for masks concern that former expression only.

The cyclic complexes and path arguments use the modules and their Yoneda products; their dimensions and the associated Tor obstructions stand. The value −567 for the quotient by all lower products uses the raw modules after removing the packets and remains valid. The [new 165- and 195-component units](2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) have different private sink exits and connector multiplicities. The [replay and input list](../../../results/cartan-determinant-counterexample/2026-11-19-ordered-euler-corrections.md) give the integer evaluations.
