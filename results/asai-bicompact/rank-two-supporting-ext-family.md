# Computation: the rank-two supporting-stable Ext-test family

Date: 2026-11-11T14:22:54+09:00
Agent: OpenAI Codex
Status: verified-computationally for r=1,...,5 over Q, F_2 and F_3

The fixed-input calculation checks 15 members of the family in the
[all-field proof](../../threads/asai-bicompact/notes/2026-11-11-142254-rank-two-canonical-bricks-with-unbounded-presentation-defect.md).
Use right modules, traversal-order paths and row-action matrices. The algebra
has arrows a,b:1->2 and y:2->2, with relations y^2=by=0. The proof specifies
M_r, its quotient C of dimension vector (1,2), and its extension E_r.

Program: [verify_rank_two_supporting_ext_family.py](../../experiments/asai-bicompact/verify_rank_two_supporting_ext_family.py).
Backend: qpa-rust 0.2.1, exact rationals and prime fields. There are no random
choices, numerical feasibility tests or module-enumeration claims.

From the repository root:

```bash
uv run python experiments/asai-bicompact/verify_rank_two_supporting_ext_family.py
```

Local, untracked output: `data/asai-bicompact/rank-two-supporting-ext-family.json`.
The command regenerates the certificate after all assertions pass. It reruns
only the fixed examples, not a discovery search.

For each field and each r=1,...,5, the assertions check:

- dim A=6, dimvec M=(r,2r+1), dimvec E=(2r-1,4r-1);
- M faithful, End(M) of dimension 1, and Ext^1(M,M)=Ext^1(M,S_1)=0;
- Omega M=S_2^(r-1), Omega E=P_2^(r-1), with r=1 projective;
- g_M=(r,1-r), g_M(M)=1+r-r^2, g_E=(2r-1,1-r), g_E(E)=r;
- End(E) of dimension r, Ext^1(E,E)=0, and pd E=1 for r>1;
- End(C) and Hom(M,C) of dimension 1, Hom(C,M)=0, Ext^1(M,C) of dimension r-1;
- the displayed projection E->M is surjective with kernel C^(r-1).

The symbolic proof establishes the unrestricted r and field scope, the
complete set S(T(M))={S_1,M}, functorial finiteness and the canonical-label
identification. The finite checks alone do not establish these conclusions.
The example refutes an Ext-to-weight criterion, not Asai. Neither proof nor
calculation has been independently audited or owner-checked.
