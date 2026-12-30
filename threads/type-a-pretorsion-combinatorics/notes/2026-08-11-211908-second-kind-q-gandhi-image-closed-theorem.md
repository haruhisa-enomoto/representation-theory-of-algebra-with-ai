Date: 2026-08-11T21:19:08+09:00
Agent: codex
Type: theory

# Second-kind q-Gandhi theorem for image-closed linear A

## Main theorem

Let `A=k(1->2->...->n)` over an arbitrary field and write `I_n` for the set
of intervals `[a,d]` in `[n]`.  For an image-closed additive subcategory `C`,
identify `C` with its set of indecomposable intervals and put

```text
b_n(C)=#{a : [a,n] lies in C}.
```

Define the bivariate image-closed rank polynomial

```text
J_n(x,q)=sum_(C in L_I(A)) x^b_n(C) q^|C|.
```

Then

```text
J_n(x,q)=C_(n+1)(x,q),                              (GQ-II+)
```

where `C_m(x,q)` is Han--Zeng's second-kind q-Gandhi polynomial:

```text
C_1(x,q)=1,
C_m(x,q)=(1+qx) Delta_q(x C_(m-1)(x,q)),
Delta_q f(x)=(f(1+qx)-f(x))/(1+(q-1)x).
```

This is `proved/agent`.  It is field-independent: the only
representation-theoretic input is the equioriented specialization of
`image-closed:49`, which identifies `L_I(A)` with the intersection-closed
families of intervals.  The q-Gandhi recurrence is exact-source-matched to
Han--Zeng, *q-Polynomes de Gandhi et statistique de Denert*, Discrete
Mathematics 205 (1999), 119--143, extracted lines 65--100, and to
Han--Zeng, *On a q-sequence that generalizes the median Genocchi numbers*,
Annales des sciences mathematiques du Quebec 23 (1999), 63--72, extracted
lines 47--70.

In particular, the open conjecture GQ-II from the preceding checkpoint is
resolved in the stronger form

```text
R_I(kA_n;q)=C_(n+1)(1,q).                           (1)
```

The proof is a direct interval-extension transfer.  It does not use the
finite verification of GQ-II and is not a formal consequence of abstract
convex geometry.

## 1. Safe starts

Let `D` be an intersection-closed family of intervals in `[m]`.  Define its
set of safe starts by

```text
S(D)={a in [m+1] :
      [b,d] in D and b<=a<=d imply [a,d] in D}.
```

The point `m+1` is always safe.  Write `s(D)=|S(D)|`.

### Extension lemma

Every family on `[m+1]` restricting to `D` has the form

```text
D_B=D union {[a,m+1] : a in B}
```

for a unique `B subseteq [m+1]`, and

```text
D_B is intersection-closed iff B subseteq S(D).    (2)
```

Indeed, two old intervals cause no new condition, and two new intervals have
the same right endpoint, so their nonempty intersection is one of them.  For
an old interval `[b,d]` and a new interval `[a,m+1]`, the only nonautomatic
case is `b<=a<=d`; their intersection is `[a,d]`.  Condition (2) is exactly
the assertion that all these intersections already lie in `D`.

The safe set after extension has a particularly small state.  Order

```text
S(D)={s_1<...<s_k}.
```

If `B` is empty, then

```text
S(D_B)=S(D) union {m+2}.                             (3)
```

If `B` is nonempty, let `s_j=min B`.  Then

```text
S(D_B)={s_1,...,s_j}
         union (B intersect {s_(j+1),...,s_k})
         union {m+2}.                               (4)
```

To prove (4), first note that a point which was unsafe remains unsafe: its
witness is an old interval and a missing old suffix.  An old safe point below
`min B` sees no new interval beginning weakly to its left and remains safe.
The point `min B` remains safe because its own new suffix was selected.  A
larger old safe point sees the interval beginning at `min B`, so it remains
safe exactly when its own new suffix is also selected.  Finally `m+2` is
vacuously safe.  This proves (3)--(4).

## 2. The safe-start transfer

Introduce

```text
S_m(z,q)=sum_(D intersection-closed in I_m) q^|D| z^s(D).
```

There is one empty family on `[0]`, with the single safe start `1`, so

```text
S_0(z,q)=z.                                         (5)
```

Suppose `s(D)=k`.  The empty choice `B` contributes `z^(k+1)`.  For a
nonempty `B`, let its minimum have rank `j` in `S(D)` and choose `t` of the
`k-j` later safe starts.  Equations (2) and (4) give local weight

```text
binom(k-j,t) q^(1+t) z^(j+t+1).
```

Thus the transfer image of `z^k` is

```text
z^(k+1)
 + sum_(j=1)^k sum_(t=0)^(k-j)
     binom(k-j,t) q^(1+t) z^(j+t+1)

=z^(k+1)+qz^2 sum_(j=1)^k z^(j-1)(1+qz)^(k-j)

=z^(k+1)+qz^2 Delta_q(z^k).
```

By linearity,

```text
S_(m+1)(z,q)=zS_m(z,q)+qz^2 Delta_q S_m(z,q).       (6)
```

This one-state recursion is the representation-theoretic mechanism hidden
behind the second-kind q-Gandhi polynomial.

## 3. Boundary refinement and Gandhi recurrence

Apply the extension lemma with `m=n-1`.  For fixed `D`, every subset of its
safe starts is allowed, and choosing a start adds one interval to both the
q-rank and the terminal boundary.  Therefore

