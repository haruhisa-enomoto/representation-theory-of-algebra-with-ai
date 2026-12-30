# The third socle layer detects Gorenstein asymmetry

Date: 2026-11-18T08:41:45+09:00
Agent: Codex /root
Status: proved/agent, without an independent audit or owner check.

Let A be finite-dimensional over k, J its Jacobson radical, and
n=id(_A A) finite. Modules and Ext in this note are on the right unless
specified. Let Z_i be the i-th cosyzygy in a minimal injective
resolution of A_A, starting with Z_0=A. Put soc^s M=ann_M(J^s),
including soc^0 M=0. Write

    H_i(s) = Ext^i_A(A/J^s,A).

If the opposite regular dimension is infinite, H_i(3) is nonzero for
every sufficiently large i. In fact the dimensions of H_i(2) tend to
infinity over any field, and those of H_i(3) tend to infinity over
every algebraic extension of a finite field. The second statement
gives a symmetry criterion over any perfect field by specialization
when J³ has an eventually periodic right resolution up to a twist.

## The maps between consecutive radical quotients

For i≥1 and s≥2 there is a right A-module isomorphism

    coker[H_i(s−1) → H_i(s)] ≅ soc^s Z_i / soc^(s−1) Z_i.       (1)

The map is induced by the projection A/J^s → A/J^(s−1); the right
action on Ext comes from left multiplication on the source. Indeed,
if I^i is the injective envelope of Z_i, evaluation at 1 identifies
the complex computing H_i(s) with soc^s I^•. Its cycles are soc^s Z_i.
Minimality makes the preceding differential kill soc I^(i−1), since
this socle is contained in the essential submodule Z_(i−1).
It follows that the boundary of any element of soc^s I^(i−1) is
annihilated by J^(s−1). All boundaries are therefore in soc^(s−1) Z_i.
The image from H_i(s−1) is precisely the image of these lower-layer
cycles, proving (1).

In particular H_i(s)=0 implies that Z_i=soc^(s−1) Z_i. Otherwise
Z_i/soc^(s−1) Z_i would have nonzero socle. More generally, if
the dimension of H_i(s) is at most h and d=dim A, then

    dim Z_i/soc^(s−1) Z_i ≤ d h.                               (2)

Indeed the socle of this quotient is the layer on the right of (1).
Any finite module with socle of dimension at most h embeds in
(DA)^h: use the cogenerator to embed its semisimple socle with at most
h copies, extend to the module by injectivity, and use essentiality
of the socle.

## A single vanishing test over an arbitrary field

Let S=A/J. The Igusa–Todorov function ψ is that of right A-modules.
Put

    b = 1 + ψ(A ⊕ S ⊕ ΩS).

Every finite-pd module M of Loewy length at most two has pd M≤b.
In the pullback of a projective cover P→top M along M→top M one
gets an exact sequence

    0 → Ω(top M) → MJ ⊕ P → M → 0.                              (3)

