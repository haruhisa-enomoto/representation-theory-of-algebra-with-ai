# A polyhedral cone governing all projective embeddings

Date: 2026-10-26T06:42:08+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Let A be a nonzero finite-dimensional algebra over an algebraically closed
field, of arbitrary characteristic. Assume that A is E-finite. All
modules are finite left modules. Choose the indecomposable projectives
P_1,...,P_n, up to isomorphism, and identify K_0(proj A) with Z^n using
e_i=[P_i]. Write
g(M) for the class of a minimal projective presentation of M.

There is a full-dimensional pointed closed rational polyhedral cone
C in R^n whose integral points are exactly the g-vectors of tau-rigid
modules of projective dimension at most one. For such a module M and
any projective P,

```text
P embeds in M  <=>  g(M)-[P] belongs to C.                  (1)
```

Thus finitely many linear inequalities determine all projective
embeddings, including sums of different projective types. The boundary
of C contains exactly the rational classes of unfaithful tau-rigid
modules of projective dimension at most one. If all proper quotients
are brick-finite, it is a finite union of their cones. This gives
a common direct-sum power in which an optimal projective submodule has
an unfaithful tau-rigid quotient. It does not bound the modules in the
interior of C or their indecomposable summands.

## 1. The saturated injective cone and E-finiteness

Claim 36 supplies a full-dimensional pointed closed rational polyhedral
cone C of saturated injective projective-presentation classes. Its
statement uses basic algebras and right modules; apply it to the opposite
algebra for left modules. For a nonbasic algebra, transport the cone
through a Morita equivalence with a basic algebra. This equivalence
identifies the indecomposable-projective bases and preserves injective
maps, projective dimension, tau-rigidity and faithfulness.

Explicitly, for basic A one can take

```text
C={g : g dot dimvec Q>=0 for every quotient Q of D_k A},   (2)
```

where D_k A is the left injective cogenerator and coordinates are in the
simple-module basis. Only finitely many quotient dimension vectors occur.
The precise saturation statement is that, for integral g, membership in
C is equivalent to an injection

```text
P(Ng_-) -> P(Ng_+)       for some positive integer N.      (3)
```

