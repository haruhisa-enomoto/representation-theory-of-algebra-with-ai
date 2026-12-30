# Connecting maps control the sign and the quotient-to-kernel head maps

Date: 2026-10-25T02:06:07+09:00
Agent: /root/field_reductions
Recorded by: /root
Status: proved/agent over Q, not independently audited or owner-checked.
The parent proposed using nonsplit first quotients; /root/graded_realization
constructed the initial extension class and the ordinary tower kernel;
/root/geometric_orientation constructs the tower's ordinary Hom spaces.
This note owns the exact connecting-map formulas and the nonextension
test. It does not claim that an Euler equality makes the evaluator finite.

## 1. The determinant functional is not automatically extension-additive

For the fixed old source R, let

    beta(M)=h(M,Z)-h(M,R) C_R^(-1) zcol,
    C_R^(-1)zcol=(2-d,d-3,2)^tr.

Consider any actual extension 0 -> N -> W -> A ->0, of class xi.
For each Y=P0,P1,P2,Z define the actual connecting rank

    b_Y=rank[Hom_R(N,Y) -> Ext_R^1(A,Y)],

where the map sends t to the pushout t_*xi. Applying Hom(-,Y) gives

    h(W,Y)=h(A,Y)+h(N,Y)-b_Y.

Consequently the exact sign-functional identity is

    beta(W)=beta(A)+beta(N)-b_Z
             +(2-d)b_P0+(d-3)b_P1+2b_P2.                  (1)

For N=T_z^m this starts with beta(A)+m, but the four boundary ranks
must still be computed. Formula (1) is valid regardless of whether W
has projective summands. The separate evaluator theorem requires its
own localness/basicness hypotheses.

## 2. A precise extension-capacity test for the old head-loop mechanism

Take N=T_z^m and write xi=(xi_1,...,xi_m) with xi_j in Ext^1(A,T_z).
Let E=End_R(T_z) and r=rad E; its split residue is k. The exact Hom
sequence identifies restrictions of maps W -> T_z with

    ker[E^m -> Ext^1(A,T_z)],
    (t_j) |-> sum_j (t_j)_*xi_j.

Projecting E^m to k^m, the possible scalar-top restrictions have
dimension

    m - dim span{xi_1,...,xi_m}
                   in Ext^1(A,T_z)/(sum_j r_*xi_j).        (2)

Indeed a scalar vector lambda lifts to this kernel exactly when
sum lambda_j xi_j can be cancelled by sum (r_j)_*xi_j with r_j in r.
This proves (2), rather than inferring it from the number of extension
components.

Every nonzero such top restriction is nonzero modulo maps through
old R and Z. Restriction of an old-projective factorization to T_z^m
has radical image, and a factorization through Z misses the T_z top
because Hom(Z,S2)=0. Under the general asymmetric evaluator's
split-localness hypotheses, these restrictions therefore give the
same first-to-first radical-top functionals used in
`2026-10-25-020607-retaining-the-attached-first-quotient-creates-independent-evaluator-loops.md`.

Thus (2) supplies a necessary capacity condition for removing that
particular loop family. It is not a calculation of all stable Hom,
and no equality between (2) and the beta-boundary expression (1) is
assumed.

## 3. The selected iterated extension and its source coordinates

The parent next prescribes the actual tower

    Y_m=P2^m / <z_1, z_i-f_(i-1) for 2<=i<=m>,

where the relations are coefficient vectors at vertex two, z=fy,
and subscripts label projective copies. Its first coefficient f-chain
defines j_f:Z -> Y_m. The constructing tower Hom calculation gives:
all ordinary-top maps Y_m -> T_z are supported on the last head;
all maps Y_m -> P_i or Z kill its coefficient fT rows; beta(Y_m)=m.
These are supplied actual module facts, not a prescribed matrix.

Use the supplied ordinary kernel coordinates

    L_A=rad P0 + X + J_(1-f),
    (r,eta,b) |-> (r,-f nu(r)+b-h eta,eta)

inside Q_A=P0+P2_c+P2_d. Define alpha:L_A -> Y_m by

    alpha(r,eta,b)=j_f beta_b(r) + (f eta)_last,

where beta_b:rad P0 -> Z sends b,ba' to the chain generators and
kills a and the coefficient rows. The first term uses the first
tower block, the second the last coefficient block. Form the actual
pushout extension

    0 -> Y_m -> W_m -> A ->0.                             (3)

The full ordinary cover/kernel is separately constructed by
/root/graded_realization in
`2026-10-25-020607-the-coefficient-line-tower-pushout-has-an-explicit-ordinary-kernel.md`,
SHA256 `3cefa0514e223961c004fbea792ffa9605701948bd3f8b64526432e8e0a09680`.
No relative-Hom exactness is imported from that ordinary kernel.

## 4. Why the final tower head cannot extend

Let t:Q_A -> T_z be any R-map. A P2 head image has the form a scalar
multiple of the T_z head plus a coefficient vector. Coefficient vectors
annihilate the coefficient ideal. Therefore the restriction of t to
the X_eta summand of L_A, whose coordinates are (0,-h eta,eta), is

    lambda_d id_X - lambda_c L_h.                         (4)

At vertex one these maps have parameters in span{1,h} inside T.
The selected last-block map in alpha has parameter f. The elements
1,f,h are linearly independent: h is off-diagonal, while 1 and f
are distinct diagonal elements. In particular (4) cannot equal a
nonzero scalar multiple of L_f.

Now a map tau:Y_m -> T_z extends to W_m only if tau alpha is a
restriction from Q_A. If lambda_m is its sole possible top coefficient,
its restriction on X_eta is lambda_m L_f. Equation (4) forces
lambda_m=0. Thus every extendable tau is top-zero.

Such a tau kills every coefficient row of Y_m: all of its head images
are coefficient vectors in T_z, whose products with the coefficient
ideal are zero. Hence tau alpha=0. The accompanying map Q_A -> T_z
then descends through A. Every A -> T_z is top-zero as well. To see
this, a nonzero terminal-head image would make its coefficient action
on the untruncated vertex-zero and vertex-one rows a nonzero scalar
identity on T, whereas the source row lies in the proper fT row.
The coefficient equations rule this out; only coefficient-terminal
images remain.

It follows that EVERY map W_m -> T_z has zero ordinary-top image,
not only its restriction to Y_m. This is a genuine cancellation of
the first-to-first obstruction. It does not assert that all such maps
factor through projectives or that stable Hom vanishes.

## 5. The connecting ranks for the beta targets vanish

For Y=P0,P1,P2,Z, every map Y_m -> Y kills the fT coefficient rows
containing the image of alpha. Thus its composite with alpha is zero,
so all four connecting maps in (1) vanish. Consequently

    beta(W_m)=beta(A)+beta(Y_m)=3-2d+m.

The prescribed m=2d-5 therefore reaches beta(W_m)=-2 by actual
Hom-exactness at these four targets, not by assuming extension additivity.

This useful construction does not finish the counterexample. The
independent second-to-first identity T_z -> T_z^zero survives in the
asymmetric evaluator under the hypotheses of
`2026-10-25-020607-a-shared-nonprojective-cut-forces-a-cross-block-loop.md`. That theorem is separate
from (1)--(4) and explains why removing the first-quotient head maps
alone is insufficient. No further extension or tower is selected here.

Source provenance: frozen scratch SHA256 `e4f64dbecd7e4022e63677a4ae09b8f9a01691d91abe70334073a3242f1e3e87` before date, link, and record normalization.
