# Infinite bricks and projective maps with finite kernel and cokernel

Date: 2026-11-18T11:56:27+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check

Use left modules. A map is Fredholm if its kernel and cokernel are
finite-dimensional over the ground field k. Say two modules are related
by finite modifications if there is a finite zigzag of such maps between
them. This makes sense in Mod A even for modules of arbitrary dimension.

## A rank test over a brick-finite algebra

Let B be a finite-dimensional brick-finite algebra over an infinite field.
If infinite B-modules Y and X are related by finite modifications, then
Hom_B(Y,X) contains maps of arbitrarily large rank or a map of infinite
rank. Rank here is k-dimension of the image.

First suppose Hom(Y,X)=0. The big torsion class of modules with zero
Hom to X equals Gen P for a finite P, by [Angeleri Hügel, Marks and
Vitória, the theorem on arbitrary torsion classes in Mod B](https://arxiv.org/abs/1801.04312v1),
source lines 563–570. Its torsion radical sends a module V to the sum
of images of maps P → V. It preserves Fredholm maps. In fact Hom(P,s)
has finite-dimensional kernel and cokernel whenever s is Fredholm.
Factor s through its image and use the Hom sequence and finite
dimensionality of Ext¹(P,ker s). The missing maps P → codom s can
therefore be represented by finitely many maps modulo lifts. Their
images contribute at most finitely many copies of P to the cokernel
of the map of traces. The kernel lies in ker s. Applied to the zigzag,
the radical would relate Y to zero by finite modifications, which
would make Y finite.

Next suppose all ranks are bounded. Choose f:Y → X of maximal rank r.
For every h:Y → X one has h(ker f) contained in im f. Otherwise choose
y in ker f with h(y) outside im f and choose r vectors whose images
under f are a basis for im f. On their span together with y, some
(r+1)-minor of f+t h has nonzero coefficient of t, by taking the
first r image coordinates and a linear functional annihilating im f
and nonzero on h(y). At some t in the infinite field its rank exceeds r.

Take a finite submodule L of Y mapping onto im f and a finite-codimensional
submodule X' of X disjoint from im f. To obtain X', embed im f into a
finite sum of copies of the injective cogenerator DB and extend that
embedding to X. Any morphism Y/L → X' induces a map h:Y → X that kills
L and maps ker f into X' intersect im f = 0. Since Y=L+ker f, it is
zero. The modules Y/L and X' are still infinite and related by finite
modifications. This contradicts the zero-Hom case.

## Finite-dimensional ring epimorphisms

Let A → B be a ring epimorphism of finite-dimensional k-algebras with
B brick-finite, and let j be restriction. No infinite A-brick G is
related by finite modifications to any jL. Suppose otherwise. Write
j* for induction B ⊗_A − and j! for coinduction Hom_A(B,−). Both
preserve Fredholm maps, by factoring the map through its image. For j*
use finite dimensionality of Tor₁ᴬ(B,coker s), and for j! use that of
Ext¹_A(B,ker s), in addition to the degree-zero finite terms.

The unit η:G → j j*G and counit ε:j j!G → G are Fredholm. They are
isomorphisms on jL by full faithfulness. Naturality then propagates
the assertion along the zigzag, using two-out-of-three for maps with
finite kernel and cokernel. The same zigzag after induction and
coinduction relates Y=j*G and X=j!G to L over B, so both are infinite
and related by finite modifications.

For every h:Y → X, the endomorphism ε (jh) η of G is zero. If it were
nonzero it would be invertible, making G a direct summand of jX.
Restriction along a ring epimorphism is fully faithful and its image
is closed under direct summands. This would make G an infinite brick
over B, contrary to [Sentieri's theorem](https://arxiv.org/abs/2011.09253v1).
It follows that the rank of every jh is at most
dim coker η + dim ker ε. Restriction preserves the underlying vector
space. This contradicts the rank test. No homological ring-epimorphism
hypothesis was used.

## Application to the all-wide criterion

Let k be algebraically closed. Suppose A satisfies P(A), that every
wide subcategory of mod A is functorially finite, and suppose every
proper wide algebra model is brick-finite. These are the hypotheses
of a minimum-rank counterexample from [Claim 32](../CLAIMS.md#32-the-all-wide-approximation-property-passes-to-quotients-corners-and-wide-module-categories).
For every infinite A-brick G and every nonisomorphism σ of finite
projectives, Hom_A(σ,G) has infinite-dimensional kernel or cokernel.

To prove this, suppose its kernel and cokernel are finite. The nonzero
two-term complex of σ then has finite-dimensional derived Hom to G in
every degree. Complexes with this property are closed under summands
and two-out-of-three in triangles. P(A) implies E-finiteness, so
[Claim 19](../CLAIMS.md#19-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories)
gives a nonzero two-term presilting U in the two-term thick closure
of the complex of σ. In particular Hom(U,G) and Hom(U,G[1]) are
both finite-dimensional.

Put M=H⁰(U), N=H⁻¹(νU). The two finite Hom conditions are equivalent
to finite dimensionality of Hom_A(M,G) and Hom_A(G,N), using the
finitely generated projective adjunction as in the [separating weight
argument](2026-11-18-115428-infinite-bricks-and-real-separating-weights.md).
Let Y be the trace of M in G and Z the intersection of kernels of all
maps G → N. Then Y and G/Z are finite-dimensional. Presilting gives
Hom(M,N)=0, so Y is contained in Z.

The torsion class Fac M and torsion-free class Sub N are functorially
finite. Their large extensions have halves Gen M and Cogen N respectively,
where Cogen uses products. In particular Y is the torsion radical for
Gen M and Z the torsion radical for the pair with torsion-free half
Cogen N. Therefore Z/Y is in M-perp, as a submodule of G/Y, and in
left-perp N, as a quotient of Z. It belongs to the large Jasso
perpendicular at U. This is the restriction image of a finite ring
epimorphism by the [universal-localization theorem](2026-09-23-225422-all-wide-approximation-makes-universal-localizations-finite.md).
Its small model has rank strictly below that of A and is brick-finite
by hypothesis. But G ← Z → Z/Y is a finite modification, contrary
to the result for ring epimorphisms.

For example, an infinite brick in these hypotheses cannot have a
Fredholm action between two different vertex spaces induced by a path,
or by any rectangular matrix of paths between sums of projectives.
The new test allows finite-dimensional errors on both sides. It leaves
open whether one can always find an infinite brick passing such a test
in a putative counterexample.
