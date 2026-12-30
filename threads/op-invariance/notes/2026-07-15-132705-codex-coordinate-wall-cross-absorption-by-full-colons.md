Date: 2026-07-15T13:27:05+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: weak-op-rank-free-full-hulls
Related strands: auslander-coordinates, common-core-tilting, matrix-image-closure

# Coordinate wall closures commute by full-colon absorption

## Outcome

Over the current algebraically closed proof-side field, the two transported
coordinate wall closures

```text
c(R)=Fac(Inj B union R) intersect Omega,
d(R)=tau(Sub(Proj B union tau^-R)-Proj B)
```

satisfy the universal cross-absorption laws

```text
cR=R  implies  c(dR)=dR,
dR=R  implies  d(cR)=cR.                                (0.1)
```

Consequently `cd=dc=j`, the least common closure above `c` and `d`.

The mechanism is genuinely collective.  After passing to the costable
Auslander algebra, `c` and `d` are primitive-idempotent supports of two full
ideal colons.  Closed coordinate walls are fixed by the **full** colons, not
only their supports.  Elementary cross-colon absorption then survives the
return to coordinate ideals because the first opposite closure is already a
fixed point on its own side.

This proves the coordinate-commutation conjecture, but it does not prove the
paired common-core interval balance, weak OP, or graded OP.  In particular it
does not construct a pointwise Q/S bijection.  The OP-equivalent closure
language remains useful here because the costable algebra exposes an ideal
operation not visible in the original formulation.

## 1. One costable algebra carries both closures

Let `B=mod A`, with `A` basic, representation-finite, and finite-dimensional
over an algebraically closed field.  Choose a basic additive generator `G`
and use the ledger convention

```text
Gamma=End_A(G)^op,
e_X Gamma e_Y=Hom_A(X,Y).
```

Let `p` and `i` be the sums of the primitive idempotents indexed by the
ambient projectives and injectives.  Put

```text
H=Gamma/Gamma i Gamma,
Omega=ind B-Inj B.
```

Thus `H` is the basic algebra of the costable category.  For
`R subset Omega`, write

```text
J_R=H e_R H.
```

Let `a` be the image of `p` in `H`.  Let `I_np` be the set of injective
indecomposables which are nonprojective, and put

```text
b=sum_(I in I_np) e_(tau I) in H.
```

The projective-injective summands vanish before this definition, so every
displayed `tau I` is defined.  Set

```text
A_0=H a H,                 B_0=H b H,
L(J)=(J :_l A_0),          D(J)=(J :_r B_0).             (1.1)
```

Both boundary ideals are idempotent.  The full direct-sum trace and joint-
kernel tests give

```text
c(R)=supp_idem L(J_R),
d(R)=supp_idem D(J_R).                                  (1.2)
```

Here `supp_idem K={X in Omega:e_X in K}`.  For completeness, the first
identity follows blockwise from

```text
e_X in L(J_R)
 iff a H e_X subset H e_R H
 iff a H e_X=a H e_R H e_X
 iff X in Fac(Inj B union R).                           (1.3)
```

The last equivalence uses evaluation from arbitrary finite sums of the
projective generator.  Dually,

```text
e_X in D(J_R)
 iff e_X H b=e_X H e_R H b.                             (1.4)
```

Under the stable--costable equivalence

```text
tau:B/[Proj B] -> B/[Inj B],
```

(1.4) is the joint-kernel criterion for
`tau^-X in Sub(Proj B union tau^-R)`.  This proves the second identity with
the whole matrix-image condition retained.

## 2. Closed coordinates are full-colon fixed

The load-bearing strengthening of (1.2) is

```text
c(R)=R  iff  L(J_R)=J_R,
d(R)=R  iff  D(J_R)=J_R.                                (2.1)
```

This is not formal from primitive support: a nonzero radical ideal need not
contain an idempotent.  It is exactly where the Auslander socle theorem enters.

For the first equivalence, put

```text
C=Inj B union R,
I_C=Gamma e_C Gamma.
```

Since `Gamma i Gamma subset I_C`, quotienting by `Gamma i Gamma` sends
`I_C` to `J_R`.  It also commutes with the relevant colon:

```text
(I_C :_l Gamma p Gamma)/(Gamma i Gamma)
   =(J_R :_l H a H).                                    (2.2)
```

Indeed, the preimage of the right side consists exactly of those `x` with
`Gamma p Gamma x subset I_C`; the killed ideal already lies in `I_C`.
The audited full-colon criterion of
`2026-07-12-0010-boundary-colon-tor-obstruction.md`, based on the corrected
Auslander coordinate-socle theorem, says

```text
C quotient-closed
 iff (I_C :_l Gamma p Gamma)=I_C.                       (2.3)
```

Equations (2.2)--(2.3) prove the first line of (2.1).

For the second line, first work in

```text
H_s=Gamma/Gamma p Gamma.
```

