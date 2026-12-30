# Exact unfolding of the odd D-type terminal vertex

Constructing author: `/root/fresh_candidates`, 2026-09-27.
This derives a new boundary formula from the AR data supplied by
`/root/homological_candidates`; it does not independently verify that AR data
or any other agent's argument. The DFI conjecture is not settled by this lemma
alone. No computational algebra operation is used.

## Given recurrence and boundary

Put `n=2m+3` and `L=2m+1`. In the two-row strip write the vertices of column i
as `a_i,b_i`, so columns `1,...,L−1` are the supplied top/bottom strip. The
terminal column L is a single vertex T. The supplied formulas are

```
τa_i=b_i,        τb_i=a_i,        τT=T,
θa_i=a_(i−1)+b_(i+1),
θb_i=b_(i−1)+a_(i+1),             i<L−1,
θa_(L−1)=a_(L−2)+T,
θb_(L−1)=b_(L−2)+T,
θT=a_(L−1)+b_(L−1).
```

Here only the right boundary is under discussion; one can first allow all
integer columns to the left, or carry along a separately prescribed left
boundary and its reflected copy.

For a selected set S, the recurrence starts at `y_−1=0`, `y_0=e_v`. At step t,
form `z_(t+1)=θy_t−τy_(t−1)`. The negative part is the kernel output; the
positive coordinates in S are the absorbed middle output; the remaining
positive part is `y_(t+1)`. Selection does not remove the initial source
`y_0`, even when v belongs to S.

## Unfolding theorem

Use the ordinary two-row strip with all integer columns and the same interior
operators θ and τ everywhere. On its vertices define an involution R by

```
R(a_i)=τ^(L−i−1) a_(2L−i),
R(b_i)=τ^(L−i−1) b_(2L−i).
```

Exponents of τ are taken modulo two. In particular, R exchanges `a_L,b_L`;
all R-orbits have size two. The orbit graph is exactly the odd-terminal graph
above. Its orbit projection p is

```
p(a_i)=a_i, p(b_i)=b_i                       if i<L;
p(a_L)=p(b_L)=T;
p(a_i)=τ^(i−L−1) a_(2L−i),                  if i>L,
p(b_i)=τ^(i−L−1) b_(2L−i),                  if i>L.
```

Lift S to its complete inverse image under p. Start the strip recurrence at
one chosen lift of v (one unit, not two units and not half a unit). Then p
maps every level, every negative kernel output, and every selected positive
middle output exactly to the corresponding odd-terminal recurrence.

Thus the odd right boundary can be removed entirely by reflecting the
selection pattern. There is no multiplicity correction at T. In particular:

* if T is selected, both vertices `a_L,b_L` are absorbing;
* if T is unselected, both are ordinary strip vertices;
* if the source is T, choose either `a_L` or `b_L` as the single initial source;
* two consecutive zero levels occur downstairs exactly when they occur in
  this lifted one-source recurrence.

### Proof

First, R commutes with τ and θ. For example, applying either `Rθ` or `θR` to
`a_i` gives

```
τ^(L−i−2) a_(2L−i+1) + τ^(L−i−1) a_(2L−i−1).
```

The exponent difference of two is immaterial. Since `R²=1`, the two-member
orbits define a quotient. At the last ordinary column, θ projects to the
displayed formula with one copy of T. At the terminal lift `a_L`,

```
pθa_L = p(a_(L−1)+b_(L+1)) = a_(L−1)+b_(L−1)=θT.
```

The other lift gives the same result, so p intertwines θ and τ.

It remains to justify coordinatewise positive/negative truncation: a linear
orbit projection need not preserve either operation on arbitrary vectors.
Fix the lifted source `(s,r)`, where row `r=0` means a and `r=1` means b.
At level t, every potentially nonzero coordinate `(i,u)` satisfies

```
i−s+t is even,
u + (i−s+t)/2 = r    modulo 2.                 (★)
```

This is preserved by every recurrence operation. A θ-step to the left
changes i by −1 and leaves the row unchanged; a θ-step to the right changes
i by +1 and flips the row. Both advance t by one and preserve (★). Applying
τ to a level `t−1` coordinate and viewing it at level `t+1` also preserves
(★). Deleting coordinates, taking positive parts and taking negative parts
preserve the support condition as well.

