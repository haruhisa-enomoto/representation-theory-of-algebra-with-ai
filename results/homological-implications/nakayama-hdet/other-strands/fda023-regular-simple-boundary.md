# A regular-simple extension still has a proper wild quotient

Constructing author: `/root/homological_candidates`, 2026-09-28.
Evidence: proved/agent. No independent audit or owner check.

This is a bounded obstruction for the already recorded FDA23-023 (Atlas
Problem 10.5), not a solution or new allocation. The exact question asks for
a wild finite-dimensional algebra with more than ten simples such that no
nonzero proper quotient remains wild. The owning ledger releases this target;
its previous obstruction covers projective extensions of C(2,3,6).

Let B be the canonical algebra C(2,3,6) over an algebraically closed field.
Its source is s, its sink t, and its three arms have lengths 2,3,6. Let M be
a one-dimensional representation at every vertex, with nonzero arrow maps
satisfying the canonical relation. Such modules are the usual homogeneous
regular simples away from the exceptional parameters; the calculation below
only needs the stated dimensions and nonzero maps.

Put H=B/Be_tB. This is the hereditary path algebra of affine E8. Since its
quiver is a tree directed away from s, rescaling bases identifies
M/(Me_tB) with the source projective e_sH: both have dimension one at every
remaining vertex and all arrow maps nonzero. For the one-point extension
B[M], killing the old vertex t therefore gives H[e_sH]. This is the
hereditary path algebra obtained by attaching one new source leaf at s to
affine E8. It has ten vertices and is wild. For example, if δ is the positive
null root on E8, the Tits form takes value 1−2δ_s<0 on the vector with old
coordinates 2δ and new coordinate one.

Thus these nonprojective extensions have a nonzero proper wild quotient and
cannot answer FDA23-023. This extends the candidate exclusion to this specific
regular-simple family; it does not treat arbitrary nonprojective modules,
exceptional-tube modules, or other bases.

The presentation and previous projective-extension result are recorded in
`threads/fd-atlas-problem-resolution/notes/2026-09-13-212529-projective-tubular-extensions-have-wild-quotients.md`.
The exact question and source-status limits are in
`threads/fd-atlas-problem-resolution/status/FDA23-023.md`.
No new source/provider query, module computation, or canonical edit was made.

The released FDA23-042 and FDA23-068 were screened at their current ledger
boundaries. No new mechanism was found beyond the recorded nonmonomial
fixed-quiver and general domesticity-degeneration gaps. They were not
allocated or computationally retested.