The coordinate ideal for `Proj B union tau^-R` descends to
`H_s e_(tau^-R) H_s`.  The right-colon half of the same full-colon theorem
says that this ideal is fixed by colon with the image of `Gamma i Gamma`
exactly when the projective wall is submodule-closed.  The equivalence `tau`
identifies the basic stable and costable category algebras by

```text
e_X |-> e_(tau X).
```

It sends `e_(tau^-R)` to `e_R` and the surviving injective boundary to `b`.
Thus it transports that right colon to `D` in (1.1), proving the second line
of (2.1).  This also checks the handedness: quotient closure uses the left
colon by the projective boundary, while transported submodule closure uses
the right colon by `b`.

The algebraically closed hypothesis is inherited only from the full-colon
fixedness theorem.  The support identities (1.2) and the absorption argument
below are field-independent.  Extending (2.1) beyond that scope would extend
the commutation theorem verbatim.

## 3. Full-colon cross absorption

We use the following elementary ring lemma.

### Lemma 3.1

Let `U,V` be idempotent two-sided ideals of a ring and define

```text
lambda(J)=(J :_l U),          rho(J)=(J :_r V).
```

Then

```text
lambda(J)=J  implies  lambda(rho(J))=rho(J),
rho(J)=J     implies  rho(lambda(J))=lambda(J).         (3.1)
```

### Proof

Assume `lambda(J)=J`.  If `x in lambda(rho(J))`, then

```text
U x V subset J.
```

For every `y in xV`, this says `Uy subset J`, hence
`y in lambda(J)=J`.  Therefore `xV subset J`, so `x in rho(J)`.  The reverse
inclusion follows from extensivity of `lambda`.  The other assertion is the
left-right dual.  QED

This is the direct two-step form of the cross-colon absorption theorem in
`2026-07-12-0010-boundary-colon-tor-obstruction.md`; no cyclic symmetry of
the two boundary ideals is used.

## 4. Returning from full ideals to coordinate walls

Assume `c(R)=R` and put

```text
S=d(R)=supp_idem D(J_R).                                (4.1)
```

By (2.1), `L(J_R)=J_R`.  Since `d` is a closure operator, `d(S)=S`, so
again by (2.1),

```text
D(J_S)=J_S.                                             (4.2)
```

Now `R subset S`, hence `J_R subset J_S`.  Monotonicity of `D` and (4.2)
give

```text
D(J_R) subset D(J_S)=J_S.                               (4.3)
```

Conversely, every `e_s` with `s in S` lies in the two-sided ideal `D(J_R)`
by (4.1).  Therefore the coordinate ideal generated by those idempotents
satisfies

```text
J_S subset D(J_R).                                      (4.4)
```

Thus

```text
D(J_R)=J_S.                                             (4.5)
```

Lemma 3.1 and `L(J_R)=J_R` now give

```text
L(J_S)=L(D(J_R))=D(J_R)=J_S.
```

By (2.1), `c(S)=S`.  With (4.1), this is

```text
c(dR)=dR.
```

The left-right dual argument starts from a `d`-fixed coordinate, first
identifies `L(J_R)` with the coordinate ideal `J_(cR)`, and obtains

```text
d(cR)=cR.
```

This proves (0.1).

For two closure operators, the two cross-absorption laws imply that `cd` and
`dc` have the same fixed points `Fix(c) intersect Fix(d)` and are both the
least common closure `j`.  Hence

```text
cd=dc=j.                                                (4.6)
```

## 5. Adversarial scope audit

1. The proof uses arbitrary matrix traces and joint kernels through
   (1.3)--(1.4); it does not replace them by indecomposable-source tests.
2. Primitive support alone is insufficient.  The full-colon fixedness (2.1)
   is essential and is the only algebraically closed input.
3. Projective-injective objects are removed before applying `tau`; the
   transported right boundary is precisely `b=sum e_(tau I_np)`.
4. No singleton coordinate induction is asserted.  The opposite closure is
   absorbed only after its entire full ideal has been formed.
5. Commutation canonically produces the least common coordinate core but
   does not compare the two predecessor intervals below that core.  The
   common-core interval balance and weak/graded OP remain open.
6. The maximal-core tilting bridge may therefore use a canonical one-step
   common closure, but the separate interval-poset obstruction in
   `2026-07-15-125855-codex-maximal-core-tilting-degeneracy-and-loop-interval-poset-obstruction.md`
   remains unchanged.

## Proposed ledger changes

- Upgrade universal coordinate wall cross-absorption and commutation from
  `verified-computationally/open` to `proved/agent` over the current
  algebraically closed proof-side field: `cR=R => c(dR)=dR`, dually, and
  therefore `cd=dc=j`.
- Record the mechanism: both closures are supports of left/right full colons
  on the costable Auslander algebra; the Auslander socle theorem upgrades
  coordinate fixedness to full-colon fixedness, elementary cross-colon
  absorption applies, and opposite fixedness forces the absorbed full ideal
  back to the coordinate ideal of the cross-closure.
- Keep common-core interval balance, weak OP, and graded OP open.  Explicitly
  state that commutation canonically identifies the least common core but
  supplies neither a pointwise Q/S bijection nor equality of predecessor
  intervals.
