Date: 2026-07-21T08:19:26+09:00
Agent: codex
Type: proof

# A counterexample also forces infinite endomorphism-side finitistic dimension

## Scope

Let `A`, `T`, `I`, `R=A/I`, and the right `R`-modules `L_j` be as in
claims 1 and 2, and put

```text
B=End_A(T)^op=End_R(T)^op.
```

The equality of endomorphism rings holds because the `A`-action on `T`
factors through `R`.  The module `T` is an `R`--`B`-bimodule and is a
classical `1`-tilting left `R`-module.

## Result

If `T` is not `1`-tilting over `A`, then

```text
findim(mod-B)=infinity,                                         (1)
```

where `mod-B` denotes finitely generated right `B`-modules.  Equivalently,
the little finitistic dimension of left `B^op`-modules is infinite.
Consequently,

```text
FDC_L(End_A(T)) => T is 1-tilting over A.                        (2)
```

This is an endomorphism-algebra companion to the quotient criterion
`FDC_L(R^op) => T is 1-tilting` in claim 1.  It is also a formally weaker
fixed hypothesis than finite global delooping level of
`B=End_A(T)^op`, since global delooping bounds the finitistic dimension on
the opposite module side.  The endomorphism-side and quotient-side FDC
criteria are equivalent in strength here, not independent hypotheses:
the same derived equivalence identifies finiteness of the two relevant
finitistic dimensions.  The added content is the endomorphism-side
formulation and the explicit module witnesses below.

More concretely, the modules

```text
M_j=L_j tensor_R T
```

are nonzero finitely generated right `B`-modules of finite projective
dimension, and their projective dimensions are unbounded.

## Proof

Classical tilting theory gives a standard derived equivalence on the
opposite module sides

```text
F=- tensor_R^L T : D^b(mod-R) -> D^b(mod-B).                    (3)
```

Claim 2 proves `Tor_{>0}^R(L_j,T)=0`.  Hence (3) sends `L_j` to the
ordinary module concentrated in degree zero

```text
F(L_j)=M_j=L_j tensor_R T.
```

The equivalence is conservative, so `M_j` is nonzero.  Since `L_j` has
finite projective dimension, it is a perfect complex; a standard derived
equivalence preserves perfect complexes.  Thus each `M_j` also has finite
projective dimension over `B`.

It remains to see that these dimensions cannot be bounded.  Fix a bounded
two-sided tilting complex inducing a quasi-inverse to (3), and let `c` be
the length of its projective amplitude.  Applying that fixed complex to a
projective resolution of a right `B`-module `M` of length `d` gives, after
the standard truncation, a right `R`-projective resolution of
`F^{-1}(M)` of length at most `d+c`, after enlarging `c` once to account
for the two endpoints.  The constant is independent of `M`.  Therefore a
uniform bound on `pd_{B^op}(M_j)` would give a uniform bound on
`pd_{R^op}(L_j)`.

Claim 1 gives `pd_{R^op}(L_j)=j+1`, so no such uniform bound exists.  The
finite projective dimensions of the `M_j` are unbounded, proving (1).
Statement (2) is its contrapositive, using `B^op=End_A(T)`.

## Canonical implications

- Add the fixed endomorphism-side criterion
  `FDC_L(End_A(T)) => T is 1-tilting`.
- Record the equivalent-strength transfer of the quotient-side FDC failure
  to the right-module side of `End_A(T)^op`.
- Retain the explicit witnesses `M_j=L_j tensor_R T`; their concentration
  in degree zero is exactly where the `T`-acyclicity of claim 2 is used.
