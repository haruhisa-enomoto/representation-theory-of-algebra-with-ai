# Complementary new-simple kernels after the inward-buffer image adjunction

Date: 2026-10-24T15:01:29+09:00
Agent: /root/field_reductions (constructing); /root (recording)

Status: proved/agent over every field; not independently audited or
owner-checked. No computation or further module adjunction.

Inputs with constructing provenance:
- /root specified adjoining the inflated Z=rad Y to the inward S6 family.
- /root/geometric_orientation supplies all cross-Homs, basicization and
  composition formulas in 2026-10-24-145619-loop-image-adjunction-gives-a-negative-unimodular-loopless-algebra.md in this directory.
- /root/graded_realization supplies the action modules in
  2026-10-24-145619-inward-projective-buffer-breaks-the-old-source-lift.md.
- /root identified the S-Jordan multiplicity R-modules at lengths 2,3,6.
  Their concrete embeddings in the mesh kernels are given below.
- The final old-simple survivor is the separate constructing proof in
  2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md by /root/graded_realization, SHA256
  0100eac35084ae5bcf3b931cad1161f53d88ea588a9e35e9740dd40e54170757.
  It is used in Section 8, not independently audited here.

This note owns the new-Z approximation and the stated complementary
coefficient kernels. It does not claim a projective-cover description
of H(E3/Q3) or a complete minimal resolution at every new vertex.

## 1. Objects, maps and supplied quotient category

