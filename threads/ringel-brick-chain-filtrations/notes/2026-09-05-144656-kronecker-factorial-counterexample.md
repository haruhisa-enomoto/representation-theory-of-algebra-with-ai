# More than factorially many brick chain filtrations over the three-arrow Kronecker algebra

Date: 2026-09-05T14:46:56+09:00
Agent: Codex (GPT-6)
Status: proved/agent; not owner-checked

## Statement and conventions

Let Q be the quiver with three arrows from vertex 1 to vertex 2, and let
A=CQ. This is a fixed five-dimensional hereditary algebra with radical
square zero. We use representations with column-vector arrow maps from
vertex 1 to vertex 2. Equivalently these are right modules for the path
algebra with paths multiplied in traversal order; transpose the displayed
matrices for QPA's row-action convention. Taking the opposite algebra gives
the left-module formulation. Composition length is total vector-space
dimension because the two simple modules are one-dimensional.

Write f(M) for the number of actual brick chain filtrations of M. A
two-step filtration `0<U<M` is a brick chain filtration if U and M/U are
bricks and `Hom(U,M/U)=0`. The following statements concern actual
submodules, not multiplicities in a cycle or families up to deformation.

**Theorem.** For every integer r>=3 there is a nonempty Zariski-open set of
representations of Q of dimension vector `(18r,12r)` such that every M in
this set is a brick and has at least `2^((r-1)(r-2))` two-step brick chain
filtrations. Their first terms have dimension vector `(6r,6r)` and are
pairwise nonisomorphic bricks.

In particular, for r=512, M has length m=15360 and

```text
f(M) >= 2^260610 > 2^215040 > 15360!.
```

The last inequality uses `15360<2^14`. Thus the universal factorial bound
is false, answering Ringel's second question in Section 3.2 affirmatively.
His theorem bounding **torsional** brick chain filtrations by m! is
unaffected.

There is also a general upper bound: for every finite-dimensional algebra
over an algebraically closed field and every module of length m,
`f(M)<=2^(m^2)`. Thus the quadratic order of the exponent is necessary in a
uniform bound, already for a fixed hereditary algebra. The constants in
the exponent are not asserted to be optimal.

## 1. An enumerative formula

Fix n>=1 and dimension vectors

```text
alpha=(3n,2n),   beta=(n,n),   gamma=(2n,n).
```

Then `<beta,gamma>=2n^2+n^2-3n^2=0`. Let N_n denote the number of
beta-dimensional subrepresentations of a general alpha-dimensional
representation. Derksen--Schofield--Weyman's incidence construction and
Schubert formula apply to this acyclic quiver. Their general fiber is
finite and reduced, and its cardinality is the intersection number below.

Let P_n be the partitions contained in an n by n square, padding by zeros
to n parts. Set `bar(lambda)=(n-lambda_n,...,n-lambda_1)`. Write
`c(lambda,mu;nu)` for a Littlewood--Richardson coefficient and
`c(rho,sigma,tau;eta)` for the coefficient in a product of three Schur
functions. The formula specializes to

```text
N_n = sum_{rho,sigma,tau in P_n}
      c(rho,sigma,tau;(2n)^n)
      c(bar(rho),bar(sigma),bar(tau);n^n).
```

Here `(a)^b` denotes the rectangular partition with b parts equal to a.
If the Schubert convention transposes the complements on the target
Grassmannian, applying the symmetric-function involution that transposes
all partitions leaves its top rectangle n^n fixed and gives precisely
the same second coefficient.

For irreducible polynomial GL_n representations, rectangle duality gives
`V_bar(rho) = det^n tensor V_rho^*`. Consequently the two coefficients in
each summand are equal: the multiplicity of det^(2n) in a tensor product
equals the multiplicity of det^n in det^(3n) times its dual. Complementing
all three variables gives a sum of squares of
`c(lambda,mu,eta;n^n)`. Finally,

