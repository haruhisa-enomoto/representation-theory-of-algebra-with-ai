# Computation: a canonical uniserial generator evades the Ext test

Date: 2026-11-11T13:52:42+09:00
Agent: OpenAI Codex
Status: verified-computationally over Q, F_2 and F_3 only

The fixed-input calculation checks the modules in the
[all-field proof](../../threads/asai-bicompact/notes/2026-11-11-135242-canonical-uniserial-generators-evade-supporting-ext-tests.md).
It uses right modules, traversal-order paths and row-action arrow matrices.
The quiver is 0 --a--> 1 --b--> 0 --c--> 2 --d--> 0, with relations
ba=dcd=dabcda=0. The module M follows the word abcdabcdc; E is its
extension by the prefix abc, with the additional action u_4 c=v_3.

Program: [verify_uniserial_supporting_ext_counterexample.py](../../experiments/asai-bicompact/verify_uniserial_supporting_ext_counterexample.py).
Backend: qpa-rust 0.2.1, exact rationals and prime fields. No random choices,
module census or floating-point feasibility tests enter this verifier.

From the repository root, run:

```bash
uv run python experiments/asai-bicompact/verify_uniserial_supporting_ext_counterexample.py
```

Local, untracked certificate:
`data/asai-bicompact/uniserial-supporting-ext-counterexample.json`.
The verifier regenerates it from the displayed fixed input after its assertions
pass. No discovery search is rerun.

In each of the three fields it checks:

- dim A=37 and projective dimensions (19,10,8);
- dimvec M=(5,2,3), faithfulness, End(M)=k and Omega M=P_2+S_2;
- dimvec E=(7,3,4), End(E) of dimension 2, Omega E=P_2^3 and the explicit
  exact sequence 0 -> Q_4 -> E -> M -> 0;
- g_M=(1,0,-2), g_E=(2,0,-3), and g_M(M)=-1;
- Ext^1(M,Q_l), for l=1,...,10, is (0,0,0,1,0,0,0,1,0,0);
- all ten Ext^1(E,Q_l) groups and both self-Ext groups vanish;
- the exact exposing weights for Q_1,Q_2,M have the required signs on
  all ten prefixes.

The proof, rather than these finite calculations, establishes that the prefixes
are all quotients, that S(T)={Q_1,Q_2,M}, that T(M)=Fac E, and that {M} is
its canonical lower semibrick. The example refutes the ordinary-Ext-to-weight
criterion, not Asai. The constructing proof and checks have not been
independently audited or owner-checked.
