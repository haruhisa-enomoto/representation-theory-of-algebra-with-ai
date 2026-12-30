# Prescribing the last nonzero self-extension

Date: 2026-12-24T17:07:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For a finite-dimensional algebra A over a field use finite
left modules. Set

    c(A)=min {n≥0 : ∃M with pd M>n and Extⁱ(M,M⊕A)=0 for i>n},

using ∞ for the empty minimum. The projective dimension
in the test is necessarily infinite by minimality of
finite resolutions. Thus c=0 means failure of ordinary
Auslander–Reiten and c<∞ failure of generalized
Auslander–Reiten. Over a symmetric algebra one just
tests the positive self-extensions of nonprojectives.

Here we construct examples with any specified c≥2 and
then one family with many possible different values.
The lower bound concerns **every** module. The fixed
value example is elementary given [selection](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md).
The version with many values uses the fact that a cycle
gives a clock in a projective resolution. All cited
construction results have status proved/agent.

## 1. Why the extreme cohomology groups suffice

Use selection with just isomorphism tests on finite
projectives and vanishing at specified vertices. Write
𝒟 for the subcategory of the bounded derived category
of the input C cut out by these tests on cohomology.
On its modules write U∼V when Extⁱ_C(U,V)=0 for i≫0.
We use the following situation.

* If X in 𝒟 has eventually vanishing self-maps, then
  U∼V for all ordered pairs of its nonzero cohomologies.
* For all such pairs the **last** nonzero Extⁱ_C(U,V)
  occurs in the same degree m≥2, which can depend on X.

Take l,u the lowest and highest cohomology degrees of
a nonzero such X, and w=u−l. Then

    Hom(X,X[w+m]) ≃ Ext^m_C(H^l X,H^u X) ≠ 0,                          (1)
    Hom(X,X[j]) = 0                                     (j>w+m).

Indeed truncate source and target to those two ends.
All other pairs of cohomologies including their shifts
have zero maps in degrees ≥w+m. This passes to iterated
extensions and gives (1) by the two truncation triangles.

In the ordinary output B, take a putative witness at n.
The module Y=Ωⁿ M has zero positive regular Ext and
is nonprojective. For j>n one has

    Extʲ(Y,Y) ≃ Ext^{j+n}(M,Y) ≃ Extʲ(M,M).

In the second isomorphism the successive regular Ext
terms have degrees at least j. By selection, Y up to
projectives corresponds to some nonzero X in 𝒟 with
the same positive self-maps. Thus n≥w+m. Conversely
any surviving U with last positive self-extension m
gives a witness at m by inflation. Its entire derived
regular dual vanishes, so its projective dimension
is infinite.

In the symmetric output R every nonprojective with
eventually vanishing self-extensions has stable
data (X,ξ), X nonzero in 𝒟. Here ξ is a functional
on Hom(X,X[−2]). By [the map sequence](../../representation-at-infinity/notes/2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0)
self-maps in degree j agree with those of X whenever
j>w, since the terms dual to maps in degrees −j−1
and −j−2 vanish. Thus the same last degree w+m
is forced, and inflation of U again gives a witness
at m. These arguments exclude all shorter cutoffs,
including n=0,1.

## 2. Just one cycle

For any m≥2 take the oriented cycle of length m on
0,…,m−1 and kill all paths of length two except

    m−1 → 0 → 1.

Keep only vertex 0 in the selection. Let T_i be the
simple at i and P_i its projective, in the convention
that paths starting at i span P_i. For 0≤i<m−1 the
radical of P_i is T_{i+1}. The radical of P_{m−1}
is P₀. This gives a resolution of T₀ whose projectives
in order are

    P₀, P₁, …, P_{m−1}, P₀.

In particular its only positive self-extension is k
in degree m. The surviving modules are sums of T₀.
Section 1 applies, giving connected ordinary and
symmetric algebras with c exactly m over every field.
In the symmetric case a **simple** realizes the bound
and all eventually self-orthogonal nonprojectives
have last nonzero self-extension m plus the cohomology
width of their stable data. The ordinary algebra is
CM-free on both sides, as in [the construction with m=2](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs).
The integral version of selection makes the two tables
uniform over ℤ.

