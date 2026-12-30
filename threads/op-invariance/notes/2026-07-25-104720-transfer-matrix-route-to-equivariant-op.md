Date: 2026-07-25 10:47:20 JST
Agent: claude
Type: proof program
Strand: covering
Stratum: S3 (equivariance)

# Equivariant OP as a trace identity: `tr(M^r) = tr((M^T)^r)`

Status: **program**, not yet a proof in general; its first discriminator has
been run and passes, and the argument is complete for `Gamma_R = Z A_l`.  The load-bearing identity is
trivial linear algebra; everything that can go wrong is in the setup, and the
three gaps are listed explicitly at the end.  Recorded because it is the first
route to (EQ) that survives both of claim 132's negative results.

## The idea in one line

Both closure conditions on the universal cover are local, so `L_Q(R)` and
`L_S(R)` are shifts of finite type; the duality makes one the **reversal** of
the other; and a shift of finite type and its reversal have the same graded
count of periodic points, because `tr(M^r) = tr((M^T)^r)`.

## Setting

`A` connected standard representation-finite, `R` its universal Galois cover,
`G = pi_1(Gamma_A) = <phi>` acting freely.  Claim 131 says graded OP for `A` is
equivalent to

```text
sum_{C~ in L_Q(R)^G} q^{|C~/G|}  =  sum_{C~ in L_S(R)^G} q^{|C~/G|}.          (EQ)
```

`Gamma_R` is the universal cover of the Riedtmann quiver `Gamma_A`, a
`phi`-stable full subquiver of `Z Delta` with `Delta` a Dynkin tree.  Write
`S_n` for the `n`-th slice, `Sigma` for the alphabet of subsets of a slice.  A
subset `C~ of ind R` is then a bi-infinite word in `Sigma^Z`.

## Step 1: both families are shifts of finite type

Claim 128(i) survives verbatim on a locally bounded, locally
representation-directed `R`: `C~` is quotient-closed iff no `X` outside `C~` is a
quotient of `add{Y in C~ : Y < X}`, because a surjection onto `X` only uses
summands `Y` with `Hom(Y,X) != 0`, of which there are finitely many.  Local
boundedness bounds the slice distance: there is `h` with
`Hom(X,Y) != 0  =>  0 <= (slice of Y) - (slice of X) <= h`.  So membership in
`L_Q(R)` is decided by the allowed windows of `h+1` consecutive letters, i.e.

```text
L_Q(R) = X_Q,   a shift of finite type of order h+1 on Sigma,
L_S(R) = X_S,   likewise.
```

Recode both to 1-step shifts on the alphabet of allowed `h`-blocks, with
transfer matrices `M_Q`, `M_S`.

## Step 2: `X_S` is the reversal of `X_Q`

The `k`-duality `D : mod R -> mod R^op` carries submodule-closed subcategories to
quotient-closed ones bijectively and size-preservingly.  And `R^op` is isomorphic
to `R`: `(Z Delta)^op = Z Delta` via `(n,x) |-> (-n, iota x)` for a bijection
`iota` of `Delta_0` (the identity when `Delta` has no relevant symmetry), because
`Z Delta` depends only on the underlying tree and this map reverses arrows while
exchanging `tau` and `tau^{-1}`.

Composing, `L_S(R) -> L_Q(R)` is induced by a time-reversing bijection of
`ind R`.  On words, that is exactly reversal composed with the letter relabelling
`iota`.  Hence, after the recoding,

```text
M_S = P_iota M_Q^T P_iota^{-1}
```

for the permutation matrix `P_iota`.

## Step 3: weight by kept-size and take a trace

Weight the transfer matrix at its target state,

```text
M_Q(q)_{s,t} = [ s -> t allowed ] * q^{|t|},
```

where `|t|` is the number of kept indecomposables in the newest slice of `t`.
Then for a cycle of length `r` the total weight is `q^{(kept in one period)}`.
For `phi` the shift by `r` (composed with a diagram automorphism `rho`),
`G`-stable elements of `L_Q(R)` are exactly the `phi`-fixed points, and

```text
sum_{C~ in L_Q(R)^G} q^{|C~/G|}  =  tr( P_rho M_Q(q)^r ),
```

with `P_rho` the permutation matrix of `rho` on states (`P_rho = I` when `phi` is
a pure shift).  The same for `L_S` with `M_S(q)`.

**The identity.**  With `phi` a pure shift, `P_rho = I` and step 2 gives

```text
tr( M_S(q)^r ) = tr( (P_iota M_Q(q)^T P_iota^{-1})^r )
               = tr( (M_Q(q)^T)^r )
               = tr( ( M_Q(q)^r )^T )
               = tr( M_Q(q)^r ),
```

which is (EQ).  No hypothesis beyond steps 1 and 2 is used: `tr(A) = tr(A^T)`
and `(A^T)^r = (A^r)^T` are unconditional.

**Why this survives claim 132's obstructions.**  It never constructs a bijection
`L_Q(R) -> L_S(R)`, so the failure of `beta` to restrict is irrelevant; and it
never uses the Bruhat/Coxeter packaging, so the finiteness of `W(Delta)` against
infinite deleted sets is irrelevant.  It is also not a disguised
"`A ~= A^op`" argument: the reversal is applied to `R`, and the two traces are
equal without `M_Q(q)` and `M_S(q)` being conjugate.

## The three gaps

