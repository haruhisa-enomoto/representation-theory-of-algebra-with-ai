Date: 2026-07-15T12:32:42+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, auslander-differentials, exact-euler-characteristics

# O9 cross-audit: bar cancellation is sound, but endpointwise acyclic data collapse

## Verdict

The mathematical core of
`2026-07-15-115737-codex-actual-bar-owner-differential-and-crossing-unit-cancellation.md`
and its two scope addenda passes an independent audit:

1. the normalized radical-bar endpoint orientation is correct;
2. the crossing coefficient is a genuine unit pivot in the full chain
   complex, so algebraic chain cancellation is valid;
3. Auslander global dimension at most two exhausts positive endpoint bar
   homology by simple-functor `Ext^1+Ext^2` in the fixed split scope;
4. the A4 conclusion is graded noncancellation only, and the crossing
   determinant conclusion applies only to endpointwise homology ranks or
   zero loci invariant under unit stabilization.

There are two durable sharpenings.

- The complete crossing endpoint complex from `8` to `7`, not just the first
  displayed pivot, is a two-term based acyclic complex with differential
  matrix

  ```text
  [1 1]
  [0 1]
  ```

  and determinant/based torsion `1` over `GF(2)`.
- More generally, every basis-isomorphism- and unit-deletion-invariant of a
  finite acyclic vector-space complex has the same value as on the zero
  complex.  Therefore no such **endpointwise** invariant can distinguish the
  crossing owner-`9` acyclic bar rows from absent rows.  Based torsion avoids
  this abstract collapse only by retaining bases; in the unweighted fixed
  `GF(2)` complexes its value is nevertheless forced to `1`.  A surviving
  torsion route must introduce owner-coupled boundary restrictions, weights,
  or another structure before taking torsion.

This does not close the full based-chain route.  In particular, a unit pivot
can alter the induced differential on the complement by a Schur-complement
term even though its own torsion factor is `1`.

## 1. Orientation and simple-functor scope

With `C=add(ind A)`, `J=rad C`, and `S=C/J`, the convention

```text
B_r(m,p)=e_p J^(tensor_S r)e_m
```

places a tensor `[f_1|...|f_r]` on a path

```text
m=x_0 -> x_1 -> ... -> x_r=p.
```

For contravariant simple functors, this is the orientation whose endpoint
homology is dual to `Ext^r(s_p,s_m)`.  The internal bar differential is,
up to the harmless simultaneous sign convention,

```text
d[f_1|...|f_r]
 = sum_i (-1)^(i-1)
   [f_1|...|f_(i+1)f_i|...|f_r].
```

Thus the displayed crossing term has the correct order
`(beta alpha)|gamma`.  The audit is over `GF(2)` and its algebraic closure,
so even the global sign ambiguity disappears and the pivot coefficient is
literally `1`.

For a representation-finite algebra, the Auslander functor category has
global dimension at most two.  If `p` is nonprojective, the minimal resolution

```text
0 -> C(-,tau p) -> C(-,E_p) -> C(-,p) -> s_p -> 0
```

gives, in the fixed split unvalued controls,

```text
dim Ext^1(s_p,s_m) = multiplicity of m in E_p,
dim Ext^2(s_p,s_m) = 1 if m=tau p, and 0 otherwise.
```

The projective case has a shorter resolution.  Hence all positive bar
homology is exhausted in degrees one and two and vanishes in degrees at least
three.  This validates both addenda.  Terminology should remain precise:
ambient `Hom_C` and direct-contact lines in the displayed owner matrix are
additional canonical degree-zero data, not `H_0` of the reduced radical bar
complex.  The matrix is a hybrid dimension scalarization, not a bar
differential.

## 2. What the unit coefficient proves

For

```text
alpha:8->11, beta:11->5, gamma:5->7,
u=beta alpha !=0, gamma beta=0,
```

one has

```text
d_3[alpha|beta|gamma]=[u|gamma],
d_2[u|gamma]=0.
```

Because `u` spans the relevant one-dimensional Hom line, it may be included
in a bar basis and the coefficient is a unit.  Standard algebraic
cancellation therefore removes these two basis directions after elementary
basis changes.  Other rows and columns do not obstruct the cancellation.

The exact conclusion is chain-homotopy equivalence to the reduced complex.
The displayed span need not already be a literal direct summand in the
original bases.  Moreover, clearing the pivot replaces the complementary
differential by its Schur complement.  Thus the pair supplies no homology
class and no independent torsion factor beyond `1`, but it may mediate an
effective chain-level coupling after owner-dependent restrictions.  The main
note's open based-chain route correctly remains open for this reason.

## 3. Complete fixed crossing endpoint matrix

The paired probe

```text
experiments/op-invariance/auslander_bar_owner_differential_probe.py
data/op-invariance/auslander_bar_owner_differential_probe.json
results/op-invariance/auslander_bar_owner_differential_probe.md
```

now makes the full `(m,p)=(8,7)` calculation permanent.  In addition to the
maps above, write

```text
alpha':8->12, beta':12->5,
beta alpha=beta' alpha'=u,
delta=gamma beta' !=0.
```

The QPA matrices over `GF(2)` are

