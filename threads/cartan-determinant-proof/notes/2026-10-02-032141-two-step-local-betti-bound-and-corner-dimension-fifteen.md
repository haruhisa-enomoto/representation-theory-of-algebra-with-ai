# A two-step local Betti bound and corner dimension fifteen

Date: 2026-10-02T03:21:41+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statements

Let R be a finite-dimensional split local algebra over any field. Put
Delta=dim R and g=dim J_R/J_R^2. For a finite right R-module M, write
beta_n(M)=dim Tor_n^R(M,k). Then

    beta_(n+1)(M) <= ((g-1)Delta+1) beta_(n-1)(M),
                                                   n>=1.           (1)

Consequently, for nonsemisimple R, the exponential Betti growth satisfies

    gamma(R)^2 <= (g-1)Delta+1.                                    (2)

The bound is uniform in M and is not a monomial or graded assertion.

Apply this to either primitive corner R of a hypothetical split-basic
two-simple algebra A with global dimension four and determinant -1.
Write H=dim HH_0(R) and kappa=H-1. In addition to the exact quadratic
growth law of Claim 68, one obtains

    g>=3,
    (g-2)^2 Delta >= (g-1)kappa^2+2(g-2)kappa,                     (3)
    Delta>=15.                                                    (4)

For g=3, the stronger explicit conclusion is

    Delta>=2H(H-1).                                               (5)

Thus any split-basic two-simple algebra of global dimension at most
four has determinant one if either primitive corner has dimension at
most fourteen. As a finite-dimensional consequence, all such algebras
of total dimension at most sixty-three have determinant one. This
is a supporting bound; neither unrestricted target cell is resolved.

The same bound also forces at least three radical generators in the
deleted corner throughout Claim 66's one-arrow rank-three family,
in both orientations. The exact inequality for one orientation is
given in Section 5.

## 1. First syzygies of arbitrary local modules

For any finite right R-module M, let t=dim(M/MJ_R), s=dim MJ_R,
and let v=dim(MJ_R/MJ_R^2). Tensor the sequence

    0 -> MJ_R -> M -> k^t -> 0

with the simple left module k. The map from M tensor_R k to k^t is
an isomorphism, so the connecting map

    Tor_1^R(k^t,k) -> MJ_R tensor_R k

is onto. Its source has dimension gt and its target has dimension v.
The same long exact sequence therefore gives

    beta_1(M)<=beta_1(MJ_R)+gt-v.                                  (6)

Induct on the Loewy length. The assertion for a semisimple module is
beta_1(k^t)=gt. Applying the inductive assertion to MJ_R gives

    beta_1(MJ_R)<=g s-dim MJ_R^2.

Since s=v+dim MJ_R^2, substitution in (6) yields

    beta_1(M)<=g dim M-dim MJ_R
             =(g-1)dim M+t.                                      (7)

This is a bound for every finite module. The argument uses only the
Tor long exact sequence and the nilpotence of the radical.

## 2. Iterate through a minimal resolution

Let M_n=Omega^n(M), delta_n=dim M_n, and beta_n=dim top M_n.
The minimal projective cover sequence gives

    delta_n+delta_(n-1)=Delta beta_(n-1),       n>=1.                (8)

Apply (7) to M_n and M_(n-1):

    beta_(n+1)-beta_n <= (g-1)delta_n,
    beta_n-beta_(n-1) <= (g-1)delta_(n-1).

Adding and using (8) proves (1). Thus

    beta_(2r)(M)<=beta_0(M)((g-1)Delta+1)^r,
    beta_(2r+1)(M)<=beta_1(M)((g-1)Delta+1)^r.

Taking n-th roots for M=k proves (2). The same argument applies on
the opposite side. If R=k, all positive Betti numbers vanish and
the asserted recurrence remains valid.

## 3. Combine with the rank-two quadratic growth law

Claim 68 gives, at either corner,

    lambda=gamma(R)>kappa,
    lambda^2=kappa lambda+Delta+kappa+1,
    H=kappa+1,       g<=kappa.                                    (9)

Since the right side of the middle identity exceeds Delta+1,
equation (2) immediately excludes g<=2. For g>=3, (2) and (9) give

    kappa(lambda+1)<=(g-2)Delta.                                 (10)

In particular lambda is at most

    T=(g-2)Delta/kappa-1.

The polynomial f(X)=X^2-kappa X-(Delta+kappa+1) has only one positive
root, namely lambda. Since T>=lambda, f(T)>=0. Direct simplification
gives

    f(T)=Delta/kappa^2 *
           ((g-2)^2 Delta-(g-1)kappa^2-2(g-2)kappa).

This proves (3). When g=3 it is exactly (5).

