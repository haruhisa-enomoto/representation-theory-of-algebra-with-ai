# Endomorphism algebras of finite parameter families are two-Gorenstein

Date: 2026-09-08T23:44:25+09:00
Agent: /root/gsc_n2; independently audited and curated by /root
Status: proved/agent; a proper-class construction obstruction

Let Lambda=Lambda(q) be the 36-dimensional algebra in the independently
audited skew Markov construction, over any field k with q nonzero. Let
U_lambda have dimension vector (1,1,0), with a=lambda and A=1. For any
finite nonempty subset F of k^times, put

```text
M=Lambda direct-sum (direct-sum_(lambda in F) U_lambda),
Gamma=End_Lambda(M).
```

Then both self-injective dimensions of Gamma are exactly two. In particular,
no finite segment of the infinite syzygy orbit of U_1 gives a Gorenstein
symmetry counterexample by this construction. The explanation is exact
cancellation in the Auslander–Reiten translation, rather than escape from a
finite list of parameters.

## 1. Frobenius form and the side of the Nakayama action

Use a_i,a_i':i->i+1 cyclically, with a_1=a,a_2=b,a_3=c. Put
x_1=q,x_2=x_3=1 and omega_i=B_(a_i), the lower-case length-six g-cycle.
The established path basis and socle calculation give

```text
B_(a_i')=(x_i/x_(i+1)) omega_i,
soc(e_i Lambda)=k omega_i.
```

Define a linear form ell by ell(omega_i)=x_(i+1) and zero on every other
vector of that basis. This is Frobenius: a nonzero right ideal meets a
nonzero simple socle, and multiplication by an appropriate vertex
idempotent isolates a socle vector on which ell is nonzero. Thus the
right radical of the associative pairing ell(xy) is zero; finite dimension
gives nondegeneracy on both sides.

Use the convention ell(xy)=ell(y nu(x)). For an arrow alpha, its only
normal-basis partner giving a nonzero value of ell is its complementary
length-five g-path. Comparing the two resulting socle cycles gives

```text
nu(a_i)=a_i,
nu(a_i')=(x_i/x_(i+2)) a_i'.
```

Indeed ell(B_(a_i))=x_(i+1)=ell(B_(g(a_i))), whereas
ell(B_(a_i'))=x_i and ell(B_(g(a_i')))=x_(i+2). The diagonal arrow
scalings preserve the relations: for the two terms of each relation the
products of arrow scalars agree, and cubic zero relations are only scaled.
The complement calculation checks the Nakayama identity against the entire
path basis. Consequently

```text
nu(a)=a, nu(A)=q A, nu(b)=b, nu(B)=q^-1 B, nu(c)=c, nu(C)=C.
```

To fix the module convention rather than infer it from a name, define
Lambda -> D Lambda by z -> [x -> ell(xz)]. The usual dual bimodule action
satisfies (b f)(x)=f(xb), (f b)(x)=f(bx). The Nakayama identity then gives

```text
D Lambda ~= _1 Lambda_nu.
```

Thus the Nakayama functor N=D Hom_Lambda(-,Lambda), on finite right
modules, is (-)_nu. Since Lambda is self-injective this is an exact
autoequivalence on all finite modules, not merely on projectives. On our
two-dimensional modules the twisted arrow matrices are a=lambda,A=q,
so normalization of A yields

```text
N(U_lambda) ~= U_(lambda/q).                            (1)
```

The established exact recurrence is

```text
Omega^2 U_lambda ~= U_(q lambda).                       (2)
```

For completeness, the relevant formula for translation follows directly
from a projective presentation P_1 --d--> P_0 -> U -> 0. Dualizing
the cokernel defining Tr U gives

```text
D Tr U = ker(N(d):N(P_1)->N(P_0))
       = N(Omega^2 U).
```

Hence (1)–(2) give actual module isomorphisms

```text
tau U_lambda ~= U_lambda,   tau^-1 U_lambda ~= U_lambda. (3)
```

