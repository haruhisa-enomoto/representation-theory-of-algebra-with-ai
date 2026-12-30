# Cyclic exterior-reduction audit

The degree-one kernel-chain package does not by itself prove the signed
exterior-transfer reversal needed in the cyclic covering route.

For the canonical 16-state affine-`A2` reduced-word automaton, the word `012`,
and exterior degree `2`, exact polynomial arithmetic gives

```text
tr Lambda^2((E_2+qU_2)(E_1+qU_1)(E_0+qU_0)) = -q^6,

tr (Lambda^2 E_2+q Lambda^2 U_2)
   (Lambda^2 E_1+q Lambda^2 U_1)
   (Lambda^2 E_0+q Lambda^2 U_0)             = -q^3.
```

Thus the two constructions differ already in the smallest cyclic control.
The base trace is nevertheless reversal-invariant here,
`tr pi(012)=tr pi(210)=1+q^3`, and the label-separated degree-two trace is
also reversal-invariant, `-q^3` in both directions.  The witness therefore
does not refute cyclic reversal; it refutes the claimed inference from the
degree-one trace identity to the signed transfer identity.

The verifier reconstructs the transition table from the affine-`A2`
small-root recursion before checking the traces.

```text
uv run python experiments/op-invariance/cyclic_exterior_reduction_audit.py
```

Backend: exact integer polynomial arithmetic in Python.  No random choices,
field specialization, or external algebra package is used.
