# Simultaneous minimum Cartan nullities over a Galois extension

Date: 2026-12-27T14:39:36+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Builds on the
[single test construction](2026-12-27-143936-decreasing-the-cartan-nullity-by-single-projective-tests.md). The regular-orbit
marker was suggested by /root.

Let k be a local commutative Artin ring, K a finite étale local
Galois extension with group G. Finite Galois extensions of fields
are the main example. Start from a contravariantly finite resolving
category of finite modules over an Artin k-algebra. Extend its pair
to K by [étale ascent](2026-10-21-031851-etale-ascent-and-galois-cycle-counts.md).
Write E for the resulting category over K, P for its projective
list and V for the right class. All vector spaces below are over
ℚ. Denote by

    U = ℚ{P_a},           X = K₀(E)⊗ℚ,
    P:U→X,               P(e_a)=[P_a],
    D:U→U,               D_{ab}=h(P_a,P_b)

the label space, exact group, class map and Cartan matrix of Hom
lengths over K. All have the actions induced by G. For a rational
irreducible ρ write p_ρ,r_ρ,κ_ρ,ν_ρ for the multiplicities of ρ
in U,X,ker P,ker D.

**Theorem.** One can replace the original pair by another such
pair over the same k, preserving every difference r_ρ−p_ρ and
achieving simultaneously

    ν_ρ = max(0,p_ρ−r_ρ)       for all ρ.                      (1)

In fact each step adds equal numbers of regular representations
to the two lists and to the exact group, or leaves the
representations unchanged. If K splits the two boundaries at the
start it continues to do so. When K is a common splitting field,
the theorem applies to the full geometric nullities. It does not
assert equality of the Galois characters.

## Equivariant operations

As in the single test construction the dual orientation E†=Vᵒᵖ
transposes D. The exact group of V is dual to X by the
[evaluation pairing](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md),
hence isomorphic as a rational representation. Similarly the
projective list of E† is equivariantly identified with P by
Nakayama. In particular κ_ρ† is the multiplicity in the subspace

    { w∈ker Dᵗ : h(P_w,Y)=0 for every Y∈E }.                   (2)

This operation can be made downstairs using Artin duality. Indeed
these scalar extensions consist precisely of objects whose
restrictions lie in the original class. One direction follows from
the adjunctions for finite étale induction and the other from the
separability splitting into an induced object. Artin duality after
extension agrees with duality using Hom over k, since the coinduced
injective cogenerator is the injective hull of the residue field
by adjunction on the unique simple of K.

A proper test using a whole free G-orbit of nonprojective
indecomposables Z_g can be made downstairs by testing with restriction
of Z₁. Indeed the projective generator for this proper structure is
obtained by adjoining the test to the old generator. Its extension
adjoins the sum of the Z_g, by the Galois decomposition. Evaluation
at the projective generator commutes with the extension by finite
flat base change, and the resulting resolving class consists of
the summands of extended objects, as above. Its projective list
gains a regular representation, and so does its injective list by
the relative tests and equivariance of τ. Indeed equivariance follows
from the almost split sequences, whose terms are preserved by every
semilinear twist. Therefore the exact group gains one regular
representation by the equivariant form of the evaluation theorem.
For that form, the exact sequence from the two lists to the sum of
the exact groups is equivariant, and the two groups are in perfect
duality. Rational finite group representations are self-dual by
averaging.

## The orbit of marked objects

Let A be the ambient K-algebra. Fix a nonzero module M with no
projective summand and take any Y∈E. Put L=P_M⊕Y, with P_M a
projective cover of M. Choose an A-projective H and a map b:H→L
with image ker(P_M→M)⊕Y. For a positive integer t use the
marked-object construction downstairs with marker ring K in place
of k and bimodule Hᵗ, meaning the direct sum of t copies with
its underlying old algebra action and commuting K-action.
This bimodule is projective on the old side by restriction of
scalars. The proof of contravariant finiteness is unchanged:
the free covers used for the new component are over K.

After scalar extension the marker ring is K⊗ₖK=∏_{g∈G}K.
The new projectives are

    P_{*g}=(H_gᵗ,W_g,1),

where g subscripts on old modules denote the twists, and W_g is
the free module of rank one at that marker only. The old projectives
have zero marker component. All marker arrows target the old
component independently. The extended diagram category has exactly
these component conditions by the restriction description above.
The exact group and both lists each gain a regular representation,
and the projective class kernel as well as both Cartan kernels
are unchanged, by the same triangular computation as for a
single marker. For injectives one may also use the evaluation
theorem on representations. New marker injectives have the
respective W_g and zero old part, while every old injective lifts
with unchanged residue division ring as in the single test.

Use the proper test at the orbit

    Z_g=(L_gᵗ,W_g,b_gᵗ).

