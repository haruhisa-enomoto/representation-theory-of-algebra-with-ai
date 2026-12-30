# Preserved independent audit of the Iwanaga–Gorenstein counterexample

Date: 2026-09-11T11:04:23+09:00
Agent: /root, preserving the audit of /root/last_layer_audit

The auditor froze the complete report below at the timestamp in its header.
The lead checked the proof and independently obtained a left-injective
resolution. The audit certifies the counterexample, not publication novelty
or the additional singular-category consequences. The original report is
preserved verbatim below.

---

# Independent audit: the quantum endomorphism algebra is 2-Iwanaga–Gorenstein

Date: 2026-09-11T10:50:35+09:00
Agent: /root/last_layer_audit
Status: PASS, proved/agent; independent symbolic audit requested by /root.

## Verdict and exact scope

Let k be any field, q an element of infinite multiplicative order, and t≠0. Put

    S=k<x,y>/(x²,y²,xy+qyx), z=yx,
    C=C(t), with xe=tf, ye=f, xf=yf=0,
    G=S⊕C, B=End_S(G), F=Hom_S(G,−).

The S-modules in this display are LEFT modules, and endomorphisms multiply by ordinary composition. Therefore F takes values in RIGHT B-modules. Set P=F(S), Q=F(C), and L=top Q.

All parts of the candidate pass:

1. B is split basic of dimension ten, and L has dimension one.
2. Ext_B^i(L,L)=0 for every i>0, while pd_B L=∞.
3. Both regular injective dimensions of B equal two.

Thus the example contradicts the exact Iwanaga–Gorenstein self-orthogonality conjecture in Enomoto, arXiv:2301.13498v2, `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`, lines 909–914. That source uses finitely generated right modules and asks precisely whether every self-orthogonal module over an Iwanaga–Gorenstein Artin algebra has finite projective dimension. There is no representation-finiteness hypothesis in the conjecture. Its preceding positive theorem does have that hypothesis.

This audit certifies the mathematics and the exact source match. It does not certify publication novelty or replace the separate current-literature and prior-resolution checks.

The earlier canonical note audited here is `threads/homological-implications/notes/2026-09-11-101710-quantum-full-rank-self-orthogonal-counterexamples.md`. No computation is used as a proof input below. In particular, neither the rational QPA output nor a presumed Gorenstein property is used to derive the projective resolutions.

## 1. Maps over S and the right B convention

The basis of S is 1,x,y,z, with xy=−qz and all products of z with x,y,z zero. The coefficient-of-z functional gives a nondegenerate associative bilinear form, so S is Frobenius. For nonzero u define

    π_u:S→C(u), π_u(1)=e,
    j_u:C(u)→S, j_u(e)=x−(u/q)y, j_u(f)=z,
    k_u:C(u)→S, k_u(e)=z, k_u(f)=0.

These are left S-module maps. Their formulas give

    ker π_u = j_(qu)(C(qu)),
    Hom_S(C(u),S)=k j_u ⊕ k k_u.

Write σ_C:C→C for the socle map e↦f, f↦0. Then

    End_S(C)=k id_C ⊕ k σ_C,
    σ_C²=0,
    π_v j_t=(v−t/q) σ_(t,v),

where σ_(t,v):C(t)→C(v) sends e to f and f to zero. If v≠t, this socle map spans Hom_S(C(t),C(v)); a nonzero coefficient on the top would force v=t by the x- and y-action equations.

The two summands of G are indecomposable and nonisomorphic, with residue endomorphism fields k. Thus B is split basic with two primitive idempotents. Their right projectives are

    P=Hom_S(G,S), dim P=4+2=6,
    Q=Hom_S(G,C), dim Q=2+2=4.

The total dimension is ten and the simple top L of Q has dimension one. For p:G→X and b∈B the right action is p·b=p∘b. The induced morphism F(a) for a:X→Y is postcomposition by a. These conventions are used throughout this audit.

## 2. The complete minimal resolution of L

The map F(π_t):P→Q has image rad Q. Its component on Hom_S(S,−) is surjective onto Hom_S(S,C); its component on Hom_S(C,−) has image rad End_S(C), since π_t j_t=t(1−q^(−1))σ_C and this scalar is nonzero. These are exactly the two components of rad Q.

The epimorphism P→rad Q is a projective cover: P is indecomposable and the epimorphism is nonzero, hence right minimal. Equivalently its proper kernel is contained in the radical of P. Left exactness of F and the displayed kernel of π_t give

    Ω_B²L = F(C(qt)).

For every a≥1, the scalar q^a t−t/q is nonzero and q^a t≠t. Consequently every map C(t)→C(q^a t) factors through π_(q^a t):S→C(q^a t). Every map S→C(q^a t) also factors through this ordinary projective cover. Hence π_(q^a t) is a right add(G)-approximation. It is right minimal because an endomorphism of S fixing its surjection induces the identity on the simple top of S and is therefore invertible.

Applying F gives an epimorphism with indecomposable projective source P and kernel F(C(q^(a+1)t)). It is a projective cover. Inductively,

    Ω_B^n L = F(C(q^(n−1)t)) for all n≥2.

Each of these modules has dimension three, since its Hom dimensions from S and C(t) are two and one. Each is nonzero and nonprojective: the indecomposable projectives have dimensions six and four, so no nonzero three-dimensional module can be projective. Thus the minimal projective resolution never terminates and pd_B L=∞. Its degree-zero term is Q and every positive-degree term is P.

