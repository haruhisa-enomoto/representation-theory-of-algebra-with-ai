# Ordinary relative resolutions and a four-projective obstruction to properness

Date: 2026-09-11T00:57:03+09:00
Agent: /root, /root/dell_generator_cogenerator, /root/fresh_pool_selection
Status: proved/agent; a counterexample to the ORDINARY strengthening, and an all-depth exclusion of the candidate for the source's PROPER conjecture.
Scope: finite LEFT modules as displayed; duality gives the right-module SGIRes conventions. Take k=C, q=2, t=1 if a single explicit field and algebra are desired. More generally q in k* has infinite multiplicative order and t≠0.

## 1. Quantum exterior bands and all-degree self-Ext

Let

    S=k<x,y>/(x^2,y^2,xy+qyx),   z=yx.

Its basis is 1,x,y,z; xy=-qz, and zJ=Jz=0. The linear functional taking the coefficient of z gives a nondegenerate associative bilinear form: 1 pairs with z, and x pairs with y, with nonzero coefficients. Hence S is Frobenius, in particular selfinjective.

Let C(t) have basis e,f with

    xe=t f,   ye=f,   xf=yf=0.

The projective cover S→C(t), 1↦e, has kernel spanned by x-t y and z. The x,y actions on this basis are qt and 1, respectively, so

    Ω_S C(t)=C(qt),   Ω_S^n C(t)=C(q^n t).             (1)

For clarity all stable Hom calculations are included. A map C(u)→C(v) has

    e↦a e+b f,   f↦a f,   a(v-u)=0.

There is an injection j_u:C(u)→S with

    j_u(e)=x-q^(-1)u y,   j_u(f)=z.

Every map from C(u) through a projective factors through j_u: S is injective, so any map C(u)→S^m extends across j_u. A map S→C(v), 1↦a e+b f, has restriction along j_u equal to the socle map with coefficient a(v-q^(-1)u). Consequently

    dim stableHom_S(C(u),C(v))
      =1 if v=u or v=q^(-1)u, and 0 otherwise,         (2)

for nonzero parameters and q≠1. Selfinjectivity and (1) now give

    dim Ext_S^1(C(t),C(t))=1,
    Ext_S^n(C(t),C(t))=0 for every n>=2.               (3)

These are the usual quantum-exterior ext-finite bands; the exact formulas needed here are proved directly, so no classification or finite sampling is used.

## 2. A nonprojective semi-GP module with a finite ordinary coresolution

Form the seven-dimensional algebra

    B=[S C(t); 0 k].

A left module is a triple (X,V,f:C(t) tensor_k V→X). Write iX=(X,0). Its two projectives and two injectives are

    P_0=(S,0),       P_*=(C(t),k,id),
    I_0=(DS,DC(t),evaluation),   I_*=(0,k).

The evaluation map C(t) tensor DC(t)→DS sends c tensor ψ to the functional [s↦ψ(sc)]. In particular I_0 has dimension vector (4,2). Put

    M=iC(qt).

Old-corner induction i is exact and sends S-projectives to B-projectives. Thus

    Ext_B^n(iZ,P_0)=Ext_S^n(Z,S),
    Ext_B^n(iZ,P_*)=Ext_S^n(Z,C(t)).                   (4)

Equations (1), (3), and selfinjectivity of S show Ext_B^n(M,B)=0 for all n>0. Hence M is semi-Gorenstein-projective. It is nonprojective; indeed its minimal projective resolution has nonzero syzygies iC(q^(n+1)t) in every degree.

The projective cover S→C(t) and the new-vertex quotient give the ordinary exact coresolution

    0 → M → P_0 → P_* → I_* → 0.                     (5)

Every displayed term belongs to add(B direct_sum DB). Dualizing, N=DM is a noninjective finite RIGHT B-module satisfying Ext_B^{>0}(DB,N)=0, but having an ordinary add(B direct_sum DB)-resolution of length two. Thus the general ordinary strengthening of SGIRes is false. The algebra B even has radical cube zero: J_S^2 C(t)=0; it has two simples and is not local.

The resolution (5) is not proper. The map M→P_0 is j_(qt), and restriction Hom_B(P_0,P_*)→Hom_B(M,P_*) is zero by v-q^(-1)u=t-q^(-1)qt=0 in Section 1, whereas Hom_B(M,P_*) is one-dimensional. Its nonzero map sends e to f. Thus M→P_0 fails to be a left add(B direct_sum DB)-approximation.

## 3. The complete Hom matrix

