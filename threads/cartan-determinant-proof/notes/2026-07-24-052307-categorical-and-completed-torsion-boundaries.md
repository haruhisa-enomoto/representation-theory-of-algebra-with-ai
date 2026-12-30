# Categorical comparison and completed-torsion boundaries

Date: 2026-07-24T05:23:07+09:00
Agent: codex

## Outcome

Several apparently stronger forms of the Cartan comparison retain exactly
the same unoriented scalar.

Let `A` be a split basic finite-dimensional algebra of finite global
dimension over a field, put

```text
J=rad A,       S=A/J=k^n,
```

and choose the section `sigma:S->A` supplied by primitive orthogonal
idempotents.  Then:

1. quotient extension is an equivalence on connective algebraic K-theory,
   and both relative K-theory and integral relative topological cyclic
   homology vanish:

   ```text
   q_!:K(A) ~= K(S),
   K(A,J)=0=TC(A,J);
   ```

2. the two transfer--extension loops on `K(S)=K(k)^n`, and on every
   additive invariant, have matrices

   ```text
   sigma^*sigma_!=C(A),
   q_!q^*=C(A)^(-1);
   ```

3. the theorem-of-the-heart comparison on the full K-theory spectrum is
   the same matrix `C(A)`;
4. in noncommutative motives the discrepancy between the rigid dual of the
   quotient and the independently canonical opposite quotient is the
   inverse-transpose Euler matrix, and is `C(A)` for the Yoneda model;
5. finite Rees torsion factors as an endpoint unit times a filtration
   monomial, while completed-complex Fredholm regularizations need not
   possess or orient that endpoint unit.

Thus nilpotent invariance, additive K-theory, rigid duality, filtration
torsion, and complex-level Fredholmness neither prove nor refute the Cartan
orientation.  They identify the remaining datum sharply: a
multiplication-sensitive, nonsquared trivialization of the absolute
determinant line.  Its existence for all proper minimal cobars would be a
proof of the conjecture, not a consequence of the standard comparison
theorems.

## The nilpotent quotient is a K-equivalence

Use left modules and write

```text
P_j=Ae_j,       C_ij=[P_j:S_i]=dim_k(e_iAe_j).
```

There are four exact functors on perfect categories:

```text
q_!     =S tensor_A^L -,
q^*     =restriction along q,
sigma_!=A tensor_S -,
sigma^*=restriction along sigma.
```

The only boundedness issue is `q^*`.  It lands in `Perf(A)` because finite
global dimension makes every simple `S_j` perfect over `A`.  In projective
coordinates on `K(A)` and standard simple coordinates on `K(S)`, additivity
gives

```text
[q_!]      =I,          [sigma_!]=I,
[q^*]      =C^(-1),     [sigma^*]=C.                    (1)
```

Indeed, `q_!(P_j)=S_j` and `sigma_!(S_j)=P_j`.  Restriction along `q`
identifies an `S`-module with the same semisimple `A`-module, so resolution
and devissage give

```text
C[q^*]=I.
```

Finally,

```text
sigma^*(P_j)=direct_sum_i S_i^(direct-sum C_ij).
```

The section identities are

```text
q_!sigma_!=Id,        sigma^*q^*=Id.                    (2)
```

To see that the particular map `q_!` is an equivalence, not merely that
`K(A)` and `K(S)` are abstractly equivalent, choose composition series for
the `P_j`.  Waldhausen additivity identifies `K(sigma_!)`, relative to the
devissage basis, with the integral matrix `C` on the whole free
`K(k)`-module spectrum.  Since finite global dimension gives
`C in GL_n(Z)`, this matrix is a spectrum equivalence.  Equation (2) then
makes `q_!` its inverse.

Consequently

```text
K(A,J)=fib(K(A)->K(S))=0.                               (3)
```

The integral Dundas--Goodwillie--McCarthy theorem identifies relative
K-theory and relative integral `TC` for the nilpotent quotient `A->S`, so

```text
TC(A,J)=0.                                              (4)
```

The integral formulation is also stated as nilpotent invariance of
`Kinv=fib(K->TC)` in Clausen--Mathew--Morrow,
arXiv:1803.10897, Definition 1.1 and Theorem 1.2.

Equations (3)--(4) forget the sign because quotient extension has matrix
`I`.  The sign survives in the nonidentity loops

```text
sigma^*sigma_!
 =(_S A_S) tensor_S -,

q_!q^*
 =(S tensor_A^L S) tensor_S -,
```

