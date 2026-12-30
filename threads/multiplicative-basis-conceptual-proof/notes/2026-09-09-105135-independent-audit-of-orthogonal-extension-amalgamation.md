Date: 2026-09-09T10:51:35+09:00
Audit completed: 2026-09-09T10:47:20+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of orthogonal extension amalgamation

Audited proof: [2026-09-09-105135-combining-orthogonal-extension-endpoints.md](2026-09-09-105135-combining-orthogonal-extension-endpoints.md),
read as a frozen scratch candidate before durable promotion.
The proof was checked from the given Ext classes, Yoneda compatibility,
finite-dimensional local endomorphism algebras, and the previously checked
block/subbimodule extension construction. No literature, classification,
canonical claim, or computational result was used as evidence. No
computation or canonical edit was performed.

## Verdict and exact scope

The three sufficient configurations pass in every characteristic. The
universal-extension action has the correct dual orientation. The proof
that its middle term has local endomorphism algebra does not require
`Hom(V_i,S)=0`. The Ext injections and all stated stable images are valid.
The tensor first radical layer, the generator-line argument with
noncommutative endomorphism rings, and the three-line compatibility
argument with nonscalar endpoints all establish the claimed detectors.

This is partial compression under the displayed mutual Hom-orthogonality
and Ext-dimension hypotheses. It does not show that such a configuration
occurs in any given finite list or in every distributive minimal
representation-infinite algebra. No assertion from the separate finite
torsion reduction was used as a proof input here.

The displayed family lengths are correct for the branches that construct
the stated larger endpoints. If the proof instead exits immediately
because some E_i is already nonuniserial, the immediate pair S,V_i has
families of length `q(length(S)+length(V_i))`; the longer formulas belong
to the subsequent constructions under their stated assumptions.

## Universal extension and dual action

Since S is a brick, it is nonzero and indecomposable, and
`End_A(S⊗P)=End_k(P)` for a finite-dimensional coefficient space P.
The finite-dimensional local algebra R1 acts on E1 on the right by
pullback. If `T_b:E1→E1` denotes `e↦eb`, the dual left action on
`P=D E1` is

`(b·φ)(e)=φ(eb)`, or `b·φ=D(T_b)(φ)`.

This is genuinely a left action, including when R1 is noncommutative:
`T_(bc)=T_c∘T_b`, so dualization gives
`D(T_(bc))=D(T_b)∘D(T_c)`.

The class of the extension with kernel S⊗P is the canonical tensor
`τ=Σ e_i⊗e_i*` in `E1⊗D E1`. It corresponds to the identity map of
E1 under the usual tensor-Hom identification and is independent of the
basis. For a prospective kernel map a and quotient map b, extension
compatibility is
`(id⊗a)τ=(T_b⊗id)τ`.
This is equivalent to `a=D(T_b)`. For example, if
`T_b(e_i)=Σ_j m_(ji)e_j`, equality of the coefficients of e_j says
`a(e_j*)=Σ_i m_(ji)e_i*`, exactly the dual action. No inverse is needed
here because these are arbitrary endomorphisms, not a convention for a
group orbit action.

Every endomorphism of the middle term W preserves S⊗P because
`Hom(S,V1)=0`. Conversely every b∈R1, paired with the determined
`a=D(T_b)`, occurs as the endpoint maps of an endomorphism of W. This is
the standard Yoneda compatibility sufficiency: equality of the pushout
and pullback classes gives a middle map with those endpoint maps, even
when they are noninvertible. Thus `End(W)→R1` is a surjective algebra
map.

If b=0, compatibility forces a=0. The remaining middle maps factor as
`W→V1→S⊗P→W` and identify its kernel with `Hom(V1,S⊗P)`. The product
of any two such maps is zero because the quotient map kills the
designated submodule. This is a square-zero ideal, regardless of its
dimension. A finite-dimensional algebra with nilpotent kernel and local
quotient is local, so W is indecomposable. The possible nonzero spaces
Hom(V1,S) therefore introduce only this allowed nilpotent kernel; their
vanishing has not been used. The restriction action of End(W) on the
kernel coefficient space P is precisely its quotient R1-action, and
the square-zero kernel acts trivially there.

