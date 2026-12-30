# The actual Schur matrix of a balanced coefficient family

Date: 2026-10-25T00:14:27+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: `/root/field_reductions`, from
the parent's proposed rank-two correction formula.
Status: `proved/agent`, over any field; not independently audited or
owner-checked. No computation, coefficient-module census, or source
search is used.

This is a new construction consequence of the actual operator and
pushout maps. It uses the source, Hom and basicization hypotheses of
[`2026-10-25-001427-regular-coefficient-summands-force-an-even-basic-cartan-determinant.md`](2026-10-25-001427-regular-coefficient-summands-force-an-even-basic-cartan-determinant.md), but does
not require the regular coefficient T to be retained. In particular it
allows the changed left c,d actions. The strict pushout itself is the
constructing input of `/root/graded_realization` in
[`2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md`](2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md).
No independent proof audit is performed.

## 1. Data and conclusion

Let C_1,...,C_m be pairwise nonisomorphic indecomposable finite right
T-modules, and form the actual unbuffered generator

    G=P0+P1+P2+E_(C_1)+...+E_(C_m).

The preceding operator/basicness theorem makes this a basic generator
list. An arbitrary redundant coefficient list must first be decomposed
and deduplicated; a raw grouped Hom determinant is not substituted
for the basic Cartan determinant.

For each i put

    mu_i:C_i tensor_T I -> C_i,
    r_i=rank mu_i, k_i=dim ker mu_i, c_i=dim coker mu_i,
    n_i=dim C_i=r_i+c_i,
    t_i=dim Hom_T(C_i,T),
    h_ij=dim Hom_T(C_i,C_j).

Thus U_i=P0^(r_i)+Y^(k_i)+P1^(c_i), while X_i has dimension vector
(r_i+k_i,n_i,n_i). Let H_T=(h_ij), and write t,c,k for the indicated
column vectors. Define

    S=H_T+t c^tr+(2c+k-t) k^tr.                             (1)

The Schur complement of the three old-projective Hom block is exactly
S. If every coefficient endomorphism residue is k, then

    det C(End_B(G))=-det S.                                  (2)

In general, let delta_i=dim_k(End_T(C_i)/rad), and D=diag(delta_i).
Then D^(-1)S is an integral matrix and

    det C(End_B(G))=-det(D^(-1)S).                            (3)

These are ordinary Hom identities, not regularized Euler expressions.
All terms in (1) come from actual maps and lifting statements below.

## 2. Two ordinary chain-Hom spaces

The source X_i has b=0 and a'=identity. A map X_i -> Y must have
zero top image, because the top of Y has nonzero b action. Its
vertex1 and vertex2 components are therefore one functional on C_i,
and the a equation forces it to vanish on im mu_i=C_i I. Conversely
every functional on C_i/C_i I gives an R-map into rad Y. Hence

    h_R(X_i,Y)=c_i.                                         (4)

A map Y -> X_j is determined by its top image in ker mu_j; its
b-chain maps zero. Every such top image satisfies all relations.
Thus

    h_R(Y,X_j)=k_j.                                         (5)

The pushout decomposition of U_j contains Y^(k_j), mapping onto
these S0 directions by their ordinary top quotients. Consequently
every Y -> X_j lifts through rho_j:U_j -> X_j. Projective-source
maps lift as well, so

    Hom_R(U_i,U_j) -> Hom_R(U_i,X_j) is onto.                (6)

In particular the k_j terms cannot be discarded by applying the
older vanishing Hom_R(Y,X)=0 for the single untensored source X.

## 3. The full balanced-to-balanced block

The preceding actual coefficient-row argument gives

    h_R(X_i,P_a)=t_i for a=0,1,2,
    rho_j Hom_R(X_i,U_j)=0.                                 (7)

Therefore Hom_R(X_i,K_j)=Hom_R(X_i,U_j). Equation (6) gives

    h_R(U_i,K_j)=h_R(U_i,U_j)-h_R(U_i,X_j).                  (8)

The all-four-block operator formula consequently becomes

    h_B(E_i,E_j)
      =h_ij+2h_R(X_i,U_j)+2h_R(U_i,U_j)-h_R(U_i,X_j).        (9)

