# Faithful stable source: universal-extension verification

Date: 2026-09-28T19:17:02+09:00
Agent: /root
Status: verified-computationally over Q, F_2, F_3

The displayed 11-dimensional algebra has a faithful rigid brick B and
a minimum stable quotient witness I. Its universal extension E by I
has projective dimension one but is neither rigid nor tau-rigid.
The [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-09-28-191702-faithful-stable-bricks-do-not-repair-universal-extension.md)
contains the definitions and proof over every field, including stability
and minimum-witness uniqueness. This computation is not a census and
does not decide a full campaign conjecture.

## Exact scope and expected checks

Use right modules with row-vector actions, and paths in traversal order.
The quiver has m:1->2, x:2->2 and d:3->2, with x^4=dx=0.
Dimension vectors are B=(2,5,2), I=(1,1,0), E=(3,6,2).
The verifier contains all integer arrow matrices and the injection I->E.

Over each of Q, F_2 and F_3 it checks:

- dim A=11; B and E faithful; End(B)=k; Ext^1(B,B)=0.
- Omega B=P_2+S_2, Omega^2 S_2=S_2 and S_2 nonprojective.
- Hom(B,I)=Ext^1(B,I)=k, Hom(I,B)=0; simple-quotient and
  competing length-two-brick Hom/Ext checks.
- The displayed I->E is monic with cokernel B; End(E) has dimension
  two and square-zero one-dimensional radical with image I and cokernel B.
- Omega E=P_2^2, pd E=1, Ext^1(E,I)=0,
  dim Ext^1(E,B)=dim Ext^1(E,E)=1, and E is not tau-rigid.
- dim Ext^1(I,I)=dim Ext^2(B,I)=dim Ext^2(B,B)=1 and
  dim Ext^1(I,B)=2.

Stability for the weights B:(4,-2,1) and I:(1,-1,0) is proved in
the note, not inferred from sampled submodules.

## Reproduction and local output

From the repository root:

```bash
uv run python experiments/brick-semibrick-bicompact/verify_faithful_stable_universal_extension.py --output data/brick-semibrick-bicompact/faithful-stable-universal-extension.json
```

The completed run used Python 3.12.11 and qpa-rust 0.1.0, the QPA
Rust port's Python binding. The qpa preflight had passed in this session.
Every displayed check passed. Inputs are deterministic; no random
generation or broad search is part of the verifier.

The certificate is
`data/brick-semibrick-bicompact/faithful-stable-universal-extension.json`.
It is local and untracked. It contains the algebra and module inputs,
field-specific checks, conventions, date and versions. Supplying its
path with `--certificate` additionally checks that the fixed inputs and
results match it; versions are recorded, not used as a compatibility gate.
