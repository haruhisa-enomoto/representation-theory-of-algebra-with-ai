# Problem A on the first branching single-gap strip

Date: 2026-07-28T22:49:22+09:00
Agent: Codex
Type: proof
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

## 1. Statement

For every `d>=2`, exact Problem A holds at

```text
L=2d+2,             B={d}.
```

Together with
`2026-07-28-223951-problem-a-nonbranching-single-gap-theorem.md`, this proves
the single-gap identity whenever

```text
L<=2d+2.
```

This is the first genuinely branching strip: the two possible predecessors
of a target differ by `2d+1`, and at `L=2d+2` exactly one target has both.

## 2. The unique branching geometry

Put

```text
a=1,             m=d+1,             t=2d+1.
```

The nonprojective vertices have the following cyclic order in the
reverse-propagation direction:

```text
a, m, t, l_d, h_d, l_(d-1), h_(d-1), ..., l_2, h_2,
l_k=k,            h_k=d+k,
```

with the last vertex followed again by `a`.  There is one additional branch

```text
m -> 0 -> l_d
```

through the projective foot.  Equivalently, `m` has the two
reverse-propagation successors `0,t`; every other vertex has one successor
on the displayed nonprojective cycle.

Exact mesh subtraction gives the following complete source conditions.

- For every source other than `a,m`, the run has only its source and,
  when occupied, its next cyclic vertex.  It never grounds.
- Source `m` grounds exactly when the foot is occupied.  If the foot is
  absent, its only possible additional shadow vertex is `t`, and the
  apparent continuation from `t` to `l_d` is mesh-cancelled.
- Source `a` first reaches `m`.  At the next layer the contribution at the
  foot is mesh-cancelled, while the contribution at `t` survives when `t`
  is occupied.  The following contribution at `l_d` is then
  mesh-cancelled.

Thus, writing `e_v` for occupancy and `u_v=[v in U]`, the source conditions
are

```text
x notin {a,m}:
  e_x=1 and u_x=0  =>  e_(succ x)=1 and u_(succ x)=1;

m:
  e_m=1 and u_m=0  =>  e_0=1 or (e_t=1 and u_t=1);

a:
  e_a=1 and u_a=0  =>
      e_m=1 and (u_m=1 or (e_t=1 and u_t=1)).
```

These statements use the exact recurrence.  In particular, no iteration cap
enters the proof.

## 3. The generic cyclic factor

For a cyclic binary word `w`, let

```text
o(w)=#ones in w,
z(w)=# cyclic occurrences 01,
P(w;x)=(1+x)^(o(w)-z(w)) (1+x+x^2)^z(w).
```

Consider the generic cyclic condition

```text
e_i=1 and u_i=0  =>  e_(i+1)=1 and u_(i+1)=1
```

at every vertex.  Each cyclic `01` is a disjoint two-cell block with allowed
occupancies `00,01,11`, hence factor `1+x+x^2`.  Every door-one cell not
preceded by zero is independent, hence factor `1+x`; every remaining zero
cell is forced empty.  Therefore `P(w;x)` is exactly the generic occupancy
polynomial.

Write the actual cyclic door word as

```text
w=(u_a,u_m,u_t,u_(l_d),u_(h_d),...,u_(l_2),u_(h_2)).
```

If `u_m=1`, the two exceptional source conditions reduce to the generic
ones, while the projective foot is free.  Hence

```text
H_U(x)=(1+x)P(w;x).
```

## 4. The correction when the middle is not a door

Suppose `u_m=0`, and let `w minus m` be the cyclic word obtained by deleting
the middle entry `u_m`, so that `u_a` and `u_t` become adjacent.  Then

```text
H_U(x)
 =(1+x)P(w;x)
  +x^2 P(w minus m;x)/(1+x)^(u_a u_t).          (*)
```

To prove the correction, compare with the generic configurations.  Every
additional actual configuration is of exactly one of the following two
types.

1. The generic condition fails at `a`.  Then

   ```text
   u_a=0, e_a=e_m=1, u_t=e_t=1,
   ```

   and the foot is free.

2. The generic condition fails at `m`.  Then

   ```text
   e_m=e_0=1, e_t u_t=0,
   ```

   and `e_a=0` unless `u_a=1`.

All conditions from `t` around the rest of the cycle to `a` remain generic.
Factor out `x^2`.  A four-case check on `(u_a,u_t)` identifies the remaining
sum with the contracted generic polynomial:

- `00`: only type 2 occurs, and the contracted rule forces `a` empty;
- `01`: type 2 supplies contracted occupancy `00`, while type 1 and the
  free foot supply `01,11`;
- `10`: only type 2 occurs, with the independent occupancy allowed at the
  door `a`;
- `11`: only type 2 occurs with `t` empty, whereas the contracted generic
  count also makes `t` independent, producing the removable factor `1+x`.

This proves `(*)`.  In the last case the quotient is a polynomial: the
adjacent `11` in `w minus m` supplies at least one factor `1+x`.

## 5. Reflection

Reflection fixes `m`, exchanges `a` and `t`, and reverses the remaining
tail.  Thus the reflected cyclic word is a cyclic rotation of `reverse(w)`,
and after deleting `m` it is a cyclic rotation of `reverse(w minus m)`.

Both `o` and the cyclic transition number `z` are invariant under reversal:
in a cyclic binary word, `#01=#10`.  Hence both occurrences of `P` in `(*)`
are reflection-invariant, and so is the exponent `u_a u_t`.  Therefore

```text
H_U(x)=H_(rho(U))(x)
```

coefficientwise, proving exact Problem A on the whole strip.

## Canonical implications

- Claim 41 strengthens to every single gap with `L<=2d+2`: the full
  nonbranching range and the first branching strip.
- After claim 39 (`d=1`), the unresolved single-gap range is exactly
  `d>=2` and `L>=2d+3`.
- The first branch does not require a large automaton: its correction is a
  second reflection-invariant cyclic transition product.