For the inverse, use the dual injective-copresentation definition, or the
inverse autoequivalence on the stable category; these modules are
indecomposable and have no projective summands, so stable isomorphisms lift
to ordinary ones. This verifies the twist direction without assuming a
convention for the symbol nu.

## 2. A two-sided projective resolution of every Gamma-injective

Here is the general elementary mechanism. Let Lambda be self-injective,
M a generator-cogenerator, and suppose every nonprojective indecomposable
summand U of M has tau U and tau^-1 U in add(M). Use ordinary composition
in Gamma=End_Lambda(M), so H=Hom_Lambda(M,-) takes values in right
Gamma-modules.

The right Gamma-injectives are D Hom_Lambda(U,M), with U ranging over
the indecomposable summands of M. If U is Lambda-projective, the natural
duality

```text
D Hom_Lambda(U,M) ~= Hom_Lambda(M,N U)
```

makes this injective Gamma-module projective, since N U is in add(Lambda).

For a nonprojective U, dualize the left exact sequence obtained by applying
Hom_Lambda(-,M) to a minimal projective presentation of U. The same
duality for projectives and left exactness of H give an exact sequence

```text
0 -> H(tau U) -> H(N P_1) -> H(N P_0)
  -> D Hom_Lambda(U,M) -> 0.                            (4)
```

Every term preceding the last is Gamma-projective by the hypothesis.
Thus every right Gamma-injective has projective dimension at most two,
which gives id(_Gamma Gamma)<=2.

For the other side, take a minimal injective copresentation
0->U->I^0 --d--> I^1. Apply H and then D. The natural identification
D H(I^j)=Hom_Lambda(N^-1 I^j,M), followed by the left exactness of
Hom_Lambda(-,M), gives

```text
0 -> Hom_Lambda(tau^-1 U,M)
  -> Hom_Lambda(N^-1 I^1,M)
  -> Hom_Lambda(N^-1 I^0,M)
  -> D Hom_Lambda(M,U) -> 0.                            (5)
```

Here coker(N^-1 d)=N^-1 Omega^-2 U=tau^-1 U. All preceding terms
are left Gamma-projectives. This proves id(Gamma_Gamma)<=2.

For the present M and any U_lambda summand, both (4) and (5) are minimal
and have nonzero leftmost terms. For (4), the projective presentation of
U_lambda is P_2 -> P_1 -> U_lambda, with map left(a-lambda A).
The map between the two Lambda-projectives is radical, and the nonzero
kernel term tau U_lambda=U_lambda has no projective summand. The
equivalence add(M)->proj Gamma preserves radical maps, so (4) is a
minimal projective resolution of length two. The dual argument applies
to (5). Therefore both upper bounds are attained.

Equation (3) supplies the required translation closure for any finite set
of parameters, not just an orbit segment. This proves the assertion.

## 3. Consequence for the resumed GSC attack

The new infinite syzygy orbit does not produce a one-sided finite
self-injective dimension here: its Nakayama shift cancels one second
syzygy, so the relevant relative-resolution endpoint is already present
in every chosen parameter summand.

This closes the stated construction for all finite parameter sets and
all fields. It neither resolves Gorenstein symmetry nor gives any new
information about the general canonical finite-pd kernel W from GSC
claim 87. That kernel still lacks a proved translation/completion
condition of the form used in (4)–(5).

Inputs: the all-field normal basis and exact recurrence recorded in
`threads/periodicity-conjecture-proof/notes/2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md`.
The Frobenius and endomorphism-algebra arguments above are supplied here.
No numerical endomorphism-algebra search or GAP invocation was used.

## Canonical implications

Claim 89 closes this endomorphism-algebra construction for every finite
nonempty parameter set, over every field with nonzero parameters. It does
not close mixed generators containing additional simples, nor the canonical
cosyzygy condition of claim 87. Gorenstein symmetry remains open.
