Date: 2026-07-13 18:18 JST
Agent: codex
Type: correction

# Correction: the central character is a principal specialization, not the standard `B_2` ribbon quantum dimension

## 0. Scope of the correction

This note corrects only the categorical interpretation in

```text
2026-07-13-1810-codex-quantum-s4-funk-hecke-arm-dictionary.md,
  equations (4.6)--(4.8) and the corresponding trace language;
2026-07-13-1811-codex-four-arm-8w7-harmonic-trace-and-rank-one-corner.md,
  equations (2.4)--(2.6) and the corresponding trace language;
2026-07-13-1814-codex-four-arm-harmonic-bridge-scope-addendum.md,
  items 2 and 4 insofar as they say categorical q-trace.
```

The following statements are **not** affected:

1. the corrected four-arm summand and all exact ORT checks;
2. the polynomial identities

   ```text
   d_k(q)=Gauss(k+4,4)_q-q^4 Gauss(k+2,4)_q
         =[k+1][k+2][2k+3]/([2][3]);                  (0.1)
   ```

3. the PBW harmonic-character interpretation of `(0.1)`;
4. the proved quantum-`S^4` Funk--Hecke arm multiplier in the 18:10 note;
5. the Casimir identity `(k omega_1,k omega_1+2 rho)=k(k+3)` and the
   resulting algebraic exponent simplification.

What must be withdrawn is the unqualified claim that the symmetric factor
in `(0.1)` is the standard ribbon/categorical quantum dimension of the
`B_2=C_2` harmonic representation.

## 1. The exact statement that survives

Put `t=q^(1/2)` and

```text
<n>_t=(t^n-t^(-n))/(t-t^(-1)).                         (1.1)
```

Use the `B_2` realization with positive roots

```text
e_1-e_2, e_1+e_2, e_1, e_2,
```

where the first two roots are long.  Then

```text
rho=(3e_1+e_2)/2,          rho^vee=2e_1+e_2.           (1.2)
```

The five-dimensional vector representation `V_(omega_1)` has weights
`{e_1,e_2,0,-e_2,-e_1}`.  Hence its eigenvalues at the principal torus
element `t^(2 rho^vee)` are

```text
t^4,t^2,1,t^(-2),t^(-4).                               (1.3)
```

The degree-`k` harmonic representation is `V_(k omega_1)`.  Since it is
the traceless quotient of `Sym^k(V_(omega_1))`, the complete-symmetric
function identity and the invariant quadratic trace give

```text
chi_(k omega_1)(t^(2 rho^vee))
 =q^(-2k){Gauss(k+4,4)_q-q^4 Gauss(k+2,4)_q}
 =<k+1>_t<k+2>_t<2k+3>_t/(<2>_t<3>_t).                (1.4)
```

Indeed, centering the five variables `1,q,q^2,q^3,q^4` by `q^(-2)`
produces `(1.3)`.  The degree-`k` complete symmetric function acquires
the factor `q^(-2k)`, while the quadratic trace is torus invariant.  Thus
`(1.4)` is an ordinary character identity, with no quantum-group trace
claim needed.

Equivalently, the precise replacement for the former q-dimension formula
is

```text
d_k(q)=q^(2k) chi_(k omega_1)(t^(2 rho^vee)).           (1.5)
```

This is commonly described as a principal specialization of the Weyl
character.  It is also exactly the centered five-variable PBW harmonic
character already obtained in the two earlier notes.

## 2. The `k=1` diagnostic against the standard ribbon quantum dimension

For `k=1`, `(1.4)` is

```text
q^(-2)d_1(q)=<5>_t
 =t^4+t^2+1+t^(-2)+t^(-4).                             (2.1)
```

By contrast, the standard `B_2` ribbon pivot uses `2 rho`, not
`2 rho^vee`.  On the five vector weights it gives

```text
chi_(omega_1)(t^(2 rho))
 =t^3+t+1+t^(-1)+t^(-3).                               (2.2)
```

The exponent patterns `4,2,0,-2,-4` and `3,1,0,-1,-3` are not related by
a uniform rescaling or inversion of the deformation parameter: their two
positive exponents have ratios `2` and `3`.  Thus `(2.1)` cannot be the
standard ribbon quantum dimension under a hidden one-parameter convention.
This rank-one check already refutes the former categorical wording.

The distinction disappears for simply-laced root data, which is why the
uniform replacement of ordinary integers by symmetric q-integers can look
like the usual quantum Weyl dimension formula.  It matters here because
`B_2` is not simply laced.

## 3. Corrected central trace language

Using `(1.5)`, the central coefficient remains exactly

```text
(-1)^k q^((5k^2+11k)/2)d_k(q)
 =(-1)^k q^((5/2)k(k+3))
    chi_(k omega_1)(t^(2 rho^vee)).                    (3.1)
```

Consequently the candidate scalar has an exact **principal-torus-weighted
harmonic trace** description: antipodal parity, the Casimir scalar
`q^((5/2)k(k+3))`, and the ordinary trace of `t^(2 rho^vee)` on each
harmonic module.  The Casimir scalar can still be compared formally with
a fifth ribbon power after fixing a ribbon convention.  But the complete
coefficient in `(3.1)` is not the standard categorical trace, because its
trace insertion is `2 rho^vee` rather than the standard ribbon pivot
`2 rho`.

Accordingly, the open ORT bridge should be stated as follows:

> Construct a graded transform from the ORT boundary tensor network to
> `direct-sum_(k>=0) V_(k omega_1)` which sends a tail of length `x` to
> the proved quantum Funk--Hecke arm operator and sends ORT closure to the
> antipodal, Casimir-twisted, principal-torus-weighted trace `(3.1)`.

An identification with a genuine categorical q-trace would require an
additional operator or a nonstandard pivotal structure converting
`2 rho` to `2 rho^vee`; no such construction is presently proved.

## Proposed ledger changes

- None without owner instruction.
- If the harmonic program is summarized, use the exact principal
  specialization `(1.4)--(1.5)`, not standard `B_2` ribbon quantum
  dimension.
- Keep the quantum-`S^4` Funk--Hecke arm lemma as proved; this correction
  does not alter it.
- Keep the global ORT-to-harmonic-trace bridge open, now with the corrected
  principal-torus trace in `(3.1)`.
