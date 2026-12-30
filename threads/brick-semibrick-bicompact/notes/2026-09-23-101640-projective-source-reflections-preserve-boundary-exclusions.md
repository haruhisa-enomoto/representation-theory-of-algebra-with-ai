# Projective source reflections preserve boundary exclusions

Date: 2026-09-23T10:16:40+09:00
Agent: /root
Status: proved/agent

## Result and scope

Adding a free source vertex cannot repair an excluded canonical brick
by coinducing that brick to the new algebra. Dually, free sink induction
cannot repair it. This applies to either canonical boundary, over any
field, and can be iterated. It closes the construction which prepends
identity arrows to an excluded augmentation brick while delaying all
positive generators to later vertices.

The mechanism is an elementary derived reflection. It transports the
relevant bicompact torsion pairs and their canonical labels, then allows
restriction to the old vertex quotient. It does not assert that Asai's
conjecture is invariant under arbitrary one-point extensions or arbitrary
derived equivalences. None of the eight full campaign nodes is settled.

## Two triangular algebras and their reflection

Let C be a finite-dimensional k-algebra and P a finite-dimensional
projective right C-module. Put P*=Hom_C(P,C), a projective left C-module,
and let

    A_+ = [[k,P],[0,C]],       A_- = [[C,P*],[0,k]].

All modules in this note are finite-dimensional right modules. Write
E(N)=Hom_C(P,N), an exact functor to k-vector spaces. The usual
isomorphism N tensor_C P* = E(N) identifies the module categories as

    mod A_+:  (X,N, alpha:X -> E(N)),
    mod A_-:  (N,Y, beta:E(N) -> Y).                       (1)

Sequences are exact componentwise. The new simple S=(k,0) of A_+ is
injective. The new simple S'=(0,k) of A_- is projective. When C is a
split bound-quiver algebra and P is a sum of vertex projectives, A_+
adds a source with the indicated free arrows, and A_- reverses those
arrows to a new sink. Only the old relations are retained.

There is a triangle equivalence

    Rf:D^b(mod A_+) -> D^b(mod A_-)                       (2)

which sends a complex of triples (X,N,alpha) to

    (N, Cone(alpha), E(N) -> Cone(alpha)).                (3)

The last map is the cone inclusion. Its inverse sends (N,Y,beta) to

    (Cone(beta)[-1], N, Cone(beta)[-1] -> E(N)).           (4)

These formulas are a proof, rather than an appeal to a reflection
theorem for hereditary algebras. Exactness of E makes both constructions
preserve componentwise quasi-isomorphisms. They are compatible with
shifts and mapping-cone triangles. The standard cone triangle gives
natural quasi-isomorphisms between each composite and the identity.
Explicitly, take Cone(alpha)=E(N) direct-sum X[1] and use the negative
projection in (4). The unit at the new source is
x |-> (0,x,-alpha x) in E(N)[-1] direct-sum X direct-sum E(N).
The counit at the new sink is (v,y,w) |-> beta(v)+y on
E(N) direct-sum Y direct-sum E(N)[1]. At the old C-component both
are identities. These are chain maps respecting the new arrows;
their extra cone components are contractible, so they are quasi-isomorphisms.
Thus the constructions descend to mutually inverse triangle functors.
No condition on the global dimension of C is used.

In particular,

    Rf(S)=S'[1].                                         (5)

For a module M=(X,N,alpha) with alpha injective, Rf(M) is the module
(N,coker alpha,beta), with beta the quotient map. Every A_+-module
splits as a sum of such an M and copies of S: ker alpha is a submodule
supported at S and splits because S is injective. Dually every
A_--module is a sum of a module with beta surjective and copies of S'.

## Transport of bicompact pairs and canonical labels

Let (T,F) be a torsion pair in mod A_+ with S in T. Its HRS heart is

    H=F*T[-1].

If M belongs to F, then Hom(S,M)=0, so its alpha is injective and
Rf(M) is an ordinary A_--module. Every M in T is a direct sum of
copies of S and a member of T with injective alpha. Consequently
Rf(M[-1]) is a sum of copies of S' and shifted ordinary modules.
It follows that Rf(H) is a bounded heart whose objects have ordinary
cohomology only in degrees 0 and 1. The HRS correspondence therefore
gives a torsion pair (T',F') with

    Rf(H)=F'*T'[-1],       S' in F'.                      (6)

The inverse construction applies to every torsion pair on A_- with
S' in its torsion-free half. Indeed such a torsion module has no
S' quotient and hence has surjective beta, while an arbitrary module
splits off its S' quotient because S' is projective. Applying (4)
places its heart in the same two-degree window over A_+.

The two constructions preserve and reflect bicompactness and functorial
finiteness. The [HRS criterion](2026-08-10-111013-hrs-heart-and-neighbor-transfer.md)
identifies bicompactness with finitely many heart simples together with
a simple subobject and simple quotient in every nonzero heart object.
These are invariant under the equivalence of hearts. The same criterion
identifies functorial finiteness with the heart being a length category,
which is also invariant.

