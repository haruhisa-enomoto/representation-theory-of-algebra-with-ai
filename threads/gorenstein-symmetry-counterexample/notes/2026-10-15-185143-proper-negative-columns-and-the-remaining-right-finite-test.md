# Proper negative columns and a remaining right-finite test

Date: 2026-10-15T18:51:43+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: the normalized pointed families below over every field.

Subsequent boundary: the [complete cyclic-column classification](2026-10-15-191439-two-opposite-projections-close-proper-negative-columns.md)
closes both residual tests in Section4 and every other coefficient
addition in this family. The core proofs below remain valid ingredients.

## 1. A proper quotient of the negative projective column

Put p=m-1 and use the base

    S=k(0 --a_0,...,a_p-->1 --b-->2 --c-->0)/(ca_i),
    B=S/(a_pb), m≥2.

For 0≤r≤m-2 define the LEFT module

    L_r=Be_2 / span{a_i b : r≤i<p},     t=m-1-r≥1.

It has basis ℓ_2 at2, ℓ_1=bℓ_2 at1, and ℓ_(0,i)=a_iℓ_1 at0
for i<r. All other radical actions vanish. Its vector is (r,1,1).
Choose N_0=S_2 or e_2B, a finite right B-module N', and N=N_0⊕N',
pointed by the top generator n of N_0. Form

    M=kx⊕ky⊕(L_r⊗N), h(x)=a_pb, h(y)=a_pbc, h(L_r⊗N)=0,
    xc=y, cx=ℓ_2⊗n, cy=ℓ_2⊗nc,
    A=[[S,S],[M,S]].

Other actions come from the specified bimodule structure and zero
remaining primitive actions. In particular a_i bcx=ℓ_(0,i)⊗n for
i<r; these products are NOT discarded. These are compatible crossed
data, of dimension9m+20+(r+2) dim N.

