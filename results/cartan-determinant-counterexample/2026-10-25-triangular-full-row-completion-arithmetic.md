# Exact Cartan arithmetic for the triangular full-row completion

Date: 2026-10-25T00:14:27+09:00
Agent: /root
Status: verified-computationally for one six-by-six integer matrix and its
augmentation-defect identity. Module and resolution claims are proved/agent,
not independently audited or owner-checked.

The [symbolic construction](../../threads/cartan-determinant-counterexample/notes/2026-10-25-001427-full-row-completion-gives-an-augmentation-defect-and-an-actual-finite-resolution.md)
uses the upper triangular coefficient algebra over Q and the actual basic
right-module generator P0 plus P1 plus P2 plus J_e plus Z plus Q_f.
Its source-row Hom matrix has dimension69, rank6, and determinant+1.
The accompanying symbolic proof resolves all six simples and proves global
dimension exactly4; that resolution is not checked by this scalar program.
This is a finite-resolution completion with positive determinant.

Regenerate from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/triangular_full_row_completion_arithmetic.py
```

The [program](../../experiments/cartan-determinant-counterexample/triangular_full_row_completion_arithmetic.py)
embeds the entire matrix, checks its sum, determinant and rank, and verifies
H(-1,2,-2,1,1,0)^tr=(0,0,0,0,0,1)^tr. It has no scratch or data input.
Output: `data/cartan-determinant-counterexample/2026-10-25-triangular-full-row-completion-arithmetic.json`.
Backend: Python 3.12.11, SymPy 1.14.0; exact integer arithmetic.

Program SHA256: `2fac2b6a54ba1fb72fdf70542c2107e2b0bc8d92eabdaf41d9b85d003520e398`.
Output SHA256: `b728ee0cdfb12edd9a6893e5de5fe294b350ced6ffbeebb0764fccdb35cd9844`.
