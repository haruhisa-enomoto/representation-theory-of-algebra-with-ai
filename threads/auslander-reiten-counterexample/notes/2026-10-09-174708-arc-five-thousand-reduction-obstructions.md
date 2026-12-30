# Constraints on reducing the ARC algebra below 5,000

Date: 2026-10-09T17:47:08+09:00
Agent: /root
Status: proved/agent; specified rational socle calculations and scalar identities are verified-computationally

## Scope

The active target is an ordinary ARC algebra of dimension below 5000. The
standing example remains the 9688-dimensional algebra in the
[periodic quotient construction](2026-10-09-160349-arc-below-ten-thousand.md).
This note excludes several reductions of that construction; it does not give
a smaller counterexample or a lower bound among all ARC algebras.

The new arguments have constructing-agent provenance and have not been
independently audited or owner-checked. Use the established rational core E,
its ff-simple X, the kernel bimodule V of dimension 10496, and the extension

    0→V→F→U_2 direct-sum U_4→0,       dim F=10896.

Here E has dimension 200 and is weakly symmetric; U_H is its regular bimodule
with the existing scaling twist. Mathematical modules are left modules.
The four computational multiplicity modules are right modules.

## 1. The new connecting bimodule is already projective-free

Write S_i^r for the right simple and G_i=S_i^r tensor_E V, in order
ee,ef,fe,ff. The existing projective-summand lemma identifies projective
E-bimodule summands of a side-projective W with projective summands of its
four right modules S_i^r tensor_E W. Its use of weak symmetry and essential
socles is recorded in Section 2 of the
[earlier minimality note](2026-10-09-105849-tachikawa-ii-minimality-obstructions.md).

The four G_i are projective-free, and Python QPA reconstructs their saved
actions and checks

| i | dim G_i | socle multiplicities at ee,ef,fe,ff |
|---|---:|---|
| ee | 8 | (0,0,0,1) |
| ef | 60 | (0,0,1,2) |
| fe | 60 | (0,1,0,2) |
| ff | 130 | (1,2,2,0) |

In particular S_i^r does not occur in soc G_i for any i.

Apply S_i^r tensor_E − to the displayed extension. It is exact because the
bimodule sequence splits on the left. The twists fix the simples, so

    0→G_i→T_i(F)→(S_i^r)^2→0.

Suppose an indecomposable projective P_j is a summand of T_i(F). Its map to
(S_i^r)^2 cannot be zero: otherwise P_j embeds in G_i, and injectivity splits
it off, contrary to projective-freeness. Thus j=i. Every map P_i→(S_i^r)^2
kills rad P_i. Since P_i is nonsimple and weak symmetry gives soc P_i=S_i^r,
its socle lies in rad P_i and hence embeds in G_i. This contradicts the
socle table. Therefore T_i(F) has no projective summand for every i.

The projective-summand lemma now shows that F has no E^e-projective summand,
for every choice of the two extension classes. Thus projective cancellation
cannot reduce the 10896-dimensional F in this fixed construction. This
does not assert uniqueness of F as the extension classes vary.

## 2. A Cartan bound for a fixed evaluated kernel

For a side-projective E-bimodule W put

    D_ij=dim e_i W e_j,      H=G^(-1)D,      K=D G^(-1),

where the core Cartan matrix is

    G=[[32,16,16,8],
       [16,16, 8,8],
       [16, 8,16,8],
       [ 8, 8, 8,8]].

Both H and K have nonnegative integer entries. H records the left projective
multiplicities, and K the right ones. In particular the ff-column of K is
the dimension vector of W tensor_E X. The projective dimensions are

    p=(72,48,48,32),       dim W=sum_(i,j) K_ij p_j.

Assume W tensor_E X has the same projective-free stable class as V tensor_E X
and that W has no projective bimodule summand. The right-side version of the
projective-summand lemma makes W tensor_E X projective-free. Stable uniqueness
and the established evaluated kernel therefore give

    K_(−,ff)=(48,32,32,18)^t.                         (1)

Use indices 0,1,2,3 in the displayed order. From H=G^(-1)KG and (1),

    H_33=−8 + sum_(j=0)^2 (K_0j−2K_1j−2K_2j+4K_3j).

Consequently the following exact identity holds:

    dim W = 4256 + 12 H_33 + sum_(i=0)^3 sum_(j=0)^2 c_ij K_ij,

    c=[[60,36,36],
       [96,72,72],
       [96,72,72],
       [24, 0, 0]].                                  (2)

All terms after 4256 are nonnegative. Thus dim W≥4256. If W is used as the
kernel of an extension by U_2 direct-sum U_4, its unreduced triangular algebra
has dimension

    2 dim E + dim W + dim U_2 + dim U_4 ≥ 5056.        (3)

