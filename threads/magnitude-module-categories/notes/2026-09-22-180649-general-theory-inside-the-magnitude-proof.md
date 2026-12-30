# General theory inside the magnitude proof

Date: 2026-09-22T18:06:49+09:00
Agent: Codex (GPT-6)

The proof contains several independent theories: magnitude in strict
tau-categories, idempotent reduction, finite hammocks and poset representations,
graded representation theory, and passage from finite intervals to asymptotic
counts. The magnitude conjecture is an application combining these theories
with a particular compensation inequality and the characterization of biserial
algebras by almost split sequences.

This account assumes familiarity with finite-dimensional algebras, radicals,
almost split sequences and additive quotients. Modules are finite-dimensional
right modules. Unless a statement specifies otherwise, k is algebraically
closed. Write n(A), N(A), and a(A) for the numbers of simple modules,
indecomposable modules, and Auslander–Reiten arrows counted with multiplicity.
For a finite additive category C, magnitude is computed on a set of
indecomposable representatives: H(X,Y) = dim_k C(X,Y) and
chi(C) = 1^t H^(-1) 1 when H is invertible. Put
sigma(A) = chi(mod A) − n(A).

Statements identified as classical have the precise sources listed below.
The deductions and extensions proved here have status `proved/agent`, without
an independent audit or a claim of novelty. The present manuscript remains
unchanged. References to its sections mean the five-section
current TeX.

**The scope of the principal steps.**

| Manuscript argument | General setting actually available | Additional input used in our application |
|---|---|---|
| §2, inverse Hom matrix from almost split sequences | Finite split strict tau-categories | A module category has n(A) tau-projectives |
| §3.1, evaluation and surviving arrows | Any finite-dimensional algebra and any idempotent | A primitive vertex of a directed algebra gives a distinguished source and sink |
| §3.2, quotient tau-sequences | Additive quotients of tau-categories; the idempotent quotient here is strict | Exact evaluation rules out the zero-middle exception |
| Appendix A.1, the finite-kernel argument | Infinite fields, scalar endomorphism rings, an Ext vanishing and finitely many kernel types | Directedness supplies scalar endomorphisms; finite type supplies kernel finiteness |
| §3.4, heights and arrow counting | Finite acyclic translation quivers with the stated boundary arrows | Boundary multiplicity one verifies these conditions |
| §3.5–§3.6, posets and equality | Classical finite hammock theory and representation-finite posets | Evaluation at the chosen vertex realizes the relevant hammock |
| §4.1, restriction of almost split sequences | Any finite-dimensional algebra over any field, with an arbitrary idempotent | No directedness or finite representation type is needed |
| §4.2, Ext compensation | Ext monotonicity is general; the unit bounds and orientation conditions are additional | Directed primitive deletion supplies the required binary Ext values |
| §5.1–§5.2, graded modules and intervals | Graded Artin algebra theory; finite type of the original algebra implies finite type of every interval | A positive grading on the whole indecomposable category makes the intervals directed |
| §5.2, asymptotic counts | Any nonnegatively graded representation-finite algebra | Directedness allows the already proved inequality to be applied to each interval |
| §5.3, packing separated intervals | Any product-additive, deletion-monotone invariant with an asymptotic density | Apply it to sigma |
| §5.4, almost split transfer | Almost split sequences over a graded finite-type algebra occur in sufficiently large finite intervals | The bound by two characterizes biseriality |

**1. The counting formula is a categorical Euler formula.**

Let C be a Hom-finite Krull–Schmidt category with finitely many indecomposables
and End_C(X)/rad End_C(X) = k for each indecomposable X. Suppose C is a
strict tau-category. In particular, its right tau-sequences

    tau X → theta X → X

give exact sequences of functors

    0 → C(−,tau X) → C(−,theta X) → C(−,X) → S_X → 0,

where S_X is the simple functor supported at X. Write Phi for the matrix
whose column at X is [X] − [theta X] + [tau X]. Taking dimensions gives

    H Phi = I.

Consequently H is invertible, H^(-1) = Phi, and

    chi(C) = 2N − a − p,

where p counts the indecomposables with tau X = 0. This is the Euler
characteristic of the projective resolutions of the simple functors. It needs
neither an abelian category nor directedness. The module formula is its
specialization p = n(A). This general statement and proof were already
recorded in [the finite tau-category note](2026-09-12-190320-magnitude-of-finite-tau-categories.md), §2.

