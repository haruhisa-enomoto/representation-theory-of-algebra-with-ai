Date: 2026-07-14T15:55:39+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry; affine wall current

# Independent audit of the affine fifth wave: the weights pass, but `tau(Q)` is exterior and the wall boundary is not yet global

## 1. Verdict

The endpoint combinatorics in
`2026-07-14-152734-codex-affine-return-cap-and-double-wall-cech-current.md`,
read through the two wall-birth corrections, and in the 15:35 and 15:40
notes passes an independent factor-ladder and weight audit:

```text
projective Q:     kappa_Q(P0)=kappa_S(R0)=1;
nonprojective Q:  G^-(P0)=empty<A<AU<AUZ,
                  kappa_Q(P0)=1/6;
terminal wall:    kappa_S(R0)=1;
relative current: 1-1/6=5/6.
```

The eight relative weights, including the load-bearing change
`w(AU):+1/6 -> -1/6`, are correct.

Two corrections are required.

1. The 15:36 correction is itself false: if `Q` is nonprojective, then
   `tau(Q)` is outside the complete seven-vertex contact.  In particular
   `tau(Q)=Z` is impossible.
2. The formula called `partial W_BZ` in the 15:27 note is an exact scalar
   augmentation after freely adjoining a two-term generator, but no proved
   sigma/contact differential has yet supplied that boundary.  The lower
   literal Cech complex is genuine; the cross-support endpoint relation is
   not yet a global occurrence-chain boundary.

Neither correction changes the terminal families, the local weights, or
the scalar `5/6` discriminator.

## 2. Role-map audit

On

```text
E={A,U,B,X,Z,Y,Q}
```

the eleven-arrow table is

```text
A->U;
U->B,Z,Y;
B,Z->X;
X->U;
Y->A,X,Q;
Q->U.
```

For the clean wall,

```text
phi_B=(A B)(X Y)(Z Q),       phi_B(U)=U
```

pairs the arrows under reversal as

```text
A->U <-> U->B,       B->X <-> Y->A,
U->Z <-> Q->U,       Z->X <-> Y->Q,
X->U <-> U->Y,       Y->X <-> Y->X.
```

It also reverses each displayed translate

```text
tau(B)=A, tau(X)=U, tau(Z)=X, tau(U)=Y, tau(Y)=Q.
```

Thus the clean induced-contact anti-involution is correct at the exact
scope stated in the 15:31:42 correction: induced arrows, displayed
translates, and the distinguished wall, not arbitrary exterior or
simultaneous-wall data.

For the returned wall, the role map

```text
(A,U,B,X,Z) -> (Z,U,X,Y,Q)
```

sends the six strict arrows to the consecutive sigma window
`delta_1,...,delta_6`; the unpaired induced arrow is exactly
`delta_0=Z->X`.  The argument preventing a seven-vertex extension is also
correct: translate reversal would force the image of `Y` to be `X`, already
the image of `B`.  Hence the capped zipper and the necessity of its cap
pass.  The cap is inert for the displayed feasible chain but remains a
decoration.

The W0/W2 corrections at 15:31:42 and 15:33:17 also pass.  The replicate
substitution transports the arrow/cap template; the nonempty terminal
factor family is independently born at the injective wall.  It is not the
transport of a nonempty intermediate good family.

## 3. Independent factor-family audit

Put

```text
P0={A,Q,U,X,Z}.
```

Its induced arrows and relevant internal translates are exactly

```text
A->U, Q->U, U->Z, Z->X, X->U,
tau(X)=U, tau(Z)=X, tau(U)=Y outside P0.              (3.1)
```

If `Q` is projective, the only projectives in `P0` are `A,Q`.  Every good
set avoiding `X` is a rooted subset of

```text
A,Q -> U -> Z.
```

No good set contains `X`: without `Z` its first ladder layer is zero;
with `Z` but without `U` the next layer is zero; with `U,Z` its ladder has

```text
X, Z, (U-tau(X))_+=0.
```

Therefore the complete family is exactly

```text
G^+={empty; A,Q; AQ,AU,QU; AQU,AUZ,QUZ; AQUZ}.       (3.2)
```

Under `phi_B`, (3.1)--(3.2), including the two projective markers, becomes
the established opposite factor mesh on

```text
R0={B,Z,U,Y,Q}
```

with injective roots `B,Z`.  Its family is exactly

```text
empty; B,Z; BZ,BU,ZU; BUZ,BUQ,ZUQ; BUZQ.             (3.3)
```

Thus the conditional projective-`Q` endpoint family isomorphism passes in
both W0 and, after the separately checked terminal role substitution, W2.
This is an endpoint statement, not through-wall transport of goodness.

If `Q` is nonprojective, no subset containing `Q` is good because `Q` has
no internal predecessor in (3.1).  The same `X` audit leaves exactly

```text
G^-={empty,A,AU,AUZ}.                                (3.4)
```

This proves (3.4) without any assumption on the value of `tau(Q)` beyond
its being exterior, proved below.

The availability counts in (3.3) are

```text
B,Z:       (e,r)=(1,2);
BZ:        (2,1);
BU,ZU:     (2,2);
BUZ,BUQ,ZUQ: (3,1),
```