These objects are indecomposable by the single marker argument
applied to M_gᵗ. They are pairwise distinct by marker support,
are nonprojective since their cokernels are nonzero, and their
residual endomorphism rings are those of the W_g. Indeed scalar
multiplication gives all scalars, and an endomorphism zero on
the new component cannot be invertible.

## Two rank perturbations

After the proper test, replace each Z_g in the projective list
by the formal difference Z_g−P_{*g} in both row and column
bases. Write R=ℚ[G]. Define maps

    B:U→R,     B_{ga}=h(M_g,P_a),
    A':R→X,    A'(g)=[L_g]−[H_g],
    A₀:R→U,    (A₀)_{ag}=h(P_a,L_g)−h(P_a,H_g).

The last map is A' followed by projective evaluation on classes.
All are equivariant. In the order old, differences, marker,
the Hom matrix is

    [ D    t A₀          * ]
    [ t B  c 1 + t² C    * ]
    [ 0    0           d 1 ]

for d=length K, a fixed positive integer c and a fixed equivariant
matrix C independent of t. Indeed h(Z_g,Z_h) is

    d δ_{gh} + t² h(M_g,L_h).

A map with zero new component factors through the cokernel, and
on equal labels every scalar occurs. For h(Z_g,P_{*h}) the same
formula uses H_h in place of L_h, and at g=h only the ideal of
scalars λ for which some f:L→H satisfies f b=λ·1_H. This ideal
is proper, because a left inverse of b would give M a projective
summand by splitting off its cokernel from P_M. The condition on
λ is identical for t copies by restricting to one diagonal block.
Thus c is the length of the quotient by this ideal, and

    C_{gh}=h(M_g,L_h)−h(M_g,H_h).

Over a field c=d=1. These computations use actual Hom spaces of
diagrams without needing any functorial choice of approximations.

Let H(t)=c 1+t² C. It is invertible except at finitely many
positive integers. On eliminating the marker and the difference
blocks, the new Cartan kernel is isomorphic to the kernel of

    D − t² A₀ H(t)⁻¹ B.                                        (3)

The new projective class kernel injects into the kernel of

    P − t² A' H(t)⁻¹ B.                                        (4)

For (4), forgetting the proper test makes the coefficients on
the marker projectives zero by looking at the marker components
of the old exact group. If the remaining coefficients are v,u
in U,R, the old part gives P v+t A' u=0. Exactness of Hom from
the tested objects and marker projectives gives t B v+H(t)u=0.
This determines u from v and proves the injection.

For all but finitely many t no ν_ρ or κ_ρ can increase. This is
the rank at t=0 on each isotypic component of (3),(4). Moreover,
for either of these two expressions, writing it as

    F − t² A H(t)⁻¹ B,

the corresponding nullity decreases on ρ if the map

    ker F → R → coker F,       v ↦ A B v mod im F             (5)

is nonzero on that component. Indeed on the underlying rational
spaces of that component put F into identity and zero blocks.
Eliminating the perturbed identity block leaves the kernel to
cokernel block with leading coefficient −t²/c times (5).
Consequently a larger nonzero minor exists as a rational function
of t. This proves the assertion for all large positive integers
t, and an ordinary dimension decrease also decreases multiplicity.

## Choosing the parameters

For either F let its ρ-kernel be nonzero. Take a nonzero vector z
there, which belongs to ker D in either case. By ambient Hom
independence choose M without projective summands so that
h(M,P_z)≠0, as in the single test proof. Then Bz≠0. The map from
R to coker F in (5) is specified by the value at 1, namely [Y]
modulo the projective span for F=P, and h(P,Y) modulo im D for
F=D. In both calculations the projective classes of P_M and H
disappear. As Y varies these values span a G-submodule W of
coker F. It is the full cokernel for F=P. For F=D the multiplicity
of ρ in W is ν_ρ−κ_ρ† by (2), using the annihilator under the
ordinary dot product.

When W contains ρ, some choice of Y gives (5) nonzero on ρ.
Indeed the maps R→W just described span all equivariant maps,
by evaluation at 1. Since Bz is a nonzero vector in the ρ-part,
semisimplicity supplies a map nonzero on Bz by projecting onto
one copy of ρ and including that copy in W. One of the original
Y therefore suffices.

Now suppose ν_ρ>max(0,p_ρ−r_ρ). If κ_ρ†<ν_ρ apply the construction
to F=D. It decreases ν_ρ without increasing any ν. If κ_ρ<ν_ρ
do the same in the † orientation. In the remaining case
κ_ρ=κ_ρ†=ν_ρ, the ρ-cokernel of P has multiplicity
r_ρ−p_ρ+κ_ρ>0. Apply the construction to F=P. It decreases κ_ρ
without increasing any ν. Unless ν_ρ already decreased, the
previous case applies in the new † orientation. Repeating reduces
the finite sum of excess nullities to zero, proving (1).