**Theorem.** Every such A has id(_A A)=∞. Its core R, obtained by
N'=0, has both regular dimensions infinite. If

    Hom_B(N',N_0)≠0,                                    (1)

then A also has id(A_A)=∞. Thus a finite RIGHT side requires N'≠0
and Hom_B(N',N_0)=0. This is a necessary condition, not a finite-side
criterion. The statement concerns the displayed pointed family; it
does not classify every crossed extension with the same kernel.

## 2. The core source returns and injective attachment

Use the notation Q_i,P_i,U of
[the b-chain proof](2026-10-15-182811-left-b-chains-have-symmetric-regular-dimensions.md).
In the simple pointed core, the only change from that proof is that
A_iBCx≠0 for i<r. Thus P_0 has r additional upper simple vectors.
The generators of K_1,K_2,K_3 are the same, with

    dim K_2=6m+2, dim K_3=3m+1+r.

For i<r, r_iBCx=-(A_iBCx) in the P_0 coordinate; these r vectors
are independent. For i≥r, r_iBCx=0. In the fourth kernel the
generators z_i=((BCx)_i,0) therefore occur only for i≥r.
The generator z_p is still contained in the K_2 submodule generated
by u'_i,t. The others give exactly t=m-1-r simple summands:

    Ω_R^4 U≅Ω_R² U⊕U^t.                                (2)

The path spans have the cover-minus-kernel dimensions and radical
covers, just as in the b-chain proof. This is an actual decomposition,
and proves pd_R U=∞.

A map K_3→P_0 has the same form r_i↦Σ_j λ_ji A_j, q↦μxc.
For i≥r, vanishing of r_iBCx imposes λ_ji=0 for j<r.
The relation qg_0=r_pBC imposes λ_jp=μδ_jp. No other constraints
occur. Thus the Hom space has dimension

    mr+(m-r)(m-r-1)+1.

The restriction from Hom(Q_1^m⊕P_0,P_0) again has dimension1.
Consequently

    dim Ext_R³(U,P_0)=mr+(m-r)(m-r-1)>0.                 (3)

The return (2) repeats this Ext obstruction, proving right infinity.

For the projective pointed core, V=bar(e_2B) still has Ω_R²V≅V:
the P_2 and Q_2 columns are unchanged. A map from its first kernel
to P_0 sends g_2 to Σ_i λ_i A_iB, but now must satisfy λ_i=0 for
i<r, since its x-action must vanish. Restriction from Hom(Q_2,P_0)
has image kA_pB; the extra upper coefficient vectors are killed by g_2.
Therefore

    dim Ext_R¹(V,P_0)=m-r-1=t>0,                         (4)

and right infinity follows from the two-step return.

For the upper injective I_1=D(Re_1), retain the trace-zero array space
W of the b-chain proof. Its second kernel has the same generators
r_T,q_j. The new r_TBCx terms generate all the added r m copies of
the right coefficient in the P_0 columns: projection of W onto its
first r rows is onto, since the trace can be corrected in row p.
This verifies that no new generators are needed.

The coefficient copies in the third kernel are now indexed by

    W_0={T∈W : T_ij=0 for all i<r and all j},
    dim W_0=m(m-r)-1.

The m-1 vectors E_pj, j<p, remain in W_0 and attach to the P_2
generators t_j exactly as before. A complement gives

    Ω_R³ I_1≅P_2^(m-1)⊕V^(m t),                        (5)

where V is U in the simple case and bar(e_2B) in the projective case.
For completeness the preceding second-kernel vector is

    (m-1,0,m-1+rm,m²-1,m²-1,m²-1)       in the simple core,
    (m-1+rm,0,m-1+rm,m²-1,m²-1,m²-1)    in the projective core.

These dimensions, the displayed path generators, and their radical
covers verify exactness. No division is used. Equation (5) and the
source returns prove LEFT regular infinity over every field.

## 3. Additions and the opposite Hom test

The full algebra is R⋉(L_(r,f)⊗bar N'), with lower left factor and
upper right coefficient. The old point embeds L_(r,f) into Re_2,
through Cx,BCx and the retained A_iBCx. Claim140 forces finite left
regular dimension to descend to R, contradicting (5).

Apply claim140 to the opposite extension to test the other side.
Its left factor is bar N' and its right factor is L_(r,f); their
upper and lower supports are separated. It suffices that

    Hom_R(bar N',R)≠0

between RIGHT modules. Every map from an upper inflated module into
R lands in the part killed by the upper-to-lower bridges. On the upper
rows the bridge is the identity on S; on the lower rows it is h:M→S.
Its common kernel is exactly L_r⊗N_0. Hence

    Hom_R(bar N',R)≅Hom_B(N',N_0)^(dim L_r).

Condition (1) therefore gives right-side descent to the right-infinite
core. This proves the theorem. For r=0 the stronger unchanged-P_0
argument already excludes every addition by claim141. When r>0 all
lower projectives can change, so that argument is unavailable.

## 4. The smallest projective-point case has only two remaining tests

Take m=3,r=1,N_0=e_2B. A finite RIGHT side could occur only for

    N'=U_12=e_1B/soc(e_1B),                              (6)
    N'=e_1B⊕S_1^s, s≥0.                                (7)

This is a necessary reduction; neither case is asserted finite.

First assume Hom_B(N',e_2B)=0. A nonzero top at0 would map to the
socle S_0 of e_2B, so N' is generated at1,2. Then N'e_0 is the image
of c, and every a_i acts by zero. It is a representation of the line
1→2→0. Its interval decomposition over any field excludes S_0 and
e_2B by the Hom test. Thus

    N'=S_1^s ⊕ U_12^u ⊕ (e_1B)^v ⊕ S_2^w.              (8)

We now use only necessary integer Euler conditions. Put h=u+w and
D=v+2h. The Euler matrix of E=(M→S) is

    C=B_0-ℓ n,
    B_0=[[3,3,2],[1,1,1],[1,0,1]], ℓ=(1,1,1)^t,
    n=(1+v,s+u+v,1+v+h).

The determinant is -D. If D=0, the right and left null lines are
spanned by (-1,0,2)^t and (0,s,1-s)^t. They differ. A perfect dual
on either side would make the corresponding rows or columns of C^t
lie in the integer span of those of C, impossible already over Q.

For D>0, either perfect dual forces C^t C^(-1) integral: the two
side conditions are inverse transposes, each with determinant1.
Write a=B_0^(-1)ℓ=(-1,0,2)^t and β=n B_0^(-1).
The rank-one inverse formula says the only possible denominator is
the outer product

    [(-1,-3,0)^t-n^t] β / (-D).

The entries of β are relatively prime to D jointly: B_0 is unimodular,
and gcd(D,n_0,n_2)=1, since n_2-n_0=h and D=v+2h while n_0=1+v.
Thus D must divide every entry of (-1,-3,0)^t-n^t.

If h=0, this forces v=1, giving (7). If h≥1, it forces D|(h-1).
Since D≥2h, one has h=1. The remaining divisibility is

    D | 1+s+u.

If w=1,u=0, this requires s≥1. The right socle of N then contains
S_0 from e_2B and both S_1,S_2, so is sincere. Claim89 makes a perfect
left dg dual force the opposite perfect too, contradicting established
left regular infinity. The same exclusion applies when u=1 and s>0.
Finally u=1,s=0 forces D|2, hence v=0, giving (6).
This proves the two remaining tests.

## Canonical implications

Proper negative projective-column quotients retain LEFT infinity under
all normalized right-coefficient additions. Any asymmetric continuation
here must instead construct a finite RIGHT side, and its added coefficient
must have no map to the pointed core module.

For m=3,r=1 with projective point, Hom, Euler and sincere-socle tests reduce
the remaining possibilities to (6) and (7). The exact finite side remains
unproved. Scratch GF(5) prefixes for (6), for s=0 in (7), and for s=1,2,3
supply no finite whole side; these are discovery observations, not infinity
certificates. No new data/ file or certified counterexample is produced.
