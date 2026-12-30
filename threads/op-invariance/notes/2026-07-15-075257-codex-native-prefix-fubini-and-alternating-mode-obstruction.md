Date: 2026-07-15T07:52:57+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: universal-op-algebraically-closed
Related strands: cumulative-refinement, relative-op, hall-reformulations

# Native-prefix Fubini diagonalizes the marked problem and leaves one alternating binomial OP mode

## 0. Outcome

The cumulative mandatory-mark formulation admits an exact global Fubini
identity in terms of the **native** factors

```text
U_R=E_R/[R],
```

where `E_R` is the `R`-conflation exact structure.  If

```text
F_R^+(x)=sum_(D deflation-closed in U_R) x^|D|,
F_R^-(x)=sum_(D inflation-closed in U_R) x^|D|,
```

then

```text
M_Q(A;q,t)-M_S(A;q,t)
 = sum_(R subset ind A) (qt)^|R|
     (F_R^+(q(1-t))-F_R^-(q(1-t))).                 (0.1)
```

This is the desired binomial/Mobius double count.  It respects the audit
correction in
`2026-07-15-072136-codex-cumulative-mandatory-wall-independent-audit.md`:
`F_R^+` and `F_R^-` use the native `E_R/[R]`, not the cumulative-Fubini
category `E_B/[R]` with the final `B`-structure installed.

The identity is useful but not triangular in the direction needed for OP.
After the invertible change of variables

```text
x=q(1-t),      y=qt,
```

it becomes

```text
H_Q(A;x,y)-H_S(A;x,y)
 = sum_R y^|R| (F_R^+(x)-F_R^-(x)).                   (0.2)
```

Thus Boolean Fubini **diagonalizes** the problem by prefix size.  Its
`y^0` coefficient is exactly `R_Q(A;x)-R_S(A;x)`.  Even if every aggregate
identity with a nonempty prefix were independently proved, one alternating
binomial mode at each ambient rank would remain, and that mode is precisely
the original OP coefficient.  This is a sharp no-go for bare Mobius
inversion or triangular induction, not a reason to discard the formulation.

The reformulation supplies genuinely new structure.  Closure in `U_R` is
equivalent to closure in the principal filter above `R` of the exact category
`E_R`, so exact-category deformation and Hall-support tools become available
upstairs even when `U_R` is nonexact.  A universal boundary theorem also
follows: every native relative defect has equal constant, leading, and
coatom coefficients.  Hence all native factors with at most two surviving
indecomposables satisfy relative OP, and

```text
H_Q-H_S = x G_A(x,y),       total degree(G_A)<=n-3,
degree_y(H_Q-H_S)<=n-3.                                      (0.3)
```

The first new native obstruction is singleton balance in a three-object
factor.  The original OP obstruction remains the separate `R=empty` mode.

## 1. Native factor closure is an exact principal-filter problem

Let `X=ind A`, let `R subset X`, and write

```text
pi_R:E_R -> U_R=E_R/[R].
```

For `D subset X-R`, put `B=R disjoint-union D`.  Then

```text
D is deflation-closed in U_R
 iff B is deflation-closed in the exact category E_R,          (1.1)

D is inflation-closed in U_R
 iff B is inflation-closed in the exact category E_R.          (1.2)
```

### Proof

Every extriangle in the Nakaoka--Palu quotient is, up to isomorphism, the
projection of an `E_R`-conflation, and the extension bifunctor is unchanged.
If `B` is deflation-closed upstairs and a projected deflation has source in
`add D`, its lifted source belongs to `add B`; hence its target belongs to
`add B`, and its projected target belongs to `add D`.

Conversely, project an `E_R`-deflation whose source lies in `add B`.  Its
source in the quotient lies in `add D` (possibly it is zero), so quotient
closure puts the projected target in `add D`; the target upstairs therefore
lies in `add(R,D)=add B`.  The local-endomorphism ideal lemma from the
arbitrary-packet package ensures that surviving indecomposable isoclasses do
not collide in the quotient.  This proves (1.1); (1.2) is dual.  QED.

Consequently

```text
x^|R| F_R^+(x)
 = sum_(B superset R, B deflation-closed in E_R) x^|B|,

x^|R| F_R^-(x)
 = sum_(B superset R, B inflation-closed in E_R) x^|B|.        (1.3)
```

This is the main structural gain of the equivalent formulation.  Over a
finite field, (1.3) is a comparison of coordinate right- and left-Hall-
support ideals in the exact Hall support of `E_R`, restricted to the
principal filter of coordinate sets containing `R`.  No Hall equality is
asserted here.

## 2. The native-prefix Mobius--Fubini identity

