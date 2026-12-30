Date: 2026-07-11 17:02 JST
Agent: codex
Type: proof

# Hall antipode after aggregation: the omitted A3 type survives

## Outcome

The audit correction at the end of
`2026-07-11-1634-hall-coideal-antipode-obstruction.md` was necessary:
an omitted type in one flag term does not by itself imply that the final signed
antipode has that type in its support.  The aggregate calculation can now be
done exactly.  In the standard extended twisted Ringel--Hall Hopf algebra of
hereditary `A3`, the quotient-closed coordinate set

```text
C = {a=S1, c=S3, x=M12, y=M23, t=M123}
```

omits `b=S2`, but the fully summed antipode of `[x+y]` has coefficient

```text
-(q-1)/q^2
```

on `[b+t]`.  It also has nonzero final coefficients on three other modules
with a `b` summand.  Thus the term singled out in the earlier note really does
survive all cancellation, over every finite field.

There is a stronger coordinate conclusion.  The indecomposable-support hull of
the antipode image of `V_C` is the full six-generator coordinate span, so its
coordinate rank is `6`, not `|C|=5`; nevertheless the antipode image has zero
degree-`b` component and hence is not that full coordinate span.  The obvious
coordinate-hull projection and the obvious truncation projection therefore
both fail.

The same obstruction is present on every arrow of hereditary `D4`, already on
the coordinate state consisting of the four simples.  It is not peculiar to
the diagonal `A3` sequence.

Beyond hereditary categories, Toën's derived Hall object gives no escape as it
is actually defined: it is an associative unital **algebra**, with no specified
coproduct or antipode.  Moreover it does not contain the required module heart
for some representation-finite algebras, for example
`k[epsilon]/(epsilon^2)`: the dg enhancement containing its bounded derived
module category fails Toën's total-Ext finiteness, while the
perfect-category version omits the simple module.
The root/periodic complex constructions that recover a Drinfeld double in the
checked source explicitly assume a finitary hereditary category.  Hence there
is currently no defined general derived/complex Hall antipode to apply to all
algebras in OP.

No OP theorem or counterexample is claimed.  What is now ruled out is a
support-faithful or coordinate-hull shadow of the standard Hall antipode.

## 1. Convention and tensor-order audit

Let `k=F_q`, `v^2=q`, and let `Q` be acyclic.  For representations (equivalently
the right-module convention used here), put

```text
g^L_(M,N) = #{N' <= L : N' isomorphic to N, L/N' isomorphic to M}.
```

The standard extended twisted Hall algebra has

```text
u_M u_N = v^{<dim M,dim N>} sum_L g^L_(M,N) u_L,

Delta(u_L) = sum_(M,N) v^{<dim M,dim N>}
             (a_M a_N/a_L) g^L_(M,N) u_M K_(dim N) tensor u_N.
```

These precise conventions and the extended antipode are recorded in Minghui
Zhao, *Constructions of highest weight modules of double Ringel--Hall algebras
via functions*, arXiv:2005.06085, local source
`references/items/arxiv/2005.06085/source/Constructions-of-highest-weight-modules-via-functions.tex`,
lines 346--373.  In particular,

```text
S(u_M) = K_(-dim M) Sbar(u_M),

Sbar(u_M) = sum_(r>=1) (-1)^r sum_(N,M_i != 0)
 q^{sum_(i<j) <dim M_i,dim M_j>}
 (prod_i a_(M_i)/a_M) g^M_(M_1,...,M_r) g^N_(M_1,...,M_r) u_N.       (1.1)
```

The factors in `g_(M_1,...,M_r)` are ordered from the top quotient to the
bottom subobject.  The Hall-number, flag, Riedtmann--Peng, and positive twisted
conventions can also be checked in Xiao--Xu--Zhao,
*Ringel-Hall algebras beyond their quantum groups I*, arXiv:1609.03678,
local source `references/items/arxiv/1609.03678/source/arxiv.tex`, lines
225--313.  Its displayed exponent at line 298 has `i<=j`; the operational
formula (1.1) uses `i<j`, as in the extended formula cited above and as forced
by the `r=1` term `-u_M`.

