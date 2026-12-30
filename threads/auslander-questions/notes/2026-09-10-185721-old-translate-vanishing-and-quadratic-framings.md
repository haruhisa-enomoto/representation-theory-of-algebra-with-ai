# Old translate vanishing and quadratic framings

Date: 2026-09-10T18:57:21+09:00
Agent: /root

Status: proved/agent. The endpoint theorem and explicit quadratic
family hold over every field. The orbit extension uses the established
characteristic-five boundary. The global candidate bound and AUS-047
remain open.

Use the right-module algebra A=B[N] of the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
All arrows have degree one. Write q_ij,t=x_(i,t)x_(j,t+d_i),
where d_0=d_1=1,d_2=2 and old indices are cyclic.

## The stronger criterion

Let M=(V,Y,f) be an indecomposable graded A-module with both parts
nonzero. Suppose V is in degree one, Y is generated in degree zero,
Y is supported in degrees 0,1,2, and soc Y is entirely in degree two.
Replace the linear-presentation assumption of the
[preceding theorem](2026-09-10-184350-linear-framings-with-pure-socle.md)
by

    Hom_gr B(τ_B Y,Y)=0.                               (1)

Here τ_B Y=ν_B Ω_B²Y is taken additively; Y has no projective
summands because of its support. Then the conclusions of that theorem
still hold over every field: α_A(M)≤2, and α_A(M)=1 unless M is
one of U_a=C(rad P_c), U_b=C(rad P_a), or the one-dimensional
diagonal framing Z of rad P_c⊕rad P_a. The radicals are generated
in degree zero and the new spaces are in degree one. The same
characteristic-five bound holds on the defined nonprojective τ-orbit.

More precisely, let u,w be the framing maps, n=dim V,
e_u=dim ker u, e_w=dim ker w and d=n−e_u−e_w. There is an
epimorphism

    π:τ_A M → Z^d⊕U_b^e_u⊕U_a^e_w                   (2)

through which every graded map to M′ factors uniquely if M′ has
old support in degrees 0,1,2, old socle in degree two, new space in
degree one, no S_o summand, and
Hom_gr B(τ_B Y,Y′)=0 for its old restriction Y′.

The earlier linear-presentation theorem follows from this criterion:
then τ_B Y is supported in degrees at most one, which gives (1).

## Removing the linear-presentation hypothesis

First, (1) excludes cubic minimal old relations. The
[graded-radical proof](2026-09-10-181541-graded-framings-and-the-separated-radical.md)
shows that a minimal degree-three generator in Ω_B Y splits off
a graded simple in that highest degree, and graded stable syzygy
then splits Q_j=P_j/soc P_j off Y. In the present grading,

    τ_B Q_j=rad P_j,

with P_j generated in degree zero. The natural nonzero map
rad P_j→Q_j contradicts (1) on that summand. Thus the minimal
old presentation P₁^B→P₀^B→Y has relation generators in degrees
one and two only.

The proof of (2) otherwise follows the preceding theorem's explicit
presentation argument. The cover of M is P₀^B⊕P_o⟨1⟩^n. Its
first relation projective is

    P₁^B⊕Q,   Q=P_a⟨2⟩^n⊕P_b⟨2⟩^n,

where Q supplies the new u,w vectors minus old lifts of their images.
Projection of the old presentation kernel onto Q has image ker g,
where g:Q→Y induces u,w on its top, and kernel Ω_B²Y.
Applying the exact functor ν_B shows that projection of the old
part of τ_A M onto ν_B Q has image ν_B ker g and kernel τ_B Y.

There is one new feature in degree one at the new vertex. The
degree-two old relations in P₁^B may contribute new coordinates
there. Their map to the copy S_o^n coming from P_o in the cover
is zero, because those relation columns have zero P_o component.
The u,w groups still give the two unit coordinate maps V⊕V→V.
Thus projection onto ν_A Q has the same diagonal new image V as
before; its kernel can now have additional new degree-one space.

The image W of this projection has the same description as in the
preceding theorem: its old part contains rad(P_c^n⊕P_a^n), with
additional top spaces ker u and ker w, and its new space is diagonal.
Since ker u∩ker w=0, splitting those two subspaces gives copies of
Z and two forms with one full old projective generated in degree −1.
Quotienting those old projective submodules gives (2).

For a map τM→M′ as in the statement, the old part of the kernel
of τM→W is killed by Hom_gr B(τ_B Y,Y′)=0. Its new image is
therefore killed by both target framing arrows and is zero, because
M′ has no S_o summand. The old projectives subsequently removed
are generated in degree −1 and also map to zero. This proves the
stated universal factorization, including uniqueness.

For M′=M, use the auxiliary almost split sequence and the map
vanishing proved in the preceding theorem. In its finite supported
category the sequence is

    0 → Z → U_a⊕U_b → S_o → 0.

Maps from U_a or U_b to a different indecomposable pure-socle
target vanish; the displayed left almost split map then gives the
same assertion for Z outside these three modules. Consequently
Hom_gr A(τM,M)=0 except at those three modules, where (2) gives
a one-dimensional Hom space. The scalar mesh inequality and the
Gordon–Green forgetful theorem give precisely the endpoint bounds
stated above. This argument uses the auxiliary sequence only for
factorization of maps, not as an ambient almost split sequence.

## An explicit old module with quadratic relations

