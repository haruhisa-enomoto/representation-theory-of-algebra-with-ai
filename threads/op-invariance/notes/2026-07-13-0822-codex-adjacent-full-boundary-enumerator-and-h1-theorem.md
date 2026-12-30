Date: 2026-07-13 08:22 JST
Agent: codex
Type: proof

# The full adjacent boundary enumerator and the one-through factorization

## 0. Outcome

This note does two logically separate things.

1. It gives the complete deleted-set enumerator for the minimally
   wall-completed adjacent two-fan packet with all four matched-rail wall
   types, arbitrary unmatched PI/I-only arms at the first fan, arbitrary
   unmatched PI/P-only arms at the second fan, both central endpoint bits,
   and every immediate successor.  The sufficient state is precisely the
   count/overlap state anticipated in the 07:52--07:58 notes, with one
   distinguished membership test for each successor.  This is an exact
   finite formula, not a proposed heuristic.

2. When there is exactly one matched through rail, the formula factors.  If
   `alpha` says that its inner arm is projective and `beta` says that its
   outer arm is injective, then, for arbitrary nonnegative unmatched counts
   `c,v,d,u`,

   ```text
   F_Q=r(1+tr) B(c,v;1-alpha) B(d,u;1-beta),              (0.1)
   ```

   where `r=1+t` and

   ```text
   B(c,v;s)=r^(c+v)
      +t r^s {r^v(r^(c+v)-1)-v t^2 r^(v-1)}.             (0.2)
   ```

   Reversal interchanges `(c,v,alpha)` and `(d,u,beta)`, so `(0.1)` proves
   reversal invariance for the complete one-through boundary family.  This
   is a symbolic theorem for arbitrary counts, not bounded evidence.

Together with the adjacent two-fan theorem in
`2026-07-13-0815-codex-adjacent-two-fan-order-four-identity.md`, the new
factorization removes the unmatched-arm residue when actual-AR pruning
reduces the adjacent core to one through rail.  It does not by itself prove
the arbitrary-`h` unmatched-boundary identity; the evidence for that broader
statement is explicitly separated in Section 5.

Throughout, `D` denotes the deleted set and polynomials are graded by
`|D|`.  Reversing their coefficient lists gives the kept-size convention.

## 1. The complete wall-completed packet

Let the central endpoints and matched rails be

```text
a -> x_j -> m -> y_j -> z,                     j in J,   (1.1)

tau(m)=a,                 tau(y_j)=x_j,         tau(z)=m.
```

The endpoint `a` is projective and `z` is injective.  Put

```text
alpha_j=1_(x_j is projective),
beta_j =1_(y_j is injective).                            (1.2)
```

If `alpha_j=0`, attach the first available projective root `p_j` with

```text
p_j -> a,                     tau(x_j)=p_j.               (1.3)
```

If `beta_j=0`, attach the first available injective successor `s_j` with

```text
z -> s_j,                     tau(s_j)=y_j.               (1.4)
```

The unmatched first-fan arms are

```text
C: c projective-injective arms,
V: v injective-only arms.                                (1.5)
```

Every member of `V` has its forced singleton projective tail, as in `(1.3)`.
The unmatched second-fan arms are

```text
D: d projective-injective arms,
U: u projective-only arms,                               (1.6)
```

and every member of `U` has its forced singleton injective successor, as in
`(1.4)`.  These vertices, with the two fans, form an acyclic exact
multiplicity-free marked TQ.  The formulas below remain valid when a fan has
size below two, although the phrase "two branching meshes" then ceases to
apply.

For `(alpha,beta) in {0,1}^2`, let

```text
n_(alpha,beta)=#{j:(alpha_j,beta_j)=(alpha,beta)}.        (1.7)
```

For each type, record all four selection occupancies by

```text
m_(alpha,beta)^(r,s)
 =#{j of type (alpha,beta):
       1_(x_j in D)=r, 1_(y_j in D)=s}.                  (1.8)
```

