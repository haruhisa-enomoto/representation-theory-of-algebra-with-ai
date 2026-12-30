# Projective multiplicities and maximal cuts after a fixed direct-sum power

Date: 2026-10-26T06:08:48+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Use finite left modules over an algebraically closed field of arbitrary
characteristic. Assume A is E-finite and every nonzero proper quotient
is brick-finite. Brick-discreteness is not assumed. Write g(M) for the
class of a minimal projective presentation in K_0(proj A).

There is an integer q_A>=1 with the following property. For any tau-rigid
M with pd_A M<=1 and any indecomposable projective P_i, put

```text
m_i(t)=max{r : P_i^r embeds in M^t}.
```

There is a nonnegative rational number gamma_i(M), whose denominator
divides q_A, such that

```text
m_i(t)=floor(t gamma_i(M))             for every t>=1.       (1)
```

Moreover a generic injection of the maximal number of copies at t=q_A
has an unfaithful tau-rigid cokernel V of projective dimension at most
one:

```text
0 -> P_i^(q_A gamma_i(M)) -> M^(q_A) -> V -> 0.              (2)
```

The quotient belongs to the additive closure of the fixed finite list
of unfaithful indecomposable tau-rigid modules of projective dimension
at most one. It is zero only when M belongs to add P_i. Thus a fixed
direct-sum power removes the bounded nonprojective kernel summand from
Claim 161. The projective exponent and quotient multiplicities are not
bounded by this result.

## 1. Realizing an equality of projective-presentation classes

Let M and V be tau-rigid modules of projective dimension at most one,
and let P be projective. Under E-finiteness,

```text
g(V)=g(M)-[P]
```

implies that a generic map P -> M is injective with cokernel V.

Choose a minimal resolution d:Q_1 -> Q_0 of M. By Claim 160, the
presentation

```text
[P direct-sum Q_1 --(u,d)--> Q_0]                            (3)
```

of a generic projective map is presilting. Its class is g(V). A minimal
projective presentation of the tau-rigid V has disjoint projective
supports in its two degrees. The terms of (3) can therefore be obtained
from its terms by adding the same projective W in both degrees.
Adding the contractible differential 1_W produces a presilting
differential with exactly the terms of (3). This differential is
injective, since pd V<=1, and has cokernel V.

Both differentials lie in open orbits in the same irreducible affine
presentation space. There is at most one open orbit, so (3) is isomorphic
to this injective differential. Since d is injective, the kernel of
(u,d) is isomorphic to the kernel of P -> M. This proves the assertion.

Thus the equality of classes is used only together with presilting and
the projective-dimension hypotheses. It is not being treated as a
general criterion for a short exact sequence.

## 2. Direct-sum powers do not repair a failed rational embedding ratio

For any positive integers r,t,k,

```text
P_i^r embeds in M^t
    if and only if P_i^(kr) embeds in M^(kt).                (4)
```

The forward implication follows by taking direct sums. For the converse,
take a generic map P_i^r -> M^t and its presilting complex (3), denoted
by D. Its k-fold direct sum D^k is presilting in the presentation space
for maps P_i^(kr) -> M^(kt). Claim 160 makes a generic map in this latter
Hom space have a presilting presentation, which must belong to the same
open orbit as D^k. If a monomorphism exists, the nonempty open
monomorphism locus meets that generic locus. Hence D^k is injective,
so D is injective. The original generic map is a monomorphism as well.

This statement compares the same rational ratio r/t. It does not assert
additivity of m_i(t) before the rounding in (1).

## 3. The finite cones controlling the limiting multiplicity

Let G be the finite collection of unfaithful indecomposable tau-rigid
A-modules of projective dimension at most one. Its finiteness without
brick-discreteness is established in
[the action-rank extension](2026-10-26-055506-proportional-action-ranks-for-indecomposable-tau-rigid-modules.md).
Let S run over the finitely many subsets of G whose direct sum is
tau-rigid and unfaithful. Include the empty subset, with cone {0}.
For each S write

```text
C_S=cone{g(G):G in S}.
```

The sequence m_i(t) is superadditive and is bounded above by
t dim M / dim P_i. Consequently

```text
gamma_i(M)=lim_(t->infinity) m_i(t)/t
          =sup_(t>=1) m_i(t)/t                            (5)
```

exists and is finite. For example, for fixed s, write t=us+v and use
m_i(t)>=u m_i(s) to obtain the lower bound on the limit inferior;
taking the supremum over s proves (5).

