Date: 2026-07-15T13:04:23+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, auslander-differentials, exact-euler-characteristics

# Owner-bordered bar Schur transfer is conditional, and the automatic completion fails

## Outcome

The wave-five Schur-complement gate has a clean algebraic realization, but the
current owner/bar data do not determine the extra boundary maps needed to use
it categorically.

For an acyclic based bar block `A`, owner boundary maps `B,C`, and a primary
owner map `H`, the bordered differential

```text
T=[A B; C H]
```

has effective owner map and relative determinant

```text
H_eff=H-C A^-1 B,
det(T)/det(A)=det(H_eff).                                (0.1)
```

When `B,C` are supplied as genuine maps and transported with the complex,
(0.1) is invariant under internal basis change and under a unit stabilization
on which the border is zero.  This is the exact surviving formal mechanism.

On the fixed crossing `(8,7)` block, the smallest coefficient-one owner
border produces the missing `(9,5)` entry and determinant `1`.  It does not
extend to a categorical automatic rule:

1. recomputing “coefficient one on every path basis vector” after a harmless
   basis change changes the bordered determinant from `1` to `0`;
2. applying the same rule to an adjoined unit pair also changes `1` to `0`;
3. the other owner-`9` endpoint complexes occupy several bar degrees, and
   their coefficient-one vectors/functionals fail the cycle/cocycle equations
   needed to be boundary maps in a complete chain complex;
4. neither dimension specialization nor Boolean support gives a universal
   unweighted `q=1` determinant normalization.

Thus the endpoint-uniform coefficient-one bordered-bar/torsion class is
refuted.  A genuinely owner-coupled route survives only if new categorical
data construct the boundary chain maps `B,C` before cancellation—for example,
actual owner hammock presentations with their tangent/boundary maps.  Merely
declaring the selected crossing occurrence to be the border makes it extra
transported presentation data, not an invariant extracted from the existing
owner supports.

The permanent certificate is

```text
experiments/op-invariance/owner_coupled_bar_schur_no_go.py
data/op-invariance/owner_coupled_bar_schur_no_go.json
results/op-invariance/owner_coupled_bar_schur_no_go.md.
```

It also extends
`experiments/op-invariance/auslander_bar_owner_differential_probe.py`
and its paired artifacts with the complete owner-`9` endpoint differential
profiles and the cycle/cocycle audit.

## 1. The complete graded data which must be coupled

### 1.1 Hereditary A4

After contracting bar boundaries, hereditary A4 has the complete graded
minimal owner model

```text
H_A4(t)=
[1+t^2   0       0     ]
[1       t^2     0     ]
[0       1       1+t^2 ].                              (1.1)
```

The degree-zero part is

```text
[1 0 0]
[1 0 0]
[0 1 1],                                               (1.2)
```

from contact/Hom lines, while the degree-two part is the identity matrix of
the three actual AR-relation lines.  The differential on this contracted
homology model is zero.  Keeping the two degrees separate is canonical.
Identifying them by `t=1` is not a bar-chain isomorphism; it merges distinct
owner copies and is already extra normalization data.

### 1.2 Crossing

Use owner orders

```text
D=(0,4,9),                 E=(5,11,12).
```

The complete primary graded homology model is

```text
H_cross(t)=
[1+t   1     0     ]
[0     1     1+t^2 ]
[0     0     0     ].                                  (1.3)
```

Its owner-`9` homology row is zero, but the chain row is not.  The complete
endpoint dimensions are

```text
(8,7): B_2,B_3                 = 2,2;
(3,7): B_3,B_4,B_5,B_6         = 6,18,18,6;
(4,7): B_2,B_3,B_4,B_5,B_6     = 1,8,19,18,6.           (1.4)
```

The regenerated QPA artifact constructs every differential, verifies
`d^2=0`, and obtains zero homology in every displayed degree.  The long two
rows matter for completeness: a single owner generator in one degree cannot
attach to all groups in (1.4) by a degree-`-1` differential.  Shifted owner
copies are unavoidable.

More basically, if a new owner generator maps to a vector `b in K_r`, the
chain condition requires `d b=0`.  If a functional `c:K_r->k` maps to an
owner generator, it must kill incoming boundaries.  On the `(3,7)` and
`(4,7)` rows the direct coefficient-one vectors and functionals fail these
cycle/cocycle tests on the interior differentials.  Therefore “attach every
path once” does not even define the requested complete owner-coupled chain
complex.  Adding further owner differentials could repair `d^2=0`, but those
maps are precisely new boundary data not contained in the singleton witness
sets.

