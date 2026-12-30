# An injective epimorphism to a simple algebra from operators on long labels

Date: 2026-12-12T21:35:39+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

## The result

Work over an algebraically closed field k. If Démonet fails, take
the [minimum-rank model](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)
(B,K), also minimizing the dimension of basic B, of rank n. Take
a non-functorially finite torsion pair (t,f) with t⊂K and a nonzero
weak separator θ, strict by minimality. Modules are left modules
and D is k-duality. Call t-relative simples positive labels and
f-relative simples negative labels, as in the
[dichotomy](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md).
Write |W| for dimension over k.

There is an injective ring epimorphism

    B → F

to a simple infinite-dimensional algebra F which is an increasing
union of finite-dimensional subalgebras. It induces an isomorphism
on projective K₀. All left F-modules restrict into

    𝒳 = t^⊥ ∩ {}^⊥f

in B-Mod. There is an analogous statement on the other side.
For a fixed finite stage all sufficiently long labels admit a unique
action of that stage. Each of those actions is faithful. Conversely
all stage simples restrict to labels, and their minimum dimension
tends to infinity.

No hypothesis of escape for the original interval algebras is used.
In particular this construction recovers the state simplex, the
one-sided module tests and the paired flat simples unconditionally,
as detailed below. We distinguish F from the direct limit R of the
original intervals. The proof here establishes neither equality of
the restriction image with 𝒳 nor vanishing of first Tor.

## Inputs on the labels

A positive label is a nonzero member of t all of whose proper
submodules are in f. A negative label satisfies the dual properties.
We use the following facts from the beginning of the dichotomy
proof and the minimum-rank theorem.

* Both signs occur in arbitrarily large dimensions. The values
  θ[W] tend to zero without normalization on growing labels.
  All sufficiently long labels lie in K. There are only finitely
  many possible ordinary dimension vectors at bounded length.
* Each fixed negative label embeds into every sufficiently long
  label, and each fixed positive label is a quotient of every
  sufficiently long label. The exterior case is included by
  the embedding argument of the dichotomy. Every sufficiently
  long label is faithful over B. Indeed the union of a growing
  chain of negative labels in K is faithful by quotient minimality.
  A finite member is already faithful by finite dimension of B,
  and one applies the embedding assertion.
* All integral weights in an open cone about θ are covered by
  the two-term silting fan of B.

The classes of **every tail** of the labels generate the integral
composition lattice. Fix a length threshold. For any shorter positive
label P choose a surjection onto P from a longer positive label
in the tail. Its kernel belongs to f, and hence is filtered by
negative labels. The absolute θ-value of each of these factors is
strictly smaller than θ[P], since the weight of the source is
strictly positive. Use the dual argument for a shorter negative.
Induct on the finitely many absolute weights at lengths below
the threshold. This gives all the ordinary simples. It is a version
of the [integral generation argument](2026-12-12-182730-integral-filtrations-at-a-cutoff-and-changes-of-a-quadrilateral.md)
using only tail labels at the end.

## Algebras of operators on the labels

Use the product of Endₖ(W) over isomorphism representatives of
the labels in K, modulo families zero on all sufficiently long
labels. Call its elements germs. The given actions embed B in
this algebra. A **stage** will mean a finite-dimensional unital
subalgebra A containing B with the two properties

    A/B ∈ t,              D(A/B) ∈ f,                              (1)

the first on the left and the second obtained from the right
action. B itself is a stage. A stage acts on all sufficiently long
labels, since one can impose the multiplication table of a finite
basis and its prescribed B-action simultaneously outside a bounded
set of lengths.

The following finite tests apply just as for the
[relative bimodule](2026-12-07-055502-the-relative-bimodule-of-an-interval-algebra.md).
In any finite A-module a B-submodule in t is A-stable, and a
B-quotient in f is an A-quotient. For instance (A/B)⊗_B U=0
for U∈t, so the inclusion of such a U factors through its
surjective unit to induction. Moreover the defect of A-linearity
of a B-map Y→Z of A-modules factors as a B-map

    (A/B)⊗_B Y → Z.

This vanishes for Y∈t or Z∈f. It also vanishes if Y is any
sufficiently long label, by Hom_B(Y,D(A/B))=0. Indeed a nonzero
map from a negative label into a fixed member of f must be monic.
Dually it vanishes for Z any sufficiently long label. In particular
all possible lifts of a label are unique.

These tests imply all of the following.

1. The restricted pair on mod A is a torsion pair. The B-torsion
   radical gives the required exact sequence. Its relative simples
   are precisely those modules restricting to B-labels, by applying
   the same test to a t-submodule or an f-quotient. In particular
   all A-simples restrict to labels.
