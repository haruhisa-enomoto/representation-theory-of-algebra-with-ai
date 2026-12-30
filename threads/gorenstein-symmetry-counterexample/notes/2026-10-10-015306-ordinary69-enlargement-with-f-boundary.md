# An ordinary69-dimensional enlargement with F as its Serre boundary

Date: 2026-10-10T01:53:06+09:00
Agent: /root/cotilting_construction; record assembled by /root
Status: proved/agent for the construction and seed transport; not
independently audited or owner-checked. The Serre module used below is
already verified-computationally in the durable six-module archive.
This is a positive ordinary transfer, not a finite-side GSC example.

## 1. Exact small Serre module

Work over k=ℚ. Let A be the Liu–Shen algebra, dim A=25 and gl.dim A=2, and
let F be its ordinary exceptional module of dimension vector(1,1,1).
The actual Serre image is

    S_A F=H[2],       dimvec H=(28,12,3),       dim H=43.       (1)

This input was already established in the six-module certificate:
[six-module certificate](../../../results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md).
The durable data are
`data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`,
member `higher_serre_modules.json`, key `positive.F`. The member has
SHA256 `d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
Thus H is an explicit rational matrix module, not just a dimension vector.

The projective resolution is

    0→P_3^3→P_2^3→P_1→F→0.

Its actual Nakayama image is I_3^3→I_2^3→I_1 with only cohomology H
in degree−2. The existing certificate supplies the matrices and purity;
no second durable computation package is required here.

## 2. Ordinary tilting between dimensions29 and69

Form the one-point extension

    Γ=[[A,F],[0,k]],       dim Γ=29.

Its left modules are (X,V,F tensor V→X). Write jX=(X,0),
P_e=(F,k,id), and S_e=(0,k), so

    0→jF→P_e→S_e→0.                                       (2)

The same exact Hom argument as in the previous29-dimensional placement
gives

    RHomΓ(S_e,jX)=RHom_A(F,X)[-1],
    RHomΓ(jX,S_e)=0,       RHomΓ(S_e,P_e)=0.

By(1), RHom_A(F,A)=DH[-2]. Hence T=jA⊕S_e[-3] is tilting and

    Σ=EndΓ(T)^op=[[A,0],[DH,k]],       dim Σ=69.              (3)

Both triangular algebras have global dimension at most3. The right A
action on DH is the dual of the actual matrices in the archived H.
The equivalence is also realized by an ordinary bimodule. Namely

    SΓS_e=jH[3],
    T'=SΓT=I_1⊕I_2⊕I_3⊕jH,
    Φ=RHomΓ(T,-)=DT' tensor_Γ^L -.

The old-vertex Γ-injectives have vectors
(1,0,0,1),(4,1,0,1),(13,5,1,1), of dimensions2,6,20. Thus T' is an
ordinary71-dimensional tilting module. Its injective summands and all
bimodule action maps are obtained by the usual dual-projective
construction from the explicit Γ. No large end-algebra allocation is
required to specify(3) or Φ.

## 3. The common quotient and its ordinary exceptional lifts

Let q be old-vertex restriction, hX=(X,0), and
g=Σe tensor_A^L-. Then g⊣q⊣h and Φj=g. Put

    P=(0,k),       B=hF,       dim B=3.

Here P is the new simple projective. The transported projective P_e is
B, and ΦS_e=P[3]. The admissible embedding obtained by right mutation
through P_e is

    i=R_Bg=R_B R_P h,
    image i={}^perp B,
    r=i^R,       ri=Id,       ir=R_B,       ker r=thick(B).   (4)

In particular rg=Id. The actual embedding and triangular-algebra
triangles are

    iX→gX→B tensor D RHom_A(X,F),
    P tensor RHom_A(F,X)[2]→gX→hX.                         (5)

For the second triangle use the canonical identity
DH tensor_A^L X=D RHom_A(X,H)=RHom_A(F,X)[2]. The maps are the
evaluation maps determined by(2), so the following lifts have their
actual stated quotient images:

| Object X in Db(A) | Ordinary exceptional lift M over Σ | dim M | rM |
|---|---|---:|---|
| E | gE=hE | 6 | E |
| F | P | 1 | F[-2] |
| G | gG | 14 | G |
| N_E | gN_E | 42 | N_E |
| N_F | gN_F | 116 | N_F |
| N_G | gN_G | 658 | N_G |
| H | gH | 44 | H |
| Y=L_FG | hG=iY | 7 | Y |

For E the new coordinate vanishes because RHom(F,E)=0. For G,N_E,
N_F,N_G,H the relevant Hom complexes out of F are pure degree2,
with dimensions7,23,67,384,1 respectively; hence(5) makes each g-image
ordinary with the displayed dimension. The row for H uses
RHom(F,H)=D End(F)[-2]. The original and inverse-Serre entries are the
already certified source tables.

The new projective row follows from iF=P[2], obtained by mutating(2).
For Y, its actual defining triangle F[-2]^7→G→Y transports to
P^7→gG→iY. The first map is the identity evaluation on gG's
seven-dimensional new coordinate, so its cone is the ordinary quotient
hG. This proves iY=hG with its maps. Exceptionality of every listed
lift follows from full faithfulness of g,h,i, or from projectivity and
simplicity of P. Mutation ignores the harmless shift on the F row.

This adds the previously unavailable original E stage and the isolated
Y stage under the same ordinary quotient. It is not simultaneous
ordinary placement of all their i-images.

## 4. Exact ordinary word transfer with a smaller boundary

For an ordinary exceptional lift M with rM=X, the actual coevaluation
triangle and adjunction give

    R_B R_M R_B=i R_X r,
    R_B SΣ R_B=i S_A r.                                   (6)

These are the general compression identities proved in the [five-lift
transfer note](2026-10-10-012733-five-ordinary-lifts-and-exact-sandwich-transfer.md), applied to the new embedding(4). They depend on rM,
not on M belonging to image i. Thus any word of positive S_A stages
and mutations at the objects in the table has a concrete ordinary
stage realization W=iVr, retaining both R_B stages in every sandwich.

The extra Serre boundaries are now

    r SΣ B=F[1],       r SΣ^-1 B=S_A^-1 F=N_F[-2].          (7)

For the first, SΣB=P[3] and rP=F[-2]. For the second, apply SΣ to
the first triangle in(5) and use SΣg=hS_A. The correction term is a
sum of shifts of P, and RHomΣ(P,B)=0. Applying RHomΣ(-,B) therefore
gives, for every X,

    RHom_A(X,rSΣ^-1B)=RHom_A(S_AX,F)
                     =RHom_A(X,S_A^-1F),

which proves the actual functorial identification by Yoneda.

If V_i are the target stages, write V_>i for the suffix after stage i
and V_<i for the prefix before it. The complete ordinary regular tests
are therefore:

    right finite iff a common V-power kills
      V_>i X_i at every target mutation,
      V_>i F at every target Serre stage;

    left finite iff a common V^R-power kills
      V_<i^R X_i at every target mutation,
      V_<i^R S_A^-1F at every target Serre stage.             (8)

The input B defect at a mutation sandwich is a sum of shifts of its
central X_i seed. The output B defect is killed by the next input
R_B, or by one full word power at the cyclic boundary. At a Serre
sandwich the two remaining terms are exactly(7). This retains the
additional ordinary line-construction defects and does not replace
(8) by only the intrinsic adjunction test.

For c target Serre stages and s target mutations, the unmerged word has
2c+3s ordinary mutations, of which2c+2s are at B of dimension3.
The ordinary stage dimension formula gives

    dim Λ=1122c+1260s+sum_i(dim M_i)^2,
    number of simples=32c+36s.                             (9)

After the [seed telescoping argument](2026-10-10-015012-finite-forward-seeds-and-the-nonadmissible-coefficient.md), (8) has
forward category

    C=thick({S^(l_i)X_i},F,SF,...,S^(c−1)F)

and backward category S^(-c)C. This is the same exact rule with boundary
F replacing N_F. In particular the forward boundary is now inside the
original block B0=thick(E,F,G). That is a positive design improvement;
it is not by itself a proof that the other transported mutation seeds
terminate.

## 5. Exact remaining placement boundary

This fixed quotient has no ordinary lift of any shift of
Q=N_Y=L_(N_F)N_G. Indeed RHom(Q,F)=0, so iQ=gQ by(5). Its new vertex
complex is

    RHom(F,Q)[2]=k^384⊕k[-1]^469,

with nonzero cohomology in two different degrees. If an ordinary
Σ-module M satisfied rM=Q[t], its projector triangle would be
iQ[t]→M→B tensor K. The new coordinate of B is zero, so the new
coordinate of M would equal that of iQ[t]. No shift can concentrate
both displayed degrees into degree zero. This is impossible.

Thus the new69-dimensional model and the previous29-dimensional model
supply complementary ordinary quotients: the former lifts E and Y,
the latter lifts Q. An enlarged model with one common right adjoint
and ordinary lifts of both E and Q is not supplied by merely adjoining
their two vertex sets. Such a model would require its own explicit
projection, evaluation maps, and complete Serre-boundary seed list.

All computations for this construction have finished. No expanded
ordinary word algebra, regular resolution, or independent audit was
run. The completed output is the new ordinary transfer and the precise
placement boundary above; neither regular side is claimed finite.

## Canonical implications

Claim37 includes this complementary69-dimensional ordinary transfer,
with boundary F, E and Y stages and the stated Q-lift obstruction.
Claim39's seed and closure formulas also apply with F replacing N_F.
The common ordinary E/Q realization and asymmetric termination remain open.
