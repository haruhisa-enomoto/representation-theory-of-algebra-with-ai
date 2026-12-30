# Deep strict socles exclude the thirty-one-dimensional family

Date: 2026-10-13T23:11:42+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.

## Purpose and conventions

The [31-dimensional family](2026-10-13-214312-nonperfect-cross-modules-and-a-thirty-one-dimensional-family.md)
is now excluded over every field and for every q,λ: BOTH ordinary regular
injective dimensions are infinite. The new argument concerns its formerly
unsettled left regular dimension. It uses the actual multiplication on the
infinite derived-quotient tail, not a longer numerical resolution prefix.

All dg algebras are cohomologically graded, differentials raise degree,
and modules are right modules unless specified. D denotes k-linear duality.
An algebra is locally finite here if each graded component is finite-dimensional.
A strict left-socle cycle is an actual cycle annihilated on the left by the
augmentation ideal, not merely a class annihilated in cohomology.

## 1. A bounded-perfect obstruction over an unbounded local dg algebra

Let Γ be a locally finite nonpositive dg algebra over k, with Γ^0 finite
split local and d(Γ^(-1)) contained in rad Γ^0. Its augmentation ideal is

    J = rad Γ^0 ⊕ Γ^<0.

Suppose there are cycles z_n, in degrees tending to minus infinity, such
that

    [z_n] != 0 in H(Γ),       J z_n = 0.                 (1)

Then every nonzero perfect right Γ-module has cohomology unbounded below.
Equivalently,

    perf(Γ) ∩ D^+(Γ) = 0.                               (2)

### Finite minimal models, including perfect summands

A finite cell module can be minimized by cancelling a differential entry
which is a unit in Γ^0. In the remaining finite graded-free model F, every
external differential coefficient belongs to J. If a cell generator has
degree g, a nonzero coefficient in its differential can only point to a
generator of degree at least g+1, because Γ is nonpositive.

The same description applies to perfect summands. Here is why unbounded
negative degrees do not prevent the usual lifting argument. On a fixed
finite sum of shifted copies of Γ, degree-zero endomorphisms preserve the
finite increasing filtration by generator degree. Their diagonal blocks
are matrices over Γ^0. The ideal whose diagonal entries are radical is
nilpotent: off-diagonal entries strictly raise the generator degree, and
the diagonal radical is nilpotent. In a minimal model every null-homotopic
closed degree-zero endomorphism belongs to this ideal. This includes the
internal differential of a degree-minus-one coefficient, since its
possible degree-zero image lies in rad Γ^0. Thus a homotopy idempotent
lifts to a strict closed idempotent through a nilpotent ideal.

Its image is a finitely generated graded-projective Γ-module. Such a
module is graded free: lift a homogeneous k-basis modulo J, use graded
Nakayama, and split the resulting surjection. The complementary projective
has zero reduction modulo J and is zero. Graded Nakayama applies because
these finitely generated modules are bounded above and Γ^0 is local.
The induced differential remains minimal. Consequently every perfect
object has a finite minimal graded-free model of the stated kind.

### Surviving cycles in a lowest cell

Take a nonzero such model, choose a generator p of least degree g, and
consider p z_n. It is a cycle: the internal differential of z_n is zero,
and every external coefficient of d(p) annihilates z_n by (1).

Projection onto all cells of degree g is a chain map to a direct sum of
shifted copies of Γ. No external differential can enter these cells,
since every such differential strictly raises generator degree. The image
of p z_n is the nonboundary z_n in its chosen component. Hence p z_n is
not a boundary. Its degree is g+|z_n|, proving (2).

This is stronger than nonproperness. For example a polynomial dg algebra
can have nonzero bounded perfect modules. The strict annihilation in (1)
is the additional information used here.

## 2. The actual quotient and its socle cycles

Use the notation and multiplication table of the linked construction:

    f=e_0,  e=e_1,  C=eEe=k⊕ky,  |y|=-1,  y²=0.

Let Q=E⟨η⟩ be the Drinfeld quotient adjoining a contraction of e:

    |η|=-1,       eη=ηe=η,       dη=e,

and put Γ=fQf. This corner is dg Morita equivalent to the quotient Q.
It is locally finite, nonpositive, and Γ^0=e_0Se_0 is split local.
The differential in degree minus one has radical image.

The normalized bar calculation in the construction note identifies the
nonzero classes

    T_n = z η (yη)^n t,       |T_n|=-2n-3,       n≥0,   (3)

and proves H^(-2n-3)(Γ)=k[T_n]. The displayed words are cycles already
in Q: every term obtained by differentiating an η multiplies two negative
coefficients, which is zero.

The extra fact is STRICT left annihilation. Every nonunit word in fQf
is a sum of original radical elements in e_0Ee_0 and words whose last
E-factor lies in e_1Ee_0. The former kill z: the degree-zero radical paths
are a_i b and b z=0; the negative factors kill z because M²=0. The latter
end in a linear combination of b,v,t, and each of these also kills z.
Thus

    J z η (yη)^n t = 0                                  (4)

for all n. Equations (3)--(4), including nonvanishing, give the hypotheses
of Section 1. No parameter q or λ was discarded in this argument.

## 3. The localized injective is nonzero and bounded

Define the actual localization functor

    L(X) = (X ⊗_E^L Q) f ∈ D(Γ).

It sends fE to Γ and eE to an acyclic module, so it preserves perfect
objects. There is an underlying-complex triangle

    Xe ⊗_C^L eEf → Xf → L(X).                           (5)

Take I=D(Ee). Write V=fEe and W=eEf. Then Ie=DC and If=DV. The first
map in (5) is the actual evaluation

    DC ⊗_C^L W → DV,
    φ⊗w ↦ (v ↦ φ(wv)),                                 (6)

with the standard dg dual signs if homogeneous factors require them.

In this family WV=0 STRICTLY: b a_i=b u_i=b z=0, v a_i=t a_i=0,
and every remaining product has two negative factors. Also DC is a
shifted free right C-module, isomorphic to C[-1]. Therefore the derived
tensor in (6) is represented by W[-1], and (6) is the zero map. As a
complex of vector spaces,

    L(I) ≃ DV ⊕ W.

It has nonzero cohomology only in degrees -1,0,1, of dimensions

    2, 3, 3, respectively.                              (7)

This vector-space decomposition is used only to establish boundedness
and nonvanishing; it does not assert a splitting of Γ-modules.

If I were perfect over E, L(I) would be perfect over Γ. Equations (2)
and (7) contradict this. Hence I, and therefore DE, is not right-perfect.

## 4. Ordinary conclusion and scope

The base S has global dimension two. The exact finite-base conversion
therefore gives

    id(_A A)=∞

for every member of the original 31-dimensional family. Its other regular
dimension was already proved infinite by the sincere right negative-socle
argument in the construction note. Thus

    id(_A A)=id(A_A)=∞

for every field, q and λ.

This result is independent of all exploratory QPA prefixes. No numerical
output is promoted to an all-degree statement, and no data/ files were
produced for this proof.

## Canonical implications

The 31-dimensional family is no longer an open finite-side candidate. Its
nonperfect cross-modules and unimodular Euler matrix remain genuine, but
they do not protect it from (1). The reusable discriminator is the actual
left action on quotient-tail cycles. A replacement must remove this strict
socle obstruction, or arrange that its relevant localized dual is not a
nonzero bounded-cohomology object. Neither change alone proves finiteness.
The ordinary GSC counterexample target remains unresolved.
