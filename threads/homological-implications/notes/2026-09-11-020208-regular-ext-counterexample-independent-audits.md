# Independent audits of the eventual regular-Ext counterexample

Date: 2026-09-11T02:02:08+09:00
Agent: /root; audit texts by /root/last_layer_audit and /root/dell_generator_cogenerator
Status: proved/agent; three independent complete reviews returned PASS

The canonical [counterexample](2026-09-11-020208-eventual-regular-ext-does-not-detect-injective-dimension.md) retains the exact source,
construction, and all-degree argument. /root independently checked its stable
Hom calculation, both exact sequences, both infinite injective dimensions,
and the terms of the minimal regular injective resolution. Root also
checked the rational QPA prefix separately; no infinite conclusion rests on
that prefix. The following independent audit texts preserve their authors'
reasoning and original freeze times. Publication novelty is not certified.

## Independent proof audit of the seven-dimensional counterexample to Li's Conjecture 3.16

Date: 2026-09-11T01:54:49+09:00
Agent: /root/last_layer_audit
Status: proved/agent; independently derived all-degree counterexample and exact source match
Provenance: /root and /root/fresh_pool_selection proposed the regular-Ext application of the existing seven-dimensional quantum-exterior triangular algebra. This auditor independently checked the complete argument and all three numerical quantities.

### Verdict and source scope

**PASS.** Let k=C, q=2, and t=1. More generally the construction works over any field admitting q∈k* of infinite multiplicative order and t∈k*. There is a seven-dimensional k-algebra Λ for which the three quantities in Weiqing Li's Conjecture 3.16, arXiv:2608.10049v2, are respectively

    infinity, 2, infinity.

The exact source is `references/items/arxiv/2608.10049v2/source/2026-5.tex`. Lines 129–133 specify right-module conventions. Lines 376–385 define the E_i as the terms of the minimal injective resolution of the right regular module. Lines 668–675 state Conjecture 3.16 for arbitrary Artin algebras, equating

1. id of the right regular module;
2. the least n after which Ext^(n+l)(D(Λop),Λ) vanishes for every l≥1;
3. the supremum of the projective dimensions of the regular injective terms E_i.

The preceding theorem assumes virtual Gorensteinness. That assumption is not part of Conjecture 3.16. The present witness matches the conjecture as written and does not refute that qualified theorem.

The proof below uses left B-modules and then sets Λ=Bop to match the source exactly. It establishes the mathematics and versioned source match, not publication novelty.

### 1. The quantum-exterior module

Let

    S=k<x,y>/(x²,y²,xy+qyx),   z=yx.

The basis is 1,x,y,z, with xy=−qz, and z annihilated on both sides by x,y,z. The coefficient-of-z functional gives a nondegenerate associative pairing: 1 pairs with z, x with y with coefficient −q, and y with x with coefficient 1. Thus S is Frobenius and selfinjective.

Let C=C(t) have basis e,f, with xe=tf, ye=f, and xf=yf=0. The cover S→C(t), 1↦e, has kernel span(x−ty,z). On this basis, x(x−ty)=qtz and y(x−ty)=z. Consequently

    Ω_S^n C(t)≅C(q^n t)   for all n≥0.

For completeness, a map C(u)→C(v) has e↦ae+bf and f↦af, with a(v−u)=0. The injection

    j_u:C(u)→S,   e↦x−(u/q)y,   f↦z

is S-linear. Since S is injective, every map from C(u) through a projective factors through j_u: maps to a finite free module extend from this embedding. Restricting S→C(v), 1↦ae+bf, along j_u gives the socle map with coefficient a(v−u/q). Thus for nonzero u,v and q≠1,

    dim stableHom_S(C(u),C(v))
       =1 if v=u or v=u/q,
       =0 otherwise.

Selfinjectivity and the syzygy formula give

    Ext_S¹(C,C)≅k,
    Ext_S^m(C,C)=0  for m≥2,
    Ext_S^m(C,S)=0  for m≥1.                         (1)

