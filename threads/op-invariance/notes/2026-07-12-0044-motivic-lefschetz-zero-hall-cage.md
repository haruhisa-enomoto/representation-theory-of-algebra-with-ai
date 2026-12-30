Date: 2026-07-12 00:44 JST
Agent: codex
Type: proof

# Lefschetz-zero private witnesses: an exact OP shadow, but no Hall lift

## Outcome

There is a clean motivic realization of the proposed `K=0`
mechanism.  Quotient-closed sets are in bijection with Gen-minimal basic
modules, and submodule-closed sets with Cogen-minimal basic modules.  Attach
to every summand its projectivized private top, respectively private socle.
In the Grothendieck ring of varieties modulo the Lefschetz class `L`, every
nonempty projective space has class one.  Consequently the two resulting
motivic partition functions specialize **exactly** to `R_Q(A;z)` and
`R_S(A;z)`.

This is not yet a proof mechanism.  The equality before reducing modulo `L`
is false already on both mandatory small controls:

```text
A3 fork:       Phi_Q(z)-Phi_S(z) = L z^3(1+z),
x^3 lollipop:  Phi_Q(z)-Phi_S(z) = L z^3(1+z).
```

Thus all of the discrepancy is indeed killed by `L=0`, but divisibility of
the general discrepancy by `L` is literally OP: its residue is
`R_Q-R_S`.  At `z=1` the same statement is literally weak OP.  Passing to
stable-birational/Lefschetz-zero classes has not made the missing equality
smaller.

The standard Hall structures do not independently supply this reduction.

1. The usual stack-valued motivic Hall coefficient ring inverts general
   linear groups and therefore cannot be specialized at `L=0`.
2. If one avoids stacks and retains the subobject varieties themselves, the
   split direct-sum coproduct is still not multiplicative modulo `L`: the
   mixed `A3` stratum is `G_m`, whose class is `L-1=-1 mod L`, not zero.
3. The ordinary hereditary Hall antipode is defined only after the familiar
   Hall/Green normalization and already has the final-support obstruction in
   `2026-07-11-1702-hall-antipode-final-support.md`.

So `L=0` is a sharp new normal form and explains why the positive Fourier
defects in `2026-07-11-2016-normalized-fourier-witness-obstruction.md` all
carry a field-size factor.  A surviving route would need an independently
constructed congruence or stable-birational correspondence between the two
**total** private-witness spaces.  Merely asserting their equality modulo
`L` is the target conjecture.

No OP or weak-OP theorem or counterexample is claimed.

## 1. Exact Hall zero-pattern dictionary

Let `k` be finite, let `A` be representation-finite, and write the Hall
product with the convention

```text
[X]*[Y] has [M] in its support
    iff there is an exact sequence 0 -> Y -> M -> X -> 0.       (1.1)
```

Only the zero/nonzero pattern of the Hall numbers is used.  For
`C subset ind A`, put

```text
P_C={ [M] : M is not in add C }.
```

This is a Krull--Schmidt coordinate set: under split direct sum,

```text
[M+N] in P_C  iff  [M] in P_C or [N] in P_C.           (1.2)
```

### Proposition 1.1 (one-sided Hall-support ideals)

With convention (1.1),

```text
C quotient-closed  iff  P_C * H_A subset P_C,
C submodule-closed iff  H_A * P_C subset P_C.           (1.3)
```

In words, quotient closure is a coordinate right ideal of Hall support and
submodule closure is a coordinate left ideal of Hall support.

### Proof

Suppose `C` is quotient-closed.  If `X` is outside `add C` and
`0 -> Y -> M -> X -> 0` is exact, then `M` cannot lie in `add C`, since
otherwise its quotient `X` would lie there.  Hence `P_C*H_A subset P_C`.
Conversely, if quotient closure fails, there is an epimorphism

```text
M ->> X,       M in add C,       X indecomposable and X notin C.
```

For its kernel `Y`, the Hall product `[X]*[Y]` contains `[M]`.  This violates
the right-ideal condition.  This uses quotients of arbitrary direct sums,
not single-source quotients.

The submodule statement is dual inside the same exact sequence: an outside
subobject `Y` of a middle term in `add C` is exactly a failure of the
left-ideal condition.  QED.

