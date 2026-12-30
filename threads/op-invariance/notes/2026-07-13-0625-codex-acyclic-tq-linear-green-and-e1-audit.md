Date: 2026-07-13 06:25 JST
Agent: codex
Type: proof

# Acyclic translation quivers: linear Green criterion, the sectional diamond obstruction, and exhaustive ordered E1 audit

## 0. Outcome

This task started from the exact acyclic translation-incidence census in
`2026-07-13-0255-codex-genuine-tq-orbit-class-and-q5-audit.md`.  It gives one
structural theorem and one sharp correction, but not the desired full acyclic
profile theorem.

Let `Gamma` be a finite acyclic marked translation multiquiver, with injective
partial translation `tau` and

```text
mult(y->x)=mult(tau x->y)
```

at every nonprojective `x`.  For `D` a deleted set, use the old projectives in
`D` as the factor-ladder wall and retain `tau_D x` exactly when the internal
middle at `x` is nonzero, as in Iyama's factor-tau rule.

> **Theorem AG (acyclic linear Green criterion).**  Process `D` in any
> topological order and define `g_D(x)=0` outside `D`.  For `x in D`, put
>
> ```text
> g_D(x)=1+sum_(y->x, y in D) mult(y->x) g_D(y),       x old projective;
> g_D(x)=0,                                            x nonprojective,
>                                                       no internal predecessor;
> g_D(x)=sum_(y->x, y in D) mult(y->x) g_D(y)
>        -g_D(tau x),                                  otherwise,
> ```
>
> where the last term is zero if `tau x` is outside `D`.  Then
>
> ```text
> ladder_good_Gamma(D)  iff  g_D(x)>0 for every x in D.             (AG)
> ```
>
> The dual statement uses reverse topological order, old injectives, and
> `tau^-1`.

Thus the entire positive-part ladder can be replaced, in acyclic scope, by
one triangular linear solve.  Equivalently, `g_D` is the old-projective wall
row sum of the inverse factor Euler matrix.  This is stronger than a bounded
corank pattern statement and does not require additive-length feasibility of
the ambient synthetic TQ.

The tempting further simplification to existence of a sectional path is
false.  Its first failure has six vertices: two nonsectional paths through one
mesh leave a one-dimensional quotient.  This is exactly the phenomenon a
path-reachability model loses.

Separately, I subjected the newly proved ordered E1 theorem to the entire
acyclic equality-orbit corpus.  Every one of the 184,608 defined ordered
matrices agrees.  The only two undefined raw cases have a nonunique `q5` exit
inside a transitive triangle; after CBHR all 48,947 matrices are defined and
equal.  The A0--A4 and positive-additive tiers also have zero failures.

Permanent artifacts are

```text
experiments/op-invariance/genuine_tq_orbit_class_hunt.py
data/op-invariance/acyclic_tq_linear_ladder_audit.json
results/op-invariance/acyclic_tq_linear_ladder_audit.md
data/op-invariance/acyclic_tq_ordered_e1_audit.json
results/op-invariance/acyclic_tq_ordered_e1_audit.md.
```

Commands:

```bash
bash tools/uv-run python \
  experiments/op-invariance/genuine_tq_orbit_class_hunt.py \
  --acyclic-green-audit-only

bash tools/uv-run python \
  experiments/op-invariance/genuine_tq_orbit_class_hunt.py \
  --ordered-e1-audit-only
```

## 1. Proof of Theorem AG

### 1.1 The factor mesh category

Fix `D`.  Restrict arrows to `D`.  If `x,tau x in D`, retain the factor
translation at `x` precisely when at least one predecessor of `x` lies in
`D`; otherwise `x` is a new factor projective.  This is the factor rule in
Iyama, *tau-Categories II*, 1.4(2)(3).  The resulting mesh category `C_D` is
a tau-category.  Because every arrow strictly raises a topological order,
its radical is nilpotent, so `C_D` is artinian.

Write `P_0=P_Gamma cap D` for the **old** deleted projectives.  Iyama's
radical-layer/ladder formula (*tau-Categories I*, 7.2) gives

```text
ladder from x hits P in P_0
  iff C_D(P,x) is nonzero.                              (1.1)
```

Indeed the multiplicity of `P` in the `n`-th ladder item is the multiplicity
of the simple at `P` in the `n`-th radical layer of the representable at
`x`.  Artinianness makes the sum finite.

### 1.2 Coverage forces strictness

Assume every ladder is covered by `P_0`.  Over a splitting field define

