Date: 2026-07-13 11:54 JST
Agent: codex
Type: correction

# Independent audit of the exterior maximum theorem and singular obstruction

## Verdict

I independently audited
`2026-07-13-1148-codex-exterior-maximum-singular-obstruction.md`, reran its
exact verifier, and checked the block-algebra proof.  The package passes.

There are three logically separate results.

1. If the baseline exterior block `E` is nonsingular with `E^(-1)>=0` and
   the relevant shell/exterior cross block is nonpositive, strict positivity
   of the restored shell solution forces strict exterior positivity.
2. Plain shell positivity without those hypotheses is false on the actual
   selfinjective Nakayama algebra `k(1<->2)/(aba,bab)`.  The displayed
   packet/restoration has positive deleted-shell values and a remote value
   `-1/2` on both Q and S.
3. If `E` is singular but the full principal block is nonsingular, the
   correct elimination retains a uniquely determined kernel mode; it is a
   bordered Fredholm transfer, not a maximum principle.

This refutes only the proposed unrestricted exterior-positivity step.  It is
not an OP counterexample and does not refute scalar one-shell compression.

## 1. Audit of the nonsingular theorem

For Q, write the restored principal system in blocks `(U_T,W)` as

```text
[x_T^T,y_T^T] [A_T C_T] = [alpha_(U_T)^T,alpha_W^T].
                  [F_T E  ]
```

The exterior equation gives

```text
y_T^T=(alpha_W^T-x_T^T C_T)E^(-1)=r_T^T E^(-1).
```

By definition, a packet vertex has no AR arrow to `W`, which lies outside
the closed one-arrow shell.  Its remaining off-diagonal Euler entry could
only be a positive tau entry.  Under the baseline hypothesis
`Phi[U_0,W]<=0`, every packet row against `W` is therefore zero.  Restoring
packet vertices merely removes zero rows from `C_0`.

If `x_T>0`, `C_T<=0`, and `alpha_W>=0`, then `r_T>=0`.  Moreover its positive
support is independent of `T`: it is the set of columns hit either by the old
projective wall or by a negative entry of the unchanged nonpacket rows of
`C_0`.  At the baseline, quotient closure gives

```text
r_0^T E^(-1)=y_0^T>0.
```

Since `E^(-1)>=0`, every exterior column is reached by a positive entry from
the fixed support of `r_0`; the same support is present in `r_T`, so
`y_T>0`.  This proves the Q theorem.  Transposing the argument and using
`Phi[W,U_0]<=0` proves S.

The baseline closure and the zero packet/exterior rows are both essential.
Entrywise nonnegative inversion alone would yield only weak nonnegativity,
not the strict conclusion.

## 2. Audit of the actual-algebra obstruction

For the selfinjective Nakayama algebra of Loewy length three, the note gives
the complete six-vertex AR data and

```text
Phi=
[ 1  0  0  0 -1  0]
[ 0  1  0  0  0 -1]
[ 0  0  1  1  0 -1]
[ 0  0  1  1 -1  0]
[ 0 -1 -1  0  1  1]
[-1  0  0 -1  1  1].
```

The nonprojective residual `K={2,3,4,5}` is `mod(A/J^2)`, hence is closed
under both submodules and quotients of arbitrary direct sums.  Its packet is
`S={0,1}`.  From the empty base restore vertex `1`; in deleted order
`D=(0,2,3,4,5)`, direct multiplication with the displayed inverse gives

```text
g_Q=g_S^T=(3/2,1,-1/2,1/2,1/2).
```

The deleted part of `N[S]` is `{0,4,5}`, with values
`(3/2,1/2,1/2)>0`, while the exterior `{2,3}` has `(1,-1/2)`.  Its block is
`[[1,1],[1,1]]`, singular with kernel mode `(1,-1)`.  The full principal
block is nonsingular.  Thus the witness has exactly the claimed scope and
does not violate the nonsingular theorem.

I reran

```bash
bash tools/uv-run python \
  experiments/op-invariance/iyama_exterior_maximum_probe.py
```

and reproduced

```text
13 actual meshes,
17,510 packet/base/side states,
1,782,780 restorations,
164,042 theorem applications,
0 theorem failures,
8 raw maximum failures, all displayed Nakayama/singular-exterior cases.
```

The computation is a regression certificate; the theorem proof is the block
argument above.

## 3. Audit of the singular bordered transfer

Let the full block `M=[[A,C],[F,E]]` be nonsingular but `E` singular.  Once
the shell row `x` is fixed, any two solutions of

```text
y^T E=b^T-x^T C
```

differ by `k in ker_left(E)`.  The boundary equation fixes the mode through

```text
k^T F=a^T-x^T A-y_*^T F.
```

The map `k -> k^T F` on `ker_left(E)` is injective: a vector with
`k^T E=k^T F=0` would give the nonzero left null vector `(0,k^T)` of `M`.
Existence imposes the standard compatibility equations against `ker(E)`.
Hence the kernel amplitude is unique but can have either sign.  Positivity is
a finite polyhedral chamber condition, exactly as claimed.

## Proposed ledger changes

None without owner instruction.  The conditional Q/S maximum theorem and
bordered transfer are `proved/agent`; unrestricted shell-to-exterior
positivity is refuted by the certified Nakayama witness.  General one-shell
compression and OP remain open.
