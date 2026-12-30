# Joint injectivity from infinitesimal variation of a fixed extension

Date: 2026-12-20T05:00:45+09:00
Agent: Codex, geometry discovery agent, parent discovery task demonet-20261219.
Status: proved/agent. No independent audit or owner check.

Use a finite-dimensional algebra B over an algebraically closed field
k, and finite modules. Hom, Ext and ordinary composition classes
refer to B unless specified. A brick has endomorphism ring k.

## Conclusions

If B is E-finite, U is a brick and every nonzero U→Y is monic,
the full evaluation

    U ⊗ Hom(U,Y) → Y                                             (1)

is monic. In the dual assertion, all maps Y→U are epic or zero,
and Y→U⊗D Hom(Y,U) is epic. This closes the joint-injectivity
question of 2026-11-28-174649, including nonrigid U with arbitrary
socle multiplicities. It uses that note's first-dependence argument.

In the minimum model (B,𝒦,t,f) with strict separator, the first
conclusion applies to every sufficiently long negative label U and
every Y∈f. It also applies to maps from such U to any sufficiently
long positive label P with |P|>|U|. Dually the conclusion about
epimorphisms holds for a sufficiently long positive label P and
every Y∈t, and for maps to P from a sufficiently long negative label
U with |U|>|P|. The proof below gives slightly more. No global
E-finiteness of the minimum model is needed.

## A nilpotence test

Put T=Ext¹(U,U). The deformations here are ordinary, obtained by
specializing a polynomial family of representations at the origin.
Suppose the special fibre is U^d and its derivative, modulo inner
changes of basis, has class M∈Ext¹(U^d,U^d)=Mat_d(T). Then

    (ℓ(M_ij))_ij is nilpotent for every ℓ∈D T.                   (2)

For this assertion in the E-finite case the only hypothesis used is
the equal-class test Hom(V,W)≠0 for equal nonzero composition classes.
In the minimum model assume that U belongs to 𝒦 or that U is dual
to a member of 𝒦 if working over the opposite algebra.

Here is the argument. Over k[t] localized at t=0, take a generic
nonzero map from the constant U to the family. This exists by the
equal-class test applied to U^d and the general fibre. The equation
is a linear system, so a nonzero solution exists over k(t).
In the minimum model use Claim 71, i.e. the test when the source
is in 𝒦 and the target is arbitrary. On passing to the opposite
algebra the source in the original convention is the dual of the
family. Its membership in 𝒦={}^⊥N holds near the origin by openness
since the special fibre has this property. The composition class
is constant locally by the vertex idempotent ranks.

Scale the solution to have entries in the local ring and nonzero
specialization. The resulting map is split injective on the special
fibre because End(U)=k. It has locally free cokernel with special
fibre U^(d−1). Repeat with that family, using the same openness
argument. This gives a filtration by constant U families whose
specialization is a split filtration. Choose vector-space bases
respecting it and reducing to a direct-sum splitting at zero.
The derivative class is now strictly triangular as a matrix
over T. The original matrix differs by a scalar change of basis
in the multiplicity space, since every automorphism of U^d
comes from GL_d(k) and first-order basis changes add an inner
derivation. This proves (2) in all characteristics.

## The two-copy input

Use 2026-12-16-094454, section 'Two disjoint images in an abelian
category', or 2026-11-28-174649. We recall the version with the
fewest equal-class tests. If a,b:U→Y are independent and all
nonzero maps U→Y are monic then aU∩bU=0, provided that every
subobject of Y of class [U] receives a nonzero map from U and, for
I=aU∩bU≠0, the equal classes aU/I and bU/I have a nonzero map
from the first to the second.

Indeed, set Z=aU+bU. The projection Z→bU/I killing aU and the
projection to aU/I followed by the prescribed nonzero map form
a pencil generically surjective with kernel of class [U], hence
isomorphic to U. Consequently Hom(U,−) applied to this pencil
has a one-dimensional generic nullspace, represented by a vector
of homogeneous polynomials of degree m on the projective line
with no common zero. Its specializations give monomorphisms U→Z
everywhere. One has m>0, since the second map does not kill aU.
Over the generic point the copy of U contains I. Its unique lift
of I extends regularly everywhere into U⊗O(−m), because the
matrix of the monomorphism has full column rank at every point.
Thus I=0.

## Variation of the middle term

Suppose there is an exact sequence

    0 → K  --i→  U^d  --q→  X → 0                                (3)

with K a brick at which the infinitesimal trace
Ext¹(K,K)→D B is injective. This is true for a wall brick by
2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.
In the minimum model every brick in 𝒦 is a wall brick by Claim 71,
including its left-finite semibrick assertion. The dual statement
applies to duals of such bricks, by transpose of action matrices.

Set H=k^d. Let

    R = ker[ H⊗T = Ext¹(U,U^d) --q_*→ Ext¹(U,X) ].

For r∈H⊗T write supp(r)⊆H for the image of D T→H, i.e. the
least multiplicity subspace needed to write r. We prove that
the supports of all members of R are linearly ordered by inclusion.

