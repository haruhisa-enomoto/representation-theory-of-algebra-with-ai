# Zhang's maximal Dynkin-frieze conjecture

Date: 2026-08-10T05:37:56+09:00
Agent: codex
Status: proved/agent

## Target and sources

Robin Zhang, *On maximal Dynkin friezes*, arXiv:2606.02870v1, states
the target as Conjecture 3 (source label `conj:BnDn-largest`, TeX lines
591--599): for the Fibonacci sequence `F_0=0`, `F_1=1`,

```text
u_{B_n,N}=F_{n+1}F_{n+2}-1,
u_{D_n,N}=F_nF_{n+1}-1.
```

The same paper proves the two lower bounds at TeX lines 573--584 and gives
explicit realizing friezes later in the source.  The conventional ranges are
`n>=2` for `B_n` and `n>=4` for `D_n`.

The proof below uses the following established inputs.

- Fontaine--Plamondon, *Counting friezes in type D_n*, arXiv:1409.3698v2:
  type-`D_n` cluster variables are tagged arcs in a once-punctured `n`-gon
  (TeX lines 93--100), and type `B_n` is the folding of `D_{n+1}`; every
  `B_n`-frieze lifts to an invariant `D_{n+1}`-frieze (lines 348--376).
- Felikson--Tumarkin, *Friezes from surfaces and Farey triangulation*,
  arXiv:2410.13511v2: every integral frieze on a bordered marked surface is
  a rescaling of a unitary frieze, with the rescaling integer at a puncture
  dividing its valence (TeX lines 650--679); unitary triangulations lift to
  the Farey triangulation (lines 411--424); and the lambda length between
  `p/q` and `u/v`, with Ford circles, is `|pv-qu|` (lines 332--341).

The arXiv API reported only v1 of Zhang's paper on 2026-08-10.  A broader
arXiv search for "Dynkin friezes" returned the target and only two older
papers.  A current exact-title search in OpenAlex returned only duplicate
records of the target preprint, both with zero citations.  No later resolution
was found.

## Exact valence-stratified theorem

Consider all positive integral friezes on a once-punctured `n`-gon whose
underlying unitary triangulation has puncture valence `m`, where
`1<=m<=n`.  Put

```text
L=n-m+1.
```

Let `U(n,m)` be the largest value of a tagged arc among all such friezes,
including all allowed rescalings.  Then

```text
U(n,m) = m                         if L=1,
U(n,m) = 2m                        if L=2,
U(n,m) = m F_L F_{L+1} - 1         if L>=3.
```

In particular, for `n>=4`,

```text
max_{1<=m<=n} U(n,m) = U(n,1) = F_n F_{n+1}-1.
```

This is stronger than the type-`D_n` half of Zhang's conjecture.

## Farey-chain normalization

Let `F` be an integral frieze and write it, by the Felikson--Tumarkin
classification, as the rescaling by some `k|m` of a unitary frieze `Fhat`
with unitary triangulation `T`, where `m` is the puncture valence.

Lift the puncture to infinity and one boundary vertex to `0/1`, using Ford
circles.  The positive generator of the deck group fixes infinity, hence is
a translation.  The loop lemma of Felikson--Tumarkin says that the loop from
`0` to its next lift has lambda length `m`; the determinant formula therefore
identifies the deck generator with

```text
z |-> z+m.
```

Write the consecutive lifts of the boundary vertices as

```text
v_i=p_i/q_i,  q_i>0,
v_0=0,  v_n=m,  v_{i+n}=v_i+m.
```

Every boundary segment has unit lambda length, so

```text
p_{i+1}q_i-p_iq_{i+1}=1.                       (1)
```

Thus the `v_i` form an increasing Farey chain of `n` edges from `0` to `m`.
Such a Farey edge cannot strictly straddle an integer: if
`a/b<j<c/d`, then

```text
cb-ad = b(c-jd)+d(jb-a) >= b+d >=2.
```

Consequently the chain contains every integer `0,1,...,m`.  It decomposes
into `m` Farey chains between consecutive integers.  If their edge lengths
are `r_1,...,r_m`, then every `r_a>=1` and

```text
r_1+...+r_m=n.
```

## Sharp denominator lemma

For a Farey chain of `r` edges between consecutive integers, the largest and
second-largest denominators, counted with multiplicity, are at most
`F_{r+1}` and `F_r`.

To see this, translate the endpoints to `0/1` and `1/1`.  If the chain has
an interior vertex `V_i=(p_i,q_i)`, (1) gives

```text
V_{i-1}+V_{i+1}=a_i V_i
```

for a positive integer `a_i`.  Some `a_i` equals `1`: otherwise
`q_{i+1}-q_i >= q_i-q_{i-1}` throughout, which cannot start at denominator
`1`, pass through an interior denominator at least `2`, and return to `1`.
Removing a vertex with `a_i=1` again leaves a Farey chain.  Inductively,
every denominator list is therefore obtained from `(1,1)` by repeated
mediant insertions