There are explicit canonical boundary formulas. Write D,U for the
lower and upper labels of T, and D',U' for those of T'. For a module
with injective alpha, write r(M) for the ordinary module Rf(M). Then

    D' = {r(B): B in D, B != S},
    U' = {r(U_0): U_0 in U}
           union ({S'} if S belongs to D, otherwise empty). (7)

To verify the formula, a brick other than S cannot have a nonzero
S-summand, so its alpha is injective. Upper labels lie in F and hence
also have injective alpha. The heart simples are D[-1] together with U.
Apply (5) and the equivalence of hearts to this list. This proves (7),
including the condition determining whether S' itself is a heart simple.
The converse formulas follow from (4).

## Coinduction cannot restore an excluded label

The exact right adjoint to deletion of the new source is

    R(N)=(E(N),N,id).                                     (8)

It is fully faithful. In particular R(B) is a brick whenever B is a
C-brick. Formula (3) gives

    Rf(R(B)) = B                                         (9)

in the derived category, where B on the right is the A_--module
supported on the old vertices.

**Theorem.** If R(B) is a lower, respectively upper, canonical label
of a bicompact torsion pair over A_+, then B is a lower, respectively
upper, canonical label of a bicompact torsion pair over C.

If E(B)=0, R(B) is already supported on the old quotient C, so this
is the [quotient-label theorem](2026-09-23-040809-canonical-labels-under-quotients-and-corners.md).
Suppose E(B) is nonzero. There is an exact sequence

    0 -> (0,B) -> R(B) -> S^(dim E(B)) -> 0.              (10)

If R(B) is a lower label, it belongs to T; quotient closure puts S
in T. If R(B) is an upper label, every proper quotient of that label
belongs to T, by its minimal-extending property. The quotient in
(10) is proper because B is nonzero, so again S belongs to T.

We may therefore apply (6). Equation (9) and the heart-simple
interpretation of the labels show that B is a canonical label on the
same side over A_-. Its new-vertex component is zero. Restrict the
reflected pair to the vertex quotient C. Claim 82 preserves
bicompactness, and the quotient-label theorem preserves this B and
its boundary. This proves the theorem.

Applying k-duality proves the sink version: for the exact left adjoint

    L(N)=(N,E(N),id) in mod A_-,                          (11)

a bicompact completion retaining L(B) on either boundary would give
one retaining B on that same boundary over C. Duality switches the
boundary twice in this assertion. The projectivity assumption becomes
the corresponding injective coextension hypothesis; it is not a claim
for arbitrary triangular bimodules.

The preceding implications can be repeated after any finite sequence
of these source coinductions and sink inductions. They also combine
with the existing quotient and endpoint-corner transports.

## Application to delayed augmentation bricks

Start with any augmentation brick excluded by Claims 115 or 130. If j
is its one-dimensional source vertex, take P=P_j and add a new free
source a with its single arrow a->j. Coinduction gives the same old
brick, a one-dimensional new space and an identity new arrow. The
complete model of its filtered category is unchanged: every filtered
object has that arrow invertible, and normalization identifies it with
the original filtered category.

The new proper radical starts one vertex earlier. Maps from its
projective-cover kernel to its radical land in the later old tail,
so they need not be epic. This invalidates a direct use of that
particular sufficient hypothesis in Claim 130, but it does not supply
a canonical completion. The theorem above transports any hypothetical
completion back to the already excluded original brick. Repeated
identity prefixes and the dual suffixes are excluded in every length.
The same conclusion applies to the more general coinductions (8) and
inductions (11), even when their new vertex dimensions exceed one.

## Relation to open filtered partners

The graph-algebra proof itself applies to an arbitrary open module U,
not only an open brick. In its notation, the stabilizer of the section
is End_A(U)^x, which is open in End_A(U). The orbit dimension is
dim End_C(U|C)-dim End_A(U), and openness makes it equal to hw.
The kernel of D is End_A(U), so D is still onto. Every later step of
the [graph proof](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
uses this surjectivity and the Hom--Ext perpendicularity, not brickness
of U. Its coefficient, nilpotence and tangent-detection conclusions
therefore hold unchanged.

For a canonical lower B and upper semibrick U, every object of Filt(U)
is in the Hom--Ext perpendicular of B. Thus an open object in that
wide category is an allowed detector. What remains unproved is the
existence of a single such open object detecting every direction in
Ext^1(B,B). A finite set of separate open detectors does not automatically
give one open direct sum: cross extensions can destroy openness.

## Canonical implications

Claim 132 records reflection and preservation of boundary exclusions.
Claims 115 and 130 retain their original general hypotheses, with
the open-partner statement of Claim 130 enlarged from bricks to modules.
Their excluded bricks cannot be repaired by the projective source
coinductions or injective sink inductions described here. This includes
the previously contemplated free identity prefixes and suffixes.

The full Asai assertion and the other seven nodes remain open. The
general open-detector existence problem above is not resolved by this
transport theorem. No new computation or data artifact is used.