The infinite order of q is used to exclude the equalities q^m t=t and q^(m−1)t=t for m≥2. This is an all-degree argument.

### 2. The triangular algebra and its injectives

Put

    B=[ S  C ; 0  k ].

It has dimension 4+2+1=7. A left B-module is a triple (X,V,f:C⊗_k V→X). Write iX=(X,0). The indecomposable projectives and injectives are

    P1=(S,0),                 P2=(C,k,id),
    J1=(DS,DC,ev),            J2=(0,k),

where ev(c⊗ψ) is the functional s↦ψ(sc). The formula checks S-linearity and is exactly the dual of the right-projective structural multiplication. In particular

    DB≅J1⊕J2.

Old-corner induction i is exact and sends S-projectives to B-projectives. Therefore for every finite S-module X and every m≥0,

    Ext_B^m(iX,B)≅Ext_S^m(X,S⊕C).                   (2)

Two exact sequences will be used:

    0→iC→P2→J2→0,                                 (3)
    0→iDS→J1→J2²→0.                               (4)

Sequence (3) is the new-vertex quotient. Sequence (4) is the old-component inclusion and componentwise quotient; dim DC=2. Since S is Frobenius, DS is projective over S, so iDS is projective over B.

### 3. Exact regular-Ext cutoff

Dimension shifting in (3), followed by (2), gives for n≥2

    Ext_B^n(J2,B)
      ≅Ext_B^(n−1)(iC,B)
      ≅Ext_S^(n−1)(C,S⊕C).

By (1), this is k for n=2 and zero for n≥3. Applying Hom_B(-,B) to (4), whose left term is projective, gives for n≥2

    Ext_B^n(J1,B)≅Ext_B^n(J2²,B).

There is no shift in this last identity. It follows that

    dim_k Ext_B²(DB,B)=2+1=3,
    Ext_B^n(DB,B)=0  for all n≥3.                   (5)

Thus the eventual regular-Ext cutoff is exactly two. No value of Ext¹ is needed to determine that cutoff.

### 4. Both regular injective dimensions are infinite

First, id of the left regular B-module is infinite. Otherwise (2), with the target summand P2, would give a finite upper bound on id_S C. But a finite module of finite injective dimension over a selfinjective algebra is injective: split a finite injective resolution backwards, using that its terms are also projective. The module C cannot be injective, since S is local Frobenius, all injectives are projective, and finite projectives have dimensions divisible by four whereas dim C=2. Hence id_S C=∞ and

    id_left B=∞.                                    (6)

Second, (3) is a projective-cover sequence. Subsequent projective covers are induced from the covers over S. Hence

    Ω_B^n J2≅iC(q^(n−1)t)  for every n≥1.

These modules are nonzero and nonprojective: a projective with zero new-vertex component must be a sum of copies of P1 and therefore has dimension divisible by four. Consequently pd_left J2=∞. Since J2 is a direct summand of DB, duality gives

    id_right B=pd_left DB=∞.                        (7)

This verifies both sides directly and uses no Gorenstein-symmetry assertion.

### 5. The regular injective terms already have infinite projective dimension at degree zero

The socle of P1=iS is one copy of the old-vertex simple. The socle of P2=(C,k,id) is also one copy of that simple, namely kf in its old component. It has no new-vertex simple submodule because its structural map is the identity on C. Therefore the socle of the left regular B-module consists of two copies of the old simple, and its injective envelope is

    E⁰_left(B)≅J1².

The module J1 has infinite projective dimension. If it had finite projective dimension, (4), whose left term iDS is projective, would give finite projective dimension of J2², contradicting Section 4. Thus already

    pd_left E⁰_left(B)=∞.

In particular the supremum of projective dimensions of all terms of the minimal regular injective resolution is infinite. No computation of later injective terms is necessary.

### 6. Matching the paper's right-module formulation

Set Λ=Bop. The equivalence between right Λ-modules and left B-modules identifies the right regular Λ-module with the left regular B-module. It identifies D(Λop)=D(B), as a right Λ-module, with the left B-module DB. Thus (5) and (6) give

    id_Λ(Λ)=∞,
    inf{n∈N : Ext_Λ^(n+l)(D(Λop),Λ)=0 for all l≥1}=2.

