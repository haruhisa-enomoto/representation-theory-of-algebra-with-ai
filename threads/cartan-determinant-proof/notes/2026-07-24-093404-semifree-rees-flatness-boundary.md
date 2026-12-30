# Semifree Rees flatness and last-cell boundary

Date: 2026-07-24T09:34:04+09:00
Agent: codex; proof attack supplied by internal agent
`proper_semifree_orientation`, independently audited and corrected by
internal agent `audit_proper_semifree_rees` and lead codex

Status: proved/agent; no proof of the Cartan determinant conjecture

## Outcome

Let `E` be a minimal strictly unital positive augmented `A_infinity`
algebra over

```text
S=k e_1 direct-sum ... direct-sum k e_n.
```

Assume that `E` is proper, that `S` is perfect over `E`, and that

```text
P=direct-sum_a x_a e_(v(a))E -> S
```

is a finite minimal semifree model whose cells are all unshifted, as in
Claim 39.  Write its strictly triangular twisting coefficients as

```text
delta_(ba) in e_(v(b))E^1 e_(v(a)).
```

There is an honest polynomial Rees family

```text
m_r^(t)=t^(r-2)m_r,
delta_(ba)^(t)=t^(h_a-h_b-1)delta_(ba),              (1)
```

for any integral heights satisfying

```text
delta_(ba)!=0  =>  h_a-h_b>=1.
```

After inverting `t`, Ext-degree scaling together with diagonal cell
scaling identifies this family strictly with `(E,P)`.  At `t=0`, only the
ordinary product `m_2` and adjacent-height twisting entries remain.

This yields a genuine conditional theorem:

> If the augmented special fiber `P_0->S` is still a quasi-isomorphism,
> then the cell matrix `M=C(A)^T` has determinant `+1`.

The condition is false for actual finite-global-dimension algebras.  For
the cyclic Nakayama algebra with Kupisch series `(3,4,3,5,4)`, the minimal
Yoneda structure has zero reduced `m_2` and an essential `m_3`.  Hence the
special differential vanishes on positive Ext degree and

```text
H^2(P_0)=P_0^2!=0.                                  (2)
```

Thus higher products can be exactly what restores the resolution away
from the formal special fiber.

Properness nevertheless gives a useful last-cell constraint.  If

```text
D=max{q:E^q!=0}>0
```

and the last cell in one simple resolution has vertex type `j`, then

```text
e_jE^D=0.                                            (3)
```

Since Claim 12 has `B_5=diag(4,1)`, both vertex rows have nonzero top
support, so (3) independently forbids its formal table from admitting the
required finite unshifted semifree resolution.

The Rees complex has finite `t`-primary cohomology.  Its torsion lengths
determine only a valuation.  After passing to the augmented cone and
choosing bases, its scalar torsion has the form

```text
c t^nu,       c in k^x,
```

where `c` is basis-dependent.  It has not been identified with `det M`.
A torsion proof would first require a coordinate-independent
determinant-line comparison with the separate integral Cartan lattice
cone, and would then still have to orient that line.

## The polynomial family

Choose a semifree order so that every nonzero `delta_(ba)` has `b<a`.
The twisting graph is finite and acyclic, so heights can be chosen with
strict drop along every edge.  Normalize the unique augmentation root in
each simple resolution to height zero and choose all other heights
nonnegative.  Define (1), put `m_1^(t)=0`, and set

```text
epsilon_t(x_a)=t^(h_a)epsilon(x_a).                  (4)
```

Only the height-zero root has nonzero augmentation, so (4) is polynomial.

For an `r`-edge chain from cell `a` to cell `b`, the twisting entries in
the Maurer--Cartan equation contribute the exponent

```text
h_a-h_b-r.
```

The factor in `m_r^(t)` contributes `r-2`.  Every term therefore has the
common exponent

```text
h_a-h_b-2.                                           (5)
```

If such a chain exists, then `h_a-h_b>=r>=2`, so (5) is nonnegative.
After removing the common power of `t`, the coefficient is the original
Maurer--Cartan equation.  Thus the twisting element is defined over
`k[t]`, including at `t=0`.  The `A_infinity` identities are polynomial
for the same reason, equivalently by Claim 38's scaling identity.

For homogeneous `z in E^q`, let

```text
R_t(z)=t^qz.
```

Then

```text
R_t m_r^(t)=m_r(R_t tensor ... tensor R_t).
```

After `t` is inverted, `R_t` is a strict algebra isomorphism.  Moreover,

```text
R_t(delta_(ba)^(t))
 =t^(h_a-h_b)delta_(ba).
```

The diagonal module map

```text
x_a |-> t^(h_a)x_a
```

absorbs exactly this factor and is compatible with (4).  Hence the
punctured augmented family is strictly isomorphic to the original one.

For the unary differential on the twisted representable module, a term
with `r` twisting entries uses `m_(r+1)` and has total exponent

```text
(h_a-h_b-r)+(r-1)=h_a-h_b-1.                        (6)
```

Consequently,

```text
D_0(x_a z)
 =sum_(b:h_a-h_b=1) +/- x_b m_2(delta_(ba),z).       (7)
```

Give `x_a z` combined weight `h_a+|z|`.  Formula (6) is the ordinary Rees
factor for this finite filtered complex, so there is a finite convergent
spectral sequence

```text
H(P_0,D_0) => H(P,D)=S.                              (8)
```

Properness makes the underlying complex finite in both cell and
cohomological directions.

## Conditional orientation

Assume now that `P_0->S` is a quasi-isomorphism.  The formal algebra

```text
E_0=(E,m_2)
```

