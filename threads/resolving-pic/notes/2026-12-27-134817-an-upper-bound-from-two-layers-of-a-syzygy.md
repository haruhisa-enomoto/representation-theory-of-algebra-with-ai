# A direct Grothendieck rank bound over radical-cube-zero Artin algebras

Date: 2026-12-27T13:48:17+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let A be an Artin algebra with J=rad A and J³=0. Let C be a
contravariantly finite resolving subcategory of finite left modules,
with complete hereditary cotorsion pair (C,V). Write p for the number
of simple types.

**Theorem.** rank K₀(C) ≤ p. There is no assumption on residue
division rings or the characteristic. No injective count enters
the argument. The bound does not by itself give equality for a
fixed algebra satisfying J³=0, since changing to the counterpart
algebra need not preserve this radical-power hypothesis.

Use rational coefficients throughout. The input we need is that
the functions h(−,Y), Y∈V, separate exact classes of C, where h
denotes the base length of Hom. This follows from the
[perfect evaluation pairing](2026-12-27-115849-artin-presentations-and-the-evaluation-pairing.md).
Indeed the exact functors on C there are restrictions Hom(−,Y)
with Y∈V, by evaluating on the projectives and computing from
a projective presentation. Exactness on C is equivalent to first
Ext vanishing there by taking projective covers and their kernels.

Write x(M), e(M) for the composition and top columns of a module M.
Write D for the diagonal of base lengths of the simple endomorphism
division rings. For each simple type a take the projective cover P_a.
Let B,L,Q have columns x(P_a), x(JP_a/J²P_a), x(J²P_a), so B=1+L+Q.
Let P send a coordinate column to the same combination of projective
classes in K₀(C). Use minimal projective covers for Ω, and ordinary
injective envelopes for the cosyzygy Σ.

## Two columns detect syzygy classes

Let M be a summand of a first syzygy of some C-object. For every
Y∈V one has

    h(M,Y) = x(M)ᵗ D soc(Y) − e(M)ᵗ D soc(ΣY),                (1)

where soc denotes the multiplicity column of the socle.
Indeed M lies in C, so one can subtract h(M,ΣY) from the Hom
length into the injective envelope of Y. Every map M→ΣY extends
to the projective in the syzygy presentation by ΣY∈V and
orthogonality, extending first by zero on complementary summands.
It therefore lands in JΣY. Since the socle of the injective envelope
lies in Y, one has J²ΣY=0. Hence JΣY lies in the socle and the
entire Hom group consists precisely of maps from the top of M
into that socle. This proves (1).

Let U⊆ℚᵖ⊕ℚᵖ be spanned by z(M)=(x(M),e(M)) for these summands,
together with (0,s) for each unit column s whose simple S is such
a summand. Then

    R:U→K₀(C),       z(M)↦[M],     (0,s)↦0

is well defined. Indeed Hom(S,ΣY)=0 in that case. To see this,
an arbitrary map S→ΣY lifts to the injective envelope of Y by
Ext¹(S,Y)=0, and every such lift has image in Y. Thus the formula
on the right of (1) vanishes on each extra generator, and separation
by the h(−,Y) gives the assertion.

## The finite space is closed under a linear syzygy rule

Define

    T(x,e) = (B e − x, (1+L)e − x).

Then T preserves U and

    R(1+T)(x,e)=P e.                                         (2)

For M as above one has J²M=0. If P_M→M is a projective cover,

    J ΩM ⊆ J²P_M ⊆ ΩM.

The semisimple module J²P_M/JΩM is a sum of simples each occurring
as a direct summand of ΩM. Indeed a simple summand of the semisimple
J²P_M whose image in top ΩM is nonzero splits off ΩM by choosing
a projection from the top. Calling the column of this quotient c,
we have

    e(ΩM) = B e(M) − x(M) − Q e(M) + c.

Consequently T z(M) equals z(ΩM)−(0,c), which proves the assertions
on z(M) using the cover exact sequence. For an extra generator
(0,s) note that

    T(0,s) = z(S) + z(ΩS),

since ΩS=JP_s and e(ΩS)=L s. This proves both assertions on all
generators.

## Counting relations

There is a surjection

    ℚᵖ⊕U → K₀(C),       (v,z)↦P v + R z,

by taking a projective cover of an arbitrary C-object. Its kernel
contains the image of the map

    U → ℚᵖ⊕U,          (x,e)↦(−e,(1+T)(x,e))

by (2). This map is injective, since e=0 gives (1+T)(x,0)=(0,−x).
Subtracting these finite dimensions proves rank K₀(C)≤p.
