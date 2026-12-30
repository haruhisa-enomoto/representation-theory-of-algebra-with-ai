# Proper relative resolutions over short-local one-point extensions

Date: 2026-09-11T00:57:03+09:00
Agent: /root, /root/dell_generator_cogenerator, /root/fresh_pool_selection, /root/last_layer_audit
Status: proved/agent, with exact Ringel--Zhang literature inputs.
Scope: every field k; finite-dimensional split local k-algebras S with J_S^3=0; arbitrary finite left S-modules C.

## 1. The theorem and conventions

Let S and C be as in the scope, and form

    B=[S C;0 k].

Then SGIRes_R(B) holds: every finite RIGHT B-module N satisfying

    Ext_B^i(DB,N)=0 for all i>0

and having finite PROPER add(B direct_sum DB)-resolution dimension is injective. Here D=Hom_k(-,k), and the proper resolution is exactly the one defined by successive right add(B direct_sum DB)-approximations in Marczinzik's source.

We prove its dual statement for finite LEFT modules: a semi-Gorenstein-projective L, meaning Ext_B^{>0}(L,B)=0, with finite proper add(B direct_sum DB)-coresolution dimension is projective. No opposite-algebra identification is made.

When S is selfinjective, if C has a nonprojective summand and e=dim J_S/J_S^2 is different from two, then every left semi-Gorenstein-projective B-module is already projective. If e=2, the proof genuinely uses the proper relative finiteness hypothesis. The general ordinary-resolution strengthening is false, including for a seven-dimensional member of this class.

## Nonselfinjective bases and a general sufficient condition

For this case ordinary exact relative coresolutions already suffice.
More generally, suppose S is any finite-dimensional algebra for which
nonprojective semi-Gorenstein-projective modules have nonzero self-Ext
in arbitrarily large degrees. Then the ordinary version of SGIRes_R
holds for B=[[S,C],[0,k]], for every finite left S-module C.

To prove this, let L=(X,V,f) be a left semi-Gorenstein-projective
B-module with an ordinary add(B direct_sum DB)-coresolution of length r.
The kernel of a projective cover of L has the form iZ=(Z,0), and
restriction to the old vertex gives an exact sequence

    0 -> Z -> P direct_sum C^(dim V) -> X -> 0,
    P in add S.

Old-corner induction is exact and sends S-projectives to B-projectives.
Since the first B-syzygy iZ is semi-Gorenstein-projective, it follows that

    Ext_S^{>0}(Z,S direct_sum C)=0.

Restricting the given ordinary coresolution to the old vertex supplies
an exact coresolution of X with terms in add(S direct_sum C direct_sum DS).
All these terms are right Ext-orthogonal to Z; the DS summands are
injective. Dimension shifting consequently gives

    Ext_S^j(Z,X)=0 for j>r.

The displayed cover sequence in turn gives, for j>=1,

    Ext_S^(j+1)(Z,Z) = Ext_S^j(Z,X).

Thus Z has eventually vanishing positive self-Ext and is
semi-Gorenstein-projective over S. The hypothesis forces Z projective.
Therefore pd_B L<=1, and semi-Gorenstein-projectivity makes L projective.
Duality proves the ordinary right-module assertion.

For a nonselfinjective split short local S, the hypothesis is exactly
Ringel--Zhang's Theorem 1.5, arXiv:1912.02081v6, local
`source/arxiv-source.tex` lines 340--346; its all-degree proof is at
2602--2635. This proves the theorem for every nonselfinjective base.
Sections 2--8 treat the remaining selfinjective bases.

## 2. Basic reductions and the projective connecting case

Assume from now through Section 8 that S is selfinjective. A left B-module is (X,V,f:C tensor_k V→X), and iX=(X,0). The projectives and injectives are

    P_0=(S,0),           P_*=(C,k,id),
    I_0=(DS,DC,evaluation),    I_*=(0,k),

where evaluation sends c tensor ψ to the functional [s↦ψ(sc)]. Put G=P_0 direct_sum P_* direct_sum I_0 direct_sum I_*=B direct_sum DB and E=End_B(G), with ordinary composition.

If C is S-projective, both left B-injectives have projective dimension at most one. Indeed DS is S-projective because S is selfinjective. In a projective cover of either injective, the new-vertex map is an isomorphism. The old component of the source is projective over S, as is the old component of the target, so the old kernel is S-projective; the entire kernel is therefore i of a projective S-module. Thus pd_left-B DB<=1. In any finite ordinary G-coresolution of L all terms have finite projective dimension. Taking kernels backwards gives finite projective dimension of L. If L is semi-Gorenstein-projective it is projective. This proves even the ordinary statement when C is projective, including C=0 and S=k.

