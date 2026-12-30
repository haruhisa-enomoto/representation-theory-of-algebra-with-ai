# A dual-number character of the rational coefficient End algebra

Date: 2026-10-28T08:00:11+09:00
Agent: /root
Status: verified-computationally over Q. The multiplicativity,
derivation compatibility and trace obstruction are explained in the
[research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-080011-euler-characters-and-coupled-module-extensions.md).

The program uses qpa-rust 0.2.1 and native exact algebra, module,
Hom, radical and linear-space operations. It constructs N(1/6859)
from its displayed B-presentation; no experiment is imported.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/initial_gap_euler_character.py --generate data/commutative-auslander-reiten/initial-gap-euler-character.json
```

The completed run checks dim N=20, dim End_B(N)=60, the End
degree profile (5,43,12), and radical-power dimensions
(60,59,37,21,3,0). It constructs functionals ρ,ℓ with ρ the
residue map, ℓ(1)=ℓ(J²)=0, and ℓ supported in degree one.
The prescribed linear system for ℓ has rank 48. It verifies
that π=ρ+εℓ kills all four coefficient generators and sends
C₀,J₀,K₀ to 1+ε,0,0. These facts certify a derivation-compatible
algebra map to Q[ε]/ε² by the short argument in the note.

The ignored local artifact is
`data/commutative-auslander-reiten/initial-gap-euler-character.json`:
4,136 bytes, SHA256
`b84a766b313b02f79aad5fd1906f6a6094130c30ee9b0a854b7be9b37fb20a65`.
It records the presentation, native End basis, its degrees, the
two functionals and their checks. All assertions passed.

```bash
uv run python experiments/commutative-auslander-reiten/initial_gap_euler_character.py --verify data/commutative-auslander-reiten/initial-gap-euler-character.json
```

No separate replay or independent audit was performed. The engine
version is provenance, not a compatibility gate. Field extension
and arbitrary matrix-size consequences require the proof in the note.
