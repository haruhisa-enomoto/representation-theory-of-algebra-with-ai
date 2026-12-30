Date: 2026-07-13 15:25 JST
Agent: codex
Type: proof

# Arbitrarily oriented overlap, one-step arms: the graded TBI is a type-D parabolic interval

## 0. Outcome and significance guard

Let `e>=2`, let `eta` be an arbitrary orientation of the path
`z_1--...--z_e`, and form the split monomial algebra

```text
y -> z_1,                 z_1 -> w,
```

with the arrows `eta` on the `z`-path and the single relation

```text
(y -> z_1 -> w)=0.                                      (0.1)
```

Over an algebraically closed field,

```text
R_Q(A_eta;q)=R_S(A_eta;q)
 = [e+2]!_q^2/[e+1]!_q
 = [e+2]!_q [e+2]_q.                                   (0.2)
```

Equivalently, if `G_R(E;q)` and `G_L(E;q)` are the normalized restriction
fibers of the two hereditary one-step extensions of the overlap, with the
boundary arrow respectively entering and leaving `z_1`, then for every
orientation `eta`

```text
sum_(E in L_Q(k eta)) q^|E| G_R(E;q)G_L(E;q)
 = [e+2]!_q^2/[e+1]!_q.                                (TBI-1)
```

This proves the first genuinely mixed interfaces `LR` and `RL` (`e=3`) and,
in fact, every orientation word and every overlap length.

The OP class itself is **not new**: the underlying graph is `D_(e+2)` and
`A_eta` is a one-relation quotient of its hereditary path algebra, so OP
already follows from the Dynkin-factor theorem in
`2026-07-12-2126-codex-dynkin-quotient-op-theorem.md`, with the all-ADE
repair in `2026-07-12-2152-codex-dynkin-quotient-op-audit.md`.  The new
content is the exact orientation-independent factorization `(0.2)`, hence
the atomic mixed-interface identity `(TBI-1)`.  It is a plausible local
input for longer-arm and multi-walk string transfers, which are not proved
here.

## 1. From the two-walk gluing to a Dynkin factor

Put `n=e+2` and label the `D_n` Coxeter diagram by

```text
0 -- 2 -- 3 -- ... -- n-1
     |
     1
```

where `0=y`, `1=w`, `2=z_1`, and `j+1=z_j`.  Let `H_eta=kQ_eta` be the
hereditary `D_n` algebra with the displayed orientations

```text
0 -> 2 -> 1
```

and the arbitrary long-arm orientation `eta`.  Then

```text
A_eta=H_eta/(0->2->1).                                    (1.1)
```

The algebra `A_eta` is a representation-finite string algebra.  Its two
maximal strings are the two type-A paths obtained by deleting leaf `0` or
leaf `1`; they meet in the `z`-overlap.  There is no band because the
underlying graph is a tree.  Hence, under Gabriel's positive-root labeling,

```text
ind A_eta = Phi^+_(S-{0}) union Phi^+_(S-{1}).             (1.2)
```

Equivalently, the deleted ambient indecomposables are exactly the positive
roots whose simple-root coefficients at **both** fork leaves `0,1` are
nonzero.  This also follows directly from the string classification: a
string annihilated by `(0.1)` cannot traverse both short leaves, while every
interval on either maximal type-A path is annihilated by `(0.1)`.

The proved two-walk Gluing Lemma gives

```text
R_Q(A_eta;q)
 = sum_E q^|E| G_R(E;q)G_L(E;q).                           (1.3)
```

Thus the quotient-profile calculation below is exactly `(TBI-1)`, not only
an indirect OP check.

## 2. The deleted ORT word is independent of `eta`

Apply the Dynkin-factor/Bruhat theorem to `(1.1)`.  In an adapted AR-reading
reduced word `omega_eta` for `w_0(D_n)`, let `B_eta` be the positions of the
deleted roots from `(1.2)`, and let `b_eta` be their letter product.  The
factor theorem says that `B_eta` is the unique reduced `omega_eta`-subword
for `b_eta`, and

```text
R_Q(A_eta;q)
 = sum_(b_eta <=_B u <=_B w_0) q^(N-ell(u)),
N=|Phi^+(D_n)|=n(n-1).                                    (2.1)
```

We first remove the apparent dependence on the long-arm orientation.

> **Long-arm reflection lemma.**  Reversing the orientation at a sink or
> source `j in {3,...,n-1}` does not change `b_eta`.

Choose the adapted word so that the reflection vertex occurs first.  The
usual Dynkin reflection changes the AR word by the corresponding cyclic
shift.  Its first root is the simple root `alpha_j`, which is not deleted.
On all remaining roots, the reflection is `s_j`.  Since