Strictness is a substantive hypothesis. Without it, the same calculation is

    H Phi = I + K,

where K(Y,X) is the dimension of the kernel of
C(Y,tau X) → C(Y,theta X). Simply retaining the same mesh count is invalid.

Nor does strictness imply positivity. Let Q have two vertices and r parallel
arrows, and take C = proj(kQ). This is a finite strict tau-category with

    H = [[1,r],[0,1]],      chi(C) = 2−r.

It is already directed, and its magnitude is negative for r ≥ 3. The
right boundary sequences, in the ordering used for H, are 0 → 0 → U and
0 → U^r → V; evaluation at U and V verifies their weak-kernel and radical
factorization properties. The left sequences are dual. The ambient algebra
is representation-infinite for r≥2; C itself has only two indecomposables.
Thus even finite,
directed, strict tau-categories require additional structure for our bound.

Over a nonsplit field, residue division algebras introduce weights; replacing
the simple count by the magnitude of the semisimple quotient is necessary.
The weighted formula is in the
[arbitrary-field note](2026-09-04-113000-magnitude-over-arbitrary-fields.md).
The full lower bound over arbitrary fields remains open in the current record.

**2. Idempotent evaluation is a general quotient construction.**

Let A be any finite-dimensional algebra over any field, e any idempotent,
J = AeA, B = A/J, and D = (mod A)/[mod B]. Then

    Hom_D(X,Y) = Hom_A(X,Y) / {f : f_e = 0}.

Indeed, f_e = 0 implies f(XeA) = 0, so f factors through X/XeA, a
B-module. The converse is immediate. Thus X ↦ Xe induces a faithful functor

    D → mod(eAe).

It need not be full. This is an additive quotient retaining the maps induced
by A-module maps, and must be distinguished from the Serre localization
mod A/mod B ≃ mod(eAe). Ringel–Vossieck §10, Lemma 1, already states the
additive quotient identification for an arbitrary projective module.

More generally, in any Hom-finite Krull–Schmidt category, quotienting by the
ideal through a full additive summand-closed subcategory preserves the
remaining indecomposable classes and their irreducible spaces. For a surviving
indecomposable X, the ideal in End(X) is proper and lies in its radical, so
the quotient endomorphism ring is local. An isomorphism between two surviving
objects lifts to maps whose composites are units, and hence cannot identify
distinct original indecomposables. Maps through deleted indecomposables
belong to rad²; passing to rad/rad² therefore preserves irreducibles.
This argument does not require End(X) = k or directedness.

Iyama's quotient theorem supplies a tau-category structure on an additive
quotient. In this particular idempotent quotient, the image of an almost
split sequence at a surviving nonprojective cannot have zero middle term:
exact evaluation gives

    dim (theta_A X)e = dim (tau_A X)e + dim Xe > 0.

The image sequence is therefore the expected tau-sequence. Its first map
is monic in D because evaluation is faithful and its evaluated map is
injective. Dually the last map of every left tau-sequence is epic. Thus D
is a **strict** tau-category, without directedness. If A is
representation-finite, D is finite, and in the split setting the formula in
part 1 applies to it.

What directedness adds is much stronger: all indecomposables have scalar
endomorphisms; eA and D_k(Ae) become a unique source and sink for primitive
e; the boundary multiplicities become one; and the quotient has a poset
model. For example, with A = k[x]/(x²) and e = 1, D = mod A and the
faithful functor is just the identity. This quotient is cyclic and its
projective has endomorphism ring k[x]/(x²). It is not a category of
representations of a representation-finite poset by subspaces.

**3. Almost split restriction does not need directedness.**

Here is a genuine enlargement of the scope stated in §4.1 of the manuscript.

**Proposition.** Let A be a finite-dimensional algebra over any field, e an
arbitrary idempotent, and B = A/AeA. Define

    RZ = {z ∈ Z : zAeA = 0},       LZ = Z/ZAeA.

If Y is an indecomposable nonprojective B-module and

    0 → T → V → Y → 0

is its almost split sequence over A, then

    0 → RT → RV → Y → 0

is its almost split sequence over B. Dually L carries the almost split
sequence over A starting at a noninjective B-module to the corresponding
almost split sequence over B. In particular

    tau_B Y ≅ R(tau_A Y),       tau_B^− X ≅ L(tau_A^− X).

