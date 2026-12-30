# Positive-weight cobar and Koszul Ext orientation

Date: 2026-07-24T04:14:58+09:00
Agent: codex, incorporating attacks by internal agents
`multigraded_hilbert_orientation` and `paired_walk_branching`, independently
audited by `graded_cobar_audit`

## Status

The Cartan determinant conjecture is not proved in general here.  Two broad
graded mechanisms give determinant one over an arbitrary field:

1. a positive weight preserved by a finite-generator completed tensor DGA;
2. linear simple resolutions for a finite-dimensional Koszul algebra.

The first includes minimal models whose only nonzero reduced higher
multiplication has one fixed arity `N>=3`.  The second gives the stronger
polynomial identity

```text
det P_A(u)=1
```

for Ext interpolation.  For quadratic monomial algebras this identity has an
explicit finite-state factorization allowing arbitrary relation branching.

At the endpoint these algebras acquire an ordinary positive grading, so their
Cartan determinant-one conclusion was already covered by Wilson's theorem.
The incremental content is the completed-DG polynomial identity, the
pure-higher-arity criterion, the full Ext-interpolation identity, and the
branching formula.

## 1. A positive-weight completed tensor-DGA theorem

Let `k` be any field, let `S=k^r`, and let `V` be a finite-dimensional
graded `S`-bimodule concentrated in cohomological degrees at most zero.  Put

```text
Gamma=widehat(T)_S(V).
```

Suppose `Gamma` has a continuous `S`-linear differential of degree `+1`,
with `d(S)=0` and no constant term.  Assume that

```text
V=direct_sum_(a>=1) V(a)
```

has only finitely many nonzero summands and that `d` preserves the additive
tensor weight:

```text
d(V(a))
 subset product_(m>=1)
        direct_sum_(a_1+...+a_m=a)
        V(a_1) tensor_S ... tensor_S V(a_m).          (1.1)
```

For a finite graded `S`-bimodule `W`, write `[W]_(ij)=dim e_i W e_j`, and
define

```text
X(t)=sum_(a>=1,q)(-1)^q [V^q(a)]t^a,
chi(V)=X(1).
```

### Theorem

If the total cohomology of `Gamma` is finite-dimensional, then

```text
det(I-X(t))=1 in Z[t],
det(I-chi(V))=1.                                     (1.2)
```

### Proof

Every generator has positive weight.  A tensor word of weight `a` therefore
has length at most `a`.  Since `V` is finite-dimensional and supported in a
finite cohomological range, the weight-`a` part of `Gamma` is a
finite-dimensional cochain complex in a finite range.  Tensor-length
completion does not change that coefficient: only finitely many tensor
lengths can contribute.

Consequently the coefficientwise Euler matrix of the completed tensor
algebra is well defined and satisfies

```text
chi_t(Gamma)
 =I+X(t)+X(t)^2+...
 =(I-X(t))^(-1).                                     (1.3)
```

Condition (1.1) splits `Gamma` as the product of its finite weight
complexes.  Products are exact over a field, so its cohomology is the
product of the weight cohomologies.  Finite-dimensionality of the total
cohomology forces all but finitely many of them to vanish.  Hence its
cohomological Euler matrix

```text
H_Gamma(t)
 =sum_(a,q)(-1)^q[H^q(Gamma)(a)]t^a
```

is a matrix polynomial.  Euler--Poincare in each finite weight gives

```text
(I-X(t))H_Gamma(t)=I.                                (1.4)
```

Both factors in (1.4) lie in `M_r(Z[t])` and have constant term `I`.
Their determinant polynomials multiply to one.  Since the only units of
`Z[t]` are `+1` and `-1`, their constant terms fix both determinants as
`+1`.  This proves (1.2).

If the cohomology is concentrated in degree zero, `H_Gamma(t)` is an
ordinary matrix Hilbert polynomial.  In general it is a cohomological Euler
polynomial and need not have nonnegative coefficients.

## 2. Uniform differential arity

Assume now that `Gamma` is minimal and that for one fixed `N>=2`, every word
occurring in every nonzero `d(v)` has tensor length exactly `N`.  Set

```text
w(v)=1-(N-1)|v|.                                     (2.1)
```

This is a positive integer because `|v|<=0`.  If
`v_1...v_N` occurs in `d(v)`, the cohomological degree rule gives

```text
sum_i |v_i|=|v|+1,
```

and therefore

```text
sum_i w(v_i)
 =N-(N-1)(|v|+1)
 =1-(N-1)|v|
 =w(v).                                              (2.2)
```

Thus (2.1) supplies the positive weight required in Section 1.

For the minimal cobar reconstructed from the strictly unital reduced
Yoneda `A_infinity` algebra of a split-basic finite-dimensional algebra of
finite global dimension, `V` is finite, lies in degrees at most zero, and

```text
H^*(Gamma)=A
```

is finite-dimensional and concentrated in degree zero.  Moreover
`I-chi(V)` is `P_A(1)`, up to transpose.  It follows from (1.2) that

```text
det C(A)=det P_A(1)=1.                               (2.3)
```