Use right modules and traversal products. Retain the A38 source R,
its square-zero ideal J, P_i=e_iR, K1=rad P1, and J1=e_1J.
Let

    Y=P0/aP1,      Z=rad Y=span(b,ba').

The module Z has dimension vector (0,1,1); a' is the identity and
all other radical actions are zero. Let

    pi_Z:P1->Z,      e_1|->b,  a'|->ba'.

Then

    K_Z=ker pi_Z=J1+cR+dR ~= J1+S2^2.                    (1)

Take the inward S6 evaluation family E_l from 2026-10-24-145619-inward-projective-buffer-breaks-the-old-source-lift.md, and put

    G^+=R+E1+E2+E3+E4+E5+E6+Z,
    Lambda^+=End_B6(G^+),      H=Hom_B6(G^+,-).

The supplied basicization proves that this is a list of ten distinct
split indecomposables. Write S'_l for the simple at E_l and S'_Z for
the simple at Z. All formulas allow nonminimal projective
epimorphisms; the displayed syzygy identities are modulo projectives.

The supplied cross maps are

    f_l:E_l->X_l->Z                         (constant terms),
    j_m:Z->rad Y subset U_m->E_m            (m=1,2).

Modulo maps through old projectives, they span the cross-Homs. Moreover

    f_l=f_1 pi_(l,1),     j_2=t j_1,
    f_m j_m=0,           j_m f_l=eta_lm.                 (2)

The only correction maps E_l->E_m not factoring through old
projectives are eta_lm, for m=1,2. The scalar part is the usual
Hom category of S_l=k[t]/(t^l). Maps Z->E_m for m>=3 factor through
old projectives. End(Z)=k and no nonzero endomorphism of Z factors
through an old projective.

## 2. The radical approximation at the added Z

The single map

    f_1:E1->Z                                             (3)

is a radical right add(G^+)-approximation of Z.

Indeed every non-old cross map into Z factors through (3) by (2).
The old projective cover P1->Z lifts into the P1/dR summand of

    U_1=Y+(P1/dR)+P2

and then into E1. Therefore every old-projective map to Z factors
through (3). The identity of Z is not in its image after H:
any Z->E1 composition with f_1 is zero, since its only non-old
class is j_1 and f_1j_1=0, and no endomorphism of Z factors through
an old projective.

Put F_Z=ker f_1. On the underlying U_1, the map f_1 is zero on Y
and P2 and is the quotient P1/dR->Z on the middle summand. It is
zero on the V_1=P1 input. Hence

    (F_Z)_R=Y+(J1+cR)+P2+P1.                              (4)

Every map E_l->F_Z has scalar intertwiner zero. If its component in
E1 had a nonzero scalar, its composite with f_1 would be a nonzero
constant-term map X_l->Z. By the supplied source Hom description,
every zero-scalar correction X_l->U_1 lands in rad Y or in coefficient
rows; f_1 kills both. Its V-output is killed as well. Thus a scalar
cannot be cancelled in that composite.

Consequently all E_l maps into F_Z land in its action-annihilator.
The same is automatic for maps from the inflated R and Z. Therefore

    H(F_Z)=H(ann_M F_Z),
    ann_M F_Z=Y+J1+S2(c)+P2+K1.                          (5)

The B6-module in the second line is inflated and the sum is an actual
R-module direct sum. Equations (3)--(5) give

    0 -> H(F_Z) -> H(E1) -> H(Z) -> S'_Z -> 0,

    Omega^2 S'_Z ~= H(Y)+H(J1)+H(S2)+H(K1)
                                  modulo projectives.   (6)

In particular H(S2) is an actual summand of this chosen second kernel.

## 3. The coefficient vertex E1

Let pi:E2->E1 be the canonical quotient. The radical approximation is

    q_1=(pi,j_1):E2+Z->E1.                               (7)

The scalar radical maps factor through pi. The eta maps factor
through j_1. Old-projective maps lift through pi on annihilators,
because U_2->U_1 and K1^2->K1 are surjective R-maps. These facts,
together with (2), prove the approximation assertion.

The canonical multiplication map t:E1->E2 is injective and identifies
E1 with ker pi. This follows from the supplied S6 Jordan types:
every summand of E6 has length at least two.

Put F_1=ker q_1. Let b_x denote the element b in the first P0
coordinate of U_2. It gives an inflated-source map P1->E2, and

    pi(b_x p)=j_1 pi_Z(p).

There is therefore an actual map

    psi:E1+P1->F_1,
    (e,p)|->(t e-b_x p, pi_Z(p)).                        (8)

It is surjective as a B6-map. Its kernel is the inflated K_Z:
for p in K_Z the element b_xp lies in ker pi=tE1, so the embedding
is

    p |-> (t^(-1)(b_xp),p).                              (9)

The inverse of t is taken only on its image. The first coordinate
in (9) is annihilated by M because its image under the B-linear
monomorphism t is annihilated; thus (9) is B-linear.

The map H(psi) is onto as well. For a map E_l->F_1, its Z-component
cannot have a nonzero f_l class: modulo old projectives, the equation
pi g+j_1 h=0 separates the scalar part from eta_l1, while
pi eta_l2=0. Thus the Z-component factors through an old projective
and lifts through P1->Z. Subtract its lift under (8); the remaining
map factors through ker pi=tE1. The same argument for source Z
uses pi j_2=0 and the fact that j_1 does not factor through old
projectives. Old projective sources lift directly.

Consequently

    0 -> H(K_Z) -> H(E1+P1) -> H(F_1) -> 0

is exact. Combining with (7),

    Omega^3 S'_1 ~= H(K_Z)=H(J1)+H(S2)^2
                                  modulo projectives.   (10)

## 4. General scalar meshes and their actual defect modules

For 2<=l<=5 the radical approximation is

    q_l=(t,pi):E_(l-1)+E_(l+1)->E_l.                    (11)

All scalar radical maps factor through the two neighbors. Old maps
lift through the quotient on annihilators. The only additional target
eta maps occur for l=2 and factor through t j_1=j_2, so they are
also covered. Cross maps from Z obey the same rule (2).

Let E=E6 with its S6 action. The canonical map

    h_l:E_l->ker q_l,
    z|->(z mod t^(l-1)E, -t z mod t^(l+1)E)              (12)

is surjective, with kernel

    Q_l=(t^(l-1)E[t^l]+t^lE)/t^lE.                     (13)

These formulas are B6-linear. They can be checked on each nilpotent
S6 block; equivalently, tensor the standard scalar mesh and retain
its left kernel. The kernel is its length-l Jordan-socle space.
Since the V6 part is free over S6, these Q_l lie in U_l and are
inflated R-modules.

The actual R-structures are

    Q_2=Y,
    Q_3=(P1/dR)+X,
    Q_4=Q_5=0.                                         (14)

/root supplied the corresponding Jordan-multiplicity modules. Their
embeddings here follow by applying t^(l-1). Specifically Q_2 is the
second Y summand of U_2. For Q_3 the first summand is embedded by

    [z] in P1/dR |-> [(0,az,0)] in U/T,

and X is embedded in the first P2 buffer coordinate. The kernel of
the first displayed map is dR because T intersects (aP1)_y exactly
in k(ad)_y. This also verifies its dimension 12; the X term has
dimension eight.

Thus the critical chosen kernels are

    ker q_2=E2/Y,
    ker q_3=E3/[(P1/dR)+X].                              (15)

For l=4,5 the kernel is E_l itself. Since H(E_l) is projective,

    pd_Lambda+ S'_4<=2,       pd_Lambda+ S'_5<=2.           (16)

## 5. The critical E2 kernel lowers to H(Y)

Put F_2=E2/Y using (15). The map H(E2)->H(F_2) is onto.
Here is the actual lifting argument.

The quotient U_2->U_2/Y is split as an R-map, since the displayed
Y is an R-direct summand. The target evaluation image remains
faithful over S2: the length-six chain in the P2 buffers is untouched
by this Y quotient. Hence every E_l->F_2 has its usual scalar
intertwiner, realized by E_l->E2->F_2. After subtracting it, the
map factors through X_l+V_l into

    ann_M F_2=(U_2/Y)+K1^2.

The R-section of U_2->U_2/Y and the identity on K1^2 lift this
correction into ann_M E2. This is a B6-map because its source
factors through the action quotient. Maps from inflated old
projectives and from Z lift by the same R-section.

It follows that

    0 -> H(Y) -> H(E2) -> H(F_2) -> 0,

and consequently

    Omega^3 S'_2 ~= H(Y)             modulo projectives. (17)

There is a further explicit approximation of the inflated Y:

    P0+Z -> Y,       (p,z)|->pi_Y(p)+j_Y(z),              (18)

where pi_Y:P0->Y and j_Y:Z=radY->Y are the natural maps. Every
X_l->Y has image Z and factors through f_l followed by j_Y; its
V_l part lifts through P0. Old projectives lift and source Z is
covered by j_Y. Thus H of (18) is onto.

Its kernel is the inflated rad P0, with embedding

    r |-> (r,-pi_Y(r)).

Therefore

    Omega H(Y) ~= H(rad P0),
    Omega^4 S'_2 ~= H(rad P0)        modulo projectives.  (19)

For E3, only the exact kernel in (15) is asserted here. Surjectivity
of H(E3)->H(E3/Q_3), or an augmented cover of that quotient, is not
claimed.

## 6. The terminal coefficient vertex E6

Choose an old projective cover r_K:Q_K->K1 and put Z_K=ker r_K.
The radical approximation at E6 is multiplication by t from E5
together with the full old annihilator cover:

    E5+U6+Q_K^6 -> E6.                                 (20)

The last two terms map into ann_M E6=U6+K1^6. Every radical scalar
map factors through t:E5->E6. Correction maps into U6 factor
through old projectives because U6 is projective. The supplied
maps X_l->K1 factor through an old P2, as do maps Z->K1; therefore
they lift through the old cover. The V_l parts lift as well.
This proves the radical approximation assertion.

Its actual kernel is inflated. In the V-coordinate, multiplication
t:Z_5 tensor P1->S6 tensor P1 is injective, so a kernel vector has
its E5 V-coordinate in K1^5. The constant Q_K coefficient lies
in Z_K, and the five remaining Q_K coefficients determine those
K1 coordinates. The U6 coordinate is uniquely the negative of
t times the arbitrary U5 coordinate. Thus the kernel is

    U5+Q_K^5+Z_K,

giving

    Omega^2 S'_6 ~= H(U5)+H(Omega_R K1)
                                  modulo projectives.   (21)

There is also an H-surjective old projective map U6->U5, with
kernel k tau_2=S2. For maps E_l->U5 this follows from the supplied
quotient-aware Hom statement: their X_l parts lift to old
projectives, and their V_l parts are projective. Maps Z->U5
likewise factor through old projectives, by the supplied cross-Hom
calculation for target E5. Hence

    0 -> H(S2) -> H(U6) -> H(U5) -> 0,
    Omega H(U5) ~= H(S2)             modulo projectives. (22)

No projectivity of the inflated U5 itself is asserted.

## 7. Summary of the completed reductions

The new-Z kernel is (6); the E1 and E2 reductions are (10),(17)--(19).
The exact E3 scalar-mesh kernel is (15), with its next Hom-cover
unasserted. The noncritical E4,E5 simples satisfy (16). The terminal
E6 reduction is (21)--(22). Every reduction above comes from actual
maps; no finite global dimension is inferred from the coefficient
quotient or from a finite resolution prefix.

## 8. Attributed infinite-pd consequences of the old-simple survivor

After these complementary kernels were constructed,
/root/graded_realization froze 2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md at the SHA256
listed at the start of this note. Its actual right approximation is
E3+Z->X. It constructs a Lambda+-linear splitting of H(S2) from
the resulting kernel using the class xac=zd and the section
(xac,-ba') in E3+Z. It proves

    pd_Lambda+ H(S2)=infinity.

That constructing result is used with its provenance, without an
independent audit. Equations (6),(10) immediately imply

    pd_Lambda+ S'_Z=infinity,
    pd_Lambda+ S'_1=infinity.

Equation (22) makes H(U5) infinite-pd, and (21) therefore gives

    pd_Lambda+ S'_6=infinity.

The finite bounds for S'_4,S'_5 remain valid. No further verdict
for S'_2 or S'_3 is needed or asserted here. The specified
5654-dimensional, determinant-minus-one image-adjunction algebra is
singular by the separately proved old-simple recurrence, with the
additional new-simple consequences above.


## Canonical implications

The specified candidate is singular by the separate old-simple proof, and
this note also gives infinite projective dimension at Z, E1 and E6.
The E4 and E5 simples have projective dimension at most two. The E2
statement is an exact kernel reduction, and the further E3 Hom-surjectivity
step is not claimed. These map-level pieces remain available for a genuinely
different construction; no additional adjunction or parameter search follows
from their existence.
