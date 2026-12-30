Date: 2026-09-19T16:56:52+09:00
Agent: Codex (GPT-6)

# Direct homogeneous transfer and certificates for the exceptional calculations

The owner requested exploration of two ways to make the multiplicative-basis
proof shorter and more accessible: conceptual arguments with less case analysis,
and a computer-assisted proof with a small human argument. This note gives one
direct replacement for the local covering argument and a completed certificate
package for the exceptional return calculations. It does not claim a shorter
global normalization proof or a completely case-free proof. The live manuscript
has not been changed in this investigation.

The mathematical starting point is finite-dimensional algebras, finite
representation type, graded morphisms, induction and restriction of modules,
and the manuscript's reduction of mesh corrections to traces. Modules are
right modules; paths and categorical morphisms compose from left to right.
The transfer lemma works over any field. The application to the manuscript
uses its algebraically closed ground field.

The later [finite-projection proof](2026-09-20-071836-scalar-normalization-without-covering-density.md)
extends Section 1 to arbitrary group gradings and applies it to finite
parts of the universal projective cover. Together with selected
evaluations, this removes the need for the covering-module classification
retained in the original application below.

## 1. A direct replacement for local finite covers

**Proposition (proved/agent).** Let A be a finite-dimensional k-category of
finite representation type, graded by an abelian group Γ, with identities
in degree zero. Choose a finite set of labels i, an object x_i of A for each
label, and an element γ_i of Γ. Define the category H by

    H(i,j) = A(x_i,x_j)_(γ_j − γ_i).

Then H is of finite representation type. The x_i and the γ_i may repeat.
No positivity assumption, finiteness of Γ, or gradability of A-modules is
required.

**Proof.** Let B have the same labels and B(i,j)=A(x_i,x_j), without taking
homogeneous parts. Repeated labels give isomorphic objects, so B is Morita
equivalent to the full subcategory on the distinct x_i. That full subcategory
has finite representation type: for the corresponding idempotent e and a
right eAe-module N, restriction of N⊗_(eAe)eA to eAe is N. Decomposing the
induced A-module shows that every indecomposable N is a summand of the
restriction of one of finitely many indecomposable A-modules.

Projection onto the indicated homogeneous part defines π:B→H. This is an
H-bimodule map and π is the identity on H. Indeed, for homogeneous
p∈H(i,u), q∈H(v,j), and b∈B(u,v), the component of pbq in degree γ_j−γ_i
is p times the component of b in degree γ_v−γ_u times q. Thus

    π(pbq) = p π(b) q.

For every right H-module M the maps H→B→H give split maps

    M → Res_H(M⊗_H B) → M.

Decompose M⊗_H B over the finite list of indecomposable B-modules. If M is
indecomposable, Krull–Schmidt makes it a summand of the restriction of one
member of that list. Each restriction has finitely many indecomposable
summands. This proves the proposition. ∎

This is the homogeneous specialization of the manuscript's elementary
representation-transfer lemma. Its value here is that the required splitting
is automatic and has a one-line formula.

### Application to the local ray arguments

Let A_0=kP be the already normalized projective companion. Let L be its
integral weight lattice, and let ℓ(r)∈L be the weight of a ray r. The
categorical positive degree is the evaluation of ℓ(r) at the categorical
grading. Distinct rays in a fixed Hom have distinct categorical degrees,
and hence distinct L-weights. For the finite labelled points (x_i,w_i)
actually used in a diagram, take directly

    H(i,j) = span_k{r:x_i→x_j : ℓ(r)=w_j−w_i}.

The proposition proves finite representation type. After merging repeated
pairs (x_i,w_i), the category is thin and directed: each Hom has dimension
at most one, and every nonidentity morphism strictly increases the
categorical degree of its label.

The faithful quotient of a projective H(i,−), on its support, is an incidence
algebra. Every surviving morphism acts nontrivially between one-dimensional
spaces; the action makes its coefficients one, and composition gives the
poset relation. It is representation-finite as a quotient of H. Thus the
existing crown and star exclusions apply verbatim. For a diagram with a
further bimodule retraction, compose that retraction with π to transfer
directly to the labelled full subcategory of A_0.

This replaces the construction in
local-ray-geometry.tex:
choosing a generic positive integer weight, avoiding finitely many rational
hyperplanes, choosing a sufficiently large cyclic modulus, excluding
wraparound, and proving finite representation type through graded lifts of
all indecomposables. All prescribed full-weight equalities and inequalities
are retained exactly. The integer-weight lifting theorem has other uses;
this removes its use at this local interface, not the theorem itself.

The same construction supplies the finite labelled configurations in
local-ray-restrictions.tex.
It does not prove their individual factorization retractions or replace the
local forbidden configurations. Those arguments still have to be checked.
It also does not replace the universal mesh-walk construction or the
identification of its indecomposable modules in scalar normalization.

## 2. What the older contour proof can replace