```text
c(lambda,mu,eta;n^n) = c(lambda,mu;bar(eta)).
```

Indeed `det^n tensor V_eta^*=V_bar(eta)`, so this identity is tensor-Hom
adjunction for the one-dimensional representation det^n. Complementation
is a bijection of P_n, hence

```text
(1)    N_n = sum_{lambda,mu,nu in P_n} c(lambda,mu;nu)^2.
```

All coefficients of the wrong degree are zero. In particular N_n>0.
These identities can be computed in GL_n because every partition whose
coefficient is extracted has at most n parts.

## 2. The enumerated points give brick chain filtrations

Let R=Rep(Q,alpha), G=Gr(n,3n) times Gr(n,2n), and

```text
Z = {(M,U) in R times G : U is a subrepresentation of M}.
```

The projection Z to G is a vector bundle: for fixed vertex subspaces,
the three arrow-invariance conditions are independent linear conditions
on the arrow matrices. Thus Z is smooth and irreducible. Its dimension
equals dim R because `<beta,gamma>=0`. Projection q:Z->R is proper and,
since N_n>0, dominant. There is a nonempty open set of R over which every
fiber consists of N_n reduced points.

We must additionally prove that all those points have brick submodule
and brick quotient. Each of the dimensions beta, gamma, alpha has a
nonempty brick locus, as follows. Choose distinct scalars d_1,...,d_n,
put D=diag(d_1,...,d_n), and let E be the all-ones matrix. Their simultaneous
centralizer consists of the scalar matrices: commuting with D makes a
matrix diagonal, and commuting with E equates its diagonal entries.

The following triples of arrow matrices define bricks:

```text
beta:    I, D, E;

gamma:   [I 0], [0 I], [D E];

alpha:   [I 0 0]    [0 I 0]    [D E 0]
         [0 I 0],   [0 0 I],   [0 0 I].
```

For beta this is the simultaneous-centralizer calculation. For gamma,
intertwining the first two arrows forces an endomorphism to have source
matrix diag(X,X) and target matrix X. The third forces XD=DX and XE=EX.
For alpha, the first two arrows force source diag(X,X,X) and target
diag(X,X), and again the third forces these two commutations. Thus every
endomorphism is scalar.

On Z, let F be the locus where the tautological subrepresentation or
quotient is not a brick. Upper semicontinuity of endomorphism dimension
makes F closed; this can be checked in local frames of the tautological
bundles. It is proper: the point given by the direct sum of the displayed
beta and gamma bricks has both desired properties. Since Z is irreducible,
`dim F<dim R`. Properness of q now shows that q(F) is closed and proper in
R. Separately, the displayed alpha brick shows that the ambient brick
locus is nonempty and open in R.

Intersect the complement of q(F), the ambient brick locus, and the open
set with finite reduced fibers. All are nonempty opens in the irreducible
affine space R, so their intersection Omega is nonempty. For M in Omega,
every beta-dimensional submodule U and its quotient V=M/U are bricks.
Moreover, the tangent-space formula for the quiver Grassmannian is

```text
T_U Gr_beta(M) = Hom_Q(U,M/U).
```

The tangent space is zero because the fiber is finite and reduced.
Thus each of its N_n points is a two-step brick chain filtration.

They also have distinct first brick isomorphism classes. If U and U'
were isomorphic, composing an isomorphism U->U' with the inclusion in M
and projection to M/U would give a map in Hom(U,M/U)=0. Hence U' is
contained in U, and equal dimension forces U'=U.

This proves that (1) counts distinct filtrations and distinct ordered
brick types of the required form, without invoking a refinement theorem.
It does not say that these are all the brick chain filtrations of M.

## 3. A large Littlewood--Richardson coefficient