0. **Step 2 is blocking, not delicate** (sharpened after writing this note).
   The reversal needs `R^op` isomorphic to `R`.  That holds exactly when
   `Gamma_R = Z Delta`, i.e. when `A` is self-injective.  But standard
   representation-finite self-injective algebras are classified by their
   Riedtmann type `(Delta, f, t)` and `A^op` has the same type, so in precisely
   the case where step 2 works, `A` is already isomorphic to `A^op` and OP is
   trivial there.  Outside it `R^op` is not isomorphic to `R`, and what the
   duality actually gives is that `X_S(R)` is the reversal of `X_Q(R^op)`, not
   of `X_Q(R)`.  The trace identity then reads
   `tr(M_Q^R(q)) = tr(M_Q^{R^op}(q))`, which is OP restated.  **The route as
   written does not reach the open class.**  Step 1 survives unconditionally and
   is worth keeping: the closure conditions upstairs really are local, so
   `L_Q(R)` and `L_S(R)` are shifts of finite type.

1. **The slice/SFT setup for a general Riedtmann-quiver universal cover.**
   `Gamma_R` is a `phi`-stable full subquiver of `Z Delta`, not all of it, once
   `A` has projectives that survive upstairs.  The slice alphabet then varies
   with `n`, so `X_Q` is a *periodic*, not a stationary, shift of finite type.
   The trace identity should go through with a period-`r` block transfer matrix,
   but this must be written out rather than assumed.  The self-injective case,
   where `Gamma_R = Z Delta` exactly, is the clean case to do first.
2. **The reversal identification, precisely.**  Step 2 needs the composite
   `L_S(R) -> L_Q(R)` to be induced by a *slice-reversing* bijection of `ind R`
   that maps slices to slices; that is clear for `Z Delta` but needs care about
   which `iota` appears and about how it interacts with the recoding to a 1-step
   shift.
3. **The twisted trace.**  For `phi = tau^{-r} rho` with `rho` a nontrivial
   diagram automorphism, the counts are `tr(P_rho M_Q(q)^r)` and
   `tr(P_{rho'} M_S(q)^r)`, and equality needs `rho'` to be the reversal-conjugate
   of `rho`.  The admissible groups with `rho != 1` are exactly the ones Riedtmann
   and Asashiba's classification singles out, so this is where the classification
   enters.

## First discriminator: run, and it passes

`experiments/op-invariance/transfer_matrix_nakayama_calibration.py`, output
`data/op-invariance/transfer_matrix_nakayama_calibration.json`.

For `A = Lambda(n,l)` self-injective Nakayama, `R = A_infinity^infinity / rad^l`
and `Gamma_R = Z A_l`.  The indecomposables of `R` are the interval modules
`M[i,d]`, `tau` shifts `i`, so the `tau`-orbits are indexed by the length `d` and
the slice coordinate is the left endpoint `i`.  Submodules of `M[i,d]` are its
suffixes and quotients its prefixes, and a direct sum surjects onto `M[i,d]` only
if one summand already does (the images are suffixes of `M[i,d]`, and a sum of
suffixes is the longest one), so:

- quotient closure is a **within-slice** condition: `C~` is quotient-closed iff
  each slice `{M[i,d] : d}` is down-closed in `d`.  So `h = 0` and `X_Q` is the
  **full shift** on the alphabet of heights `{0, 1, ..., l}`;
- weighting at the target, `M_Q(q)[s][t] = q^t`, a rank-one matrix `1 v^T` with
  `v = (1, q, ..., q^l)`;
- `tr(M_Q(q)^n) = (v^T 1)^n = (1 + q + ... + q^l)^n`;
- reindexing intervals by right endpoint instead of left turns quotient closure
  into submodule closure, which is exactly the reversal, and
  `M_S(q) = M_Q(q)^T = v 1^T` has the same trace.

So the program predicts `R_Q(Lambda(n,l); q) = R_S(Lambda(n,l); q) =
(1 + q + ... + q^l)^n`.  Checked against QPA's direct computation of both
lattices for all 11 pairs with `n <= 4`, `l <= 4`, `n l <= 12`:

| `A` | `ind` | `R_Q = R_S` |
| --- | --- | --- |
| `Lambda(1,l)` | `l` | `1 + q + ... + q^l` |
| `Lambda(2,2)` | 4 | `1,2,3,2,1` |
| `Lambda(2,3)` | 6 | `1,2,3,4,3,2,1` |
| `Lambda(2,4)` | 8 | `1,2,3,4,5,4,3,2,1` |
| `Lambda(3,2)` | 6 | `1,3,6,7,6,3,1` |
| `Lambda(3,3)` | 9 | `1,3,6,10,12,12,10,6,3,1` |
| `Lambda(3,4)` | 12 | `1,3,6,10,15,18,19,18,15,10,6,3,1` |
| `Lambda(4,2)` | 8 | `1,4,10,16,19,16,10,4,1` |
| `Lambda(4,3)` | 12 | `1,4,10,20,31,40,44,40,31,20,10,4,1` |

`trace_matches_qpa` and `closed_form_matches_qpa` are true in every case.  The
whole chain — claim 131's reduction, the locality of the closure criterion, the
slice alphabet, the target-weighted transfer matrix, the reversal, and the trace
identity — therefore runs end to end and gives the right answer on a class of
algebras that is **not** representation-directed.

This case is now a proof for self-injective Nakayama (a class already covered by
other means, so the value is the calibration, not the class).  What it does not
yet test is a nontrivial transition constraint: on `Z A_l` the shift is full, so
`h = 0` and the transfer matrix is rank one.  `Z D_n` and `Z E_n` are where the
machinery has to earn its keep.

This supersedes the earlier "bi-infinite sorting" formulation of opportunity O19.
