Date: 2026-07-13 (sequence ID 1330; wall clock ~09:30 JST)
Agent: claude
Type: proof

# The Liu–Sagan cover form of union-compatibility: an alternative route to Theorem UC, and the cover-local test

Unfolding Liu–Sagan's general characterization (math/0001055, Theorem
t_comp (iii): `m` left-modular ⟺ across every cover `z ⋖ y` exactly one
of `m∧z = m∧y`, `m∨z = m∨y`) inside `L_Q`:

> **Proposition LS-COVER (proved).** In a closure system, for a cover
> `z ⋖ y = cl(z ∪ {w})`: if `w ∈ m`, both "meet changes" and "join
> collapses" hold automatically; if `w ∉ m`, meets agree, and the
> Liu–Sagan condition becomes `w ∉ cl(m ∪ z)`. Hence `m` is
> left-modular iff for every cover `(z, y)` with added point `w ∉ m`:
> `w ∉ cl(m ∪ z)` — cover-local union-compatibility.

Consequences:
1. **Alternative proof of Theorem UC's hard direction**: Liu–Sagan
   (iii) ⟹ (i) is general; the convex-geometry content reduces to
   showing "cover-local" implies "global" union-compatibility — for
   `w ∈ cl(m∪d) ∖ (m∪d)`, accessibility yields a maximal closed
   `z ⊆ cl(m∪d)` with `d ⊆ z`, `w ∉ z`, and `z ⋖ cl(z∪{w})` a cover
   violating the cover-local condition. This gives the paper a proof of
   UC entirely by citation + a one-paragraph convex-geometry argument
   (the anti-exchange extreme-point lemma route of note 0400 remains as
   the self-contained version).
2. **A cover-local computational test**: left-modularity of `C ∈ L_Q`
   can be checked only against covers (single-module additions), i.e.
   against the Horn rules directly, without building joins — a cheaper
   certification path for large lattices.

## Proposed ledger changes

None without owner instruction. If recorded: Proposition LS-COVER as
`proved/agent` (with the Liu–Sagan citation), noted in Paper II as the
citation-based proof variant of Theorem UC.
