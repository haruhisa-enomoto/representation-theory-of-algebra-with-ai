# All branched injective columns have symmetric regular finiteness

Date: 2026-10-15T05:21:22+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: the entire displayed crossed family, over every field and with
arbitrary finite right coefficient and compatible lift data.
No GSC counterexample is obtained.

The nonzero-right-cycle restriction in the preceding source theorem is
unnecessary for the finite-left obstruction. The opposite side can also
be excluded for each remaining nonsincere right socle. Consequently the
whole injective-column family satisfies GSC. If Ne_1 is nonzero, both
regular injective dimensions are infinite. If Ne_1=0, an exceptional
primitive dg corner gives symmetric dual perfection.

## 1. Family and previously established ingredients

Use traversal-order products and put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    C=S/(a_0b,a_1b),       L=D(e_0C).

The left C-module L has w at 0 and v_0,v_1 at 1, with
a_i v_j=δ_ij w. For an arbitrary finite right C-module N, choose

    u_0,u_1∈Ne_1,       n∈(soc N)e_0,
    α=u_0b,             δ=u_1b.

Let K=L⊗N, M=K⊕kx, and set

    h(x)=a_1b,       h(K)=0,
    xa_i=w⊗u_i,      bx=v_0⊗n+v_1⊗δ.

These are the actual crossed data of the
[preceding source note](2026-10-15-042203-branched-injective-columns-force-perfect-source-summands.md).
Write

    E=(M --h--> S),       A=[[S,S],[M,S]],
    r=dim Ne_0,           s=dim Ne_1.

The ordinary dimension is 22+3(r+s). Upper vertices are e_0,e_1 and
lower vertices f_0,f_1. The lower arrows c_0,c_1,d copy a_0,a_1,b;
the forward bridge is g:e_0→f_0 and t:e_1→f_1. In particular

    gc_i=a_i t,       td=bg,       gx=a_1b,       xg=c_1d.

Write bar T for a right C-module inflated to the upper quotient of A.
All syzygies below are minimal. Right projectives are P_z=zA; left
projectives are Q_z=Az. The field dual is D.

The following ingredients are used at their recorded constructing-agent
evidence levels, without an independent audit:

1. Since gl.dim S=2, finite-base conversion preserves both dg-dual
   perfection tests in A (claim88).
2. A sincere right socle of N forces id(A_A)=∞, by the opposite
   sincere-socle argument in Section 1 of the preceding note (claim89).
3. Sections 3, 5, 7 and 8 of that note give these source facts, without
   a nonzero-cycle hypothesis: L_1 and e_0C recur when they occur in N;
   the relation-rank test excludes the other indecomposable sources
   generated at 0 with socle only at 1, apart from T_2 of dimension
   (2,3). There is a finite-pd module Q in an exact sequence
   0→S_e0→Q→bar T_2→0. Finally finite pd of the upper right S_e0 is
   incompatible with either regular side being finite.
4. Either finite regular side requires equality of the integral Cartan
   row lattices (claim101). An exceptional primitive dg corner excludes
   asymmetry (claim93).

## 2. Lower loops force a source in the third injective syzygy

Assume s>0 and put J=D(Ae_1), a RIGHT injective. Let π:N→T be a split
right C-module projection satisfying

    π(n)=π(δ)=0.                                      (1)

There is an actual direct summand

    bar T^(3s)  in  Ω_A³ J.                           (2)

No condition on α or δ being nonzero is needed.

### The selected lower projective generators

The left socle of Ae_1 consists of w⊗Ne_1 at f_0 and possibly a subspace
of span{a_0,a_1} at e_0. The two left c_i maps are jointly injective on
the lower row at f_1, and e_1 is not in the socle. Thus the projective
cover of J is

    P_e0^a ⊕ P_f0^s → J,        0≤a≤2.

Choose the lower generators as the dual basis of w⊗Ne_1. Their c_0 and
c_1 images form an independent basis at f_1. Hence the kernel Z has no
lower c_i component at f_1. All its f_1 components come from the upper
projectives.

