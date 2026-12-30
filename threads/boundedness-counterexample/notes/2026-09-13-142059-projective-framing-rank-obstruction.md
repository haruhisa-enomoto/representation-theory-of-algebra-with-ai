# Projective framing cannot enlarge a finite-pd Hom-orthogonal family past the rank

Date: 2026-09-13T14:20:59+09:00
Agent: /root
Status: proved/agent; the six-module example is verified-computationally over GF(2)

## Statement

Let C and H be finite-dimensional algebras over any field k, let L be a
finite C–H-bimodule, and put B=[[C,L],[0,H]]. Write n(C) and n(H) for
the numbers of isomorphism classes of simple right modules. Consider finite
right B-modules

    X_i=(V_i,M_i,f_i:V_i tensor_C L → M_i),  1≤i≤m.

Assume that every V_i is projective over C, every M_i is nonzero and has
finite projective dimension over H, and Hom_H(M_i,M_j)=0 for i≠j.
If Ext_B^r(X_i,X_j)=0 for all i,j and all r>0, then

    m ≤ n(C)+n(H).

In particular, if the X_i are indecomposable, their basic direct sum
satisfies Boundedness. They are automatically pairwise nonisomorphic.
There is no hypothesis on the projective dimension of L, no hypothesis on
the endomorphism rings of the M_i, and no assumption that the X_i themselves
are Hom-orthogonal.

If, additionally, H has finite global dimension, m≥2, all M_i have the
same class v in K_0(mod H), and End_H(M_i)=k, then the stronger bound is

    m ≤ n(C).

The individual M_i need not be self-orthogonal for either assertion.

## Proof

Let j:mod H→mod B send M to (0,M). This functor is exact and sends
projectives to projectives. For every finite H-module N,

    Ext_B^r(jN,X_j)=Ext_H^r(N,M_j),  r≥0.

For a projective C-module V, the module
P(V)=(V,V tensor_C L,id) is B-projective. There is an exact sequence

    0 → j(V_i tensor_C L) → P(V_i) ⊕ jM_i → X_i → 0.

The injection has second component z↦(z,−f_i(z)); the epimorphism has
components id on V_i and (z,y)↦f_i(z)+y on the H-part. These formulas
also verify compatibility with the triangular module structure.

Apply Hom_B(−,X_j). Self-orthogonality of the X_i and projectivity of
P(V_i) give, for every r≥1,

    Ext_H^r(M_i,M_j) ≅ Ext_H^r(V_i tensor_C L,M_j).

Choose representatives Q_1,...,Q_c of the indecomposable C-projectives,
where c=n(C), and write V_i=⊕_a Q_a^{d_ia}. Set L_a=Q_a tensor_C L.
For each a occurring in some V_i, the groups Ext_H^r(L_a,M_j) vanish
for sufficiently large r: they are direct summands of the right-hand
side of the displayed isomorphism for that i, whereas M_i has finite pd.
Set unused rows below to zero. The integer matrices

    D_ia=d_ia,
    F_aj=Σ_(r≥1)(−1)^r dim_k Ext_H^r(L_a,M_j),
    E_ij=Σ_(r≥1)(−1)^r dim_k Ext_H^r(M_i,M_j)

are consequently well-defined and satisfy E=DF. In particular rank_Q E≤c.

Put χ_ij=Σ_(r≥0)(−1)^r dim_k Ext_H^r(M_i,M_j). Each finite projective
resolution of M_i expresses row i of χ as an integer linear combination
of the n(H) rows [dim_k Hom_H(R_b,M_j)]_j, where the R_b run through
the indecomposable H-projectives. Thus rank_Q χ≤n(H).

Let h_i=dim_k End_H(M_i)>0. The assumed cross-Hom vanishing gives

    diag(h_1,...,h_m)=χ−DF.

Taking ranks over Q proves m≤n(H)+n(C). The ranks here are ranks of
integer dimension matrices over Q, irrespective of char k.

For the stronger assertion, finite global dimension makes the Euler
pairing well-defined on K_0(mod H). Equal classes give χ=qJ_m, where
q=χ_H(v,v) is an integer and J_m is the all-ones matrix. Hence
E=qJ_m−I_m. Its eigenvalues are −1 with multiplicity m−1 and qm−1
with multiplicity one. Since m≥2 and q is an integer, qm−1≠0.
Therefore rank_Q E=m, and E=DF forces m≤c. ∎

## A six-module input over a three-simple algebra

Over GF(2), take three vertices 0,1,2, three arrows a_0,a_1,a_2 from
0 to 1, three arrows b_0,b_1,b_2 from 1 to 2, and relations

    a_0 b_2+a_1 b_0 = a_0 b_2+a_1 b_2 = 0,
    a_0 b_1+a_2 b_0 = a_0 b_1+a_2 b_1 = 0.

Paths are traversed from left to right. The algebra H has dimension 14
and global dimension two. Define six right modules of dimension vector
(1,1,1) by the pairs of binary encodings

    (x,y)=(1,1),(2,2),(3,5),(5,3),(4,4),(7,7),

where a_i acts by bit i of x and b_i by bit i of y. QPA computes

    [dim Hom_H(M_i,M_j)] = I_6,
    [dim Ext_H^1(M_i,M_j)] = P,
    [dim Ext_H^2(M_i,M_j)] = J_6−I_6+P,

where P is the permutation matrix reversing the listed order. Every M_i
has projective dimension two. Thus the six modules are individually
self-orthogonal bricks and pairwise Hom-orthogonal, but their sum is not
self-orthogonal. In fact every pair has a nonzero positive cross-Ext.

All six classes coincide. The theorem says that any projective framing
making their lifts mutually self-orthogonal needs n(C)≥6. In particular
one cannot obtain six mutually self-orthogonal indecomposable lifts over
a four- or five-simple triangular algebra by this procedure.

The computational scope is exactly this algebra and these six modules,
not a classification of H-modules. The
[computation record](../../../results/boundedness-counterexample/bilinear-semibrick-framing.md)
contains the input encoding, exact command and machine-readable output.

## Canonical implications

Universal Boundedness remains open. Projective framing of finite-pd,
pairwise Hom-orthogonal restrictions cannot provide an oversized direct
sum of the specified indecomposable lifts. This closes a construction
mechanism with arbitrary dimensions and framing maps, not just the
finite test. It does not treat nonprojective V_i, input families with
nonzero cross-Hom, or arbitrary self-orthogonal B-modules.

This differs from claims 94 and 95: those impose a semibrick condition
on the final triangular modules, whereas the theorem here imposes
cross-Hom vanishing only on their H-restrictions. No publication-novelty
claim is made.
