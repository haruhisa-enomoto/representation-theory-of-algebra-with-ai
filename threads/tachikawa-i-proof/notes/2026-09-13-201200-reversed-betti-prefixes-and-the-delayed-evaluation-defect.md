# Reversed Betti prefixes and the delayed evaluation defect

Date: 2026-09-13T20:12:00+09:00
Agent: /root
Status: proved/agent; no universal Tachikawa I proof or novelty claim

Let A be finite-dimensional over any field k, J=rad A, W=DA, and
assume Ext_A^{>0}(W,A)=0. Modules without a side displayed are finite
left modules. Put L_i=Omega_A^i W and K=ker(W->W**), where * denotes
regular duality. The inherited trace formula is K=D(A/tau_R), so K
is nonzero exactly when A is not self-injective.

This attack transfers a reverse-resolution mechanism from
Cuong--Kobayashi, with a direct noncommutative proof. Its objects are
the finite right modules X_m=(L_(m+1))* for m>=1.

## 1. Actual reversed projective prefixes

Let ...->P_1->P_0->W->0 be the minimal projective resolution. The
full hypothesis makes its regular dual exact:

    0 -> W* -> P_0* -> P_1* -> P_2* -> ... .          (1)

Dualizing 0->L_(i+1)->P_i->L_i->0 gives

    0 -> L_i* -> P_i* -> L_(i+1)* -> 0.              (2)

A projective resolution of X_m therefore starts with

    ... -> P_0* -> P_1* -> ... -> P_m* -> X_m -> 0,  (3)

with a projective resolution of W* spliced at the left. Regular
duality between finite projectives preserves radical maps. Hence
the first m projective terms P_m*,...,P_1* are minimal. P_0* need
not be a projective cover of its image; the statement stops before
that possible cancellation.

For a left U and a right V, set

    beta_i^L(U)=dim_k Tor_i^A(A/J,U),
    beta_i^R(V)=dim_k Tor_i^A(V,A/J).

These are the k-dimensions of the tops of the corresponding minimal
projective terms. A projective P and P* have tops of equal dimension:
in a simple block M_n(Delta) of A/J, the corresponding left and right
simple tops both have dimension n dim_k Delta. No splitness is needed.
Thus

    beta_j^R(X_m)=beta_(m-j)^L(W),  0<=j<m.          (4)

## 2. The first regular Ext and initial self-orthogonality

The minimal presentation of L_(m-1) and (1) identify X_m=Tr L_(m-1).
For any finite U the transpose evaluation sequence begins

    0 -> Ext_(Aop)^1(Tr U,A) -> U -> U**.

It follows by dualizing a projective presentation twice; see the
explicit derivation in homological-implications:96, section 1.
For m=1 it gives Ext_(Aop)^1(X_1,A)=K. For m>=2, L_(m-1) embeds
in a projective, so its evaluation map is monic and the first Ext
is zero. Applying dimension shifting to
0->X_(m-1)->P_m*->X_m->0 now gives, as left A-modules,

    Ext_(Aop)^i(X_m,A)=0,       1<=i<m,
    Ext_(Aop)^m(X_m,A)=K.                            (5)

Also

    Ext_(Aop)^i(X_m,X_m)=0,     1<=i<m.              (6)

To verify this without assuming regular Ext vanishing in higher
degrees for X_m, set Z=L_(m+1). Source and target dimension shifting
give

    Ext_A^t(Z,L_r)=Ext_A^(t+m+1-r)(W,W)=0
          for t>0 and 0<=r<=m+1.                   (7)

The shifts use Ext_A^{>0}(W,A)=0; the final group vanishes since W
is injective. Apply Hom_(Aop)(-,Z*) to (3). At the displayed terms,
Hom_(Aop)(P_s*,Z*) identifies with Hom_A(Z,P_s), compatibly with
the differentials. For 1<=i<m the cohomology is at P_(m-i).
Its exactness follows from Ext_A^1(Z,L_(m-i+2))=0 in (7).
The boundary i=m-1 uses P_0*, which remains a valid projective term
even if not minimal. This proves (6).

Consequently X_m is rigid for m>=2 and satisfies both initial ARC
vanishings through degree m-1. If A is not self-injective, its first
nonzero regular Ext occurs in exactly degree m. It is not a full
ARC module.

## 3. A sufficient uniform growth estimate

Suppose some integers a>=0,p>0 satisfy

    beta_(j+p)^R(Y)>=beta_j^R(Y) for all j>=a        (8)

for every finite rigid right A-module Y. Then A satisfies Tachikawa
I. Indeed, fix r>p, choose m>=max(2,r+a), and apply (8) to X_m at
j=m-r. Both indices are in (4), giving

    beta_r^L(W)<=beta_(r-p)^L(W) for every r>p.      (9)

Thus all positive Betti numbers of W are bounded by its first p
positive terms. There is c_A with dim_k P<=c_A dim_k(P/JP) for
every finite projective P, since there are finitely many projective
types. Hence all L_i have bounded dimension. This contradicts
Claim 2 in a hypothetical non-self-injective algebra satisfying the
full hypothesis.