For the rest of the proof assume C has a nonprojective summand. In particular C≠0, so the four displayed summands of G are pairwise nonisomorphic indecomposables. Their endomorphism residue fields are k.

A finite proper G-coresolution of L gives finite projective dimension of H_L=Hom_B(L,G) as a LEFT E-module, by postcomposition. We will use this finiteness only when e=2. If L is semi-Gorenstein-projective, applying Hom_B(-,G) to its projective-cover sequence gives

    0 → H_L → Hom_B(P,G) → Hom_B(Ω_B L,G) → 0,         (1)

because Ext_B^1(L,B)=0 and DB is injective in the second variable. Consequently finite projective dimension of H_L passes to Hom_B(Ω_B L,G), and to its direct summands. Semi-Gorenstein-projectivity also passes to syzygies and summands.

Every first B-syzygy is iZ: a projective cover uses P_*^dim V at the new vertex, with an isomorphism there, and copies of P_0 covering coker(f). Its kernel has new component zero. Subsequent B-syzygies are iΩ_S^j Z. Old-corner induction gives

    Ext_B^i(iZ,P_0)=Ext_S^i(Z,S),
    Ext_B^i(iZ,P_*)=Ext_S^i(Z,C).                      (2)

Thus any old-corner syzygy under consideration satisfies Ext_S^{>0}(Z,C)=0. If Z is S-projective, then L has projective dimension at most one and is projective by semi-Gorenstein-projectivity. It remains to exclude nonprojective indecomposable summands of Z, retaining the finiteness in (1) when e=2.

## 3. Embedding dimension one

If S is split local selfinjective with J_S^3=0 and e=1, then S is k[x]/(x^ell), with ell=2 or 3. Its nonprojective indecomposable modules have lengths r with 1<=r<ell. For two such modules U_r and U_s,

    dim stableHom_S(U_r,U_s)
      =min(r,s)-max(0,r+s-ell)>0.                     (3)

The formula follows by writing maps between the cyclic modules and subtracting the maps factoring through S. Every syzygy of U_r has length r or ell-r, so is again nonprojective. Selfinjectivity and (3) imply Ext_S^i(U_r,U_s)≠0 for every i>0. Since C has a nonprojective summand, (2) excludes every nonprojective summand of Z. This proves the assertion for e=1. The case e=0 was included in the projective connecting case.

## 4. Removing projective and simple summands of C

Suppose e>=2. Selfinjectivity and split locality imply soc(S)=J_S^2=kz and

    H_S(u)=1+e u+u^2.                                 (4)

Choose a complement of J_S^2 in J_S as degree one and kz as degree two; this gives an actual grading of S. The coefficient-of-z pairing is a homogeneous Frobenius form of degree two, so DS is S shifted by minus two as a graded LEFT module.

Every nonprojective indecomposable S-module is killed by z. Indeed if zm≠0, the map S→M, 1↦m, has zero kernel: a nonzero kernel would meet the simple socle kz. The resulting injection splits since S is injective, giving a projective summand. We can therefore write

    C=S^p direct_sum C_0,

where J_S^2 C_0=0 and C_0≠0 has no projective summands. If C_0 has a simple summand k, (2) excludes every nonprojective Z: its minimal projective resolution has nonzero terms in every degree, and applying Hom_S(-,k) gives zero differentials and nonzero positive cohomology.

Thus we may assume C_0 has no simple summands. A module of Loewy length at most two is the direct sum of a semisimple module and a bipartite module (socle equals radical), so C_0 is bipartite. Let

    a=dim top C_0>0,   b=dim J_SC_0>0.

Give C_0 its top in degree zero and radical in degree one. Give S^p its standard grading, thereby grading C and B. Since the projective summands of C are injective,

    Ext_S^{>0}(Z,C_0)=0.                              (5)

## 5. Eventual linearity and the rational-growth obstruction

The exact literature input is Ringel--Zhang, *Gorenstein-projective modules over short local algebras*, arXiv:1912.02081v6, local

    references/items/arxiv/1912.02081v6/source/arxiv-source.tex.

Proposition A.23 at lines 4675–4689 gives an eventual Koszul syzygy over every selfinjective short local algebra with e>=2. Lines 4660–4662 say that a module of Loewy length at most two is Koszul precisely when all its syzygies are aligned. The aligned definition and consequence at lines 1469–1474 give, for Hilbert type (e,1),

    dimvector Ω(U)=(e top(U)-rad(U), top(U)).           (6)

Replace a nonprojective indecomposable summand Z by a sufficiently high syzygy, using (1) and (2), so that it is Koszul and has Loewy length at most two. It remains nonprojective. Give Z its top in degree zero and its radical in degree one.