This equality explicitly includes both first-to-second and
second-to-first zero-operator maps.

Let A be the old-projective Hom matrix and a_i=(r_i,c_i,0).
Using (4),(5), Hom_R(Y,P_a)=0, and End_R(Y)=k, the three ordinary
terms in (9) are

    h_R(X_i,U_j)=t_i(r_j+c_j)+c_i k_j,
    h_R(U_i,U_j)=a_i A a_j^tr+k_j(r_i+c_i+k_i),
    h_R(U_i,X_j)=r_i(r_j+k_j)+c_i n_j+k_i k_j.               (10)

These identities use the actual summands in the strict pushout,
not a projective class for the generally nonprojective U_i.

## 4. Elimination of the ordinary projectives

In source-row Hom convention,

    A=[d+1   d    d-1]
      [d+2  d+1    d ]
      [d+4  d+3   d+1],     det A=-1.

Let 1 denote the three-entry column of ones, and put
chi_j=(r_j+k_j,n_j,n_j)^tr. The two actual cross blocks are

    row(E_i,P)=a_i A+t_i 1^tr,
    col(P,E_j)=2A a_j^tr+2k_j 1-chi_j.                      (11)

The second equality uses projectivity of each old P_a in the exact
sequence 0->K_j->U_j->X_j->0. Directly from the displayed A,

    A^(-1)1=(1,-1,0)^tr,
    1^tr A^(-1)=(-1,1,0),
    1^tr A^(-1)1=0,
    1^tr A^(-1)chi_j=c_j-k_j.                               (12)

Subtracting the product of the two cross blocks through A^(-1)
from (9), and substituting (10)--(12), cancels all r terms and gives

    S_ij=h_ij+t_i(c_j-k_j)+(2c_i+k_i)k_j,

which is precisely (1). This proves the proposed formula from
actual maps, including its Tor-related k_i k_j term.

The result is independent of the admissible left c,d values u,v:
they can change source kernels while these Hom dimensions remain
fixed. No assertion about global dimension follows from that
dimension invariance alone.

## 5. True Cartan normalization and a regular-column consequence

The old projective residues are k. By the nilpotent operator-kernel
theorem, the residue division algebra of E_i is that of C_i. Thus
the lower rows of the Hom matrix must be divided by delta_i to
obtain the integral Cartan matrix. Elimination through the unimodular
old block A gives the integral Schur matrix D^(-1)S and proves (3).

Its integrality is also visible termwise. Each h_ij and t_i is the
dimension of a finite module over the local algebra End_T(C_i),
so is divisible by delta_i. The same is true of c_i and k_i:
cokernel mu_i and kernel mu_i are natural finite modules for
End_T(C_i). Hence every row of (1) is divisible by delta_i. Formula
(2) requires split residues; it is not assumed in (3).

If T belongs to the additive closure of the coefficients, write its
regular decomposition as T=sum C_j^(b_j). Additivity gives

    H_T b=t,       c^tr b=1,       k^tr b=0.

The last two equalities use mu_T:I -> T, which is injective with
one-dimensional cokernel. Therefore

    S b=2t.                                                 (13)

The coefficient vector b is nonzero modulo2 because c^tr b=1.
After division by D, (13) gives a nontrivial kernel of the true
integral Schur matrix modulo2. This recovers the even-Cartan theorem
without requiring T itself to be basic or local. It agrees with,
but does not replace, the actual full-column argument in the
companion parity note.

For families omitting the regular coefficient, (1)--(3) remain an
exact invariant of the specified construction. No coefficient
selection, numerical search, or finite-global-dimension conclusion
for such families is made here.

## Canonical implications

This result changes the balanced-construction boundary only at the stated
scope. The complete source maps, conditional splitting hypotheses, and
ordinary finite-resolution example are distinct pieces of evidence; none
provides a CDC counterexample. The constructing-agent arguments remain
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `7f84250f218b9b2737bdae74133d17d9d4edeb20ecb80a4a968ad7063fdc2653` before date, link, and
record normalization.