We use the integer-hive formula for Littlewood--Richardson coefficients.
In a triangular lattice of side r, write the vertices as (i,j) with
i,j>=0 and i+j<=r. The coordinate unit vectors have angle 60 degrees.
A hive assigns numbers to these vertices such that in every elementary
rhombus the sum at the obtuse vertices is at least the sum at the acute
vertices. Normalize the value at (0,0) to zero.

Consider the integral labeling

```text
h(i,j) = -2(i^2+ij+j^2) + 4ri + 6rj.
```

Every elementary rhombus has slack exactly 2. One direct check uses the
three pairs of unit directions
`((1,0),(0,1))`, `((1,0),(1,-1))`, `((0,1),(-1,1))`:
for any valid translate, `h(p+u)+h(p+v)-h(p)-h(p+u+v)=2`.

At each interior vertex independently add either 0 or 1, keeping the
boundary fixed. Each rhombus slack can decrease by at most 2, so every
result remains an integer hive. There are `(r-1)(r-2)/2` interior vertices,
giving that many independent binary choices.

The successive boundary differences along
`(0,0)->(r,0)`, `(r,0)->(0,r)`, and `(0,0)->(0,r)` are respectively

```text
lambda_i = mu_i = 4r-4i+2,
nu_i             = 6r-4i+2,          1<=i<=r.
```

These are partitions with `|lambda|+|mu|=|nu|`. The boundary is in the
ordinary hive convention for c(lambda,mu;nu), with the third side giving
the total rather than a second input. All three partitions fit in the
square of side n=6r. The hive theorem therefore gives

```text
c(lambda,lambda;nu) >= 2^((r-1)(r-2)/2).
```

Their lengths are r, so the coefficient can equally be evaluated in
GL_r or GL_(6r). Retaining just its square in (1) proves
`N_(6r)>=2^((r-1)(r-2))`. Section 2 then proves the theorem.

The full symbolic witness may be taken to have algebraically independent
entries in its three `(12r) by (18r)` matrices over Q, over an algebraic
closure of the resulting rational-function field. The nonempty-open
argument also gives examples over C. No numerical matrices of size
`6144 by 9216` have been enumerated or asserted to pass the genericity
conditions.

## 4. A uniform upper bound and its growth order

Theorem B in the [torsion-part note](2026-09-03-090503-torsion-part-theory.md)
gives, for d=dim_k M,

```text
#{U<=M : dim_k U=s, Hom(U,M/U)=0} <= C(d,s) 2^(s(d-s)).
```

Its proof covers the Grassmannian by C(d,s) affine charts, each with
s(d-s) variables and quadratic module-invariance equations, and bounds
isolated points by the affine Bezout inequality. This statement holds
over any field by scalar extension for the Hom-vanishing condition.

In any brick chain filtration the first nonzero term U satisfies
Hom(U,M/U)=0, and removing it leaves a brick chain filtration of M/U.
The pair consisting of U and that quotient filtration determines the
original actual chain. Put f(0)=1 and induct on d. Using the induction
hypothesis `f(M/U)<=2^((d-s)^2)`, we obtain

```text
f(M) <= sum_{s=1}^d C(d,s) 2^(s(d-s)) 2^((d-s)^2)
     = 2^(d^2) sum_{s=1}^d C(d,s) 2^(-ds)
     <= 2^(d^2) sum_{s=1}^d (d/2^d)^s
     <= 2^(d^2) sum_{s=1}^d 2^(-s)
     < 2^(d^2),                         d>=1.
```

Thus `f(M)<=2^(d^2)` over any field. Over an algebraically closed field,
pass to a Morita-equivalent basic algebra. Exact equivalence identifies
subobject lattices, Hom vanishings, bricks, homogeneous filtrations, and
composition lengths. Its simple modules are one-dimensional, so the
transported module has vector-space dimension m=length(M). This proves
`f(M)<=2^(m^2)` without a basicness hypothesis on the original algebra.

For the three-arrow family, m=30r and the lower exponent is
`m^2/900-m/10+2`. In particular no bound `2^o(m^2)` holds uniformly, even
on the bricks of this fixed algebra. This precise statement only needs
the subsequence of lengths divisible by 30.

