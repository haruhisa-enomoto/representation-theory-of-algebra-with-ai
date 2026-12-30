Date: 2026-07-11 22:03 JST
Agent: codex
Type: proof

# The coordinate-quotient transpose retains the differential, but both native coordinate shadows collapse

## Outcome

This note tests the TRACE-FILTRATION / TRANSPOSE route toward weak OP.  There
is a canonical and fully faithful place to put every quotient-closed state:
if

```text
Gamma = End_A(G)^op,   I_C = Gamma e_C Gamma,   B_C = Gamma/I_C,
```

then `(B_C,e_C Gamma)` is a support-tau-tilting pair over the Auslander
algebra.  The standard transpose duality sends it to a support-tau-tilting
pair over `Gamma^op`.  This packages exactly the embedded trace presentation

```text
0 -> I_C -> Gamma -> B_C -> 0,                        (0.1)
```

so it does not have the information loss of `C |-> Sub(G/t_CG)`.

The obstruction is equally exact: the transposed pair is almost never a
coordinate-quotient pair.  Its two canonical **projective** coordinate labels
are

```text
C                    on the module side,
C^perp={Y:Hom_A(C,Y)=0} on the projective-pair side.   (0.2)
```

The first label is not generally S-closed; its native target shadow is
`cl_S(C)`.  The second is S-closed, but loses states.  Even retaining the
ordered pair

```text
(cl_S(C), C^perp)                                      (0.3)
```

is not injective: its exact image sizes are `21/24` on hereditary A3,
`90/192` on hereditary D4, and `12/20` on the `x^3` lollipop.  Thus the
nonprojective transpose together with its presentation differential carries
essential information.  Retaining that information leaves the coordinate
locus; forgetting it does not give an injection into `L_S(A)`.

The A2 calculation makes the trace-filtration dichotomy visible without any
machinery.  The naive quotient collapses `{b}` and `{a,b}`; the associated
graded trace object collapses them even **with multiplicities**; retaining the
unsplit filtered object distinguishes them, but that object lives in an arrow
category rather than in `mod A`.  The Auslander-algebra transpose is the
canonical two-term version of precisely this last option.

No weak-OP theorem or counterexample is claimed.  What is closed is the
canonical coordinate shadow of the full transpose, not every conceivable
nonlinear use of its differential.

## 1. Coordinate quotients give support-tau-tilting pairs

Let `A` be representation-finite over a field, use right modules, and put

```text
G = direct-sum_(X in ind A) X,
Gamma = End_A(G)^op.
```

For `C subset ind A`, let `e=e_C`, `I=Gamma e Gamma`, and `B=Gamma/I`.
The rejective/trace-ideal criterion gives

```text
C in L_Q(A)  <=>  I_Gamma is projective.              (1.1)
```

Assume this condition.  Then

```text
Fac B = {N in mod Gamma : N I=0}.                      (1.2)
```

Indeed every quotient of a sum of copies of `B` is annihilated by `I`, and
every finitely generated `Gamma/I`-module is a quotient of a finite free
`B`-module.  If `N I=0`, then every homomorphism `f:I->N` is zero: since the
idempotent ideal satisfies `I=I^2`, write `x=sum y_r z_r` with
`y_r,z_r in I`; right-linearity gives

```text
f(x)=sum f(y_r) z_r=0.                                 (1.3)
```

Applying `Hom_Gamma(-,N)` to the projective presentation

```text
0 -> I -> Gamma -> B -> 0
```

therefore gives

```text
Ext^1_Gamma(B,Fac B)=0.                                (1.4)
```

By the standard Auslander--Smaloe tau-rigidity criterion, (1.4) says that
`B` is tau-rigid.  Moreover

```text
Hom_Gamma(e Gamma,B)=B e=0.                            (1.5)
```

The coordinate fact `e_j in I iff j in C` shows that `B` has exactly one
indecomposable summand `e_jB` for every `j notin C`, while `e Gamma` has one
indecomposable projective summand for every `j in C`.  The pair

```text
T_C=(B_C,e_C Gamma)                                    (1.6)
```

is consequently a basic support-tau-tilting pair.  Notice that (1.2)--(1.4)
use quotients of arbitrary finite sums, not quotients of single modules.

This gives an injection from `L_Q(A)` into a standard, self-dual finite
structure: `B_C` has annihilator exactly `I_C`, so it recovers `C`.

## 2. What the transpose sees on its two projective sides

