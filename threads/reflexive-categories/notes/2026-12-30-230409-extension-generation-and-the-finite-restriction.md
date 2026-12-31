# Extension generation, ref-rigidity and the finite-dimensional restriction

Date: 2026-12-30T23:04:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check. No priority claim.

## Two tests from the same resolution

Fix a nonzero finite-dimensional algebra A over a field k. As usual
ref A uses finite right modules. Use **left** modules for the following
subcategory, where D denotes k-duality and Ω a first syzygy:

    T = DA ⊕ Ω(DA),
    C = add Filt(A ⊕ T).

Here C is the smallest extension- and summand-closed subcategory of
finite left modules containing A and T. Equivalently take summands of
modules filtered by copies of A and T or their summands. This is
extension-closed since an extension of two summands can be enlarged
by split extensions of their complements. The choice of projective
presentation of DA does not affect C.

Let σ_A and U be the map of perfect complexes and algebra of
null-homotopies from the [regular resolution criterion](2026-12-30-230409-ref-rigidity-from-the-first-four-regular-injectives.md).

**Theorem.**

* C consists of all finite left modules iff U=0.
* A is ref-rigid iff U has no nonzero quotient satisfying a polynomial
  identity. In particular C being all modules suffices.
* C consists of all finite left modules iff A is ref-rigid and C is
  contravariantly finite. It suffices here to have right C-approximations
  of the simples.
* For the algebras A built from a finite presentation of R in the
  [stable realization](2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md),
  these tests have respective answers R=0 and mod_fd R=0.
  Thus the two conditions are genuinely different, over every field.

The first test has no unknown A-modules in its input, and admits finite
positive certificates by building the simples. The second test has
the same input but can require infinitely many ideal memberships.
This is a distinction about the existence of witnesses, without any
claim of isomorphism between U and R.

## 1. Which modules are seen by the homotopy?

For a left module Y of any dimension, Hom_A(σ_A,Y) is null-homotopic
over k exactly when

    Ext¹_A(DA,Y)=Ext²_A(DA,Y)=0,       Y has no nonzero injective summand. (1)

Here Ext is in left modules. In the first summand of σ_A the two
potentially nonzero maps in cohomology have image Ext¹ and Ext², respectively,
by the same truncation calculation as for tensor. In the second they
test whether every map DA→Y vanishes on soc DA. This is equivalent to
absence of injective summands. A map nonzero on the socle of one
indecomposable injective summand of DA embeds that summand and splits.
Conversely any nonzero injective contains the injective envelope of
a simple as a summand, and that envelope occurs in DA.

If U is nonzero take Y=U with its left A-action. The homotopy over U
gives one on Hom_A(σ_A,Y) by adjunction. Conversely for nonzero Y
satisfying (1), take B=End_k(Y). On finite left B-projectives generated
by B, the contravariant functor Hom_B(−,Y) is fully faithful into
k-vector spaces: on B itself this is the definition of its endomorphism
algebra acting on Y, and finite direct sums and summands preserve the
assertion. More explicitly, precomposition by right multiplication
by b on B acts by b on Hom_B(B,Y)=Y. Thus the k-linear homotopy of
Hom_A(σ_A,Y)=Hom_B(B⊗_A σ_A,Y) lifts termwise, and faithfulness gives
the homotopy equations over B. Hence U maps to B and is nonzero.
This argument needs no semisimplicity of the infinite endomorphism ring.

Write W for the class of left modules Y of any dimension with
Ext¹_A(T,Y)=0. Dimension shifting gives the two vanishings in (1).
If W contains a noninjective it contains a nonzero member without
injective summands. Indeed a maximal injective submodule exists by
Zorn's lemma since unions of chains of injectives are injective by
Baer's criterion and finite generation of left ideals. This submodule
splits and its complement is as required. The same argument applies
to finite modules. We have proved

    U=0                  ⇔ W consists of injectives,
    A is ref-rigid       ⇔ every finite member of W is injective.        (2)

The second equivalence follows by finite k-duality or by the
finite-dimensional matrix test for σ_A. The PI version follows from the
regular resolution criterion.

## 2. A construction with extensions

If C contains all simples then W consists of injectives. Indeed
Ext¹_A(−,Y) vanishes on C for every Y in W, then on every finite
module by composition series. Apply Baer's criterion.

Conversely assume W consists of injectives. For each simple S start a
short exact sequence K₀→P₀→S with P₀ finite projective. Given K_i,
choose an extension

    0 → K_i → K_{i+1} → T^{m_i} → 0

whose components are a basis of Ext¹_A(T,K_i). The connecting map
from Hom_A(T,T^{m_i}) is onto, hence the induced map on Ext¹ from
K_i to K_{i+1} is zero. Push out K_i→P_i along K_i→K_{i+1}. This
gives a new sequence 0→K_{i+1}→P_{i+1}→S→0 with
P_{i+1}/P_i ≅ T^{m_i}. In particular all P_i lie in C.

The union K of the K_i belongs to W since Ext¹_A(T,−) commutes with
these unions by the finite terms in a projective resolution of T.
By assumption K is injective. The union sequence therefore splits.
The image of the finite S under a section is already in some P_i.
This makes S a summand of P_i and proves C is all finite modules.