There is one tensor-order translation relative to the preceding campaign note.
The incidence coproduct there was `subobject tensor quotient`, whereas the
Xiao/Green coproduct above is `quotient tensor subobject`.  Thus, in the
positive Hall convention, quotient-closed coordinate spans are left coideals
and submodule-closed spans are right coideals; taking the opposite coproduct
recovers exactly the terminology of the preceding note.  In the extended
algebra one torus-saturates the coordinate span,

```text
Vtilde_C = span{K_alpha u_M : M in add C, alpha in K_0},
```

and obtains the same statement.  None of the support calculations below
depends on which tensor order is named left or right.  The common `K_(-dim M)`
in (1.1) also does not change module-basis support.

## 2. Exact A2 calculation

For `1 -> 2`, write

```text
a=S1,  b=S2,  x=M12,
0 -> b -> x -> a -> 0.
```

There are only two nontrivial length-two factor orders.  Substitution in (1.1)
gives, over every `F_q`,

```text
Sbar(u_(a+b)) = q^(-1)(u_(a+b) + u_x),                    (2.1)
Sbar(u_x)     = q^(-1)((q-1)u_(a+b) - u_x).               (2.2)
```

For example, the nontrivial flag of `x` has factors `(a,b)`, automorphism
ratio

```text
a_a a_b/a_x = q-1,
```

and Euler weight `q^{<a,b>}=q^(-1)`.  Its product has both `x` and `a+b`
with Hall number one.  Adding the `r=1` term yields (2.2).  The two factor
orders of `a+b`, together with its `r=1` term, yield (2.1).

Let `C_0={a,b}`.  It is both quotient-closed and submodule-closed, and the
degree `(1,1)` component of `V_(C_0)` is the single line `Q u_(a+b)`.
Equation (2.1) sends that line to a line with nonzero `u_x` coefficient.  Its
coordinate support hull has three indecomposable generators, not two.  It is
not itself a coordinate span.  Indeed, equality `Sbar(V_(C_0))=V_D` would
force `a,b in D` from the two simple-degree images and `x in D` from (2.1).
But a coordinate set containing `a,b,x` has a two-dimensional degree `(1,1)`
component, spanned separately by `u_(a+b)` and `u_x`, whereas the antipode
image has only the one-dimensional image of `(V_(C_0))_(1,1)` in that degree.

This is already a final-sum, rather than termwise, obstruction.

## 3. The mandatory A3 aggregate

Use right modules for `1 -> 2 <- 3` and write

```text
a=S1, b=S2, c=S3, x=M12, y=M23, t=M123.
```

The set

```text
C={a,c,x,y,t}=ind Fac(x+y)                                (3.1)
```

is quotient-closed.  In particular, `x ->> a`, `y ->> c`, and the diagonal
kernel sequence

```text
0 -> b -> x+y -> t -> 0                                  (3.2)
```

accounts for the only joint new indecomposable quotient; `t` then has the
quotients `a,c,a+c`.  There is no nonzero map from an object of `add C` onto
`b`.

The degree `(1,2,1)` component of `V_C` is the line spanned by `u_(x+y)`.
The final antipode on that line is

```text
Sbar(u_(x+y)) = q^(-2) [
    u_(x+y)
  - (q-1)(u_(b+t) + u_(b+c+x) + u_(a+b+y))
  + (q-1)(q^2-1) u_(a+2b+c)
].                                                        (3.3)
```

Here is a short all-`q` derivation, avoiding a brute-force appeal.  First,

```text
u_x u_y = u_(x+y),       <x,y>=<y,x>=0.
```

The antipode is anti-multiplicative, and the symmetric Euler commutation of
the two common `K` factors is trivial because `(x,y)=0`.  Equations (2.2) on
the two arms therefore give

```text
Sbar(u_(x+y))
 = q^(-2) ((q-1)u_(b+c)-u_y)((q-1)u_(a+b)-u_x).           (3.4)
```

All four products in (3.4) have Euler exponent zero.  Direct submodule
counting gives