For a final packet `B` and a prefix `R subset B`, let `h_B^+(R)` and
`h_B^-(R)` be the audited prefix indicators.  The static visibility
dictionary gives exactly

```text
h_B^+(R)=1
 iff B-R is deflation-closed in the native U_R,

h_B^-(R)=1
 iff B-R is inflation-closed in the native U_R.                (2.1)
```

Let

```text
mu_B^+(T)=sum_(R subset T)(-1)^(|T|-|R|)h_B^+(R)
```

and define `mu_B^-` dually.  Starting from the definition of the marked
polynomial and interchanging finite sums gives

```text
M_Q(A;q,t)
 = sum_B q^|B| sum_(T subset B) t^|T|
       sum_(R subset T)(-1)^(|T|-|R|)h_B^+(R)

 = sum_(R subset B) q^|B| h_B^+(R)
       sum_(R subset T subset B)(-1)^(|T|-|R|)t^|T|.
```

For fixed `R subset B`, the inner sum is

```text
t^|R| sum_(U subset B-R)(-t)^|U|
 = t^|R|(1-t)^(|B|-|R|).                                    (2.2)
```

Write `D=B-R` and use (2.1).  Then

```text
M_Q(A;q,t)
 = sum_R (qt)^|R| F_R^+(q(1-t)),                             (2.3)

M_S(A;q,t)
 = sum_R (qt)^|R| F_R^-(q(1-t)).                             (2.4)
```

Subtracting proves (0.1).

Define the polynomial (the displayed rational substitution has already
cancelled)

```text
H_Q(A;x,y)=M_Q(A;x+y,y/(x+y)),
H_S(A;x,y)=M_S(A;x+y,y/(x+y)).
```

Equations (2.3)--(2.4) give

```text
H_Q(A;x,y)=sum_R y^|R|F_R^+(x),
H_S(A;x,y)=sum_R y^|R|F_R^-(x).                              (2.5)
```

The inverse substitution is `x=q(1-t), y=qt`; hence this is an invertible
polynomial reparametrization, not a specialization.

If

```text
Phi_r^+(x)=sum_(|R|=r)F_R^+(x),
Phi_r^-(x)=sum_(|R|=r)F_R^-(x),                              (2.6)
```

then the stronger marked identity is exactly the family

```text
Phi_r^+(x)=Phi_r^-(x)       for every 0<=r<=n.                (2.7)
```

At `r=0`, `U_empty=mod A`, so (2.7) is ordinary OP.  At `r>0`, it is
aggregate native relative OP over all prefixes of that size.

## 3. The equivalent binomial double count and its inverse

Let `Acal(A)` be the common full-prefix admissible packet locus proved in
`2026-07-15-070746-codex-cumulative-mandatory-wall-mobius-theorem.md`, and
write

```text
s_B^+=|sigma_B^+|,       s_B^-=|sigma_B^-|.
```

For fixed admissible `B`, the principal-upset theorem says that the accepted
plus prefixes are exactly `sigma_B^+ subset R subset B`.  Therefore its
contribution to `H_Q` is

```text
sum_(sigma_B^+ subset R subset B)y^|R|x^(|B|-|R|)
 = y^s_B^+ (x+y)^(|B|-s_B^+).                                (3.1)
```

The minus formula is dual.  Hence

```text
H_Q-H_S
 = sum_(B in Acal(A))
     (y^s_B^+(x+y)^(|B|-s_B^+)
      -y^s_B^-(x+y)^(|B|-s_B^-)).                            (3.2)
```

Equating the coefficient of `y^r` in (2.5) and (3.2) gives the exact
binomial form

```text
Phi_r^+(x)
 = sum_(B in Acal(A))
     binom(|B|-s_B^+,r-s_B^+) x^(|B|-r),

Phi_r^-(x)
 = sum_(B in Acal(A))
     binom(|B|-s_B^-,r-s_B^-) x^(|B|-r),                     (3.3)
```

with an out-of-range binomial interpreted as zero.

For fixed ambient rank `b`, let

```text
N_(b,s)^+ = #{B in Acal: |B|=b, s_B^+=s},
N_(b,s)^- = #{B in Acal: |B|=b, s_B^-=s},

A_(r,b)^+ = [x^(b-r)]Phi_r^+(x),
A_(r,b)^- = [x^(b-r)]Phi_r^-(x).
```

Then (3.3) is the triangular transform

```text
A_(r,b)^epsilon
 = sum_(s=0)^r binom(b-s,r-s)N_(b,s)^epsilon,                 (3.4)
```

whose exact inverse is

```text
N_(b,s)^epsilon
 = sum_(r=0)^s (-1)^(s-r)binom(b-r,s-r)A_(r,b)^epsilon.       (3.5)
```