2. Every sufficiently long label is faithful over A. Choose finitely
   many witnesses among the labels on which the action is defined,
   all beyond the thresholds for the map tests, with intersection of
   their annihilators zero. This is possible by finite dimension and
   the definition of germs. Each negative witness embeds into each
   sufficiently long label, and each positive one is a quotient.
   The embeddings and surjections are A-linear by the tests. Thus
   every annihilator on the tail is zero.
3. The left module A belongs to f, by embedding it into copies of
   a faithful negative label by evaluation at a basis. Dually
   D(A_B)∈t using a faithful positive label.

For the sum of two stages, multiplication of their elements modulo
the sum factors through the tensor over B of their quotients by B.
This tensor is zero by (1) and Hom_B(t,f)=0. Thus the sum is a
subalgebra and is again a stage by quotient closure on each side
of (1).

## Rank and coverage at a finite stage

All stages A have rank n, and restriction on the composition
lattices is an integral isomorphism. Surjectivity follows from
the tail generation result. For the opposite rank inequality take
a full chamber of B sufficiently near θ and let P be the two-term
silting for an integral interior point. The finite modules A/B
and D(A_B) are in the chamber torsion class, by strict positivity
on their nonzero quotients. Then A⊗_B P is silting. Indeed

    Hom(P,((A/B)⊗_B P)[1]) = 0

in the derived category of B by the terms in degrees −1,0,
the vanishing Hom(P,(A/B)[1])=0 and the amplitude of P.
Consequently the tensor triangle from B→A and adjunction give
the presilting assertion. The thick generation by P carries to
generation by its extension. The number of nonisomorphic summands
cannot increase. This proves the rank bound. Duality with simple
classes now gives the projective lattice isomorphism as well.

Write M for the matrix with the simple restriction vectors as
columns. In the projective coordinates of A the new weight
corresponding to x is Mᵀx. The preceding presilting argument applies
also at any covered integral x sufficiently near θ in direction,
using positivity on the same finite tests. Thus integral coverage
holds on a neighborhood of Mᵀθ in direction. This is a strict
separator for the restricted pair. The pair is not functorially
finite, since a finitely generated torsion class has bounded
positive label sizes. Indeed a generator maps nontrivially to each,
hence surjectively. We have arbitrarily long positive labels over A.

Let L have entries dim e_a A e_c using the primitive idempotents
of B. We will need

    θᵀ L θ > 0.                                                   (2)