Write `(-)^*=Hom_Gamma(-,Gamma)` and split

```text
B_C=(B_C)_pr direct-sum (B_C)_np
```

into its projective and nonprojective summands.  The usual transpose duality
on support-tau-tilting pairs is

```text
T_C^dagger =
 ( Tr((B_C)_np) direct-sum (e_C Gamma)^*,
   ((B_C)_pr)^* ).                                    (2.1)
```

Equivalently, (2.1) is obtained by dualizing the minimal two-term projective
presentation and reversing its degrees.  The Auslander--Bridger transpose of
a nonprojective indecomposable, computed from a minimal presentation, is
again nonprojective.  Hence the visibly projective summands on the module
side of (2.1) are exactly

```text
(e_C Gamma)^* = Gamma e_C,                             (2.2)
```

with coordinate support `C`.

The other projective support has a useful intrinsic description.

### Proposition 2.1

The indecomposable projective summands of `B_C` are indexed exactly by

```text
C^perp={M_j in ind A : Hom_A(C,M_j)=0}.                (2.3)
```

#### Proof

For `j notin C`, the natural sequence is

```text
0 -> e_j I_C -> e_j Gamma -> e_j B_C -> 0.            (2.4)
```

The middle term is indecomposable projective and the last term is nonzero.
If `e_jB_C` is projective, (2.4) splits, so indecomposability forces
`e_jI_C=0`; the converse is immediate.  Since `I_C=Gamma e_C Gamma`,

```text
e_jI_C=0 <=> e_j Gamma e_C=0.                          (2.5)
```

Under `Gamma=End_A(G)^op`,

```text
e_j Gamma e_c isomorphic to Hom_A(M_c,M_j).            (2.6)
```

Thus (2.5) holds exactly when every map from every object of `C` to `M_j`
is zero.  For `j in C` the identity excludes this condition and `e_jB_C=0`,
so (2.3) covers all indices.  QED.

The set `C^perp` is automatically submodule-closed: if `X` embeds in `Y` and
`Hom_A(C,Y)=0`, composition with the embedding shows `Hom_A(C,X)=0`.  Thus
the two canonical projective-coordinate shadows of (2.1) inside the original
module category are

```text
cl_S(C),       C^perp.                                 (2.7)
```

This also explains the rank-five A2 Hom-incidence matrix in
`2026-07-11-2127-q1-hall-augmentation-no-go.md`: Hom orthogonality is not an
ad hoc shadow; it is precisely the projective-pair support of the canonical
transpose.

## 3. A2: full two-term data are necessary and noncoordinate

Let `A=k(1->2)` and write

```text
a=S1,  b=S2,  x=(k -> k),
```

so `x` has quotient `a` and submodule `b`.  The Auslander algebra is

```text
Gamma = k(1 -> 3 -> 2)/(the length-two path),          (3.1)
```

where vertices `1,2,3` correspond to `a,b,x`.  Put `P_i=e_iGamma`, and let
`T_i` and `L_i` be the right and left simples.

Take the quotient-closed state `C={a,b}`.  Then `B_C=T_3` and

```text
0 -> P_2 -> P_3 -> T_3 -> 0.                           (3.2)
```

For left projectives `Q_i=Gamma e_i`, dualizing (3.2) gives

```text
Tr(T_3)=coker(Q_3 -> Q_2)=L_2.                         (3.3)
```

Therefore

```text
T_C^dagger=(L_2 direct-sum Q_1 direct-sum Q_2,0).      (3.4)
```

This is not a coordinate-quotient pair.  A coordinate pair with zero
projective-pair component must have empty killed coordinate and hence module
component the left regular module `Q_1+Q_2+Q_3`; (3.4) contains the
nonprojective `L_2` instead of `Q_3`.  Thus the canonical transpose leaves
the coordinate locus already in hereditary A2.

The trace filtration shows exactly why.  For `G=a+b+x`, all-Hom traces give

```text
t_{ {b} }(G)=b+b,             G/t_{ {b} }(G)=a+a,
t_{ {a,b} }(G)=a+b+b,         G/t_{ {a,b} }(G)=a.      (3.5)
```

Hence

```text
Sub(G/t_{ {b} }G)=Sub(G/t_{ {a,b} }G)={a}.             (3.6)
```

Even passing to the associated graded and retaining multiplicity does not
repair it:

```text
t_{ {b} }G direct-sum G/t_{ {b} }G
  isomorphic to a+a+b+b
  isomorphic to
t_{ {a,b} }G direct-sum G/t_{ {a,b} }G.               (3.7)
```

