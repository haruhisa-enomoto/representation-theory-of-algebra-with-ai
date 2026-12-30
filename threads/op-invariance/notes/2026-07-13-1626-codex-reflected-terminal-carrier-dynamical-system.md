Date: 2026-07-13 16:26 JST
Agent: codex
Type: proof

# The reflected terminal-carrier dynamical system proves graded OP for the incoming through-arm double forks

## 0. Result

Let `A_r` be the incoming through-arm family from
`2026-07-13-1614-codex-incoming-through-arm-triangular-transfer.md`:

```text
x_r -> ... -> x_1 -> 2 -> v -> w -> 5,
                         v -> 3,       4 -> w,

(2 -> v -> 3)=0,              (4 -> w -> 5)=0.            (0.1)
```

The direct note proves

```text
R_Q(A_r;q)
 =[r+5]!_q ( [5]_q[r+6]_q + q^4[r+1]_q ).                (0.2)
```

This note proves the same formula for the literal opposite, without a
self-opposite identification and without propagating a minimal matrix
transpose:

```text
R_Q(A_r^op;q)
 =[r+5]!_q ( [5]_q[r+6]_q + q^4[r+1]_q ).                (0.3)
```

Consequently the equioriented incoming through-arm double forks satisfy
graded OP over an algebraically closed field:

```text
R_Q(A_r;q)=R_Q(A_r^op;q)=R_S(A_r;q)                       (0.4)
```

for every `r>=0`.

The mechanism is an Iyama-style carrier filtration.  Literal sink-deletion
fibers on the reflected side are highly nonuniform: there are `9` different
fiber polynomials already at the first extension.  They nevertheless close
under two marked moments.  The resulting substitution dynamics is

```text
phi(u)=1+qu,                                               (0.5)

mathsf A_s(u)=phi(u)(mathsf A_(s-1)(phi(u))
                         +mathsf B_(s-1)(phi(u))),
mathsf B_s(u)=q^2u mathsf B_(s-1)(phi(u)).                 (0.6)
```

Since `phi^i(1)=[i+1]_q`, `(0.6)` is explicitly soluble.  This is the
reflected replacement for the positive cap bijection.

## 1. The literal reflected family and its terminal carriers

Write `Gamma_s=A_s^op` without relabelling.  Its arrows are

```text
5 -> w -> v -> 2 -> x_1 -> ... -> x_s,
     w -> 4,      3 -> v,                                 (1.1)
```

with relations

```text
(5 -> w -> 4)=0,             (3 -> v -> 2)=0.             (1.2)
```

For `s=0`, the terminal vertex of the main line is `2`; for `s>0` it is
`x_s`.  Let `mathcal T_s` be the complete terminal chain of intervals on

```text
5-w-v-2-x_1-...-x_s                                      (1.3)
```

which end at that terminal vertex.  Thus

```text
#mathcal T_s=s+4.                                         (1.4)
```

Let

```text
F_s=4-w-v-2-x_1-...-x_s                                  (1.5)
```

be the terminal interval on the other long line.  For a quotient-closed
subcategory `C` put

```text
t_s(C)=#(C intersection mathcal T_s),
epsilon_s(C)=1 if F_s is selected, and 0 otherwise.        (1.6)
```

Split the marked profile into

```text
mathsf A_s(u)=sum_(C:epsilon_s(C)=0) q^|C| u^t_s(C),
mathsf B_s(u)=sum_(C:epsilon_s(C)=1) q^|C| u^t_s(C).        (1.7)
```

The ordinary reflected profile is

```text
R_Q(Gamma_s;q)=mathsf A_s(1)+mathsf B_s(1).               (1.8)
```

## 2. Exact sink-lift lemma, including arbitrary direct sums

For `s>=1`, delete the new sink `x_s`.  The old algebra is `Gamma_(s-1)`.
The new indecomposables are exactly

```text
S_(x_s),
widehat T=T extended across x_(s-1)->x_s
                  for T in mathcal T_(s-1),
F_s=F_(s-1) extended across x_(s-1)->x_s.                 (2.1)
```

There are `(s+4)+1=s+5` of them, as required by the difference in the
numbers of indecomposables.

Fix `C in L_Q(Gamma_(s-1))`, put `t=t_(s-1)(C)`, and ask which subsets of
the new block can be adjoined.

> **Terminal-carrier lift lemma.**
>
> 1. `S_(x_s)` is freely optional.
> 2. `widehat T` is optional exactly when `T in C`, independently for the
>    different `T`.
> 3. `F_s` is unavailable if `F_(s-1) notin C`.  If
>    `F_(s-1) in C`, it is optional subject to the single implication
>
>    ```text
>    F_s selected  implies  widehat T_w selected,          (2.2)
>    ```
>
>    where `T_w=w-v-2-...-x_(s-1)`.