```text
s_j(alpha)=alpha-<alpha,alpha_j^vee> alpha_j,
```

it does not change the coefficients of `alpha_0` or `alpha_1`; therefore it
preserves the deleted-root predicate.  The new exceptional terminal simple
is again not deleted.  The deleted letter subword, and hence its product,
is unchanged.  This is the Coxeter-word form of the BGP reflection: all
deleted modules lie away from the exceptional simple and are transported
bijectively.

Every orientation of the long path `2--3--...--n-1` is connected to the
outward orientation by sink/source reflections at vertices
`3,...,n-1` (peel from the free endpoint).  Consequently

```text
b_eta=b_n                                                     (2.2)
```

for one fixed element `b_n`, independently of `eta`.

## 3. Explicit calculation in the outward orientation

Use the standard signed-permutation realization of `W(D_n)`.  The simple
generators are

```text
s_0: (1,2) |-> (-2,-1),       s_i: swap positions i,i+1 (i>=1),
```

and the simple roots are

```text
alpha_0=-epsilon_1-epsilon_2,
alpha_1= epsilon_1-epsilon_2,
alpha_i= epsilon_i-epsilon_(i+1)  (i>=2).                  (3.1)
```

For the outward long arm, select in the adapted `c`-sorting word precisely
the roots with nonzero `alpha_0`- and `alpha_1`-coefficients.  The resulting
letter word is

```text
bold b_n =
 (s_0)(s_2 s_1)(s_3 s_2 s_0)(s_4 s_3 s_2 s_1)...
 (s_(n-2) ... s_2 s_eps),                                  (3.2)
```

where the final fork letter in a block of length `r` is `s_0` for odd `r`
and `s_1` for even `r`.  Its length is

```text
1+2+...+(n-2)=binom(n-1,2),                                (3.3)
```

the number of deleted roots.

For completeness, `(3.2)` is checked inductively in the positive-root
stream.  Passing from `D_(n-1)` to `D_n` retains the old marked roots and
adds the `n-2` roots

```text
rho_t = alpha_0+alpha_1
        +2(alpha_2+...+alpha_t)
        +(alpha_(t+1)+...+alpha_(n-1)),   1<=t<=n-2,        (3.4)
```

with the doubled sum empty for `t=1`.  Applying the reflection rule
`s_i(alpha_j)=alpha_j-a_(ij)alpha_i` in the outward adapted scan gives the
new terminal block

```text
s_(n-2) s_(n-3) ... s_2 s_eps,
```

with the stated alternating fork letter.  This proves `(3.2)` by induction;
the base `D_4` is `(s_0)(s_2s_1)`.

Multiplying the blocks in `(3.2)` gives

```text
b_n = ((-1)^n(n-1), -(n-2), ..., -2, -1, n).              (3.5)
```

In particular `(3.3)` is the Coxeter length of the product, so `(3.2)` is
reduced.  This agrees with the unique deleted subword required in `(2.1)`.

## 4. The lower Bruhat interval and the parabolic chain

Left multiplication by `w_0` reverses Bruhat order.  Put

```text
x_n=w_0 b_n.
```

Then `(2.1)` becomes the ordinary lower-interval polynomial

```text
R_Q(A_eta;q)=sum_(a <=_B x_n) q^ell(a).                    (4.1)
```

Indeed `ell(w_0u)=N-ell(u)`, so the grading in `(2.1)` is exactly the
lower-interval rank.

Choose a fork generator `r` and a maximal type-A parabolic `J` by

```text
n odd:   r=0,  J=S-{0};
n even:  r=1,  J=S-{1}.                                   (4.2)
```

Let `w_J` be the longest element of `W_J isomorphic to S_n`, and put

```text
v=s_(n-1)s_(n-2)...s_2s_r.                                (4.3)
```

A direct signed-permutation multiplication using `(3.5)` and the standard
formula for `w_0(D_n)` gives

```text
x_n=v w_J,                 ell(x_n)=ell(v)+ell(w_J).       (4.4)
```

Explicitly,

```text
x_n = ( n-1,n-2,...,2,-1,-n)    if n is odd,
x_n = (-(n-1),n-2,...,2,1,-n)   if n is even.             (4.5)
```

Thus `(4.4)` is the parabolic decomposition of `x_n`, with `v in W^J`
(minimal right-coset representatives).

The following distinction is load-bearing: the **full** Bruhat interval
below `v` is not a chain.  What is a chain is the parabolic quotient slice

```text
{a in W^J : a <=_B v}.                                    (4.6)
```

Indeed, by the subword criterion applied to `(4.3)`, its elements are exactly