Set G=P_0 direct_sum P_* direct_sum I_0 direct_sum I_*. These four modules are pairwise nonisomorphic indecomposables. Their endomorphism rings have residue field k. Put E=End_B(G), with ordinary composition. We compute the Hom matrix with rows the source and columns the target, in this order:

              P_0  P_*  I_0  I_*
    P_0        4    2    4    0
    P_*        0    1    2    1
    I_0        2    1    4    2
    I_*        0    0    0    1.                       (6)

The first two rows are evaluation at the two vertices. The last two columns are dual evaluation, since I_0 and I_* are the corresponding injectives. End(I_0) has dimension four. The remaining entries are checked as follows.

Using the left S-isomorphism DS≅S from its Frobenius form, the image of the structural map in I_0 is the trace of C(t) in S. All maps C(t)→S have image in

    L=span(x-q^(-1)t y,z)=j_t(C(t)),

and j_t itself occurs. Thus Hom_B(I_0,P_0) consists of right multiplications on S killing L. Write a radical element as αx+βy+γz. Multiplication on the right by it kills L precisely when

    -qβ-q^(-1)tα=0.

The constant coefficient must vanish because z is to be killed. This gives dimension two.

A map I_0→P_* has an S-map u:S→C(t) and a k-map v:DC(t)→k, satisfying

    u f_ψ = v(ψ) id_C(t) for every ψ in DC(t),         (7)

where f_ψ:C(t)→S ranges over all S-linear maps. Such maps are spanned by j_t and the map sending e↦z, f↦0. For u(1)=a e+b f, the composite u j_t is the socle map with coefficient a(t-q^(-1)t); the other composite is zero. Since t≠0 and q≠1, (7) forces v=0 and a=0. Conversely b is arbitrary. Therefore dim Hom_B(I_0,P_*)=1.

A map I_*→P_* would have old component zero and new component a scalar; compatibility with the identity structural map forces that scalar to be zero. There is also no map I_*→P_0. This completes (6). No computer algebra is used.

The same evaluation and the band Hom formula give

    dimvector Hom_B(M,G)=(2,1,2,0).                    (8)

In particular dim Hom_S(C(qt),S)=2, the middle component is the socle map, and injective evaluation gives the other two components.

## 4. An integral obstruction excludes every finite proper coresolution

Hom_B(M,G) is a LEFT E-module by postcomposition. The four indecomposable projective left E-modules are Hom_B(G_i,G); their dimension vectors are exactly the four rows of (6).

If Hom_B(M,G) had finite projective dimension, its dimension vector would be an integral combination of those projective vectors. If a,b,c,d are the integral coefficients, (8) would require

    4a+2c=2,
    2a+b+c=1,
    4a+2b+4c=2,
    b+2c+d=0.

The first two equations force b=0, the first and third then force c=0, and hence a=1/2. This is impossible over the integers. Therefore

    pd_left-E Hom_B(M,G)=infinity.                     (9)

This argument uses integer module multiplicities; no reduction of the coefficient field is involved. Equivalently, every projective dimension vector v satisfies v_1-v_3+2v_2 divisible by four, whereas (8) gives two.

Any finite proper left add(G)-coresolution of M, by definition, remains exact after Hom_B(-,G), and would yield a finite projective resolution of Hom_B(M,G). This contradicts (9). Thus M has INFINITE proper add(G)-coresolution dimension. Dually N=DM has infinite proper add(B direct_sum DB)-resolution dimension. It is not a counterexample to the actual source conjecture.

The obstruction controls all possible proper coresolutions, rather than just the particular ordinary sequence (5). It stops the proposed nonflat one-point Schulz route at this candidate without computing successive relative kernels.

## 5. Context and scope

The conjecture's proper-resolution definition is Marczinzik, arXiv:1608.04212v2, local `references/items/arxiv/1608.04212v2/source/arxiv-source.tex`, lines 217–224; the conjecture itself is at lines 624–648. Proper left coresolutions here are exactly the k-duals of those right-module resolutions.

The [split short local theorem](2026-09-11-003109-short-local-and-weak-gorenstein-relative-resolutions.md) is consistent with (5): this B has two simple modules. Its general Gorenstein-projective exclusion also shows M is not Gorenstein-projective, since (5) is finite and M is nonprojective. The [one-point-extension theorem](2026-09-11-005703-proper-relative-resolutions-over-short-local-one-point-extensions.md) proves proper SGIRes for every module over B.

The construction and integral obstruction are due to
/root/dell_generator_cogenerator. /root and /root/fresh_pool_selection
independently checked the full all-degree argument, the module sides,
all Hom dimensions and the integral obstruction; both returned PASS.
No owner-check or publication-novelty status is claimed.

Claim 145 retains this example as the sharpness statement for ordinary
versus proper relative resolutions. No unrestricted conjecture is
resolved. The proof is symbolic; no computation or data/ file was used.