### Trace proof

Every proper old quotient of `widehat T` is a quotient of `T`, and `T`
itself is its quotient obtained by killing the terminal simple.  Thus
quotient closure makes `T in C` necessary and sufficient for adjoining
`widehat T`.  The same terminal quotient makes `F_(s-1) in C` necessary
for adjoining `F_s`.  Killing the `4` branch gives the additional quotient

```text
F_s ->> widehat T_w,                                      (2.3)
```

which is `(2.2)`.  Conversely, `F_(s-1) in C` already supplies all old
quotients of `F_s`, and `(2.3)` supplies its only quotient remaining in the
new layer.

It remains to exclude hidden joint epimorphisms.  Every map from an old
source to a new target is zero: commutativity at the new arrow, where the
old source has zero terminal space and the new target has an identity map,
first kills the component at `x_(s-1)` and then propagates zero along the
connected target.  Among two distinct members of the new terminal chain,
an image which meets the target top would have to begin at the same vertex;
hence it is the target itself.  A sum of proper images cannot generate a
terminal-chain target.  Finally, a source not containing the `4` branch
cannot hit that branch in `F_s`; the only new source which does contain it
is `F_s` itself.  Therefore no direct sum of other selected sources can
generate an unselected new target.

This is a targetwise trace calculation.  It proves completeness of the
three rules for `Fac(add -)`, not merely for factors of one indecomposable.
It is also field-independent.

The relative fiber polynomial over `C` is now transparent:

```text
epsilon=0:       [2]_q^(t+1),
epsilon=1:       [2]_q^t [3]_q.                           (2.4)
```

In the second line the `t` ordinary Boolean choices are the non-special
eligible carriers, while the pair `(widehat T_w,F_s)` has the three states

```text
empty,   {widehat T_w},   {widehat T_w,F_s}.              (2.5)
```

For `s=1`, varying `t=0,...,4` in `(2.4)` gives the observed nine fiber
types `[2]^a` and `[2]^a[3]`.  For `s=2` it gives eleven types.  The
nonuniformity is therefore structural, not noise.

## 3. The two-moment substitution dynamics

Give each selected new module its ordinary rank weight `q`, and give each
selected member of the new terminal chain the additional marker `u`.  Set

```text
phi(u)=1+qu.                                               (3.1)
```

If the old category omits `F_(s-1)`, its `t+1` eligible terminal carriers
are independent and contribute `phi(u)^(t+1)`; the new category still omits
`F_s`.  If the old category contains `F_(s-1)` but the lift omits `F_s`,
the same factor occurs.  If the lift contains `F_s`, then `widehat T_w` and
`F_s` contribute the fixed weight `q^2u`, while the other `t` choices give
`phi(u)^t`.  Summing gives exactly

```text
mathsf A_s(u)
 =phi(u)(mathsf A_(s-1)(phi(u))+mathsf B_(s-1)(phi(u))),

mathsf B_s(u)
 =q^2u mathsf B_(s-1)(phi(u)).                            (3.2)
```

This is a triangular rejective/AR carrier: deletion remembers only the
terminal trace count and whether the exceptional fork carrier survives.
All `2s+7` literal fiber types are compressed without identifying them
pointwise.

## 4. Exact solution of the dynamics

Put

```text
u_i=phi^i(1)=[i+1]_q.                                     (4.1)
```

The recurrence `(3.2)` is the product of upper-triangular matrices

```text
( mathsf A_s(u) )   ( phi(u)  phi(u) )
( mathsf B_s(u) ) = (    0      q^2u  )
                       ( mathsf A_(s-1)(phi(u)) )
                       ( mathsf B_(s-1)(phi(u)) ).         (4.2)
```

At `u=1`, the coefficient of `mathsf A_0([s+1])` is

```text
product_(i=1)^s [i+1]=[s+1]!.                            (4.3)
```

The coefficient of `mathsf B_0([s+1])`, after the two final coordinates
are added as in `(1.8)`, is

```text
[s]! ( q^(2s)+sum_(h=0)^(s-1)q^(2h)[s+1-h] )
 =[s]! {s+2 choose 2}_q
 =[s+2]!/[2].                                             (4.4)
```

The middle identity is the elementary Gaussian-binomial recurrence.  Thus
for every `s>=0`, including the empty product at `s=0`,

```text
R_Q(Gamma_s;q)
 =[s+1]! mathsf A_0([s+1])
   +[s+2]!/[2] mathsf B_0([s+1]).                         (4.5)
```