Thus weak OP over finite fields is equivalently the equality of the numbers
of Krull-prime coordinate right and left ideals of the Hall **support**
hyperalgebra.  This is exact, but it is a restatement: associativity alone
does not interchange these special one-sided ideals, and the ordinary Hall
antipode does not preserve their coordinate locus.

## 2. Normal and conormal basic modules

Let `E=ind A`.  For `I subset E`, write `M_I=direct-sum_(X in I) X`.
Call `I` Q-independent when

```text
X notin Fac(add(I-{X}))       for every X in I.          (2.1)
```

Equivalently, `M_I` is normal: no proper direct summand generates its
complementary summand.  Define S-independence/conormality by replacing
`Fac` with `Sub`.

The established convex-geometry property of the two closure systems gives

```text
I |-> cl_Q(I) : {Q-independent sets} -> L_Q(A),
J |-> cl_S(J) : {S-independent sets} -> L_S(A)           (2.2)
```

as bijections.  The inverse sends a closed set to its unique set of extreme
points.  In particular weak OP is equivalently

```text
#{basic normal A-modules}=#{basic conormal A-modules}.   (2.3)
```

For the graded profile one records `|cl(I)|`, not `|I|`.

## 3. Private-top and private-socle varieties

For `X in E`, put

```text
W_X^Q = D_k(top X),
K_I^Q(X) = Ann(image(Tr_(I-{X})(X) -> top X)) <= W_X^Q,

W_X^S = soc X,
K_I^S(X) = soc X intersect
           intersection_(f:X->U, U in I-{X}) ker f.     (3.1)
```

The trace and joint kernel range over **all** maps and hence already encode
arbitrary finite direct sums.  Nakayama and the fact that every nonzero
submodule meets the socle give

```text
I is Q-independent iff K_I^Q(X) != 0 for every X in I,
I is S-independent iff K_I^S(X) != 0 for every X in I.  (3.2)
```

Let `K_0(Var_k)` be the Grothendieck ring and `L=[A^1]`.  Use the convention
`P(0)=empty`.  Define

```text
Phi_Q(A;z) = sum_(I subset E) z^|cl_Q(I)|
              product_(X in I) [P(K_I^Q(X))],

Phi_S(A;z) = sum_(I subset E) z^|cl_S(I)|
              product_(X in I) [P(K_I^S(X))].           (3.3)
```

Every factor in (3.3) is an ordinary projective space.  Hence these two
classes have canonical explicit representatives in `Z[L,z]`, obtained by
replacing `[P^(d-1)]` with `1+L+...+L^(d-1)`.  All evaluations and
divisibility statements below are in this polynomial ring; they do not
require an injectivity assertion about the copy of `Z` in an arbitrary
Grothendieck-ring quotient.

If `dim V=d>0`, then

```text
[P(V)] = 1+L+...+L^(d-1) = 1 mod (L).                  (3.4)
```

A non-independent set contributes zero to (3.3), while every independent
set contributes one modulo `L`.  Combining (2.2)--(3.4) proves the exact
congruences

```text
Phi_Q(A;z) = R_Q(A;z) mod (L),
Phi_S(A;z) = R_S(A;z) mod (L).                          (3.5)
```

This works over any ground field for which the finite-dimensional module
data are fixed.  It is a motivic `L=0` specialization, not point-counting at
a field of cardinality zero.

The owner's normalized Fourier factor has the same residue.  Indeed

```text
(K^d-1)/(K^n-1)
 = #P^(d-1)(F_K) / #P^(n-1)(F_K),                       (3.6)
```

and the motivic denominator `1+L+...+L^(n-1)` is already one modulo `L`.
Thus normalized and unnormalized private witnesses have the same
Lefschetz-zero shadow.

## 4. Mandatory `A3` calculation: the lift differs by `L z^3(1+z)`

Use right modules for `1 -> 2 <- 3`:

```text
a=S1, b=S2, c=S3, x=M12, y=M23, t=M123.
```

The Q rules are

```text
x->a, y->c, t->a, t->c, {x,y}->t;       b isolated,    (4.1)
```

