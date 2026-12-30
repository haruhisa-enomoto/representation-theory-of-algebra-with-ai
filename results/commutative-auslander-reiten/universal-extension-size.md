# Exact size of the minimal universal-extension seed

Date: 2026-10-27 12:34:43 JST
Agent: /root/structural_route; promoted by /root
Status: verified-computationally over F₂ for the finite Hom dimensions; proved/agent for the extension-size consequence. Not independently audited or owner-checked.

The remaining internal component Ext_A⁴(U,U)_{−3} is zero. Together with the [graded-support computation](quartic-seed-width.md), this places all fourth Ext in internal degree −2, of dimension 5612. The [constructing proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-123443-universal-extension-size.md) consequently gives a minimal universal extension using 5612 copies of U. It is projective-free and has Hilbert polynomial 11224t²+140512t³+22697t⁴+18t⁵, hence dimension 174451. This is an intermediate rigid module, not an ARC witness.

Put C=ΣU. Native QPA computes Hom_gr(Ω²U,C(−3))=0 and End_gr(U)_0=1. The first equality makes the boundary rank in Hom_gr(Ω³U,C(−3)) equal to 18·4=72. Forgetting all actions but x₁,x₂,x₃ gives a restricted Hom dimension of exactly 72. Since that space contains the full Hom and the boundary is already 72-dimensional, the Ext quotient is zero. The second equality shows the graded endomorphism radical has positive degrees, so it annihilates fourth Ext concentrated in one degree.

Generate from the source TeX, or reproduce using only bundled inputs:

```sh
uv run python experiments/commutative-auslander-reiten/universal_extension_size.py --arrows 3
uv run python experiments/commutative-auslander-reiten/universal_extension_size.py --input-certificate data/commutative-auslander-reiten/universal-extension-size.json --arrows 3 --output /tmp/universal-extension-size-reproduced.json
```

Manifest:

- Data: `data/commutative-auslander-reiten/universal-extension-size.json` (local, ignored), 9,947 bytes.
- SHA-256: `11d2e723199a14cd406b768799a238b278067a966a13cb6603e79310974e9d1e`.
- Backend: qpa-rust 0.2.1, exact GF(2), Python 3.12.11 through uv.
- Inputs: the certificate embeds all 91 quadratic supports, six module-presentation columns and the source hash. The reproduction command does not need the source TeX or the earlier certificate.
- Conventions: the finite graded cover on degrees 0 through 8, right matrix modules, M(d)ⱼ=Mⱼ₊d; the restricted Hom has source dimensions (212,249) and target dimensions (54,31).
- Validation: one complete native solve, exit zero, 664.135 seconds. The boundary and degree-zero End calculations completed separately as well. No second 664-second solve was run. The output-path and input-option names were adjusted for promotion, with command-line help and syntax checked; mathematical code is unchanged.

The input-certificate option supplies presentation data and performs a fresh exact calculation. It does not compare saved output fields, so it is a reproduction interface rather than a certificate verifier. The output includes elapsed time, so compare mathematical results rather than byte hashes on a rerun. All finite rank equalities persist under extension of F₂.
