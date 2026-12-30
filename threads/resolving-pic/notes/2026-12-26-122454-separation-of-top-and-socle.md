# Separating top and socle and retaining the discrepancy

Date: 2026-12-26T12:24:54+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically
closed field k, J its radical, and S the sum of the simples. Let C be
a contravariantly finite resolving subcategory of finite left A-modules.
Write δ for the injective count minus the projective count.
Put

    B=A/{a:Ja=0},           D=A/{a:aJ=0},
    Λ = [ B  0 ]
        [ J  D ].

The bimodule in the lower left corner uses ordinary multiplication.
The functor

    ΦM = (M/soc M, JM, μ_M),    μ_M:J⊗_B (M/soc M) → JM

uses the multiplication map. We prove that the full additive image
ΦC in mod Λ is extension closed and functorially finite. For the
inherited exact structure it has a projective generator and the same
discrepancy as C. Both diagonal algebras have strictly smaller Loewy
length when A is nonzero. The category ΦC need not be resolving
in mod Λ.

## The full image and arbitrary extensions

A Λ-module is a triple (U,V,μ) with μ:J⊗_B U→V. The image of
all modules under Φ is characterized by μ being epic and its adjoint
U→Hom_D(J,V) being monic. Write W for this class. It is extension
closed by right and left exactness, respectively, or by chasing
the two short exact sequences at the components of the triples.

For reconstruction define an A-linear map ρ:V→U by
ρμ(a⊗u)=au for a in J. This is well defined because

    μ(b⊗Σ a_i u_i) = b Σ μ(a_i⊗u_i)

for b in J, and the adjoint of μ is monic. It also gives
μ(b⊗ρv)=bv. Choose vector-space splittings at the vertices over
the semisimple vertex algebra. Form a vector space M with an inclusion
j:V→M and a surjection q:M→U such that qj=ρ. This can be done
using V plus a complement of the image of ρ in U. Give M the radical
action

    a m = j μ(a⊗q m).

The two identities for ρ show associativity, that j and q are
A-linear, and that JM=jV and soc M=ker q. This proves the
characterization. More generally any such factorization of ρ works,
and a change in multiplicity beyond the minimal one adds simple
summands.

A morphism of triples commutes with ρ. Its components extend to a
linear map between the intermediate spaces M, by prescribing the
map on jV and lifting on a complement using q. The action formula
makes the lift A-linear. Thus Φ is full. Its kernel on morphisms
consists precisely of maps factoring through semisimple modules,
as these are the maps killing JM and landing in the target socle.
In particular every indecomposable nonsimple maps to an indecomposable,
and Φ identifies two nonsimple indecomposables only if isomorphic,
by locality of their endomorphism rings.

A short exact sequence of triples in W with outer terms ΦY and
ΦX lifts to a short exact sequence Y→Z→X preserving both tops
and socles. Indeed, split the two component sequences over the
vertex algebra, writing the middle ρ as

    [ ρ_Y    b  ]
    [  0    ρ_X ].

Take Z=Y⊕X as a vertex space. Use j_Z diagonal with entries j_Y,j_X
and q_Z upper triangular with diagonal q_Y,q_X. The off-diagonal
entry X→Y/soc Y is chosen to restrict to b on JX. Thus q_Z j_Z
equals the prescribed middle map, and q_Z is epic and j_Z monic.
The same radical action formula now makes Y→Z→X a short exact
sequence lifting the original one. Exactness on radicals follows
from the j maps and exactness on socles from the q maps. Conversely
any such short exact sequence goes to a short exact sequence by Φ.
This proves extension closure for ΦC, since we can take X,Y in C.
Summand closure follows from the description on indecomposables.

## Approximation finiteness


For N arbitrary the contravariant functor
Hom_Λ(Φ(−),N) on mod A is finitely presented. Indeed the vertex
functors M↦M/soc M and M↦JM are finitely presented covariant
functors to vector spaces. The first is a cokernel and the second
an image, using the multiplication maps of finitely many radical
elements on the underlying vector space functor and its resulting
kernel soc. The category of finitely presented functors on mod A
is abelian and duality exchanges its two variances. Take an injective
copresentation of N over Λ. Applying Hom from Φ(−) realizes the
claimed functor as the kernel of a map of sums of dual vertex
functors. Similarly Hom_Λ(N,Φ(−)) is finitely presented using a
projective presentation of N. A finite representable surjection
therefore gives approximations for W in both directions by Yoneda,
and composing with Φ of C-approximations gives approximations for ΦC
by fullness.

## Exact generators

Use on C the exact structure given by those short exact sequences
preserved by Hom(S,−) and Hom(−,S). These are precisely the sequences
preserving tops and socles. This is a proper exact structure tested
by finitely many objects of C. Indeed let S→L and R→S be minimal
C-approximations. For any Y in C the maps

    Ext¹(L,Y) → Ext¹(S,Y),       Ext¹(Y,R) → Ext¹(Y,S)

are injective. For the first, if the extension splits on S, the lift
of S→L factors through L by extension closure. Minimality makes the
resulting endomorphism of L invertible, proving splitting. The dual
argument gives the second. Thus the required tests are equivalent
to Hom(L,−) and Hom(−,R). Using relative AR duality to convert the
second to a test on the left gives a finite projective generator,
namely A⊕L⊕τ_C⁻¹R, omitting injective inputs. The
[relative approximation argument](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md#relative-injective-tests)
or the dualizing realization supplies a finite injective cogenerator.

Applying Φ to the deflations from this projective generator gives
epimorphisms with kernels in ΦC. Its image is projective there since
all extensions ending in the image lift to extensions with that
specified last term in C, proper by the top and socle conditions,
and those extensions split. The dual argument gives the injectives.
Every simple in C was made both projective and injective by the tests.
These simples are exactly the indecomposables lost under Φ, so the
difference of the two counts is unchanged. Finally the change to
proper conflations on C preserves the discrepancy by the intrinsic
AR translation argument of the [finite deletion note](2026-12-26-115644-discrepancy-under-finite-additive-changes.md).

## Canonical implications

An unequal pair leads to a full extension-closed functorially finite
subcategory in an algebra with two smaller diagonal algebras, with
all tops on the first and all socles on the second block. The
off-diagonal bimodule retains the multiplication of the original
radical. Repeating the construction need not lower the total Loewy
length, so this does not itself prove counting by induction.
