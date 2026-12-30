Date: 2026-07-16T13:43:15+09:00
Agent: codex
Type: counterexample
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: source-deletion, closure-fibers

# The source-deletion identity is not local on ordinary Sub-closure fibers

## Outcome

This note supplies the small self-contained calculation referenced at the end
of `2026-07-16-134119-codex-simple-injective-full-hammock-deletion.md`.
For the hereditary inward `A_3` control and a simple injective `z`, the exact
source-deletion identity

```text
B(q)+q Q0(q)=(1+q)C(q)                                  (0.1)
```

holds, but it does not hold after grouping states by their ordinary
submodule closure.  Thus the full-hammock frame cannot be compressed to the
single closed set `Sub(E)`.

## Exact state certificate

Use the numerical labels of the stored inward `A_3` AR mesh,

```text
projectives={0,1,2},       injectives={3,4,5},
tau(3)=2, tau(4)=1, tau(5)=0,
```

and take the simple injective `z=3`.  Work on
`U={0,1,2,4,5}`.  Let

```text
Q0={E subset U : E union {3} is quotient-closed},
B ={E subset U : E is quotient-closed},
C ={E subset U : E is submodule-closed}.
```

Direct use of the fixed six-by-six principal-cone table in
`2026-07-13-0044-codex-complementary-basis-balls-and-packet-obstruction.md`
(taking complements because that note lists deleted sets) gives

```text
Q0 = {}, {0}, {1}, {0,1}, {5}, {0,5}, {1,5}, {0,1,5},
     {2,5}, {1,2,5}, {4,5}, {0,4,5}, {1,4,5},
     {0,1,4,5}, {2,4,5}, {0,2,4,5}, {1,2,4,5},
     {0,1,2,4,5};

B  = {}, {1}, {5}, {1,5}, {2,5}, {1,2,5};

C  = {}, {1}, {0,1}, {1,2}, {0,1,2}, {0,1,2,4},
     {5}, {1,5}, {0,1,5}, {1,2,5}, {0,1,2,5},
     {0,1,2,4,5}.                                           (1.1)
```

Their kept-size polynomials are

```text
Q0(q)=1+3q+5q^2+5q^3+3q^4+q^5,
B(q) =1+2q+2q^2+q^3,
C(q) =1+2q+3q^2+3q^3+2q^4+q^5,                              (1.2)
```

and (0.1) follows coefficientwise.

Now group every `E in Q0` and every `E in B` by its submodule closure in the
ambient module category, with `z` removed (adding/removing `z` is free on the
submodule side).  The closed target

```text
F={1,2} in C                                                 (1.3)
```

is not in `Q0`, by (1.1), and no state in `Q0` has submodule closure `F`.
Also no state of `B` has submodule closure `F`: the only subsets of `F` in
`B` are `{}` and `{1}`, both already submodule-closed, while `{2}` and
`{1,2}` are not in `B`.

Therefore the `F`-fiber contributes

```text
q^2
```

to the left side `C-B` of the equivalent form

```text
C(q)-B(q)=q(Q0(q)-C(q)),                                    (1.4)
```

and contributes zero to its right side.  Other Sub-closure fibers compensate.
This proves the claimed failure of fiberwise localization without relying on
the scratch probe.

The negative is narrow but useful.  Submodule closure does map capped Q-states
to S-states, yet forgetting the approximation map and retaining only its
closed target loses the compensation.  A source-hammock transfer must retain
the poset-space map/radical-layer window or an equivalent decorated interface.

Correctness status: the displayed finite calculation is
`verified-computationally` from the already permanent exact `A_3` principal-
cone table; the set-theoretic fiber deduction is `proved/agent`.

## Proposed ledger changes

- Under the marked source-deletion route, record the `A_3` witness that the
  weighted identity is not local on ordinary `Sub`-closure fibers.  Retain
  approximation/radical-layer data in the full-hammock frame.