The two **filtered** objects in (3.5) are different because the marked trace
term is different.  But a filtered `A`-module is an object of a monomorphism
or Rees category, not a member of `mod A`; forgetting the mark gives (3.7),
while gluing the extension back gives the fixed object `G`.  Formula (2.1)
retains the mark as a two-term differential, and (3.4) shows the price: its
dual is not coordinate.

The two individual S-closed shadows also fail in A2:

- `cl_S({a,x})=cl_S({a,b,x})=ind A`;
- `{a,b}^perp=(ind A)^perp=empty`.

Their ordered pair happens to separate all six A2 states.  The next section
shows that this is only an A2 false positive.

## 4. Mandatory branching and lollipop controls

The fixed verifier is

```text
experiments/op-invariance/transpose_coordinate_shadow_probe.py
```

with paired outputs

```text
data/op-invariance/transpose_coordinate_shadow_probe.json
results/op-invariance/transpose_coordinate_shadow_probe.md
```

and command

```bash
bash tools/uv-run python experiments/op-invariance/transpose_coordinate_shadow_probe.py
```

It works over `GF(2)` with right modules.  Its Q closure is the span of all
Hom images from arbitrary direct sums, and its S closure is the independent
joint-kernel closure.  `perp` is computed from the actual nonzero Hom spaces.
The exact results are:

| algebra | `#L_Q` | image/max fiber of `cl_S C` | `C^perp` | join | meet | ordered pair (0.3) |
|---|---:|---:|---:|---:|---:|---:|
| A2 | 6 | 5/2 | 5/2 | 2/4 | 2/5 | 6/1 |
| hereditary A3 fork | 24 | 13/8 | 14/7 | 5/12 | 5/16 | 21/4 |
| hereditary D4, center source | 192 | 35/104 | 50/23 | 8/136 | 20/53 | 90/13 |
| `x^3` lollipop | 20 | 11/6 | 5/14 | 7/8 | 2/19 | 12/6 |

Here `join=cl_S(C union C^perp)` and
`meet=cl_S(C) intersection C^perp`; intersections of S-closed classes are
S-closed.  The JSON includes dimension, top, and socle vectors for every
index and one exact collision in every noninjective column.

Thus the first branching control already kills the pair of projective
shadows, D4 makes the information loss large, and the nonhereditary lollipop
independently kills it.  The probe is not evidence against weak OP: all four
algebras satisfy OP.  It is a test of a specific canonical projection from
the full transpose to native S-closed sets.

The independent flag obstruction gives a compatible stronger warning about
order.  Hereditary A3 has different cover profiles for `L_Q,L_S`, and D4 has
`110880` versus `103464` full flags.  A coordinate realization which
intertwined the involutive transpose in both directions and preserved (or
reversed) inclusion would give a poset isomorphism (or anti-isomorphism), and
is therefore impossible.  The full two-term transpose cannot have that kind
of coordinate incidence realization.

## 5. Route verdict

The route reaches a clean trichotomy.

1. **Forget the trace position.**  Quotients or associated gradeds collapse
   states already in A2, even with multiplicity.
2. **Retain the position/differential.**  The support-tau-tilting transpose
   is canonical and injective, but it leaves the coordinate-quotient locus
   already in A2.
3. **Project back to native coordinates.**  The two canonical projective
   shadows are `cl_S(C)` and `C^perp`; individually, by join/meet, and even as
   an ordered pair, they fail the A3/D4/lollipop battery.

A continuation would have to use the nonprojective transpose and its actual
differential in a nonlinear way and prove that its output is one canonical
S-closed **set**.  Neither support-tau-tilting duality nor trace filtration
supplies such a projection.  Simply asserting that some projection is
injective would be the desired weak-OP inequality, so it needs an independent
construction and proof.

## Proposed ledger changes

None without owner instruction.  If recorded as progress:

1. add the support-tau-tilting embedding (1.6) and Proposition 2.1 as
   `proved/agent`: the transpose's projective module/pair labels are exactly
   `C` and `C^perp`;
2. record the A2 noncoordinate transpose (3.4) and the multiplicity-preserving
   associated-graded collapse (3.5)--(3.7);
3. record the paired-shadow obstruction with exact scope A2/A3/D4/lollipop
   over `GF(2)`, explicitly as a blocked projection route rather than a WOP
   result.