so its eight nonzero weights are

```text
-1/6,-1/6,+1/6,-1/6,-1/6,+1/2,+1/2,+1/2,
```

and sum to one.  In (3.4), only `AU` has a nonzero weight, namely `+1/6`.
Consequently the relative table is exactly

```text
A    -1/6,   Q    -1/6,   AQ   +1/6,
AU   -1/3,   QU   -1/6,   AQU  +1/2,
AUZ  +1/2,   QUZ  +1/2,                            (3.5)
```

with total `5/6`.  The role map sends these labels respectively to

```text
B,Z,BZ,BU,ZU,BUZ,BUQ,ZUQ.
```

Thus the local-weight and eight-label claims of the 15:40 note pass
exactly as a relative weight-function identity on the two endpoint
supports.

## 4. Controlling correction: `tau(Q)` is exterior

The note
`2026-07-14-153645-codex-nonprojective-q-translate-scope-correction.md`
allows

```text
tau(Q)=Z.                                            (4.1)
```

This overlooks translation incidence at the already displayed arrow

```text
Y->Q.                                                (4.2)
```

If `Q` is nonprojective, sigma is defined on (4.2) and gives the arrow

```text
sigma(Y->Q)=tau(Q)->Y.                               (4.3)
```

Injectivity of `tau`, using the five displayed translate values, excludes
the internal values `A,U,X,Y,Q`.  The only remaining vertices of `E` are
`B,Z`.  If `tau(Q)=B` or `Z`, (4.3) would be respectively `B->Y` or
`Z->Y`.  Both are absent from the proved complete induced-arrow table on
`E`.  Hence

```text
Q nonprojective  ==>  tau(Q) outside E,
                         in particular outside P0.   (4.4)
```

The original exterior conclusion in the 15:35 note was therefore correct,
but its stated justification was not: the forced arrow is
`tau(Q)->Y`, not `tau(Q)->Q`.  The 15:36 note and the sentence in the 15:40
note that `tau(Q)=Z` remains allowed are superseded by (4.4).

## 5. Chain-level scope correction

The literal lower-root calculation is genuine:

```text
kappa({B})+kappa({Z})+kappa({BZ})
 =-1/6-1/6+1/6=-1/6.                                (5.1)
```

Likewise the two literal principal charts and their intersection have
weights `5/6,5/6,1/2`, so their union has weight `7/6`.  These are actual
cells of one terminal support, and the ordinary chart-Cech complex is
exact.

However, the declaration in the 15:27 note

```text
partial W_BZ=s_B+s_Z-q_0+Lambda_BZ                  (5.2)
```

does not follow from that literal Cech complex.  The cells `q_0,s_B,s_Z`
belong to different decorated support occurrences; they are not multiple
chart copies of one actual cell.  Freely adjoining a generator `W_BZ` with
the declared boundary makes a two-term complex by definition, and applying
the curvature weight gives the valid arithmetic

```text
1/6=1/6+1/6-1/6.                                    (5.3)
```

But calling `W_BZ` the actual double-wall occurrence does not prove that
the global sigma/contact differential has boundary (5.2).  The
support-uniform literal-chart Cech theorem in the 15:31 synthesis proves
exactness only within a literal cover; it does not supply this additional
cross-support incidence.

The same distinction controls the notation `Omega_npQ`.  The expression

```text
(I_B-s_B)+(I_Z-s_Z)-I_BZ                             (5.4)
```

and the single-support relative table (3.5) have the same augmentation
`5/6`.  They become the same occurrence-chain class only after using (5.2).
Without a proved wall/contact differential, (3.5) is an exact endpoint
relative weight table, not yet a proof that the two decorated expressions
are homologous.  In particular the 15:40 phrase “cell-level form of
`Omega_npQ`” must be read at the weight-function/role-label level, or
conditionally on the missing root-birth differential.

## 6. Correct closed/open boundary

```text
CLOSED:
  clean induced-contact anti-involution at its stated scope;
  returned six-arrow capped zipper and no-extension theorem;
  terminal W0/W2 feasible families checked independently at the walls;
  projective-Q endpoint family isomorphism;
  nonprojective-Q chain and kappa=1/6;
  R0 family, all eight weights, and the endpoint relative 5/6 table;
  literal lower-root and principal-chart Cech arithmetic;
  tau(Q) is exterior when Q is nonprojective.

OPEN:
  a genuine wall/root-birth differential whose boundary is (5.2);
  identification of the two 5/6 representatives as a global
    occurrence-chain class;
  sigma pairing of the resulting nonprojective-Q relative current;
  exterior contacts and global occurrence-to-support assembly;
  universal corank five.
```

## Proposed ledger changes

- Consolidate the projective/nonprojective-`Q` endpoint theorem and the
  eight-cell weights as proved, but supersede the 15:36 allowance
  `tau(Q)=Z` by the exterior theorem (4.4).
- Retain the lower compound Cech calculation and endpoint equation as exact
  weighted bookkeeping.  Do not record (5.2) as a boundary in the global
  sigma/contact complex until that differential is constructed.
- Record that the eight-cell relative table and (5.4) have equal
  augmentation but are not yet proved to be the same decorated
  occurrence-chain class.
