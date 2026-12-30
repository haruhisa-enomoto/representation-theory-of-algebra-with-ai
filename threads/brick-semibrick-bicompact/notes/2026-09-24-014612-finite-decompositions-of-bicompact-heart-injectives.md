# Finite decompositions of injective envelopes in bicompact hearts

Date: 2026-09-24T01:46:12+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over a field k, let (t,f) be a
bicompact torsion pair in mod A, and write

    H = f * t[-1],       G = Ind(H).

Thus G is the large HRS heart for (lim t,lim f). Let S_1,...,S_r represent
the simple objects of H, let E_i be their injective envelopes in G, and put

    E = direct-sum_i E_i,       R = End_G(E),       Delta_i = End_H(S_i).

The finite direct sum E is an injective cogenerator of G. Moreover:

1. R/rad R is isomorphic to the product of the division rings Delta_i.
2. For every M in H, its G-socle is finite and essential, and

       E_G(M) = direct-sum_i E_i^(m_i),
       m_i = dim_(Delta_i) Hom_H(S_i,M),

   up to isomorphism; the Hom space is a right Delta_i-space.
3. Hom_G(M,E) is finitely generated as a left R-module for every M in H.
4. The torsion pair is functorially finite if and only if E belongs to H,
   equivalently if and only if every E_i is finitely presented in G.
5. If A belongs to f, then E is a cotilting A-module with finitely many
   actual indecomposable summands, and E is finitely generated over
   End_A(E). The latter property is usually called finendo.

The first three assertions apply more generally to a nonzero locally
coherent k-linear Grothendieck category G for which H=fp(G) is Hom-finite,
has finitely many simple classes, and every nonzero object of H has a
simple subobject and a simple quotient. In this generality E in H still
implies that H is a length category. The converse used in (4) is specific
to the HRS setting.

The assertion that all simples of G already lie in H, including the
finite-dimensional descending-subspace argument below, was proved in
[the August note](2026-08-10-175237-phantom-socle-obstruction.md).
It is an input retained here for a self-contained proof, not new progress.
The present extension controls the injective envelopes and their basic
cogenerator. It does not prove that these envelopes are small.

## Simple quotients of finitely generated objects

A simple object of H is simple in G: any nonzero large subobject contains
a nonzero finitely generated subobject, which is finitely presented by
coherence and therefore equals the original small simple.

Let X be a nonzero finitely generated object of G. There is an epimorphism
M -> X with M in H. Its kernel K is the directed union of its finitely
generated subobjects K_lambda. Since K_lambda is a subobject of the
coherent object M, it is finitely presented. Thus M/K_lambda is a nonzero
object of H and has a simple quotient.

Inside the finite-dimensional k-space

    V = direct-sum_i Hom_H(M,S_i),

consider the descending directed family

    V_lambda = direct-sum_i { a:M -> S_i | a(K_lambda)=0 }.

Each V_lambda is nonzero. A member of minimum dimension equals every
later member, and directedness shows that it is the intersection of the
whole family. Hence a nonzero component of this intersection gives an
epimorphism X -> S_i. In particular, since every simple of G is finitely
generated, every such simple is one of the S_i.

Now take any nonzero object Y of G. Local finite generation supplies a
nonzero finitely generated subobject X of Y. Compose the epimorphism
X -> S_i with S_i -> E_i. Injectivity extends this nonzero map to Y.
Consequently E detects every nonzero object. Since E is injective, it
also separates morphisms: apply the same argument to the image of a
nonzero morphism and extend the resulting map to its codomain. Thus E
is an injective cogenerator.

## Finite essential socles and their envelopes

Fix M in H. Every simple subobject of M is an S_i, and the corresponding
multiplicity is m_i above. Hom-finiteness and finiteness of the list show
that all m_i are finite and that soc_G(M) is a finite semisimple object.

Every nonzero G-subobject U of M contains a nonzero finitely generated
subobject N. Again N is finitely presented because M is coherent. The
simple-subobject hypothesis on H gives a simple inside N. Therefore U
meets soc_G(M), proving essentiality among all large subobjects.

The finite direct sum of the envelopes E_i^(m_i) is injective and is an
essential extension of soc_G(M). Uniqueness of injective envelopes now
gives (2). In particular M embeds into E^m for some finite m. Applying
Hom_G(-,E) to this monomorphism gives a surjection of left R-modules

    Hom_G(E^m,E) = R^m -> Hom_G(M,E).

