# Rank-two Coxeter and isotropic dichotomy

Date: 2026-07-24T08:23:22+09:00
Agent: codex; proof attack supplied by internal agent
`rank_two_full_theorem`, with the τ-Hochschild input supplied by
`tau_hochschild_orientation`; independently audited by internal agent
`audit_rank_tau` and computationally rerun by lead codex

## Outcome

The two-simple Cartan determinant conjecture is not proved here.  A
determinant-negative rank-two Cartan matrix does, however, split into two
exactly different branches.

For

```text
C=[[a,b],[c,d]],        delta=det C,
Phi=-C^(-T) C,
```

one has

```text
det Phi=1,
tr Phi=(b^2+c^2-2ad)/delta,
det(I+Phi)=(b-c)^2/delta.                            (1)
```

When `delta=-1`, the nonsymmetric branch `b!=c` has a negative-hyperbolic
Coxeter transformation and Hochschild Euler characteristic strictly larger
than two.  The symmetric branch `b=c` instead has `Phi=-I` and a split
indefinite Euler form with two primitive positive isotropic rays.  The
Hochschild trace distinguishes the first branch but is blind to the second.

Known finite-resolution constraints, the audited
injective/projective-coefficient τ-Hochschild inequalities, projective
translate-component matrices, and the regular Han--Keller scalar conditions
do not exclude the symmetric branch.  This statement is deliberately not a
no-go for arbitrary bimodule coefficients; their Hochschild correction
terms can contain additional information.

## Exact Coxeter calculation

Use the campaign convention that the rows of `C` are simples and its columns
are indecomposable projective covers.  Direct multiplication gives

```text
C^(-T)=(1/delta)[[d,-c],[-b,a]]
```

and hence (1).  If `delta=-1`, then `bc=ad+1`, so

```text
tr Phi=-(b-c)^2-2.                                  (2)
```

Put `m=|b-c|`.  If `m>0`, then

```text
char_Phi(t)=t^2+(m^2+2)t+1.                         (3)
```

Its two roots are distinct negative reciprocal real numbers.  More
explicitly, with

```text
r=(m+sqrt(m^2+4))/2>1,
```

they are `-r^2` and `-r^(-2)`.

Happel's trace theorem, under the finite-global-dimension hypotheses, is

```text
-tr Phi=sum_i (-1)^i dim_k HH^i(A).                 (4)
```

Therefore the nonsymmetric negative branch satisfies

```text
chi HH^*(A)=m^2+2>=3.                               (5)
```

For comparison, when `delta=+1`,

```text
chi HH^*(A)=2-(b-c)^2<=2.                           (6)
```

Thus, among positive rank-two unimodular matrices,

```text
chi HH^*(A)>2
 iff
det C=-1 and b!=c.                                  (7)
```

An independent general upper bound `chi HH^*(A)<=2` would prove exactly the
nonsymmetric branch.  No such bound was found for the remaining
derived-simple case, so using it here would merely rename that branch of the
conjecture.

Happel's correctly signed formula is in the Introduction and Theorem 2.2 of
*The Trace of the Coxeter Matrix and Hochschild Cohomology*, Linear Algebra
Appl. 258 (1997), 169--177:

```text
references/derived/text/happel-trace-coxeter-hochschild.txt

derivative page 2:     hypotheses and correctly signed formula;
derivative pages 6--7: Theorem 2.2 and proof.
```

The abstract on derivative page 1 omits the minus sign; it is not used as
the statement.

## The symmetric negative branch

Suppose now

```text
C=[[a,b],[b,d]],       det C=-1.
```

Then `b^2=ad+1`, and symmetry gives

```text
Phi=-I,
E=C^(-T)=C^(-1)=[[-d,b],[b,-a]].                    (8)
```

The Euler quadratic form factors over the integers up to a positive scalar:

```text
q(x,y)
 =-d x^2+2bxy-a y^2
 =-(1/a)(ay-(b-1)x)(ay-(b+1)x).                    (9)
```

Its discriminant is `4`.  The two rational null lines contain the integral
vectors

```text
w_-=(a,b-1),        w_+=(a,b+1).                   (10)
```