and the S rules are

```text
t->x, t->y, x->b, y->b;                 a,c isolated.  (4.2)
```

There are `24` independent sets on either side, and their closure-size
enumerator is the known common profile

```text
[1,3,5,6,5,3,1].
```

Every indecomposable has simple socle.  On the Q side only `t` has
two-dimensional top, whose two axes are hit by `x` and `y`.

For a Q-independent set containing `t`, both arms cannot occur.  Its private
top has dimension two exactly when neither arm occurs.  Independence and
(4.1) then leave exactly

```text
I={t},       cl_Q(I)={a,c,t},
I={b,t},     cl_Q(I)={a,b,c,t}.                         (4.3)
```

These two components contribute `[P^1]=1+L`; every other nonempty private
witness factor on either side is `[P^0]=1`.  Therefore

```text
Phi_Q(A;z)-Phi_S(A;z)=L z^3+L z^4=L z^3(1+z).          (4.4)
```

In particular the honest motivic identity is false before reduction.  If
one uses the normalized version (3.6), its ungraded defect is instead

```text
-4L/(1+L),                                               (4.5)
```

again nonzero and again killed exactly by `L=0`.

## 5. Mandatory nonhereditary calculation: the same lollipop defect

For

```text
A=k(1 -a-> 2, x:2->2)/(ax,x^3),
```

use the seven modules and exact trace rules in
`2026-07-11-2016-normalized-fourier-witness-obstruction.md`.  All socles are
simple.  The only two-dimensional tops are those of `I2` and `I2B`, with
axis-cover sets

```text
top(I2):   {P1,I2B} | {P2},
top(I2B):  {P1}     | {P2,I2,P2B}.                      (5.1)
```

There are `20` independent sets on either side, with known common
closure-size profile

```text
[1,2,3,4,4,3,2,1].
```

Direct use of the displayed cover sets and the Horn rules shows that the
private Q top is two-dimensional only for

```text
I={I2},     |cl_Q(I)|=4,
I={I2B},    |cl_Q(I)|=3.                               (5.2)
```

All other private factors are points.  Hence

```text
Phi_Q(A;z)-Phi_S(A;z)=L z^3(1+z).                      (5.3)
```

This independently rules out an honest motivic lift beyond the hereditary
Hall setting.

## 6. D4 and crossing controls

Modulo `L`, (3.5) is already the ordinary target.  On the certified controls
it gives

```text
hereditary D4:  Phi_Q(1)=Phi_S(1)=192 mod (L),
crossing:       Phi_Q(1)=Phi_S(1)=504 mod (L).          (6.1)
```

These are not new verifications: they are exactly the known weak-OP counts.
The D4 local witness spaces have incompatible raw shapes (the mandatory
highest-root `8`-state versus `5`-state control in
`2026-07-11-1551-holant-transpose-obstruction.md`), so a factorwise
projective duality is unavailable before quotienting.  The crossing algebra
is self-opposite by its arm swap, so it is the expected passing control for
an actual duality.

Thus the full killer battery has the intended interpretation:

- `A3` and the lollipop refute equality of the motivic lifts;
- D4 refutes a local/factorwise transform;
- crossing passes for the already-known self-opposite reason;
- all four pass after `L=0` precisely because their OP profiles are already
  known to match.

## 7. Why the standard Hall algebra does not prove the congruence

### 7.1 Stack coefficients cannot be reduced modulo `L`

The ordinary stack-valued motivic Hall ring makes classes of general linear
groups invertible.  Already

```text
[GL_2]=L(L-1)^2(L+1).                                  (7.1)
```

There is no ring specialization from a ring in which `[GL_2]` is invertible
to `K_0(Var_k)/(L)`: the image of `[GL_2]` would be zero and invertible at
the same time.  Thus the desired `L=0` residue is not a specialization of
the standard stack Hall algebra.  For the standard complex coefficient ring,
the exact localization statement is Bridgeland, *An introduction to motivic
Hall algebras*, Advances in Mathematics 229 (2012), 102--138,
`references/derived/text/bridgeland-motivic-hall.txt`, lines 513--541 and
548--568: localization at all `[GL_d]` is equivalently localization at `L`
and every `L^i-1`.

