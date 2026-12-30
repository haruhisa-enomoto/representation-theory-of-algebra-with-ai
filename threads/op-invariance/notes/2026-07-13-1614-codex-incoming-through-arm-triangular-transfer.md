Date: 2026-07-13 16:14 JST
Agent: codex
Type: proof

# Incoming through-arm double forks: a triangular restriction transfer and the all-length direct quotient formula

## 0. Outcome

For the pure double fork, extending the incoming **through arm** gives an
unbounded family whose quotient profile can be proved by a triangular
restriction transfer.  This avoids the unproved inference that the
compressed `18`-state square identity automatically survives strand
insertion.

For `r>=0`, let `A_r` have the arrows

```text
x_r -> ... -> x_1 -> 2 --b--> v --e--> w --g--> 5,
                               |          ^
                             c |          | f
                               v          |
                               3          4
```

and relations

```text
bc=0,                   fg=0.                              (0.1)
```

Thus every new tail arrow points toward `2`; this note does **not** claim
arbitrary tail orientations.  Over an algebraically closed field,

```text
q R_Q(A_r;q)=[6]_q[r+6]!_q-[5]_q[r+5]!_q,                 (0.2)
```

or, positively,

```text
R_Q(A_r;q)
 =[r+5]!_q ( [5]_q[r+6]_q + q^4[r+1]_q ).                 (0.3)
```

The proof also establishes the all-length aggregate square relation

```text
q^2 z_r+[2]x_r=[3]y_r                                    (0.4)
```

for the three right-boundary sectors.  Its mechanism is a four-sector split
`X,Y,Z_0,Z_1`, not interpolation from `r<=2`.

The literal opposite of `A_r` is the equioriented outgoing `g`-arm
extension after the usual base reflection.  The present note computes
`R_Q(A_r)` only.  An OP theorem still requires the reflected quotient (or
submodule) transfer; no self-opposite shortcut is used here.

## 1. Boundary sectors and normalization

Fix the empty state on the exposed `g` arrow:

```text
S_w,S_5,M_g absent.                                       (1.1)
```

On the `f` arrow use the three quotient states

```text
X: S_4 absent (hence M_f absent),
Y: S_4,M_f selected,
Z: S_4 selected and M_f absent.                            (1.2)
```

Let `mathcal X_r,mathcal Y_r,mathcal Z_r` be the corresponding relative
families in `L_Q(A_r)`.  Remove the displayed fixed boundary objects from
the grading:

```text
x_r=sum_(C in mathcal X_r) q^|C|,
y_r=sum_(C in mathcal Y_r) q^(|C|-2),
z_r=sum_(C in mathcal Z_r) q^(|C|-1).                      (1.3)
```

Every indecomposable through the `4` branch but not contained in the local
`f` arrow has the form

```text
P-w-4,                                                     (1.4)
```

where `P` is a nonempty left string ending at `v`.  Split

```text
Z_0: no module (1.4) is selected,
Z_1: at least one module (1.4) is selected,                (1.5)
```

and write `z_r=z_(0,r)+z_(1,r)`.

Adding or removing the fixed simple `S_4` identifies `X` with `Z_0`.
Indeed, when `(1.4)` and `M_f` are absent, `S_4` has zero trace in every
other selectable target and no selectable source generates a module on the
`4` branch.  This is rank preserving after the normalization in `(1.3)`.
Hence

```text
z_(0,r)=x_r.                                                (1.6)
```

The other five compatible states on the pair of exposed `g,f` arrows give
the same normalized fiber within each type `X,Y,Z`.  This is true in the
minimal square by its complete finite boundary table.  The restriction
transfer below depends only on the `f` type and on `(1.5)`, not on the
selected local `g` state, so the equality of the six fibers propagates
inductively.  Their total boundary weights are

```text
C_X=[3]!,              C_Y=q^2[3]!,
C_Z=q[3]!.                                                 (1.7)
```

## 2. The new indecomposable block

For `r>=1`, regard `A_(r-1)` as the quotient obtained by deleting the new
source `x_r`.  The indecomposables of `A_r` not in `A_(r-1)` are exactly

```text
N_0,N_1,...,N_(r+3), F_r.                                  (2.1)
```

Here `N_i` is the interval beginning at `x_r` and ending successively at

```text
x_r,x_(r-1),...,x_1,2,v,w,5,                               (2.2)
```

so the `N` block has `r+4` members, and

```text
F_r=x_r-...-x_1-2-v-w-4.                                  (2.3)
```

There are no other new strings: a string through `x_r` follows the unique
tail to `w` and then chooses `5` or `4`; there is no band on a tree.

The quotient/trace rules involving `(2.1)` are:

```text
(a) N_j forces N_0,...,N_(j-1);
(b) F_r forces S_4 and all N_i through the endpoint v;
(c) N_w together with M_f generates F_r;
(d) N_w together with any selected old P-w-4 generates F_r. (2.4)
```

Rule `(a)` is the prefix quotient chain on the equioriented path in `(2.2)`.
For `(b)`, `F_r` has quotients `S_4` and every prefix ending no later than
`v`; the equation on `4->w` kills a map from `F_r` onto `N_w`, so no later
`N` is forced.  In `(c),(d)`, the image of `N_w` covers the new tail through
`w`, while `M_f` or an old `P-w-4` covers the `w-4` carrier.  Their sum is
all of `F_r`.  These are genuine joint epimorphisms.

These rules are complete.  Here is a targetwise trace check.

