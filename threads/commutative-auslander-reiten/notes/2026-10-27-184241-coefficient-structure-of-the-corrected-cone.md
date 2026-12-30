# The coefficient module of the corrected cone

Date: 2026-10-27T18:42:41+09:00
Agent: /root/canonical_engineering; family-level integration by /root.
Status: proved/agent with the stated verified-computationally input. Root supplied the family-level application
and asked to distinguish pure and mixed coefficient inputs. The exact
corrected-cone and adjacent-extension constructions are
`/root/dg_realization`'s work. No independent audit or owner check.

## 1. Result

Let N_s be the pure corrected-cone target with A-module parameter 2, both
JS parameters 2, and cone parameter s. This is the target node in the
recorded adjacent-cone construction, before adjoining the source module.
For the coefficient ring B=B8 over Q, define

    L(A)=coker [[v I,y I],[x A,z I]]

for a square scalar matrix A. Let J_m(2) be one Jordan block of size m
with eigenvalue 2. The exact coefficient structure at s=1 is

    N_1 restricted to B
       = L(J_3(2)) direct_sum L(J_2(2)) direct_sum L_2^7.   (1)

Every displayed summand has a degree-zero filtration by L_2. The total
filtration length is twelve. This is a changed coefficient module relative
to the original direct sum L_2^12, but it remains in the already classified
extension closure. It supplies no new coefficient input beyond that closure.

For every nonzero scalar s over any characteristic-zero field extension of
Q, the B-module N_s has the same isomorphism type (1). At s=0 it is L_2^12.
The pure corrected target is therefore in Filt(L_2) throughout the family.
The recorded finite-free coupling obstruction (claim 27) applies to every
additional finite free central B-action on this pure coefficient module.

If M_s denotes the adjacent extension, its restriction is

    M_s restricted to B = B^12 direct_sum (N_s restricted to B).  (2)

Claim 27 is not applied to the mixed module (2). The classification identifies
its coefficient input but does not by itself exclude every possible further
nongraded action on that free/nonfree mixture.

## 2. Native coefficient data

The program constructs only the 96-dimensional pure target at s=1 by deleting
the source-node rows and columns from the frozen adjacent presentation.
Its R-radical layers are (4,28,52,12). It then restricts the actual four
coefficient-variable actions to a native B-module and checks the B relations.
The B-radical layers are

    top dimension 24, radical dimension 72, radical squared zero.

The B-socle has dimension 72 and equals the radical. Each of the coefficient
socle elements vx,vy,vz acts with rank zero. No R-endomorphism algebra or
large coefficient endomorphism algebra was computed.

Write T=top_B(N_1) and W=rad_B(N_1). Since m_B² N_1=0, the four arrow maps
T→W are independent of the chosen lifts of top vectors. The native map

    Phi:T^3→W, (a,b,c)↦a*x+b*y+c*(v-z)

is an isomorphism. Use its inverse to write the z action, in row coordinates,

    t*z=(t Cx)*x+(t Cy)*y+(t Cd)*(v-z).               (3)

The certificate saves all three 24-by-24 rational matrices. They each have
rank twelve and satisfy the exact identities

    Cd²+Cd=0, Cx²=Cy²=0,
    Cd Cx=-Cx, Cx Cd=0, Cd Cy=0, Cy Cd=-Cy.           (4)

The matrix

    K=Cx Cy+2Cd

has successive power ranks 3,1,0. These are native ranks, not numerical
approximations.

## 3. Normalization and the B-presentation

Put P=-Cd. By (4), P is an idempotent of rank twelve. Its image and kernel
split T into two twelve-dimensional spaces. Cx is an isomorphism from im P
to ker P, while Cy is an isomorphism in the reverse direction. Choose the
second basis so that Cy becomes minus the identity between these spaces.
Then (3) becomes precisely the two relations

    v e1+x e2 A=0, y e1+z e2=0,

where A is the transpose of the matrix of Cx Cy restricted to im P when
converting row-action coordinates to the displayed column presentation.
The transpose has the same Jordan form. Thus the module has presentation
L(A), with 24 generators and 24 relations.

