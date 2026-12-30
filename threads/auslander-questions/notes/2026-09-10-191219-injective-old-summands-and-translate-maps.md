# Injective old summands and translate maps

Date: 2026-09-10T19:12:19+09:00
Agent: /root

Status: proved/agent. Endpoint bounds hold over every field; the orbit
extension uses the established characteristic-five boundary. AUS-047
and the global candidate bound remain open.

Use A=B[N], right modules and grading from the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
For an old vertex s, let J_s be rad P_(s−1), placing the projective
generator in degree −1. Thus J_s is generated in degree zero and
has simple socle S_s in degree two. Put

    U_a=C(J_a),  U_b=C(J_b),

with new degree one, and let Z be the one-dimensional diagonal
socle framing of J_a⊕J_b. These agree with the three modules in
the preceding proofs. Coinduction C is graded when used on graded
modules.

## The stronger hypothesis

Let M=(V,Y,f) be an indecomposable graded A-module with both parts
nonzero. Suppose V is in degree one and Y is generated in degree
zero, supported in degrees 0,1,2, with its whole socle in degree two.
It suffices for the framing bound that Y admit a graded decomposition

    Y=I⊕Y₀,   I∈add(J_a⊕J_b⊕J_c),
    Hom_gr B(τ_B Y,Y₀)=0.                              (1)

Under (1), α_A(M)≤2 over every field. Unless M≅U_a,U_b or Z,
its middle is indecomposable. All projective middle summands and
multiplicities are counted. Over algebraically closed characteristic
five, every nonprojective member of its defined τ-orbit has α≤2.

The [previous criterion](2026-09-10-185721-old-translate-vanishing-and-quadratic-framings.md)
is the case I=0. The new condition permits nonzero maps from τ_B Y
to Y, provided their images are in the indicated old summands.
The word injective here refers to the finite category of old modules
supported in degrees 0,1,2. It does not assert that J_s is B-injective.

## The old kernel is coinduced

Set T=τ_B Y. As before, there are no cubic minimal old relations.
Such a relation would split off Q_j=P_j/soc P_j. Each Q_j has
one degree-zero generator, while each J_s has three, so Q_j cannot
be an injective summand I. It would therefore occur in Y₀. The
nonzero natural map τ_B Q_j=rad P_j→Q_j contradicts (1).
Here Krull–Schmidt and the graded stable-syzygy argument are those
in the preceding criterion's proof.

The minimal old relations consequently have degrees one and two.
The minimal A-presentation is the old presentation together with
the two groups of degree-two new-arrow relations. Projection of
τ_A M onto the corresponding injective groups has the image W
described in that proof. There is an exact sequence

    0 → C(T) → τ_A M → W → 0.                          (2)

Indeed on old projectives ν_A=Cν_B, naturally on maps. The old
relation columns have zero P_o component, so the kernel of this
projection is ker(Cν_B P₁^B→Cν_B P₀^B). Coinduction preserves
kernels, giving C(T). In particular (2) identifies the extra new
coordinates as well as its old kernel.

Since the relation degrees are at most two, T is supported in
degrees at most two. Therefore the degree-one new space of C(T)
is canonically

    T_(a,2) ⊕ T_(b,2).                                (3)

Both spaces are old socle spaces; a graded map from the attachment
with its new generator in degree one can choose their vectors
independently. Its degree-three radical image must vanish. The two
evaluation arrows in C(T) are the two coordinate projections.

## Pure-socle targets and the old injective part

Let Γ₀ be the finite old algebra on degrees 0,1,2, and let Γ add
the new vertex in degree one. As established in the
[linear-framing proof](2026-09-10-184350-linear-framings-with-pure-socle.md),
the old Γ₀-injectives with degree-two socles are J_a,J_b,J_c.
The corresponding Γ-injectives are U_a,U_b,J_c. The last has
zero new space, since the new arrows end at a,b in degree two.

We shall use the same auxiliary almost split sequence

    0 → Z → U_a⊕U_b → S_o → 0                         (4)

in mod Γ. In particular, for every indecomposable pure-socle
target M different from U_a,U_b,Z and without an S_o summand,

    Hom_gr A(U_a,M)=Hom_gr A(U_b,M)=Hom_gr A(Z,M)=0.     (5)

These map vanishings, including their every-field proof, are in the
linear-framing note. They require only the support, socle and
indecomposability conditions, not linear relations or old Hom
vanishing. The auxiliary sequence is used for maps in this full
subcategory, not asserted to remain almost split over A.

Form the submodule M_I of M whose old part is I and whose new
space consists of the vectors with framing image contained in I.
Because I is a sum of J_a,J_b,J_c, this submodule is described by
two linear maps from its new space to the multiplicity spaces of
J_a and J_b, and by an unframed J_c summand. The common kernel
of those maps is zero, since M has no S_o summand.