## 3. One family and many different cutoffs

Take a fixed tuple t of parameters. For each index i use
a finite list of polynomial equations in t and a tuple x,
and an enumerable list of polynomial nonvanishings in t
and two tuples x,y, as in [the test on pairs of points](2026-12-24-163558-one-finite-presentation-for-point-and-conjugate-pair-conditions-of-unbounded-arity.md#1-the-input-and-output).
Use integer coefficients, uniformly computable equations
and tuple lengths and uniformly enumerable nonvanishings.
Attach a computable integer m_i≥2 to each index.

Say i qualifies at t in a field L if there is a solution
x in an algebraic closure of L such that the nonvanishings
hold for **every ordered pair** of its L-conjugates,
including repetitions. We construct two finite free
algebras over ℤ[t], one symmetric with unimodular pairing.
Both have connected fibres and

    c(A_t)=min {m_i : i qualifies at t in L}                             (2)

for every field L and every t in L. The ordinary one is
CM-free on both sides. Both multiplication tables can
be taken affine linear in t.

We use the [four-cycle construction](2026-12-24-163558-one-finite-presentation-for-point-and-conjugate-pair-conditions-of-unbounded-arity.md#2-four-cycles-of-the-same-size).
The underlying finite presentation includes four copies
of a cycle with the same length N. One size N_i is used
per index, strictly increasing and now chosen **larger
than m_i**. Use the single-size tests there. Thus in a
finite family of nonzero modules U_j passing every pair
test against each other, all have one common size N_i.
Indeed for each N the test on maps φ:U→V

    φ ↦ φ − (r−r_N) φ r_N

is singular whenever U has size N present and V has any
other size present. Here r denotes the simultaneous root
and r_N its first-return test at length N. On this common
size the printed tests force precisely the prescribed
equations and nonvanishings, with existence equivalent
to qualification as in that proof.

Add one more array Z of commuting idempotent entries.
At every assigned size use the same compressed entry
tests to prescribe it to be one exactly when

    the index in the first cycle is m_i−2,

and zero on the other positions, independently of the
remaining indices. To prescribe zero require the complement
to be invertible. As with the instruction arrays these
tests fix the **entire** entries even on nonsemisimple
multiplicity spaces. They permit all witnesses of the
original point condition.

## 4. A single exceptional differential

Use the algebra C of [the high extension test](2026-12-24-163338-testing-two-representations-against-each-other-by-all-high-extensions.md#3-a-middle-algebra-and-two-exact-functors).
Recall the main features of the construction. There are
three consecutive diagonal blocks D,H,D, with D of global
dimension at most two. The two successive arrows are
bimodules P,Q, projective on the D sides, with zero
composite. A direct regular arrow connects the two copies
of D. Selection forces a module T(U) with the diagram
jU at both ends, zero in the middle, and direct arrow
the identity. Here j uses two successive sets of arrows
to express the equations of the presentation. In H the
syzygies starting at P⊗_D jU run a polynomial substitution.
For another such module T(V) the cochains computing

    RHom_H(P⊗_D jU, Hom_D(Q,jV))                                       (3)

split into a free term in degree zero and independent
two-term blocks at degrees n−1,n for n≥1. After removing
contractible disks each block has differential given
by the current matrix test on a row of linear maps U→V.
Each prescribed test is repeated arbitrarily late.

Modify the output at every step n≥1 by precomposing
all input maps of the test with

    I − W^{−n} Z ((1−e)W)^n e                                          (4)

acting on U. Here W,e are the advance and the root
projection in the first cycle, with identity on all
other factors. This is an allowed polynomial substitution.
Keep W⁻¹,(1−e)W,e,Z in registers, and the two powers
in further registers starting at identity, advancing
both at every step. The fixed polynomial giving the
new output can use their updated values by substitution.
If a starting register is needed for a product of letters,
include that product as another letter with its equation.
Apply (4) on all the repeated and padding blocks as well.
In the notation of formula (4) of the high extension test
this just multiplies the matrices Z_i(U) on the left by
a block diagonal matrix of (4). All changes take place
in the output registers. There is no need to spend time
computing the number m_i.

On **any** finite module of the presentation the second
term in (4) vanishes for n sufficiently large, since
((1−e)W)^n e is zero after the first return on every
size present. Thus the test for eventual vanishing for
any pair is unchanged. On a passing family of §3, for
n>0 the second term is zero except when n=m_i−2>0,
where it is e. At that step (4) is singular. For every
nonzero V precomposition on the space of linear maps
is then singular as well, so the square block has
nonzero cokernel. Every other block is invertible.
Consequently for each ordered pair in the family (3)
has last nonzero cohomology **exactly in degree m_i−2**.
For m_i=2 we used the unpaired term at zero. Explicitly,
in the notation there the degree zero term induced from
vertex 1 on M₀^a gives Hom_D(Q₁⊗ₖ M₀^a,jV) with
Q₁=(D e₁)^a and M₀ a positive number of copies of U.
It is nonzero and no differential meets it.

For clarity, two shifts carry this last degree to the
desired degree in C, including when it is two. There is
a splitting in each degree

    RHom_C(T(U),T(V)) ≃ RHom_D(jU,jV) ⊕ (3)[−2].

Indeed [the induction triangles](2026-12-24-163338-testing-two-representations-against-each-other-by-all-high-extensions.md#4-putting-the-two-inputs-in-one-module)
give (3)[−2] for maps from the first block extended by
zero to T(V). Maps from the last block extended by
zero to T(V) give the D term. In the triangle for T(U)
the restriction to that last block is split onto the
D term, since the exact functor taking a D-module to
the two equal ends with identity arrow gives a section
on derived maps. This proves the splitting. The first
term contributes nothing above two.

The same argument as in that construction for arbitrary
complexes still proves the first hypothesis of §1.
In fact maps in high degrees only see (3), and both
of its inputs factor through the hereditary category
of the first set of arrows of D. The new registers
still use only this first step. Thus the two inputs
there split into their shifted cohomologies, preventing
cancellation of failed tests in high degrees. We have
proved both hypotheses of §1 with common m=m_i. Every
qualifying index supplies the required U over L by
restriction from the finite field of definition of its
point as in the four-cycle proof. This proves (2) on
field fibres.

## 5. Freeness and parameter dependence

Here are the details allowing **one table** over ℤ[t].
Represent the parameters in the finite presentation
by letters τ_j with equations τ_j=t_j·1. All other
relations, instruction polynomials, initial registers
and tests can then use integer coefficients and the
letters. Reduce the finite presentation to degree two
with auxiliary letters as usual. In D pad by the two
links. Include the commutations with the links. For
each resulting relation R from first to last vertex add
a private middle vertex with one path p_R through it,
replacing the relation by

    R + p_R = 0.

Require all the private vertices zero under selection.
The equations in the selected diagrams are the old
ones. Before selection, the table of D is free on the
vertices, arrows and length-two paths other than those
private paths. Multiplication uses the relation once
for the corresponding pair of arrows, so is affine
linear. Global dimension at most two is unchanged on
fibres, and the functors from the first set of arrows
ignore the private vertices. In particular we allow
parameter specializations at which the original
relations become dependent.

The two bimodules P,Q have bases in sums of projectives
D e or e D from that path basis. The middle algebra
uses constant integer coefficients by the [integral
substitution and tape](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md#4-one-tape-over-ℤ).
Its actions on P,Q use sums of identities and single
multiplications by first-step arrows, so all tables
for C are affine linear. The direct regular arrow is
another copy of D. Its identity tests use only the
vertex elements there. C has split vertex quotient
and a nilpotent arrow ideal, uniformly in the base.

Apply the [integral selection construction](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md#5-the-tests-in-both-constructions).
In this application the variable C has its constant
vertex modules as generating lattice on all fibres.
All projectives used have the displayed free bases,
and the finitely many selection maps are zero tests
on vertices, link maps and individual direct arrows.
The actions on the right projectives and the matrices
of these maps each use multiplication in C only once.
The fixed isolated algebra and tape can be chosen
independently of t, using the constant rank of C.
The regular dual, triangular table and trivial extension
use only the same entries or their transposes. The
extra loops in the symmetric case use a constant
socle functional, and the resulting trace pairing
is unimodular. This verifies freeness and the asserted
affine dependence, completing the proof.
