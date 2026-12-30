# Every finite projective tensor operation and its terminating resolutions

Date: 2026-12-24T08:25:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a field k and a finitely presented unital k-algebra B. Let
T be tensor on left B-modules by a B-bimodule finitely generated
projective on the right, with matching k-actions. A finite list
of square matrix invertibility tests on modules may be imposed,
provided T preserves admissibility. Taking no tests includes all
modules. Call V terminating if T^j V=0 for some j.

**Theorem.** For each integer d≥3 there are two constructions
of split basic finite-dimensional algebras with radical fourth
power zero and 7(d+3)+1 simples, in particular **43** for d=3.
In both, the left little and big finitistic dimensions are
infinite precisely for unbounded termination lengths among
terminating admissible finite and arbitrary B-modules respectively.

Use |−| for k-dimension and set

    c_j=sup |T^j V|/|V|,               ρ=lim_j c_j^{1/j},

over nonzero terminating admissible finite modules, with empty
supremum zero. These are finite numbers and c is submultiplicative.
Let b_n be the corresponding supremum for Ωⁿ on nonzero finite
left modules of finite projective dimension and put r_f=lim b_n^{1/n}.

* With identical actions the [moment measure](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md)
  exists with all its properties and r_f^{d+1}=ρ(1+r_f).
* With different actions one has r_f^d=ρ. For some h,C>0 and
  every j, respectively all sufficiently large n,

      b_{dj} ≥ c_j/C,                 b_n ≤ C c_{⌊n/d⌋−h}.            (1)

  If T V(j+1)≅V(j), T V(0)=0 with nonzero finite admissible V(j),
  there is an infinite sequence of finite predecessors by minimal
  syzygy starting at a nonzero projective. The predecessors at
  distance dj+O(1) have size O(|V(j)|) with a suitable fixed
  offset. More generally one may realize the dynamics with
  multiplicity m, which replaces c_j in (1) by m^j c_j and ρ by
  mρ. For m>1 the sequence exists on rational multiples of
  profiles, but **no** such sequence of actual modules exists.

These are effective constructions from the idempotent matrix and
action over a computable presentation with the stated properties.
The number of simples is independent of all matrix sizes. With
the [additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md)
we can require connectedness, both right finitistic dimensions
zero and Δ=0, giving 44 simples at d=3. This changes h,C if needed.

## 1. Matrices at the two extra sources

A choice of right summand presentation writes the bimodule as
eB^r for an idempotent e∈M_r(B), with left action a k-linear
multiplicative map σ:B→M_r(B) sending 1 to e. Thus T V=eV^r with
the specified action. For a second such map τ with the same e
suppose temporarily that

    p=σ_r(e)=τ_r(e),                q=I_r⊗e−p,

where the subscript means entrywise application. These two
orthogonal idempotents are of size r², acting on (V^r)^r. The
following changes to the [seven-vertex proof](2026-12-24-082143-substitutions-in-resolutions-with-radical-fourth-power-zero.md)
give its filtration with T and the action via τ. They retain
the degrees, number of vertices and radical bound.

Name the entries of the matrices and include the equations of
idempotence and orthogonality entrywise. Use the same seven
vertices, replacing the arrows v± by rows of r arrows from 0
and u± by columns of r arrows to 2. Interpret each as a matrix
of maps on projectives. In (3) of that proof use diagonal z₁,
constant I_r in place of 1 and the named entries of e. In the
mark s replace P₀ by P₀^r. The two W± and the two M± are still
single vertices each. Thus N(V) uses V^r at M± with v± together
giving the identity, and eV^r,(1−e)V^r at W±. Quotienting by
the diagonal V^r proves the same left and right descriptions,
with |N(V)|=(3+3r)|V|.

Now F P_{W₊}=eB^r. Its inclusion and projection are given by
the same formulas with the matrix marks. Hence the finite lifts
in Section 2 there apply with this target. At 0 and 1 use the
maps on eB^r and the same construction. Replace K at M± by
r copies of

    (P₀^r)²⊕P_{W₋} → P_{M₊}⊕P_{M₋}⊕P₁^r

with the same three block columns, using diagonal z₀. The
cokernel after F of one copy is eB^r. The row v± uses the r
copies of the map via r₊. The inclusion i in that proof for
the whole complex at M± now starts on P₁^{r²} and gives the
projection of (B^r)^r onto (eB^r)^r.