### 7.2 Both split/Hall bialgebra architectures fail modulo `L`

One can retain actual submodule varieties and avoid all automorphism
denominators.  This does not restore either of the two natural bialgebra
architectures.  In the A3 fork, the submodules `b <= x+y` with quotient `t`
form

```text
P^1 minus {two coordinate points}=G_m.                 (7.2)
```

Therefore the coefficient of `[b] tensor [t]` in `Delta[x+y]` has class

```text
[G_m]=L-1=-1 mod (L),                                  (7.3)
```

whereas it is absent from `Delta[x] Delta[y]`.  The support mismatch from
`2026-07-11-1634-hall-coideal-antipode-obstruction.md` not only survives at
`L=0`; its class becomes a unit.  Hence no split-product antipode is created
by the Lefschetz-zero quotient.

There is a dual-looking constructible Hall Hopf algebra over the complex
numbers: use Euler-characteristic extension multiplication and the
direct-sum coproduct

```text
(Delta f)(M,N)=f(M+N).
```

This does not evade the obstruction.  In its multiplication the coefficient
of `[x+y]` in `[t]*[b]` is the Euler characteristic of (7.2), hence zero.
More precisely, the set `C={a,c,x,y}` from
`2026-07-11-2127-q1-hall-augmentation-no-go.md` is not quotient-closed, but
the complement of `add C` is a coordinate right ideal after Euler
specialization: the split-coproduct multiplicativity proved there reduces
the check to the four individual generators, while every outside mixed
quotient stratum has Euler coefficient zero.  Thus the constructible Hopf
algebra really forgets the closure state, rather than merely losing one
chosen certificate.

Keeping the motivic class instead makes the failure of bialgebra
compatibility explicit.  The coefficient of `[x] tensor [y]` in

```text
Delta([t]*[b])
```

is `L-1`, while the same coefficient in

```text
Delta[t] * Delta[b]
```

is zero because `t` and `b` are indecomposable and hence primitive for the
direct-sum coproduct.  At Euler specialization `L=1` the discrepancy is
erased and the Hopf structure is recovered, but the closure support is lost;
at Lefschetz zero the support is restored with coefficient `-1`, but the Hopf
compatibility fails.  The two desired properties cannot be obtained from
this standard torus-localization mechanism simultaneously.

### 7.3 Exact remaining gap

From (3.5),

```text
Phi_Q(A;z)-Phi_S(A;z) belongs to (L)
  iff R_Q(A;z)=R_S(A;z).                               (7.4)
```

Likewise at `z=1`, divisibility by `L` is equivalent to weak OP.  A theorem
constructing a stable-birational correspondence, a blow-up relation, or a
Hall-theoretic cancellation proving (7.4) would be a genuine proof of the
conjecture.  But (7.4) itself is not a reduction: the claimed divisibility
has exactly the same unresolved content as OP.

The zero-pattern Hall formulation (1.3) and the motivic formulation (3.5)
together locate a plausible kind of aggregate mechanism.  What is still
missing is a nonlocal operation which pairs the Krull-prime one-sided Hall
support ideals, or equivalently the connected components of the two private-
witness spaces, without first assuming their numbers agree.

## Proposed ledger changes

1. Record the Hall-support dictionary (1.3) as `proved/agent`: Q/S closed
   sets are exactly Krull-prime coordinate right/left support ideals of the
   Hall extension hyperalgebra.
2. Record the private-witness motivic congruences (3.5) as `proved/agent`,
   explicitly marked an equivalent-strength normal form rather than an OP
   proof.
3. Record the exact lift obstruction: both the A3 fork and the `x^3`
   lollipop have `Phi_Q-Phi_S=L z^3(1+z)`.
4. Record that standard motivic Hall structures do not furnish the missing
   `L=0` identity: stack Hall coefficients invert `L` through `[GL_n]`, and
   the unlocalized split coproduct has the nonzero residue
   `[G_m]=-1 mod L` on the mandatory A3 mixed quotient.
5. Keep OP and weak OP open.  Divisibility (7.4) is target-equivalent unless
   an independent geometric or Hall cancellation proves it.