The new criterion applies beyond both the preceding linear theorem
and the separated-radical criterion. Here is a nine-dimensional
old module Y₉ over every field.

Take two copies of P_a, with their generators in degree −1, and
generate a submodule by

    y=(x_(0,a), x_(1,a)),   at (b,0),
    z=(0, x_(2,a)),         at (c,0).

Its degree dimensions are 2,5,2. In degree one its space is spanned
by the two copies of q_01,a, by (q_02,a,0), and by the second
copies of q_02,a and q_12,a. Its degree-two space is the full pair
of old socles, both at b. In particular soc Y₉ is entirely in
degree two. Since y,z each span their degree-zero vertex space,
an endomorphism acts on them by scalars; the shared nonzero socle
relation below forces these scalars to agree. Thus
End_gr B(Y₉)=k.

The minimal presentation has cover P_b⟨0⟩⊕P_c⟨0⟩ and relations

    r₀=z x_(2,c),                                      at (b,1),
    r₁=y q_01,b,                                       at (a,2),
    r₂=y q_02,b + z q_01,c,                            at (b,2).

They generate the kernel. Indeed its degree dimensions are 1,4,2
in degrees one, two, three. The linear relation generates two
independent degree-two vectors; r₁,r₂ supply the other two.
The old cover's two socles in degree three are generated by r₀,r₁.
This accounts for the full seven-dimensional kernel and also proves
minimality of the two quadratic generators.

On the separated quiver in degrees one and two, rad Y₉ has an
injective direct summand: the second copy of rad²P_a, consisting
of its three degree-one vectors and its socle. The remaining first
copy contributes q_01,a, q_02,a and its socle. Hence this example
does not satisfy the no-injective-summand condition of Claim 23.
It is not a sum of projective radicals either, since its dimension
is nine and each such radical has dimension seven.

## Computing the old vanishing by hand

Put T=τ_B Y₉ and I=P_a with generator degree −1. Applying ν_B
to the presentation just displayed gives a kernel with source

    P_a⟨−2⟩ ⊕ P_c⟨−1⟩ ⊕ P_a⟨−1⟩

and target P_a⟨−3⟩⊕P_b⟨−3⟩. Up to nonzero scalar factors,
the first column maps by x_(2,b) into the second target, the second
by q_01,a into the first, and the third by q_02,a and q_01,b
into the first and second targets. The Nakayama twist preserves
arrow types and shifts the cyclic vertices; its possible unit factors
do not change any of the following ideals or containments.

Projection φ:T→I onto the last source summand has image rad I.
To check this, modulo the images of the first two columns, it is
the kernel of

    I → (P_a⟨−3⟩/q_01,a P_c⟨−1⟩)
          ⊕(P_b⟨−3⟩/x_(2,b) P_a⟨−2⟩),

with components q_02,a and q_01,b. Both components kill rad I
in these quotients: their products with generators of rad I are
zero or old socles already in the respective displayed ideals.
The top of I is not killed, since q_02,a is independent of q_01,a
in degree two of P_a. Thus the kernel is exactly rad I.

The source of the Nakayama presentation has just one socle at
(b,2), from its last summand; the target has none in that degree.
Therefore dim T_(b,2)=1 and the graded injective Hom formula gives

    dim Hom_gr B(T,I)=1.

The nonzero map φ spans this space. Every map T→I² is consequently
a pair of scalar multiples of φ. If nonzero, its image has a
two-dimensional space at (b,0), because rad I has two generators
there. It cannot land in Y₉, whose space at (b,0) has dimension
one. Since Y₉⊂I², this proves

    Hom_gr B(τ_B Y₉,Y₉)=0.                             (3)

The same vanishing holds between arbitrary finite sums of Y₉.

## All framings of sums of Y₉

Every map N→Y₉ has image in its degree-two S_b-socle. The socle
S_c of N must map to zero, so the image factors through S_a⊕S_b;
only the S_b term can survive in soc Y₉. Consequently every
ordinary framing of a sum of Y₉ becomes graded by placing its new
space in degree one. A joint kernel splits off S_o as usual.

For every indecomposable A-module M with nonzero new space and
nonzero old restriction in add(Y₉), equation (3) and the stronger
criterion apply. None of the three exceptional old restrictions can
occur by dimension. Therefore

    α_A(M)=1  over every field.

This permits arbitrary multiplicities and framing dimensions. In
particular it controls the full projective-line family of nonzero
one-dimensional framings into soc Y₉, not just selected parameters.
The characteristic-five orbit bound also follows.

## Canonical implications

This strengthens Claim 25 by replacing linear old relations with
old graded translate vanishing. It includes an explicit quadratic
family whose separated radical contains an injective summand.
The earlier linear proof remains valid at its full scope.

The remaining issue includes old restrictions with nonzero
Hom_gr B(τ_B Y,Y), lower-degree socles, other framing degrees,
and nongradable modules. The criterion is a sufficient condition;
it is not a reduction of every remaining τ-orbit. AUS-047 is still open.

The scratch diagnostics used QPA 0.1.0 over F₅ after its smoke check.
The old translate and three framed lines completed. They motivated
the proof; no finite computation is a premise of the theorem and no
data/ artifact is promoted. The initial two-generator, one-projective
plane probe had only linear relations and was already covered by the
preceding theorem. All scratch processes completed.