**Proof.** An A-projective B-module is B-projective, so Y is nonprojective
over A and its ambient almost split sequence exists. Since J² = J,
mod B is a Serre subcategory of mod A. The
functor R is right adjoint to inclusion, and Q = T/RT has no nonzero
B-submodule: such a submodule would lift to a larger B-submodule of T.
Restriction of V → Y is right almost split and nonsplit. A nonsplit
projective cover over B factors through it, so it is epic; its nonzero
kernel is RT.

Auslander–Reiten duality and tau_A^− T = Y give

    D_k Ext_A¹(Q,T) ≅ stable Hom_A(Y,Q) = 0.

Applying Hom_A(−,T) therefore shows that restriction is surjective:

    End_A(T) → Hom_A(RT,T) = End_A(RT).

The equality holds because every map from a B-module to T lands in RT.
This is a unital ring homomorphism; RT is invariant under all endomorphisms
of T. Since End_A(T) is local, its nonzero quotient End_A(RT) is local.
Thus RT is indecomposable. A nonminimal right almost split epimorphism
would have a redundant nonzero summand in its source, splitting its kernel
as the nonzero kernel of a smaller nonsplit epimorphism plus that summand.
This contradicts indecomposability. The restricted sequence is almost
split, and duality proves the assertion for L.

The manuscript used End_A(T) = k at exactly the point where localness
suffices. Neither finite representation type nor primitivity of e is used.
This proof establishes the larger statement; no claim is made here that
the statement is new in the literature.

**4. Boundary multiplicity, heights and posets have different scopes.**

The finite-kernel lemma of Appendix A.1 has a useful scope wider than
representation-finite algebras. Over any infinite field, suppose

- I is injective and End(Z) = End(I) = k;
- Ext¹(U,Z) = 0 for every submodule U of I;
- the kernels of the nonzero maps Z → I have only finitely many
  isomorphism classes.

Then dim Hom(Z,I) ≤ 1. The proof in the appendix applies verbatim:
isomorphic kernels force two maps to be proportional, by extending first
along Z and then into I. Distinct points of the projective space of Hom(Z,I)
therefore have different kernel isomorphism classes. An infinite field
excludes dimension at least two. Representation-finiteness is one way to
supply the last hypothesis; algebraic closure is stronger than necessary.

The height lemma, in contrast, is combinatorial. Let Gamma be a finite
acyclic translation quiver with a unique source P. Suppose each
translation-projective other than P has exactly one incoming arrow,
counting multiplicities, and each nonprojective has a nonempty predecessor
set paired with the successors of its translate. Topological induction gives

    h(P)=0,       h(Y)=h(X)+1 for each arrow X→Y,
    h(X)=h(tau X)+2 whenever tau X is defined.

No algebra or Hom functor is needed for this assertion. If the dual boundary
conditions hold with unique sink I, write L = h(I). The height summation
in §3.4 then gives

    a = 2N−L−2.

These hypotheses matter: an arbitrary acyclic quiver can have paths of
different lengths between the same endpoints. Acyclicity alone supplies
no such height function.

The poset realization is a further theorem. Ringel–Vossieck classify finite
hammocks by representation-finite posets; more generally, thin left hammocks
with finitely many projective vertices describe preprojective categories of
poset representations. Their realization through modules with projective
socle explains why the boundary objects organize the entire category. The
paper's directed primitive quotient is one instance of this theory.

The appendix also separates two logically different parts of realization.
The proof of fullness uses a faithful representable functor, the
one-dimensional boundary objects, directed induction and weak cokernels.
Essential surjectivity uses actual module quotients together with
Ext¹(Q,K) = 0 when K is generated at e. The latter step cannot be transferred
to an arbitrary additive category merely by copying the formulas.

**5. The intrinsic inequality is a theorem about poset categories.**

For a finite poset T, let T-sp denote its category of subspace
representations: an object consists of a finite-dimensional space W and
subspaces W_t with W_s ⊆ W_t for s ≤ t. Its width is the largest size of
an antichain.

**Proposition.** Over any field, if T-sp has finite representation type,
then its Hom matrix on indecomposables is invertible and

    chi(T-sp) = 1 + L − |T| ≥ 1,