Thus

```text
sum_(r,s) m_(alpha,beta)^(r,s)=n_(alpha,beta).            (1.9)
```

Let `c_*,v_*,d_*,u_*` be the numbers of selected arms in `C,V,D,U`.
The two central selection bits are

```text
sigma=1_(a in D),                  epsilon=1_(m in D).    (1.10)
```

Define the aggregate state

```text
p_m =sum_(beta,r,s) r m_(1,beta)^(r,s),
p   =c_*+p_m,
k   =v_*+sum_(beta,r,s) r m_(0,beta)^(r,s),

ell =sum_(alpha,beta,r,s) s m_(alpha,beta)^(r,s),
q_P =sum_beta m_(1,beta)^(1,1),
q_N =sum_beta m_(0,beta)^(1,1),
w   =d_*+u_*.                                             (1.11)
```

Here `k,ell,q_N` are the `(k,ell,q)` flux state of the 07:52 note;
`p_m,q_P,w` retain the old-wall channels which that wall-free formula had
suppressed.

## 2. Complete Boolean clauses

Selected nonprojective first-fan arms have singleton predecessor `a`, hence

```text
k>0  implies  sigma=1.                                   (2.1)
```

The first branch endpoint is covered exactly when

```text
H_1=[p>0] or [sigma=1 and k>=2].                          (2.2)
```

Thus `epsilon=1` requires `H_1`.  Moreover, a selected matched outer arm
`y_j` requires `epsilon=1` and the first-fan test after deleting its matched
inner arm.  If its occupancy is `(r,s)` and its inner wall bit is `alpha`,
this test is

```text
H_1^(alpha,r)
 =[p-alpha*r>0]
   or [sigma=1 and k-(1-alpha)r>=2].                      (2.3)
```

Consequently every cell with `s=1` must satisfy `(2.3)`.

The exact second-endpoint predicate is

```text
H_2=1  iff
  w>0,
  or [epsilon=1, ell>=2, and at least one of

       c_*>0,
       p_m-q_P>0,
       ell>=3 and q_P>0,
       sigma=1 and (ell-1)(k-1)-q_N>0].                  (2.4)
```

To prove `(2.4)`, first remove the direct second-fan wall sector `w>0`.
The first two nonwall layers are `ell` selected matched arms and
`(ell-1)m`.  On a selected matched projective inner arm the next coefficient
is

```text
ell-1-1_(its outer mate is selected).                    (2.5)
```

An unmatched selected first PI arm has coefficient `ell-1`.  If neither
kind reaches the wall, the coefficient which reaches `a` is exactly

```text
(ell-1)(k-1)-q_N.                                        (2.6)
```

This proves every row of `(2.4)` and shows explicitly why both overlap
counts are necessary.

Every noninjective outer arm has one immediate successor.  Its successor is
selectable exactly when `z` is selected and `(2.4)` remains true after
deleting that distinguished arm.  More precisely:

- for a matched arm of type `(alpha,0)` and occupancy `(r,s)`, replace

  ```text
  ell -> ell-s,
  q_P -> q_P-alpha*r*s,
  q_N -> q_N-(1-alpha)r*s;                               (2.7)
  ```

- for a P-only arm in `U` with selection bit `s`, replace

  ```text
  w -> w-s.                                               (2.8)
  ```

Let `m_2` be the number of noninjective outer arms for which this
distinguished predicate is true.  Once `z` is selected, its eligible
successors are independent and contribute `r^(m_2)`.  Equations
`(2.1)`--`(2.8)` are the complete clauses: there is no omitted endpoint or
successor state.

## 3. The complete multinomial enumerator

For an occupancy table `M=(m_(alpha,beta)^(r,s))`, put

```text
mult(M)=product_(alpha,beta)
   n_(alpha,beta)! / product_(r,s)m_(alpha,beta)^(r,s)!, (3.1)

deg(M)=sum_(alpha,beta,r,s)(r+s)m_(alpha,beta)^(r,s).
```