## 5. Consequences and remaining scope

The r=512 example also refutes the unrestricted levelwise bound
`|Sol_s(M)|<=C(m,s)`, the total bound `|Sol(M)|<=2^m`, the bound m! on
maximal chains of Sol(M), and the weighted foundation inequality
`sum_{U in H(M)} (m-length(U))!<=m!`. Here `Sol(M)` consists of the
submodules with Hom(U,M/U)=0, and H(M) consists of its nonzero terms
filtered by one brick.

Indeed there are more than m! distinct solid submodules of the same
length, all themselves bricks. Each has positive foundation weight;
the same-length submodules form an antichain, and every one belongs to
a maximal chain of the finite poset Sol(M). No maximal chain can contain
two of them. Also `C(m,s)<=2^m<m!` for this m. These are general
counterexamples to the inequalities suggested by the earlier bounded
census; its recorded finite computations remain unchanged.

The positive distributive and direct-sum results remain valid. This
algebra has infinitely many bricks already of dimension (1,1), so this
construction says nothing negative about the factorial bound restricted
to representation-finite or tau-tilting finite algebras. Those restrictions
remain open here beyond the recorded positive cases. The theorem also
shows that algebra dimension, radical square zero, and global
dimension one do not restore the unrestricted factorial bound.

## Sources and verification

- Claus Michael Ringel, *Brick chain filtrations*,
  [arXiv:2411.18427v4](https://arxiv.org/abs/2411.18427v4), local
  `references/items/arxiv/2411.18427v4/source/bricks5.tex`, lines 597--618:
  the torsional factorial theorem and the two questions.
- Harm Derksen, Aidan Schofield, Jerzy Weyman, *On the number of
  subrepresentations of a general quiver representation*,
  [arXiv:math/0507393v2](https://arxiv.org/abs/math/0507393v2),
  J. London Math. Soc. 76 (2007), 135--147, DOI 10.1112/jlms/jdm043.
  Local `references/items/arxiv/math-0507393v2/source/arxiv-source.tex`,
  lines 324--355: incidence bundle, properness, and dimension;
  lines 384--443: Schubert formula, reduced general fiber, and eqstar.
  These exact inputs have been checked against the versioned TeX.
- Allen Knutson, Terence Tao, *The honeycomb model of GL_n(C) tensor
  products I: Proof of the saturation conjecture*,
  [arXiv:math/9807160v4](https://arxiv.org/abs/math/9807160v4), local
  `references/items/arxiv/math-9807160v4/source/honey.tex`,
  lines 2450--2528: integer hives, the rhombus inequalities, boundary
  partial sums, and the Littlewood--Richardson count.

The [verification record](../../../results/paper-conjecture-resolutions/kronecker-factorial-counterexample.md)
links the machine-readable certificate and programs. It verifies all
392448 rhombus constraints at r=512, including the worst case over every
binary interior perturbation, and the exact factorial comparison. Sage
independently compares the Schur sum with a Chern-root coefficient for
n<=3, evaluates the Schur sum also at n=4, and checks the hive boundary
coefficients through r=4. QPA verifies the three displayed brick families
at n=1,2,3 over Q. These are bounded checks of the ingredients; Sections
1--3 supply the geometric existence proof for the large counterexample.

The forward-citation audit is incomplete: an exact-title OpenAlex lookup
identified Ringel's paper and returned no citing works, while Semantic
Scholar returned HTTP 429. No claim of exhaustive novelty verification is
made. This limitation does not replace or weaken the stated need to check
the proof itself.

## Canonical implications

Add claim 56 for the quadratic-exponential lower bound and the refutation
of the universal factorial bound; strengthen claim 39 with the explicit
upper bound. Correct the ledger's general factorial status and retain
claims 40 and 44 for their positive hypotheses. No manuscript is changed.
