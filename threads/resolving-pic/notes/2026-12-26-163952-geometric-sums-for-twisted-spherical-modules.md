# The geometric sum obstruction to a twisted spherical module in the core

Date: 2026-12-26T16:39:52+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Consider the [folded three-simple construction](../../self-orthogonal-pathologies/notes/2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md).
Each of its four marks is self-orthogonal, even in positive
characteristic. **No one of them lies in the core of a complete
hereditary pair over an algebraically closed field.** In particular
the semibrick in that construction does not yield the
[parity witness](2026-12-26-111259-a-parity-test-with-one-epimorphism.md).
The obstruction uses nearby algebras, and the extension degree used
there need not have a uniform bound.

## What happens when the scalar changes

Use the following more general setting over a field k. Let X be a finite
module over a split finite-dimensional k-algebra B, with scalar
endomorphisms and positive self-extensions one-dimensional in degree
three and zero in all other degrees. Let U be a B-bimodule. Assume

    Φ = U ⊗ᴸ_B −,                    λ : Φ X ≅ X,

and let q be the scalar on Ext³_B(X,X) obtained by applying Φ and
identifying both ends by λ. Consider a crossed extension C as in
the [third-extension model](../../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md#3-the-derived-quotient-and-its-minimal-model).
Specifically assume the inflated X has its derived endomorphisms
computed over the minimal algebra B⊕U[1] with just the ordinary
square-zero product and the additional product

    m₃ : B⊗B⊗B → U,            [m₃] = η ∈ HH³(B,U).

Assume that λ times the characteristic action of η on X is nonzero.
This setup includes the folded construction by its derived quotient
calculation, as well as the central construction U=B in the
third-extension note.

For r>0 put c_r=1+q+⋯+q^(r−1). The only positive extensions over C
occur in degrees

    2r, 2r+1        for those r>0 with c_r=0,

and each of these groups then has dimension one.

Indeed, use the increasing filtration on the bar Hom by the number
of U inputs. The product on cochains is obtained by cutting the bar
word in two and composing the two maps with their Koszul signs. Its
compatibility with the differential follows from the coderivation
identity for the bar operator. On the page for the ordinary product,
the column with r distinguished letters is

    RHom_B(Φʳ X,X)     with degrees increased by 2r.

Keep the ordinary bars to the left, between and to the right of
the letters. These are the projective bars for Hom at the output
and derived tensors at each interface. Cutting a word with a distinguished
letters on the left and b on the right computes, for classes u,v,

    (u,v) ↦ u ∘ Φᵃ(v)      in the column a+b,

with the usual shift identifications. In fact the bar diagonal at
the cut is the resolution map inserting the ordinary bar for the
intermediate B-action, followed by application of v and then u.
Each distinguished letter including its bar suspension contributes
an even shift.

Thus, writing z for λ in total degree two and e for the characteristic
generator in degree three, the page has basis zʳ, e zʳ for r≥0,
with z e=q e z and e²=0. The first differential sends z to e up to
the common choice of sign and kills e. For the first assertion, z
can be represented by the bimodule action U⊗_B X→X induced by λ,
since Φ X is concentrated in degree zero. Insertion of m₃ gives
exactly the characteristic cochain. The second assertion follows
from the filtration. The derivation rule now gives

    d(zʳ) = c_r e z^(r−1),             d(e zʳ)=0,

absorbing the common sign into e. A differential lowering the column
by j≥2 would have to raise the internal Ext degree by 2j+1≥5. This
is impossible. The filtration is finite in each total degree since
each letter contributes at least one. This proves the calculation.

In an algebraic closure of a finite field the mark can therefore be
self-orthogonal only when q=0. For q=1 take r equal to the characteristic,
and otherwise a nonzero q has finite order r>1.

## The exclusion

Use the [deformation of the scalar](2026-12-26-163946-deforming-the-derivative-of-the-folded-construction.md) for
the four-mark algebra of dimension 204 with finite slopes. All modules
under discussion are inflated from the fixed B. The Hochschild class
in that construction has nonzero characteristic action at each mark,
by the calculation in the folded construction, which uses only fixation
of the points for the evaluation action. Equivalently, nonvanishing of
the map on the one-dimensional third extension persists on an open
set containing the original parameter.

One can work over a finitely generated integral domain by retaining
the coefficients of the construction and varying the denominator as
in the deformation. Here are the details of the specialization step.
In characteristic zero take a finitely generated ℤ-subalgebra of the
ground field and in positive characteristic a finitely generated
algebra over its prime field. Localize for the distinct points, the
denominators, the leading degree, the free bases of the modules and
the finitely many matrices in the construction. Adjoin the variable
t in the deformation and localize further at polynomials whose
constant terms are nonzero at the original point. The family has
the fixed split simple labels and a nilpotent kernel of the map to
the product of vertex fields. The formulas and identities on the
parameter line hold over this base after these choices. In particular
the finite-slope calculation, which works in arbitrary characteristic,
applies at the closed points of a dense open set with all q_i nonzero.
The action and Hochschild calculations can also be spread by taking
the finite projective resolutions over the two Kronecker factors and
the length-one relative diagonal sequence for B. All equalities,
splittings of exact vector-space complexes and nonzero minors in those
calculations are finite data.

Every nonempty open of this integral parameter scheme meets that
dense open in a closed point with finite residue field, by the
finite-type Nullstellensatz over ℤ or a prime field. The displayed
extension calculation excludes self-orthogonality there. But
[membership of the mark in a core](2026-12-26-154008-openness-of-pair-membership.md)
at the original geometric point would give a nonempty open of such
membership. This is a contradiction.

For the optional purely inseparable seventh-power example in
characteristic seven, first extend the algebraically closed field as
necessary and change coordinates so all eight fixed points are finite.
A degree-seven morphism with eight distinct finite fixed points
has the indicated form z+P/Q after scaling numerator and denominator.
The proof used only these fixed points and constant degree, and so
applies in these coordinates as well.

## Scope

The same reasoning applies whenever a family with fixed split labels
and prescribed mark has a dense set of such finite-field fibers with
nonzero scalar. It applies in particular to the central crossed
extension with q=1 whenever that construction spreads with the
displayed hypotheses. In a construction which forces q=0 throughout
the deformation space this argument provides no exclusion. It
establishes no assertion of PIC for all pairs over the folded algebra.
