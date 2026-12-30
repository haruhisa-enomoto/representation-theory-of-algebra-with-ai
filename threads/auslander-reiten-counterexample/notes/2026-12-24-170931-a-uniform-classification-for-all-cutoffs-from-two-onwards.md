# A uniform classification for all cutoffs from two onwards

Date: 2026-12-24T17:09:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite tuple of parameters t. For **each** field L
and tuple a in L use the convention of [the last
extension theorem](2026-12-24-170729-prescribing-the-last-nonzero-self-extension.md) for c(A_a). Thus
the test at n fails if c≤n. For example, c≤2 means
that a module of infinite projective dimension has
self- and regular Ext vanishing in every degree above
two. We ask for the answers to all tests at n≥2, or
equivalently for the function

    (L,a) ↦ max(2,c(A_a)),

keeping ∞ unchanged. We can match all the answers
**simultaneously**, even the sizes of the cutoffs
when they are larger than two.

## 1. The classification

Take the following field data, using finite arithmetic
descriptions as detailed below.

* A Σ⁰₂ list of triples (E,b,m), with E finitely generated
  over its prime field, b a tuple in E of the length of t
  and m an integer ≥2. A Σ⁰₂ list means the predicate
  on codes has the form ∃u ∀v D(code,u,v) with D computable.
* Put F=prime(b) inside E and d=trdeg_F E. At (L,a)
  require first that b↦a induces an isomorphism
  F≃prime(a), respecting the prime fields. Use this
  identification throughout. A triple qualifies by
  the following rule, with l=trdeg_F L.

| Condition | Requirement |
| --- | --- |
| l<d | Never qualifies |
| l=d | E embeds over F into the purely inseparable closure of L |
| l>d | The separable algebraic part of E over F embeds over F into L |

In characteristic zero use L itself in the middle line.
Take the minimum of m over all qualifying triples,
with ∞ for an empty minimum.

**Theorem.** The following four classes of functions on
all (L,a) coincide.

1. The minima just described.
2. The functions max(2,c(A_a)) for finite free algebras
   A over ℤ[t].
3. The functions c(B_a) for finite free algebras B over
   ℤ[t] with affine linear tables, connected CM-free
   fibres on both sides and c≥2 everywhere.
4. The functions c(R_a) for finite free symmetric algebras
   R over ℤ[t] with unimodular trace, affine linear
   tables, connected fibres and c≥2 everywhere.

We may additionally require in 3 that there are no
nonprojectives with zero positive regular Ext on the
right in any fibre. Thus even without any extension
of the parameter space a general family has a symmetric
replacement for these tests. The replacement satisfies
ordinary Auslander–Reiten and the test at one everywhere.
The distinction at zero between ordinary and symmetric
families in [the closed locus theorem](2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md)
therefore does not persist for the tests at n≥2.

## 2. Necessity of the field rule

An arithmetic description of E consists of the
characteristic, a number of independent variables over
the prime field, and the multiplication and identity
table in a finite basis over this rational function
field. Include the expressions for b in this basis.
Every required field has such a presentation. Arithmetic
uses only rational functions over the prime field.
Check the identities of commutative associative unital
algebras in finite positive dimension. That there are
no zero divisors can be tested by universal quantification
over pairs of coded vectors. This suffices for the field
test. It is harmless to admit multiple presentations.

Given A, select a code precisely when

    c(A_b over E) ≤ m.

This is Σ⁰₂ including the field test. Guess finite action
matrices and check by linear equations that the m-th
syzygy is not projective. Check the two Ext vanishings
in every degree above m. Use a finite part of the free
resolution for each finite test and linear section
equations for projectivity. Arithmetic trying to invert
a nonunit can reject, since the separate universal
condition already excludes nonfields. An earlier
witness also passes at m since its pd is infinite.