## 2. The smallest valid local Schur block

The exceptional two-term `(8,7)` endpoint has ordered bases

```text
B_3=(x,y),                 B_2=(A_0,B_0),
```

and differential

```text
A=[1 1; 0 1].                                         (2.1)
```

Here `x=[alpha|beta|gamma]`, `y=[alpha'|beta'|gamma]`,
`A_0=[(beta alpha)|gamma]`, and
`B_0=[alpha'|(gamma beta')]`, as in the wave-five audit.

Forget bar degree only for this local `q=1` border.  The primary unweighted
owner support is

```text
H=
[1 1 0]
[0 1 1]
[0 0 0].                                               (2.2)
```

The smallest complete-incidence choice attaches the `E=5` owner to both
`B_2` basis vectors and both `B_3` basis vectors to `D=9`:

```text
B=[1 0 0; 1 0 0],
C=[0 0; 0 0; 1 1].                                    (2.3)
```

Over `GF(2)`, (0.1) gives

```text
H_eff=
[1 1 0]
[0 1 1]
[1 0 0],                                               (2.4)

det A=det H_eff=det T=1.                               (2.5)
```

Thus the Schur complement genuinely can turn contractible bar data into an
effective owner edge once border maps have been chosen.  This is stronger
than the endpointwise homology construction and explains exactly why wave
five kept the coupled route open.

### Lemma 2.1 (transported-border invariance)

If an internal change of bases sends

```text
A'=U A V,             B'=U B,             C'=C V,
```

then

```text
C' (A')^-1 B'=C A^-1 B.                                (2.6)
```

Likewise, adjoining `k --1--> k` to `A` and extending `B,C` by zero leaves
(0.1) unchanged.

#### Proof

Substitute `(A')^-1=V^-1 A^-1 U^-1` in (2.6).  The stabilization statement
is the same block calculation.  QED

Hence relative torsion is sound for an **already bordered** based complex.
The missing theorem is construction of the border, not Schur algebra.

## 3. Basis and stabilization failure of the automatic border

Take the internal basis change

```text
y_new=x+y,             V=[1 1;0 1].                    (3.1)
```

Then `A'=A V=I`.  Transporting (2.3) gives

```text
C'=C V=[0 0;0 0;1 0],
```

and Lemma 2.1 preserves (2.4) and determinant `1`.  If one instead reruns the
unweighted prescription “put coefficient one on every current basis vector,”
one resets `C'` to `[0 0;0 0;1 1]`.  The Schur contribution becomes zero,
`H_eff` reverts to (2.2), and the bordered determinant is zero.

This is not only a mixing-basis pathology.  Under independent diagonal
rescaling, the raw determinants have incompatible characters.  Scaling `x`
by `lambda` gives

```text
(det T,det A) -> (lambda det T,lambda det A),
```

whereas scaling `y` gives

```text
(det T,det A) -> (det T,lambda det A).                  (3.2)
```

Thus a monomial normalization `(det T)^r(det A)^s` is invariant under both
only if

```text
r+s=0,       s=0,       hence r=s=0.                    (3.3)
```

The paired exact rational test uses `lambda=2` and records determinant pairs
`(-2,2)` and `(-1,2)`.

Unit stabilization is decisive even in characteristic two.  Extend `A` by a
new unit pair.  If its border is zero, Lemma 2.1 preserves the repaired matrix.
If the automatic complete-incidence rule attaches the new pair to the same
owners with coefficient one, its Schur contribution is another `1`; over
`GF(2)` it cancels (2.4)'s new entry.  The determinant again changes from
`1` to `0`.  No multiplication by a nonzero torsion normalization can repair
a zero/nonzero change.

One can instead select only the original occurrence `x->A_0`.  The resulting
border also gives (2.4), and it remains valid if transported as additional
based data and extended by zero.  But the unbordered bar complex and endpoint
sets do not specify the functional selecting `x`, its compatible vector
`A_0`, or their behavior under presentation change.  Calling them the border
assumes the missing owner-chain construction.

## 4. Exact `q=1` normalization obstruction