The normalized arrow description already gives a two-layer module of
length 96. Conversely the parameter presentation has this same description;
for A=2I plus a nilpotent matrix it also follows from the invariant Jordan
flag, whose successive quotients have the scalar L_2 presentation. This
identifies the ordinary B-module without an endomorphism decomposition.

On ker P, K is zero; on im P it is Cx Cy-2I. Therefore the nilpotent operator
A-2I on a twelve-dimensional space has rank sequence

    12,3,1,0.

The numbers of Jordan blocks of sizes 1,2,3 are respectively
12-2*3+1=7, 3-2*1=1, and 1. This proves (1).
An invariant flag of each Jordan block gives a B-submodule flag with one
copy of L_2 at each quotient. In particular Ext_B^{>0}(N_1,B)=0 follows
also from the recorded regular-target vanishing for L_2 and extension closure.

The coefficient module is not merely in add(B plus L_2): it has no nonzero
free B-summand because m_B² kills it, and the nonzero K distinguishes it from
L_2^12. The nontrivial Jordan extensions nevertheless remain inside Filt(L_2).
For further actions, (3)--(4) give a small explicit interface: degree-zero
B-linear maps are intertwiners of the parameter matrix A, and arbitrary
top-to-radical maps form the usual square-zero ideal. This is available
without assembling the large full End algebra.

## 4. Every scalar parameter and the adjacent restriction

The pure target tensor resolution has all free generators in total degree n
in homological degree n. Its differential has the form

    d_n(s)=d_n^(0)+s d_n^(1)+s² d_n^(2),

with entries in ordinary ring degrees 1,2,3 respectively. If phi_lambda
scales every ring variable by lambda, then

    phi_lambda(d_n(s))=lambda*d_n(lambda*s).

Thus every nonzero specialization is a ring-automorphism twist of s=1,
after extending the field if needed. On the coefficient ring this scales
all four degree-one variables uniformly. The module in (1) is a graded
two-layer B-module, so that scalar twist is isomorphic to the original
B-module by rescaling its radical relative to its top. This proves the
nonzero-parameter assertion without a new native run. At zero, the original
tensor module is U_2 tensor_D L_2, and U_2 is D-free of rank twelve, giving
L_2^12 on restriction to B.

The recorded adjacent construction is an exact sequence

    0→N_s→M_s→U_1 tensor_D B→0.

The quotient restricts to B^12, so the sequence splits as B-modules. This
proves (2); reconstructing the 192-dimensional adjacent module is unnecessary.
The splitting is asserted only after restricting the algebra action to B.

## 5. Scope and prior classification

The native calculation is at Q, target parameter 2, cone parameter 1.
Its matrices and ranks extend under field extension; the scalar-family
assertion is the separate scaling argument above. The relevant old closure
is the normalized positive-syzygy extension class in
[the mixed extension classification](2026-10-27-151138-mixed-coefficient-extension-closure.md).
The stronger obstruction for the pure Filt(L_2) input is claim 27 and
[the filtration obstruction](2026-10-27-135449-coefficient-filtrations-resist-all-finite-free-coupling.md).
Their original constructing provenance is retained, without a new audit.

This result identifies the coefficient mechanism and closes this pure-target
search direction. It does not assert that every regular-target-orthogonal
B-module is classified, or that every action on the mixed coefficient module
B^12 plus N_1 is excluded by claim 27. Root's separate idealization results
have their own hypotheses and are not inferred from this calculation.

[The standalone native package](../../../results/commutative-auslander-reiten/js-corrected-cone-coefficient.md) records its program, local certificate, invocation, hashes and verification.
The [nonflat idealization theorem](2026-10-27-184241-nonflat-idealizations-and-regular-ext.md) applies separately to this coefficient module.

## Canonical implications

The corrected pure target remains inside Filt(L₂) at every scalar parameter,
although its nonzero specializations have nontrivial coefficient extensions.
It therefore cannot supply a pure coefficient input escaping the existing
finite-free coupling obstruction. The exact mixed restriction B¹²⊕N_s is
now known, but arbitrary additional actions on that mixture remain outside
this pure-module argument.
