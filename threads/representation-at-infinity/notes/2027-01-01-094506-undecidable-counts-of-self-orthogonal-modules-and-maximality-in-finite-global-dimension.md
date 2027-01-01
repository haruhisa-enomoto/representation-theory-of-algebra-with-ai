# Undecidable counts of self-orthogonal modules and maximality in finite global dimension

Date: 2027-01-01T09:45:06+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Decision problems

Let k be **any field of characteristic zero**. Use finite left
modules. A family is self-orthogonal if

    Extⁱ(X,Y)=0             for all i>0 and every ordered pair,

including equal members. We count distinct indecomposable
isomorphism classes. Write n(A) for the number of simple
types and so(A) for the supremum of sizes of finite such
families.

**Theorem.** There is a computable sequence of connected split
basic ordinary algebras B_e on one fixed number of simples,
given over ℚ with the same conclusions after scalar extension
to k, with the following properties. Let W_e run over the
computably enumerable subsets of ℕ in a standard program
enumeration.

1. One has so(B_e)>n(B_e) if and only if W_e is nonempty.
2. The following three conditions are equivalent, and hold
   exactly when W_e is finite.
   * There are only finitely many indecomposable self-orthogonal
     B_e-modules.
   * so(B_e) is finite.
   * There is no infinite self-orthogonal family.
3. There is no computable upper bound in the input length on
   the finite values of so(B_e).

Thus having a self-orthogonal module with more summands than
simple types is Σ⁰₁-complete on this family, and the three
finiteness problems are Σ⁰₂-complete in e. The algebras B_e
have infinite global dimension.

There is also a decision result in **finite global dimension**.
We give connected split basic directed algebras A_e of uniformly
bounded global dimension, on a fixed number of simples, and
a prescribed basic self-orthogonal module G_e with a fixed
number of summands. Then:

* G_e is maximal among self-orthogonal modules if and only
  if W_e is empty.
* There is exactly one maximal self-orthogonal family containing
  the summands of G_e, and it is finite if and only if W_e
  is finite. If W_e is nonempty this family already has
  more members than n(A_e).

In particular maximality of a prescribed self-orthogonal
module of finite projective dimension is undecidable, even
for directed algebras. So is existence of a **finite maximal
enlargement**. The enlargement need not generate the derived
category. These are also questions about presilting objects
when one restricts attention to stalk modules in the perfect
category. We make no assertion here about maximality with
respect to complexes of arbitrary amplitude.

### Ingredients of the proof

We use the [finite Lie algebra construction](../../self-orthogonal-pathologies/notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md)
with its [finite tests on two simple Lie factors](../../self-orthogonal-pathologies/notes/2026-12-04-172131-finite-tests-for-self-orthogonal-diagrams-of-two-semisimple-lie-algebras.md).
It works with any fixed finite number of copies of split sl₂.
We detail the change to rational coefficients below. Among
its mutually compatible modules one can test the invertibility
of any polynomial in the Casimirs and the Cartan elements on
simple Lie algebra representations.

The arithmetic step makes these *invertibility* tests recognize
solutions of polynomial *equalities* in positive integers.
It also allows rejecting every witness for a given integer
other than those of smallest size. In particular the proof
does not require a finite-fold version of the Diophantine
representation theorem. The other inputs are the
[realization by projective and injective complexes](../../self-orthogonal-pathologies/notes/2026-12-04-172131-realizing-finite-derived-tests-on-ordinary-self-orthogonal-families.md)
and its constituent one-point constructions. The cited
internal results have status proved/agent.

## 1. Polynomial tests on highest weights

A label consists of finitely many positive integers l_i.
For each i consider the pair of commuting operators C_i,H_i
on the tensor product of the simple sl₂ modules of dimensions
l_i. They act in their own factors. Use the Casimir plus
one and the Cartan element, respectively, normalized so that
their eigenvalues are

    C_i = l_i²,              H_i = 1−l_i, 3−l_i, …, l_i−1.