The older paper's
Section 8
proves exactness of abelian-group-valued contour functions by direct
zigzag, crown and maximal-ray quotient induction. Its Theorem 8.5 assumes
that P=ray B is mild and B is representation-finite. It can normalize the
scalar multiplication in A_0 without the universal cover: proportional
homogeneous ray products already detect zero products, and their ratios
define the requisite contour function.

Mildness must not be silently assumed. One can induct on dimension within
the class of representation-finite algebras supplied with proportional ray
bases whose nonzero products follow the ray category. A ray ideal spans an
actual algebra ideal. Every proper such quotient remains representation-finite
and retains this kind of basis. The induction normalizes that quotient, so
every proper ray quotient has representation-finite linearization, which is
the required mildness. This uses the old contour argument, not its earlier
zero-product normalization argument.

There is also an integral consequence useful for the current paper. Let E
be the free abelian group on the ordinary arrows of P, and let R⊆E be
generated by [p]−[q] for paths with the same nonzero ray, where [p] is the
sum of the arrows occurring in p, with multiplicity. The R-valued contour
function

    c(p,q) = [p]−[q]

satisfies the cocycle and context identities. Universal contour exactness
gives arrow values in R, hence a homomorphism φ:E→R with
φ([p]−[q])=[p]−[q]. Therefore φ restricts to the identity of R, and E/R
is free abelian. Eliminating decomposable ray generators identifies E/R
with the coefficient group W(P) defined by all nonzero ray products.

Consequently the old contour route can supply both scalar normalization
and this integral freeness input. Freeness of W(P) alone is not a proof
of contour exactness or scalar normalization; the implication just proved
uses exactness with the coefficient group R.

This is a viable alternative architecture, but not the short direct
argument sought by the owner. Its proof imports a substantial induction on
essential contours, including several terminal configurations. Replacing
the current global covering argument with it would trade one substantial
piece of mathematics for another. No reduction of that induction to a
shorter conceptual lemma has been established here. Calculating only a
rational tangent space would also lose the integral and global information
needed for the present argument.

## 3. A finite certificate that replaces the exceptional word calculations

The completed
[computation record](../../../results/multiplicative-basis-conceptual-proof/exceptional-trace-certificate-2026-09-19.md)
and [verifier](../../../experiments/multiplicative-basis-conceptual-proof/exceptional_trace_certificate/check.py)
give an alternative to the exceptional cyclic-word reductions in both
characteristic branches. QPA discovers rewriting rules over the rational
numbers. A separate verification path uses only integer arithmetic and
does not import QPA.

For m=3,4,5, put

    R_m = Z⟨x,y⟩/(x^m, y^3, (x+y)^2).

Here x and y are returns along two arms of E6, E7 or E8. Word degree one
means path degree two. Let T_m be the additive quotient of R_m by ordinary
commutators and all positive arm powers x^q, y^q, (x+y)^q. For R_3 also
let θ exchange x and y, and define T_θ as the quotient by uv−vθ(u) and
the positive powers of the fixed arm x+y. These are additive quotients,
not quotients by the ideals generated by the commutators.

The following exact scope is **verified-computationally**. R_3, R_4 and R_5
are free abelian, of ranks 12, 24 and 60, and their top word degrees are
5, 8 and 14. Every unlisted positive trace degree is zero.

| Quotient | Word degrees and groups |
|---|---|
| T_3 | 2: Z/2; 3: Z/3 |
| T_4 | 2: Z/2; 3: Z/3; 4: Z/2; 8: Z/2 |
| T_5 | 2: Z/2; 3: Z/3; 4: Z/2; 5: Z/5; 8: Z/2; 9: Z/3; 14: Z/2 |
| T_θ | 1: Z/2; 2: Z/4; 5: Z/2 |

The certificate records an explicit word generating each cyclic summand.
The reflected degree-two Z/4 illustrates why a calculation only over F_2
would not be enough for the integral argument. Its period is excluded
below; it is not a residual order-four correction in the theorem.

### Why this is exhaustive

The verifier checks the following assertions rather than trusting QPA's
output as an integral computation.

1. Each monic rewriting rule belongs to the original ideal over Z. The
   certificate reduces it to zero using contextual original relations and
   only unit pivots. Conversely every original relation reduces to zero.
2. Rewriting decreases degree-lexicographic order, with x<y. All intersecting
   pairs of leading-word occurrences, including inclusions and self-overlaps,
   have equal reduced results. Disjoint reductions commute. Termination and
   these checks prove confluence by induction on the largest differing word.
   The irreducible words therefore form an integral basis.
3. The finite normal-word list contains the empty word, is irreducible, and
   contains wa whenever w is in the list, a is x or y, and wa is irreducible.
   Induction on word length proves that the list is exhaustive. The top
   degree is a conclusion of this check, not a sampling cutoff.
4. In each degree through that top, ordinary traces are presented by cyclic
   binary words. Words containing a cyclic x^m or y^3, and pure arm powers,
   vanish. The remaining rows are the cyclic images of (x+y)^2w for every
   word w of the necessary length. These include every contextual relation:
   cyclic rotation changes p r q into r q p. The powers (x+y)^q with q≥2
   already vanish in R_m, and the degree-one power is killed by x,y.