```text
(a,b) |-> (a,a+b,b).
```

After `s` insertions, suppose the two largest entries are at most
`F_{s+2}` and `F_{s+1}`.  A new entry is the sum of two old entries and is
at most `F_{s+3}`; the new second-largest entry is at most the old largest,
hence at most `F_{s+2}`.  This proves the assertion after `r-1` insertions.
The bounds are sharp simultaneously, at adjacent vertices, by always
inserting the next mediant next to the current two largest denominators.

Return to the full chain and put `L=n-m+1`.  A block has length at most `L`.
If two distinct boundary vertices lie in one block, the lemma gives

```text
q_i q_j <= F_L F_{L+1}.                         (2)
```

If they lie in different blocks of lengths `r>=s`, then
`r+s<=L+1`, so `r<=L`.  Also
`s<=floor((L+1)/2)`, hence `s+1<=L` for `L>=2`.  Therefore

```text
q_iq_j <= F_{r+1}F_{s+1} <= F_{L+1}F_L.
```

The case `L=1` is immediate.  We also have, for each vertex,

```text
q_i <= F_{L+1}.                                 (3)
```

## Arc values and the stratum maximum

For two distinct boundary vertices, choose lifts in one period.  Their two
complementary determinant lengths are positive integers whose sum is

```text
m q_iq_j.
```

Thus every boundary-to-boundary tagged-arc value is at most

```text
m q_iq_j-1 <= m F_LF_{L+1}-1.                  (4)
```

A plain radius from infinity to `p_i/q_i` has unitary value `q_i`.  The loop
from `v_i` to `v_i+m` has determinant `m q_i^2`; since it is the product of
the plain and notched radii, the notched radius has unitary value `m q_i`.
After rescaling by `k|m`, the two radius values are

```text
kq_i  and  (m/k)q_i,
```

so both are at most `mF_{L+1}` by (3).

If `L>=3`, (4) dominates the radius bound.  It is attained by putting all
`n-m` extra boundary vertices into one block, choosing a sharp Farey chain
whose adjacent top denominators are `F_L,F_{L+1}`, and taking the arc
complementary to their Farey edge; its value is `mF_LF_{L+1}-1`.  If `L=2`,
the unique nontrivial block has maximum denominator `2`, and choosing the
rescaling `k=m` gives a radius of value `2m`.  If `L=1`, all denominators are
`1` and the same rescaling gives a radius of value `m`.  This proves the
stratified formula.

## Global type D maximum

The stratum `m=1` has `L=n`, hence its maximum is
`F_nF_{n+1}-1`.

For `m>=2`, put `L=n-m+1`.  The elementary Fibonacci identity

```text
F_{a+b}=F_aF_{b+1}+F_{a-1}F_b
```

gives

```text
F_nF_{n+1} >= F_LF_{L+1}F_m^2.
```

For `m>=3`, `F_m^2>m`.  For `m=2`, directly

```text
F_nF_{n+1}-2F_{n-1}F_n=F_nF_{n-2}>0.
```

Therefore

```text
mF_LF_{L+1}<F_nF_{n+1}
```

for every `m>=2`.  The stratum formula shows that every value in those
strata is at most `F_nF_{n+1}-1`, while the `m=1` construction attains that
number.  Combining this upper bound with Zhang's lower bound proves

```text
u_{D_n,N}=F_nF_{n+1}-1  (n>=4).
```

## Type B by folding

Fontaine--Plamondon's folding lemma sends every `B_n`-frieze to an invariant
`D_{n+1}`-frieze without changing the values of lifted cluster variables.
For `n>=3`, the type-`D` result therefore gives

```text
u_{B_n,N} <= u_{D_{n+1},N}=F_{n+1}F_{n+2}-1.
```

Zhang's construction gives the reverse inequality.  For `n=2`, use
`B_2=C_2` and the known type-`C_2` maximum `F_5=5`, which is the same formula.
Hence

```text
u_{B_n,N}=F_{n+1}F_{n+2}-1  (n>=2).
```

This proves all of Conjecture 3.

## Sanity check

A disposable exhaustive generation of normalized Farey chains by mediant
insertion checked every rank `3<=n<=10` and every valence `1<=m<=n`.  In each
case the computed stratum maxima agreed with the displayed exact formula;
the global values were `5,14,39,103,272,713,1869,4894`, agreeing with Zhang's
small-rank table.  The computation is corroborative only; the proof above is
uniform and does not depend on it.

## Canonical implications

- Zhang's Conjecture 3 is `proved/agent` at its full standard Dynkin scope.
- The exact valence-stratified type-`D_n` maximum is a stronger reusable
  result and explains why the extremum must come from puncture valence one.
- Both the `B_n` and `D_n` targets must be excluded from future umbrella
  selection.