Here g_+ and g_- are the coordinatewise positive and negative parts and
P(v)=direct-sum_i P_i^(v_i). Classes of all projective-dimension-at-most-one
modules belong to C. These cone assertions, including positivity of the
functional ell([P_i])=dim P_i on C away from zero, are inherited from
[Claim 36's evidence](2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md).
They do not require E-finiteness or brick-finite proper quotients.

E-finiteness removes the multiplier in (3) and gives a tau-rigid
cokernel. Indeed every integral g has a minimal two-term presilting
representative d:P(g_-) -> P(g_+), since the projective terms of a
minimal presilting complex have disjoint supports. Its differential
has an open orbit in the full affine Hom space. So does d^N in the
space with terms from (3). The nonempty injection locus meets that
open orbit, showing that d^N, and hence d, is injective. Its cokernel
is tau-rigid of projective dimension at most one. Consequently

```text
C intersect Z^n
  ={g(M): M tau-rigid and pd_A M<=1}.                     (4)
```

The presilting representative is unique up to isomorphism: its class
determines its disjoint terms, and two open orbits cannot coexist in
the same irreducible Hom space. Thus multiplying an integral class by
N takes the N-fold direct sum of its representative.

The source for the full-presentation open-orbit argument is
[Claim 35's evidence](2026-09-05-105120-euler-gap-for-projective-dimension-one.md#the-passage-from-arbitrary-presentations-to-rigid-ones).
The use of Claim 36 here replaces an initial construction through the
finite collection of bad presilting cones and removes the proper-quotient
hypothesis from the embedding theorem.

## 2. Faithfulness and the boundary

For a tau-rigid M of projective dimension at most one,

```text
M faithful  <=>  g(M) belongs to int C.                    (5)
```

If M is faithful, evaluation on a vector-space basis of M embeds A
into M^r for some r. By the generic projective-cut theorem, a generic
such injection has tau-rigid cokernel of projective dimension at most
one. Thus r g(M)-[A] belongs to C. As [A] is interior, g(M) is interior.

Conversely, if g(M) is interior, then r g(M)-[A] belongs to C for some
positive integer r. By (4), it is the class of a tau-rigid module V
of projective dimension at most one. The realization lemma below
embeds A into M^r, proving faithfulness.

For clarity, the realization lemma from
[the uniform-power note, Section 1](2026-10-26-060848-projective-multiplicities-and-pure-cuts-after-a-fixed-power.md#1-realizing-an-equality-of-projective-presentation-classes)
says that, if M,V are tau-rigid of projective dimension at most one,
P is projective, and g(V)=g(M)-[P], then a generic map P -> M is
injective with cokernel V. Claim 160 makes its augmented projective
presentation presilting. The minimal injective presentation of V can
be enlarged by contractible summands to fit those same terms. Their
open orbits coincide. Since M's own resolution is injective, the
augmented differential is injective exactly when P -> M is injective.
Thus the equality of classes is actually realized by an exact sequence.

Now assume additionally that every nonzero proper quotient is
brick-finite. Let G_1 be the finite collection of unfaithful
indecomposable tau-rigid modules of projective dimension at most one.
Its finiteness is Claim 59
[without a brick-discreteness hypothesis](2026-10-26-055506-proportional-action-ranks-for-indecomposable-tau-rigid-modules.md).
The boundary of C is exactly the finite union
of cones generated by compatible subsets of G_1 whose direct sum is
unfaithful, together with {0}. Equation (5) proves this on rational
points. Each listed closed cone lies on the boundary, since the same
nonzero ideal annihilates all of its module generators. Conversely
rational points are dense in each rational face of C, so these
finitely many closed cones cover the entire boundary.

This does not identify the individual tilting chambers inside C.

## 3. All projective embeddings and their multiplicities

If P embeds in M, a generic embedding has a tau-rigid cokernel V of
projective dimension at most one. Thus g(M)-[P]=g(V) belongs to C.
Conversely, membership in C supplies such a V by (4), and the
realization lemma gives the embedding. This proves (1), including
the assertion about a generic cokernel.

For basic A the finite test also has the module-theoretic form

```text
P embeds in M  <=>  dim Hom_A(P,Q)<=dim Hom_A(M,Q)
                    for every quotient Q of D_k A.       (6a)
```

Indeed pd M<=1 implies Ext^1_A(M,Q)=0 for every such Q: apply the
long Ext sequence to 0 -> L -> D_k A -> Q -> 0 and use injectivity
of D_k A and Ext^2_A(M,L)=0. Thus g(M) dot dimvec Q=dim Hom_A(M,Q).
Combine this with (2). Although the quotients Q need not have finitely
many isomorphism classes, only their finitely many dimension vectors
enter the test.

Choose primitive integral inward facet normals eta_1,...,eta_s for C,
so that C={x:eta_l(x)>=0 for all l}. Define

```text
c_li=eta_l(e_i).
```

Every c_li is nonnegative, since the positive orthant is contained in
C. For a fixed M as above, define the real polytope

```text
P_M={p in R^n : p_i>=0 and
                  sum_i c_li p_i <= eta_l(g(M)) for every l}.   (6)
```

Its integral points are exactly the multiplicity vectors of projective
modules embedding in M. The polytope is bounded: applying ell to
g(M)-sum_i p_i e_i in C gives

```text
sum_i p_i dim P_i <= dim M.
```

The normals in (6) depend only on A. In particular, for a single
projective type,

```text
gamma_i(M)=min_{l:c_li>0} eta_l(g(M))/c_li,
max{r:P_i^r embeds in M^t}=floor(t gamma_i(M)).             (7)
```

For every i at least one c_li is positive; otherwise P_M would be
unbounded in the e_i direction. Taking a common multiple of the
finitely many positive c_li bounds the denominators in (7), uniformly
in M. Formula (6) is the stronger simultaneous assertion; it does not
assert additivity of the separate maxima in (7).

## 4. A uniform power for optimal mixtures of projective types

There is one positive integer Q_A clearing the denominators of every
vertex of every P_M. To obtain it, take a common multiple of the
absolute values of all nonzero n-by-n minors of the fixed matrix with
rows -e_i^* and (c_l1,...,c_ln). The right-hand sides in (6) are
integers, and a vertex has n independent active constraints. Cramer's
rule proves the assertion, including lower-dimensional P_M.

The multiplier can even be chosen depending only on a bound D for
dim A. For a basic algebra, each primitive facet normal of (2) is a
positive rational multiple of one of its quotient dimension vectors,
so its coordinates are integers between 0 and D. The same bound holds
after passing to a basic algebra of dimension at most D. As n<=D,
every minor just used has absolute value at most n! D^n<=D! D^D.
One permissible choice is the least common multiple of the integers
from 1 to D! D^D. For the separate denominators in (7), the smaller
least common multiple of 1,...,D suffices. These are existence bounds,
not practical computation cutoffs.

Fix any strictly positive real weights w_1,...,w_n and choose a vertex
p maximizing sum_i w_i p_i on P_M. Put a_i=Q_A p_i. By (1) a generic
embedding gives an exact sequence

```text
0 -> direct-sum_i P_i^(a_i) -> M^(Q_A) -> V -> 0,          (8)
```

where V is tau-rigid of projective dimension at most one. If g(M)-p
were interior to C, one could increase any p_i slightly while remaining
in P_M, contradicting maximality. Thus (5) shows that V is unfaithful
or zero. When all proper quotients are brick-finite, it belongs to
the fixed finite additive closure add G_1 from Section 2.

No nonzero projective embeds in any finite direct-sum power V^t.
Indeed an injection P_j -> V^t has preimage in M^(Q_A t) extending
P_j by the projective kernel from (8)^t. This extension splits because
P_j is projective. We obtain an embedding with normalized projective
multiplicity p+e_j/(Q_A t), contradicting the strict positivity of w_j
and the maximizing property of p.

Taking w_i=dim P_i maximizes the total dimension of a projective
submodule. Thus a uniform power gives a maximal projective cut with
unfaithful remainder directly, without first removing a bounded
nonprojective summand. Other positive objectives are allowed as well. Maximizing a single
coordinate p_i, with the other projective multiplicities constrained
to zero, likewise gives a boundary residual class. Its denominator
divides Q_A, since the positive c_li occur among the fixed minors.
Thus the maximal P_i cut of M^(Q_A) has unfaithful cokernel as well;
this cokernel is zero exactly when M belongs to add P_i, by
Krull--Schmidt. The assertion about no projective in any power of the
remainder requires all objective weights positive.

An arbitrary vertex need not have an unfaithful remainder: p=0 is
already a vertex when M is faithful. The maximizing condition matters.

## Canonical implications

Add the polyhedral criterion and simultaneous multiplicity theorem as
Claim 162. Move the uniform-power and rounding portion of Claim 161
to this stronger statement; retain Claim 161's bounded-error assertion
for M itself, which the new theorem does not replace. The argument
uses Claims 35, 36 and 160 and the realization lemma above; it does
not require the bounded-error theorem. Claim 59 is needed only for
the additional finite-boundary-collection assertion when proper
quotients are brick-finite. The embedding, rounding and uniform-power
statements themselves hold for every E-finite algebra.

The finite-size uniqueness target remains open. The finite inequalities
control projective submodules, but do not bound the faithful
indecomposable tau-rigid modules inside C. No module computation, data
output, source download or manuscript edit is used here.