For the approximation assertion, suppose A ref-rigid and every simple
S has a right C-approximation. Take a minimal one p:C₀→S, necessarily
epic since A lies in C. Its kernel K belongs to W. Indeed push an
extension of any C₁ in C by K out along K→C₀. The middle term of
the new extension lies in C, and admits a map to S extending p and
zero on the original middle term. Factor this map through p. The
induced endomorphism on C₀ over S is invertible by minimality.
Correct the factorization by its inverse to obtain a retraction onto
C₀ which carries the original middle term into K. This splits the
original extension. This is the kernel argument of Wakamatsu's lemma.
By (2) K is injective, so p splits and S belongs to C. The converse
is immediate.

## 3. The two conditions on the universal family

Use the notation H,B,i,S,U₀,V₀,M,Q of the
[stable realization](2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md#1-imposing-two-hom-vanishings-by-one-stable-hom-vanishing),
writing U₀,V₀ for its two H-tests to avoid confusion with U here.
We spell out the arbitrary-module steps since finite reflexive duality
cannot just be applied to infinite modules.

For a right A-module N of arbitrary dimension, applying k-duality to a
projective resolution gives

    Ext^j_A(DA,DN) ≅ D Tor_j^A(N,DA) ≅ Ext^j_A(N,A).

The first Ext uses left modules and the last uses right modules. For
the last equality use tensor–Hom adjunction and DDA=A. In particular
a nonprojective right N with Ext¹,²_A(N,A)=0 gives a noninjective
member DN of W: if DN were injective then Tor₁^A(N,A/J)=0 by the
first equality with A/J in place of DA. A projective cover of N
would have kernel with zero top, hence zero by nilpotence. Such covers
exist by lifting the semisimple top to a sum of projectives. Conversely,
when U≠0, N=U_A satisfies the two vanishings and the map N⊗D(A/J)→N⊗DA
is zero by the homology of σ_A. Thus it is nonzero and nonprojective,
since a nonzero projective would have a map to A with image outside J.
Consequently U≠0 is equivalent to existence of such an arbitrary N.

The following two facts about B hold also for arbitrary modules.

* Projectives and injectives agree. Direct sums of injectives are
  injective by Baer's criterion. Conversely the sum of the injective
  envelopes of the simple summands of the socle is injective and
  projective. It is an essential extension of that socle. Every
  module has essential socle by radical nilpotence, so this construction
  gives its injective envelope.
* With stable Hom taken modulo arbitrary projectives, the proof of
  (3) in the stable realization still works. In (2) there the first
  argument is finite, so D Hom_B(P,X) ≅ Hom_B(X,νP) for finite
  projective P and arbitrary X. The lifting and extension arguments
  still apply. The top and socle tests use maps to or from simples.
  A map into a sum of projectives with all component images radical
  has radical image, and maps from a simple to such a sum use finitely
  many summands. Split off a maximal injective submodule as above.
  Thus a nonprojective right B-module C' with
  underline Hom_B(C',M)=0 exists iff a nonzero H-module satisfying
  the two tests exists, equivalently iff R has a nonzero unital
  module. Invertibility of the marked maps and transport along the
  chain make sense in all dimensions. This last condition is R≠0.

If U≠0, take N as above. Its minimal first syzygy is supported on B,
say (Z,0), and is nonprojective. Indeed if ΩN were projective,
Ext¹_A(N,A)=0 would split its inclusion in the cover. To see this
also for an infinite projective, extend the coordinates of a split
embedding into a sum of copies of A separately. The sum is a summand
of the product since the inclusion is k^{(I)}⊗A→k^I⊗A for finite
dimensional A. Compose with a retraction. Now Ext²_A(N,A)=0 gives

    0 = Ext¹_A((Z,0),Q) ≅ Ext¹_B(Z,M)
      ≅ underline Hom_B(Ω_B Z,M).

The last isomorphism uses projective-injective coincidence over B.
Since Ω_B Z is nonprojective, R≠0.

Conversely suppose R≠0. Take C' as above without projective summands.
Embed it into a B-projective-injective with cokernel Z. Then Z is
nonprojective and Ext¹_B(Z,M)=0. Thus X=(Z,0) has Ext¹_A(X,A)=0
by the old projective resolution. It embeds in a product of copies of
A since Z embeds into a B-projective. Use all maps X→A to obtain

    0 → X → A^I → N → 0

with A^I a product, hence projective by the same finite-dimensional
argument. All maps X→A extend by construction. This gives both
vanishings for N, which is nonprojective since X is. Thus U≠0.

This proves C=all iff R=0. The equivalence of ref-rigidity with
mod_fd R=0 is the finite theorem already proved.

## 4. Strictness

Take the unital algebra R with a row of length two and a column of
height two which are mutually inverse rectangular matrices. There is
a representation on a countably infinite-dimensional space by splitting
a basis into its even and odd parts. No nonzero finite-dimensional
space is isomorphic to its double. This is the classical Leavitt example.
The resulting A is ref-rigid, yet C is proper and at least one simple
has no right C-approximation. The universal homotopy algebra U is
nonzero and has no nonzero PI quotient.

## Canonical implications

Extension generation from A, DA and ΩDA gives a homological sufficient
condition and an exact criterion under a right approximation hypothesis.
Its precise extra strength is that the Ext test works on arbitrary
modules. Stable realization shows that the finite-dimensional restriction
in the general criterion cannot be discarded.