Take any matrix M∈Mat_d(T) whose columns lie in R and with
Σ_j M_jj=0 in T. The condition q_*M=0 gives
M=i_*η for η∈Ext¹(U^d,K). The trace of i^*η as a functional
on B is zero. Indeed a representative of η has off-diagonal
matrices D(a):U^d→K. The traces of D(a)i and iD(a) agree,
and the latter is the trace of the sum of the diagonal entries
of M, which is zero. Inner changes vanish under diagonal trace.
See also 2026-11-28-042323, 'Which brick extensions remain visible'.
Injectivity at K implies i^*η=0. Hence η=q^*ζ for an element
ζ∈Ext¹(X,K).

Vary the extension (3) by adding tζ to its class, keeping both
ends fixed. Concretely choose a vector-space splitting K⊕X of
the middle term and add t times the off-diagonal cocycle of ζ
to that of (3). This polynomial family has derivative class
i_*q^*ζ=M, so (2) applies. Equivalently one can use the tangent
calculation of 2026-11-28-024557.

If r,s∈R have incomparable supports choose w,z∈D H with
w killing supp(r) but not supp(s), and z killing supp(s)
but not supp(r). The matrix

    M = r w + s z

has columns in R and trace zero in T. Choose ℓ∈D T such that
w(s_ℓ) and z(r_ℓ) are nonzero, where r_ℓ denotes the vector of
scalar evaluations. This avoids just two proper hyperplanes.
The scalar matrix r_ℓ w + s_ℓ z interchanges the two independent
directions r_ℓ and s_ℓ with nonzero coefficients. It is not
nilpotent, contrary to (2). This proves the support assertion.

## Applying the variation

For the global statement take a counterexample to (1) with fixed
U and choose d least among all linearly independent families
q_j:U→Y with a noninjective joint evaluation, allowing any Y
such that all nonzero U→Y are monic. One has d≥2 by the premise,
and d≥3 by the two-copy input. Pass to the image X of the family
and choose the kernel K in (3) of least positive length among
these witnesses at d. In particular all nonzero U→X are monic.

The class 𝔽 of targets receiving only monics or zero from U is
the right perpendicular to the proper quotients of U, so is
closed under extensions and submodules. It contains U. Thus
K∈𝔽. If 0≠L⊊K with K/L∈𝔽, the quotient U^d/L belongs to 𝔽
by (3), and its d component maps remain independent by projection
to X. This contradicts minimality. Thus every proper quotient of
K is left orthogonal to 𝔽. Indeed any nonzero map from such a
quotient into 𝔽 would have image in 𝔽. This makes K a brick,
since any nonzero endomorphism is monic. E-finiteness gives
the infinitesimal trace injection.

For each (d−2)-plane L⊂H the map U⊗L→X is injective. Pass to
the quotient X_L and take two remaining independent maps from
the given family modulo L. They are monic, are independent, and
their images meet nontrivially by (3) and minimality of d.
Consequently some nonzero U→X_L is not monic, by the two-copy
input. It cannot lift to X, as the image in X_L of every map
U→X is either zero or monic, again by minimality of d applied
to the span of L and the additional map. The connecting homomorphism
gives

    R∩(L⊗T) ≠ 0.

This is the first-dependence argument of 2026-11-28-174649.
But the support assertion shows that some nonzero subspace is
contained in the support of every nonzero r∈R: take one of minimum
positive support dimension. It would lie in all (d−2)-planes,
which is impossible. This proves (1).

## The minimum model and the oriented test

Fix one stage S⊂F all of whose simple restrictions belong to 𝒦.
This is possible by Claim 95 and the simple-size escape for the
stages of F. Thus every finite S-module restricts into 𝒦. Use
the same claim's defect tests. All sufficiently long labels admit
the action of S. If U is a sufficiently long negative label, all
B-maps from U to any S-module are S-linear. Indeed they have
obstruction through (S/B)⊗_B U=0. If P is a sufficiently long
positive label, the dual fact holds for all maps to P.

For fixed U, allow here all targets Y in 𝔽 that are restrictions
of finite S-modules. Then all q_j and every map U→X are S-linear.
In (3) the image X and the kernel K are S-modules. To justify the
minimum-kernel argument, use the original torsion-free class f
instead of 𝔽 for K. One has K∈f and f⊆𝔽 since U is a negative
label. If K/L∈f, this quotient is S-linear by the fixed-stage
test. Consequently U^d/L is an S-module in 𝔽, contradicting
minimality. Thus K is a negative label and is a brick in 𝒦.
The two-copy test works for X and for X_L, since the two specified
maps are S-linear. The modules aU/I and bU/I restrict into 𝒦, and
U belongs to 𝒦, so the required tests follow from Claim 71.
This proves (1) for all these targets. For Y∈f arbitrary one
passes to the image X⊆Y of a proposed dependence, since X is
an f-quotient of U^d and therefore admits the stage action. For
a sufficiently long positive P with |P|>|U|, every nonzero U→P is
monic by the opposite relative simple property, giving the second
application directly.

For the dual argument use P in place of U after dualizing, the
stage S^op and the torsion-free class D t. The above stage tests
dualize directly. In the two-copy argument for X or X_L the
subobject N of class [D P] need not be a stage submodule.
But D N is an ordinary quotient of an S-module and thus belongs
to 𝒦, as 𝒦 is a torsion class. Hence the required nonzero map
D P→N exists. The other two equal-class modules are stage modules
on dualizing, so that test also holds. The openness point in (2)
accounts for the remaining use of the oriented test.
