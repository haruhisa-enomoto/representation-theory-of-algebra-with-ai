# Hereditary-factor coefficient calculation

Date: 2026-10-10T06:24:12+09:00
Agent: /root
Status: verified-computationally for the stated finite rational scope

For B=C tensor Q(a→b), the program constructs the 60-dimensional twisted
trivial extension E and checks the three modules X=s_f tensor N with
N=S_a,S_b,P_a. For Y_X=(X tensor_B^L E)[-1], all three have

    dim stableHom(X,Y_X[-1])=1,
    dim stableHom(X,Y_X)=1,
    dim stableHom(X,Y_X[7])=0,
    dim Ext^1(X,X)=0,       dim Ext^7(X,X)=1.

The [mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-062412-hereditary-factor-obstruction.md)
explains why these finite inputs retain Ext^1 in the specified two-branch
construction. Other modules over E and other constructions are outside scope.

- Program: `experiments/auslander-reiten-counterexample/check_hereditary_factor_obstruction.py`.
- Output: `data/auslander-reiten-counterexample/hereditary-factor-obstruction.json`.
- Output size: 24229 bytes.
- SHA-256: `9f328af7bd0f0456360a19e99934c91c18b1615bece000d63d69df6b43a865ff`.
- Backend: Python QPA, `qpa-rust` 0.1.0, Python 3.12.11.
- Field: Q, q=2.
- Conventions: right modules; paths multiply in traversal order; [1] is
  cosyzygy. Vertices are ordered (ea,fa,eb,fb).
- Runtime: 2.53 seconds for the tracked generator.

Regenerate from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_hereditary_factor_obstruction.py --output data/auslander-reiten-counterexample/hereditary-factor-obstruction.json
```

The input presentations are specified within the program. The output records
the B and E presentations, projective prefixes, induced-cokernel and four
cosyzygy dimension vectors, X and Y action matrices, and the finite Hom and
self-Ext values. The self-Ext prefix through degree twelve is
(0,0,0,0,0,0,1,0,0,1,0,0) in all three cases; no later degree is claimed.
The construction of E uses native products inside a 120-dimensional tensor
algebra and native linear solves to obtain the sixty-dimensional subalgebra.
No large generic trivial-extension computation or GAP fallback is required.
Timestamp and runtime metadata may change the output hash on regeneration.