```text
u_y u_(a+b)       = q u_(a+b+y),
u_(b+c) u_x       = u_(b+t) + u_(b+c+x),
u_(b+c) u_(a+b)   = u_(a+b+y) + (q+1)u_(a+2b+c),
u_y u_x           = u_(x+y).                              (3.5)
```

For the first identity there are the `q` lines in the two-dimensional center
different from the image of the `y` arrow.  In the third identity there is
one distinguished line giving `a+b+y` and all `q+1` lines in the semisimple
middle space.  The other two identities have the indicated unique stable
subspaces.  Expanding (3.4) with (3.5) proves (3.3).

In particular,

```text
[u_(b+t)] Sbar(u_(x+y)) = -(q-1)/q^2 != 0.                (3.6)
```

Thus the `b,t` flag of (3.2) survives the complete signed sum.  This proves
the final-support assertion that the audit correction explicitly left open.

There is an even smaller witness inside the same coordinate state:

```text
Sbar(u_x)=q^(-1)((q-1)u_(a+b)-u_x),                       (3.7)
```

so final support already introduces the omitted indecomposable `b` in degree
`(1,1,0)`.

## 4. Exact coordinate and projection obstruction

For a Hall subspace `W`, define its indecomposable-support hull by

```text
I(W) = {U indecomposable : U is a summand of some M for which
                         u_M has nonzero coefficient in some w in W},
Hull(W)=V_(I(W)).                                         (4.1)
```

Equations (3.3), (3.7), and the nonzero leading terms of the antipodes of
`a,c,y,t` show

```text
I(Sbar(V_C))={a,b,c,x,y,t}.                               (4.2)
```

Hence the support-hull rank changes from `5` to `6`.  Nevertheless
`Sbar(V_C)` is not the full coordinate span.  The antipode preserves dimension
vector, while `(V_C)_(dim b)=0`; consequently

```text
(Sbar(V_C))_(dim b)=0,
```

whereas the full coordinate span contains `u_b`.  More generally, if
`Sbar(V_C)=V_D` for a coordinate set `D`, (4.2) forces `D` to contain all six
indecomposables, and the degree-`b` component gives an immediate contradiction.

This yields a precise projection verdict.

1. The canonical support/hull projection is defined, but changes OP rank
   `5 -> 6`.
2. Any support-faithful projection (one which records every indecomposable
   summand of every nonzero final Hall coefficient) has the same failure.
3. The input-dependent truncation deleting every basis module with a `b`
   summand sends (3.3) merely to `q^(-2)u_(x+y)` and (3.7) to
   `-q^(-1)u_x`.  It returns to the original coordinate set `C`, which is not
   submodule-closed because `b <= x`; it therefore does not reverse the OP
   closure side.

Any surviving projection would have to discard or identify genuinely nonzero
**final** basis coefficients, depend on more than Hall support, and separately
prove preservation of `|C|`.  No Hopf identity supplies those properties.
This does not logically rule out an independently constructed signed aggregate
projection, but it rules out the natural support and truncation projections.

## 5. D4 conceptual control

Let `Q` be any orientation of the `D4` tree and choose any arrow `i -> j`
(reverse the labels if the arrow points the other way).  Representations
supported on `{i,j}` form an extension-closed `A2` subcategory.  Let `e_(ij)`
be its nonsplit arrow representation, and let

```text
C_simp={the four vertex simples of D4}.
```

This coordinate set is both quotient-closed and submodule-closed.  The embedded
`A2` calculation (2.1) gives

```text
Sbar(u_(S_i+S_j))=q^(-1)(u_(S_i+S_j)+u_(e_ij)).           (5.1)
```

Thus its support hull already has at least five generators instead of four.
The image degree `dim S_i+dim S_j` is one-dimensional, whereas the coordinate
span containing `S_i,S_j,e_ij` has two independent basis vectors in that
degree.  Hence the final antipode image is noncoordinate on hereditary `D4`
without using a flag statistic or a particular orientation.  This is compatible
with, and conceptually prior to, the independent D4 mismatch of full
right/left coordinate-ideal flags.

## 6. What is actually defined beyond hereditary categories