After division by the corresponding greatest common divisors, these give
two distinct primitive isotropic vectors.  Campaign
[`cartan-determinant-counterexample:14`](../../cartan-determinant-counterexample/CLAIMS.md#14-rank-two-euler-second-syzygy-and-loewy-constraints)
gives `a,d>=2` for a negative target by its radical-layer/Wilson argument;
therefore `b>=3`, and both coordinates in (10) are positive.

The null vectors do not by themselves define exceptional objects.  For
`M=S_1^x direct-sum S_2^y`, the equality `q(x,y)=0` says only

```text
sum_r (-1)^r dim Ext_A^r(M,M)=0.
```

It neither vanishes the positive Ext groups nor produces a recollement.
Strong no-loop removes degree-one self-extensions, but the negative diagonal
Euler values are then balanced by higher odd self-extensions rather than
contradicted.

Happel's even Fibonacci family is an exact warning against using only
`Phi=-I`.  For `n>=1`,

```text
C(A_(2n))=
 [[F_(2n+1),F_(2n)],
  [F_(2n),  F_(2n-1)]],

det C(A_(2n))=1,
Phi=-I,
gldim A_(2n)=2n.
```

Thus connected two-simple algebras of arbitrarily large finite global
dimension can have `Phi=-I` and `chi HH^*=2`.  What separates them from a
hypothetical symmetric negative target is the Euler discriminant `-4`
versus `+4`, not the Coxeter transformation.  The source is Happel,
*A family of algebras with two simple modules and Fibonacci numbers*,
Arch. Math. 57 (1991), 133--139:

```text
references/derived/text/happel-two-simple-fibonacci-1991.txt

source page 135:       Cartan matrices and determinants;
source pages 135--136: Euler discriminants;
source pages 137--138: finite global dimension.
```

For convention checking, the odd family in the campaign convention is

```text
C(A_(2n-1))=
 [[F_(2n-1),F_(2n-2)],
  [F_(2n),  F_(2n-1)]],
```

so `b-c=-F_(2n-1)`; transposing this matrix leaves all squared conclusions
unchanged.

## Derived-simple boundary

Liu--Yang prove that a two-simple finite-global-dimension algebra over an
algebraically closed field is either derived simple or derived equivalent
to a quasi-hereditary algebra:

```text
references/items/arxiv/1310.3480v1/source/arxiv-source.tex

lines 501--517.
```

On the graded-Kronecker/quasi-hereditary branch, Proposition 3.1 at lines
340--344 gives, for `x+y>0`,

```text
dim HH^0=xy+1,
dim HH^1=x^2+y^2-1,
dim HH^2=xy,
HH^i=0 otherwise,
```

and hence `chi HH^*=2-(x-y)^2<=2`.  The displayed specialization at lines
430--444 assumes `x,y>0`; the omitted case `x=y=0` is semisimple and obeys
the same bound directly.

A quasi-hereditary Cartan matrix has determinant one, and Cartan determinant
is preserved by derived equivalence.  It follows that a determinant-negative
two-simple finite-global-dimension algebra would have to be derived simple.
This last inference is `proved/agent` from the cited literature inputs.

## Scope of the τ-Hochschild audit

The arbitrary-coefficient formulas of
Cibils--Lanzilotta--Marcos--Solotar,
*Happel's question, Han's conjecture and τ-Hochschild (co)homology*,
arXiv:2509.05135v2, were checked at:

```text
references/items/arxiv/2509.05135v2/source/
CLMS_tau_Happel_Han_052026.tex

lines 234, 280--325, 388--465, 482--554, 578--641, 701--799.
```

If `B_i` are the simple Betti matrices and `C B_i=X_i+X_(i+1)` is the left
syzygy recurrence, then the injective-coefficient cohomological tails are

```text
sum_(i=m)^D (-1)^(i-m) C B_i C = X_m C>=0.          (11)
```

The opposite-algebra calculation and the dual projective homological
coefficients give only the already known right recurrence.  Projective
coefficient pairings recover component matrices of the higher translates,
so their nonnegativity is entrywise and does not imply nonnegative minors.
The determinant-negative formal table of Claim 12 admits compatible
componentwise cycle, boundary, derived-shadow, endpoint, and regular
Han--Keller scalar data.

These are exact no-go statements only for the named coefficient classes and
dimension packages.  They do not cover every coefficient bimodule.  For a
general coefficient, the ordinary Hochschild correction terms in the
source formulas need not telescope; this remains a possible source of a new
rank-two inequality.

## Verification

The standard-library verifier checks (1)--(8) on all positive `2 x 2`
matrices with entries at most `30` and determinant `+1` or `-1`, checks the
primitivity and vanishing of (10) for every symmetric negative matrix in
that scope, and checks both orientations of Happel's Fibonacci formulas
through `A_24` and `A_23`:

```text
uv run python \
  experiments/cartan-determinant-proof/\
  verify-rank-two-coxeter-dichotomy.py
```

The componentwise τ-Hochschild stress model is checked by:

```text
uv run python \
  experiments/cartan-determinant-proof/\
  verify-tau-hochschild-orientation-boundary.py
```

Both verifiers and their Ruff checks passed immediately before this
checkpoint under `Python 3.12.11`; they use only exact standard-library
integer and rational arithmetic.

## Evidence status

- Equations (1)--(3), (5)--(11), the Coxeter branch dichotomy, the
  split-isotropic factorization, and the derived-simple inference are
  `proved/agent`.
- Happel's trace theorem, Happel's Fibonacci family, the Liu--Yang
  dichotomy, and the exact CLMS formulas are `proved/literature` in the
  cited scopes.
- The finite matrix enumerations and the single formal τ-Hochschild table
  are `verified-computationally` in the scopes stated above.
- Existence of a determinant-negative algebra, the upper bound
  `chi HH^*(A)<=2` in the derived-simple case, and exclusion of the
  split-isotropic branch are `open`.

No rank-two or general Cartan determinant theorem is claimed.

## Canonical implications

- Record the exact negative-hyperbolic/split-isotropic dichotomy as a
  rank-two reduction.
- Record that any negative rank-two target is forced into the derived-simple
  branch.
- Narrow the τ-Hochschild no-go to the audited injective/projective
  coefficient classes, projective component matrices, and regular scalar
  constraints; leave general coefficients open.