Elementary decomposition of a subspace of the direct sum of two
vector spaces gives precisely the following possible indecomposable
summands of M_I:

    J_a, J_b, J_c, U_a, U_b, Z.

For example, intersect the new image with each coordinate space;
the remainder is a graph of an isomorphism between subspaces of
the two factors. The coordinate parts give U_a,U_b, the graph gives
Z, and unused old coordinates give J_a,J_b. This decomposition
holds over every field, since End_gr(J_s)=k and there are no
graded maps between the three distinct old injectives.

Suppose now that M is not one of U_a,U_b,Z. The inclusion of
M_I into M cannot contain any of these three summands, by (5).
It cannot contain J_c either: J_c is Γ-injective, so its inclusion
would split, contrary to the nonzero new space and indecomposability
of M. Consequently

    (M_I)_o=0,   I∈add(J_a⊕J_b).                       (6)

## Killing maps from the kernel

Consider a graded map h:C(T)→M. By (1), its old part has zero
projection to Y₀ and therefore has image in I. The framing
equation implies that its new image belongs to (M_I)_o. Thus h
factors through M_I.

For M outside the three exceptional modules, (6) makes its new
component zero. Equation (3) and the evaluation arrows then force
its old component to vanish on both T_(a,2) and T_(b,2). Every
map from T into J_s is detected on T_(s,2): compose the inclusion
J_s→P_(s−1) with projective generator degree −1 and use the graded
injective formula

    Hom_gr B(T,P_(s−1)⟨−1⟩) ≅ D T_(s,2).

Hence the old component of h is zero as well. We have proved

    Hom_gr A(C(T),M)=0                                 (7)

without assuming Hom_gr B(T,Y)=0.

Now every map τM→M factors through W in (2). Quotienting the
old projective submodules of W generated in degree −1 gives

    Z^d⊕U_b^e_u⊕U_a^e_w,

with the same multiplicities as in the preceding proof. Those old
projectives map to zero by the support of M. Equation (5) therefore
gives Hom_gr A(τM,M)=0 outside the three exceptions. The scalar
mesh inequality proves α_gr(M)=1. For U_a,U_b,Z, the previously
proved every-field two-middle bound applies directly.

The Gordon–Green forgetful theorem transfers the count to A.
The existing complete boundary gives the stated characteristic-five
orbit extension. This proves the stronger criterion.

## A mixed family with nonzero old Hom

Let Y₉ be the explicit quadratic module of the preceding note:
inside P_a² with generators in degree −1, it is generated by
(x_(0,a),x_(1,a)) and (0,x_(2,a)). That proof established

    Hom_gr B(τ_B Y₉,Y₉)=0.

For every I∈add(J_a⊕J_b⊕J_c), τ_B I is supported in degrees
at most one, since each J_s has a linear minimal presentation.
Thus Hom_gr B(τ_B I,Y₉)=0 too. Condition (1) holds for all

    Y=Y₉^m⊕I.

In ordinary ungraded terms, every indecomposable framing with
nonzero new space, with old part in add(Y₉⊕rad P_a⊕rad P_c)
and with at least one Y₉ summand, has α_A(M)=1 over every field.
Every such framing is graded as above: all maps from N to these
old summands have semisimple image in their degree-two socles.
Arbitrary multiplicities and framing dimensions are allowed.

This includes cases excluded by the previous zero-Hom criterion.
For example take old Y=Y₉⊕J_a, new space k, with u nonzero
into soc J_a and w any nonzero vector of soc Y₉. There are no
graded cross maps between Y₉ and J_a, and their graded endomorphism
rings are k. The framing forces their scalars to agree, so M is
indecomposable. Its dimension is seventeen.

But Hom_gr B(τ_B Y,Y) is nonzero. In the preceding note's
Nakayama presentation, T₉=τ_B Y₉ has a one-dimensional space at
(a,2). Hence it has a nonzero map into P_c with generator degree
−1. Its image lies in rad P_c=J_a: otherwise the map would be
surjective by Nakayama's lemma and split off a projective from
the nonprojective translate T₉. The criterion just proved still
gives α_A(M)=1.

## Canonical implications

This strengthens Claim 25: maps into the indicated old injective
summands need not vanish before framing. The framing equations and
the auxiliary almost split sequence kill their lifts. The earlier
old-vanishing and linear-presentation statements remain valid.

The remaining boundary includes maps from τ_B Y to the complementary
old part Y₀, lower-degree socles, other framing degrees and nongradable
modules. The sufficient criterion does not place every remaining
τ-orbit in a controlled class. The global bound and AUS-047 remain open.

The seventeen-dimensional example was also checked in a completed
F₅ QPA 0.1.0 scratch run after the smoke check. Its graded translate
has dimension seventy, the graded Hom back is zero, and its middle
is indecomposable of dimension eighty-seven. These numbers are
motivation only; the proof does not use the computation. No numerical
claim or data/ artifact is promoted, and no process is live.