Every witness at (L,a) with the required vanishings
above m descends together with all its entries to
such an E inside L containing a. Vanishing and
nonprojectivity at the m-th step descend by faithful
extension. Conversely the [field rule with one extra
parameter](2026-12-24-163954-one-extra-transcendental-parameter-removes-the-dependence-on-the-variety.md#1-the-rule)
identifies qualification with the existence of an
embedding ι:E→Ω into an algebraic closure of L taking
b to a and satisfying

    ker(σι · τι : E⊗_F E → Ω) ⊆ ker(E⊗_F E → E)                        (1)

for all automorphisms σ,τ of Ω over L. The two maps
multiply the images and multiply in E respectively.
Apply [restriction with all mixed Ext groups](2026-12-24-163738-the-extension-fields-giving-failure-of-generalized-auslander-reiten.md#3-from-any-given-algebra-to-these-field-conditions)
over F to A_b. That proof preserves the given cutoff m:
the minors witness vanishing in each degree above m
on every ordered pair of conjugates, which passes to
their filtered extensions. Restriction preserves infinite
pd here, including in the inseparable case by the
two-extension there. The table A_b agrees with A_a
after the identification. This proves 2 implies 1.

## 3. One table for all the triples

Apply [the construction with a marked step](2026-12-24-170729-prescribing-the-last-nonzero-self-extension.md#3-one-family-and-many-different-cutoffs).
Use one index per syntactically valid code together with
a proposed u. A detected failure of D prints the impossible
test 0≠0 at that index. Include the universal field test.
Malformed entries can instead be given an impossible
equation. Use m from the code as the cutoff label.

For the finite system at an index take variables x for
the independent variables and the images of the basis
elements of E. Require its multiplication and identity
table and b(x)=t, clearing denominators. In characteristic
p include p·1=0 among the equations. In characteristic
zero print nonvanishing of every positive integer.
Thus residues of integer coefficients are interpreted
correctly and the characteristic is fixed.

For every polynomial h in two tuples of the length of x
with integer coefficients evaluate it in the table of E
on the diagonal. Print h(x,y)≠0 whenever this value
is nonzero. These tests include nonvanishing of every
polynomial in the independent variables nonzero over
the prime field. Thus at any qualifying index the
denominators can be restored, and the equations give
exactly a unital field homomorphism E→Ω with b↦a.
The tests on its conjugates give precisely (1).
Indeed every element of E⊗_F E can be written as
a polynomial expression in the two tuples with
denominators nonzero in the separate factors. One can
move coefficients in F to the first factor and clear
all denominators, including integers in characteristic
zero. All conjugates agree on the identified F.

Consequently the minimum in (2) of that construction
gives exactly the prescribed function. This proves 1
implies 3 and 4, with the additional right-hand condition
by selection. The remaining implications are immediate.

## 4. Consequences

For **every** fixed n≥2 the possible loci of failure
at n are exactly those of failure at an unspecified
finite cutoff. Indeed discard all triples with m>n
for the fixed test, or keep all for the unrestricted
one, then relabel the retained triples with 2. In
particular one can prescribe all closed sets in affine
space even for a symmetric table, just by finite
polynomial equations and no pair inequalities in the
construction.

The statement about replacing a given table also
applies over any commutative base by using its finitely
many identity and multiplication constants as the
parameters for a free table. In §2 check the algebra
axioms at b as part of the selection and discard all
nonalgebra tuples. The resulting table pulls back to
the original base and matches every field-valued
fibre. Local freeness of a family over a scheme
without a global choice of basis is not being assumed
to give a global table.

There is no bound for finite values of c in terms
of the dimension of a symmetric algebra, even over
a fixed algebraically closed field of characteristic
zero. Use one t and the labels m≥2 with equation
t=m and nothing else. At every such integer the value
is exactly m, at other points it is infinite. This
is a single affine line of fixed rank with ordinary
Auslander–Reiten holding on the entire line. The same
example works with the ordinary CM-free tables.

Even **one fixed symmetric algebra over 𝔽₂** can have
unbounded finite c as the field varies through finite
extensions. With no parameters use the fields of degrees
q prime over 𝔽₂ and assign m=q. At degree n>1 the
answer is the least prime divisor of n, by the finite
field embedding rule. At degree one it is ∞. One can
replace the prescribed value at each prime degree q by
any integer f(q)≥2 with Σ⁰₂ graph, as all these fields
are incomparable. In particular take two plus the maximum
running time of a halting empty-input program of index
≤q, including zero as an option. The graph is Σ⁰₂
by certifying a maximum and excluding later halts.
Alternatively use the maximum output of programs of
index ≤q **on input q**, again adding two. This latter
choice eventually exceeds every total computable
function of q immediately by including its program.

A fixed symmetric algebra over ℚ has the same freedom
on the individual extensions ℚ(2^{1/q}) of prime degrees q.
Indeed their degrees are q by the Eisenstein criterion,
so no two of the distinct fields can embed in each
other. All these prescriptions keep c≥2 over every
extension field.
