# Delta={2,m-1}: exact characteristic-zero trace reversal

Date: 2026-07-29T06:54:09+09:00
Agent: Codex
Type: computer-assisted proof
Strand: Problem B
Campaign: universal OP resolution

Depends on:

- `2026-07-28-115042-tube-delta2-alive-law-transfer-theorem.md`
- `experiments/op-invariance/tube_delta2_alive_law_transfer.py`

Artifacts:

- `experiments/op-invariance/tube_delta2_exact_trace_reversal.sage`
- `data/op-invariance/tube_delta2_exact_trace_reversal.json`
- `results/op-invariance/tube_delta2_exact_trace_reversal.md`

## Result

Let `M(s), B(s), C(s)` for `s in {0,1}` be the two weighted letters over
`Z[x]` in the 38-state transfer package for the tube difference class
`Delta={2,m-1}`.  Thus, for example,

```text
M(s)=M(s,0)+x M(s,1),
```

and similarly for `B,C`.  For every binary word `w` and each
`F in {M,B,C}`,

```text
tr F(w) = tr F(reverse(w)).
```

This is an exact identity over `Z[x]`, for words of every length.  Hence the
candidate transfer expression

```text
tr M(w) - tr B(w) - tr C(w) + [w contains 1] x^|w|
```

is reflection invariant in characteristic zero.

This closes the characteristic-zero duality gap in claim 32.  It does not by
itself prove that the transfer expression equals the exact ladder count:
the remaining Problem-B obligation in this family is the two-wall,
crossing-injection, and wrapped formalization of the alive law.

## 1. Reduction to cyclic strongly connected components

The transition matrices are simultaneously block upper triangular after
ordering their common transition graph by strongly connected components.
Only cyclic components contribute to the trace of a word.

There are:

- for `M`, one 26-state component and six 2-state components;
- for `B`, one 6-state component and six 2-state components;
- for `C`, eight 2-state components.

All components except the 26-state `M` component admit a stronger exact
certificate.  For each such component the verifier constructs an invertible
rational matrix `U` satisfying

```text
U F(s,t) = F(s,t)^T U
```

for all four coefficient letters `(s,t) in {0,1}^2`.  The displayed
intertwiners in the data artifact have determinant `+1` or `-1`.  Therefore
they intertwine the two weighted letters over `Q(x)`, and transposing a word
proves its trace-reversal identity.

## 2. The large component is not self-dual before taking traces

Write `A_0,A_1` for the weighted letters of the 26-state component and let
`K=Q(x)`.  A breadth-first word closure at the specialization

```text
(p,x)=(1000003,2)
```

selects 161 word matrices, of maximum word length 9.  The corresponding
161-by-161 pivot minor is nonsingular at this specialization.  Since its
entries are reductions of integer polynomials, its determinant is a nonzero
polynomial over `Z`; the same word matrices are therefore independent over
`K`.

The verifier then works over `K`, not at the specialization.  It solves for
both right successors of all 161 matrices and checks the resulting
322-by-676 residual matrix exactly.  The residual is zero, so the 161 word
matrices form the whole algebra

```text
A=K<A_0,A_1> subset Mat_26(K).
```

If a basis word matrix is sent to its reversed word matrix, the same exact
closure relations are not preserved.  Thus word reversal does **not**
descend to an anti-automorphism of the full 161-dimensional algebra.  This
explains why a single invertible module-level transpose intertwiner does not
exist and prevents an incorrect strengthening of the result.

## 3. Exact reversal on the trace quotient

Put

```text
<a,b> = tr(ab)
```

on `A`, and let

```text
N={a in A : tr(ab)=0 for every b in A}.
```

Cyclicity of trace makes `N` a two-sided ideal.  Every trace of every
continuation factors through the quotient `A/N`.

For the 161 word basis matrices `b_i`, form the Gram coordinates

```text
G_i=(tr(b_i b_j))_j.
```

At `(p,x)=(1000003,2)`, a 73-by-73 pivot minor has full rank.  Exact
`Q(x)` relations then express:

- all 161 rows `G_i`, and
- the 322 rows belonging to `b_i A_s`, `s=0,1`,

in the selected 73-row basis.  The same 483 coefficient rows are applied to
the reversed coordinates.  The verifier checks, over `Q(x)` and on all 161
trace coordinates, that both the ordinary relations and the reversed
relations have zero residual.

Consequently:

1. `dim_K(A/N)=73`;
2. `[b_i] -> [reverse(b_i)]` is a well-defined linear involution of `A/N`;
3. it obeys

   ```text
   R([b_i A_s])=[A_s reverse(b_i)];
   ```

4. the trace functional is fixed, since
   `tr(b_i)=tr(reverse(b_i))` for all 161 basis words.

Induction on word length now gives

```text
R([A_w])=[A_reverse(w)]
```

and hence `tr A_w=tr A_reverse(w)` for every word `w`.  Because both sides
are integer polynomials, the identity over `Q(x)` is the desired identity
over `Z[x]`.

The finite-field specialization is used only to select pivot minors and to
witness that their determinant polynomials are nonzero.  Every closure,
compatibility, and trace identity used in the proof is checked symbolically
over `Q(x)`.

## 4. Reproduction

From the repository root:

```bash
sage experiments/op-invariance/tube_delta2_exact_trace_reversal.sage
```

The successful run recorded:

```text
large algebra dimension                         161
maximum basis-word length                         9
ordinary successor residual                    zero
raw full-algebra reversal residual           nonzero
trace-quotient dimension                         73
quotient domain/reversal residuals        zero/zero
tested quotient rows x trace coordinates    483 x 161
all small-component intertwiners          invertible
final exact M/B/C trace-reversal verdict         true
```

## Canonical implications

- Claim 32's characteristic-zero upgrade is proved/agent by an exact
  computer-assisted certificate.
- The unrestricted `Delta={2,m-1}` tube reflection theorem remains open only
  at the alive-law-to-ladder formalization, not at transfer duality.
- Full-algebra word-reversal self-duality is false and should not be used as
  the target; the correct object is the 73-dimensional trace quotient.