Apply Claim 161 to M^t. It gives

```text
0 -> P_i^(a_t) direct-sum E_t -> M^t -> V_t -> 0,
m_i(t)-L <= a_t <= m_i(t),                              (6)
```

where E_t belongs to a fixed finite list and V_t is tau-rigid,
unfaithful or zero, and belongs to add G. All terms have projective
dimension at most one. Choose an infinite subsequence on which the
basic support of V_t is a fixed S. Its summand multiplicities divided
by t are bounded, since dim V_t<=t dim M. Pass to a further convergent
subsequence. Dividing the equality of presentation classes from (6)
by t gives

```text
g(M)-gamma_i(M)[P_i] in C_S.                           (7)
```

The bounded E_t disappears in this limit. Notice that (7) uses an
actually compatible unfaithful subset S, rather than arbitrary
nonnegative combinations of the entire finite list G.

## 4. A rational optimization with a uniform denominator

For fixed i and S, consider the nonnegative solutions of

```text
g(M)=lambda[P_i]+sum_(G in S) b_G g(G),
lambda>=0,       b_G>=0.                               (8)
```

This is a compact polytope when nonempty. Indeed the linear functional
on K_0(proj A) sending a projective class to its vector-space dimension
sends [P_i] to dim P_i and g(G) to dim G, because pd G<=1. Applying it
to (8) gives

```text
dim M=lambda dim P_i+sum b_G dim G.
```

All its coefficients on the right are positive, so the nonnegative
variables are bounded. Let Gamma be the largest value of lambda over
the finitely many nonempty polytopes (8). Equation (7) shows that
Gamma>=gamma_i(M).

The maximum is achieved at a vertex of one of these polytopes. The
columns corresponding to its nonzero variables are linearly independent.
Choose a nonsingular square minor of those columns and solve the
corresponding equations. Their entries and the coordinates of g(M)
are integers, so all vertex coordinates have denominators dividing
the absolute value of that minor.

There are only finitely many matrices with columns taken from the
fixed vectors [P_i] and g(G), for all i and G in the finite collection.
Let q_A be a common positive multiple of all their nonzero square
minors' absolute values. It is independent of M. Multiplying an optimal
solution of (8) by q_A therefore gives integers

```text
a=q_A Gamma,       b'_G=q_A b_G,
g(M^(q_A))-a[P_i]=g(V),
V=direct-sum_(G in S) G^(b'_G).                        (9)
```

The module V is tau-rigid, unfaithful or zero, and has projective
dimension at most one. Section 1 realizes (9) as an exact sequence
0 -> P_i^a -> M^(q_A) -> V -> 0. Hence

```text
Gamma=a/q_A <= m_i(q_A)/q_A <= gamma_i(M).
```

All inequalities are equalities. This proves rationality with the
uniform denominator, equality m_i(q_A)=q_A gamma_i(M), and (2).
It also identifies gamma_i(M) with the finite optimization in (8).

## 5. The exact integer multiplicities

Equation (5) immediately gives m_i(t)<=floor(t gamma_i(M)). For the
reverse inequality put r=floor(t gamma_i(M)). Taking t direct sums of
(2) embeds P_i^(q_A t gamma_i(M)) into M^(q_A t). Restrict that
injection to P_i^(q_A r). By (4), this implies that P_i^r embeds in
M^t. Therefore m_i(t)>=r, proving (1).

If V=0 in (2), then M^(q_A) is isomorphic to a direct sum of copies
of P_i. Krull--Schmidt implies M in add P_i. Conversely the maximal
cut of a module in add P_i has zero quotient. Thus a nonprojective
indecomposable M always has V!=0 in (2).

For sufficiently large indecomposable M, Claim 59's strengthened
regular-copy bound also gives

```text
gamma_i(M)>=m_i(1)>=floor(dim M/(D^2 c_D)).             (10)
```

This is a lower bound. It does not limit the simultaneous growth of
the exponent and the multiplicities in V. The result concerns one
chosen indecomposable projective at a time and does not assert
additivity for arbitrary sums of different projective types.

## Canonical implications

Strengthen Claim 161 with the uniform power (2), rational asymptotic
multiplicity and exact rounding formula (1). Claim 160 supplies the
arbitrary-map presilting property that realizes the numerical relation
and proves (4); maximal-cut endpoint data alone do not do this.
The nonprojective finite-error theorem for M itself remains useful.
Finite-size uniqueness remains open. No module computation, data
output, source download or manuscript edit is used here.