Alignment makes the minimal graded projective resolution genuinely linear. In the graded cover S^d→U, the degree-two kernel is J_S^2 S^d, of dimension d. Formula (6) says dim J_SΩ(U)=d, so this whole degree-two part is generated by the degree-one part. Iterating gives projectives generated in degrees j, with positive ranks β_j satisfying

    β_(j+1)=eβ_j-β_(j-1) for j>=1.                   (7)

In internal degree -j, the Hom complex into C_0 consists of just the map

    k^(aβ_j) → k^(bβ_(j+1))                          (8)

from cohomological degree j to degree j+1. Vanishing (5) makes this map bijective for every j>=1, and surjective for j=0. Thus

    β_(j+1)/β_j=a/b for every j>=1.                   (9)

Combining (7) and (9), the positive rational number rho=a/b satisfies

    rho^2-e rho+1=0.                                  (10)

For e>=3 this is impossible: the rational-root theorem forces a rational root of this monic integer polynomial with constant term one to be 1 or -1, and neither is a positive root for e>=3. Hence there is no nonprojective Z in this case, without any relative-finiteness hypothesis. This proves the stronger semi-Gorenstein-projective freeness assertion when e>=3.

For e=2, (10) forces rho=1. Recurrence (7) then gives β_0=β_1 as well. If m=β_0, we obtain

    a=b=n,   dimvector Z=(m,m),   β_j=m for all j.     (11)

The map (8) for j=0 is now bijective. Therefore Hom_S(Z,C_0) has no degree-zero maps and consists entirely of its arbitrary degree-one top-to-socle maps:

    H_Hom(Z,C_0)(u)=mn u.                             (12)

The remaining work is exclusively the case e=2 and finite pd_E Hom_B(iZ,G).

## 6. The trace alternatives when e=2

Write s(u)=(1+u)^2. The trace of C_0 in S is the sum of the images of all maps C_0→S. It contains kz and lies in J_S: an image containing an element outside J_S would surject onto S and split a projective summand of C_0. The trace cannot be only kz, since the injective-cogenerator embedding C_0→S^r would then make C_0 semisimple. Thus its dimension is two or three.

If the trace is three-dimensional it is J_S. If it is two-dimensional write it as L=kell direct_sum kz, with ell in degree one. It is a left ideal, and is also invariant under all right multiplications. The module C_0 embeds in L^r by using finitely many maps into S. The action of S on the two-dimensional module L has image isomorphic to the dual numbers: its radical action is one-dimensional and nonzero, since the Frobenius form is nondegenerate. As a module for this image algebra, any submodule of L^r is a sum of copies of L and the simple module. The balanced dimension vector (n,n), or equivalently absence of a simple summand, therefore gives

    C_0≅L^n.                                         (13)

Write ell^2=mu z. The action of L on L is zero if mu=0; if mu≠0, its kernel is the socle. These are exactly the two trace-L cases used below. No Jordan or Kronecker classification is required.

If p>0 in C=S^p direct_sum C_0, the trace of the entire C is instead all of S.

## 7. The complete graded determinant calculation

Give projectives their induced grading and injectives their actual dual grading. The Hom matrix has rows the source and columns the target in the order (P_0,P_*,I_0,I_*). Its first two rows are evaluation at vertices; its last two columns are dual evaluation. The last row is (0,0,0,1).

First take p=0, so C=C_0 has Hilbert series n(1+u). The first three rows and columns are

    [ s(u)   n(1+u)   u^(-2)s(u) ]
    [   0       1     n(1+u^(-1))]
    [ A(u)    B(u)       s(u)     ].                  (14)

The remaining entries in the last column are 0,1,n(1+u),1. The entries A and B are as follows:

    trace L, mu≠0: A=u^3(1+u),  B=n u^3;
    trace L, mu=0: A=u^3(1+u),  B=n u^2(1+u);
    trace J_S:     A=u^4,       B=n u^3.              (15)

Indeed Hom(I_0,P_0) consists of right multiplications killing the trace, shifted in degree by two because DS=S shifted by minus two. Annihilating L gives a one-dimensional degree-one space plus kz, whereas annihilating J_S gives kz alone. This proves the A entries.

A map I_0→P_* is a pair v:S→C and w:DC→k satisfying v f_ψ=w(ψ) id_C for all maps f_ψ:C→S. A nonzero scalar identity factoring through S would make C projective, so w=0. Thus v kills the trace. When that trace acts nontrivially on C=L^n, or is J_S, its kernel in C is soc(C); when the trace L acts trivially, v is arbitrary. The source grading shift by two gives the B entries in (15).

Expanding (14) gives respectively the following full graded Cartan determinants:

    (1+u)^3,
    (1+u)^3(1-n^2 u),
    (1+u)^2(1+2u-n^2 u^2).                            (16)