```text
alpha  = [(1,0)],
beta   = [(1,0,0);(0,1,0)],
alpha' = [(1,0)],
beta'  = [(1,0,0);(0,0,1)],
gamma  = [(0);(0);(1)],
delta  = [(0);(1)].
```

All relevant Hom spaces are one-dimensional.  The complete endpoint bar
groups are

```text
B_3(8,7)=k{x,y},       B_2(8,7)=k{A,B},
B_r(8,7)=0             for r not in {2,3},
```

with ordered bases

```text
x=[alpha|beta|gamma],
y=[alpha'|beta'|gamma],
A=[u|gamma],
B=[alpha'|delta].
```

The differential is

```text
d_3 x=A,
d_3 y=A+B,
[d_3]_(rows A,B; columns x,y)=[1 1; 0 1].
```

It is an isomorphism of determinant `1`.  Equivalently, cancel `x->A`; the
remaining pair is `y->B`, again with coefficient `1`.  For the acyclic
two-term based complex, the two standard torsion conventions give
`det(d_3)` or its inverse, both equal to `1`.

This is the complete `(8,7)` endpoint complex, not the full owner-`9` chain
aggregate.  The other selected minus endpoints have nonzero chain groups:

```text
(3,7): dimensions B_3,B_4,B_5,B_6 = 6,18,18,6;
(4,7): dimensions B_2,B_3,B_4,B_5,B_6 = 1,8,19,18,6.
```

Their positive homology still vanishes by the audited `Hom/Ext^1/Ext^2`
calculation and global-dimension truncation.  Thus one must not promote “zero
owner homology row” to “absent owner chain row.”  Their complete based
differentials were not computed in this audit.

## 4. Endpointwise acyclic-collapse lemma

### Lemma 4.1

Let `Phi` be an invariant of finite chain complexes of finite-dimensional
vector spaces which is unchanged under arbitrary chain isomorphism and under
adjoining or deleting a two-term identity complex

```text
0 -> k --1--> k -> 0.
```

Then `Phi(C)=Phi(0)` for every finite acyclic complex `C`.

### Proof

Put `B_n=im d_(n+1)=ker d_n` and choose a complement
`C_n=B_n direct-sum L_n`.  Exactness makes

```text
d_n restricted to L_n : L_n -> B_(n-1)
```

an isomorphism.  Choose a basis of each `L_n` and use its image as the basis
of `B_(n-1)`.  In these bases the complex is a direct sum of two-term identity
complexes.  Repeated unit-pair deletion gives the zero complex.  QED

The hypotheses deliberately exclude Reidemeister torsion with fixed bases:
torsion changes by determinants under arbitrary basis changes.  However, for
an acyclic complex defined over `GF(2)`, its based torsion lies in
`GF(2)^*={1}`.  Hence the unweighted endpoint torsions of all three fixed
owner-`9` rows are `1`, and scalar extension keeps that value.  Nontrivial
torsion can arise only after adding basis-sensitive weights or restrictions
which are not present in the raw endpoint complexes.

## 5. Exact determinant and Cauchy--Binet strength

The conclusions which pass are:

1. A4 has a unique lowest-bar-degree determinant matching.  This proves a
   nonzero **graded** polynomial after any nonzero graded scalarization; it
   does not produce a canonical ungraded `t=1` determinant.
2. Crossing has zero full positive endpoint-homology owner row.  This refutes
   the displayed `contact+Hom+Ext^1+Ext^2` dimension rank mechanism and any
   endpointwise construction whose entry vanishes whenever those selected
   endpoint homology spaces vanish.
3. The crossing unit pair cannot repair a determinant ideal, maximal-rank
   zero locus, or other statistic invariant under chain isomorphism and unit
   stabilization.  Lemma 4.1 strengthens this from one pivot to every finite
   acyclic endpoint row.

The conclusions which do **not** follow are:

1. an arbitrary raw sum of Cauchy--Binet minors is not covered; without a
   stabilization theorem it is basis- and presentation-dependent;
2. a fully based, weighted, or owner-coupled bar-chain torsion construction
   is not refuted;
3. the phrase “universal bar-homology owner-rank theorem is refuted” should be
   read endpointwise, as in item 2 above.  A construction adding maps between
   owners or relative boundary complexes lies outside the zero-row argument;
4. the unit pair's torsion factor `1` does not mean that eliminating it leaves
   every owner-coupled differential entry unchanged; the Schur complement is
   the remaining possible mechanism.

Thus the exact no-go is stronger than a single support correction but narrower
than a no-go for based torsion: unweighted endpointwise acyclic information
collapses, while coupled chain-level boundary data remain genuinely open.

## Proposed ledger changes

- Admit the bar orientation, full positive-homology truncation, crossing unit
  cancellation, and A4 graded noncancellation with high confidence.
- Add the complete crossing `(8,7)` endpoint matrix and its determinant/torsion
  `1`, together with Lemma 4.1's endpointwise acyclic-collapse theorem.
- Qualify the crossing zero row as a homology row: the `(3,7)` and `(4,7)` bar
  chain groups are nonzero but acyclic.
- State the `q=1` no-go only for stabilization-invariant determinant/rank zero
  loci or endpointwise acyclic invariants.  Keep raw minor sums noncanonical
  absent normalization and keep owner-coupled based torsion open.
