# Problem A for every outer-half single gap

Date: 2026-07-28T22:33:18+09:00
Agent: Codex
Type: proof
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

## 1. Statement

Let `L>=4` and

```text
ceil(L/2) <= d <= L-2.
```

Then, for every door `U subseteq {1,...,L-1}` and every `s`,

```text
N_(L,{d})(U,s)=N_(L,{d})(rho(U),s),
rho(j)=L-j.
```

Thus exact Problem A holds for every single gap in the outer half of the
chain.  This strictly extends the outermost-gap theorem in
`2026-07-28-222629-problem-a-outermost-gap-theorem.md`.

## 2. The active path

Put

```text
c=L-d,             2 <= c <= floor(L/2),
l_k=k,             h_k=d+k              (0 <= k <= c-1).
```

For `B={d}`, the complete list of internal arrows is

```text
h_k -> l_k         (0 <= k <= c-1),
l_k -> h_(k+1)     (0 <= k <= c-2).
```

Hence reverse ladder propagation among the nonprojective sources can only
follow

```text
l_(c-1) -> h_(c-1) -> l_(c-2) -> h_(c-2) -> ...
          -> l_1 -> h_1 -> l_0,
```

where `l_0=0` is the projective foot.  Write the nonprojective part of this
path as

```text
v_0,v_1,...,v_(m-1),       m=2c-2,
```

and put `v_m=l_0`.

The remaining nonprojective vertices form the interval

```text
J={c,c+1,...,d}.
```

Every vertex of `J` has singleton shadow and never reaches the foot.
Indeed, the vertices `c,...,d-1` are incident with no internal arrow, while
`h_0=d` has the outgoing arrow `h_0 -> l_0` but no incoming arrow, so reverse
propagation from `h_0` cannot move.

## 3. Exact mesh cancellation

For every `0<=r<m-1`, one has

```text
v_r=v_(r+2)+1.
```

Suppose a run starts at an occupied `v_r`.  Its only possible first move is
to `v_(r+1)`, and this move occurs exactly when `v_(r+1)` is occupied.  If
`v_(r+2)` is also occupied, the only apparent contribution at the following
layer is cancelled exactly by the mesh subtraction:

```text
tau(v_r)=v_(r+2),
N^-(v_r) cap D != empty
```

because the occupied predecessor `v_(r+1)` lies in `N^-(v_r)`.  The positive
part is therefore zero.  If `v_(r+2)` is absent, there is no coordinate there
in the first place.  Thus no run travels more than one edge of the active
path.

Consequently:

- for `r<m-1`, the source `v_r` has shadow `{v_r}`, together with
  `v_(r+1)` exactly when the latter is occupied, and it never grounds;
- the last source `v_(m-1)=h_1` grounds exactly when the foot `v_m=0` is
  occupied, and otherwise has singleton shadow.

This is the exact uncapped recurrence; there are no later nonzero layers.

## 4. Closed door polynomial

Let

```text
H_U(x)=sum_s N_(L,{d})(U,s)x^s.
```

On the active path put

```text
u_r=[v_r in U]       (0 <= r<m),
u_m=1
```

with `u_m` a virtual terminal door at the projective foot, and let `e_r`
denote occupancy of `v_r`, including the foot `v_m`.  The cancellation
analysis says precisely that, for each `r<m`,

```text
e_r=1 and u_r=0  =>  e_(r+1)=1 and u_(r+1)=1.
```

This condition factors along the extended binary word
`u_0...u_(m-1)1`.  A door-one cell preceded by a zero forms a two-cell block:
the allowed occupancies are `00,01,11`, with polynomial `1+x+x^2`.
Every other door-one cell has the independent occupancy polynomial `1+x`;
every remaining zero cell is forced unoccupied.

Define

```text
o=|{r : 0<=r<=m and u_r=1}|=|U cap {v_0,...,v_(m-1)}|+1,
z=#{r : 0<=r<m and (u_r,u_(r+1))=(0,1)},
r_J=|U cap J|.
```

The singleton-shadow vertices in `J` contribute `(1+x)^(r_J)`, so the full
polynomial is

```text
H_U(x)
  =(1+x)^(r_J+o-z) (1+x+x^2)^z.                 (*)
```

## 5. Reflection invariance

Reflection preserves `J` and reverses the active path:

```text
rho(J)=J,             rho(v_r)=v_(m-1-r).
```

It therefore preserves `r_J` and `o`.  For the nonterminal word
`u=u_0...u_(m-1)`,

```text
z(u)=#01(u)+[last(u)=0],
z(reverse(u))=#10(u)+[first(u)=0].
```

The elementary binary-word identity

```text
#01(u)-#10(u)=last(u)-first(u)
```

gives `z(u)=z(reverse(u))`.  All three exponents in `(*)` are consequently
reflection-invariant, and hence

```text
H_U(x)=H_(rho(U))(x).
```

Equality of coefficients proves the theorem.

## Canonical implications

- Claim 41 strengthens from the outermost gap `B={L-2}` to every
  outer-half single gap `B={d}` with `ceil(L/2)<=d<=L-2`.
- The remaining single-gap part of Problem A is confined to
  `2<=d<ceil(L/2)` outside the already proved `d=1` family.
- The proof is exact and cap-free; the mechanism is local mesh cancellation
  plus a terminally augmented binary transition statistic.
