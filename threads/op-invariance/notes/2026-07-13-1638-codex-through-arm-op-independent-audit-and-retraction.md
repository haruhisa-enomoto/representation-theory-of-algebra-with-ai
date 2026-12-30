Date: 2026-07-13 16:38 JST
Agent: codex
Type: proof

# Independent audit of through-arm OP, including retraction of the false outgoing-carrier objection

## 0. Verdict

I independently audited the two load-bearing notes

```text
2026-07-13-1614-codex-incoming-through-arm-triangular-transfer.md
2026-07-13-1626-codex-reflected-terminal-carrier-dynamical-system.md
```

together with the reflected trace corrections at `16:31` and `16:32`.
The result passes.  For the equioriented incoming through-arm double forks
`A_r`, over an algebraically closed field and for every `r>=0`,

```text
R_Q(A_r;q)=R_Q(A_r^op;q)
 =[r+5]!_q ( [5]_q[r+6]_q+q^4[r+1]_q ).                 (0.1)
```

Thus this is a genuine unbounded graded-OP family, not a bounded
extrapolation.

During the audit I briefly claimed that the direct transfer omitted a
joint epimorphism on the outgoing `g` branch.  That objection was wrong: it
reversed the morphism equation.  Sections 1--2 give the retraction and an
independent completeness check of the direct new-block rules.  Sections
3--5 audit the reflected marked-carrier proof.

## 1. Retraction: incoming and outgoing last arrows are asymmetric

Use the notation of the `16:14` note.  For a morphism `phi:X->Y` and an
arrow `a:t->h`, the equation is

```text
Y_a phi_t = phi_h X_a.                                    (1.1)
```

On the outgoing arrow `g:w->5`, take `X=N_w` and `Y=N_5`.
Then `X_g=0` and `Y_g=id`, so `(1.1)` gives

```text
phi_w=0.
```

The identity arrows on the preceding new arm propagate zero backwards.
Consequently

```text
Hom(N_w,N_5)=0,                                           (1.2)
```

and an old source through `w->5`, which has no space at the new source,
cannot supplement this zero image to generate `N_5`.  In particular there
is no joint epimorphism `N_w direct-sum M_g ->> N_5`.

The valid `f`-carrier rule is different.  On the incoming arrow `4->w`, a
map `N_w->F_r` has zero source space at `4`, and `(1.1)` reads `0=0` at that
arrow.  Its `w` component is free, so its image covers the new long-arm
submodule of `F_r`.  A selected old source through `4->w` covers the
remaining `4-w` branch.  The two images generate `F_r`.

This arrow-equation distinction also matches the exact first-extension
diagnostic.  At `r=0`, the six old carrier states

```text
(s,f,g)=000,001,100,101,110,111
```

have cardinalities

```text
192,408,192,408,816,1704.                                 (1.3)
```

The correct lift multiplicities are

```text
6,6,9,9,7,7,                                              (1.4)
```

whose scalar product with `(1.3)` is `26640`, the exact ORT and independent
`GF(2)` count.  Imposing the false outgoing-carrier implication changes
the multiplicities to

```text
6,5,9,7,7,6
```

and gives only `23712`.  Thus both the Hom equation and the complete finite
fiber count refute my former objection.

## 2. Completeness of the direct restriction transfer

When the new source is added, the new indecomposables are the prefix chain

```text
N_0,...,N_(r+3)
```

ending successively along the new arm at `x_r,...,2,v,w,5`, and the fork
string `F_r` ending on the `4` branch.  A targetwise check gives exactly:

1. `N_j` forces the earlier prefixes.
2. `F_r` has the old simple quotient `S_4` and the new prefix quotients
   ending no later than `v`.
3. A selected `N_w` or `N_5`, together with a selected old source through
   `4->w`, generates `F_r`.

