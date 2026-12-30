# Which resolution phenomena already occur on two simple modules?

Date: 2026-12-24T12:55:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give consequences of [control of all resolutions](2026-12-24-125313-all-finite-projective-dimensions-controlled-on-two-simple-modules.md)
and the [one-step construction](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md). In the results
below either of the following two size conditions can be imposed,
over **any** given field.

* Two simples and radical eighth power zero.
* Three simples and radical fifth power zero.

In both cases the algebras are connected split basic with right
little and big finitistic dimensions zero and Δ=0. There is no
claim here of achieving two simples and the minimum Loewy length
simultaneously.

## 1. A retraction that detects vanishing

Let T be a tensor operation and allow admissibility tests as in the
control theorem. Let P act by T on the closed cone of multiples
of matrix ranks of finite terminating admissible representations.
Let S act by minimal syzygy on the closed finite-pd cone of outgoing
Hom profiles of the different-action algebra. There are continuous
positive linear maps H to the latter cone and D back with

    S H=H P,                  D S=P D,                D H=P²⁰.

On two-sided orbits D, after shifting by −20, is a retraction of H.
It sends **only** the zero orbit to zero and reflects eventual
vanishing and exponential bounds backwards. Thus O,E,Eₑ in the
[eight tests](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
are exactly the same on the two cones. Furthermore C and Cₑ are
the corresponding assertions on actual finite representations,
by the control theorem.

Indeed take H(r_V)=d_{X(V)} from (2) of the construction. This
extends continuously because M(V) has polynomial matrices and
X is its fourth minimal syzygy. Use V₁₆ of the control theorem
for D. That result proves continuity of all its rank entries
and the equalities by dimension shifting and the displayed
minimal resolution. All the identities first hold on actual
modules and then on limits. On any two-sided orbit h_t,
writing mass as |−|, the estimates there give for fixed K

    |D h_t| ≤ K |h_t|,                 |h_t| ≤ K ∑_{i=0}³ |D h_{t−16−i}|.

For the second inequality apply the control from the module
at time t−n for n≥20 and shift its V_{n−i} to V₁₆. This proves
all detection assertions. Equivalently, to give one inverse
on the orbit space of P, compose H coordinatewise with the
shift by −20 on that space and use D coordinatewise.

The construction with the [dyadic section](2026-12-24-115023-exact-deletion-becomes-the-dyadic-adding-machine-on-rank-limits.md)
now gives assertion 1 of the [transfer theorem](2026-12-24-115155-the-dynamics-of-an-exact-tensor-operation-inside-syzygy-on-finite-pd-limits.md)
with either size condition. Indeed apply the above maps to
deletion times the given tensor operation over the tensor
product with the cycle algebra. All finite inputs terminate.
On the section with Haar-distributed cycle lengths,
restriction to the coefficient algebra after D H gives
exactly the twentieth iterate on the coefficient rank cone.
This gives the test back and the orbit embedding. For an
automorphism the bounded-orbit retraction there uses only
the same section and the fact that any bounded orbit for
this product has no mass at isolated lengths. Retraction
for the terminating input cone was just proved directly.

In particular the entire [one-sequence theorem](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md)
holds with both size conditions. In §3 there take X directly
for the module operation H. In §4 keep the same inputs V_j
with F V_{j+1}=V_j where F combines deletion and the action
on the coefficients. Take M_j=X(V_{j+1}). Their sizes are
comparable to |V_j| with the two given bounds, and (1) of
the construction gives pd M_j=j. The desired compact image
still occurs in the cluster set, by continuity, positivity
of the mass on the image and the test back. The left radius
is one by (1) of the control theorem because deletion on
arbitrarily long cycles has supremal size ratio one and the
coefficient action preserves size.

## 2. Realization of the eight tests

One can combine finitely many instances, with **either type
of action chosen separately on each**, in the same number of
vertices. Use the product of the input algebras after doubling
the factors needing two different actions. Use the indicated
pair on each factor and take their product. The underlying
right modules of the two operations agree. Matrix tests on
a factor use identities elsewhere. All estimates in the
control proof apply one coordinate at a time. In particular
the space of the recovered representation Z_n splits by the
central idempotents, as does (5) with extensions taken on each
factor. Every coordinate of Z_n terminates in the high range,
by exactness and the respective recurrences. Conversely an
inflated input on a single factor has just its own minimal
resolution columns.

Here the eight truth sets combine by union. For the two
finitistic dimensions the uniform cutoffs give this at once.
For O,E,Eₑ, read each coordinate by the continuous tests
there, applying them at time t−n in degree n sufficiently
large. The mass bounds give a nonzero coordinate for a
nonzero orbit, and preserve a zero tail and any exponential
bound backwards. A different-action coordinate gives precisely
an input orbit as in §1. On an identical-action coordinate
the [moment argument](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md) gives a nonzero measure
only for positive radius, and never for a zero tail. This
uses only its nonnegative recurrence and size bounds, so it
also works when the other coordinates are present. Positive
radius is equivalent to O with an exponential bound backwards
as in the eight-test theorem. For C,Cₑ a sequence of actual
predecessors gives a zero tail on profiles, so the same
argument excludes all identical-action coordinates. On the
remaining coordinates the proof with V₁₆ applies. For the
reverse implications a single factor suffices. Use the map
H or actual X for different actions, and the lower radius
bound from inflation and the positive eigenprofile theorem
for identical actions. The empty truth set uses T=0.

Thus use the input table in [§3 of the eight-test proof](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md#3-all-assignments),
with the [arbitrary-field inputs](2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md)
and [growing orders](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md).
For clarity the moving intervals give O already on the
input cone by centering the representations themselves.
Normalize by their size at the center. At each fixed offset
the size ratios are bounded above and below, so compactness
gives a nonzero orbit. The inequality (4) of §5 of that
argument excludes a zero tail on this cone by applying it
at an arbitrarily early time, just as there. For the
multiplicity p>1 rows replace T by p copies of T, obtaining
numerical predecessors by weighting by p^{−j} at distance j.
Divisibility excludes actual predecessors, by the control
theorem. All eight rows and hence all consistent assignments
are realized.

The [undecidable pairs](2026-12-24-051406-each-of-eight-resolution-tests-is-undecidable-with-the-others-fixed.md)
therefore work with both size conditions. Place the varying
matrix on the input with the auxiliary coefficients there.
The matrix test in §2 of the control theorem imposes the
same constraint. The number of simples and cutoff are
independent of its size. This preserves in particular the
uniform bound on a finite value, and the obstruction to a
computable bound on module sizes at one fixed degree.

## 3. Arbitrary laws and decision complexity

In the [list construction over any field](2026-12-24-052803-growth-laws-radii-and-decision-problems-over-every-field.md#3-size-and-termination-on-finite-modules)
keep the presentation, the test choosing the index and the
tensor operation in §§1–3. With the notation there the new
estimates are

    (1−1/L) w_j ≤ c_j ≤ w_j,
    c_j p^j ≤ K b_j,                b_{j+20} ≤ K c_j p^j

with different actions and multiplicity p. Thus in the
[encoding of growth laws](2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md#1-encoding-a-submultiplicative-sequence)
we can choose a=1. For a uniformly lower semicomputable
finite nonnegative submultiplicative sequence u with u₀=1
take an integer K₀≥max(1,u₁), p=L K₀ and v_j=u_j/K₀^j.
The finite interval prescription (2) in that encoding gives

    v_j/2 ≤ L^j w_j ≤ 2v_j.

Consequently b_{j+20}≤C u_j and u_j≤C b_j. In particular
the shift 20 can be fixed for all these inputs. The same
choice allows the [arbitrarily large minimum sizes](2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md#3-arbitrarily-slow-discovery-in-finite-dimensions)
at every sufficiently high exact pd. Taking roots or using
the lists of the radius proof gives all the [finite-pd
radii](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md).

The [decision complexity reductions](2026-12-24-052217-exact-decision-complexity-of-the-little-dimension-and-positive-radius.md)
use instead identical actions with the prime-field lists
of §5 of the arbitrary-field argument. The relation
r_f²=(1+r_f)ρ still gives exactly the same positivity
test. All finite lengths give finite little dimension
with at most twice the last index plus 20, and every
length realized gives a lower bound by inflation. Use
the fixed factor with only big dimension infinite as
in §2. This preserves both lower bounds in the arithmetic
hierarchy with their additional conditions. The previous
upper bounds are independent of the number of simples.
The nonexistence of a computable bound on finite values
uses the same lists.

In characteristic zero the assertions about fixed polynomial
tables still hold. Use the [one-parameter construction](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md#5-one-fixed-dimension-and-polynomial-entries)
over ℚ(t), keeping certificates for the following finite data.
The presentation, underlying projective summand, actions,
chosen basis of the equations and linear combinations both
ways, path-space bases and maps of the three-term complexes
use only finitely many identities. Retain polynomial ideal
expressions for the identities over the presented algebra
including each entry of the zero product in the linearization.
Retain the linear equations in its word calculation as well.
Outside the zeros of finitely many denominators all still
hold and the bases remain bases. The proofs thus work for
every specialized representation. As there scale the radical
basis uniformly to make the structure constants integer
polynomials. This changes neither the bounds nor the answer
off the additional finite exceptional set. With a fixed
upper bound on u₁ the multiplicity is fixed, so the size
constants can be taken uniform too. These arguments use
the existing arithmetic and group inputs at their recorded
evidence levels.