Since P and Q have different simple tops, Hom_B(P,L)=0. Applying Hom_B(−,L) to the complete projective resolution therefore gives

    Ext_B^i(L,L)=0 for every i>0.

The argument concerns all degrees, and it uses the infinite multiplicative order of q to exclude every exceptional parameter along the entire resolution.

## 3. Both indecomposable right injectives

The two indecomposable right injectives are

    I_S=D Hom_S(S,G),
    I_C=D Hom_S(C,G),

because Hom_S(S,G) and Hom_S(C,G) are the primitive LEFT B-projectives. Their dimension vectors in the order (S,C) are (4,2) and (2,2).

There is a natural right B-module isomorphism

    I_S ≅ Hom_S(G,D(S_S)) ≅ Hom_S(G,S)=P.

The first is the ordinary dual-Hom identification, and the second uses that the left regular S-module is injective and S is local Frobenius. Thus I_S is projective.

We construct a minimal projective resolution of I_C. Put

    b=x−(t/q²)y,
    r_b:S→S, r_b(s)=s b.

Let λ:Hom_S(C,S)→k be the linear functional determined by λ(j_t)=0 and λ(k_t)=1. Define

    θ:P→I_C,
    θ(p)(h)=λ(p∘h), for p:G→S and h:C→G.

The map θ is right B-linear. Indeed θ(p·a)(h)=λ(p∘a∘h)=θ(p)(a∘h), and the right action on D Hom_S(C,G) is dual to postcomposition on Hom_S(C,G).

Write p=(r_c,u j_t+v k_t) according to G=S⊕C, with

    c=c_0+c_x x+c_y y+c_z z.

Use the basis of Hom_S(C,G) consisting of j_t,k_t with image in S and id_C,σ_C with image in C. Direct multiplication gives the four values of θ(p):

    −q c_y−(t/q)c_x,  c_0,  v,  u.

In particular θ is surjective. Its kernel is exactly

    {(r_c,0): c∈span_k{b,z}},

which has dimension two. On the other hand,

    ker r_b=span_k{x−(t/q)y,z}=j_t(C),
    im r_b=span_k{b,z}.

For completeness, multiplying s=s_0+s_x x+s_y y+s_z z by b gives

    s b=s_0 b+((t/q)s_x+s_y)z,

which proves both assertions. Since r_b j_t=0, the image of F(r_b) is precisely the displayed kernel of θ. Left exactness of F gives ker F(r_b)=im F(j_t). We have therefore obtained the actual exact sequence of RIGHT B-modules

    0→Q --F(j_t)→ P --F(r_b)→ P --θ→ I_C→0.     (*)

This is minimal. The map F(j_t) is radical since it corresponds to a morphism between distinct indecomposable summands C and S of G. The map F(r_b) is radical since r_b is a noninvertible endomorphism of the indecomposable S. Equivalently θ has a kernel in rad P, and the next projective cover has radical kernel F(j_t)(Q). The leftmost projective Q is nonzero. Hence

    pd_B I_C=2,
    pd_B D(_B B)=2,
    id(_B B)=2.

This also supplies the exact symbolic explanation of the QPA syzygy vectors: the successive kernels in (*) have vectors (2,0) and (2,2), the latter being Q.

## 4. Anti-duality and the other regular injective dimension

There is an involutive k-linear anti-automorphism τ of S given by

    τ(x)=t y,
    τ(y)=t^(−1)x,
    τ(z)=z.

It preserves the relations: applying it anti-multiplicatively to xy+qyx gives xy+qyx again. Define a contravariant duality on finite LEFT S-modules by

    ΔM=D M,
    (aφ)(m)=φ(τ(a)m).

The module ΔC(t) is isomorphic to C(t). In the dual basis, take e'=f* and f'=e*; then xe'=t f', ye'=f', and x,y annihilate f'. Also ΔS≅S, since twisting a dual regular module by an anti-automorphism still gives the unique indecomposable injective left module, which is S. This last assertion can be made explicit: if ℓ is the coefficient-of-z functional, then

    S→ΔS, s↦[m↦ℓ(τ(s)m)]

is S-linear and invertible by the nondegenerate Frobenius pairing.

Choose an isomorphism G≅ΔG. Applying Δ to endomorphisms reverses composition, so conjugating by this isomorphism gives a k-algebra anti-isomorphism

    B≅B^op.

This works for every nonzero t, not only t=1. It transports left and right regular injective dimensions. Combining it with id(_B B)=2 from (*) proves

    id(B_B)=id(_B B)=2.

Thus B is 2-Iwanaga–Gorenstein.

## 5. Conclusion and guards

The finite right B-module L is self-orthogonal in every positive degree and has infinite projective dimension over the 2-Iwanaga–Gorenstein algebra B. Already q=2,t=1 over Q, or over C, satisfies every hypothesis of the exact conjecture.

This does not produce a self-orthogonal Gorenstein-projective nonprojective module: no such assertion about L is used or proved. It also does not refute the selfinjective Tachikawa conjecture, since the injective dimensions of B are exactly two. These distinctions are necessary when transporting the result through the implication graph.

No canonical files, source originals, or data outputs were modified. This audit uses explicit linear algebra in the four-dimensional presentation and categorical Hom/duality identities; it does not reimplement algebra operations in host-language code.