There is also a shorter proof of H>=5 than the earlier computational
small-trace argument in the rank-two note. If H<=3, then g<=H-1<=2,
already excluded. If H=4, then g=3 and kappa=3, so (3) gives
Delta>=24. Chlebowitz's theorem gives Delta<=10, a contradiction.
The source-checked statement is in Koshitani--Sakurai,
[arXiv:1803.00025v2](https://arxiv.org/abs/1803.00025v2), Appendix,
local source `references/items/arxiv/1803.00025v2/source/manuscript.tex`,
lines 693--709. It is stated over an algebraically closed field;
scalar extension preserves Delta, H, and the radical-generator count
for a split local algebra. This proof of the rank-two H>=5 assertion
does not use the 71 monomial growth certificates needed elsewhere in
the rank-three argument.

For fixed positive kappa, the function

    (g-1)kappa^2/(g-2)^2+2kappa/(g-2)

decreases for real g>2: with x=g-2 it is
(kappa^2+2kappa)/x+kappa^2/x^2. Since 3<=g<=kappa and kappa>=4,
equation (3) implies

    Delta >= (kappa^3+kappa^2-4kappa)/(kappa-2)^2.                 (11)

The right side is strictly greater than fourteen. After subtracting
fourteen, its numerator is

    kappa^3-13kappa^2+52kappa-56
      =(kappa-6)^2(kappa-1)+4(kappa-5).

This is positive for every integer kappa>=5; at kappa=4 it is eight.
The integrality of Delta proves (4). At H=5, formula (11) in fact
gives Delta>=16.

## 4. Two consequences requiring no new algebra computation

First consider the old formal profile of Claim 48,

    C=[[15,14],[14,13]],
    B_1=[[0,3],[3,0]],       B_2=[[4,3],[17,5]].

Its corner of dimension thirteen already contradicts (4). One can
see the failure before using the universal dimension floor: quadratic
relation capacity and trace transversality force its two generator
counts to be five and four. The dimension-thirteen corner has g=4,
kappa=4, so (2) gives gamma^2<=40. Its forced quadratic is
X^2-4X-18, whose value at sqrt(40) is 22-8sqrt(10)<0. Its positive
root is therefore larger than sqrt(40), a contradiction.

Claim 48 remains a valid countermodel to the specific earlier scalar
and potential-matching tests listed there. It is not a surviving
ordinary-algebra candidate after the corner constraint. Claim 51 had
already excluded it from a top-exact cut; the present exclusion does
not require existence of such a cut. Present-facing descriptions must
not say that it passes every current scalar or Betti constraint.

Second, write the diagonal Cartan entries as a,d and the off-diagonal
entries as b,c. A negative example has a,d>=15 and bc=ad+1.
If a+d>=33, then ad>=15(a+d-15)>=270, whence b+c>=33 and
dim A>=66. For a+d<=32, the possibilities for (a,d), up to exchange,
are (15,15), (15,16), (15,17), and (16,16).

- For (15,15), bc=226=2*113, so b+c>=115.
- For (15,16), bc=241 is prime, so b+c>=242.
- For (15,17), bc=256 gives b+c>=32 and dim A>=64.
- For (16,16), bc=257 gives b+c>32 and dim A>64.

Thus a negative example has dim A>=64. This is only a necessary
bound. No algebra of dimension sixty-four or any higher dimension
is being constructed or searched for here.

## 5. Application to the one-arrow rank-three quotient

Use the notation of Claim 66: R=e_sAe_s, Delta=dim R,
g=dim J_R/J_R^2, b=(m-1)(n-1), H=dim HH_0(R).

When a=1, the exact cubic growth result gives

    gamma(R)^2>d(a_0+b)=Delta+b+1+bd,
    a_0=m+n-2,       a_0 d=Delta+b+1.

Combining with (2) gives

    (g-2)Delta>b(d+1)>0.                                         (12)

Thus g>=3. Equivalently,

    (a_0(g-2)-b)Delta>b(b+1+a_0).

This retains a useful quantitative restriction beyond the generator
count, without changing the exact cubic or the exact trace H=b+1.

When h=1, put eta=(H-1)/min(m,n)>0. The earlier lower bound says

    gamma(R)^2>=eta gamma(R)+Delta+1+eta>Delta+1.

Again (2) excludes g<=2. Thus g>=3 throughout both orientations
of the one-arrow family. The h=1, H=4, min(m,n)=3 radical-square-zero
corner remains compatible with this bound; this note does not close it.

## Canonical implications

- Record the general local-module Betti recurrence as an independently
  reusable claim; it has no finite-global-dimension ambient hypothesis.
- Strengthen Claim 68 by (3), the dimension-fifteen corner floor, and
  the corresponding positive subclass. Its H>=5 conclusion now has
  a proof using Chlebowitz's theorem without the finite monomial census.
- Strengthen Claim 66 from two to three required corner generators.
- Correct the present-facing interpretation of Claim 48's profile.
- Update the supporting finite boundary for the (2,4) target to total
  algebra dimension sixty-three. Keep the unrestricted target open.

No new QPA computation or data file is needed. The displayed identities
give the algebraic checks; the finite integer factorizations in Section 4
are part of the proof, not a census of algebras.