This is the [quadratic form test](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md#strict-positivity-at-each-finite-image)
applied to the present situation. For each nonzero integral x
sufficiently near θ in direction extend its presilting to A as
above. The differential is injective by dualizing and using the
torsion class test on D(A_B). Its class is nonzero by the lattice
isomorphism. Its Euler self-pairing xᵀLx is therefore the dimension
of its endomorphism algebra, a positive integer. Thus the quadratic
form is nonnegative near θ. A zero there would be a critical
point, hence in the rational kernel of L+Lᵀ. Nonzero rational
vectors arbitrarily close to θ in that kernel would contradict the
integral bound.

## Every stage extends properly

Apply the [interval construction](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)
over A, with the restricted pair. In the original weight coordinates
take full chambers with interior points g,h arbitrarily close to θ,
respectively strictly below and above it coordinatewise. The actual
A-weights are Mᵀg,Mᵀh. Local integral coverage and interior
perturbation give these chambers. They are ordered and enclose the
cut by the numerical tests. Write L₀,V₀ for the endpoint torsion
classes in mod A. The regular and dual regular sign tests above
give classicality, by the same two-term injectivity test and its
opposite. These intervals are faithful. Every sufficiently long
label belongs to H=V₀∩L₀^⊥ since L₀ has a finite generator and
V₀^⊥ a finite cogenerator, and each such label is faithful over A.

Let S be the algebra of natural operators on H. Thus A⊆S and

    S/A ∈ L₀,               D(S/A) ∈ V₀^⊥.                         (3)

The interval formula holds also with the vertex idempotents
e_a of B viewed in A, by additivity on projectives or Morita
equivalence to basic A. In particular the shifted Hom from the lower
to the upper presilting over A, extended by homogeneity, equals

    −gᵀ L_S h,                (L_S)_ac = dim e_a S e_c.

If S=A for arbitrarily close such endpoints this quantity tends
to −θᵀLθ<0, impossible. Hence S strictly contains A for all
sufficiently close endpoints.

Restrict these natural operators to the sufficiently long labels
in H and pass to germs. The resulting finite algebra A' contains
A, and satisfies (1) by (3), first for A'/A and then by extensions.
In fact A' strictly contains A. Otherwise the map S→A' is a
retraction S→A and its kernel is isomorphic as a left A-module
to S/A∈L₀. But S belongs on the left to L₀^⊥ by the interval theorem.
The kernel would be zero, contrary to S≠A.

This construction allows a kernel at every enlargement. The old
stage embeds in the new one because it was already represented
faithfully on the tail.

## A nilpotence bound in the stationary case

Take a strictly increasing sequence of stages starting with B.
Write C for its union. We claim the minimum simple dimension tends
to infinity.

First, if this fails, all the simples stabilize on a tail. Use the
argument of the [dichotomy](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md#one-bounded-simple-forces-all-simples-to-be-bounded),
as follows. For a sign with a cofinal bounded dimension take the least
such d and discard stages where smaller simples of that sign still
occur. On restriction of a d-dimensional simple of that sign to
an earlier stage it has a simple quotient of positive sign if
positive, or a simple submodule of negative sign if negative.
Hence it stays simple. On a subsequence we can fix its B-isotype.
All other simples of the same sign are then bounded by the fixed-label
maps, which are linear over the stage algebra by the source or target
test.

At each of these stages there is a nonsplit extension of a positive
simple by a negative one. Take a faithful negative label, which has
no positive simple submodule and has every simple as a composition
factor by faithfulness. Both signs occur, by the existence of modules
of both signs and taking a simple quotient or submodule. Choose a
shortest submodule having a positive composition factor. A length-two
quotient obtained by two successive maximal submodules gives the
asserted extension, nonsplit by minimality. Its middle is a B-label
by the t-submodule and f-quotient tests, since the only proper nonzero
submodule is the negative end over the stage algebra. The other
endpoint must therefore be bounded too. Otherwise its θ-value and
that of the middle would tend to zero, whereas the bounded endpoint
has absolute weight bounded below. Repeat the same-sign argument.
Now the sum of the simple dimensions is bounded cofinally, and it
is nondecreasing by nonnegative unimodularity. Equality requires
permutation transition matrices, proving stabilization.

Suppose then the simples have stabilized from stage A onward. Write
J=rad C and j=rad A. The semisimple quotients from that stage agree
and the union of radicals is a locally nilpotent ideal, hence is J.
Thus J/j≅C/A as A-bimodules. By (1) the tensor of C/A with itself
over B vanishes, by filtered colimits on both sides. Multiplication
of elements of J modulo jJ+Jj therefore gives

    J² = jJ + Jj.                                                  (4)

In particular J is nilpotent. For clarity we give the bound. Put
r₁=2, r_{d+1}=3r_d+2. Then

    J^{r_d} ⊆ C j^d C.

For d=1 use (4) to get J²⊆CjC. Given the
inclusion at d, use three copies separated by one J each. This gives

    J^{3r_d+2} ⊆ C j^d J j^d J j^d C
                 ⊆ C j^d J² j^d C
                 ⊆ C j^{d+1} C

by (4). Now use nilpotence of j.

But C has **no** nonzero x with xC finite-dimensional. Suppose it
did and take a stage A_i containing xC. Choose A_j strictly larger.
The left module A_j/A_i is nonzero in t by (1). Also the weights
θ[A_i] increase to a finite limit since A_i∈f, so

    0 < θ[A_j/A_i] ≤ sup_l θ[A_l] − θ[A_i] → 0

uniformly over j>i. A minimal nonzero t-submodule W of this
quotient is a positive label, and θ[W]≤θ[A_j/A_i] by quotient
closure. Its dimension therefore tends to infinity with i. It is
stable under the A_i-action by the submodule test. For any one
fixed earlier stage containing x, its action on W is the unique lift,
hence faithful for i large. Yet x kills the entire quotient, a
contradiction. This argument only uses strict growth and does not
require stabilization.

If J were zero, C would already be finite in the stationary case.
Otherwise any nonzero x in the last nonzero power of J has xC
finite-dimensional since C/J is finite-dimensional. This contradicts
the preceding paragraph and proves escape.

## The simple epimorphic target

For a fixed stage A, every sufficiently late stage simple W has
its faithful A-action, by escape and uniqueness on labels. Hence
each nonzero x∈A generates the unit ideal at a sufficiently late
stage. Indeed the ideal acts nontrivially on every simple there.
Thus C is simple. It has no nonzero finite-dimensional module since
it is infinite-dimensional.

Every finite member of t has zero Hom to each sufficiently long
label, and every finite member of f receives zero Hom from each
sufficiently long label. Apply this to the late stage simples and
then their extensions. Arbitrary modules over that stage are unions
of finite submodules. Thus every C-module belongs to 𝒳 on restriction
to B. In particular every B-map between C-modules is C-linear, since
its defect of linearity at each stage factors through a module
generated by copies of that stage modulo B, which is in t.
This proves ring epimorphy. On the opposite side use D f and D t.
The K₀ assertion follows by filtered colimits.

There is a canonical choice of C. In fact every stage is already
contained in C. The sum of C and any further stage in the germ
algebra is an algebra by the finite sum argument. Its quotient by
C is a left C-module and is in t as a B-module, being a quotient
of the further stage modulo B. This is zero by the preceding
restriction test. Thus C is the union of all stages, denoted F.

The original interval limit R maps to F over B, by restricting each
original interval to sufficiently long labels. Its image is the union
of an increasing sequence of stages. If infinite it equals F by
the same argument. In the original stationary case its image is
finite, since (4) and the nilpotence bound apply to R itself with
A the image of an original stabilized stage. An infinite image would
be a simple infinite-dimensional quotient of an algebra with
nilpotent radical and finite semisimple quotient. In the original
escape case the map is onto because the source has no nonzero
finite-dimensional modules, and identifies F with R/rad R by the
simple quotient assertion of the [state theorem](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md).


## Consequences

Here are the precise uses of the simple target in several earlier
arguments. They apply to F even if the original limit is stationary.

* The normalized state space of the ordered projective K₀ of F is
  the simplex J given by the intersection of the closures of the
  dimension-normalized composition vectors from t and f. Its
  linear span meets ℚⁿ only in zero. Integral weights have dense
  evaluations on its list of vertices. In fact the normalized
  stage simplexes are nested by the integral restriction maps.
  Every limit on long labels belongs to J and J is the closed
  convex hull of those limits, by the
  [filtration proof](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md#the-limiting-weights-without-absorption).
  Each stage simplex contains the limits by the tail actions.
  Conversely every point in the intersection is a convex combination
  of limits, by escape and passage to a convergent subsequence of
  all n vertices and coefficients. Incidence from a fixed stage
  is strictly positive eventually, by faithfulness. The
  [ordered group argument](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md#normalized-vectors-and-projective-order)
  now gives all the assertions, with the positive cone consisting
  of zero and the weights strictly positive on J.
* Every nonzero F-module Y has all the vectors from f as finite
  submodule vectors and all those of t as finite quotient vectors.
  Indeed the top and socle at any fixed stage have the same
  infinite dimension as Y. For any given negative label and
  positive label all sufficiently late simples contain the first
  and map onto the second, respectively. Hence one gets both
  tests with multiplicity dim Y, and can use the
  [one-sided argument](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md#all-modules-see-the-same-relative-simples)
  including arbitrary labels outside K. For descent of presentations,
  F⊗_B A≅F by multiplication for every stage, since F⊗_B(A/B)=0
  by the right perpendicular condition, and likewise A⊗_B F≅F.
  Consequently dim Hom_F(L,Y)=dim Y for every nonzero finitely
  presented L, also on the right. Each such L is a generator with
  a nonzero finite projective summand. The diagonal F is finitely
  presented over Fᵉ with zero Hom to Fᵉ, by the
  [same ideal and epimorphism tests](2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md#the-diagonal-and-the-limit-of-the-one-sided-argument).
* With gl.dim B≤d, d≥1, the [top Tor dichotomy](2026-12-12-064902-top-tor-over-the-source-of-a-strict-cut.md)
  applies to right and left F-modules, including the natural
  splitting there. Indeed the upper vanishing uses only the
  perpendicular conditions on arbitrary modules. The nonvanishing
  and dimension bound use the multiplicities above, and the
  splitting uses simplicity and center k. The strictly copositive
  Euler form argument when d=2 involves only B and the labels.
* Use the stages here in place of the C_i in the
  [paired flat module argument](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md).
  The finite actions on the tail, fullness of each nonzero stage
  element in F and countable dimension of F are already available.
  Each embedding into F of a negative label admitting a stage
  action is linear over that stage by the defect test, and likewise
  for the right embedding dual to a positive label. The one-sided
  tests give those embeddings. This supplies exactly the inputs
  to the incidence, idempotent compression and pairing proofs.
  In particular one gets simple flat modules on opposite sides
  with tensor k even with the prescribed lists of finite labels,
  and the linear multiplicities for the prescribed composites.

## Canonical implications

A counterexample gives a simple locally finite epimorphic target
in all ranks, independently of the escape question of Claim 94.
Claim 87 holds with this choice of F. Claims about the original
ring R involving its full restriction image or first Tor still
use the escape hypothesis of Claim 71.