```text
J_n(x,q)
 =sum_D q^|D| (1+qx)^s(D)
 =S_(n-1)(1+qx,q).                                  (7)
```

It remains to identify (6) after this substitution.  Put

```text
z=1+qx,  h=1+(q-1)x.
```

We prove by induction on `m` that

```text
S_m(1+qx,q)=C_(m+2)(x,q).                           (8)
```

For `m=0`, equation (5) gives `S_0(1+qx,q)=1+qx=C_2(x,q)`.
Assume (8) and abbreviate `C=C_(m+2)`.  The same polynomial identity with
input `z` gives `S_m(1+qz,q)=C(z,q)`, while

```text
1+(q-1)z=q h.
```

Substituting into (6) yields

```text
S_(m+1)(z,q)
 =zC(x,q)+z^2 (C(z,q)-C(x,q))/h
 =z(C(x,q)+z Delta_q C(x,q))
 =z Delta_q(xC(x,q))
 =C_(m+3)(x,q).                                     (9)
```

The penultimate equality follows by expanding
`Delta_q(xC)=[zC(z)-xC(x)]/(z-x)`.  This proves (8), and (7) proves
GQ-II+.

## 4. Consequences

### 4.1 Non-fiberwise equidistribution with pretorsion theories

Claim 1 of this thread gives

```text
C_(n+1)(x,q)
 =sum_((T,F):e(T,F)=0) x^b_n(T) q^|T intersect F|.
```

Combining it with GQ-II+ gives the joint equidistribution

```text
sum_(C in L_I(kA_n)) x^b_n(C)q^|C|
 =sum_((T,F):e(T,F)=0) x^b_n(T)q^|T intersect F|.   (10)
```

The previous computation showed that (10) is not induced by the middle map:
event-free pairs miss some middle fibers and hit others multiply already in
`A_2`.  A direct statistic-preserving bijection remains open.

### 4.2 Bruhat-ideal formula

By `image-closed:53`, with `N=n(n+1)/2` and

```text
tau_n=(2,4,...,2n,1,3,...,2n-1),
```

equation (1) is equivalently the Poincare-polynomial identity

```text
C_(n+1)(1,q)
 =sum_(w <=_Bruhat tau_n) q^(N-length(w)).           (11)
```

Thus the second-kind q-Gandhi number is the rank-complemented Poincare
polynomial of this explicit principal strong-Bruhat ideal.  The bivariate
variable in GQ-II+ counts the omitted interval positions in the final block
of the greedy subword model.

### 4.3 High-order `(1+q)` divisibility

Han--Zeng's Theorem 2, exact-source-matched at extracted lines 76--99 of
`han-zeng-q-sequence-median-genocchi.txt`, now becomes a theorem about the
image-closed rank polynomial.  Put

```text
epsilon_n = n     if n is odd,
            n+1   if n is even.
```

Then

```text
(1+q)^epsilon_n divides R_I(kA_n;q).                (12)
```

Consequently every derivative of order below `epsilon_n` vanishes at `q=-1`.
At `q=1`, the number of image-closed subcategories is divisible by `2^n` for
odd `n` and by `2^(n+1)` for even `n`.

The first nonzero normalized value at `q=-1` recovers an ordinary Genocchi
number.  In Han--Zeng's positive convention,

```text
[R_I(q)/(1+q)^n]_(q=-1)
  =(-1)^((n+1)/2+1) G_(n+1)       for n odd,

[R_I(q)/(1+q)^(n+1)]_(q=-1)
  =(-1)^(n/2+1) G_(n+2)           for n even.        (13)
```

This is a hidden numerical bridge from the median-Genocchi image-closed
count back to ordinary Genocchi numbers.

### 4.4 Rank shape

The exact coefficients of `R_I(kA_n;q)` are log-concave through `n<=12`.
GQ-II+ imports the analytic and continued-fraction machinery of second-kind
q-Gandhi polynomials, but no all-rank log-concavity proof is established
here.  It remains open.

## 5. Computational audit

The proof was checked independently at the interval-family and recurrence
levels by

```text
experiments/type-a-pretorsion-combinatorics/image_closed_q_gandhi.py
data/type-a-pretorsion-combinatorics/image_closed_q_gandhi_v1.json
results/type-a-pretorsion-combinatorics/image_closed_q_gandhi_v1.md
```

The exact closed scope is:

- every interval subset and direct intersection-closure test through `n<=5`;
- every valid extension of every closed family in old ranks `0<=m<=4`, a
  total of 10,114 extensions from 675 families;
- exact equality of the safe transfer and the Han--Zeng bivariate recurrence
  through `n<=12`;
- the predicted `(1+q)` factors and coefficient log-concavity through
  `n<=12`.

The command is recorded in the paired result.  These computations audit the
proof; the unrestricted theorem rests on the extension lemma and algebraic
recurrence above.

## Canonical implications

1. Promote GQ-II+ as the second durable theorem of the program and mark the
   former scalar GQ-II conjecture resolved.
2. Replace the scalar second-kind search by the open direct-bijection problem
   in (10), and by structural consequences of the safe-start transfer.
3. Record the high-order `(1+q)` divisibility and normalized `q=-1` Genocchi
   evaluation as the main newly exposed numerical consequences.
4. Retain rank log-concavity only as verified through `n<=12`.