This proves (3). No injectivity assertion about an infinite direct sum
of E_i is used.

## The endomorphism ring

The socle of E is S = direct-sum_i S_i, and S is essential in E.
Restriction to the socle gives a surjective ring homomorphism

    R -> End_G(S) = product_i Delta_i.

Surjectivity follows by extending each morphism S -> S -> E across
S -> E, using injectivity of E.

An endomorphism of E that is invertible on S is invertible on E. Indeed,
its kernel is zero by essentiality. The resulting monomorphism E -> E
splits, since E is injective, and its image contains S. Essentiality then
forces the complementary summand to vanish.

If h kills S, then 1-gh restricts to the identity on S for every g in R,
so 1-gh is invertible. Thus the kernel of restriction lies in rad R.
Conversely the radical maps to zero in the semisimple quotient. This
proves (1). In particular R is semilocal. The decomposition of E into
the finite list of pairwise nonisomorphic indecomposable injectives also
shows that R is semiperfect.

## Smallness and the cotilting interpretation

Suppose E belongs to H. The exact faithful contravariant functor
Hom_G(-,E) then takes every M in H to a finite-dimensional k-space.
Its dimension is a positive additive integer-valued function on H.
Every strict subobject chain of M has length bounded by this dimension,
so M is both artinian and noetherian. Therefore H is a length heart and
the torsion pair is functorially finite.

Conversely a functorially finite torsion pair has a heart equivalent to
mod Gamma for a finite-dimensional algebra Gamma. Its Ind-completion is
Mod Gamma, whose basic injective cogenerator is finitely presented.
This proves (4). It is an equivalent-strength reformulation of the
remaining Asai problem, not a resolution.

Assume now A is in f. The lifted torsion-free class is faithful and
definable and is a 1-cotilting class over A. Its heart injectives are
exactly Prod(C), regarded as A-modules, for a cotilting module C. Thus
E is an A-module. Since both E and C are injective cogenerators of G,
their product-summand classes agree; E is an equivalent cotilting module.
The identifications

    R = End_A(E),       Hom_G(A,E) = Hom_A(A,E) = E

and (3), applied to A in H, show that E is finendo. This proves (5).
For a general torsion pair, the injective objects of G should remain
heart objects; no identification with A-modules is asserted here.

## Source checks and the unresolved transfer

- Saorin, *On locally coherent hearts*, arXiv:1605.02658v2, source
  `arxiv-source.tex`, lines 488--502: the heart of the direct-limit lift
  of a torsion pair in fp(G) is locally coherent, with the restricted
  small heart as its finitely presented objects. Apply this to Mod A
  and shift his convention to H=f*t[-1].
- The bicompactness criterion and the equivalence between functorial
  finiteness and a finite-dimensional module heart are checked in
  [the HRS-heart note](2026-08-10-111013-hrs-heart-and-neighbor-transfer.md).
- Angeleri Hugel--Herzog--Laking, *Simples in a cotilting heart*,
  arXiv:2205.11883v2, source `Simples_in_a_cotilting_heart_final.tex`,
  lines 390--404 and 581--619: a cotilting module is an injective
  cogenerator of its heart, and the injectives are its product summands.
  The faithful-quotient use of this statement is also checked in
  [the minimal-cover note](2026-09-24-004129-semilocal-cosilting-covers-and-critical-multiplicities.md).

The semilocal ring R in this note is not the ring End_A(C_0) from the
minimal approximation p:C_0 -> DA. In the cotilting case C_0 belongs
to Prod(E), but that fact does not give a finite actual decomposition
of C_0. Products can have additional injective summands, and the argument
above only bounds injective envelopes of finitely presented objects.
Likewise finendo means finite generation of E over its endomorphism
ring; it does not give finite generation of D(E) over that ring.

Thus the direct-finiteness and semilocality criteria for the canonical
cover in Claim 142 cannot be applied merely by replacing C_0 with E.
Neither finite presentation of E nor the needed transfer to C_0 has
been established from bicompactness. All full campaign targets remain
open.

## Canonical implications

Claim 9 now includes the finite basic injective cogenerator, its
semilocal endomorphism ring, and the finite decompositions of injective
hulls of small heart objects. For a cotilting heart E is a finendo
cotilting module with finitely many actual indecomposable summands.
The unresolved issue is its smallness; semilocality of this basic object
is already available and is not the missing approximation-ring condition.