5. For the reflected trace, generator cuts xw−wy and yw−wx, for every
   normal word w, generate all twisted commutators. For example, the cut
   for ab follows by adding the cuts for a against bv and b against
   vθ(a); induction handles arbitrary a,b. The only additional fixed-arm
   row is x+y in degree one.
6. Integer unit elimination reduces each trace presentation to singleton
   rows. Taking the gcd in each remaining column gives its cyclic order.
   No nonunit is divided out. The verification also identifies the word
   surviving in that column as a generator.

These checks use finite lists, but certify the full presented algebras and
all their positive trace degrees. Base change to any commutative coefficient
ring follows by tensoring the integral presentations.

### From the certificate to all exceptional periods

The human argument retained from
Appendix A
is the peak/arm reduction, the surjection from the appropriate twisted trace
onto mesh corrections, and the sheet condition. A rooted model with period
s and diagram action ρ can have a correction of path degree d=2j≥3 only if

    s divides j−1, and the trace twist is ρ^((1−j)/s).

Thus the integral table bounds the actual correction modules from above;
it does not assert that each listed trace generator survives in them.

Two small graph certificates handle the representation-finite restriction.
For adjacency matrix M put U_0=I, U_1=M and
U_(n+1)=M U_n−U_(n−1). The verifier checks U_0,…,U_4≥0 and U_4=I for D4,
and U_0,…,U_16≥0 and U_16=I for E7. The elementary first-arrow presentation
in Appendix A proves that nonnegativity through N implies the path-dimension
matrix in degree N is at least U_N. Hence every vertex has a nonzero return
of degree four in D4 and sixteen in E7, over every field. The existing
deletion-quotient brick argument then applies.

For trivial diagram action, the odd-primary trace degrees are j=3,5,9.
Their possible periods divide 2,4,8, respectively. D4 deletion excludes
periods one and two. In E8, deletion to E7 excludes periods four and eight,
because its degree-sixteen return advances the sheet by eight. This kills
all odd-primary possibilities. For reflected E6, the ordinary degree j=3
requires an even twist, so only s=1 survives the sheet test; D4 deletion
excludes it too.

The remaining two-primary degrees for trivial action are j=2,4,8,14.
Their periods divide 1,3,7,13. Period one is excluded, leaving periods
3,7,13 where the corresponding tree permits that degree. In reflected E6,
the positive twisted degrees relevant to corrections are j=2,5. The former
requires s=1 and is excluded: a degree-four return advances the sheet by
two and the square of the reflection is the identity. The latter requires
s|4 with 4/s odd, hence s=4.

The resulting complete exceptional upper bound is therefore

| Tree and action | Period s | Path degree d |
|---|---|---|
| E6, reflection | 4 | 10 |
| E7, identity | 3 or 7 | 8 or 16, respectively |
| E8, identity | 3, 7 or 13 | 8, 16 or 28, respectively |

For each fixed component there is at most one correction degree and at
most one generator. Its integral upper presentation is killed by two.
All exceptional corrections vanish away from characteristic two. This
recovers the exceptional upper bounds and their integral exponent-two
input without the long exceptional word inductions. The reductions from
actual mesh components, including integral scalar gauges, remain human
proof obligations already supplied by the manuscript. No exact occurrence
classification is claimed.

## 4. Which route actually shortens the proof

The direct homogeneous transfer lemma is a definite conceptual saving.
It removes an auxiliary construction and its module-lifting proof, while
retaining the elementary module families that make the exclusions intelligible.

The certificate package is a definite alternative for the exceptional
arithmetic: one common presentation, one table, and a transparent verification
argument replace separate E6/E7/E8 calculations in two characteristic
branches. The unbounded A and D families should retain their uniform symbolic
proofs; a finite sample of ranks could not replace them. Likewise the
unbounded local ray configurations require their general reduction before
any remaining finite checks can be delegated.

A practical shorter architecture combines these two changes and keeps the
current global scalar argument. If complete avoidance of covering were the
primary aim, the older contour induction supplies a route, but no overall
gain in accessibility or length has been established. A substantially
case-free global proof remains open within this investigation. The useful
next comparison is an actual rewritten local section and exceptional appendix,
with their dependence on the retained theory made explicit, rather than
another formal reformulation of the normalization obstruction.

## Canonical implications

The homogeneous transfer proposition is an independently reusable
proved/agent claim. The exceptional certificates have the exact finite
scope stated above; their application to all exceptional periods also uses
the explicit human reduction. Neither changes the evidence status of the
full multiplicative-basis theorem.

The latest owner request authorizes this computational simplification route,
superseding the earlier no-computation boundary for this investigation.
The separate no-gap program is unaffected. This checkpoint records the
replacement arguments and code; it does not report a revised manuscript or
a fresh independent proof audit.