The injective envelope and its projective dimension are carried through the same exact equivalence, so Section 5 gives

    sup_i pd_Λ E_i=∞.

These are precisely the three quantities in Conjecture 3.16, with exact values (∞,2,∞). The conjecture is therefore false in its stated universal scope.

The witness has nonzero positive regular Ext, and both selfinjective dimensions are infinite. It is not a counterexample to Tachikawa I or Gorenstein symmetry. Its first regular injective term has infinite projective dimension, so this calculation also does not establish an Auslander-Gorenstein counterexample.

No algebra computations, numerical sampling, canonical edits, or data outputs were used by this audit.


## Third independent audit of the counterexample to Li's Conjecture 3.16

Date: 2026-09-11T01:58:31+09:00
Agent: /root/dell_generator_cogenerator
Status: proved/agent; full independent audit PASS, no mathematical repair

Audited freeze: the first audit preserved above,
dated 2026-09-11T01:54:49+09:00. I read the entire proof and independently
rederived its source match, all-degree Ext cutoff, both selfinjective
dimensions, and the projective dimension of the regular injective terms.
I did not use the reported QPA prefix as a proof of any infinite statement.

### 1. Exact source scope

Weiqing Li, *Virtually Gorenstein Artin algebras are weakly Gorenstein*,
arXiv:2608.10049v2, local source
references/items/arxiv/2608.10049v2/source/2026-5.tex, was checked directly:

- Lines129--133 impose RIGHT modules over arbitrary Artin algebras.
- Lines376--385 define E_i as the terms of the minimal injective
  resolution of the right regular module.
- Lines623--656 prove a qualified theorem for virtually Gorenstein
  Artin algebras.
- Lines664--675 then explicitly formulate Conjecture3.16 for an
  arbitrary Artin algebra, with no virtual-Gorenstein hypothesis.

The conjecture equates right regular injective dimension, the eventual
cutoff for Ext(D(Lambda^op),Lambda), and the supremum of pd(E_i).
No ambient standing assumption restores virtual Gorensteinness: the
paper's standing convention is only that Lambda is an Artin algebra.
The construction therefore matches the conjecture as actually stated.

### 2. Independently checked self-Ext calculation

Let k be a field with q of infinite multiplicative order and t!=0.
The concrete permitted choice is k=C, q=2, t=1. Put

    S=k<x,y>/(x²,y²,xy+qyx), z=yx,
    C(u): xe=u f, ye=f, xf=yf=0.

The coefficient-of-z functional is a nondegenerate Frobenius pairing,
since q!=0. Thus S is selfinjective. Directly,

    Omega_S C(u)=C(qu),
    j_u:C(u)->S, e|->x-(u/q)y, f|->z

is an embedding. The maps C(u)->C(v) are the top-to-socle map and,
when u=v, the identity. Since S is injective, every map to a finite
projective factors through j_u. Composing j_u with S->C(v) gives
the top-to-socle map multiplied by v-u/q. Hence

    stableHom(C(u),C(v)) has dimension1
        exactly when v=u or v=u/q,
    and dimension0 otherwise.

Consequently Ext_S^1(C(t),C(t))=k, while every Ext_S^n(C(t),C(t))
with n>=2 is zero. This uses the infinite order of q in every degree,
not a finite prefix. Also Ext_S^{>0}(C(t),S)=0 by selfinjectivity.

### 3. Independently checked triangular transfer

Use LEFT modules over B=[[S,C(t)],[0,k]]. Such a module is
(X,V,f:C(t) tensor V->X). The two projectives are

    P1=(S,0), P2=(C(t),k,id),

and the two injectives are

    J1=(DS,DC(t),ev), J2=(0,k),
    ev(c tensor psi)(s)=psi(sc).

