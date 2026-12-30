# Bounded syzygies survive a finite-field reduction

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

This uses [the bounded index calculation](2026-12-27-082224-bounded-syzygies-over-finite-fields.md) and
a finite dynamics argument from the Gorenstein symmetry thread.

**Theorem.** Let A be a finite-dimensional algebra over a field k
and C a contravariantly finite resolving subcategory with basic
relative injective cogenerator T. Assume that A/rad A and the
semisimple quotient of End_A(T) are separable over k. If a special
precover of A/rad A has bounded syzygy dimensions, then

    |T| = s(A).

The separability condition holds over any perfect field and for
split input over any field. The proof preserves boundedness in
finite residues by replacing a tail term by a summand of a
filtration by a periodic module over the geometric residue field.
The syzygy orbit in the original field may be infinite. Only the
specialized category needs a bound, and that bound may change.

## A uniform return under filtrations

Take H the direct sum of the minimal C-precovers of the simple
modules, a summand of the given precover domain. Write

    X_n = Ωⁿ H,       dim X_n ≤ B

using minimal syzygies and an integer B≥1. If X_n vanishes the
hypothesis holds by a finite resolution, handled also by the
argument below with the zero module. We use geometric points over
an algebraic closure. Minimality of the chosen resolutions persists
under this extension since A/rad A is separable.

On modules of dimension at most B write R_b(X,Y) if Y is a
summand of a module filtered by at most b factors, each a direct
summand of X. The relation is constructible in the two module
varieties by choosing split summand presentations and matrices
for a filtration, then projecting. All sizes are bounded by bB.
This construction is uniform also in the algebra structure constants.
The composition of R_b with R_c implies R_{bc}. In fact enlarge
the factors that are summands of Y by adding split complements
until they equal the chosen filtered enlargement of Y, then
refine the filtration.

We claim

    R_B(X_n,X_m) holds whenever 0≤n≤m.                       (1)

The module X_{m−n} lies in C. Approximate it by lifting a
composition series by the simple precovers as in the
[finite certificate construction](2026-10-21-031616-finite-completeness-certificates.md).
The new precover splits, so X_{m−n} is a summand of a filtration
of length at most B by summands of H. Take the projective
horseshoe resolution along this filtration using minimal
resolutions on the factors. Its nth syzygy is filtered by the
nth syzygies of the factors, and contains Ωⁿ X_{m−n} as a
summand by minimality. This proves (1), with no dependence of
the number of factors on n.

There is an index N with

    R_{B²}(X_m,X_N) for every m≥0.                            (2)

Indeed the closures of the tails of the sequence of geometric
module points stabilize. Choose any irreducible component Z of
the stable closure. In every sufficiently late tail the points in
Z are dense in Z, by looking outside the other components. By
(1) the constructible relation R_B is dense on Z×Z. For a
fixed term in Z all later terms in Z are related to it in the
forward direction, then use density of the first coordinates.
Hence the relation contains a nonempty open of Z×Z. The projection
onto the second copy contains a nonempty open of Z, so we can
choose X_N there with the first-coordinate fiber containing a
nonempty open of Z. Consequently R_B(X_j,X_N) for arbitrarily
large j. Given m take j≥m and apply (1) and the composition
rule, proving (2).

In particular over an algebraically closed field the sequence
of subcategories add Filt(add X_m) stabilizes. This statement
concerns ordinary filtrations and summands, without adjoining
projectives.

## A finite path test

For a fixed A and a fixed parameter module Y of dimension at
most B over an algebraically closed field, consider the set D of
modules X of dimension at most B satisfying R_{B²}(X,Y).
Use the partial map sending X to one minimal syzygy, undefined
if X is outside D or the result leaves D. This map can be made
piecewise regular on finitely many locally closed pieces. Indeed
fix splitting data for the semisimple quotient, a basis of the
radical and primitive idempotents lifting matrix idempotents.
In each primitive top component select a basis by the first
successful minors among images of the idempotent applied to
the standard basis. These same vectors lift to the module and
define a projective cover. Select a basis of its kernel by
row reduction and write the actions in that basis. All choices
are piecewise rational in the input matrices. Membership in D
and all intermediate tests use finitely many constructible
conditions. For fixed dim A and B these give finitely many
finite-type families over the integers, allowing the splitting
data and Y as parameters and all possible block sizes. The
isomorphism class of the result is independent of the choices.