However, R changes the left side of the congruence (★) by one. Indeed its
change is

```
(L−i−1) + (L−i) = 2(L−i)−1.
```

Therefore each R-orbit contains at most one allowed coordinate at each level.
The projection p is consequently a coordinate injection on the supported
space at that level: no positive coefficient can cancel a negative one, and
no two coefficients are added. Thus p commutes with taking positive and
negative parts on every vector actually encountered in the recurrence.
The lifted selected set is R-invariant, so selected/unselected projection
also commutes with p. Induction now proves every assertion, including the
equivalence of the stopping conditions. This proves the theorem.

## Explicit quadrant encoding

For a lifted source `(s,r)`, write the usual one-source light cone as

```
t=p+q,     i=s−p+q,     row=r+q modulo 2,
p,q >= 0.
```

This is the support-coordinate map, whether or not a particular coefficient
survives selected-vertex absorption. It also makes the reflected absorbing
pattern explicit. For a selected original vertex `(j,u)` with `j<L`, the two
families of forbidden quadrant points satisfy respectively

```
q−p=j−s,          r+q=u modulo 2;
q−p=2L−j−s,       r+q=u+(L−j−1) modulo 2.
```

If T is selected, add the entire diagonal

```
q−p=L−s,
```

with no parity restriction. If T is unselected, this diagonal is transparent.
Consequently any independently established interior frontier description can
use these explicit reflected absorber sets directly.

Put `d=L−s`. The folding map on a quadrant point is

```
q−p<d:  column=s−p+q,       row=r+q;
q−p=d:  terminal T;
q−p>d:  column=2L−s+p−q,    row=r+p+d+1,
```

where row formulas are modulo two. The final `+1` is essential. Omitting it
would incorrectly identify the two space-time row colors and introduce
spurious multiplicities at the reflecting boundary.

## Closed formulas when there are no other absorbers

These formulas concern the right half-boundary alone, before encountering
any left boundary. They may also be used on a half-infinite strip.

On the unrestricted unfolded strip the level-t vector is exactly

```
u_t = sum_(q=0)^t τ^q a_(s−t+2q)
```

for source `a_s`; apply τ for source `b_s`. This follows by applying θ and
subtracting `τu_(t−1)`: every interior term appears twice before the
subtraction and once afterwards, while the two extreme terms appear once.
If T is unselected, project this formula by p. No coefficient collides by
the space-time argument above.

If the source is T and T is unselected, the resulting particularly symmetric
formula is

```
y_t = sum_(1<=d<=t, d=t mod2) (a_(L−d)+b_(L−d))
      + (T if t is even, else 0).
```

If T is selected and the source lies in column `s<L`, put `d=L−s>=1`.
The retained vector is

```
y_t = sum_(q=0)^min(t,d−1) τ^q a_(s−t+2q)
```

for source `a_s`, again applying τ for source `b_s`. All terms lie strictly
left of L. There is exactly one selected positive output at T, at level d,
with coefficient one; there is no negative output from this boundary.
For a direct verification, subtract successive sums in the recurrence.
When `t<d−1`, the unrestricted formula applies. At `t=d−1`, the new extreme
term is T and is absorbed. For `t>=d`, the possible new term indexed q=d
from θ is cancelled by the q=d−1 term of `τy_(t−1)`, leaving precisely the
displayed truncated sum. No other term acquires a negative coefficient.

Finally, if the source itself is T and T is selected, then

```
y_0=T,
y_t=a_(L−t)+b_(L−t)     for t>=1.
```

At level two the raw recurrence additionally contains one copy of T, which
is absorbed. For every later level the inward terms cancel against the
previous level. Again there is no negative output arising from this boundary.
This source-at-T case must be kept separate from the `d>=1` truncated-sum
formula; treating selection as deletion at level zero would erase it.

## Remaining campaign dependency

The theorem is an exact elimination of the odd right boundary for arbitrary
selected sets, and the last formulas describe the isolated boundary explicitly.
It does not bound all ladder heights on its own. The global finite-height
claim still requires the constructing agent's interior frontier argument and
the separately treated left/even boundary data. No such dependency is claimed
proved by this note.