The first two terms belong to add(A ⊕ S ⊕ ΩS), since MJ is semisimple.
Apply the Igusa–Todorov inequality and invariance on additive closures.
The source is Igusa and Todorov, [On the finitistic global dimension
conjecture for Artin algebras](https://people.brandeis.edu/~igusa/Papers/findimV1.pdf),
Lemma 0.3(b,c) and Theorem 0.4; compare Corollary 0.6.

For any i≥max(1,n,b), the vanishing H_i(3)=0 now implies
id(A_A)=n. Indeed (1) makes Z_i have Loewy length at most two, and
Z_i has finite pd by claim 31. Hence pd Z_i≤b≤i, which suffices by
claim 8. Conversely finite id(A_A)=n makes every H_i(3) vanish for
i>n. No uniform numerical value or algorithm for ψ is required here.
Equivalently, because H_i(3)=Ext_A^(i−1)(J³,A) for i≥2, a
counterexample has nonzero regular Ext from the single ideal J³ in
every sufficiently large degree.

Over every field one also has dim H_i(2)→∞ in a counterexample. Pick
an indecomposable summand C_i of Z_i of maximal pd. Its pd tends to
infinity by claim 8. Its dimension tends to infinity by the
[bounded-dimension finite-pd lemma](2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md).
Eventually C_i is nonsimple because there are only finitely many
simple isomorphism types. In a nonsimple indecomposable C the socle
lies in CJ: a simple submodule disjoint from CJ splits by projecting
the semisimple top onto its image. Thus dim C ≤ d dim(C/soc C) by a
free surjection from lifts of top generators. Applying (2) to Z_i
at s=2 bounds dim(C_i/soc C_i) by d dim H_i(2). This proves the
claimed divergence.

## Bounded third socle layers and finite projective dimension

For a fixed finite-dimensional A over a finite field and any h, there
is a constant b_A(h) such that

    pd M finite and dim(soc³ M/soc² M)≤h  imply  pd M≤b_A(h).    (4)

The point is to bound only the part of MJ outside a semisimple
summand, allowing M itself to have arbitrarily large dimension.
As in (2), dim M/soc² M≤dh. Take a vector-space complement W to
soc² M. Since (soc² M)J is in soc M, the dimension of MJ modulo
T=MJ ∩ soc M is at most dim(WJ)≤d²h. Lift a basis of MJ/T and
let V be the submodule it generates. Then dim V≤d³h and MJ=V+T.
A complement to V∩T in the semisimple module T gives

    MJ = V ⊕ T'  with T' semisimple.

There are only finitely many isomorphism types for V over the finite
field, since its dimension is bounded and an A-action is specified
by finitely many matrices. Adjoin their representatives to the fixed
module A ⊕ S ⊕ ΩS. Equation (3) applies without any Loewy-length
assumption and now has both first terms in the additive closure of
this enlarged module. Igusa–Todorov gives (4).

Since pd Z_i→∞ in a counterexample, (4) proves that the third socle
layer of Z_i tends to infinity in dimension. Equation (1) gives this
growth even for the indicated cokernel inside H_i(3). For k algebraic
over a finite field, descend A to a finite subfield containing its
structure constants. The finite subfield is perfect, so the radical
commutes with extension: the old radical stays nilpotent and the
semisimple quotient stays semisimple. The two regular dimensions,
and the dimensions of the Ext groups and their cokernels in (1),
are unchanged by field extension. Thus the canonical growth theorem
holds over k. This does not use a single uniform bound (4) for all
modules over an infinite algebraic extension.

## Specializing an eventually twisted-periodic third radical power

Suppose A/J is separable over k (in particular k may be any perfect
field). Suppose some right syzygy M of J³ has an exact sequence

    0 → M_α → P_(p−1) → ... → P_0 → M → 0,       p≥1,            (5)

with P_j finite projective, α a k-algebra automorphism of A, and
M_α obtained by changing the right action to m·a=mα(a).
Finite pd is included by taking a zero syzygy. Then id(_A A)<∞
implies id(A_A)<∞.

Over a finite field (5) and its successive twists give a projective
resolution of J³ with uniformly bounded term dimensions. All groups
Ext^i_A(J³,A) therefore have bounded dimension, contradicting the
growth just proved in any counterexample. No order restriction on α
is used in the splicing.

For arbitrary k as in the statement, suppose a counterexample with
(5) exists. Pass to an algebraic closure. Separability ensures the
radical remains the base change of J, so both the J³ presentation
and (5) still apply. The quotient is now a product of full matrix
algebras. Use the finite equations for a GSC counterexample from
[claim 41](2026-11-18-081658-characteristics-at-fixed-algebra-dimension.md):
in the given dimension and finite-side bound n they preserve both
pd(DA_A)≤n and pd(_A DA)>n in every specialization.

Add bases adapted to J³⊂J⊂A, all structure and action constants, and
the following finite data. Record the product inclusions making J an
ideal, an exponent of its nilpotence, and a quotient isomorphism
with the split matrix algebra, including its inverse. Record that
products of three basis elements of J belong to the stated J³ and
coefficients expressing its basis by those products. These identities
ensure the specialized ideals are the actual radical and its actual
cube. Include α and its inverse, the finite projective sequence from
J³ to M, (5), splittings exhibiting all the projectives as summands
of free modules, and vector-space contractions of the augmented
exact sequences. Use the twist of the recorded action for M_α.
All this data and the counterexample equations hold over the nonzero
finitely generated subring of the field generated by their entries.
A maximal residue field is finite, by the
[prime-field specialization lemma](../../gorenstein-symmetry-counterexample/notes/2026-10-13-213906-finite-certificates-and-prime-field-specialization.md).
It retains a counterexample and a bounded-term resolution of the
actual radical cube, a contradiction. Reversing sides gives the
opposite implication with the left-module version of (5).

A bounded resolution of J³ does not follow from one-sided finite
regular dimension alone. For instance the commutative Frobenius
algebra k[x,y,z]/(x²,y²,z²) has J³≅k. Tensoring the three minimal
dual-number resolutions over k gives Betti number (i+2)(i+1)/2 in
degree i. In this example regular Ext still vanishes in positive
degrees, by self-injectivity. Thus bounding the resolution terms
and bounding the images that survive in regular Ext are different
steps. For arbitrary A the required control on these surviving
classes is open.

## Canonical implications

Claim 80 records the quotient test, its growth and the specialization
criterion. These give field-independent restrictions and a class of
positive examples. The full conjecture remains open.