```text
c(x)=sum_(P in P_0) dim C_D(P,x).                       (1.2)
```

By (1.1), `c(x)>0` for every `x`.

Evaluate a right tau-sequence at each `P`.  The representable sequence is
right exact.  Therefore

```text
c(x)-c(theta_D x)+c(tau_D x) >= 0                      (1.3)
```

at every vertex; the surplus is the kernel dimension of the first map,
plus the one-dimensional top when `x=P in P_0`.  Hence `c` is a positive
right additive function in Iyama's sense.  The implication

```text
tau-category with a right additive function  =>  strict tau-category
```

is Theorem XBA `(4)=>(3)` in the local TeX
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, with the proof at
lines 555--563.  Thus `C_D` is strict.

Strictness kills the kernel surplus in (1.3).  Consequently `c` satisfies
exactly

```text
c(x)=1_(x in P_0)+c(theta_D x)-c(tau_D x).             (1.4)
```

The topological triangular system (1.4) has a unique solution.  It is the
vector `g_D` in Theorem AG.  Hence `g_D=c>0`.

### 1.3 A positive triangular solution forces coverage

Conversely assume `g_D(x)>0` for every `x in D`.  An internal
nonprojective source is impossible, since its displayed value is zero.
Thus every selected nonprojective has the factor mesh used in the third
line of `(AG)`.

The same equations say that `g_D` is a positive right additive function on
`C_D`: its right defect is one at an old projective, zero at a new factor
projective, and zero on every nonprojective mesh.  Iyama's theorem again
makes `C_D` strict.  In a strict artinian mesh category, the vector

```text
h(x)=sum_(P in P_0) dim C_D(P,x)
```

satisfies the same triangular system (1.4), hence `h=g_D`.  Positivity of
`g_D(x)` gives a `P in P_0` with `C_D(P,x)!=0`; by (1.1), the ladder of `x`
hits the old wall.  This proves `(AG)`.  Reversal gives the S statement.

### 1.4 Empty ambient meshes

The computational census uses the weak incidence convention and separately
marks Brenner's nonempty-mesh condition.  This causes no gap.  If an
originally nonprojective `x` has no internal predecessor, its first ladder
item is zero, so no good `D` contains it.  The linear rule also assigns zero.
After excluding such a member, the selected factor is a genuine nonempty
mesh tau-category to which the proof above applies.

## 2. Why sectional reachability is too small

Consider the acyclic translation quiver

```text
0->1->3->4,
0->2->3->5,

tau(3)=0, tau(4)=1, tau(5)=2.
```

On the reversed side take `D={0,1,2,3}`.  Its old projective wall is `3`,
and the two paths to `0` are

```text
3->1->0,                 3->2->0.
```

Both are nonsectional because `tau_op(0)=3`.  Nevertheless the ladder is

```text
lambda_0(0)=0,
lambda_1(0)=1+2,
lambda_2(0)=3+3-3=3,
```

so it reaches the old projective with multiplicity one.  Equivalently, two
paths modulo the single mesh relation leave dimension one.  The linear
values on `D` are `(1,1,1,1)`.

The permanent sweep proves vertex-minimality within connected acyclic
multiplicity-free translation-incidence presentations: there is no
sectional/ladder disagreement through five vertices, while there are 32
subset-side disagreements at six vertices.  Thus a proof based only on
sectional-path existence cannot establish the acyclic profile theorem.

## 3. Exact linear audit

The exhaustive scopes are:

| multiplicity | vertices | presentations | subset-side checks | linear misses |
|---:|---:|---:|---:|---:|
| `<=1` | `n<=6` | 184,610 | 23,361,232 | 0 |
| `<=2` | `n<=5` | 199,808 | 12,721,888 | 0 |

Total: 36,083,120 exact subset-side comparisons, including both reversal
sides.  Every factor ladder terminates in these acyclic scopes.

The committed real controls give zero misses on every subset of both sides:

| control | vertices | subset-side checks |
|---|---:|---:|
| A3 fork | 6 | 128 |
| A3 line | 6 | 128 |
| A3 radical-square-zero | 5 | 64 |
| D4 star | 12 | 8,192 |

These checks are proof diagnostics only; Theorem AG is Section 1.

## 4. Direct sums and the already solved no-interaction class

If `Gamma=Gamma_1 disjoint_union Gamma_2`, every factor ladder stays in one
component and the old wall is the disjoint union of the component walls.
Therefore