In particular

```text
A_(0,b)^+ = N_(b,0)^+ = [q^b]R_Q(A;q),
A_(0,b)^- = N_(b,0)^- = [q^b]R_S(A;q).                       (3.6)
```

Thus the transform is triangular with the target on the first diagonal
entry, not with the target determined by smaller native factors.

## 4. Sharp triangular-induction no-go: the alternating binomial mode

Suppose, even more strongly than currently known, that for a fixed ambient
rank `b` all nonempty-prefix aggregate identities had been proved:

```text
A_(r,b)^+=A_(r,b)^-       for every 1<=r<=b.                  (4.1)
```

The `r=b` identity is already the packetwise equality of full
admissibility.  Put

```text
delta_s=N_(b,s)^+-N_(b,s)^-,
c_b=A_(0,b)^+-A_(0,b)^-.
```

By (3.2), condition (4.1) says that

```text
sum_s delta_s y^s(x+y)^(b-s)
```

has no positive power of `y`.  Its value is therefore `c_b x^b`.  Expanding
`x^b=((x+y)-y)^b` in the same basis gives the unique possible defect

```text
delta_s=c_b(-1)^s binom(b,s),          0<=s<=b.                (4.2)
```

Conversely (4.2) is invisible to every row `r>=1`, and its sum over `s` is
zero for `b>0`, so common full admissibility does not remove it.  By (3.6),
`c_b` is exactly the degree-`b` OP defect.

Therefore:

1. Mobius inversion and prefix Fubini do not infer OP from all nonempty
   prefix-size identities.
2. Even a theorem `F_R^+=F_R^-` for every nonempty `R` would leave the
   `R=empty` coefficient untouched unless supplemented by a relation which
   kills (4.2).
3. After (4.1), equality of any one mark-size slice
   `N_(b,s)^+=N_(b,s)^-` would kill `c_b`; this is the minimal extra scalar
   input at rank `b`.

This is stronger than merely saying that the reformulation is
target-equivalent: it identifies the exact one-dimensional mode which a new
wall-crossing, signed projection, or positivity theorem must eliminate.

## 5. Universal boundary theorem for every native factor

Let `m=|ind U_R|=n-|R|` and put

```text
Delta_R(x)=F_R^+(x)-F_R^-(x).
```

Three coefficient equalities hold for every `R`.

### Constant term

The coefficient of `x^0` says whether the zero subcategory is respectively
deflation- or inflation-closed in `U_R`.  Failure is an extriangle

```text
X -> 0 -> Y
```

with the corresponding endpoint nonzero.  In an extriangle with zero middle,
`X=0` if and only if `Y=0`: if one endpoint is zero, the extension class is
zero and the split realization forces the other endpoint to be zero.  Hence

```text
[x^0]F_R^+=[x^0]F_R^-.                                      (5.1)
```

This is the packetwise full-admissibility equality in native-factor form.

### Leading term

The whole subcategory is closed on both sides, so

```text
[x^m]F_R^+=[x^m]F_R^-=1.                                    (5.2)
```

### Coatom term

For `m>=1`, the one-object factor test says that a coatom is
deflation-closed precisely when its missing object lies on the full
extriangulated projective wall, and dually for the injective wall.  Row 63's
arbitrary-packet charge theorem gives

```text
|Proj_E(U_R)|=|Inj_E(U_R)|
 = a+|R|-p_R-i_R-e_R,                                       (5.3)
```

where `a` is the number of simple `A`-modules, `p_R/i_R` count ambient
projectives/injectives in `R`, and `e_R` counts internal tau pairs.  Thus

```text
[x^(m-1)]F_R^+=[x^(m-1)]F_R^-.                              (5.4)
```

It follows that `Delta_R=0` whenever `m<=2`.  For `m>=3`,

```text
Delta_R(x)=x G_R(x),             degree G_R<=m-3.             (5.5)
```

Summing (5.5) in (0.2) proves the universal partial theorem

```text
H_Q-H_S=x G_A(x,y),
degree_y(H_Q-H_S)<=n-3,
total degree(H_Q-H_S)<=n-2.                                  (5.6)
```

Equivalently,

```text
M_Q(A;q,t)-M_S(A;q,t)
 = q(1-t) G_A(q(1-t),qt),
```

with `q`-degree at most `n-2`.  This extends the automatic `t=1` equality
and the full-wall coatom balance to the entire native-prefix tower.

The first coefficient not covered by this formal package is

```text
[x^1](F_R^+-F_R^-)
```

when `U_R` has three indecomposables: the difference between the numbers of
deflation-closed and inflation-closed singleton subcategories.  This is the
minimal local obstruction to termwise native relative OP.