Every lower c_0d lies in Z: the corresponding injective image is zero,
since d annihilates w⊗Ne_1. These s vectors give independent classes in
the TOP of Z at f_0. Incoming d-images have only upper components, while
incoming g-images in a lower P_f0 can involve c_1d, from xg=c_1d, but
never c_0d. Choose s summands P_f0 in a minimal cover of Z whose
generators map to these c_0d vectors.

Their c_0 and c_1 vectors lie in the next kernel Y, since c_0d c_i=0.
They are independent in the top of Y at f_1. No kernel at f_0 has a
lower identity coefficient in these selected projectives: their images
were independent top generators of Z. Incoming t-images also cannot
reach their lower c_i components. Choose the resulting 2s copies of
P_f1 in the minimal cover of Y.

### The split kernel

For each selected P_f0, the K-parts of its two incoming P_f1 copies map as

    N^4 → N,       (z_0,z_1,z_2,z_3) ↦ z_0+z_3.

The scalar kernel is N³. In the next kernel, no selected P_f1 identity
coefficient occurs. Its image would have a nonzero selected lower c_i
component. Other top generators were chosen complementary to those
components, and radical images from other cover summands cannot reach them.

Project each selected N^4 onto its displayed scalar kernel, then apply
π. Kill all other components. This defines a retraction onto T^(3s).
It commutes with the upper C-actions. The only remaining incoming actions
on these K-components come from the lower d vectors via

    dx=v_0⊗n+v_1⊗δ,

and these are killed by (1); d c_i=0. There are no lower identities from
which a negative generator could enter K. The scalar kernel tensored
with the given inclusion T→N supplies the section. This proves (2),
including A-linearity of both maps.

## 3. The left regular dimension is infinite whenever s>0

If (soc N)e_1≠0, decompose N as in Section 8 of the preceding source
note and select an indecomposable summand T with (soc T)e_0=0. Its
projection kills n and δ, so (2) would force finite pd of bar T if
id(_A A) were finite. The source facts in Section 1 exclude every such
T, including T_2 through the upper-simple Euler obstruction. Therefore

    (soc N)e_1≠0  ⇒  id(_A A)=∞.                      (3)

If the socle is only at 0, the actual C-module has form

    N=V^v⊕L_0^u,       V=e_1C,       v=s>0,
    r=u+v.

For later use, bar V has the exact minimal recurrence

    Ω_A²(bar V)=bar N².                               (4)

Indeed P_e1→bar V has kernel tA; the cover P_f1→tA has kernel K's
lower row N². Since V occurs in N, (4) proves pd_A(bar V)=∞.

If u≥2, choose a projection onto one L_0 summand that kills n. It also
kills δ, which lies in the V-socle. Formula (2) would force finite pd
of S_e0 under a finite left regular dimension, contradicting the recorded
source Euler obstruction.

If u=0, r=s and the two rational Cartan row spaces differ. One has
normal vector (1,-1,-1,1), while the other's normal is

    (2r-1,2-r,-(2r-1),-(2-r)).

They could agree only for r=-1. Thus both regular dimensions are infinite.

If u=1, the integral Cartan condition forces v≡0 modulo 3. For v>0 it
therefore forces v≥3. Choose a nonzero functional on the V-multiplicity
space killing the V-components of both n and δ. It gives a split
projection N→V satisfying (1). Equations (2) and (4) contradict a finite
left regular dimension.

For the asserted congruence, use the right Cartan matrix

    H=[ 3    2   3  2 ]
      [ 1    1   1  1 ]
      [ r+1  s   3  2 ]
      [ 2r   2s  1  1 ].                              (5)

At r=v+1,s=v, entries of H^t H^(-1) require both
(2v-1)(v+3)/3 and (v-1)(v+3)/3 integral. Together they force 3|v.
These cases prove

    s>0  ⇒  id(_A A)=∞.                               (6)

## 4. A recurring LEFT module on the lower vertices

