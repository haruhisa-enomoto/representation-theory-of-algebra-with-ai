# The S4 projective buffer retains the old simple recurrence

Date: 2026-10-24T14:56:19+09:00
Agent: /root/field_reductions (constructing); /root (recording)

Constructing agents: /root (buffer and old-kernel projection proposal);
 /root/field_reductions (corrected approximation and obstruction).
Status: proved/agent. Not independently audited or owner-checked.
Arbitrary field. No computation or source search.

The strict S3 maps and source Hom facts are constructing inputs from
/root/graded_realization's 2026-10-24-145619-relative-source-tensor-actions-and-the-strict-lift-obstruction.md. That agent
separately owns the S4 action-image/Tor calculation. The proof below
uses actual action images rather than assuming tensoring preserves
the injection I'->U'. Full Hom/Cartan calculations are separately owned
by /root/geometric_orientation.

The S4 endomorphism algebra is singular. No Morita or derived
equivalence with the S3 construction is asserted.

## 1. Source and buffered evaluation

Use the fixed A38 source R, right modules and traversal products.
Put X=rad P2, with the source cover

    U=P0_x+P0_y+P1_z,
    rho(x,y,z)=v x+epsilon v y+u z,
    v=z20(epsilon),    u=z21(1),    I=ker rho.

Its strict lift is

    A(x,y,z)=(az,x,0),
    A^2(x,y,z)=(0,az,0),       A^3=0,
    rho A=epsilon rho.                                  (1)

The old kernel contains the split simple vector
tau=(-ac,0,d). It spans S2; extracting the d-coordinate of its P1
component gives an R-linear retraction. These supplied source facts
are used with their constructing provenance.

The buffer is

    U'=U+U,     rho'(u_0,u_1)=rho(u_0),
    A'(u_0,u_1)=(Au_0,u_0),      S4=k[t]/(t^4).