There are no additional rules.  A new prefix ending before `w` has zero
map to `F_r`: at the first outgoing target arrow beyond its endpoint,
equation `(1.1)` kills the endpoint component and hence the whole map.
Conversely, `F_r` has no quotient `N_w`: on `4->w`, the target `N_w` has
zero space at `4` while the source arrow is the identity, so `(1.1)` kills
the `w` component.  Old sources cannot generate a new target without a
new-source component, and Section 1 excludes the only proposed extra
`g`-carrier combination.  This exhausts traces from arbitrary direct sums,
not merely quotients of one indecomposable.

It follows that the direct transfer really is independent of the local
`g` state.  The `X,Y,Z_0,Z_1` transitions in the `16:14` note therefore
remain

```text
x_r       =[r+5]x_(r-1),
y_r       =[r+6]y_(r-1),
z_(0,r)   =[r+5]z_(0,r-1),
z_(1,r)   =[r+6]z_(1,r-1)+q^(r+3)[3]z_(0,r-1).            (2.1)
```

I rechecked the induction

```text
q^2 z_(1,r)=[3](y_r-x_r),
q^2 z_r+[2]x_r=[3]y_r,                                   (2.2)
```

and the final contraction

```text
qR_Q(A_r)=[6][r+6]!-[5][r+5]!.                           (2.3)
```

The positive form of `(2.3)` is the right side of `(0.1)`.  Hence the
direct half of the theorem is certified without modifying the `16:14`
proof.

## 3. Reflected sink packet and the arbitrary-direct-sum guard

In the literal opposite `Gamma_s=A_s^op`, delete the terminal sink `x_s`.
The new block consists of

```text
S_(x_s),
the extensions widehat T of all T in the old terminal chain mathcal T_(s-1),
the extended fork carrier F_s.                             (3.1)
```

These are all new strings: the zero relation on the `3` branch prevents it
from reaching the terminal arm, while the main and `4` branches give
exactly the two displayed terminal families.

For an old quotient-closed category `C`, let `t` be the number of selected
members of `mathcal T_(s-1)`, and let `epsilon` record whether
`F_(s-1)` is selected.  The eligibility rules are exactly:

```text
S_(x_s) is free;
widehat T is eligible iff T is in C;
F_s is eligible iff F_(s-1) is in C, and F_s forces widehat T_w. (3.2)
```

I checked all target kinds, including the cases omitted from the first
wording of the trace proof.

* For a new terminal-chain target, every old-source map is zero at the new
  arrow and hence on the connected target.  A distinct terminal source
  beginning earlier maps to zero; one beginning later has image in the
  target radical, so their sum misses its top.  A map from `F_s` onto
  `widehat T_w` is precisely the forced quotient in `(3.2)`.  For a target
  starting before `w`, an `F_s` image starts at `w` and misses the target
  top; for a target starting after `w`, the cut arrow kills the component.
  Thus `F_s` cannot generate any other unselected terminal target.
* For target `F_s`, an old-source image can survive only in its `S_4`
  branch.  Every new terminal-source image misses the simple top at `w`.
  The total trace of all sources other than `F_s` is therefore contained
  in `rad F_s`, and Nakayama excludes a hidden joint epimorphism.
* For an old target, every map from `widehat T` factors through its selected
  truncation `T`, and every map from `F_s` factors through the selected
  truncation `F_(s-1)`.  All image summands already lie in `Fac(add C)`, so
  a sum of such images cannot generate a missing old target.

This incorporates the corrections
`2026-07-13-1631-codex-reflected-carrier-old-to-fork-trace-correction.md`
and
`2026-07-13-1632-codex-reflected-carrier-old-target-trace-addendum.md`.
It proves `(3.2)` for quotient closure under arbitrary finite direct sums.

The resulting fiber polynomial is

```text
epsilon=0: [2]^(t+1),
epsilon=1: [2]^t[3].                                      (3.3)
```

## 4. Marked dynamics and its exact solution