When E1 is uniserial as a right R1-module, P is uniserial on the left.
This follows directly from the annihilator correspondence between left
submodules of D E1 and right submodules of E1, which reverses inclusion.
All composition factors have dimension one because R1 is local with
residue field k. Hence P has dimension p=d1 and one-dimensional nonzero
radical layers.

## Hom vanishings, Ext injections, and stable actions

For j≠1, applying Hom(−,V_j) to the defining extension of W gives
`Hom(W,V_j)=0` from the two stipulated vanishings
`Hom(V1,V_j)=0` and `Hom(S,V_j)=0`.
Applying Hom(V_j,−) gives the segment

`Hom(V_j,V1)→Ext^1(V_j,S⊗P)→Ext^1(V_j,W)`.

The first term vanishes, so the latter map is injective. By additivity,
its domain is `E_j⊗P`, naturally identified by the vector-space flip
with `P⊗E_j`, as used in the candidate. No vanishing of Ext between
the V_i is required.

Every End(W) map preserves the original kernel, and naturality of
pushout makes its action on this image the specified action on P.
Pullback by End(V_j) acts on E_j. Thus the image is stable under both
endpoint actions. Since `End(W)→R1` is surjective with nilpotent
kernel, it maps its Jacobson radical onto rad R1, and its kernel acts
as zero on this image. The actual radical actions on the image are
therefore exactly the R1 and R_j radical actions stated in the proof.

The same principle applies to the later injections after changing W
to Z: preservation of the displayed submodule gives naturality for the
actual restricted action of the larger endomorphism algebra. It does
not require every endomorphism of the smaller module to extend to the
larger one.

## The (2,2) configuration

If any relevant E_i is already nonuniserial, S,V_i is the required pair,
since its left endpoint action is scalar. In the remaining branch E1
and E2 are uniserial, with lengths p≥2 and d2≥2. Set
`M=P⊗E2` and `Λ=R1⊗R2^op`. The algebra Λ is local with residue k.
Writing J1,J2 for the endpoint radicals, its radical acts as
`J_ΛM=J1P⊗E2 + P⊗E2J2`.

Its square action is exactly the sum

`J1²P⊗E2 + J1P⊗E2J2 + P⊗E2J2²`.

This identity concerns the sum of ideal-product subspaces. The mixed
term does not disappear in characteristic two: it already occurs as
products of one element of each of the two radical ideals, and no
division or multiplication by a binomial coefficient is involved.

Modulo that square action, the two summands of the first radical have
zero intersection and give precisely

`(J1P/J1²P)⊗(E2/E2J2)` and
`(P/J1P)⊗(E2J2/E2J2²)`.

For instance this can be seen by choosing vector-space complements
in the two radical filtrations; the only surviving tensor filtration
degrees are (1,0) and (0,1). Each displayed factor space is
one-dimensional, so the first radical layer has dimension two. Thus
M is nonuniserial.

Its injected image is a nonuniserial stable subbimodule of
`Ext^1(V2,W)`, with the actual endpoint actions checked above. A
uniserial module cannot contain such a submodule, so the ambient Ext
is also nonuniserial. Both endpoints are indecomposable and
Hom(W,V2)=0. This establishes the claimed detector, and the family
length is `q(p length(S)+length(V1)+length(V2))` by the extension
sequence for W and additivity of composition length.

## The (2,1,1) configuration without commutative endpoints

After the already established exits, assume d1=p≥2 and d2=d3=1.
The right actions on E2,E3 factor through the scalar residues of R2,R3.
Choose x outside J1P. The uniserial P has one-dimensional top, so
Nakayama gives P=R1x. Choosing a basis of E2, the class i2(x) is
nonzero by injectivity. Hence the extension `0→W→Z→V2→0` is
nonsplit. The elementary idempotent argument for Hom-separated
indecomposable endpoints applies to W,V2, proving Z indecomposable.
Also Hom(Z,V3)=0, by applying Hom(−,V3) and the already established
vanishings for W and V2.