Use the parameter dynamics in §§1–2 of
[the independent pencil rank argument](../../gorenstein-symmetry-counterexample/notes/2026-12-16-193021-independent-pencil-ranks-force-periodic-lifts-over-finite-fields.md),
Gorenstein symmetry claim 336, proved/agent. Only the general
partial-map argument there is needed. For completeness its
relevant implications are as follows.

* For these fixed size bounds there is a uniform finite integer l
  such that over the algebraic closure of any finite field a
  trajectory of l steps implies the existence of a periodic
  point in D. The periodic point need not lie on the trajectory.
* In fact start with the finite disjoint union of ambient affine
  spaces and repeatedly take the closure of the image of the
  previous closed set intersected with the partial domain.
  The descending chain stabilizes uniformly in a finite-type
  family. On each irreducible parameter piece the finite
  elimination computation through stabilization over the generic
  field works on a dense open after retaining the finitely many
  nonzero pivots and leading coefficients. A Noetherian induction
  on the complementary closed subset gives a common bound.
  Constructible pieces can be expressed by equations and inverse
  variables for inequations. Closures of projected images use
  elimination, and equality of consecutive closed sets can be
  checked by the Nullstellensatz with inverse variables.
* A trajectory through stabilization gives a nonempty stable
  closed set. Its top-dimensional components are permuted
  dominantly on dense opens by the partial map. Indeed every
  component of largest dimension must receive a dominant piece
  of that dimension, and every source has at most one dense
  piece of the partition. Take a cycle and restrict the return
  map to a dense open on which all steps are defined. All data
  are defined over some finite field. The graph of the return
  map over the open is irreducible with both projections
  dominant and the first quasi-finite. The dense-correspondence
  corollary of the Hrushovski–Lang–Weil theorem, as given by
  [Shuddhodan and Varshavsky](https://arxiv.org/abs/2106.10682v1),
  local arxiv-source.tex lines 462–465, yields a point whose
  image under the return map is a positive Frobenius iterate.
  Iterating under this same Frobenius stays in the open, and
  the point has finite Frobenius orbit. This gives the asserted
  periodic point.

In particular, a path of length l with Y=X_N in the geometric
residue suffices for boundedness of the specialized X_N. A
periodic module X in D has bounded syzygies, so the same holds
for any summand of a finite filtration by summands of X, by
projective horseshoes. No membership of this X in the specialized
left class is required.

## Spreading the finite path

Suppose the two counts differ. Apply the
[separable finite-field reduction](2026-10-21-032103-separable-finite-field-reduction.md),
resolving PIC claim 30, proved/agent, using H as the filtration
generator in the finite certificate. We include the following
extra finite data in its model before selecting the detecting
Frobenius class.

1. Include the minimal projective sequences of H through index
   N+l, with projective summand witnesses, vector-space splitting
   matrices and the inclusions of each syzygy in the radical of
   the preceding projective. The latter use just finitely many
   products by basis elements of rad A. They preserve minimality
   since that radical specializes to the radical in every field
   fiber of the model.
2. Include the geometric conditions R_{B²}(X_j,X_N) for
   N≤j≤N+l. These hold by (2) and are all constructible
   conditions by the matrix descriptions. Their truth over the
   geometric generic point gives their truth over every geometric
   fiber after shrinking the model. Explicitly the image of a
   finite-type witness space contains the generic point, hence
   contains a dense open. This does not require the witnesses
   themselves to be rational over the coefficient field.

The reduction permits arbitrary finite extra coefficients in
the original field and further localization of the normal
coefficient ring before applying the Frobenius existence theorem.
Thus there is still a finite-field fiber with a nonzero count
defect. Its category is generated under extensions and summands
by the specialized H. In its geometric fiber the specialized
X_N,…,X_{N+l} give the path just required. Choices in the
piecewise map may give different bases, which do not affect
membership in D or the isomorphism classes of successive
syzygies. Hence X_N and therefore H have bounded syzygies in
the geometric fiber. They have bounded syzygies already over
the original finite residue field since that field is perfect
and scalar extension preserves minimality.

Every object of the finite-field left class consequently has
bounded syzygies, contradicting [the finite-field theorem](2026-12-27-082224-bounded-syzygies-over-finite-fields.md).
This completes the proof.

## Periodic generators

In particular the theorem applies if a finite list of modules
with eventually periodic syzygies generates C under extensions
and summands. Projective horseshoes bound the syzygies of each
object separately, allowing different periods and projective
summands.