This is the promised telescoping of all reflected deletion fibers.

## 5. The finite marked seed

For `Gamma_0`, the four terminal-chain modules are

```text
S_2,  v-2,  w-v-2,  5-w-v-2,                             (5.1)
```

and the exceptional carrier is

```text
F_0=4-w-v-2.                                              (5.2)
```

The exact minimal four-line ORT contraction, retaining `u` on `(5.1)` and
splitting on `(5.2)`, gives

```text
mathsf A_0(u)
 =[2][3](1+qu)(1+q+q^2u)(1+q^2+q^3u)
       ([5]^2+q^4[6]u),                                  (5.3)

mathsf B_0(u)
 =q^6u[2](1+qu)(1+q+q^2u)
       ([5]^2+q^4[6]u).                                  (5.4)
```

This is a finite seed identity, not an interpolation in `s`.  A checkable
derivation is: enumerate the `S_5` ORT states on each of the four maximal
`A_4` strings of `Gamma_0`, identify their common `A_3/A_2` restrictions,
take the union grading once, attach `u` to the four modules `(5.1)`, and
separate by `(5.2)`.  The compatible unions number `3720`; at `q=u=1`,
`(5.3),(5.4)` give respectively `3348` and `372`.  The same compatible-union
construction is the direct-sum-safe four-line model proved in the square
notes, so these are the actual `Fac(add -)` families.

For an algebraic check, the last factor before factorization is simply

```text
[5]^2+q^4[6]u;                                            (5.5)
```

thus `(5.3)--(5.4)` are identities in `Z[q,u]` and can be expanded without
division.

## 6. Simplification and comparison with the direct side

Put `n=s+1` and `u=[n]`.  The elementary identities

```text
1+qu=[n+1],
1+q+q^2u=[n+2],                                           (6.1)

[5]^2+q^4[6]u=[5][n+5]+q^4[n]                            (6.2)
```

turn `(4.5)` into

```text
R_Q(Gamma_s;q)
 =[n+2]! ( [2][3](1+q^2+q^3[n])
                  +q^6[n][n+1] )
       ( [5][n+5]+q^4[n] ).                              (6.3)
```

The remaining bracket is

```text
[2][3](1+q^2+q^3[n])+q^6[n][n+1]
 =[n+3][n+4].                                             (6.4)
```

One quick verification uses

```text
[4]=[2](1+q^2),
[2][3]+q^3=q[3]+[4],
[n+1]=[n]+q^n,
q^n=1-(1-q)[n].                                           (6.5)
```

After expanding both sides of `(6.4)` in the two powers `[n]` and
`[n]^2`, `(6.5)` makes their coefficients identical.

Substituting `(6.4)` into `(6.3)` yields

```text
R_Q(Gamma_s;q)
 =[n+4]! ( [5][n+5]+q^4[n] )
 =[s+5]! ( [5][s+6]+q^4[s+1] ),                          (6.6)
```

which is `(0.3)`.  It also satisfies the source-strand defect recurrence

```text
R_Q(Gamma_s;q)
 =[s+6]R_Q(Gamma_(s-1);q)
   +q^(s+4)[5][s+4]!                                     (6.7)
```

for `s>=1`, exactly matching the direct recurrence.

## 7. Scope and adversarial checks

* **Direct sums:** Section 2 is targetwise and explicitly excludes a new
  target generated by a sum of proper old/new images.
* **No pointwise transpose:** the proof works inside the literal quiver
  `(1.1)--(1.2)`.  The minimal square is used only for the marked seed.
* **Nonuniform fibers:** `(2.4)` explains rather than suppresses the nine
  first-step fibers and all later `2s+7` types.
* **Grading:** every optional terminal carrier contributes `qu`; `F_s`
  contributes `q` but no `u`, giving the fixed `q^2u` in `(3.2)`.
* **Field:** the lift lemma is valid over every field.  The stated theorem
  uses the algebraically closed field scope of the ORT seed and of the
  direct formula in the 16:14 note.
* **Family:** only the equioriented incoming tail in `(0.1)` is claimed.
  No arbitrary-orientation or simultaneous multi-arm theorem follows.

## Proposed ledger changes

None without owner instruction.  If the campaign is consolidated, combine
this note with
`2026-07-13-1614-codex-incoming-through-arm-triangular-transfer.md` and
record the equioriented incoming through-arm double forks as an unbounded
graded-OP family with profile `(0.2)`, status `proved/agent`.  Cite the
two-moment reflected carrier `(3.2)` as the load-bearing opposite-side
argument; do not cite a self-opposite or pointwise-transpose shortcut.
