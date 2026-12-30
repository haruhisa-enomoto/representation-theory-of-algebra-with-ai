# Path-edge-refined connected terrain grammar

Date: 2026-08-13T12:59:33+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

The noncrossing connected-component grammar of Claim 27 retains the path-edge
statistic with one exact substitution.  Let

```text
R(z,q,v)=sum_(reduced terrain G)z^|V(G)|q^|E(G)|v^f(G),
C_j(q,w)=sum_(connected terrain H on [j])q^|E(H)|w^f(H),
```

where `f` counts edges between consecutive support vertices.  Then

```text
R(z,q,v)
 =1+sum_(j>=2)z^j R(z,q,v)^j
      C_j(q,{R(z,q,v)+v-1}/R(z,q,v)).                (1)
```

Equivalently, the contribution of a connected atom `H` is

```text
z^j q^|E(H)| R^(j-f(H)){R+v-1}^f(H).                (2)
```

Thus the full finite polynomials from opportunity O8 are

```text
A_k(u,v)=[q^k]R(u,q,v),                              (3)
```

and (1) is a direct finite connected-atom recurrence for them.

The tree-atom refinement is algebraic.  Put

```text
T_n(v)=sum_(terrain trees G on [n])v^f(G),
T(x,v)=sum_(n>=1)T_n(v)x^(n-1).
```

Then `T(0,v)=1` and

```text
x^3(v-1)^2T^4+2x^2(v-1)T^3
+{1+x(4-3v)+2x^2(v-1)^2}T^2
+{4x(v-1)-3}T+2=0.                                  (4)
```

At `v=1`, (4) specializes to the generalized-Catalan quadratic from Claim
27.  At `v=0`, it gives the new path-edge-free tree sequence

```text
1,0,0,1,4,14,53,212,870,3636,15440,66454,... .      (5)
```

There is also an exact fixed path-defect law.  For

```text
a_h(n)=[v^(n-1-h)]T_n(v),
```

the generating function of `a_h(n)` is rational with a unique pole of order
`3h+1`, at `z=1`. Consequently `a_h(n)` agrees eventually with a polynomial
of degree `3h`. Its leading coefficient is

```text
1/{h!(2h+1)!}.                                      (6)
```

Equivalently, its eventual `3h`-th finite difference is the ternary Catalan
number

```text
Cat_h^(3)={1/(2h+1)}binom(3h,h).                     (7)
```

Equations (1)--(7) are `proved/agent`.  Complete tree enumeration verifies
(4) through `n=8`; exact algebraic expansion verifies all polynomial rows
through `n=30` and the finite-difference law for `1<=h<=5`.

## 1. Refining the noncrossing root block

Take the component block containing vertex `1` in the proof of Claim 27.
Suppose its connected decoration is a terrain graph `H` on standardized
vertices `[j]`.  The block cuts the remaining vertices into `j` ordered
gaps: one between every consecutive pair of block vertices and one after the
last block vertex.  Every gap independently carries a reduced terrain graph,
so an unrestricted gap has series `R`.

Consider a standardized path edge `{i,i+1}` of `H`.  It is a path edge in
the ambient support exactly when the gap between block vertices `i` and
`i+1` is empty.  There are two possibilities:

```text
empty gap:       weight v,
nonempty gap:    weight R-1.
```

Their sum is `R+v-1`.  If `{i,i+1}` is absent, the same gap is unrestricted
and contributes `R`.  The final gap is also unrestricted.  Hence an atom
with `f(H)` path edges contributes (2).  Summing over connected decorations
and root-block sizes proves (1).

For fixed edge count `k`, a connected atom on `j` vertices has at least
`j-1` edges, so only `j<=k+1` enters `[q^k]R`.  Therefore (1) is genuinely
finite at every coefficient and gives (3), not merely a formal infinite
description.  At `v=1`, every adjusted gap becomes `R` and (1) reduces to
Claim 27.

Combined with Claim 25, the ambient path-edge-free coefficient remains

```text
[q^k]P_m(q)=sum_(s,f)[u^s v^f]A_k(u,v) binom(m-f,s).
```

Thus (1) supplies precisely the missing connected recurrence behind the
fixed-edge embedding formula.

## 2. Two boundary states for terrain trees

Besides `T_n(v)`, define

```text
S_n(v)=sum_G v^{f(G)-1_({1,2} in E(G))},
S(x,v)=sum_(n>=1)S_n(v)x^(n-1).                      (8)
```

Thus `S` suppresses the weight of the first path edge; reflection also makes
it the last-edge-suppressed series.  Let `B(x,v)` count outer-edge terrain
trees as in Claim 27, with the usual path-edge weight, and let `D(x,v)` count
them with the first path-edge weight suppressed.

The maximum-neighbor split from Claim 27 preserves every other path edge,
so

```text
T=1+BT,
S=1+DT.                                               (9)
```

