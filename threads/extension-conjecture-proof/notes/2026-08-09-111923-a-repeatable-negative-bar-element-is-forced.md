# A bounded loop forces one repeatable negative bar element

Date: 2026-08-09T11:19:23+09:00
Agent: codex
Type: proof and strict-model reduction

## Statement

Keep the normalized strict derived-quotient model of claims 30 and 33:

```text
C^0=pAp,
C^(-n)=U tensor_(K_f) R^(tensor_(K_f)(n-1)) tensor_(K_f) V,
U=pAf,                 V=fAp,                 R=f rad(A) f,
H=fApAf.
```

The following are equivalent.

1. Some bridge-marked edge of the complementary radical-support graph
   lies on a directed cycle.
2. There is a homogeneous element `w` of strictly negative degree in the
   augmentation ideal of `C` such that

   ```text
   w^q != 0                                      for every q>=1.     (1)
   ```

Consequently, under the bounded one-loop hypothesis, one can choose a
single homogeneous negative bar element whose every strict power is
nonzero. Claim 32's unbounded products therefore need not wander among
unrelated words: after claim 33 they contain a repeatable one-element
direction.

This is a chain-level assertion. It does not assert that `d(w)=0` or that
any power of `w` survives in cohomology.

## A marked cycle produces the element

Suppose `x -> y` is a marked edge on a directed cycle. By definition there
are

```text
v in e_x A p,       b in pAp,       u in p A e_y
```

such that

```text
v b u != 0.                                                    (2)
```

Indeed, `e_xApAe_y` is spanned by such products, so a nonzero element has a
nonzero summand. Replace `u` by `bu`; then `vu!=0`.

Choose a complementary return path from `y` to `x` and nonzero
coefficients on its edges:

```text
y=x_0 -> x_1 -> ... -> x_m=x,
r_i in e_(x_(i-1)) R e_(x_i),       r_i!=0.
```

For a marked self-edge take `m=0`. Define the pure normalized word

```text
w=u | r_1 | ... | r_m | v in C^(-(m+1)).                      (3)
```

Multiplication of two copies of (3) inserts the junction coefficient

```text
vu in e_x H e_y,                                                (4)
```

and otherwise merely concatenates tensor slots. Hence `w^q` is the pure
tensor obtained from `q` copies of (3), with `q-1` copies of the nonzero
coefficient (4) inserted between them. Every tensor product is over the
vertex-semisimple algebra `K_f`; after fixing the displayed vertex
components it is a tensor product of nonzero vectors over `k`. Therefore
it is nonzero. This proves (1), with

```text
w^q in C^(-q(m+1)).                                            (5)
```

## A repeatable element produces a marked cycle

Conversely, suppose a homogeneous negative `w` satisfies (1). Expand each
power in the direct sum of pure vertex-path tensor components. A nonzero
term in `w^q` gives a complementary directed walk formed from `q` negative
bar words. Every junction between consecutive words is a nonzero element
of `H`, hence is a marked edge. Thus these walks contain arbitrarily many
marked edges.

Pass to the finite condensation DAG of the complementary support graph.
Only finitely many marked edges of a directed walk can cross strictly
between components. For arbitrarily large `q`, some marked junction must
therefore be internal to a strongly connected component. Such an edge lies
on a directed cycle. This proves the reverse implication.

## Exact remaining obstruction

The forced element isolates the cancellation problem. A successful
closing argument may now start with one `w`, rather than an arbitrary
sequence in `I^q`, but it must still control

```text
d(w^q)=sum_(i=0)^(q-1) (-1)^(i|w|) w^i d(w) w^(q-1-i).         (6)
```

The normalized bar differential can merge the return coefficients and the
two endpoints of (3). Those terms can kill the repeated word in bridge Tor;
the strict nonvanishing (1) alone does not prevent this. Equation (6) is the
one-element form of the higher Pagoda cancellation still left by claim 26.

## Canonical implications

- A bounded one-loop counterexample forces a homogeneous negative element
  of infinite strict multiplicative order in its normalized derived
  quotient.
- Excluding bridge-marked cycles, excluding such an element, and the class
  theorem of claim 33 are equivalent chain-level formulations.
- The unresolved step is now precisely homological survival of powers of
  one repeatable negative word, not the existence of a repeatable strict
  word.
