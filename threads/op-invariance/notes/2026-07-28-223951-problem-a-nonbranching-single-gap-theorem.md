# Problem A for every nonbranching single gap

Date: 2026-07-28T22:39:51+09:00
Agent: Codex
Type: proof
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

## 1. Statement

Let `L>=4` and

```text
floor(L/2) <= d <= L-2.
```

Then exact Problem A holds for `B={d}`:

```text
N_(L,{d})(U,s)=N_(L,{d})(rho(U),s),
rho(j)=L-j
```

for every `U subseteq {1,...,L-1}` and every `s`.

Equivalently, this proves every single gap in the nonbranching range
`L<=2d+1`.  It extends
`2026-07-28-223318-problem-a-outer-half-single-gap-theorem.md` by the
critical odd family

```text
L=2d+1.
```

At that boundary the internal arrows form a directed cycle through the
projective foot, but the nonprojective reverse-propagation path and its mesh
cancellation remain unchanged.

## 2. Uniform path description through the boundary

Put

```text
c=L-d,             2 <= c <= d+1,
l_k=k,             h_k=d+k              (0 <= k <= c-1).
```

The internal arrows are

```text
h_k -> l_k         (0 <= k <= c-1),
l_k -> h_(k+1)     (0 <= k <= c-2).
```

The nonprojective active path, followed in the reverse-propagation direction,
is

```text
v_0,...,v_(m-1)
 =l_(c-1),h_(c-1),l_(c-2),h_(c-2),...,l_1,h_1,
m=2c-2,
```

and its terminal successor `v_m=l_0=0` is the projective foot.  The vertices
off this path are

```text
J={c,c+1,...,d},
```

interpreted as empty when `c=d+1`.

When `c<=d`, this is exactly the path-plus-singletons decomposition of the
outer-half theorem.  When `c=d+1`, one has

```text
l_(c-1)=l_d=h_0,
```

so `J` is empty and the arrow `h_0 -> l_0` closes the full internal arrow
graph into a cycle.  Reverse propagation from a nonprojective source still
follows the displayed linear ordering toward the foot: the closing arrow
has target `l_0`, so it is traversed only by a run starting at the
projective vertex, which is not a source condition.

The condition `L<=2d+1` is exactly the no-branching condition.  Indeed, the
two possible predecessors of a target `p` are `p+d` and `p-(d+1)`, which
differ by `2d+1`; they cannot both lie in an interval of `L` vertices.

## 3. Cancellation and the polynomial

For every `r<m-1`,

```text
v_r=v_(r+2)+1.
```

If `v_r,v_(r+1),v_(r+2)` are occupied, the unique apparent two-step
contribution from `v_r` to `v_(r+2)` is therefore cancelled by the mesh term
at `v_(r+2)`: its translate is `v_r`, and its occupied incoming predecessor
is `v_(r+1)`.  If either intervening occupancy is absent, the run dies
earlier.  Thus a source never travels more than one active edge.  The final
source `v_(m-1)=h_1` grounds exactly when the foot is occupied, and each
vertex of `J` has singleton shadow.

Let `u_r=[v_r in U]`, append the virtual terminal door `u_m=1`, and set

```text
o=sum_(r=0)^m u_r,
z=#{r<m : (u_r,u_(r+1))=(0,1)},
r_J=|U cap J|.
```

The complete door polynomial is, exactly as in the outer-half proof,

```text
H_U(x)
  =(1+x)^(r_J+o-z) (1+x+x^2)^z.                 (*)
```

Here a `01` transition is a two-cell occupancy block with allowed patterns
`00,01,11`; every remaining `1` is an independent occupancy cell, and all
remaining `0` cells are forced empty.

Reflection preserves `J`, reverses `v_0,...,v_(m-1)`, and preserves `o`.
Moreover

```text
z(u)=#01(u)+[last(u)=0]
```

is invariant under reversal because

```text
#01(u)-#10(u)=last(u)-first(u).
```

All exponents in `(*)` are reflection-invariant, so
`H_U(x)=H_(rho(U))(x)` and the coefficientwise theorem follows.

## Canonical implications

- Claim 41 now covers exactly the nonbranching single-gap range
  `L<=2d+1`, including the critical directed cycle at `L=2d+1`.
- After claim 39 (`d=1`), unresolved single gaps satisfy
  `2<=d<floor(L/2)`, equivalently `L>=2d+2`; this is precisely the range in
  which a target can have both single-gap predecessors.