whose matrices are, by (1),

```text
C,       C^(-1).                                       (5)
```

The same finite additivity calculation gives (5) on `TC(S)=TC(k)^n`.
Cyclotomic and finite-field Frobenius operations act diagonally and commute
with every integral matrix.  Relative vanishing therefore supplies no
trivialization of the absolute determinant

```text
det C in {+1,-1}.
```

For Happel's global-dimension-three algebra, (3)--(5) hold with

```text
C=[[2,1],
   [3,2]],

C^(-1)=[[ 2,-1],
         [-3, 2]].
```

Claim 12's determinant-negative formal table satisfies all the matrix and
additivity identities, but it supplies no finite-dimensional algebra:
its zero-product minimal cobar has infinite-dimensional degree-zero
cohomology.  The radical-square-zero negative algebra supplies a genuine
nilpotent quotient, but `q^*` is not perfect because its simple resolutions
are infinite.  These two tests isolate the two load-bearing hypotheses in
the proof above.

## The full theorem-of-the-heart comparison is still `C`

Let

```text
R=K(k),       E=Vect(k)^n.
```

The simple and projective functors give two equivalences

```text
s_K,p_K:R^n -> K(Perf A).
```

Devissage and the theorem of the heart make `s_K` an equivalence.
Composition-series additivity gives the homotopy-commutative comparison

```text
             C
       R^n -------> R^n
        |            |
      p_K|            |s_K
        v            v
       K(A)  ======  K(A).                             (6)
```

Barwick's theorem-of-the-heart statement is at
`references/items/arxiv/1212.5232v4/source/k2-1-rev1.tex`, lines
1311--1317.  Equation (6) holds on the whole `K(k)`-module spectrum, not
only on `K_0`.  Its top determinant line is multiplication by `det C`.
Absolute based torsion retains this scalar; reduced Whitehead torsion
quotients by the scalar units `+1,-1` and removes it.

This failure is structural.  Every nonnegative integer matrix `M` defines
an exact direct-sum functor on `Vect(k)^n`, and if `M` is unimodular its
K-theory map is an equivalence.  For example,

```text
M=[[1,1],
   [1,0]]
```

has determinant `-1`.  Swapping two semisimple factors is even a
duality-preserving symmetric-monoidal equivalence with determinant `-1`.
Consequently additive `E_infinity` structure, Grothendieck--Witt theory,
and diagonal Adams operations do not canonically orient the labelled
factors.  Passing to the opposite category replaces `C` by `C^T`; adjoining
both factors squares and erases the sign.

## The motive-duality defect is the Euler operator

Let `R` be a split smooth proper connective DG algebra over a perfect field,
let

```text
S=H^0(R)/rad H^0(R)=k^n,
X=U(R),       Y=U(S),
f=U(R->S),    f_op=U(R^op->S^op).
```

Raedschelders--Stevenson prove that `f` and `f_op` are isomorphisms in
`NChow(k)`:
`references/items/arxiv/1903.02849v4/source/`
`proper-connective-dgas_-_journal_revision_2.tex`, lines 1064--1127,
especially 1095--1121.

Rigid duality gives

```text
f^vee:Y^vee->X^vee.
```

Let `X_R` be the Euler matrix of `R` in right-projective and
opposite-projective bases.  The evaluation pairing has matrix `X_R`.
If `M` is the matrix of `f^vee`, naturality of evaluation says

```text
M^T X_R=I.
```

Since `f_op` has matrix `I` in the distinguished projective bases,

```text
Delta_R=f_op o f^vee,
[Delta_R]=X_R^(-T).                                    (7)
```

For the grading-reversed Yoneda model

```text
R=RHom_A(S,S),       X_R=C(A)^(-T),
```

and therefore

```text
[Delta_R]=C(A).                                        (8)
```

The quotient theorem does not identify the evaluation-dual basis with the
independently distinguished opposite-projective basis.  Their discrepancy
is exactly (7).  Orlov's smooth proper generalized Green DG algebras realize
every matrix in `SL_n(Z)` as an Euler matrix, so rigid duality supplies
neither symmetry nor an ordinary positive Gram factorization.  At the
Yoneda locus, orienting (8) is precisely the Cartan problem.

## Rees torsion separates valuation from endpoint unit

Let `F` be a bounded based complex of finite free `k[h]`-modules whose
generic fiber is acyclic and whose homology is supported at `h=0`.
The determinant-divisor formula over the PID `k[h]` gives