Let F be the left A-module supported on the lower vertices with basis
w at f_0 and v_0,v_1 at f_1, actions c_i v_j=δ_ij w, and all other
radical actions zero. This is L placed on the lower copy of C.
Write A_i:Ne_0→Ne_1 for the two actual right arrow maps and define

    Δ:(Ne_0)³→(Ne_1)²,
    Δ(z_1,z_2,z_3)=(z_1A_1+z_3A_0, z_2A_0-z_3A_1).    (7)

There are two useful recurrence statements:

    coker Δ≠0 ⇒ F is a summand of Ω_A² F;              (8)
    Nb=0, n=0, coker Δ=0, ker Δ≠0
                 ⇒ F is a summand of Ω_A³ F.          (9)

Here Ω is for LEFT modules.

### The first two covers and the quotient recurrence

The cover Q_f1²→F has kernel H_1 of dimension vector (4,2,3,0).
Its minimal cover is

    Q_e1² ⊕ Q_f0³ → H_1.

The upper generators are the two t vectors. The lower generators are

    ρ_1=(c_1,0),       ρ_2=(0,c_0),       ρ_3=(c_0,-c_1).

In Z_2=Ω²F, the K-part of Q_e1² is F⊗(Ne_1)². The incoming negative
actions from the upper kernel span F⊗im Δ. There are also the three
lower vectors d_j in the Q_f0 summands. The upper kernel generators
whose images can enter this K-part through x are

    (a_1,0)-g_1,       (0,a_0)-g_2,       (a_0,-a_1)-g_3.

Their x-images are w⊗η_j-c_1d_j, where

    η_1=(u_1,0),       η_2=(0,u_0),       η_3=(u_0,-u_1).

Project (Ne_1)² to Q=coker Δ, choose a linear section, and use the
induced projection on F⊗(Ne_1)². Extend the projection by

    d_j ↦ v_1⊗[η_j],       c_0d_j ↦ 0,
    c_1d_j ↦ w⊗[η_j],

and by zero on upper components. This kills the displayed x-images.
It kills all other incoming negative actions by (7); negative actions
on upper bridge components vanish. The remaining arrow identities are
the defining actions of F. It is therefore an A-linear retraction onto
F⊗Q. The chosen section inside the K-part gives its inclusion. This
proves (8), with multiplicity dim Q, over any characteristic.

### The kernel recurrence

If Δ is onto, the minimal cover of Z_2 has three Q_e0 generators for
the displayed upper relations and three Q_f1 generators for the d_j.
Its K-part from Q_e0³ maps by F⊗Δ, so F⊗ker Δ lies in Ω³F.

No upper e_0 identity coefficient lies in this kernel: the three upper
relation images are independent in the top. The only upper e_1
coefficients that can enter the selected K-part come from b vectors;
their negative products involve Nb. Lower primitive x vectors enter
it through dx, involving n and δ. Upper socle paths enter it through
xc=w⊗α and x(a_1b)=w⊗δ. All these terms vanish under Nb=0,n=0.
Products through a forward bridge vanish as well. Projection to ker Δ
inside the selected K-part, zero elsewhere, is consequently A-linear
and splits its inclusion. This proves (9), with multiplicity dim ker Δ.

Each nonzero recurrence implies pd(_A F)=∞. In particular A_0=A_1=0
and s>0 give (8) with multiplicity 2s. If Nb=0,n=0, the only remaining
case is that Δ is an isomorphism. It requires r=2a,s=3a for some a>0.
But equality of regular Cartan lattices is impossible for these dimensions:
the (0,0) entry of H^t H^(-1) is

    -(2a²-9a+1)/(3a).

Integrality would force a=1; at a=1 its (1,0) entry is 1/3. Consequently,
when Nb=0,n=0,s>0 and the regular Cartan lattices agree, F has infinite
left projective dimension. The isomorphism case is excluded by Cartan.

## 5. Opposite infinity when the right socle is only at 1