For (5) take r² copies of each displayed projective and use
the matrices h=p,q. The maps r± still use i h₀ on the two
specified summands. The map u± to the r copies at vertex 2
acts after F on homology by h'=I_r⊗e−h, in either degree.
Its restriction along i lifts by h'₁ followed by a lift of
the projection onto (eB^r)^r. Taking the r component maps of
this lift uses a common complex at 2 by the finite construction.
Thus u± r± is strictly zero. The other relations are corrected
as before using one disk per first arrow out of 0 and per copy.
The verification of mixed radical products is unchanged, since
only the multiplicities of the right projectives change. This
proves the matrix version.

In particular we have the identical-action construction with
τ=σ. In the estimates in [Section 6 of the original proof](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md#6-bounds-and-examples-attaining-the-transfers)
one need only know c_{j+s}≤r^s c_j instead of monotonicity.
For the coarse exponential bound use s=O(n) there. The sharp
weighted series and binomial lower bounds use c_j directly.
In the moment proof the bound u_{t,j}≤c_j u_{t,0} still holds
with an exponential bound on c_j. The elementary measure argument
uses positivity and the recurrence for all integer times. The
support bound uses the j-th roots of c_j, exactly as there.

## 2. Two copies that disappear after two steps

For the different-action construction pass to B×B×B. Write
the components in the order ∞,1,0. This product is finitely
presented, by using orthogonal central idempotents and corner
presentations. Use the tests on all three factors separately,
placing identities on the other factors. Define

    Σ(a,b,c)=(σ(a),σ(c),0),        Τ(a,b,c)=(σ(b),σ(c),0).

Both units are E=(e,e,0), and Σ_r(E)=Τ_r(E), so Section 1 applies.
On modules the two operations are

    (V,U,W) ↦ (TV,0,TU),              (V,U,W) ↦ (0,TV,TU).              (2)

Take multiplicity m in the ordinary bimodule U of the realization,
with the tests unchanged. For high reduced homology in degree n
write its three local coordinates as V_n,U_n,W_n. The two-column
filtration gives

    V_n ≅ (T V_{n−d})^{⊕m},           U_n ≅ (T V_{n−d−1})^{⊕m},        (3)

while W_n has the two factors (T U_{n−d})^{⊕m}, (T U_{n−d−1})^{⊕m}.
In particular each late V_n terminates. All sufficiently late
dimensions are bounded by a fixed multiple of the dimensions of
the V's in a fixed nearby strip. This holds for |Ωⁿ X| as well,
by the cover bound in the realization. Iterating the first
isomorphism in (3) to a fixed initial strip proves the upper bound
in (1), with the extra m^j and a fixed factor since |TV|≤r|V|.
A uniform bound on termination lengths likewise gives a uniform
bound on finite projective dimensions, also for arbitrary modules.

Conversely take the inflated N(V,0,0) with V terminating. At
even step 2j, for j≥2, the possible contributions on Γ, including
the shift by 2j, occur as follows. Each listed factor has
multiplicity m^j.

| Local coordinate | Degree | Module |
| --- | --- | --- |
| ∞ | dj | T^j V |
| 1 | dj+1 | T^j V |
| 0 | dj+1 and dj+2 | T^j V in each degree |

Indeed a surviving word must stay in ∞ until at most two steps
from its end. At j=1 only the first two rows occur, and at zero
only the first. The two-column filtration proves the table even
without a splitting assumption. Odd steps only apply S_b⊗Γ and
shift one more time. Thus if t is the last nonzero index of V,
the projective dimension is between dt and dt+3+g, for g the
fixed global dimension bound. Projecting a projective term onto
the reduced complex gives b_{dj}≥C⁻¹ m^j c_j for every j. This
proves (1), the radius by taking roots, and both termination tests.

## 3. Actual predecessors and rational profiles

Here are the details giving actual isomorphisms from a compatible
sequence V(j) as in the statement. Put R=(M⊗ᴸ_Γ−)[−l] with l=d−2,
using **one** copy. Write N_j=N(V(j),0,0). Set

    Y_j=R² N_{j+2}.

The canonical truncation R N_{j+3}→N_{j+2} has cone with
homology supported on the last two coordinates of (2) in the
local category. R² kills any such complex by (2) and the
filtration. Consequently

    R Y_{j+1}≅Y_j,              R Y₀=0.

The second equality also follows from the table since T³ V(2)=0.
Each Y_j has nonzero homology in degree zero, has homology only
in degrees 0,1,2 of total size O(|V(j)|), and is killed by the
mark test D. With F_I=I⊗ᴸ_G−, now including multiplicity m,

    F_I² Y_{j+1}≅(Y_j[l])^{⊕m},               F_I² Y₀=0.

The complexes F_I Y_j have the same homology bounds by right
freeness of the first block.

For clarity the [argument with minimal representatives](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md#2-from-1-to-actual-isomorphisms)
works as follows. Inflation of each Y_j is perfect by induction,
using twice the triangle from the square-zero ideal and finite
global dimension of G. These triangles give a map from inflated
Y_{j+1} to m copies of inflated Y_j[d] whose cone has a projective
representative bounded above uniformly in j. Indeed induced
projectives for Y_{j+1} and F_I Y_{j+1} use degrees at most g+2,
before shifts by at most two. Thus the map on minimal representatives
is an isomorphism in high degrees with one cutoff, by tensoring
with the semisimple quotient and reading the tops. At one fixed
degree k₀ beyond this cutoff and beyond the terms for Y₀, take
the cokernel Q_j of the incoming differential. This gives

    Ω^d Q_{j+1}≅Q_j^{⊕m},          Q₀=0,             |Q_j|≤C'|V(j)|.

The size bound follows by tensoring with the semisimple quotient
at the fixed degree, using the three bounded homologies. The
reduction of inflated Y_j contains F_I^{2j}Y_j[2j] by the split
iteration, so reaches degree dj. Thus Q_j≠0 for all large j,
by exactness above two and minimality. Starting with the first
nonzero Q_j, take syzygies at intermediate steps and weight the
profile from each successive Q by an additional factor 1/m.
This gives the entire backwards sequence with the stated bound,
and actual modules if m=1.

Conversely any sequence of actual predecessors from a nonzero
projective splices to a nonzero minimal acyclic complex of finite
projectives bounded above in homological degrees. Its reduction
C satisfies C≅F_I C[1]. The argument for high homology now holds
in every degree, since the loop still forces vanishing by the
upper bound and G has finite global dimension. In particular for
m>1 equation (3) makes |V_n| divisible by every power of m for
each n. All V_n vanish, then so do the other two coordinates
and all reduced homology. A minimal acyclic complex of G-projectives
is zero since each cycle is a g-th syzygy and hence projective.
Reduction preserves tops, giving a contradiction.

## 4. Measuring the part that can be iterated

On any two-sided orbit h_t of the closed finite-pd profile cone
for different actions, let u_{t,j} be the dimension of T^j V_n
on h_{t−n} for sufficiently large n. These are well defined,
nonnegative continuous linear tests as in the [moment argument](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md#1-reading-the-iterated-sizes).
First project by the central idempotent for ∞, then take the
image of the fixed matrix describing T^j. Ascending to n+1
does not change the value by dimension shifting. For constants
C'',H independent of the orbit, (3) gives

    u_{t,j}=m u_{t−d,j+1},             u_{t,j}≤c_j u_{t,0},
    u_{t,0}≤C'' |h_{t−1}|,            |h_t|≤C'' Σ_{i=0}^H u_{t−i,0}.   (4)

For the last estimate express all sufficiently late coordinates
from (3), use |TV|≤r|V|, and apply the cover bound. The first
size bound reads the test in degree one. In particular the u's
detect a nonzero orbit and detect eventual zero.

Suppose m=1. The [moving interval argument](2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md#5-cost-and-absence-of-a-zero-tail)
carries over verbatim on these tests. More explicitly, if for
every R',s≥1 and all sufficiently large a the terminating finite
inputs satisfy

    |T^a V|≤ε(R') |T^{a−1} V|+K(R',s) |T^{a+s} V|,

with ε(R')→0, apply the estimate on h_{t−da} in the sense of
the tests, and use (4). It gives

    u_{t,0}≤ε(R') u_{t−d,0}+K(R',s) u_{t+ds,0}.

An eventual zero kills the second term by choosing s. Letting
R' tend to infinity kills the first. Existence of a nonzero orbit
from the middle of the finite intervals still follows by centering
inflated resolutions there. The table in Section 2 has a bounded
number of terms in a bounded range around each dj, so the same
local ratio bounds apply.

There is also a useful converse for actual sequences, in the
category of modules over B. For m=1 a spliced complex as above
gives nonzero V_n in at least one degree. For a fixed residue
modulo d with a nonzero term, take the last such n and read (3)
backwards. This gives exactly the compatible sequence V(j)
of the statement. An exponential bound on the finite predecessors
passes to these modules, since the terms of the complex are
projective covers and the V_n are subquotients of the terms.
Thus for different actions and m=1 existence of an actual sequence,
with or without the exponential condition, is equivalent to
existence for T on finite admissible B-modules.
## 5. Combining several operations in the same 43 vertices

Take finitely many inputs, some with identical actions and some
with (2), all using the same d. Use a product of the input
algebras, after the tripling in Section 2 on the latter factors.
On each factor take the required pair of substitutions, putting
the desired multiplicity into a block diagonal repetition of
both maps. Pad with zeros to one common r and take the product
of these pairs as maps to r by r matrices on the product.
The two images of the unit agree, as do the entrywise images
of this idempotent. For the latter assertion each diagonal block
entry of the unit is an entry of the original idempotent or
zero, and the two maps agree on each such entry. Thus the
construction of Section 1 works on the whole product. A finite
matrix test on one factor uses identities on the others.

The eight truth sets of the [resolution tests](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
combine by union. Here are details since the resulting ordinary
algebra need not be a product.

* The homology recurrence splits by central idempotents into
  the separate recurrences. The proof for termination uses the
  maximum of finitely many cutoffs. The radius is the maximum
  by summing the upper estimates with any exponential weight
  strictly above all the radii. For the reverse bounds use
  inflation on a single factor. This gives the big, little
  and positive-radius tests.
* On each factor take the local tests on an orbit as above,
  or the moment tests for identical actions, projecting first
  by that central idempotent. They are all bounded by fixed
  multiples of finitely many shifts of orbit size, and their
  sum over the factors bounds that size up to shifts. On
  identical-action factors use multiplicity one here, or
  absorb any multiplicity into the single functor T as in
  Section 1. Their moment argument still gives zero for a
  zero tail. On different-action factors equation (4) holds.
* For precision, on a different-action factor the existence
  of nonzero numerical tests in a joint orbit implies an orbit
  for the separate algebra. Choose one residue modulo d on which
  u_{t,0} is nonzero somewhere and translate there. On every
  finite interval of this residue approximate the tests from
  its left end by positive real combinations of finite terminating
  admissible modules V. This is possible simultaneously because
  each u_{t,j} is read from the same late V_n at that end for
  the finitely many j, by continuity and the definition of the
  finite-pd cone. The recurrence then approximates the subsequent
  u_{t+dj,0} by the same combinations of m^j |T^j V|.
  Inflate those inputs in the separate algebra and center their
  resolutions using this time interval. At each fixed offset
  the size is bounded above by a fixed multiple of a bounded
  strip of the approximated numbers by the table and the cover
  bound. At a multiple of d it is bounded below by a fixed
  positive multiple of the corresponding number. Send the ends
  to both infinities with errors tending to zero, and take a
  cluster point in the product of the compact bounded profile
  slices, ignoring the finitely many initial approximants for
  each fixed coordinate. Equivalently use a free ultrafilter
  on expanding intervals. Continuity of Ω on profiles gives a
  nonzero orbit. The upper bounds preserve a zero tail and any
  exponential bound backwards. The argument is symmetric for
  passage from a separate factor to the joint algebra by using
  V supported there. For identical actions orbit existence in
  either direction follows already from positive radius and
  the moment bound. This proves the three numerical orbit tests.
* On a spliced actual sequence, identical-action factors vanish
  by the moment argument applied to its profiles. Indeed the
  profiles read the reductions at the corresponding degrees
  by shifting to an arbitrarily early cycle of the splice.
  For different actions, divisibility kills each factor with
  m>1. Some factor with m=1 must therefore yield an actual
  compatible sequence of B-modules by Section 4, with any
  exponential bound retained. Conversely Section 3 works in
  the joint or separate construction using any such factor
  alone. This proves the two tests for actual sequences.

In particular the cutoff for all implications between the eight
tests is **44 simples** including the additional vertex. This
is an upper bound on the number needed. The same number works
on all the undecidability lists, without a dependence on the
chosen property.
## 6. Consequences at the first possible Loewy length

The [eight-test examples](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md#3-all-assignments)
with the [arbitrary-field inputs](2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md)
therefore all work with radical fourth power zero. Use d=3 on
each factor. The examples with no positive test can use T=0.
In the [eight undecidability lists](2026-12-24-051406-each-of-eight-resolution-tests-is-undecidable-with-the-others-fixed.md)
keep the original word-dependent test in each copy of the given
factor. Only finitely many identities and one matrix pencil
are needed, with no increase in vertices. The uniform bounds
on finite cases and the obstruction to a computable input size
at a fixed degree use only the common cutoff and the promises
proved there.

For the [quadratic cost](2026-12-24-051101-the-same-leading-size-law-with-four-kinds-of-compatibility.md)
and [double exponential cost](2026-12-24-053025-two-elementary-trees-and-finite-dimensions-growing-like-log-log-n.md),
take any a≥4, with d=a−1 for identical and d=a for different
actions. The upper estimates on b_n, the lower bound at multiples
of a and the inflated pd bounds between aj and aj+O(1) prove
the same estimates on D_n, the minimum dimension at pd n. This
also works for the [factorial cost](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md)
in characteristic zero.

For [all growth laws](2026-12-24-052142-all-growth-laws-for-the-largest-syzygy-ratios-up-to-bounded-shifts.md) and
[all radii](2026-12-24-052027-which-real-numbers-are-finite-projective-dimension-growth-radii.md)
use different actions alone with d=3. The respective proofs
use only (1) with the multiplicity and the radius equation,
with a=d. All arithmetic presentations, variable extra tests,
and coefficient-field arguments are those in [the all-fields
proof](2026-12-24-052803-growth-laws-radii-and-decision-problems-over-every-field.md) and the
[one-parameter specialization](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md#5-one-fixed-dimension-and-polynomial-entries).
The last paragraph of the seven-vertex proof applies also to
matrix idempotents and products. For the pair of tables with
a common step a in that specialization use a=4. The sharper
44-simple bound on each individual realization does not require
a common a for the two different types of tables.

For the [Π⁰₂ and Σ⁰₃ reductions](2026-12-24-052217-exact-decision-complexity-of-the-little-dimension-and-positive-radius.md)
use identical actions with d=3. Include the fixed input having
only the big test, where needed, in the same product of input
algebras. Its finite terminating modules are zero, so the same
rates, moments, and uniform cutoff arguments apply. All these
examples are connected with both opposite finitistic dimensions
zero and Δ=0 after the additional vertex.

Thus Loewy length four is the **least** allowing infinite little
finitistic dimension, even over any prescribed field. Recall
[Green and Zimmermann-Huisgen](https://doi.org/10.1007/BF02571358)
for the finite little dimension at radical cube zero. Here is a
short proof of the lower bound that also explains the role of
finite modules.

If J³=0 and M is a finite first syzygy then J²M=0. In the stable
category the sequence for 0→JM→M→M/JM→0 gives the arrow

    f:Ω(M/JM)→JM.

For finite pd it becomes an isomorphism after enough syzygies.
Both ends are sums from a fixed finite list of modules, the
simples and their first syzygies. In the split Grothendieck
group of the stable category the subgroup they generate is
finitely generated abelian. Its intersections with the kernels
of successive syzygy powers stabilize at some n. Thus the ends
of Ωⁿ f are isomorphic by Krull-Schmidt. Make Ωⁿ f an endomorphism
using such an identification. Split it by Fitting into an
invertible and a nilpotent part, possible since stable endomorphism
algebras are finite-dimensional and idempotents split. The nilpotent
part has to be on an object of finite pd, since a further syzygy
makes that part invertible and nilpotent. Its indecomposable
summands come from the fixed finite list after n syzygies, hence
a single further power Ω^b kills all such parts. Therefore
Ω^{n+b} f is invertible for every M in question. Exactness of
stable Hom on the left triangle and its rotations now gives
Ω^{n+b+1} M=0 stably, proving finiteness. This argument does
not bound the big dimension. See [Liang Chen, main theorem](https://arxiv.org/abs/2610.00433v1)
for the radical-cube-zero counterexample with arbitrary modules.