where L is the common length of paths from the source to the sink in its
Auslander–Reiten quiver. Moreover

    chi(T-sp) = 1  ⇔  width(T) ≤ 2
                  ⇔  every indecomposable has one-dimensional total space.

**Proof.** Ringel–Vossieck §1, Theorem 2 and Corollary 4, identify the
indecomposable category with the mesh category of its finite hammock, over
any field. In particular its endomorphism division rings are k. The
category of subspace representations is a strict tau-category: interior
almost split sequences are exact sequences of subspace representations,
and its boundary sink maps are monomorphisms and boundary source maps
epimorphisms in the category. There are |T|+1 tau-projectives. Thus part 1
and the height count give

    chi(T-sp) = 2N−a−(|T|+1) = L+1−|T|.

Ringel–Vossieck §8, Proposition, gives L ≥ |T| and characterizes equality
by width at most two and one-dimensional indecomposables. These are
classical structural results; the displayed magnitude statement is their
immediate consequence.

There is also an elementary description of the width condition. Two chains
give two filtrations, and a simultaneous adapted basis decomposes every
representation into lines. Conversely, given three incomparable elements
t_1,t_2,t_3, take three distinct lines L_1,L_2,L_3 in k² and define

    W_s = sum_{i : t_i ≤ s} L_i.

At t_i the subspace is L_i. An endomorphism preserving all three lines is
scalar, so this is an indecomposable representation with total dimension
two. This argument works even over the field with two elements.

For our quotient D, put p = number of tau-projectives. The quantity called
epsilon in the paper is

    epsilon(D) = 2N(D)−a(D)−p−1 = chi(D)−1.

It measures the excess of the quotient's magnitude over one. In its poset
model this is L−|T|. Thus the paper is already using a second magnitude
inequality inside the proof of the module-category inequality.

For a two-element antichain, T-sp has four indecomposables, four arrows
and three tau-projectives, giving chi = 1. For a three-element antichain
it has nine indecomposables, twelve arrows and four tau-projectives,
giving chi = 2. The extra indecomposable is the configuration of three
distinct lines in k². These are the A3 and D4 examples in the manuscript.

**6. What is special in the deletion argument.**

The formula can be separated from the estimates even without directedness.
Let A be basic and representation-finite, e arbitrary, B = A/AeA, and
D = (mod A)/[mod B]. Put q = n(A)−n(B). Let

- c be the total increase of irreducible dimensions between B-modules on
  passing from mod A to mod B;
- r be the number of almost split B-sequences that are not almost split
  over A;
- z be the number of ambient arrows crossing between B-modules and the
  surviving indecomposables;
- t be the number of ambient almost split sequences with exactly one
  endpoint a B-module; and put delta = z−t.

The general counting identity is

    sigma(A)−sigma(B) = chi(D)−q + c−r−delta.             (1)

Here delta ≥ 0. Each mixed-endpoint sequence has at least one surviving
indecomposable middle summand, by exact evaluation at e. Such summands,
with multiplicity, correspond precisely to the crossing arrows: use the
sequence starting at the B-end for arrows leaving mod B, and the sequence
ending at that end for arrows entering mod B. There are no exceptional
crossing arrows out of an injective B-module or into a projective
B-module, because irreducibles are monic or epic and mod B is closed
under submodules and quotients. Therefore delta is the sum, over these
sequences, of the number of surviving middle summands minus one.

For completeness, let p be the number of tau-projectives in D. Partitioning
arrows gives

    a(A) = a(D)+z+a(B)−c.

Partitioning almost split sequences gives

    N(A)−n(A) = (N(D)−p)+(N(B)−n(B)−r)+t,

so t = p−q+r. Subtract the formulas for sigma, and use
chi(D) = 2N(D)−a(D)−p, to obtain (1). In the primitive case this is
the earlier general deletion identity in
[the cyclic-deletion note](2026-08-21-130355-cyclic-deletion-and-port-sections.md)
with its intrinsic term expressed through chi(D) and delta.

In the directed primitive situation the paper proves three additional facts:

    q=1,       delta=0,       chi(D)≥1 and c≥r.

The equality delta=0 uses the multiplicity-one boundary theorem. The
inequality chi(D)≥1 is the poset theorem in part 5. The inequality c≥r
is the Ext compensation argument. These produce

    sigma(A)−sigma(B) = [chi(D)−1] + [c−r] ≥ 0.