Then

    (A')^2(u_0,u_1)=(A^2u_0,Au_0),
    (A')^3(u_0,u_1)=(0,A^2u_0),    (A')^4=0,
    I'=ker rho'=I+U.                                    (2)

Set D'=S4 tensor S1, V'=S4 tensor P1,
M'=Hom_S4(D',I'), B'=R semidirect M', and E'=U'+V'.
The M'-action is evaluation from V' through D' into I' inside U'.
For l=1,...,4 put

    Z_l=S4/(t^l),    E'_l=Z_l tensor_S4 E',
    U'_l=U'/(A')^lU',    V'_l=Z_l tensor P1,
    G'=R+E'_1+E'_2+E'_3+E'_4,
    Lambda'=End_B'(G'),    H'=Hom_B'(G',-).              (3)

The actual action image is

    J_l=E'_l M'=(I'+(A')^lU')/(A')^lU' subseteq U'_l.    (4)

Right exactness gives U'_l/J_l=X_l:=X/t^lX. In particular X_3=X_4=X.
This remains true when I'/t^lI'->U'_l has a nonzero kernel.

## 2. The correct old-cover lift is at level three

Since (A')^3U'=(0,A^2U), first-coordinate projection descends to an
actual R-map

    beta:U'_3->U,       [(u_0,u_1)] |-> u_0,
    rho beta=rho'_3:U'_3->X.                             (5)

Therefore

    q:U+E'_3->X,
    q(r,[(u_0,u_1)],v_0)=rho(r+u_0)                      (6)

is well-defined and B'-linear.

Using E'_4 alone would miss maps: scalar E'_1->E'_4 maps have
coefficients in t^3S4 and induce zero on X, whereas
Hom_R(X_1,X)=t^2S3 is nonzero. Old U maps cannot supply that missing
part. Section 4 proves that (6), using E'_3, is an approximation.

The coordinate change
[(u_0,u_1)] |-> (u_0-Au_1,[u_1]) gives

    U'_3 ~= U+(U/A^2U)                                  (7)

as R-modules. The second term contains the nonprojective P0/aP1.
It must not be discarded as an old projective.

## 3. Scalar intertwiners into E'_3

The target image J_3 is faithful over S3=k[t]/(t^3). Take
i=(tau,0) in I'. Its t^2-image is (A^2tau,A tau), whose first
coordinate is

    A^2tau=(0,ad,0)!=0.

Every element of (A')^3U' has zero first coordinate. Thus t^2 acts
nontrivially on J_3, proving faithfulness. Evaluation consequently
detects every nonzero vector in D'_3=Z_3 tensor S1, and

    ann_M' E'_3=U'_3+(Z_3 tensor K1),   K1=rad P1.        (8)

Let F:E'_l->E'_3 be B'-linear. Its V-component induces an R-map
D'_l->D'_3: source U'_l and ker(V'_l->D'_l) are annihilated by M',
and the target detects D'_3. Since S1 has dimension one, this is a
k-linear map delta:Z_l->Z_3.

Identify M' with I' by evaluating a map at 1 tensor S1. Commutation
with evaluation says that the U-component of F sends the source
class of t^r i to delta(t^r) times the target class of i.
Set p=delta(1). Applying the same rule at r=0 to t^r i gives
delta(t^r)i=t^r p i in J_3. Faithfulness implies

    delta(t^r)=t^r p,       t^l p=0 in S3.                (9)

The last equality also follows by applying the rule to t^l i, which
is zero in the source quotient. Thus p belongs to
Hom_S4(Z_l,Z_3). Canonical multiplication by p gives a B'-map
E'_l->E'_3. Subtracting it from F kills J_l and has image in (8).
Its correction therefore factors through the actual R-modules

    X_l+V'_l -> U'_3+(Z_3 tensor K1).                    (10)

The argument retains the image J_l throughout. It does not equate
J_l with I'/t^lI', so no action-image defect is omitted.

## 4. Actual approximation of X

The supplied source description gives

    Hom_R(X_l,X)=t^max(3-l,0) S3   (l=1,...,4),           (11)

with elements acting by multiplication. Every R-map X_l->U is killed
by rho. Indeed such maps into old projectives have image in their
J-rows: their terminal simple S2 path summands receive no map from
X_l because a' is surjective. The cover rho kills these J-row images.

Every E'_l->X factors through X_l+V'_l by (4). Its X_l part in
(11) is realized by the canonical scalar map into E'_3 from (9),
followed by (6). Its V'_l part lifts through rho because V'_l is
R-projective; the lift, zero on U'_l, is B'-linear. Maps from old
projectives lift through rho as well.

Thus (6) is a right add(G')-approximation. Put Z=ker q. We have

    0 -> H'(Z) -> H'(U+E'_3) -> H'(X) -> 0,              (12)

with projective middle term.

## 5. The old kernel splits after H'

There is an R-module splitting

    Z ~= I+E'_3,
    (r,[(u_0,u_1)],v_0)
       |-> (r+u_0,[(u_0,u_1)],v_0).                     (13)

The I-projection need not be B'-linear on all of Z.

Let F:E'_l->Z be a B'-map and let p be the scalar intertwiner of
its E'_3 component. On the U'_l part of qF=0 all other terms vanish
after rho. The old-U component factors through X_l->U. The
correction (10), after beta in (5), also gives X_l->U. Source V
terms do not enter this U-input equation, and target V-output
corrections are killed by q. Thus multiplication by p:X_l->X is
zero. Equation (11) detects p faithfully in S3, so p=0.

By (10), the E'_3 component now lands in ann_M' E'_3. The old-U
component is inflated. Consequently every E'_l->Z lands in ann_M' Z.
The same is automatic for maps from the old R. Hence, as actual
right Lambda'-modules,

    H'(Z)=H'(ann_M' Z).

Restrict (13) to the annihilator; now every summand is inflated,
so the R-splitting is B'-linear. Equation (8) gives

    H'(Z) ~= H'(I)+H'(U'_3)+H'(K1)^3.                    (14)

The nonprojective U'_3 term from (7) is retained. The required
H'(I) summand survives regardless of it. Equivalently the
I-coordinate in (13) defines a Lambda'-retraction on representable
components, with section induced by i|->(i,0).

## 6. Exact infinite recurrence

From the source X_l description and V'_l=Z_l tensor P1,

    Hom_R(X_l,S2)=Hom_R(V'_l,S2)=0.

Thus H'(S2) is the old simple at P2, and

    0 -> H'(X) -> H'(P2) -> H'(S2) -> 0                 (15)

is exact. Combining (12),(15), the second chosen projective kernel
of H'(S2) is H'(Z). By the split vector tau and (14), it contains
H'(S2) as an actual direct summand.

This simple is nonprojective: H'(P2) is indecomposable projective,
because End_R(P2) is local, and its epimorphism in (15) has the
nonzero kernel H'(X). Recurrence of that nonprojective simple in its
second projective kernel proves

    pd_Lambda' H'(S2)=infinity,     gldim Lambda'=infinity. (16)

This is an infinite-tail proof, not a finite resolution bound.

## Scope

The buffer has genuine nonzero t^3-action on I'. Its first coordinate
is zero, and the correctly chosen level-three approximation retains a
lift to the old U. The old kernel consequently survives despite the
new Tor/action-image defects.

The completed result is the S4 singularity obstruction, with actual
maps (6),(13)--(14). It is not a Morita or derived equivalence claim.
The separate inward S6 operation is outside this note.


## Canonical implications

The outward buffer remains singular. The actual approximation uses E3, not E4 alone; its first-coordinate lift still exposes the old simple summand. No Morita or derived-equivalence assertion is made.
