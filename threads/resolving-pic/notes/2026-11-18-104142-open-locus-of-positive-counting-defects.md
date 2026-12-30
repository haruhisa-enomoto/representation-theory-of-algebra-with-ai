# Large core counts form an open locus of algebra laws

Date: 2026-11-18T10:41:42+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Let X be a finite-type complex scheme with a finite locally free algebra
Λ equipped with a surjection to the split algebra O_X^p with nilpotent
kernel. For a scheme point x test the fiber over an algebraic closure of
its residue field. For any integer b, the set U_b of points whose geometric
fiber admits a finite complete hereditary pair with at least b core
summands is Zariski open. This concerns existence of a pair, allowing a
different pair at each point.

## Certificate loci

For fixed sizes of all modules, matrices and filtrations, the finite
certificate of claim 29 is a constructible condition on finitely many
coordinates. Work on opens trivializing Λ. Module structures, retracts
and filtration sequences are given by matrix identities and rank tests.
First Ext vanishing can be tested using the fixed kernel of the displayed
projective epimorphism to the certificate generator: restriction of Hom
from the projective onto Hom from its kernel must be onto. Both Hom
spaces and this surjectivity can be prescribed by bases and rank minors.
The simple lifts are the specified quotient characters. One can prescribe
a basic core with exactly q≥b summands by prescribing End(T) modulo a
nilpotent ideal to be k^q. This uses a basis of the endomorphism space,
an adapted basis for the ideal and the split quotient algebra identities;
nilpotence needs only a bound depending on the dimension. Every actual
pair has a basic choice of core and admits all these witnesses.

Projection to X for each fixed certificate size therefore has constructible
image by [Chevalley's theorem](https://stacks.math.columbia.edu/tag/054K).
Membership of scheme points agrees with existence over an algebraic closure:
a nonempty finite-type witness fiber has a closed point over a finite
residue extension. In particular a witness after any algebraically closed
field extension gives one over the original algebraically closed field.
The union of these images is U_b. No a priori size bound is used.

## Passing to generizations

It suffices first to pass from a codimension-one point x of an integral
closed subvariety Y to its generic point. Normalize the one-dimensional
local domain O_(Y,x) and localize above its maximal ideal. This gives a
DVR with fraction field k(Y); normalization is finite here since Y is
of finite type over a field. Its completion is an equicharacteristic
complete DVR, hence is a power series ring L[[t]] over a coefficient
field identified with its residue field. See the
[Cohen structure theorem](https://stacks.math.columbia.edu/tag/0323).
Extend coefficients to an algebraic closure of L. This defines a trait
whose closed point maps to x and whose generic point maps to the generic
point of Y; all ring maps on the function field are injective.

If x belongs to U_b, the special pair exists over that algebraically
closed residue extension by its finite certificate. Apply claim 52 to
the pullback algebra on the trait. Its proof works with any algebraically
closed residue field of characteristic zero in place of ℂ: the obstruction
calculation, comparison of Hom ranks and lattice filtration use only
field-linear bar cochains, completeness of the power series ring and
the fixed simple characters. The geometric generic fiber therefore has
a pair with at least b core summands. Descent of the certificate locus
just proved gives this conclusion over an algebraic closure of k(Y).

Connecting any specialization of points by a finite saturated chain in
the closure of the more general point and applying the preceding step
successively proves that U_b is stable under all generizations.

## Openness and a uniform witness bound

Put F=X minus U_b. It is stable under specialization. For each irreducible
component Y of the closure of F, the set F ∩ Y is dense in Y (remove the
other components first). Its generic point cannot belong to U_b: one
fixed constructible certificate image containing that point would contain
a relatively open dense subset of Y disjoint from F. Therefore the generic
point belongs to F, and specialization stability puts all of Y in F.
This proves closedness of F.

There is even a finite list of certificate sizes sufficient for existence
on U_b in this family. For clarity, apply Noetherian induction to closed
subsets Z of U_b. At each generic point of an irreducible component
choose a certificate image containing it. These finitely many constructible
sets cover a dense open in Z, by deleting the closures of their complements
in the respective components. The uncovered part lies in a proper closed
subset of Z to which the induction applies. Start at Z=U_b. This assertion
gives no numerical or effective bound.

## The reduction for arbitrary complex algebras

Every finite-dimensional basic complex algebra occurs in one of the
finite-type spaces above. Fix a vector space S ⊕ J with S=ℂ^p and fixed
vertex-corner dimensions for the S-bimodule J. Use the ordinary
multiplication and bimodule actions on S and J and vary the bilinear
product J tensor_S J → J. Impose associativity and the vanishing of all
products of length dim(S ⊕ J)+1 in J. These are polynomial identities
and give a family with fixed nilpotent kernel J. Lifting orthogonal vertex
idempotents in a basic algebra realizes its semisimple quotient as S,
so the construction covers its law. Morita equivalence covers general
finite-dimensional complex algebras. For fixed total basic dimension
there are only finitely many choices of the corner dimensions.

Consequently it suffices for the full complex conjecture to prove the
upper bound on a Zariski-dense set in every irreducible component of
these law spaces. An open positive-defect locus (b=p+1) would otherwise
meet that dense set. The universal upper bound implies equality by
opposition to the good counter-pair of claim 4. Conversely, a failure
over ℂ forces a positive defect over ℂ, possibly over the endomorphism
algebra on the other side. In its law space every irreducible component
through that point has positive defects on a dense open. In fixed
dimension, the finite-size assertion gives a uniform, presently
ineffective bound on a witness for *some* positive defect at each
positive-defect point.

The graded theorem supplies the desired dense test on components where
its hypotheses hold densely. The argument gives no density assertion
for the remaining components.