Every endomorphism of Z preserves W since Hom(W,V2)=0. Its restriction
to W gives an element r of R1, while its quotient action on V2 acts
on E2 by a residue scalar λ. The compatibility equation for the
class i2(x), together with the injectivity and equivariance of i2,
gives exactly `rx=λx`.

It follows that the line kx is preserved by the actual End(Z)-action
on P. Independently, J1P is preserved by every element of R1, since
J1 is a two-sided ideal. As the top of P has dimension one,
`P=kx⊕J1P` as vector spaces; both summands are nonzero because p≥2.
They are therefore two submodules for that actual restricted action.
The proof never infers that r acts as λ on the whole cyclic module P.
Such an inference would be unjustified for noncommutative R1; the
weaker invariant-line conclusion is all that is needed here.

The sequence defining Z gives an injective map
`Ext^1(V3,W)→Ext^1(V3,Z)`, because Hom(V3,V2)=0. Its composition
with i3 embeds P, after the basis choice in E3, as a stable
End(Z)-R3 subbimodule. Stability follows from preservation of W and
the naturality of the two injections. The right R3-action is scalar,
so it preserves both displayed summands as well. They are nonzero
and incomparable, proving the image and then the ambient Ext
nonuniserial. The detector is consequently Z,V3. The successive
extension sequences give its exact family length
`q(p length(S)+length(V1)+length(V2)+length(V3))`.

## The four-endpoint configuration with nonscalar endomorphism rings

For each nonzero E_i choose a simple right R_i-submodule in its
socle. Such a submodule exists because rad R_i is nilpotent. The
unique simple R_i-module is k, so it has a nonzero generator e_i
with `e_i rad R_i=0` and `e_i b=bar(b)e_i` for every b∈R_i.
No uniseriality of E_i is needed in this branch.

For the extension with kernel S² and quotient
`Q=V1⊕V2⊕V3`, every middle endomorphism preserves S² because
Hom(S,Q)=0. Mutual Hom orthogonality gives
`End(Q)=R1×R2×R3`; this is exactly where the absence of cross maps
between these endpoints is used. Compatibility in its three Ext
components reduces to
`a v_i=bar(b_i)v_i` for i=1,2,3.

With `v1=(1,0)` and `v2=(0,1)`, the matrix a must be diagonal with
entries bar(b1),bar(b2). The equation for `v3=(1,1)` then makes these
entries equal to bar(b3). Thus a=λI, and the algebra of compatible
endpoint pairs identifies with the subalgebra of the product whose
three residues agree. Its ideal
`rad R1×rad R2×rad R3` is nilpotent and its quotient is k. It is
therefore a local algebra with exactly the claimed radical.

The map from End(W) to this compatible-pair algebra is surjective by
the same Yoneda lifting argument. Its kernel consists of maps
factoring `W→Q→S²→W`, isomorphic as a vector space to Hom(Q,S²),
and has square zero. Hence End(W) is local and W is indecomposable,
without needing Hom(V_i,S)=0. Its radical maps to the equal-residue
algebra's radical, for which λ=0, so rad End(W) acts by zero on S².

The stipulated Hom vanishings give Hom(W,V4)=0 and make
`Ext^1(V4,S²)→Ext^1(V4,W)` injective. The image of
`k e4⊗k²` is two-dimensional, stable under both endpoint actions,
and killed by both endpoint radicals. It is consequently a
nonuniserial stable subbimodule, establishing the detector W,V4.
The defining extension of W gives the exact family length
`q(2 length(S)+Σ_(i=1)^4 length(V_i))`.

## Characteristic and final boundary

The lines spanned by (1,0), (0,1), and (1,1) are distinct in every
characteristic, including two. The diagonal-matrix calculation uses
only equality of their two coordinates. Dualization, the tensor
filtration, nilpotence of the endomorphism kernels, and the invariant
direct-sum argument require no characteristic restriction. Composition
lengths were computed by exact-sequence additivity and do not assume
that S is simple or that A is basic.

All three branches therefore prove their stated sufficient criteria.
They retain the mutual Hom-orthogonality hypotheses and do not provide
the missing universal extraction from arbitrary decomposable endpoints.
