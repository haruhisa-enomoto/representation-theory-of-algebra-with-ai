# Graded support of the universal-extension seed

Date: 2026-10-27 12:26:59 JST
Agent: /root/structural_route; promoted by /root
Status: verified-computationally for the finite graded data over F₂; proved/agent for the support consequence. Not independently audited or owner-checked.

For the recorded A₃₀,U₃₁, the exact graded data are

- Ω²U: 18t²+40t³+3t⁴, generated in degree two;
- Ω³U: 212t³+249t⁴+18t⁵, generated in degree three;
- ΣU: 4t⁻¹+54+31t;
- Ext⁴(U,U) has internal support contained in {−3,−2}, and its degree −2 component has dimension 5612.

The [constructing argument](../../threads/commutative-auslander-reiten/notes/2026-10-27-122659-universal-extension-graded-support.md) uses dimension shifting and these finite data to obtain a minimal universal extension supported in degrees 2 through 5. This computation alone does not determine the degree −3 Ext component or the two minimal multiplicities; the [completed continuation](universal-extension-size.md) determines both. The [subsequent output obstruction](../../threads/commutative-auslander-reiten/notes/2026-10-27-122659-universal-seed-output-obstruction.md) needs neither datum.

Native QPA builds the graded covering quiver on degrees 0 through 8, with fourteen arrows between consecutive degrees, and constructs the module, its first three covers, and the dual cosyzygy. All used covers fit completely within the interval. A restricted Hom calculation retaining only generators x₁,x₂ is zero in internal degree −4; since forgetting actions enlarges Hom, this certifies the required full Hom vanishing. For degree −2, native Hom(Ω²U,ΣU(−2)) has dimension 12, giving 212·31−18·54+12=5612.

Run from the repository root:

```sh
uv run python experiments/commutative-auslander-reiten/quartic_seed_width.py
uv run python experiments/commutative-auslander-reiten/quartic_seed_width.py --verify data/commutative-auslander-reiten/quartic-seed-width.json
```

Manifest:

- Data: `data/commutative-auslander-reiten/quartic-seed-width.json` (local, ignored), 10,666 bytes.
- SHA-256: `a90d0ed375c4c1a05eb8415c95aee478c3f6a9d18779d7fa3e7203cca2343712`.
- Backend: qpa-rust 0.2.1, exact GF(2), Python 3.12 through uv.
- Inputs: all 91 quadratic supports and all six module-presentation supports are embedded, with the source hash; verification needs no source TeX.
- Conventions: right matrix modules over the finite graded cover; M(d)ⱼ=Mⱼ₊d; dual actions reverse degrees and arrows, with commutativity identifying the opposite action.
- Validation: generation and the standalone replay completed; replay took 75.8 seconds. The full fourteen-generator Hom solve was abandoned after the smaller vanishing certificate succeeded and contributes no evidence. Promotion changes only the output directory and preserves certificate bytes.

The certificate records actual top dimensions, so β₃(U)=212 is checked rather than inferred from a Hilbert coefficient. All finite identities persist under extension of F₂.