There are two immediate scalar normalizations.

### Dimension specialization

Setting `t=1` and adding dimensions gives

```text
A4:       [2 0 0; 1 1 0; 0 1 2],       determinant 4;
crossing: [2 1 0; 0 1 2; 1 0 0],       determinant 2.   (4.1)
```

The second matrix includes the local Schur repair.  Turning both values into
the same unweighted indicator requires case-dependent division.  The factors
are products along the chosen determinant matching, so using them as a
normalization presupposes the matching which the construction was meant to
produce.

### Boolean support specialization

Replacing every nonzero graded entry by `1` gives determinant `1` on both A4
and repaired crossing.  It is not a universal determinant mechanism.  The
mandatory equioriented-A3 owner support is the matchable graph `K_(2,2)`:

```text
[1 1]
[1 1],                                                    (4.2)
```

whose determinant is zero.  Replacing support edges by independent generic
variables restores a nonzero determinant exactly when a perfect matching
exists; this is Characteristic Hall in independent variables, not a shared-
coefficient categorical differential.

Consequently neither dimension, support, nor a power of internal torsion
normalizes the automatic border to the required presentation-independent,
unweighted `q=1` owner indicator.

## 5. Exact no-go class and surviving gate

The refuted class consists of constructions with all of the following
features:

1. the internal complex is the normalized radical-bar complex on the selected
   endpoint witnesses;
2. there is one unshifted owner line per `d in D` and `e in E`;
3. owner boundary maps are reconstructed solely from endpoint/path-basis
   incidence by assigning coefficient one to every selected basis direction;
4. unit stabilizations are treated by the same incidence rule;
5. the `q=1` scalar is a raw/relative determinant, a monomial normalization by
   internal torsion, dimension specialization, or Boolean support determinant.

This class fails before any universal theorem: it is not a complete graded
chain complex on the long crossing rows, and its smallest valid local block is
basis- and unit-stabilization-dependent.

The no-go does not cover a categorical owner extension which supplies:

1. shifted owner complexes rather than one line;
2. actual cycle/cocycle boundary maps `B,C` satisfying `d^2=0`;
3. presentation-compatible bases or determinant-line data;
4. zero extension on artificial unit pairs;
5. a proof that its final `q=1` determinant-line/nonvanishing statistic is the
   unweighted owner indicator.

Such data could come from a genuine hammock/Cokernel-Complex presentation;
the singleton witness supports alone do not contain them.  Formula (0.1)
would then be the correct local cancellation law.  This is a materially
narrower remaining gate than “try based torsion”: construct the owner boundary
complex itself.  OP, weak OP, Characteristic Hall, and cross-rank purity remain
open.

## 6. Verification and status

The commands

```text
uv run python experiments/op-invariance/auslander_bar_owner_differential_probe.py
uv run python experiments/op-invariance/owner_coupled_bar_schur_no_go.py
```

regenerate both paired packages.  They verify the full crossing endpoint
differentials, chain conditions, acyclicity, cycle/cocycle obstruction,
bordered Schur matrices, basis transport/recomputation split, unit
stabilization split, rescaling characters, and all three `q=1` controls.

Exact status:

- `proved/agent`: transported-border Schur invariance, the grading/cycle-
  condition requirements, and the scoped automatic-border no-go;
- `verified-computationally`: all fixed A4/crossing matrices, complete
  crossing owner-`9` endpoint profiles, and equioriented-A3 normalization
  discriminator over the stated fields;
- `refuted`: endpoint-uniform coefficient-one owner border with one owner line,
  and its raw/internal-torsion/dimension/support determinant normalizations;
- `open`: a categorical shifted owner boundary complex, its based/determinant-
  line normalization, Characteristic Hall, cross-rank purity, weak OP, and OP.

## Proposed ledger changes

- Record (0.1) as the exact conditional Schur law for a genuinely bordered
  owner complex, not as a construction of that border.
- Retire the endpoint-uniform coefficient-one border class by the basis,
  unit-stabilization, long-row chain-condition, and `q=1` normalization
  failures above.
- Sharpen O9's surviving target from generic “owner-coupled torsion” to the
  construction of shifted categorical owner boundary complexes with actual
  cycle/cocycle maps and a determinant-line normalization.  Do not restart
  scalar support/path incidence without such data.