Also put

```text
mult_*=binom(c,c_*)binom(v,v_*)binom(d,d_*)binom(u,u_*).
                                                                    (3.2)
```

Call a state `(M,c_*,v_*,d_*,u_*,sigma,epsilon)` admissible when it
satisfies `(2.1)`, `epsilon=>H_1`, and every selected outer-arm clause
`(2.3)`.  Then the complete Q deleted-set polynomial is

```text
F_Q=
 r^(v+n_(0,0)+n_(0,1))
 sum_(admissible states)
   mult(M) mult_*
   t^[deg(M)+c_*+v_*+d_*+u_*+sigma+epsilon]
   [1+t H_2 r^(m_2)].                                    (3.3)
```

The leading power of `r` selects the free projective singleton tails of all
nonprojective first-fan arms.  The `1` in the last bracket omits `z`; the
second term selects `z` and then any eligible immediate successors.  Thus
every vertex of the packet occurs exactly once in `(3.3)`, proving the
formula directly from the clauses.

Reversal acts on the parameters by

```text
n_(alpha,beta) -> n_(beta,alpha),
(c,v) <-> (d,u).                                         (3.4)
```

Therefore the S polynomial is exactly `(3.3)` evaluated at `(3.4)`.  Formula
`(3.3)` is a finite exact reduction of the arbitrary unmatched-boundary
gate.  No equality of `(3.3)` with its transpose is asserted here for
arbitrary `h`.

## 4. The one-through theorem

Assume `|J|=1`, and abbreviate its wall bits by `alpha,beta`.  Define the
wall-star polynomial `(0.2)`:

```text
B(c,v;s)=r^(c+v)
 +t r^s {r^v(r^(c+v)-1)-v t^2 r^(v-1)}.                 (4.1)
```

Here `c` arms are PI wall arms, `v` are one-sided wall arms having an
immediate successor, and `s` is the number of extra successor bits whose
distinguished through arm does not itself supply wall coverage.  To derive
`(4.1)`, first omit the endpoint, obtaining `r^(c+v)`.  If it is selected,
at least one wall arm must be selected.  For two or more selected arms all
`v` successors are eligible.  With a unique selected PI arm all `v` remain
eligible; with a unique selected one-sided arm only `v-1` remain.  The
selected-endpoint contribution is therefore

```text
t r^s {
 r^v[r^(c+v)-1-(c+v)t]
 +c t r^v+v t r^(v-1)},                                 (4.2)
```

which simplifies to `(4.1)` using `r-1=t`.

With one through rail, `z` can never reach the wall through that rail alone:
its wall-free outer count is at most one, so the first branch coefficient
cancels.  Hence the second-fan variables form precisely the independent
star

```text
B(d,u;1-beta).                                            (4.3)
```

The extra successor in `(4.3)` is the successor of the matched outer arm
when `beta=0`; deleting that arm does not alter coverage by the unmatched
outer wall stubs.

It remains to sum the first fan, the matched inner arm, `m`, and the matched
outer arm.  Let

```text
H=1+tr=1+t+t^2.                                           (4.4)
```

Fix whether a selected subset of `C` is empty (`0`) or nonempty (`+`), and
whether the number `j` of selected arms of `V` is `0`, `1`, or at least `2`.
After summing the four central selection bits `(a,x,m,y)`, subject to
`(2.1)`--`(2.3)`, divide the result by the common factor `H`.  The complete
table is

```text
                        j=0        j=1        j>=2

alpha=0, C=0             1          t          tr
alpha=0, C=+             H          tr         tr

alpha=1, C=0             r          t          tr
alpha=1, C=+             r^2        tr         tr.        (4.5)
```