```text
ladder_good_Gamma(D)
 iff ladder_good_Gamma1(D cap Gamma_1)
     and ladder_good_Gamma2(D cap Gamma_2),

LP_Gamma(q)=LP_Gamma1(q) LP_Gamma2(q).                  (4.1)
```

Reversal also acts componentwise.  Consequently the one-tau-component
theorem in
`2026-07-13-0236-codex-one-two-tau-component-coverage-theorem.md`
immediately extends to any disjoint union of one-component systems.  In
particular, an acyclic counterexample must have genuine arrows coupling
distinct tau-components.  The permanent A3-fork plus isolated-A1 control
checks the coefficient convolution exactly.

This does **not** settle A3 or D4 by pure TQ arguments: their real AR controls
have interacting tau-components.  Their profile checks above only confirm
the linear dictionary and handedness.

## 5. Exhaustive ordered E1 audit

Use the literal implementation

```text
E=-M2-M3+M5+M6
```

in ordered sigma-arrow-orbit coordinates, with S arrows transposed back.
The exhaustive multiplicity-free corpus gives:

| tier | structures | defined | equal | undefined | ordered pairs | misses |
|---|---:|---:|---:|---:|---:|---:|
| translation incidence | 184,610 | 184,608 | 184,608 | 2 | 9,677,781 | 0 |
| Brenner nonempty | 33,838 | 33,837 | 33,837 | 1 | 2,023,964 | 0 |
| CBHR/no transitive triangle | 48,947 | 48,947 | 48,947 | 0 | 1,462,464 | 0 |
| A0--A4 | 5,520 | 5,520 | 5,520 | 0 | 163,357 | 0 |
| A5 positive additive | 8 | 8 | 8 | 0 | 29 | 0 |
| H1/H2 | 8 | 8 | 8 | 0 | 29 | 0 |

The two raw undefined presentations are the two handed versions of a
nonunique fed exit.  In the smallest stored one, the candidate satellite
has both `3->5` and `4->5` while the hook contains `3->4`; hence the
transitive triangle is visible literally.  CBHR removes both undefined
cases.

The CBHR sector breakdown is:

| hook/satellite sector | ordered pairs | nonzero pairs | misses |
|---|---:|---:|---:|
| chain `L=2`, diagonal | 11,898 | 0 | 0 |
| chain `L=2`, foreign chain | 38,072 | 0 | 0 |
| chain `L=3`, diagonal | 594 | 594 | 0 |
| chain `L=3`, foreign chain | 1,224 | 250 | 0 |
| chain `L=4`, diagonal | 30 | 30 | 0 |
| chain `L=4`, foreign chain | 28 | 4 | 0 |
| chain `L>=5`, diagonal | 2 | 2 | 0 |
| chain `L>=5`, foreign | 0 | 0 | 0 |
| cyclic hook | 0 | 0 | 0 |

Thus this exact acyclic scope strongly audits the short rows and the long
diagonal.  It contains no long foreign row and, necessarily for an acyclic
arrow quiver, no cyclic hook row.  Those zeros are absence-of-scope, not
positive evidence for those sectors; the 18 genuine AR controls in
`2026-07-13-0340-codex-ordered-e1-independent-audit.md` remain the relevant
folded/foreign/cyclic audit.

No filtered counterexample to the ordered E1 theorem was found.

## 6. What remains open

The acyclic profile pattern is still not proved.  Theorem AG replaces the
nonlinear ladder by the triangular condition

```text
g_D>0
```

on each principal factor, but showing that the number of positive right-wall
solutions equals the number of positive left-wall solutions is still the
support-graded principal-cone theorem in this acyclic mesh class.  Declaring
that equality after merely renaming it would violate the equivalent-gap
rule.

The structural gain is exact: no positive-part history or path-language
state is needed in acyclic scope.  A next attack should use the topological
factorization of these triangular wall solves, or a Nakayama/toppling
bijection between their positive supports.  The six-vertex diamond says the
local state must retain mesh **rank**, not only existence of sectional paths.

## Proposed ledger changes

None without owner instruction.  If recorded:

1. add Theorem AG as `proved/agent`, with the Iyama right-additive/strictness
   proof in Section 1;
2. record the exact 36,083,120-check linear audit and A3/D4 controls as
   supporting computation, not proof input;
3. record the six-vertex sectional-diamond shortcut as refuted, with the
   paired script/data certificate;
4. append the exhaustive ordered E1 adversarial audit, explicitly noting
   that the long-foreign and cyclic sectors have zero scope here.