This narrowly excludes an unreduced algebra below 5000 within that scheme.
It does not exclude a subsequent equivariant corner, a different core,
a different evaluated kernel, or a direct replacement of F.

If one additionally preserves the right evaluation, so that
H_(ff,−)=(48,32,32,18), a second exact identity gives

    dim W=5348
      +9 H_10+18 H_11+18 H_12
      +9 H_20+18 H_21+18 H_22
      +162 K_00+108 K_01+108 K_02.                    (4)

The dimension is therefore at least 5348 and congruent to 5348 modulo 9.
It is also divisible by 8, because every right projective dimension is
divisible by 8. The first possible integer is 5384. In this narrower
two-sided scheme the unreduced triangular algebra consequently has dimension
at least 6184. No module realizing either numerical bound is asserted.

The finite verifier checks (2) as a polynomial identity in the twelve free
entries of K, and (4) modulo its displayed row equalities. It uses exact
rational arithmetic, with no reliance on a floating-point optimum.

## 3. Why a numerical mutation value of 3,456 is not an algebra dimension

For the current F the two projective multiplicity matrices are

    H_F=[[ 4, 2, 2, 2],          K_F=H_F^t.
         [16,16,16,14],
         [16,16,16,14],
         [48,32,32,20]]

Every entry is positive. Thus each e_j F is a right projective generator,
and each F e_j is a left injective cogenerator.

Consider a nontrivial two-term mutation of the projective generator of E
at a proper subset of vertices, using complexes

    T_i=[P_i --a_i→ Q_i],

in cohomological degrees −1,0, with Q_i in the additive category of the
unmutated projectives. Each a_i has a nonzero kernel. Otherwise P_i, which
is injective, would split off Q_i, contrary to the choice of its summands.

For the triangular algebra let D_0(P)=(P,FP,id) and D_1(P)=(0,P).
Attempt to use D_0(T) and another such core mutation D_1(T') as a tilting
complex. Since the second mutation is at a proper subset, T' contains a
stalk projective P_j. The cross Hom complex contains

    Hom_E(P_j, F tensor_E T_i).

Its degree −1 cohomology is e_j F tensor_E ker a_i. Right projectivity makes
this identification exact, and the generator property makes it nonzero.
Thus the proposed total complex is not tilting. If only the lower block is
mutated, the dual calculation gives a nonzero cokernel Hom_E(ker a_i,F e_j)
in a nonzero degree. Hence this entire proper-subset, one-step construction
fails to produce an ordinary derived-equivalent receiver.

For example, replacing the three classes other than ee by [P_ee]−[P_i]
on both sides transforms the Cartan matrices formally to S^t G S and
S^t D_F S, where

    S=[[1, 1, 1, 1],
       [0,−1, 0, 0],
       [0, 0,−1, 0],
       [0, 0, 0,−1]].

The sum of the two diagonal Euler matrices and the connecting Euler matrix
is 3456. The nonzero shifted Hom group above prevents interpreting this as
the dimension of an ordinary endomorphism algebra. Longer tilting complexes
are not excluded by this argument.

## 4. The corner leaves a separate cancellation problem

The 9688-dimensional algebra uses the 190-dimensional diagonal corner E'
and a connecting bimodule F' of dimension 9308. Their established corner
matrices give

    G'^(-1)D_F'=
      [[−17/2,−11/2,−10,−9/2],
       [ 11/2,  9/2,  6, 7/2],
       [   30,   26, 48,  20],
       [   20,   28, 32,   8]].

Since det G'=4096, these multiplicities would be forced if F' were left
projective. The negative entries exclude that possibility. Symmetry of the
two corner matrices gives the same conclusion on the right.

Thus F' is projective on neither E'-side. This is consistent with the earlier
proof, which used the complete-resolution support argument rather than side
projectivity after the corner. Section 1 does not settle projective bimodule
summands or suitable relative quotients of F'. Those remain possible avenues
for reducing the final algebra.

## Evidence and canonical implications

The new finite package is
[arc-5000-obstructions](../../../results/auslander-reiten-counterexample/arc-5000-obstructions.md).
It reconstructs the four rational modules from the existing saved actions,
checks their socles, and verifies the scalar identities and positivity data.
The module identification and all-degree ARC proof remain the inherited
constructing-agent arguments. No final large bimodule was materialized.

The best dimension remains 9688, and the below-5000 goal remains active.
The new restrictions concern projective cancellation before the corner,
fixed-evaluation kernel replacements, and the specified two-term mutations.
They do not prove a minimum or exhaust other constructions.