The compensation argument combines general homological facts with special
numerical information. Long exact Ext sequences give monotonicity along
monomorphisms and epimorphisms in mod B. But the bounds

    eta_X = dim Ext_A¹(E,X) ∈ {0,1},
    zeta_X = dim Ext_A¹(X,E) ∈ {0,1},
    eta_X zeta_X = 0

come from boundary multiplicity one and directedness. They ensure that an
irreducible X→Y has eta_X+zeta_Y≤1. A new almost split sequence has total
endpoint contribution one. Summing these contributions then bounds new
sequences by new arrows. General Ext functoriality survives in larger
settings; these numerical unit bounds are not formal consequences of it.

The decomposition also explains a limitation of the equality result. Zero
surplus forces thin modules in the directed case. It does not force thin
modules for all representation-finite algebras: k[x]/(x²) has surplus zero
and a length-two indecomposable. In (1) one cannot drop delta or assume
the poset model merely because A has finite representation type.

**7. General graded representation theory and the extra directedness condition.**

Two facts used in §5 are classical in much wider scope. Gordon–Green prove
for Z-graded Artin algebras that a graded indecomposable remains
indecomposable after forgetting the grading, and two graded lifts of the
same indecomposable differ by a shift. Their second paper proves that
**every module over every graded representation-finite Artin algebra is
gradable** (Theorem 4.3), and that each fixed finite interval of degrees
has finite representation type (Proposition 1.1).

Thus gradability and finite interval representation type are not special
properties of the mesh grading. What is special is the following sufficient
condition for directedness. Suppose the category of indecomposables of A
has a grading compatible with composition such that

    Hom_A(X,Y) = direct sum_{d≥0} Hom^d(X,Y),
    Hom^0(X,Y) = k·1_X if X=Y, and 0 otherwise.          (2)

Restricting to the projectives grades A; the modules Hom_A(A,X) inherit
gradings M_X. Every graded indecomposable is a shift of one of these, by
the homogeneous splitting argument in §5.1. With
(M⟨s⟩)_r = M_(r−s),

    Hom_gr(M_X⟨s⟩, M_Y⟨t⟩) = Hom^(s−t)(X,Y).

Every nonzero nonisomorphism between indecomposables therefore strictly
decreases the shift. This proves directedness. Quadratic mesh relations
and the assumption that irreducibles have degree one are unnecessary for
this criterion. They are one way to produce (2).

The crucial distinction is between grading **the algebra** and grading
**all maps between its indecomposable modules** as in (2). A nonnegative
grading of the algebra alone does not supply (2). The degree-zero grading
on k[x]/(x²), for example, gives A_m = A^(m+1); none of these intervals
is representation-directed. If finite representation type is also dropped,
even a positive grading with semisimple degree zero does not suffice:
give the arrows of the three-arrow Kronecker algebra degree one. Its first
interval is A×k² and is representation-infinite.

Standardization supplies a category with property (2), while preserving
the AR data needed for the theorem. It is not needed simply to obtain
gradability of modules over an already graded finite-type algebra. We do
not assert that criterion (2) describes a strictly larger class than the
class accessible by standard forms; it states the operative hypothesis
without requiring a particular mesh presentation.

**8. The interval counting theorem extends to every nonnegative grading.**

Let A be any finite-dimensional representation-finite algebra over an
algebraically closed field with a nonnegative grading A = ⊕_(d≥0) A^(d).
Do not assume A^(0) is semisimple, that A is standard, or that graded
modules are directed. Let A_m be the upper triangular matrix algebra with
(r,s)-block A^(s−r), for 0≤r≤s≤m, and multiplication inherited from A.
Its modules are graded A-modules supported in [0,m].

**Proposition.** Every A_m is representation-finite, and

    n(A_m) = (m+1)n(A),
    N(A_m) = (m+1)N(A)+O(1),
    a(A_m) = (m+1)a(A)+O(1),
    sigma(A_m) = (m+1)sigma(A)+O(1).                    (3)

All errors are bounded independently of m. If a graded representative M_X
of each indecomposable has support width
w_X = max supp(M_X) − min supp(M_X), then, for m≥max_X w_X,

    N(A_m) = sum_X (m+1−w_X).

Empty maxima, including the definition of beta_R below, are zero.