```text
tau(F_k(h))=c h^nu,       c in k^x, nu in Z.            (9)
```

Over an integral rank lattice the units are

```text
tau=epsilon h^nu,         epsilon in {+1,-1}.           (10)
```

Smith reduction at `(h)` determines `nu` from the lengths of the
`h`-primary homology.  Specialization at `h=1` discards `nu` and retains
`c`, or `epsilon`.  For the Cartan lattice cone,

```text
epsilon=det C(A).                                      (11)
```

Filtration ranks, spectral-sequence pages, and Rees valuations cannot
determine (11): the two pairs `k[h] --h^m--> k[h]` and
`k[h] ---h^m--> k[h]` have the same filtered data and opposite endpoint
units.

Classical finite torsion is also unavailable for the completed minimal
cobar exactly in the unresolved cyclic-support case.  If

```text
Gamma=completed_T_S(V)
```

is minimal, its word-Rees differential specializes at `h=0` to zero.  A
directed cycle in the support of `V` gives words of unbounded length, so
this special fiber has infinite-dimensional homology and the word-Rees
complex is not perfect over `k[h]`.  If the support is acyclic, after
ordering vertices `chi(V)` is strictly triangular and

```text
det(I-chi(V))=1
```

already.  An infinite Rees regularization would therefore need both a new
determinant-class theorem and a new orientation of its endpoint unit.

## Completed-complex Fredholmness does not orient the unit

There is an exact complex-level countermodel to every orientation principle
using only the underlying complete filtered complex.  For scalars
`a_n in k^x`, take

```text
C(a)^(-1)=product_(n>=0) k e_n,
C(a)^0=k f_0 direct-sum product_(n>=0) k f_(n+1),
d(e_n)=a_n f_(n+1).
```

Give `e_n` weight `n+1` and `f_(n+1)` weight `n+2`.  Then the differential
strictly raises filtration, its range is closed, it has a continuous
contraction losing one filtration step, and

```text
H^0(C(a))=k f_0,       H^q(C(a))=0 for q!=0.
```

The torsion of the first `N` reduced pairs is

```text
tau_N=product_(0<=n<N) a_n.                            (12)
```

Thus:

```text
a_n=-1 for all n                 gives oscillating tau_N;
a_0=-1, a_n=1 for n>=1           gives determinant-class unit -1;
a_n=1/(n+1) over C               loses closed range on l^2.
```

Moreover, the linearly compact product of the acyclic pair
`k ---1--> k` is isomorphic to one such pair plus itself.  Multiplicativity
and isomorphism invariance would force an absolute torsion unit `t` to
satisfy `t=-t`.  Hence no sign-refined multiplicative extension of finite
based torsion exists on all acyclic linearly compact complexes in
characteristic different from two.

This does not give a tensor-DGA counterexample.  It proves that finite
cohomology, strict filtration raising, a bounded-loss contraction, and even
a genuine relative determinant class do not orient the endpoint without
using multiplication.  Analytic nuclearity cannot be imposed
coordinate-invariantly either: a formal tangent-to-identity change of
minimal coordinates in the actual cyclic Nakayama cobar can insert
factorial word coefficients while preserving its finite cohomology.

## Exact surviving theorem

For a finite-generator minimal completed tensor DGA

```text
Gamma=completed_T_(k^n)(V)
```

with finite cohomology concentrated in degree zero, Claim 18 constructs a
finite rank-graded determinant object `Y_V` with vacuum `u_V` and

```text
sdim Y_V=det(I-chi(V)).
```

The categorical and torsion routes can succeed only by constructing from
the full multiplication and differential a coordinate-invariant,
degree-preserving, nonsquared trivialization

```text
Det^Z(k u_V) -> Det^Z(Y_V).                            (13)
```

Existence of (13) forces the determinant to be `+1`.  At the unstructured
level it is equivalent to that conclusion.  None of nilpotent invariance,
the theorem of the heart, rigid motive duality, finite Rees torsion,
linearly compact splitting, Fredholm determinant class, trace-log, or Cohn
localization constructs (13).

## Canonical implications

- Claim 23 records the exact K/TC, motive, Rees, and completed-complex
  determinant boundaries.
- Relative nilpotent K/TC, additive theorem-of-heart orientation, ordinary
  rigid-motive positivity, and complex-only Fredholm regularization are
  removed from the live opportunity list.
- A multiplication-sensitive construction of (13) remains live, but its
  statement without an explicit construction is equivalent-strength.