has the same finite underlying graded vector space as `E`, hence is
proper.  The finite special resolution makes `S` perfect over `E_0`.
Applying `Hom_(E_0)(-,S)` kills all minimal twisting entries.  Since every
cell is unshifted, the Koszul double dual is concentrated in degree zero
and has the same cell matrix `M`.

The completed cobar dual of `E_0` has pure quadratic reduced
differential.  Claim 19 applies its positive uniform-arity weight and
gives determinant one for the inverse transition matrix:

```text
det(M^(-1))=1.
```

Therefore

```text
det M=1.                                             (9)
```

This is stronger than an equivalent reformulation: special-fiber
exactness would genuinely imply the conjecture.  Equation (2) shows that
the needed exactness is not automatic.

## Actual failure of special-fiber exactness

Claim 15 records the finite minimal tensor model of the cyclic Nakayama
algebra with Kupisch series `(3,4,3,5,4)`:

```text
d(r_0)=a_0a_1a_2,
d(r_2)=a_2a_3a_4,
d(s)=r_0a_3a_4-a_0a_1r_2.
```

Every reduced differential word has length three.  Under locally finite
bar/cobar duality this says

```text
m_2(E^(>0),E^(>0))=0
```

while reduced `m_3` is nonzero.  The relation generators give
`E^2!=0`.

Formula (7) now gives

```text
D_0(x_a z)=0
```

for every positive-degree `z`.  In degree at least two, every possible
boundary source also has positive Ext degree, so its special differential
is zero as well.  Each simple resolution contains a root cell, whence

```text
P_0^2!=0,
H^2(P_0)=P_0^2!=0.
```

This conclusion is independent of the admissible height function.  The
original `P` is exact because the Nakayama algebra has finite global
dimension.  Its essential `m_3` supplies the higher differential in (8)
which kills the special-fiber class.

The formal quadratic Happel example lies on the opposite edge: its
standard internal-length heights make the family constant and exact, and
Claim 19 gives determinant one.  The determinant-negative tensor-algebra
stress model of Claim 39 also has a constant exact formal family, but it
is not proper and has no top Ext degree.  Thus none of properness, generic
exactness, or formal special-fiber exactness can simply be omitted.

## Last-cell top support

Let `P_i'` contain all cells before the last cell of type `j` in the
resolution `P_i`.  Strict triangularity gives a short exact sequence of
twisted modules

```text
0 -> P_i' -> P_i -> e_jE -> 0.                      (10)
```

The quotient differential is zero because `E` is minimal.  The long exact
cohomology sequence contains

```text
H^D(P_i)=0 -> e_jE^D -> H^(D+1)(P_i').
```

The last term is zero because all cells are unshifted and
`E^(D+1)=0`.  This proves (3).

For Claim 12,

```text
B_5=[[4,0],
     [0,1]].
```

Both possible last-cell types violate (3), independently of the
left/right transpose convention.  This is a structural exclusion
separate from Claim 40's coefficient-rank exclusion.

The lemma does not furnish a determinant induction.  For `1<=q<D`, the
same long exact sequence gives

```text
H^(q+1)(P_i') ~= e_jE^q.                             (11)
```

Whenever that row is nonzero, deleting the last cell creates positive
cohomology and the partial flag is not another simple resolution or
tilting object.  If the entire positive row vanishes, a local peeling
step may exist, but this is not universal.  At the matrix level, deleting
one cell changes `M` by a matrix unit and changes its determinant by an
uncontrolled cofactor.

## Exact torsion scope

Let `mathcal P` be the finite free `k[t]` Rees complex.  Away from the
augmentation degree, its cohomology is finite and supported at `(t)`;
over the PID `k[t]` it is a direct sum of modules

```text
k[t]/(t^lambda).
```

The special-fiber universal-coefficient sequence is

```text
0 -> H^q(mathcal P) tensor_(k[t]) k
  -> H^q(P_0)
  -> Tor_1^(k[t])(H^(q+1)(mathcal P),k)
  -> 0.                                             (12)
```

Thus torsion bars explain the paired classes and higher-page
cancellations in (8), but only at vector-space level.

The augmented cone `Cone(mathcal P->S[t])` is acyclic after inverting
`t`.  Once bases are chosen, its scalar torsion has the form

```text
c t^nu.
```

The elementary divisors determine `nu`, up to the global torsion
convention.  They do not determine `c`: rescaling a basis vector by any
element of `k^x` changes it without changing the filtration, the torsion
lengths, or the cell matrix.

The separate integral Cartan lattice cone has endpoint unit `det M`.
There is currently no coordinate-independent comparison between its
determinant line and the augmented semifree Rees determinant line.
Constructing such a comparison is an additional theorem; orienting the
resulting endpoint is still the Cartan sign problem.

## Canonical implications

- The finite semifree Rees family is a valid polynomial degeneration and
  proves determinant one conditional on exactness of its formal special
  fiber.
- The formal special fiber need not be exact even for an actual
  finite-global-dimension algebra; pure-`m_3` Nakayama gives explicit
  nonzero `H^2`.
- The last-cell top-support lemma independently excludes Claim 12 from
  finite unshifted semifree realizability.
- The next cell-order attack must use the full finite complex rather than
  assume that partial flags remain resolutions.
- Rees torsion valuations do not identify or orient the Cartan unit; a
  determinant-line comparison is missing before positivity can even be
  formulated in that language.

## Evidence

- Full proof attack:
  `.research-scratch/cartan-determinant-proof/proper-semifree-orientation/REPORT.md`
- Independent audit and exact scope correction:
  `.research-scratch/cartan-determinant-proof/audit-proper-semifree-rees/REPORT.md`
- Dependencies: Claims 12, 15, 19, 38, and 39.
- No new computation was required.