Let `A_s(u)` and `B_s(u)` be the rank profiles split by absence/presence of
`F_s`, with `u` marking selected terminal-chain modules.  Put
`phi(u)=1+qu`.  Rule `(3.2)` gives

```text
A_s(u)=phi(u)(A_(s-1)(phi(u))+B_(s-1)(phi(u))),
B_s(u)=q^2u B_(s-1)(phi(u)).                              (4.1)
```

The fixed factor `q^2u` selects both `F_s` and `widehat T_w`; the other
eligible terminal objects contribute `phi`.  Thus the grading in `(4.1)`
is exact.

Since `phi^i(1)=[i+1]`, multiplying the upper-triangular matrices gives

```text
R_Q(Gamma_s;q)
 =[s+1]! A_0([s+1])+([s+2]!/[2]) B_0([s+1]).              (4.2)
```

For the second coefficient, the direct path expansion is

```text
[s]! (q^(2s)+sum_(h=0)^(s-1) q^(2h)[s+1-h])
 =[s]! {s+2 choose 2}_q=[s+2]!/[2],                       (4.3)
```

so no interpolation in `s` enters the solution.

## 5. Independent seed and final simplification

I independently repeated the exact `Gamma_0` clean-string contraction.
The four full type-`A` line states were glued on their common interval
states before taking unions, so the computation retains joint epimorphisms.
There are `3720` compatible quotient-closed unions.  Marking the four
terminal intervals and splitting on `F_0` gives, after expansion in
`Z[q,u]`,

```text
A_0(u)
 =[2][3](1+qu)(1+q+q^2u)(1+q^2+q^3u)
       ([5]^2+q^4[6]u),

B_0(u)
 =q^6u[2](1+qu)(1+q+q^2u)
       ([5]^2+q^4[6]u).                                  (5.1)
```

Both expanded differences from the independently enumerated bivariate
profiles are zero.  At `q=u=1`, the two pieces have sizes `3348` and `372`,
providing the total `3720` check.  The underlying direct-sum-safe line
contraction is the one used in
`experiments/op-invariance/double_fork_through_arm_skein_certificate.py`.

Set `n=s+1` and substitute `u=[n]` in `(5.1)`.  The last seed factor is

```text
[5]^2+q^4[6][n]=[5][n+5]+q^4[n].                         (5.2)
```

After extracting `[n+2]!`, the remaining factor in `(4.2)` is

```text
[2][3](1+q^2+q^3[n])+q^6[n][n+1]=[n+3][n+4].             (5.3)
```

For a direct audit of `(5.3)`, use

```text
[n+3]=[3]+q^3[n],  [n+4]=[4]+q^4[n],  [n+1]=1+q[n].
```

The constant and quadratic coefficients in `[n]` agree immediately; the
linear coefficient identity reduces to

```text
[2][3]+q^3=q[3]+[4].                                     (5.4)
```

Equations `(4.2)--(5.3)` now give

```text
R_Q(Gamma_s;q)
 =[n+4]!([5][n+5]+q^4[n])
 =[s+5]!([5][s+6]+q^4[s+1]),                             (5.5)
```

which equals the direct formula and proves `(0.1)`.

## 6. Scope

The theorem is for the equioriented incoming through arm only.  The trace
dynamics is field-independent, while the statement is conservatively kept
over an algebraically closed field because that is the scope used for the
exact string/ORT seed and the direct theorem.  No arbitrary tail
orientation, multi-arm theorem, or general OP theorem is inferred.

## Proposed ledger changes

None without owner instruction.  If consolidated, record the equioriented
incoming through-arm double forks as an unbounded graded-OP family with
profile `(0.1)`, status `proved/agent`.  Cite the `16:14` direct transfer,
the `16:26` reflected dynamics, its `16:31/16:32` trace corrections, and
this independent audit.  Treat the alleged outgoing `g`-carrier
epimorphism as refuted.