* A map from a new `N_i` to an old target is killed successively by the
  equations on `x_r->x_(r-1)->...`; a map from `F_r` to an old target is
  also killed, except for the quotient onto `S_4`.
* For a target `N_j`, an image can meet `x_r` only from an `N_i` with
  `i>=j`, or from `F_r` when `N_j` ends no later than `v`.  Thus the traces
  generate exactly the prefix conditions `(a),(b)`.
* For target `F_r`, a source meeting `x_r` and reaching `w` supplies the
  long new arm, while a source through `4` supplies the missing carrier.
  The only way to obtain both without selecting `F_r` is `(c)` or `(d)`.

Since generation is tested by the sum of all images, this exhausts
`Fac(add -)`, including quotients of arbitrary direct sums.

## 3. The triangular transfer

Fix an old relative quotient-closed system and choose its new block.

### 3.1 The `X` sector

Here `S_4` is absent, so `F_r` is forbidden by `(2.4b)`.  The selected
`N_i` form an arbitrary prefix of the `r+4` element chain.  The possible
new ranks are `0,1,...,r+4`, giving

```text
x_r=[r+5]x_(r-1).                                          (3.1)
```

### 3.2 The `Y` and `Z_1` sectors

In `Y`, the old module `M_f` is selected; in `Z_1`, an old module `P-w-4`
is selected.  Thus `(2.4c)` or `(2.4d)` says that selecting `N_w` forces
`F_r`.  Conversely `F_r` forces precisely the prefix through `N_v`.
The allowed new sets therefore have one set in every rank

```text
0,1,...,r+2, r+3, r+4, r+5:                               (3.2)
```

first the prefixes ending no later than `v`, then `F_r`, `N_w`, and `N_5`.
Consequently

```text
y_r=[r+6]y_(r-1),
z_(1,r) receives [r+6]z_(1,r-1).                           (3.3)
```

### 3.3 The `Z_0` sector

No old source through `4` is present.  If `F_r` is absent, the arbitrary
`N` prefix contributes `[r+5]` and the lift remains in `Z_0`.  If `F_r` is
selected, `(2.4b)` forces the `r+2` modules through `N_v`; together with
`F_r` this has rank `r+3`.  One may then select neither, one, or both of
`N_w,N_5`, contributing `[3]`.  Such a lift enters `Z_1`.  Hence

```text
z_(0,r)=[r+5]z_(0,r-1),
z_(1,r)=[r+6]z_(1,r-1)+q^(r+3)[3]z_(0,r-1).                (3.4)
```

Equations `(3.1)--(3.4)` are the promised triangular transfer.

## 4. All-length `X,Y,Z` cancellation

The complete minimal `K_{2,2}` boundary table gives

```text
q^2 z_(1,0)=[3](y_0-x_0).                                 (4.1)
```

This is a finite base identity, not an extrapolation.  Suppose inductively
that

```text
q^2 z_(1,r-1)=[3](y_(r-1)-x_(r-1)).                        (4.2)
```

Using `(3.4)`, `(1.6)`, and then
`[r+6]-q^(r+5)=[r+5]`, one obtains

```text
q^2 z_(1,r)
 =[r+6][3](y_(r-1)-x_(r-1))
    +q^(r+5)[3]x_(r-1)
 =[3]( [r+6]y_(r-1)-[r+5]x_(r-1) )
 =[3](y_r-x_r).                                            (4.3)
```

Thus `(4.1)` holds for every `r`.  Since `z_r=x_r+z_(1,r)`,

```text
q^2 z_r+[2]x_r
 =q^2 z_(1,r)+(q^2+[2])x_r
 =[3]y_r,                                                  (4.4)
```

which proves `(0.4)` in every length.

The same transfer gives

```text
x_r=[5][r+5]!/[3]!,
y_r=[6][r+6]!/[4]!.                                       (4.5)
```

One can obtain the base factors either from the complete minimal boundary
table or from the deletion/positive carrier calculations in
`2026-07-13-1554-codex-dead-tail-carrier-shift.md`.

## 5. The direct quotient profile

Using the boundary weights `(1.7)`, the global profile is

```text
R_Q(A_r)
 =[3]!(x_r+q^2 y_r+q z_r).                                (5.1)
```

Multiply by `q` and use `(4.4)`:

```text
q R_Q(A_r)
 =[3]!([4]y_r-x_r)
 =[4]!y_r-[3]!x_r
 =[6][r+6]!-[5][r+5]!,                                   (5.2)
```

proving `(0.2)`.  The elementary q-integer rearrangement of `(5.2)` is
`(0.3)`.

The number of indecomposables is

```text
19+r(r+11)/2,                                             (5.3)
```

and at `q=1` the number of quotient-closed subcategories is

```text
(r+5)!(6r+31).                                            (5.4)
```

The exact ORT certificate checks every tail orientation for `r<=2`, the
equioriented word for `r=3`, the literal opposite profiles in the same
finite scope, and an independent GF(2) Q/S/Qop control at `r=1`:

```text
experiments/op-invariance/double_fork_through_arm_skein_certificate.py
data/op-invariance/double_fork_through_arm_skein_certificate.json
results/op-invariance/double_fork_through_arm_skein_certificate.md.
```

The proof in this note uses only the equioriented incoming `b` arm.

## Proposed ledger changes

- None without owner instruction.  If consolidated, record `(0.2),(0.3)`
  as a `proved/agent` direct quotient theorem for the equioriented incoming
  through-arm family, together with the all-length triangular `X,Y,Z`
  transfer.  Do not yet record OP for this family until the reflected
  `g`-arm quotient/submodule transfer has been proved.
