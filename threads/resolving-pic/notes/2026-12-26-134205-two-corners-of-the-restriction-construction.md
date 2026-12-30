# Two simultaneous corner transports and the adjunction between them

Date: 2026-12-26T13:42:05+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Use a complete hereditary pair (C,V) over a basic finite-dimensional
algebra A over an algebraically closed field, with basic core T.
Write p=s(A), i=|T| and D for vector-space duality. Put

    B=End_A(T)ᵒᵖ,   H=Hom_A(T,−),    Y=H(V),    Z=D Hom_A(C,T).

Thus (Y,Z) is the [counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
over B. Let N be any finite basic C-object containing the summands
of A and T, with n=|N| and R=End_A(N) without an opposite.
Use the [adjoint approximations](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md)

    0 → G → F → Id → 0,       W ⊣ F,         Q ⊣ G.

Here F is an exact special precover and G its kernel. On C we have
a short exact sequence Id → W → Q split on each object, with the
first map adjoint to F → Id. On C, G takes values in add T and Q
in proj A, both exact for the respective split structures. All four
functors preserve add N.

View left R-modules as covariant additive k-linear functors J on add N,
using evaluation at N. Write

    P_X=Hom_A(X,−)|add N,       I_X=D Hom_A(−,X)|add N     (X in add N),
    ΦY₀=D Hom_A(−,Y₀)|add N                              (Y₀ in V),
    a(J)=JF,                  b(J)=JW.

Then a ⊣ b. Consider the four classes

    L = {J : aJ projective},       U  = add b(mod R),
    L' = add a(mod R),             U' = {J : bJ injective}.

The first row is the pair from the
[restriction construction](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md)
after Morita equivalence. Indeed restriction along R→End_A(FN) becomes
J↦JF and its right adjoint becomes J↦JW.

## The conclusions

Both rows are complete hereditary pairs. They are simultaneously
[relative induction](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md)
and [relative coinduction](2026-10-21-082422-relative-coinduction-and-periodic-transport.md)
from the two different corners at A and T.

    U  = {J : D J(A) belongs to C},
    L' = {J : D J(T) belongs to Z}.

The exact fully faithful Φ embeds Vᵒᵖ as L∩U'. There are also
L∩L'=proj R and U∩U'=inj R. Every minimal first syzygy in L and
minimal first cosyzygy in U' belongs to ΦV. The other intersection
L'∩U is left unspecified.

The following table counts the indecomposable types.

    category        projective       injective      common
    L                   n             n+i−p           u
    U                 n+i−p             n             i
    L'                  n             n+p−i           p
    U'                n+p−i             n             v

The common columns for U and L' are add ΦT and add P_A, respectively.
Here u counts X in ind N with D Hom_A(X,A) in C, and v counts X in
ind N with H X in Z. These follow by applying the corner descriptions
to P_X and I_X.

The adjunction restricts to exact functors

    a : U → L',              b : L' → U

preserving both projectives and injectives, with objectwise splittings

    baJ ≅ J ⊕ I     for J in U,         I in add ΦT,
    abJ ≅ J ⊕ P     for J in L',        P in add P_A.

The unit and counit induce inverse equivalences U/[ΦT] ≃ L'/[P_A].
In particular this adjunction identifies the additive quotients by
the common projective-injectives while the numbers of those common
types are precisely i and p.

## Two exact functors with finite values

Precomposition a is exact and preserves projectives since
a(P_X)=P_{WX}. It has exact right adjoint b. On a representable
the adjunction is Hom_R(P_{WX},J)=J(WX), so presentations give
the general case. In particular b preserves injectives.

For every J the two functors JG and JQ belong to ΦV. Indeed H G is
exact on mod A since G takes values in V, and takes C to proj B.
Its right adjoint K is exact and takes all B-modules into V, by
applying H G to projective resolutions in C and using adjunction.
On add N the identities are

    JG = Φ(K D J(T)),              JQ = Φ(G D J(A)).

For the first identity use JG(X)=J(T)⊗_B H G(X) and adjunction.
For the second use JQ(X)=J(A)⊗_A Q(X) and Q ⊣ G. Both balanced
tensor evaluations follow first on the additive generators and
then on their summands.

The functor Φ on Vᵒᵖ is fully faithful since add N contains A.
Indeed a transformation of the undualized restricted Hom functors
is determined on every object by its value at A, using all maps from
A, and that value is an A-linear map. It is exact by orthogonality.
It takes ambient injectives over A to add P_A. On V we have

    a(ΦY₀) in add P_A,        b(ΦY₀)=Φ(FY₀) in add ΦT.           (1)

For a, the functor D Hom_A(F(−),Y₀) on mod A is exact. An exact
covariant functor to finite vector spaces is a tensor with a projective
right module by the finite presentation formula, hence representable
by a projective left module. For b use adjunction and FY₀ in add T.
The objects of add ΦT are ambient injectives over R.

## Both pairs and their corners

Applying J to the two objectwise split sequences on add N gives

    0 → J → bJ → JQ → 0,                                      (2)
    0 → JG → aJ → J → 0.                                      (3)

The projectivity and injectivity tests make L resolving and U'
coresolving. For all m≥0,

    Extᵐ_R(aJ,M) = Extᵐ_R(J,bM).

Thus L is orthogonal to U and L' is orthogonal to U' in positive
degrees. By (1), sequence (2) is a special preenvelope for the
first pair and (3) a special precover for the second. For a special
precover in the first row take an ambient projective presentation,
preenvelop its kernel by (2), then push out the kernel inclusion.
The new middle term is an extension of a ΦV-object by a projective,
and the kernel of its map to the target belongs to U. Dually take
an ambient injective copresentation and pull back along (3) on its
cokernel for the second row. Splitting gives the perpendicular
equalities and

    L  = add(proj R * ΦV),         U' = add(ΦV * inj R),         (4)

where the left factor in a star is the subobject. This proves
completeness and heredity. The same sequences show that every
J in U splits off bJ, and every J in L' splits off aJ. This proves
L∩L'=proj R and U∩U'=inj R.

For Y₀ in V use its ambient injective resolution and a resolution
in V by add T. Applying Φ gives a projective resolution of ΦY₀
by add P_A, and an injective coresolution by add ΦT. Evaluation on
the two generators now gives

    Extᵐ_R(ΦY₀,J) = Extᵐ_A(D J(A),Y₀),
    Extᵐ_R(J,ΦY₀) = Extᵐ_B(HY₀,D J(T)).

In the second formula H takes the add T resolution to a projective
resolution over B. These formulas with (4) prove the corner descriptions
of U and L'.

## Syzygies and multiplicities

For J in L sequence (3) gives a projective epimorphism with kernel
in ΦV. Its minimal syzygy therefore lies in ΦV. Dually use (2)
for U'. On ΦV the minimal syzygy corresponds to minimal cosyzygy
in V, and conversely. This follows from full faithfulness, exactness
and the identifications of the boundary objects.

An object J in L belongs to ΦV exactly when its projective cover
uses only add P_A. One direction follows from the projective
resolutions above. Conversely the kernel inclusion is a monomorphism
ΦY₀→ΦI with I injective over A. The corresponding map I→Y₀ is
epic by evaluation at A and surjective on Hom_A(T,−) by evaluation
at T. Its kernel belongs to V. Indeed take a V-deflation T₀→Y₀
with T₀ in add T and factor it through I. The kernel of I⊕T₀→Y₀
belongs to V by projection onto I and splits as the desired kernel
plus T₀. Exactness of Φ gives J in ΦV. Equivalently J belongs to ΦV
if and only if aJ belongs to add P_A, by (1) and (3). For every J
in L the redundant projective summands in (3) lie in add P_A.

Every ambient injective I_X is generated by add P_A. Indeed if S
is a simple at a summand of N outside A, a map I_X→S dualizes to
a transformation into Hom_A(−,X) vanishing at A, necessarily zero
since A is a generator. By (4) this generation holds on all U',
proving L∩U'=ΦV. Dually every ambient projective P_X embeds in
add ΦT using an inflation into add T on the variable objects of
add N to see that the socle is supported on T. More explicitly,
a map S→P_X from a simple vanishing on T must be zero by naturality
for these inflations. By (4) this socle property holds on all L.

The injectives of L in ΦV are precisely add ΦT. They are ambient
injectives, and the converse follows by exactness and full
faithfulness of Φ. For a summand X of N outside A, apply a to (2)
for P_X. The sequence splits since the cokernel is projective in
add P_A. Also aP_X=P_{WX}=P_X⊕P_{QX} with P_{QX} in add P_A.
Consequently bP_X has exactly one indecomposable summand E_X outside
ΦV, of multiplicity one, characterized by

    aE_X ≅ P_X ⊕ P',          P' in add P_A.

These labels are distinct and exhaust the remaining injectives.
Indeed for any injective J of L take its projective cover P→J.
Applying b gives a deflation bP→bJ with kernel in U and target in L
by (2). Thus bJ splits off bP, and J splits off bJ. This gives
n−p+i injective types. The redundant injective summands of (2)
for any J in L belong to add ΦT, as the cokernel lies in ΦV.
Applying a to (2) again shows the multiplicity of E_X in the minimal
injective envelope equals the multiplicity of P_X in aJ, hence in
the minimal projective cover of J by (3).

For the opposite count use the corner descriptions and the
[relative transport count](2026-10-21-082422-relative-coinduction-and-periodic-transport.md).
Coinduction on the T-corner starts with the pair (D Z,D Y) over Bᵒᵖ
having p core types. The corner of the regular projective R-module
restricts to Hom_A(N,T) in D Z, as required. It gives n−i+p core
types in L'. By the socle property of L, the ambient injectives in
L are exactly add ΦT. By the generation property of U', the ambient
projectives in U' are exactly add P_A. These are the asserted common
types in U and L'.

## The restricted adjunction

An object J in U has D J(A) in C. Thus JQ belongs to add ΦT, and
(2) splits. Applying b to (3) gives a split sequence since b(JG)
is an ambient injective in add ΦT by (1). This proves baJ≅J⊕I
with the indicated complement. In fact the composite of the unit
J→baJ and the map baJ→bJ induced by (3) is (2), by adjunction.
Thus the unit has that complement. For J in L', D J(T) belongs to Z,
so K D J(T) is injective since H G is exact into Y. Then JG lies
in add P_A and (3) splits. Applying a to (2) gives a split sequence
since a(JQ) belongs to add P_A. The composite aJ→abJ→J using the
counit is (3), giving the asserted splitting with its complement.

The restricted functors are exact. By adjunction a preserves
projectives of U and b preserves injectives of L'. If J is an ambient
injective then baJ is injective by the splitting. Hence aJ is
an injective of L' by the defining test for U'. Likewise b sends
ambient projectives to projectives of U by the other splitting.
This proves preservation in both directions and gives the equivalence
on the stated additive quotients by the unit and counit.

## Canonical implications

The Morita restriction construction realizes a simultaneous pair of
corner transports. It also yields an exact adjoint pair identifying the
quotients of a coresolving and a resolving class over the same algebra
by their respective projective-injective objects. Both exact categories
have injective count minus projective count p−i. Equality of the two
common counts in this setup remains equivalent to the original question.