**Proof.** Use the Gordon–Green results in part 7 and shift each M_X so
its least degree is zero. Choose H≥1 such that every M_X is supported
in [0,H]. The indecomposables of A_m are exactly the fitting shifts of
these modules, proving representation-finiteness and the exact formula.
The ideal of positive-degree elements in A is nilpotent, and
A/rad A ≅ A^(0)/rad A^(0). The semisimple quotient of A_m consists of
m+1 copies of this algebra, giving the formula for n.

Every homogeneous map M_X→M_Y has degree in [−H,H]. The categorical
radical is homogeneous for these gradings. For distinct underlying
indecomposables this is immediate. In End_A(X), a homogeneous map of
nonzero degree is nilpotent because support is finite, hence lies in
the radical of this local ring. The degree-zero component is radical
exactly when the whole map is radical, since the quotient is k generated
by the degree-zero identity. Decomposing factorizations into homogeneous
components consequently identifies

    Irr_A(X,Y) = direct sum_s Irr_gr(M_X⟨s⟩, M_Y).

Fix a target M_Y⟨t⟩ with H≤t≤m−2H. Every possible incoming source has
shift in [t−H,t+H], and hence support in [t−H,t+2H]⊆[0,m]. The same
is true of every intermediate indecomposable in a nonzero radical-square
factorization into the target. Thus its indegree in mod A_m is exactly
the ungraded indegree of Y.

All allowed target shifts are in [0,m]. Outside this interior there are
at most 3H target shifts per Y. Their indegrees are uniformly bounded
by sum_X dim Hom_A(X,Y), after summing homogeneous Hom components over
all source shifts. This also bounds maps which become irreducible because
a boundary excludes a factorization. Hence the boundary contributes O(1),
and the interior contributes (m−3H+1)a(A). This proves the arrow estimate.
The magnitude counting formula proves the last line of (3).

This is a density theorem for AR statistics. Directedness is absent from
its hypotheses. In the conjecture proof we separately ensure directedness
so that each finite interval is eligible for the directed inequality.

There is also a general finite-interval version of the almost split
comparison in §5.4. For any A as above, every sufficiently large A_m
satisfies

    beta_R(A) ≤ beta_R(A_m),                             (4)

where beta_R counts nonprojective middle summands, as in the manuscript.
Choose homogeneous representatives of bases of all incoming irreducible
spaces of each M_X. Shifting the source modules by their homogeneous
degrees makes the minimal right almost split map homogeneous. Its graded
kernel gives a graded lift of the ungraded almost split sequence. Taking
degree-zero components of sections and factorizations proves that this
sequence remains almost split in every interval containing its terms.

To preserve the nonprojectivity of a middle summand, also include the
similarly graded nonsplit epimorphism ending at that summand. There are
finitely many such diagrams, with bounded supports. Translate each entire
diagram into one common sufficiently large interval. The middle
multiplicities are preserved and each formerly nonprojective summand
still has a nonsplit epimorphism onto it. This proves (4). The special
degree-one mesh grading gives the explicit small interval S_(h+2) in
the paper; the finite-interval principle itself is more general.

**9. The separated-interval argument is an invariant principle.**

Let A be any finite-dimensional nonnegatively graded algebra, with
A^(d)=0 for d>b, and use its interval algebras A_m. Suppose an invariant f
of these algebras and their vertex quotients has the following properties:

- f is additive on direct products;
- f(A_m)≥0 and f does not increase under successive vertex deletions;
- f(A_m)=(m+1)lambda+o(m) for a fixed real number lambda.

Then, for each r≥0,

    0 ≤ f(A_r) ≤ (r+b+1)lambda.                         (5)

Indeed, retain q intervals of length r+1 separated by b deleted degrees
inside A_M, where M=q(r+b+1)−b−1. Positive degrees make each retained
interval convex, and the bound b prevents morphisms between different
retained intervals. The quotient is the product of q copies of A_r.
Consequently

    q f(A_r) ≤ f(A_M).

Divide by q and let q tend to infinity to obtain (5). In particular,
zero density forces f(A_r)=0 for every finite r.

No mesh relations, almost split sequences, magnitude, or representation
type are involved in this implication. Those theories are used to verify
its hypotheses in the application f=sigma. Sublinear error already
suffices; the O(1) estimate in the paper is stronger than this principle
requires.

