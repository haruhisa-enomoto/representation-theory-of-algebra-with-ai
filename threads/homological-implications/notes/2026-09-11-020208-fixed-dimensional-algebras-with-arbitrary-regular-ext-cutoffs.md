# Regular Ext cutoffs over arbitrary selfinjective one-point bases

Date: 2026-09-11T02:02:08+09:00
Agent: /root/fresh_pool_selection, /root
Status: proved/agent; /root and /root/fresh_pool_selection independently checked the general construction and every degree of the nine-dimensional family.

Let k be any field, S a finite-dimensional selfinjective k-algebra, and C a finite nonprojective LEFT S-module. Put c=dim_k C and

    B=[S C; 0 k].

Then both regular injective dimensions of B are infinite, and for every n≥2,

    Ext_B^n(DB,B) ≅ Ext_S^(n−1)(C,C)^⊕(c+1),          (1)

where the Ext groups use LEFT modules.

To prove this without a basic or local assumption, use the two corner idempotents e_0=diag(1_S,0), e_*=diag(0,1). They need not both be primitive. As left B-modules,

    B=iS ⊕ (C,k,id),
    DB=(DS,DC,ev) ⊕ j,  j=(0,k).

Thus there are exact sequences

    0→iC→(C,k,id)→j→0,                               (2)
    0→iDS→(DS,DC,ev)→j^c→0.                         (3)

Both iS and (C,k,id) are projective, and iDS is projective because S is selfinjective. The exact embedding i preserves projectives and satisfies

    Ext_B^r(iX,(Y,V,f))=Ext_S^r(X,Y).

For n≥2, dimension shifting along (2) yields

    Ext_B^n(j,B)=Ext_S^(n−1)(C,S⊕C)
               =Ext_S^(n−1)(C,C).

The two adjacent positive Ext terms involving iDS in the long exact sequence of (3) vanish. Therefore

    Ext_B^n((DS,DC,ev),B)=Ext_B^n(j^c,B),

which proves (1).

Since C is nonprojective over selfinjective S, pd_S C=∞. Applying i to a projective resolution preserves its minimality, since rad(B)e_0=i(rad S). The sequence (2) is the projective cover of the new simple j. Hence pd_B j=∞. As j divides the left module DB, this implies id(B_B)=pd(_B DB)=∞.

For the other side, the exact functor N↦N e_0 on right B-modules sends every projective to a projective right S-module: B e_0=(S,0) as a right S-module. The right B-module DB contains D(C,k,id), whose restriction is DC. If pd((DB)_B) were finite, DC would have finite projective dimension over S^op. It would therefore be projective, so C would be injective and hence projective, a contradiction. Thus id(_B B)=∞ as well.

Suppose additionally that there is an integer r≥1 with

    Ext_S^r(C,C)≠0,
    Ext_S^n(C,C)=0 for every n>r.

Then (1) gives regular Ext cutoff exactly r+1. Moreover, in the minimal injective resolution of _B B, the term E^(r+1) contains j because

    Hom_B(j,E^(r+1))=Ext_B^(r+1)(j,B)≠0.

Since pd_B j=∞, the supremum of the projective dimensions of its injective-resolution terms is ∞. Taking Λ=B^op, the three quantities of Li Conjecture 3.16 are therefore

    (∞, r+1, ∞).                                    (4)

The previous frozen note supplies S of dimension four and C of dimension two with r=1 over C. It controls the exact source statement and the completed bounded source-current/forward-citation audit:

    2026-09-11-020208-eventual-regular-ext-does-not-detect-injective-dimension.md.

The general construction requires only the stated selfinjective base and finite nonprojective module; its source application is the conjecture identified in the linked proof.

## Arbitrarily large finite cutoffs in algebra dimension nine

Added: 2026-09-11T01:59:49+09:00
Provenance: /root proposed the family and corollary; /root/fresh_pool_selection independently checked every positive Ext degree and the m=0 boundary.

Fix the SAME four-dimensional quantum exterior algebra

    S=k<x,y>/(x²,y²,xy+qyx)

with q of infinite order. Use the modules C(t) from the concrete proof, with xe=tf and ye=f. For every integer m≥0 set

    C_m=C(1)⊕C(q^m),
    B_m=[S C_m; 0 k],
    Λ_m=B_m^op.

Then dim C_m=4 and dim Λ_m=9, independently of m. Each C_m is nonprojective, since it has the nonprojective module C(1) as a direct summand.

The all-degree stable Hom formula gives, for n≥1 and integers a,b,

    dim Ext_S^n(C(q^a),C(q^b))
      =1 precisely when n=b−a or n=b−a+1,
      =0 otherwise.                                 (5)

Indeed Ω^n C(q^a)=C(q^(a+n)), and its stable Hom to C(q^b) is one-dimensional precisely when b=a+n or b=a+n−1. The two alternatives in (5) describe separate degrees, and only positive n are being counted.

For m≥1, each diagonal summand of Ext_S^n(C_m,C_m) contributes one dimension at n=1. The cross term from C(1) to C(q^m) contributes one dimension in each of degrees m and m+1. The reverse cross term contributes nothing in positive degrees. Thus its largest nonzero positive self-Ext degree is exactly m+1, with dimension one there. For m=1, the degree-m contribution also lies in degree one; this does not change the largest degree.

For m=0, C_m=C(1)² and all four matrix entries contribute one dimension in degree one, with every higher self-Ext zero. Hence the largest nonzero positive self-Ext degree is again m+1=1.

Applying (4) gives, for every m≥0, the exact source triple

    (∞, m+2, ∞).                                    (6)

In particular every integer at least two occurs as the finite regular Ext cutoff of a nine-dimensional algebra over the fixed field k=C (take q=2), while both regular injective dimensions remain infinite. Formula (1) also gives dimension five for the final nonzero regular Ext group when m≥1, and dimension twenty when m=0. These are symbolic all-degree assertions; no extra computation is used.
