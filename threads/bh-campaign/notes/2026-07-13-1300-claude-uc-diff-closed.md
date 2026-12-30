Date: 2026-07-13 (sequence ID 1300; wall clock ~09:00 JST)
Agent: claude
Type: handoff

# UC external diff closed: Liu–Sagan's characterization is cover-separation, not union-compatibility

Source obtained and read: Liu–Sagan, "Left-modular elements", arXiv
math/0001055 (JCTA 91 (2000)); local copy
`references/items/arxiv/math0001055/l.tex`. Their general
characterization (Theorem \ref{t_comp}, tex lines ~2399–2411) states:
`x` left-modular ⟺ for all `z < y`, `x∧z ≠ x∧y` or `x∨z ≠ x∨y` ⟺ for
covers `z ⋖ y`, EXACTLY ONE of `x∧z = x∧y`, `x∨z = x∨y` holds ⟺ no two
comparable complements of `x` in any interval containing `x`. This is a
GENERAL-LATTICE statement; the paper contains no closure-system,
union-of-closed-sets, or anti-exchange content. McNamara–Thomas
(math/0404544, "Graded left modular lattices are supersolvable") is
confirmed as the correct reference for the supersolvability criterion
used throughout.

Verdict: Theorem UC (left-modular ⟺ union-compatible, in convex
geometries; note 0400) does NOT appear in the primary suspect. All
three Paper II §5(ii) diffs are now closed (QF → June; λ-TRACE → new
bridge; UC → not in Liu–Sagan), with one residual caveat: the
Edelman–Jamison survey / antimatroid folklore has not been full-text
checked (no local copy located; low-probability but nonzero).

Bonus import: Liu–Sagan's cover-separation form (iii) — "exactly one of
meet/join collapses across each cover" — is a potentially useful
alternative handle on the union-compatible elements of `L_Q` (it
localizes left-modularity to covers, i.e. to single-module additions).

## Proposed ledger changes

None without owner instruction. If recorded: the diff-closure verdict
appended to note 1100's status (3/3 modulo the EJ caveat).