We will require finitely many polynomials with integer
coefficients in these operators to be invertible. Rational
coefficients with fixed denominators may equally be used by
clearing denominators. The test for each polynomial says
that it never vanishes for independent choices of the H_i
in the displayed ranges.

**Arithmetic assertion.** There is a fixed number of factors
and a computable list of such tests depending on e, with
degrees uniformly bounded, for which the accepted labels
map onto W_e with finite fibers. One more factor can multiply
the number of labels by any prescribed fixed integer L>0,
without changing the degree bound beyond a fixed constant.

For the Diophantine input use the Davis–Putnam–Robinson–
Matiyasevich theorem in the form in
[Pasten, arXiv:2012.14054v3](https://arxiv.org/abs/2012.14054v3),
arxiv-source.tex lines 248–252. There is a fixed integer
polynomial P with

    n∈W_e  ⇔  P((2e+1)²,n,t₁,…,t_r)=0  for some t_i∈ℕ.

Indeed apply the theorem to the enumerable set of pairs
((2e+1)²,n) with n∈W_e. Encode each nonnegative integer t,
including n, by eight positive odd lengths a_i via

    t = (∑ a_i² − 8)/8.

Every such octuple gives a nonnegative integer. Conversely
write t as a sum of four squares by Lagrange's theorem and
use |2m−1|, |2m+1| for each square m². Each t has only
finitely many encodings. Write a₁ for the length coding the
first argument of P, a₂,…,a₉ for the octuple coding n,
and a₁₀,…,a_b for the others. Substitution and clearing
denominators give a fixed polynomial

    Q(a₁²,…,a_b²)

whose zero is the desired relation. We may suppose b≥10.

Require all a_i to be odd, using invertibility of H_i²−1.
To make a₁=2e+1, require invertibility of

    C₁−(2j+1)²   for 0≤j<e,          H₁²−(2e+2)².

The last test excludes all odd lengths larger than 2e+1.

### Auxiliary factors of bounded length

Set M=max a_i. Use a fixed number of additional factors
of lengths N_j, with operators denoted C'_j,H'_j. Require

    H'_j,        C'_j−H_i²  (all i),       (1+2∑ C_i)²−(H'_j)²

to be invertible for every j. These are precisely the
requirements

    N_j even,               M < N_j < 1+2∑ a_i².

Indeed H_i runs over the even integers of magnitude at most
a_i−1 and H'_j over the odd integers of magnitude at most
N_j−1. The choice N_j=M+1 always works.

Each variable Z_j=(1−H'_j)/2 has integral eigenvalues
including every integer from 0 to (M+1)/2. Thus a sum of 2s
fresh Z variables can independently realize every integer
from 0 to sM, for fixed s. Use enough different auxiliary
factors to make all choices within each polynomial independent.

### Testing equality by invertibility

Choose d large enough that

    |Q(a₁²,…,a_b²)| < (M²+1)^{2d}

for every M≥1. This is possible since Q is fixed. For each
i and each of four positions j form an expression

    R_{ij} = ∑_{h=0}^{d−1} (C_i+1)^h
                     ∑_{v=1}^4 (Z_{h,v,1}+Z_{h,v,2})²,

using fresh variables in each position. Require invertibility
for all i of

    Q² − (1+∑_{j=1}^4 R_{ij}²)².                                  (2)

If Q=0 these are invertible since all the evaluated numbers
are integers and the parenthesis is strictly positive.
Otherwise choose i with a_i=M. Now R_{ij} can take every
value from zero to (M²+1)^d−1 by base M²+1 expansion.
Each digit is at most M², hence a sum of four squares with
roots of magnitude at most M. Write |Q|−1 as a sum of four
squares. These four nonnegative roots can be realized
simultaneously as the R_{ij}, contradicting (2). Thus the
tests impose precisely Q=0.


### Keeping only finitely many witnesses

Put T=∑_{i=10}^b a_i². For i≥10 and j=1,2,3,4 use
independent fresh variables and set

    w_i = 1 + 2∑_{u=1}^{2b} Z_{i,u},       r_j = ∑_{u=1}^{2b} Z'_{j,u}.

Here Z' means another variable of the same kind. Test
invertibility of

    Q(C₁,…,C₉,w₁₀²,…,w_b²)²
       + (T−1−∑_{i=10}^b w_i²−∑_{j=1}^4 r_j²)²,                  (3)

writing T as the corresponding sum of C_i. A zero value
would give another valid witness with strictly smaller T,
since the |w_i| are positive and odd. Conversely for any
such smaller witness, the w_i can take those positive
odd lengths, since they are at most √T≤√b M. The difference
T−1−∑ w_i² lies between zero and T, hence is a sum of
four squares with roots in the available range from
zero to bM. This gives a zero in (3). Thus (3) selects
precisely witnesses of minimum T for each fixed
(a₁,…,a₉).

Every n∈W_e consequently occurs. Its octuple has only finitely
many possibilities, as do all minimizing witness tuples
for each octuple. Once these are fixed the N_j are bounded.
This proves finiteness of the fibers. To multiply their
sizes by L add a factor of length q, subject only to
invertibility of

    L²−H_q²,          (L+1)²−H_q².

These tests say q≤L by the two possible parities of the
weight progression. This proves the arithmetic assertion.
All constructions use a fixed number of variables. Even
the number of e-dependent tests can be held fixed if one
allows their degrees to grow, but here we need bounded
degree and allow repetitions of bounded-degree tests.

## 2. From invertibility to ordinary modules

Here are the details of the variant of the finite Lie
algebra construction used in the proof. A positive right
test on a module Y is

    Hom(K,Y[p])=0    for all p>0

in the bounded derived category, with K a bounded complex
of finite projectives. A positive left test replaces the
expression by Hom(Y,I[p]) for I bounded injective. Direct
sums combine finite lists of tests in each direction.

We obtain a **fixed** split directed algebra Γ over ℚ and
positive right and left tests on Γ-modules, depending on
the input, with these properties over every k as above.

* The indecomposables passing are a fixed subset of the
  projective disks and one W_l for each accepted label l.
* All these modules are mutually self-orthogonal.
* The number of simple types of Γ and the cochain intervals
  supporting the two tests are independent of e and L.

We describe the application of the two cited Lie algebra
notes, specifying where the number of factors, the ground
field and the polynomial tests enter.

### Lie algebra and field

Take g=sl₂ to the direct sum power given by the total
number of factors. In the rational basis h,e,f of each
factor use

    H=h,       C=h²+2h+4fe+1.

These have exactly the eigenvalues in §1 on Sym^{l−1}(k²).
The tensor products V_l of the indicated modules are a
complete list of absolutely simple g-modules, with all
finite-dimensional modules semisimple. For instance the
standard characteristic-zero classification and complete
reducibility over an algebraic closure give this also over
k by evaluation of the multiplicity spaces Hom_g(V_l,−),
which commute with extension of scalars. All V_l have
rational models.

In the [truncated cochain construction](../../self-orthogonal-pathologies/notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md),
use the free dg algebra D on degree-zero basis generators x_i
and degree-minus-one relation generators r_{ij}, with
d r_{ij}=[x_i,x_j]−x_{[i,j]}. Its one-form resolution computes
the truncated Chevalley–Eilenberg complex

    C⁰ → C¹ → C²

on Hom_k(U,V) for degree-zero modules. If b:C²→C³ is the
next Chevalley–Eilenberg differential, use the Jacobi cycles
s in degree −1 as in
[the trace diagrams](../../self-orthogonal-pathologies/notes/2026-12-04-172131-finite-tests-for-self-orthogonal-diagrams-of-two-semisimple-lie-algebras.md#the-trace-diagrams).
These are the cyclic sums of [x_i,r_{jk}]−r_{[i,j],k}.
Their differential is zero by Jacobi, and their derivative
on two-cochains is b.

To keep coefficients rational, declare the basis wedges
orthonormal in the cochain complexes over ℂ, and use on
each Sym^{l−1}(ℂ²) the metric induced by the tensor power
of the usual metric on ℂ². Then h*=h and e*=f, so the
adjoint of the commutator action on Hom_k(U,V) after passage
from the rational models to ℂ is the corresponding action
of that adjoint generator. Hence b* uses only rational
constants and these commutator actions. The dg map fixing
the x_i and taking r to r+b*s is defined over ℚ, interpreting
the entries of b* as those same formulas on the cycles.
Its cochain action minus the identity in degree two is
b*b. Whitehead's lemmas give H¹=0 and truncated H²=C²/ker b.
On this quotient b*b is invertible by positivity over ℂ.
All these assertions about ranks therefore hold over ℚ
and over k, first on each pair of rational simples and
then on arbitrary finite sums.

Use the triangular dg algebra with the two copies of D
and the crossing

    F = Cone(Θ → P₁⊕P₂)

of the cited trace diagrams. Here Θ is the bimodule dual
of the diagonal resolution, P₁ the diagonal resolution,
P₂ the graph resolution for the displayed dg map, and
the components have opposite vertex trace signs. The
calculation there now gives the same conclusions. Indeed
the trace pairing on multiplicity maps is nondegenerate
since each simple dimension is nonzero. Thus the possible
gluing classes in degree zero are just the diagonal pairs
(a,a) of g-maps. Requiring the first branch to give an
isomorphism selects precisely the graph objects Z(U)
with both ends U. The positive self-orthogonality calculation
for all ordered pairs of graph objects uses this trace
pairing, the H¹ vanishing and the invertibility on truncated
H² just verified. For simple U the endomorphisms induce
a common scalar on both ends with square-zero kernel,
so different simple types give distinct indecomposables.

### Bounded diagrams

In [the finite diagram algebra](../../self-orthogonal-pathologies/notes/2026-12-04-172131-finite-tests-for-self-orthogonal-diagrams-of-two-semisimple-lie-algebras.md#the-finite-diagram-algebra)
choose weights and a finite level interval long enough for
all words in all tests of §1. This is possible uniformly by
the degree bound. Use its ordinary directed diagram algebra
Γ of strict dg modules over this levelled dg algebra, on the
finite cochain interval with collar used there. Apply the
same positive tests:

1. inner support and no positive-degree source terms,
2. projectivity on forgetting the differential arrows,
3. cohomology concentrated in degree zero at every levelled
   vertex, with all anchors and the initial generator of the
   first crossing branch invertible on cohomology.

The cited classification by cancellation of contractible
disks and uniqueness of the minimal semi-free model gives
exactly a finite subset of projective disks and the minimal
models W_l of the levelled graphs Z(V_l). It applies here
because the graph and trace calculation above works for
our g. The projective-disk resolution identifies positive
Ext between the W_l with the positive derived Hom for
graphs. The same computation gives zero positive Ext from
W_l to a selected disk, since the disk is contractible
and W_l is graded projective. In the other direction use
ordinary disk projectivity.

For every required polynomial in §1 write the corresponding
element in the x_i, choosing any fixed word ordering for
the commuting operators. Homogenize the paths by anchor
transitions from an early to a common later level of the
source block. These are closed degree-zero path combinations.
The vertex complex K_v of projectives Γe_(v,h) in degree
−h represents the cochain fiber at v, as in test 3. The
closed paths give a map of such complexes in reverse, and
its cone C tests the desired quasi-isomorphism by

    Hom(C,Y[p])=0           for all integers p.

For p≥0 use the positive right test from C[1]. For p<0
use the positive left test to νC by Serre duality, where
ν sends the bounded projective complex C to the corresponding
bounded injective complex. These extra tests impose exactly
the invertibilities of §1 on W_l, and all pass on disks.
The cochain intervals for complexes and cones depend only
on Γ and the fixed diagram construction. All finite diagrams,
maps, projective or injective replacements and direct sums
are computable by rational linear algebra.



## 3. A prescribed self-orthogonal module in finite global dimension

We recall the part of the
[realization of derived tests](../../self-orthogonal-pathologies/notes/2026-12-04-172131-realizing-finite-derived-tests-on-ordinary-self-orthogonal-families.md)
preceding its loop constructions, omitting the extra
thickness vertex since we are in finite global dimension.
Starting with a directed algebra H and a positive right
test K, choose a fixed finite interval of m≥2 positions
containing zero and the cochain support of K. Write D
for the algebra of cochain diagrams of H-modules, with
consecutive differentials composing to zero. Enlarge K
by a contractible two-term projective summand if needed
so it is nonzero, using an interval containing both terms.
For the resulting D-module R_K and the zero-position stalk
Y₀ one has

    Ext_D^p(R_K,Y₀) = Hom(K,Y[p]),       p>0,
    Ext_D^p(Y₀,Y'₀) = Ext_H^p(Y,Y'),     p≥0.

These are the finite-interval projective disk and stalk
computations of that realization.

Adjoin one source with radical R_K to D, with simple S.
Its positive right perpendicular consists of copies of S
and coinduced X with Ext_D^{>0}(R_K,X)=0. Indeed a module
with old part X has a structure map from the source
space to Hom_D(R_K,X), which must be surjective by the
Ext¹ test. A section splits off copies of S. The higher
tests give the stated Ext condition, so derived coinduction
is ordinary and preserves Homs and positive Ext between
these modules. In the extended algebra let R₀ be the sum
of old indecomposable D-projectives away from position
zero, still projective.

Apply the [two endpoint guards for a complete perpendicular](../../self-orthogonal-pathologies/notes/2026-12-04-141436-finite-maximal-oversized-self-orthogonal-modules.md#two-endpoint-guards-for-a-complete-perpendicular)
to R₀. This adds three vertices and two mutually compatible
exceptionals. For clarity, its first step adjoins a source
with radical R₀³. For old part X and this source space V
it uses three maps

    α,β,γ : V → Hom(R₀,X).

The two further one-point operations there impose surjectivity
of (α,β) and injectivity of γ on the remaining indecomposable
modules compatible with the two exceptionals. This forces
V=Hom(R₀,X)=0. The other positive Ext conditions on R₀
are automatic by projectivity. The construction preserves
Homs and all Ext on the lifts of this complete perpendicular.
In particular X now has underlying D-diagram supported at
zero. Include the lift of S as a third exceptional. The
resulting three compatible exceptionals all restrict to
zero on H. For the two outer ones this follows from their
being the simple at an added sink and the lift of a simple
at an added source. For S it follows from restriction of
the three-vertex lift to the old vertices.

Consequently the indecomposables compatible with these
three in both directions are precisely the three themselves
and the lifts of the modules Y passing the test K. Between
these latter the Homs and all Ext are preserved, and the
lifts restrict along the corner H to the original Y.
The simple count is mn(H)+4. Directedness is preserved
by the cochain diagrams and by one-point extensions and
coextensions. Connectedness holds even if H is disconnected:
the source on R₀³ connects every component of D, the source
on R_K was joined to D, and both further operations use
nonzero modules as in the cited construction.

Apply this to the positive right tests on Γ. Write H'
for the resulting algebra and f for its corner idempotent
with fH'f=Γ. Transport the positive left test I to

    Hom_Γ(fH',I)

on H'. This is a bounded injective complex on exactly the
same cochain interval, by the adjunction to exact restriction.
It tests a module through its restriction to Γ. In particular
all three previous exceptionals pass. Apply the dual of
the preceding construction on H' to this test, lifting
the three previous exceptionals along with all the passing
modules. We obtain a directed algebra A_e and six mutually
compatible exceptionals. Its simple count n is fixed:
for interval lengths m₁,m₂ it equals

    n = m₂(m₁ n(Γ)+4)+4.

In particular global dimension is uniformly bounded, for
instance by n−1 by directedness. The modules compatible
with all six are, on indecomposables, precisely these six
and the lifts of the selected disks and W_l of §2. This
uses both preservation and reflection of the old positive
Ext on the lifts. All these types together are self-orthogonal.

Let G_e be the sum of the six and all the selected disk
lifts. Their number g is fixed and g≤6+n(Γ)<n. They
are effectively known: the filtered list of disks is fixed
and can also be computed by applying the fixed tests to
the finitely many possible disks. The integer n above
can be computed before fixing L in §1 since neither the
degree bounds nor the interval lengths depend on L.
Take L=n+1. Let k_e count the accepted labels, allowing
the value ∞. Then

    k_e=0  ⇔  W_e=∅,         k_e<∞  ⇔  W_e finite,

and each positive k_e exceeds n. The full set of g+k_e
types just described is the unique maximal self-orthogonal
family containing G_e. This proves the directed-algebra
assertions.

## 4. Removing the prescribed module

We use the [oriented one-vertex construction](../../self-orthogonal-pathologies/notes/2026-12-04-171807-an-exact-finite-self-orthogonal-maximum-with-arbitrary-excess.md#the-tester)
twice. Recall its exact family statement. For C with

    Dᵇ(mod C) = thick(C⊕D_k C)

and a C-module R, attach a vertex s with diagonal k and
off-diagonal modules D_k C and D_k(D_k C⊕R), zero pairings,
and a square-zero loop killed by the radical on either
side. Here D_k is vector-space duality. The result has
infinite global dimension, satisfies the same thickness
property, and each self-orthogonal family is one of:

* a subset of the injectives,
* a subset of the new projective P_s together with lifts
  j_!N_i of a self-orthogonal C-family satisfying
  Ext_C^{>0}(N_i,R)=0.

Conversely the full second family is always self-orthogonal
under the stated condition. Homs and all Ext are preserved
between the lifts. The key restriction in this result is
simultaneous for the whole family. If a positive term of
any minimal projective resolution uses s then its next
syzygy has the simple at s as summand, forcing all positive
injective terms of all members to avoid s. Otherwise all
positive projective terms avoid s. The cited computation
identifies these two cases.

Apply this construction first to C=A_e, R=G_e. Thickness
holds by finite global dimension. Apply its dual to the
result with R'=j_!G_e, obtaining B_e. This second operation
requires Ext^{>0}(R',−)=0 in its lifting branch, with one
new injective freely added. On first-stage lifts this is
exactly the remaining Ext^{>0}(G_e,−)=0 by full faithfulness.
Thus this branch permits, besides its new injective, at
most the first n+1 injectives or the first new projective
and the g+k_e lifted types of §3. All the latter together
pass, including the first projective since it is compatible
with j_!G_e. The exceptional branch of the second operation
has only projectives. Consequently

    n(B_e)=n+2,          so(B_e)=max(n+2, g+k_e+2).

The lower bounds follow from the projectives and from the
displayed compatible family, using arbitrary finite subfamilies
when k_e is infinite. Furthermore the argument applied to
singletons shows that **every** indecomposable self-orthogonal
module comes from the g+k_e list up to the specified finite
collection of alternatives. Hence all three finiteness
statements follow. The construction remains connected,
split basic and computable over ℚ with the stated behavior
after scalar extension. Every B_e has infinite global
dimension from the last loop.

For the nonexistence of an upper bound, given a program j
produce an index e which enumerates precisely 0,…,t−1 if j
halts in t≥1 steps on empty input, and enumerates nothing
otherwise. For this input so(B_e) is always finite and is
at least t in the halting case. A computable upper bound
from the presentation size would decide halting by bounded
simulation. The same argument gives no computable upper
bound for the finite maximal enlargement sizes in §3.
The complexity statements on the families follow from
the standard completeness of the nonemptiness and finiteness
index sets for computably enumerable sets.