Put `U=T-1` and `V=S-1`.  Delete the outer edge of an outer-edge tree and
write the resulting binary component word as maximal monochromatic runs.
A run whose matching outer endpoint is adjacent in the original order has
weight `U`; otherwise the artificial boundary path edge of its standardized
tree must be suppressed and the run has weight `V`.

For `D`, summing the alternating run words gives

```text
D=x{1+(U+V)/(1-V)}=xT/(2-S).                         (10)
```

For `B`, the empty word contributes `xv`.  For nonempty words, splitting by
the first color and the parity of the number of runs gives

```text
B=x[v+2U+{U^2+V^2+2UV^2}/{1-V^2}]
 =x[v+{T^2-1+V^2}/{1-V^2}].                         (11)
```

Equations (9)--(11) are the complete two-state tree grammar.

## 3. Elimination and the quartic

The second equation of (9) and (10) gives

```text
V(1-V)=xT^2.                                         (12)
```

Substituting (11) in the first equation of (9), then using (12), gives

```text
T^2-(1+V)T+(1-v)V(1-V^2)=0.                         (13)
```

Eliminating `V` between (12)--(13) yields (4).  Conversely, (9)--(11)
determine unique formal series with constant terms `T(0,v)=S(0,v)=1`, so
the branch of (4) arising from the grammar is unambiguous.

The initial polynomials are

```text
T_1=1,
T_2=v,
T_3=2v+v^2,
T_4=1+4v+7v^2+v^3,
T_5=4+16v+30v^2+16v^3+v^4.
```

Setting `v=1` in (4) leaves

```text
(1+x)T^2-3T+2=0,
```

recovering the generalized Catalan theorem.  Setting `v=0` proves the
algebraicity of (5).  A targeted sequence and polynomial-row search found no
existing occurrence of (5) or the displayed `T_n(v)` rows; this is a search
report, not a definitive novelty claim.

## 4. Fixed path defect and ternary Catalan leading term

Introduce a variable for missing rather than present path edges:

```text
G(z,w)=T(zw,w^(-1))
      =sum_(h>=0)G_h(z)w^h,
G_h(z)=sum_(n>=1)a_h(n)z^(n-1).                      (14)
```

Substitution in (4) gives

```text
z^3w(1-w)^2G^4+2z^2w(1-w)G^3
+{1+z(4w-3)+2z^2(1-w)^2}G^2
+{4z(1-w)-3}G+2=0.                                  (15)
```

At `w=0`, the relevant solution is

```text
G_0(z)=1/(1-z).
```

The derivative of the left side of (15) with respect to `G`, evaluated at
`w=0` and `G=G_0`, is exactly `-1`.  Extracting successive powers of `w`
therefore expresses each `G_h` as a rational function of `z` with no pole
except `z=1`; induction on (15) bounds its pole order by `3h+1`.

To identify the top pole exactly, put `z=1-r`, `w=tr^3` and write the formal
top-pole series as

```text
G(1-r,tr^3)=r^(-1)H(t)+terms of higher r-order.
```

The coefficient of `r^(-1)` in (15) is

```text
tH^4-H^2+H=0,
```

or, since `H(0)=1`,

```text
H=1+tH^3.                                            (16)
```

Thus `[t^h]H=Cat_h^(3)`.  The pole of `G_h` has exact order `3h+1`, and its
top numerator is the ternary Catalan number (7).  Coefficients of a rational
function with sole pole `(1-z)^(-(3h+1))` are eventually a polynomial of
degree `3h`. Dividing the top finite difference (7) by
`(3h)!` gives (6).

The first two exact polynomials are

```text
a_1(n)={(n-1)(n-2)(n+3)}/6,
a_2(n)={(n-3)(n-2)^2(n-1)(n^2+11n+20)}/240.         (17)
```

The first formula also has an immediate graph proof.  Delete one path edge
`{i,i+1}` from the path and insert a nonpath edge across that cut.  There are
`i(n-i)-1` choices, and such a single replacement creates no crossing pair.
Summing over `i=1,...,n-1` gives `a_1(n)`.

## 5. Exact certificate

The verifier generates every labeled tree by Pruefer codes through `n=8`,
tests the terrain implication, and records the full path-edge distribution.
It independently expands (4) through `n=30`, checks both formulas in (17),
and checks that the `3h`-th finite difference is `Cat_h^(3)` for
`1<=h<=5`.

The command is

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_tree_path_refinement.py \
  --direct-through 8 --algebraic-through 30 \
  --output-json data/type-a-pretorsion-combinatorics/terrain_tree_path_refinement_v1.json
```

The durable artifacts are:

- `experiments/type-a-pretorsion-combinatorics/terrain_tree_path_refinement.py`;
- `data/type-a-pretorsion-combinatorics/terrain_tree_path_refinement_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_tree_path_refinement_v1.md`.

## Canonical implications

- Upgrade the connected-component grammar to retain the exact path-edge
  statistic and resolve the stated recurrence part of O8.
- Add the algebraic path-edge refinement of generalized-Catalan terrain
  trees.
- Add fixed path-defect rationality with ternary-Catalan leading term.