```text
1,
s_r,
s_2s_r,
s_3s_2s_r,
...,
s_(n-1)...s_2s_r.                                         (4.7)
```

If a subword of `(4.3)` is not one of these connected suffixes, then either
it omits `s_r`, or it has a gap on the path from a selected generator to
`r`.  In the first case its final selected letter is in `J`; in the second,
the lowest generator above a gap commutes past every selected lower letter.
Either way the element has a right descent in `J`, so it is not in `W^J`.
This proves `(4.7)`, whose rank polynomial is `[n]_q`.

Finally use the elementary parabolic Bruhat decomposition below a maximal
coset element.  Every `y<=v w_J` has a unique parabolic factorization

```text
y=a c,          a in W^J, c in W_J, ell(y)=ell(a)+ell(c),
```

and parabolic projection gives `a<=v`.  Conversely, if `a<=v` in `W^J`
and `c in W_J`, reduced subwords for `a` and `c` inside the concatenated
reduced word `v w_J` show `ac<=v w_J`.  Hence the rank polynomial factors:

```text
sum_(y<=x_n) q^ell(y)
 = (sum_(a<=v, a in W^J) q^ell(a))
    (sum_(c in W_J) q^ell(c))
 = [n]_q [n]!_q.                                           (4.8)
```

Equations `(4.1)` and `(4.8)`, with `n=e+2`, prove `(0.2)`.

## 5. S side, exact TBI, and conventions

Equation `(1.3)` identifies the Q calculation with the bilinear contraction,
so `(4.8)` proves `(TBI-1)` for every overlap orientation.  Applying the
same Dynkin-factor theorem to the literal opposite, or simply observing that
opposite reverses `eta` and swaps the two short arms, gives the identical
S profile.  This proves graded OP with correct side bookkeeping.

The proof uses algebraically closed `k`, exactly the checked scope of the ORT
correspondence.  The ORT source is

```text
references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex
```

at lines 404--420 and 453--500 (Weyl/leftmost-word correspondence) and
502--527 (preprojective ideals and the summand-category form).  The all-ADE
AR-reading repair and the factor-algebra passage are independently audited
in `2026-07-12-2152-codex-dynkin-quotient-op-audit.md`.  I rechecked here the
specialized grading conversion `(2.1)->(4.1)` and the entire type-D interval
factorization; no OP-strength identity is left as a residue.

## 6. Machine control and the failure of overly small states

The exact ORT certificate

```text
experiments/op-invariance/mixed_overlap_ort_bilinear_certificate.py
data/op-invariance/mixed_overlap_ort_bilinear_certificate.json
results/op-invariance/mixed_overlap_ort_bilinear_certificate.md
```

checks every one of the 31 overlap orientations on `1<=e<=5`, using the ORT
complement grading and exact integer polynomial arithmetic.  It is a control,
not a proof input.

The mixed interface does not collapse pointwise to the simplest masks.  For
example, use the convention `L: z_i<-z_(i+1)` and take `eta=LR`.  The two
closed overlap states

```text
E_1={[z_1,z_2], S_(z_2), S_(z_3)},
E_2={S_(z_2), [z_2,z_3], S_(z_3)}
```

have the same selected-simple mask, but their normalized entering fibers are

```text
1+q+q^2+q^3,
1+q+2q^2+2q^3+q^4,
```

and their leaving fibers are respectively

```text
1+2q+q^2,
1+q.
```

Thus the simple mask determines neither side.  The terminal-suffix mask also
fails on both sides (already `E_1` and `{S_(z_2),S_(z_3)}` have the same
suffix mask and different fibers).  On the other hand, one should not
overstate the obstruction: for this `LR` orientation the left-prefix mask
still determines the leaving fiber and the entering fiber has the required
conditional `[5]_q` wash, much as in the uniform-overlap proof.  For the
opposite mixed word the same one-chain factorization no longer determines
the leaving fiber.  The type-D interval proof is insensitive to this
asymmetry and is the genuinely orientation-uniform mechanism.

## 7. Remaining frontier

The theorem has one-step arms.  For longer arms the underlying graph is no
longer generally Dynkin, so the type-D factor theorem cannot be reused.
The next local problem is to combine this mixed-interface atom with the
terminal marked/fiber-wash theorem or the beta-universal arm transfer.  A
proof must retain enough state to compose a longer arm; the simple and wrong
endpoint masks above are already too small.  Three or more maximal strings,
self-overlaps, and crossed tensors remain open.

## Proposed ledger changes

None without owner instruction.  If later recorded, add `(TBI-1)` as a
`proved/agent` exact mixed-interface theorem, explicitly noting that OP for
the one-step class was already covered by the Dynkin-factor theorem and that
the new contribution is the factorial profile/local bilinear identity.
