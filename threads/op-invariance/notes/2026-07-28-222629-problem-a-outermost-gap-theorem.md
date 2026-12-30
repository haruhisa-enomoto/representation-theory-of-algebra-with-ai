# Problem A for the outermost gap `B={L-2}`

Date: 2026-07-28T22:26:29+09:00
Agent: Codex
Type: proof
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

## 1. Statement

For every `L>=4`, every door `U subseteq {1,...,L-1}`, and every `s`,

```text
N_(L,{L-2})(U,s)=N_(L,{L-2})(rho(U),s),
rho(j)=L-j.
```

Thus exact Problem A holds for the outermost single gap.  The case `L=3`
coincides with `B={1}` and is already covered by claim 39.

## 2. The complete ladder analysis

Put `t=L-1`.  For the gap `d=L-2`, the only valid internal arrows are

```text
L-2 -> 0,       0 -> t,       t -> 1.
```

Reverse ladder propagation therefore has the chain

```text
1 -> t -> 0 -> L-2.
```

The mesh subtraction at the second step from source `1` is load-bearing.
If `0,1,t` are all occupied, the apparent path

```text
1 -> t -> 0
```

is the mesh composite at `1` and is cancelled.  If `0` is absent, it cannot
ground the source anyway.  Consequently the exact source data are:

- source `1` never reaches the foot, and its shadow is `{1}` together with
  `t` when `t` is occupied;
- source `t` reaches the foot exactly when `0` is occupied, and otherwise
  has shadow `{t}`;
- every source in

  ```text
  I={2,...,L-2}
  ```

  has its singleton shadow and never reaches the foot.

There are no further layers.  This analysis uses the exact recurrence and
has no iteration cutoff.

## 3. The door polynomial

Let

```text
H_U(x)=sum_s N_(L,{L-2})(U,s)x^s,
a=[1 in U],       b=[t in U],       r=|U cap I|.
```

Every occupied isolated position in `I` must itself belong to `U`, so these
positions contribute `(1+x)^r`.

It remains to sum over occupancies of `{0,1,t}`.  If `t` is absent, the foot
is free and `1` may be occupied exactly when `a=1`, giving

```text
(1+x)(1+a x).
```

If `t` is present, then `t` is valid exactly when either the foot is present
or `b=1`; and `1`, when present, is valid exactly when `a=1` or `b=1`.
Thus the boundary factor is

```text
F_(a,b)(x)
 = (1+x)(1+a x)
   + x * (if b then 1+x else x) * (1+(a or b)x).
```

Explicitly,

```text
F_(0,0)=1+x+x^2,
F_(1,0)=F_(0,1)=1+2x+2x^2+x^3,
F_(1,1)=(1+x)^3.
```

Hence

```text
H_U(x)=(1+x)^r F_(a,b)(x).
```

Reflection preserves `I` and `r`, and exchanges `a` with `b`.  The displayed
table has `F_(a,b)=F_(b,a)`, so `H_U=H_(rho U)` coefficientwise.  This proves
the theorem.

## Canonical implications

- Exact Problem A is proved for the moving infinite family
  `B={L-2}`, in addition to `B=empty` and `B={1}`.
- The mechanism is a three-vertex mesh cancellation plus an explicit
  symmetric boundary factor; it does not address general inner or multi-gap
  sets.
