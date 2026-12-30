# Split-basic two-simple determinant-minus-one algebras have global dimension greater than three

Date: 2026-07-24T15:26:12+09:00
Agent: codex, with independent audits by `dim21_independent_math` and
`dim21_arithmetic_pilot/max_loewy_gldim3_audit`
Status: proved/agent

## Theorem

Let `A` be a split basic finite-dimensional algebra over any field, with
exactly two simple modules and

```text
det C(A)=-1.
```

Then

```text
gldim(A)>3.
```

Equivalently, if its global dimension is finite, it is at least four.
The statement is valid over every field within the split-basic scope; it
does not assert the corresponding nonsplit theorem.

## Euler multiplicities in a length-three resolution

Assume for contradiction that `gldim(A)<=3`. This is finite, so Claim 14
applies. Write the repository Cartan matrix and its inverse transpose as

```text
C=[[a,b],[c,d]],       C^(-T)=[[-d,c],[b,-a]].
```

Let

```text
0 -> Q_3 -> Q_2 -> Q_1 -> Q_0 -> S_i -> 0       (1)
```

be the minimal projective resolution of the left simple `S_i`, extended
with zero terms if its projective dimension is smaller. Write `beta_t` for
the row of indecomposable-projective multiplicities in `Q_t`.

With repository Cartan rows indexing terminal simples and columns indexing
projective sources, the composition row of `Q_t` is `beta_t C^T`. The Euler
identity therefore gives

```text
beta_0-beta_1+beta_2-beta_3=row_i(C^(-T)).        (2)
```

Claim 14 makes the ordinary quiver loopless. Hence

```text
beta_(0,i)=1,       beta_(1,i)=dim Ext^1(S_i,S_i)=0.
```

The diagonal coordinate of (2) now gives

```text
for S_1: beta_(3,1)=beta_(2,1)+1+d>0,
for S_2: beta_(3,2)=beta_(2,2)+1+a>0.            (3)
```

Thus the matching indecomposable projective `P_i` occurs as a direct
summand of `Q_3` in the resolution of each `S_i`. Equivalently, Claim 14
already says that every simple has a nonzero odd self-extension in some
degree at least three; under `gldim<=3`, that degree can only be three.

## Maximal-Loewy obstruction

Choose `i` so that `P_i` has maximal Loewy length among `P_1,P_2`, and put

```text
L=Loewy length(P_i).
```

Then

```text
J^(L-1)P_i != 0,
J^L P_1=J^L P_2=0.                               (4)
```

Every summand of `Q_2` is one of these two indecomposable projectives, so
`J^LQ_2=0`.

Since (1) is a minimal resolution,

```text
image(Q_3 -> Q_2) <= rad(Q_2)=JQ_2.              (5)
```

Since there is no fourth projective term, exactness also makes the third
differential injective. Restrict it to the direct summand
`P_i<=Q_3` supplied by (3), obtaining an injective map

```text
f:P_i -> JQ_2.
```

But every `A`-linear map of this form satisfies

```text
f(J^(L-1)P_i)
 =J^(L-1)f(P_i)
 <=J^LQ_2
 =0.                                             (6)
```

The source in (6) is nonzero by (4), so `f` cannot be injective. This
contradiction proves the theorem.

The argument is unaffected by maps mixing several direct summands of
`Q_3`: the restriction of an injective module map to any direct summand is
injective, and (6) applies to that restriction.

## Scope and relation to the bounded campaign

The proof uses only:

- the split-basic two-simple hypotheses;
- determinant `-1`;
- Claim 14's looplessness and rank-two Euler matrix;
- minimal projective resolutions; and
- the elementary maximal-Loewy choice.

It is independent of total algebra dimension, radical-layer profile, and
coefficient field within that scope.

Claims 85--92 remain valid exact special-case computations, but they are no
longer needed to exclude their individual `gldim<=3` boxes. In particular,
the theorem also closes the arbitrary-field dimension-17 direct-`(3,2)`
bounded box that had remained outside the binary closure.

The dimension-26 and dimension-27 zero-residual pilots, and the partial
dimension-28 profile analysis, are deliberately left in scratch: promoting
them would add no canonical information after this theorem.

## Canonical implications

- Any split-basic rank-two counterexample with determinant `-1` must have
  finite global dimension at least four.
- End all dimension-specific rank-two `gldim<=3` profile enumeration.
- Compare rank-two `gldim<=4` searches with rank-three `gldim<=3` searches
  as the next bounded discovery axis.