For example, in the first entry the three admissible central states have
weights `1,t,t^2`; in the `alpha=0,C=0,j=1` entry their total is `tH`.
The remaining entries follow from the same two endpoint predicates and
contain no arm-count specialization.

The weights of the three `V` columns are

```text
1,                     v t,                  r^v-1-vt,    (4.6)
```

and the weights of the two `C` rows are `1,r^c-1`.  Finally, the free
projective tails contribute `r^(v+1-alpha)`.  Multiplying `(4.5)` by
`(4.6)`, summing the two rows, and using `r-1=t` gives

```text
F_up(c,v;alpha)
 =r(1+tr) B(c,v;1-alpha).                                (4.7)
```

This is a direct six-cell binomial calculation; it is also the normalized
one-fan identity in this boundary notation.

Equations `(4.3)` and `(4.7)` involve disjoint vertex choices, so

```text
F_Q
 =r(1+tr)B(c,v;1-alpha)B(d,u;1-beta).                    (4.8)
```

Under reversal,

```text
(c,v,alpha) <-> (d,u,beta),                              (4.9)
```

and the right side of `(4.8)` is unchanged.  This proves the complete
one-through adjacent boundary theorem `(0.1)`.

For `v=u=0` and `alpha=beta=1`, `(4.8)` reduces to

```text
r(1+tr)(r^(c+1)-t)(r^(d+1)-t),                           (4.10)
```

the earlier Theorem ST1 formula.

## 5. Independent checks and their exact logical status

### 5.1 Independent audit of ATF

In the specialization `v=u=0`, formula `(3.3)` was derived independently
of the bulk-minus-flux calculation in
`2026-07-13-0815-codex-adjacent-two-fan-order-four-identity.md`.  I compared
the two exact symbolic polynomials for every admissible

```text
h<=5,                 c,d<=2,                            (5.1)
```

over all `(lambda,mu,omega)`.  All `1,134` cases agreed coefficientwise,
including the Laurent boundary specializations.  Independently, the endpoint
predicate `(2.4)` gives exactly the three nonordinary bad-pair rows

```text
M: w=0,k=3,q=2;
A: w=2,k<=1,Y=W;
B: w=1,k=2,Y={W,one K},                                  (5.2)
```

and pulling them back along one distinguished deletion gives exactly
`M1/M2/A1/B1/B2`; no outer count at least four loses a successor.  The
formal unbounded certificate for ATF is recorded separately in
`2026-07-13-0818-codex-adjacent-two-fan-order-four-symbolic-certificate.md`.
Thus `(5.1)` is an independent audit, not the proof of ATF.

### 5.2 Mandatory fourth-moment control

For

```text
n_(0,0)=1,       n_(0,1)=3,
all other n_(alpha,beta)=c=v=d=u=0,                       (5.3)
```

formula `(3.3)` gives the sixteen-vertex deleted-size profile

```text
[1,5,14,32,63,110,179,274,389,
 497,547,495,350,182,64,13,1],                           (5.4)
```

exactly matching the literal ladder certificate in the 07:52 note.

### 5.3 Broader unmatched-boundary diagnostic

I evaluated `(3.3)` against its transformed parameter list `(3.4)` for
every nonnegative eight-tuple

```text
(n_00,n_01,n_10,n_11,c,v,d,u)
```

having at most eight total arms and both fan sizes at least two.  All
`12,275` parameter tuples agreed.  A separate literal-TQ sweep of 725 small
wall-completed packets found 583 with full Q/S coverage and no profile
mismatch.

These two bounded sweeps are evidence only.  They do **not** prove the
arbitrary-`h` unmatched-boundary identity.  The proved unbounded statements
in this note are the exact enumerator `(3.3)` and the one-through
factorization `(4.8)`.

## Proposed ledger changes

None without owner instruction.  The complete adjacent boundary enumerator
and the one-through factorization are `proved/agent`; the arbitrary-`h`
unmatched-boundary identity, a general exactly-two-branch TQ theorem, and
general OP remain open.