## 6. Tests of the proposed global mechanisms

### Boolean Mobius / incidence antipode

The Boolean incidence antipode is exactly the transform already used in
Section 2.  The principal-upset theorem makes each nonzero transformed
coefficient a single `+1`; there is no residual sign cancellation inside a
fixed packet.  Equations (3.4)--(4.2) prove that a second inversion cannot
couple the target row `r=0` to the other rows.

### Native triangular induction

Ordinary minimal-counterexample induction does not apply to the terms with
`R nonempty`: `U_R` is generally extriangulated rather than a module category.
Moreover native packet factors do not iterate associatively.  Row 65 gives

```text
(E_B/[R])/[B/R] equivalent to E_B/[B]
```

only after the final `B`-structure is installed upstairs, whereas (2.1) and
(0.1) use `E_R/[R]`.  The next object need not be projective-injective in the
native factor.  Thus there is no proved deletion--contraction relation among
the `F_R` from which a triangular induction could start.

### Generalized extriangulated OP

The statement

```text
F_R^+(x)=F_R^-(x)       for every A and every R                (6.1)
```

is a natural native-factor strengthening of OP.  It is independently
meaningful because (1.3) places it in exact categories `E_R`, and exact
anti-equivalences prove it at self-dual pairs.  However `R=empty` in (6.1)
is exactly OP, so (6.1) is not a proof unless attacked by genuinely relative
machinery.  Section 5 proves its constant/top/coatom boundary and the complete
`m<=2` case; no universal higher identity is obtained here.

### Hall antipode

Equation (1.3) makes a Hall-support formulation legitimate upstairs, but a
bare Hall antipode still gives no theorem.  The `R=empty` summand already
contains the hereditary-A3 final-support obstruction from
`2026-07-11-1702-hall-antipode-final-support.md`: the ordinary Hall antipode
does not preserve the coordinate locus or its rank.  The earlier
`2026-07-11-1634-hall-coideal-antipode-obstruction.md` identifies the missing
ingredient as a new signed projection theorem.  For general `R`, `E_R` need
not be hereditary, so Green multiplicativity/antipode machinery is even less
automatic; the quotient `U_R` itself may be nonexact.  The new exact lift
does identify where such a projection would have to act, but does not supply
it.

## 7. Live next lemma exposed by the equivalent formulation

The most economical new target is not another Boolean inversion.  It is one
of the following genuinely structural statements.

1. A native wall-crossing identity comparing the right/left principal-filter
   profiles of `E_R` when one object is added to `R`, with an error term that
   kills the alternating mode (4.2).
2. A signed Hall/defect projection on the exact categories `E_R` which
   preserves ambient packet rank and sends coordinate right-filter totals to
   left-filter totals.
3. After proving the nonempty-prefix aggregate identities, equality of one
   nonzero mandatory-mark slice at each ambient rank; by (4.2), any such
   slice kills the sole remaining OP mode.

The first local discriminator for (1) or (2) is singleton balance in every
three-object native factor.  The first global discriminator is whether a
proposed relation sees the `R=empty` alternating binomial mode; if it uses
only Boolean prefix incidence or cumulative-Fubini associativity, it cannot.

## Status and audit

- Equations (1.1)--(5.6), including the exact alternating-mode no-go and the
  native boundary theorem, are `proved/agent`.
- The proper-prefix interpretation uses the native `E_R/[R]` throughout, in
  accordance with the 07:21 independent audit.
- No generalized native relative OP theorem, strong marked identity, OP, or
  weak OP is claimed.
- No new computation is used in this note.

## Proposed ledger changes

- Add `proved/agent`: native-prefix Mobius--Fubini identity (0.1), its
  invertible two-variable form (0.2), and the exact binomial transform
  (3.3)--(3.5).  Strong marked equality is aggregate native relative OP at
  every prefix size; ordinary OP is its isolated `r=0` row.
- Record the sharp no-go: all nonempty-prefix aggregate identities leave the
  unique alternating mode `delta_s=c_b(-1)^s binom(b,s)`, whose scalar is the
  degree-`b` OP defect.  Bare Mobius inversion, common full admissibility, and
  native-factor minimality do not kill it.
- Add the exact lift (1.1)--(1.3): native factor closure is the principal
  filter above `R` in the exact category `E_R`, exposing exact deformation and
  Hall-support tools.
- Add the universal native boundary theorem: constant, leading, and coatom
  coefficients agree for every `R`; hence native relative OP for at most two
  survivors and the divisibility/degree bounds (5.6).
- Use singleton balance in three-object native factors as the first local
  discriminator for any generalized relative-OP or wall-crossing mechanism.
