# Quartic canonical extensions of the BM socle quotient

Date: 2026-10-27 12:26:59 JST
Agent: /root
Status: verified-computationally over F₂; the family interpretation is proved/agent. Not independently audited or owner-checked.

For the recorded quadratic Gorenstein algebra A₃₀ and S=A₃₀/soc A₃₀, the space D(P₄/K²) of pure quartic canonical extension parameters has dimension 14. Every parameter is F∘∂ₗ, where F is the cubic socle functional and l ranges over the 14-dimensional dual of A₁. The [construction and proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md) give 58-dimensional commutative Gorenstein rings. No self-orthogonal module is claimed.

The exact calculation constructs A from all 91 quadratic supports in arXiv:2608.09701v1 and its commutativity relations. Native QPA confirms dimension 30, radical layers (1,14,14,1), and socle dimension one. It computes the cubic functional and all products of pairs of quadratic relations in the commutative polynomial quotient.

The 4186 product rows have rank 2366 in 2380 quartic coordinates. Native QPA also verifies that all 14 directional derivative functionals annihilate that matrix and are independent. For l=x₁* only, the first and middle polar ranks are 14 and 26, and the restriction of the middle map to K has rank 13. These ranks are not a claim about every parameter. The parameter-space identities persist under extension of F₂.

Run from the repository root:

```sh
uv run python experiments/commutative-auslander-reiten/quartic_canonical_extensions.py
uv run python experiments/commutative-auslander-reiten/quartic_canonical_extensions.py --verify data/commutative-auslander-reiten/quartic-canonical-extensions.json
```

Manifest:

- Data: `data/commutative-auslander-reiten/quartic-canonical-extensions.json` (local, ignored), 62,615 bytes.
- SHA-256: `67b3a6163b732945f179c2b9431d848a35228dee66534b0cd264b9fd21b3ba3c`.
- Backend: qpa-rust 0.2.1, exact GF(2), Python 3.12 through uv.
- Input: the certificate embeds all 91 quadratic supports, basis words, cubic functional, quartic monomials and 14 parameter functionals. The versioned source TeX is needed only for regeneration.
- Conventions: one vertex, 14 commuting loops; rank and dual-map checks use right modules over the no-arrow one-vertex algebra, with row-vector actions.
- Validation: generation and source-independent verification completed. A corrupted parameter-functional entry was rejected with `Certificate mismatch: linear_cubic_functionals`. Promotion changes only the default output path; the certificate hash is unchanged.

The program checks exact quotient products and native maps; Python generates monomial lists and records outputs. This is a closed linear-algebra computation, not a scan over ring or module parameters.