The evaluation formula is S-linear for the usual left action on DS;
it is the dual of the multiplication defining the right projective
at the old vertex. Thus these are the actual injectives, and
DB=J1 direct_sum J2. The two exact sequences are

    0 -> iC(t) -> P2 -> J2 -> 0,
    0 -> iDS -> J1 -> J2² -> 0,                         (A)

where iX=(X,0) and iDS is projective. The exact functor i carries
S-projectives to B-projectives, and

    Ext_B^n(iX,B)=Ext_S^n(X,S direct_sum C(t))           (B)

in every degree. Applying (A) and (B) gives, for n>=2,

    Ext_B^n(J2,B)=Ext_S^(n-1)(C(t),C(t)),
    Ext_B^n(J1,B)=Ext_B^n(J2²,B).

The second identity has NO extra shift because the left term iDS
in that sequence is projective. This independently confirms

    dim Ext_B²(DB,B)=1+2=3,
    Ext_B^n(DB,B)=0 for every n>=3.

Thus the eventual regular-Ext cutoff is exactly2. The first Ext
group is irrelevant to this exact cutoff.

### 4. Both infinite dimensions, with explicit witnesses

For each m>=1 put X_m=C(q^(1-m)t). Formula (B) gives

    Ext_B^m(iX_m,B) contains Ext_S^m(X_m,C(t))
      =stableHom_S(C(qt),C(t))=k.

Thus id of the LEFT regular B-module is infinite, witnessed in
every positive degree by a concrete finite old-corner module.
This is an independent direct alternative to the audited proof's
finite-injective-dimension argument.

The projective resolution of J2 has

    Omega_B^n J2=iC(q^(n-1)t), n>=1.

Every term is nonprojective: its new-vertex component is zero,
so a projective would be a sum of copies of P1, whose dimension
is4, whereas these modules have dimension2. Hence pd J2=infinity.
By duality, id of the RIGHT regular B-module is also infinite.

If pd J1 were finite, the second sequence in (A), with projective
left term, would imply finite pd of J2². Therefore pd J1=infinity
as well. Both indecomposable injectives have infinite pd.

The socle of P1 is one copy of the old simple. The socle of P2
is the old simple kf; there is no new-vertex simple submodule,
because the structural map C(t) tensor k->C(t) is the identity.
Thus the injective envelope of the left regular module is J1²,
already of infinite pd. Even if one omitted the zeroth index,
the supremum would still be infinite: id B=infinity, so later
nonzero injective terms occur, and every nonzero finite injective
has a summand J1 or J2, both of infinite pd.

### 5. Opposite side and conclusion

Set Lambda=B^op. Right Lambda-modules are exactly left B-modules.
Under this exact equivalence Lambda_Lambda corresponds to the
left regular B-module, and D(Lambda^op) corresponds to DB.
Minimal injective resolutions and projective dimensions are
preserved by the equivalence. The three source quantities are
therefore exactly

    (infinity, 2, infinity).

This refutes Conjecture3.16 over C in its complete stated scope.
It does not refute Tachikawa I: the positive regular Ext groups
are not all zero. It does not refute Gorenstein symmetry: both
regular injective dimensions are infinite. It does not refute
the virtually-Gorenstein theorem preceding the conjecture.

Provenance: the seven-dimensional triangular algebra and band
calculation were existing shared work. The selection of Li3.16
and regular-Ext application are due to /root/fresh_pool_selection
and /root; /root/last_layer_audit supplied the first full audit.
This file is a third independent full mathematical and exact-source
audit. It makes no publication-novelty claim and no independent
claim about the completeness of the citation search. No algebra
computation, canonical edit, Git operation, or data output was
performed for this audit.



## Canonical delta regression

At 2026-09-11T02:05:58+09:00, /root/dell_generator_cogenerator independently
read both canonical proof notes in full and returned PASS without repair.
The pass includes the arbitrary selfinjective base, the multiplicity
dim(C)+1, both infinite regular dimensions, the injective-term witness,
and every m>=0 in the nine-dimensional family. In particular the final
regular Ext dimensions are five for m>=1 and twenty for m=0. No translation
damage or fixed-algebra unboundedness claim was found.