The Hopf formula above is not available for an arbitrary representation-finite
algebra.  The checked Green/Xiao source starts with the hereditary category
`mod kQ` (`references/items/arxiv/1609.03678/source/arxiv.tex`, lines
214--225).  Heredity is what permits Green compatibility with the Euler form.

There is a precise derived candidate, but it does not provide the missing
structure.  Toën, *Derived Hall Algebras*, arXiv:math/0501343v4, defines
`DH(T)` for a dg category with finite total `Ext`; the theorem constructs an
associative unital multiplication

```text
mu: DH(T) tensor DH(T) -> DH(T).
```

See local source
`references/items/arxiv/math-0501343v4/source/d-hall.tex`, lines 48--61,
122--139, and 500--522.  The defined object there has no coproduct in its
data, hence no convolution inverse and no antipode to apply to a coordinate
coideal.  This is not a claim that no enhancement could ever exist; it is the
exact statement that **the named Toën derived Hall algebra supplies only the
algebra half needed here**.

It also does not cover all of OP in a way that contains the required module
basis.  For the representation-finite dual-number algebra

```text
A=k[epsilon]/(epsilon^2),
```

the simple module `S` has `Ext_A^n(S,S) isomorphic to k` for every `n>=0`.
Consequently a dg enhancement containing `D^b(mod A)` and `S` fails the
total-Ext finiteness hypothesis.  One can instead feed the one-object dg
category `A` itself into Toën's construction, but its Hall basis then consists
of perfect `A`-complexes; the nonprojective simple `S` is not perfect.  Thus
that defined algebra omits an indecomposable generator of the OP coordinate
system rather than extending it.

Finally, moving to periodic complexes does not remove the scope issue.  The
checked root-category construction of Haicheng Zhang, *Hall algebras associated
to root categories*, arXiv:2210.12351v3, assumes throughout that `A` is a
finitary hereditary abelian category and proves an associative algebra/Drinfeld
double realization; its discussion of Bridgeland and semi-derived complex Hall
algebras has the same hereditary input.  See local source
`references/items/arxiv/2210.12351v3/source/13958.tex`, lines 82--109.

Therefore “use the derived/complex Hall antipode for a general
representation-finite algebra” is presently not a defined continuation of
this route.  One would first need a functorial coalgebra compatible with the
derived Hall multiplication, an antipode, a module-heart coordinate embedding,
and then a coordinate-rank projection theorem.  The first two pieces are
already absent in the general Toën object, while the hereditary specialization
fails the last piece by (3.3)--(5.1).

## 7. Reproducible calculation

The exact flag and automorphism enumeration is independently reproduced by

```text
experiments/op-invariance/hall_antipode_small.py
```

with paired outputs

```text
data/op-invariance/hall_antipode_small.json
results/op-invariance/hall_antipode_small.md
```

and command

```bash
bash tools/uv-run python experiments/op-invariance/hall_antipode_small.py --fields 2,3
```

The script enumerates actual subrepresentation flags and automorphism groups,
uses top-to-bottom factor order and the strict `i<j` Euler exponent in (1.1),
and computes exact rational coefficients.  It checks (2.1)--(3.3) over
`GF(2)` and `GF(3)`; the proof above establishes (3.3) for every prime power.
The untwisted expansion is also emitted as a convention control but is not used
for the extended-Hopf conclusion.

## Proposed ledger changes

1. Record as `proved/agent` the exact hereditary Hall-antipode obstruction:
   for `A3`, `C={S1,S3,M12,M23,M123}` and
   `[u_(S2+M123)] Sbar(u_(M12+M23))=-(q-1)/q^2`, so the omitted type survives
   the full signed sum.
2. Record that the coordinate support hull of this antipode image has rank
   `6`, not `5`, while the image itself is noncoordinate by dimension grading;
   thus support-faithful/hull projections cannot preserve OP rank.
3. Record the local D4 control: the all-simple coordinate state contains an
   embedded A2 degree whose final antipode is a noncoordinate line.
4. Narrow the Hall route's remaining scope: a continuation requires a new,
   non-support-faithful signed projection theorem.  Toën's general derived Hall
   algebra is only an associative unital algebra as defined and supplies no
   antipode; checked root/complex Drinfeld-double constructions retain the
   hereditary hypothesis.