Only a common a,p for the canonical family X_m, for all sufficiently
large m, would be needed. None has been proved. In a hypothetical
counterexample, for every p>0 some r>p satisfies
beta_r^L(W)>beta_(r-p)^L(W), since otherwise (9) bounds the sequence.
For every m>=r, (4) then gives

    beta_(m-r)^R(X_m)>beta_(m-r+p)^R(X_m).           (10)

These decreases occur arbitrarily late, while the vanishing ranges
(5)--(6) grow. Separate module-dependent eventual growth thresholds
do not exclude them.

One sufficient structural hypothesis for (8) is, as left modules,

    Omega_A^a(A/J) is a direct summand of
    Omega_A^(a+p)(A/J), for some a>=0,p>0.           (11)

Apply Tor(Y,-) to the decomposition and shift by j-a>0: it gives
beta_(j+p)^R(Y)>=beta_j^R(Y) for every right Y and j>a. Therefore
(11) implies Tachikawa I over any field. This is a restricted
criterion, not a property established for arbitrary A; no novelty
certification is made.

## 4. Rigidity does not supply a uniform threshold

The following all-degree symbolic countertest refutes an
unconditional use of (8), even with full regular Ext vanishing for
each test module. It is not a counterexample to Tachikawa I.

Let char k!=2, R=k[x,y]/(x^2,y^2), and let C_2 act by x->-x,
y->-y. Put B=R crossed_product kC_2. This eight-dimensional algebra
is symmetric: the functional extracting the coefficient of xy in
the identity-group component is a nondegenerate associative
symmetric form. The corresponding form on R is invariant under
the action. Let S be the simple with x,y acting as zero and the
group generator as +1.

Tensor over k the two resolutions of k over k[x]/(x^2) and
k[y]/(y^2), using the usual total-complex signs. The result is an
exact minimal R-resolution with n+1 free generators in degree n.
Give these generators group character (-1)^n. The differential is
B-linear, and each term is n+1 copies of the B-projective with
that top character (the two character idempotents exist). Thus

    beta_n^L(S)=n+1,
    Ext_B^1(S,S)=0,
    dim_k Ext_B^2(S,S)=3.                           (12)

Both indecomposable projectives have dimension four and simple
socle of the same character as their top. For m>=1,
soc(Omega_B^m S)=soc(P_(m-1)) has dimension m: the minimal
differential kills that entire socle, and the syzygy is a submodule
of P_(m-1). Put Y_m=D Omega_B^m S, a right B-module. Dualizing
these resolution segments gives projective covers, since the
inclusions before dualizing contain the entire projective socle
and are essential. Continuing to Y_0=DS gives

    beta_j^R(Y_m)=m-j       for 0<=j<m,
    beta_j^R(Y_m)=j-m+1     for j>=m.                (13)

For the second formula, the resolution of DS over B^op has the
same ranks: B admits an anti-involution fixing x,y and the group
generator, and it fixes S under the resulting identification.

Self-injectivity makes syzygy a stable equivalence preserving
positive self-Ext. By finite duality and (12), every Y_m is rigid
and has self-Ext of dimension three in degree two. All its positive
regular Ext groups vanish. Given any a,p in (8), take m>a+p and
j=a in (13). The desired inequality is reversed. Nevertheless,
each individual Betti sequence eventually increases.

Thus neither rigidity nor regular Ext vanishing supplies the
uniformity required in section 3. The extra growing
self-orthogonality range of X_m is absent from this test and remains
available to a further attack. This verification is symbolic; no
algebra engine was run and no data files were produced.

## 5. Source scope and the remaining proof problem

After checking the local catalog, the versioned TeX was fetched for
Doan Trung Cuong and Toshinori Kobayashi, *On direct summands of
syzygies of the residue field of a local ring*, arXiv:2510.24220v1.
The official arXiv record checked on 2026-09-13 lists only v1,
submitted 2025-10-28. Local source:

    references/items/arxiv/2510.24220v1/source/
    Betti_number_Syzygy_direct_summand_I_251028.tex

Inspected passages: lines 297--379 for dual resolutions, reversed
Betti prefixes and uniform periodic monotonicity; lines 394--432
for the commutative Cohen--Macaulay Tachikawa application. The
source's syzygy-summand assumption supplies a threshold uniform
over modules. Its additional commutative extremality and canonical
module arguments are not used or transferred here. Section 3
instead uses the finite-dimensional rigid-orbit growth of Claim 2.
This is a method transfer with a direct proof and a conditional
criterion, not a literature resolution of the campaign target.

The remaining problem is to exclude the canonical combination of
(5), (6) and the late decreases (10), or obtain another projectivity
argument. Uniform monotonicity for all rigid modules is false by
section 4. No bound for the canonical family has been proved.
Universal Tachikawa I remains open; the proof goal remains active.

## Canonical implications

Dual syzygies retain the evaluation kernel as their exact first
regular Ext, with growing initial self-orthogonality and reversed
minimal Betti prefixes. The growth method gives the restricted
criterion (11). Its universal use requires new information about
the canonical family, not ordinary rigidity or module-dependent
eventual growth estimates.