Assume (soc N)e_0=0. Then Nb=0 and n=α=δ=0. First suppose r>0.
Put J'=D(f_0A), now a LEFT injective. Its cover is

    Q_e1^s ⊕ Q_f0² → J'.

The lower generators are the functionals dual to c_0d,c_1d. The upper
generators are dual to w⊗Ne_1. The g vector in the FIRST Q_f0 lies in
the kernel Y, since the only nonzero primitive forward image is
xg=c_1d. It is a nonzero top generator of Y at e_0. Incoming a_i
images give upper loop paths; incoming g images from Y at f_0 cannot
have a lower identity coefficient and likewise do not reach this g.

Select the corresponding Q_e0 summand in a minimal cover of Y.
Its entire K-column L⊗Ne_0 maps to zero because Kg=0. It therefore
contains F^r in Ω²J'. Projection onto this selected K-column is an
A-linear retraction. Upper identity coefficients cannot occur in the
kernel, since the chosen generator was in the top. Incoming b products
give Nb=0; incoming d products of primitive x give n=δ=0; incoming x
products of upper socle paths give α=δ=0. All remaining bridge products
vanish. Thus

    F^r is a direct summand of Ω²(_A J').              (10)

Section 4 and the Cartan alternative show that id(A_A)=∞ for r>0.
The maps u_i do not need to be zero: their contributions to the other
upper kernel generators do not change the selected g or the preceding
projection.

If r=0, N=L_1^s. The (0,0) entry of H^t H^(-1) is (7s-1)/(3s), so
the regular Cartan condition permits only s=1. For s=1 take instead
J''=D(f_1A), with cover Q_e1²⊕Q_f0. Its first kernel contains the four
upper a_i vectors in Q_e1². Their x-images span at most two dimensions,
and all other outgoing radical actions vanish on them. No incoming
radical image in this kernel has an a_i component in those two Q_e1
summands: upper identity coefficients are zero and lower bridge images
lie in the Q_f0 component. Hence at least two copies of the upper LEFT
simple S_e0 split off.

At (r,s)=(0,1), that left simple's projective Euler row is

    (1/3,1/3,2/3,-4/3),

so its pd is infinite. This proves id(A_A)=∞ also in the last case.

## 6. Opposite infinity when the right socle is only at 0

Here N=V^v⊕L_0^u, v=s>0, and A_0=A_1=0. Thus F has infinite left
pd by (8). Use J''=D(f_1A). Its cover is

    Q_e0^(2r) ⊕ Q_f0^ε → J'',

where ε is one if n=δ=0 and zero otherwise. Identify the upper
generators with DN_0⊕DN_0, where N_0=Ne_0.

The following elementary projection supplies a copy of F in the first
kernel. Choose a nonzero functional ℓ on N_0 annihilating n,α,δ.
Choose z,y∈N_0 and μ∈DN_0 such that

    ℓ(z)=1,       y∈N_1b,       μ(z)=0,       μ(y)=1.  (11)

On the K-part indexed by λ=(λ_0,λ_1)∈DN_0² set

    λ⊗v_i⊗z' ↦ λ_0(y)ℓ(z')v_i,
    λ⊗w⊗z'   ↦ λ_0(y)ℓ(z')w,

and set the map to zero on all other components. It commutes with the
left C-action. Incoming d and x products are killed by ℓ(n)=ℓ(α)=ℓ(δ)=0.
For an upper b component in the kernel, its coefficient λ annihilates
N_1b, because its injective image is the dual b-map. Thus λ_0(y)=0,
which kills the only remaining incoming negative products. There are
no upper identity coefficients. Products in the optional Q_f0 summand
are killed by the projection. This verifies A-linearity.

The section takes F into the copy with coefficient (μ,0) and source
vector z. Its injective image is zero by μ(z)=0, and (11) makes the
composite the identity. Hence F is a direct summand of Ω(_A J'').

Such choices exist in every case not already excluded by Cartan:

- If u≥2, choose ℓ to annihilate N_1b+kn; this leaves a nonzero
  functional on the L_0-part. Then z is outside N_1b, so any nonzero
  y∈N_1b is independent of z and an appropriate μ exists.
- If u=1, Section 3's Cartan congruence gives v≥3. Since r=v+1≥4,
  a nonzero ℓ killing n,α,δ exists. The space N_1b has dimension v≥3,
  so choose y outside kz and then choose μ.
- If u=0, the rational Cartan row spaces already differ.

Thus id(A_A)=∞ for this right-socle support as well.

## 7. Conclusion and boundary

For s>0, (6) gives infinite left regular dimension. A sincere right
socle gives opposite infinity by the recorded socle theorem. The two
nonsincere cases are Sections 5 and 6. Therefore

    Ne_1≠0  ⇒  id(_A A)=id(A_A)=∞.                    (12)

If Ne_1=0, the primitive dg corner e_1Ee_1 is k. Claim93 makes the
two dg dual-perfection tests symmetric, and claim88 transports that
conclusion to A. No assertion that either dimension is finite is needed.
This proves GSC for every member of the family.

In particular every zero-cycle N=T_m construction is excluded. For
m≥3, Δ in (7) is onto with kernel dimension m-2, so F recurs in Ω³F;
the selected g projection (10) supplies F^m in the second left-injective
syzygy. This includes the 43-dimensional m=3 endpoint-coupled input,
over every field and for all endpoint parameters. Its nonsplit full
row is retained throughout; it is not replaced by its cohomology.

This is not a classification of arbitrary negative bimodules over S.
It requires the actual left coefficient L=D(e_0C), the single pairing
image k·a_1b, and the displayed compatible actions. Different left
coefficients, other pairing images, higher amplitude and other bases
remain outside the theorem.

## 8. Exploratory computation and provenance

The proof consists of module maps and Cartan calculations. Its all-field
conclusions do not depend on a finite computation. The preceding source
proof is assistant (pi)'s work, committed as 0772101e6; it is used at its
recorded evidence level, not independently rechecked here.

Exploratory QPA work used release 0.2.1 over GF(5), after the repository
preflight passed. All actual algebra, kernel, Hom and composition
operations used QPA. SymPy was used only for scalar Cartan calculations
and the rank of a matrix of QPA-computed compositions. Scratch is under

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-15-zero-cycle-columns/

Completed diagnostics included three zero-cycle right-dual tests through
four, six opposite-dual tests with socle only at 1 through four, and two
opposite-dual tests with socle only at 0 through four. None supplied a
finite regular side. A third socle-at-0 pilot completed left injectives
0,1,2 with answers 2,2,None; its last bound-four test was deliberately
stopped and remains uncomputed.

Short QPA Hom-composition tests detected actual retracts, not just matching
dimension vectors. For the zero-cycle N=T_2⊕V input, Ω³D(Ae_1) contained
T_2 with multiplicity 24, exceeding the theoretical lower bound 12.
For N=T_3 with zero or nonzero endpoint lifts, F split from Ω³F and
from the second syzygies of the tested left injectives. These were
discovery checks; the written maps above are the infinity proofs.

An initial presentation with a simple-source component of n contained
a redundant linear arrow. QPA rejected its module operations as
nonadmissible. Eliminating that arrow using the defining dx relation
gave the checked presentation and expected Cartan matrix before the
opposite diagnostics were run. No result is inferred from the rejection.

No data/ files were produced. No independent mathematical audit was run.

## Canonical implications

Strengthen claim122 to the entire branched injective-column family.
Remove zero-right-cycle and nonsincere-right-socle variations of this
fixed family from the current counterexample frontier, including the
43-dimensional T_3 input. Preserve the earlier first-syzygy source and
relation-rank proofs in their evidence note; the present third-syzygy
and opposite-module arguments finish the remaining cases.

A new crossed attempt over this base must change the left coefficient
or leave the specified pairing family. The dg and corrected-counit
routes outside these hypotheses retain their recorded status. No finite
asymmetric regular side or GSC counterexample has been constructed.