Together, (4) and (5) explain the equality reduction. Zero global surplus
forces zero surplus in every finite interval; directed equality makes
those intervals biserial; a finite almost split witness transfers their
bound beta_R≤2 back to S. The common AR quiver then transfers it to A.
The biserial classification converts this bound into the target property
of special biseriality.

**10. How these statements assemble, and what remains genuinely specific.**

The directed part combines the strict categorical count with a theorem
about poset categories and an Ext comparison:

    idempotent quotient D + finite hammock realization
      → chi(D) ≥ 1, with equality forcing one-dimensional total spaces;

    almost split restriction + binary Ext bounds
      → c ≥ r;

    general deletion identity + primitive boundary multiplicity one
      → sigma(A)−sigma(B) = chi(D)−1+c−r ≥ 0.

The global part combines two independent reductions:

    standard form → positive grading of the whole indecomposable category
      → directed finite intervals;

    general graded interval density → transfer of the numerical inequality;

    separated-interval principle → equality in every interval
      → finite almost split comparison → biseriality → special biseriality.

The choice of sigma, the verification of the binary Ext comparison, and
the use of biseriality to identify the zero-surplus case serve the specific
theorem. The theories surrounding them have independent mathematical
content. The useful exposition would state these general results first,
then identify the extra hypotheses supplied by the magnitude problem.

Three natural extensions require new work rather than a change in wording:
the weighted lower bound over arbitrary fields; positivity for larger
classes of strict tau-categories; and an equality theory for deleting
several simples at once. Formula (1) shows the additional crossing term
in the last problem. The two-object example in part 1 rules out unrestricted
categorical positivity. No resolution of these broader questions is claimed.

**Sources and manuscript correspondence.**

- Ringel–Vossieck, *Hammocks*, Proc. London Math. Soc. (3) 54 (1987),
  216–246, [DOI](https://doi.org/10.1112/plms/s3-54.2.216).
  §1, Theorem 2 and Corollary 4: finite hammocks and poset representations,
  over any field. §7, pp. 234–235: subspace representations as modules
  with projective socle, boundary maps and the length lemma. §8,
  Proposition, p. 237: the length/width/thinness equivalence. §10,
  Lemma 1, p. 241: evaluation quotient for an arbitrary projective module.
  Checked in the existing local derivative and, for the equality theorem,
  against PDF page 22.
- Iyama, *The relationship between homological properties and representation
  theoretic realization of artin algebras*,
  [arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1), §1.3.
  Local source `references/items/arxiv/math0307392v1/source/TAU4new.tex`,
  lines 382–412: strict tau-sequences, quotient theorem, torsionfree-class
  examples, and the projective-category characterization. The precise
  inherited-sequence rule is Iyama, *Tau-categories II*, §1.4(2),(3),
  already checked in the manuscript's proof map.
- Gordon–Green, *Graded Artin Algebras*, J. Algebra 76 (1982), 111–137,
  [DOI](https://doi.org/10.1016/0021-8693(82)90240-X), Theorems 3.2, 4.1
  and 6.6: indecomposability, shifts and finite-interval module categories.
  These statements are also recalled explicitly in the next source,
  §1, pp. 139–140.
- Gordon–Green, *Representation theory of graded Artin algebras*, J.
  Algebra 76 (1982), 138–152,
  [DOI](https://doi.org/10.1016/0021-8693(82)90241-1).
  Proposition 1.1, pp. 139–140: finite type of finite intervals.
  Theorem 4.3, p. 150: every module over a graded finite-type Artin
  algebra is gradable. Checked in the existing local derivative and
  against PDF pages 3 and 13. These sources establish the general graded
  facts, not the new formulation (3) of their counting consequence.
- The elementary extensions in parts 3, 6, 8 and 9 are proved above.
  The specialized proofs and classical AR/biseriality inputs are in
  [SIMPLIFIED-PROOF.md](../SIMPLIFIED-PROOF.md) and the
  manuscript proof map.

## Canonical implications

The owner requested investigation of the general theories implicit in the
current proof, relaxing the earlier simplification-only scope for this
discussion. This does not authorize revision of the live manuscript or an
unbounded campaign on the open extensions.

The general almost split restriction, graded interval density and finite
almost split comparison, and the standalone poset magnitude theorem are
recorded in the claim catalog with status `proved/agent`. The graded
finiteness and gradability inputs are classical in the exact scope checked
above. Existing conjecture evidence statuses are unchanged. No computation
or data output was produced.