In reduced `A_infinity` language, this proves (2.3) whenever all nonzero
reduced multiplications have one common arity `N`.  For `N>=3`, the
operation `m_N` may be essential, so this is genuinely beyond formality.
The resulting weight also descends to a positive grading on `A` with
degree-zero part `S`; hence the endpoint algebra class remains within the
previously known positive-graded region.

The cyclic Nakayama algebra with Kupisch series `(3,4,3,5,4)` gives an exact
nonformal test.  Its minimal tensor DGA has

```text
d(r0)=a0 a1 a2,
d(r2)=a2 a3 a4,
d(s)=r0 a3 a4-a0 a1 r2,
```

so every differential word has arity three.  Formula (2.1) assigns weights
one, three, and five to the arrow, relation, and overlap generators.  The
weighted determinant is identically one, as the theorem requires.

Genuinely mixed arities are the sharp boundary of the degree-only
construction.  If `w(q)=alpha q+beta` and a differential word has length
`n`, weight preservation forces

```text
alpha=-(n-1)beta.
```

Two distinct arities therefore force the zero weight.  This does not prove
that no more refined positive grading exists, but it excludes a universal
affine reweighting of cohomological degree.

## 3. Koszul Ext interpolation

Let `A` be a finite-dimensional split-basic Koszul algebra of finite global
dimension over any field.  Put

```text
B_d(i,j)
 =multiplicity of P_i in degree d of a minimal resolution of S_j,

P_A(u)=sum_d(-u)^dB_d.
```

Choose the compatible right-module convention, and let `H_A(u)` be the
graded Cartan matrix, with an internal shift by `d` recorded by `u^d`.
Koszulity says that the degree-`d` projectives in every minimal simple
resolution occur with internal shift `d`.  Taking the graded Euler classes
of these resolutions gives

```text
H_A(u)P_A(u)=I.                                      (3.1)
```

Finite dimensionality of `A` and finite global dimension make both factors
matrix polynomials over `Z[u]`, and both have constant term `I`.  Taking
determinants in (3.1) and using the units of `Z[u]` gives

```text
det H_A(u)=det P_A(u)=1.                             (3.2)
```

Changing module side transposes the matrices and leaves (3.2) unchanged.
In particular, Ext interpolation is positive on the whole real interval
`[0,1]`, indeed identically one.

The endpoint consequence of (3.2) was already known from the positive
grading.  Equation (3.2) records the stronger Ext-polynomial identity.

## 4. Quadratic monomial relation walks

The Koszul identity has an explicit branching form for

```text
A=kQ/I,
```

where `I` is generated by paths of length two.  Use right modules and
left-to-right path multiplication.  Index the arrows of `Q` and set

```text
X_(alpha,i)=1 iff source(alpha)=i,
Y_(j,alpha)=1 iff target(alpha)=j,
R_(beta,alpha)=1 iff alpha beta is in I.
```

The minimal resolution of a simple is indexed by arrow strings in which
every consecutive pair is forbidden.  Hence

```text
B_0=I,
B_d=Y R^(d-1)X                         for d>=1,      (4.1)

P_A(u)=I-uY(I+uR)^(-1)X.                            (4.2)
```

The arrow matrix `XY` records every composable pair.  Put

```text
N=XY-R;
```

then `N` is the transition matrix for allowed continuations.  Sylvester's
determinant identity applied to (4.2) gives

```text
det P_A(u)
 =det(I-uN)/det(I+uR).                               (4.3)
```

Finite dimensionality of `A` makes `N` nilpotent: an allowed-transition
cycle would give surviving paths of arbitrary length.  Finite global
dimension makes `R` nilpotent: a forbidden-transition cycle would give
nonzero terms arbitrarily far out in a minimal simple resolution.  Both
determinants on the right of (4.3) are therefore one.

This permits arbitrary relation branching, merging, and parallel arrows.
It includes finite-global-dimension gentle algebras, but their endpoint
Cartan determinant was already known.  The new branching data are (4.1)
and (4.3).

The determinant-negative formal Betti table in claim 12 fails the first
quadratic realization test.  Its

```text
B_1^2=diag(4,4),
B_2=[[5,1],[1,3]]
```

has more degree-two generators than composable degree-one paths in three
entries.  This does not exclude higher or inhomogeneous relations, and so
does not resolve the general minimal-cobar problem.

The exact formulas and representative examples were sanity-checked by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  paired-walk-branching/verify_quadratic_branching.py

uv run python \
  .research-scratch/cartan-determinant-proof/\
  multigraded-hilbert-orientation/test_parity_perron.py
```

These calculations check the displayed identities; the proofs above do not
depend on the finite tests.

## Canonical implications

- A positive weight preserved by a finite-generator completed tensor DGA
  with finite total cohomology forces determinant-one generator Euler
  matrix.
- A minimal cobar with one uniform reduced differential arity satisfies the
  Cartan determinant conjecture over any field, including essential
  pure-`m_N` models.
- Every finite-dimensional split-basic Koszul algebra of finite global
  dimension has `det P_A(u)=1` identically.
- Quadratic monomial Ext interpolation has the exact allowed/forbidden
  transition factorization (4.3), valid with arbitrary branching.
- These results remain positive-grading mechanisms.  The unresolved
  universal case is a finite minimal cobar with genuinely mixed
  nonhomogenizable differential arities.