These are nonzero polynomials with integer coefficients for every positive integer n. In particular they are nonzero in Q(u), regardless of the characteristic of k: they encode integer vector-space dimensions, and are not reduced modulo char(k).

If p>0, C has a nonprojective summand but trace(C)=S. The same identity-factorization argument forces Hom(I_0,P_*)=0, and Hom(I_0,P_0)=0 as well. The graded Cartan matrix is upper triangular with diagonal s(u),1,s(u),1. Its determinant is

    s(u)^2=(1+u)^4.                                  (17)

Thus the graded Cartan matrix C_E(u) is invertible over Q(u) in every case remaining after Section 5.

## 8. The pole contradicts finite proper relative dimension

The row of the E-projective Hom_B(P_0,G) is

    p(u)=(s(u), H_C(u), u^(-2)s(u),0),
    H_C(u)=p s(u)+n(1+u).

The degree-two Frobenius duality and (11) give Hom_S(Z,S) Hilbert series m u(1+u). Combining this with (12) and the projective summands of C yields

    h(u)=dimvector_graded Hom_B(iZ,G)
        =(m u(1+u),pm u(1+u)+mn u,m(1+u^(-1)),0)
        =[m u/(1+u)] p(u).                            (18)

Since C_E(u) is invertible, the only possible coefficient vector expressing h(u) by its projective rows is

    (m u/(1+u),0,0,0).

Its first entry has a pole at u=-1, so it is not a Laurent polynomial.

This excludes finite UNGRADED projective dimension as well. A finite-dimensional graded module with finite ungraded projective dimension has finite graded projective dimension: take a graded free resolution to that degree, and split a graded free cover of the last syzygy by taking the degree-zero component of an ungraded splitting.

This argument and the projective multiplicity calculation work over every field. The four G_i are pairwise nonisomorphic indecomposables. The radical of E consists of all off-diagonal Hom blocks and the radicals of the four diagonal endomorphism rings. Those diagonal rings are S or S^op and two copies of k, with their displayed graded radicals. Thus rad E is homogeneous directly, without any torus or infinite-field assumption, and E/rad E=k^4 is in degree zero. Graded projective covers show that every finite graded projective is a sum of shifts of the four Hom_B(G_i,G).

A finite graded projective resolution would express (18) using projective rows with integer Laurent-polynomial coefficients, contrary to the pole. Therefore Hom_B(iZ,G) has infinite projective dimension, contradicting the finiteness preserved by (1).

We have excluded every nonprojective summand of the first old-corner syzygy in all embedding dimensions. Hence L has finite projective dimension and is projective. Dualizing proves the theorem.

## 9. Sources, audits and canonical implications

Marczinzik, [arXiv:1608.04212v2](https://arxiv.org/abs/1608.04212v2), local `references/items/arxiv/1608.04212v2/source/arxiv-source.tex`, lines 217–224 defines proper relative resolutions by successive minimal right approximations; lines 624–648 state the conjecture labelled SGIRes in repository claim HI51. Their duals are exactly the proper coresolutions used here.

Ringel--Zhang's standing hypotheses at [arXiv:1912.02081v6](https://arxiv.org/abs/1912.02081v6), source lines 110–126, are finite LEFT modules over arbitrary fields and split local algebras. The needed eventual-Koszul, alignment, and short-local hypotheses were matched explicitly in Section 5. No algebraically closed field, characteristic restriction, quantum parameter, or classification theorem is used in the final theorem.

/root supplied the general sufficient condition for nonselfinjective
bases, the syzygy reduction, the use of linear resolutions, the extension
to arbitrary connecting modules and embedding dimensions, and the
three graded determinant formulas. /root/dell_generator_cogenerator
independently checked and assembled the selfinjective-base proof,
including the trace classification, embedding-dimension-one case and
all-field grading argument. /root/fresh_pool_selection independently
audited the complete selfinjective-base proof and the nonselfinjective
complement and returned PASS. /root/last_layer_audit independently
checked the source-to-graded-linearity passage. /root checked the
assembled proofs and source passages. These are agent proofs, without
owner-check or publication-novelty certification.

The [seven-dimensional ordinary-resolution example](2026-09-11-005703-ordinary-relative-resolutions-do-not-suffice.md)
shows that properness cannot be omitted from the full theorem. The
[short-local and weak-Gorenstein criterion](2026-09-11-003109-short-local-and-weak-gorenstein-relative-resolutions.md)
retains its stronger ordinary-resolution scope in those classes.
Claim 145 records the one-point-extension theorem and its sharpness.
The unrestricted SGIRes conjecture and the campaign goal remain open.
No computation or data/ output was used.
