# Computing extensions from vertex-dependent heights in four-level charts

Date: 2026-12-05T21:10:14+09:00
Agent: Codex (relative_bar, constructing agent)
Status: proved/agent, without independent audit or owner check

Use the filtered chart and bar-cochain comparison of [Higher extensions in four-level charts](2026-12-05-203855-higher-extensions-in-four-level-charts-of-filtered-algebras.md).

Let C be a split directed algebra with integer heights η strictly increasing along its arrows. In its four-level chart, the discarded cochain complex also has a two-term cover by rectangles of endpoints. Write M_{≤a} for the low quotient and N_{≥b} for the high submodule. A discarded string with endpoints u,v belongs to the rectangle indexed by each integer a with η(u)≤a≤η(v)−4. That set is an interval. For each a the cochains supported on that rectangle form exactly the ordinary complex for RHom_C(M_{≤a},N_{≥a+4}). The extensions of a string at either end in the coboundary keep it inside the rectangle. Thus there is an exact sequence of bar cochain complexes
     
    0 → ⊕ₐ C*(M_{≤a},N_{≥a+5}) → ⊕ₐ C*(M_{≤a},N_{≥a+4})
      → O*(M,N) → 0,

where O* denotes the cochains the four-level window discards. The first map includes an adjacent intersection with opposite signs, and the second sums the inclusions. Both signs follow from exactness on the contiguous interval attached to a single string. Only thresholds between the least and greatest heights contribute. For an old self-orthogonal pair its new positive extensions in degree p agree with H^{p+1}(O*). In particular a sufficient simultaneous preservation test at every p≥1 is the vanishing of H²,H³,H⁴ of that explicit finite cone. This applies to separate heights at individual vertices or at either end of the disk. Old Hom is preserved if all algebra generators have height difference at most three, since their operators then occur in at least one comparison after identifying the four copies of each site. For the disk the old nonzero extension at the bottom-to-sink rectangle can be killed on its top via the surjective terminal vertical, but the remaining second and third groups have not been canceled for a concrete vertex-dependent choice.
