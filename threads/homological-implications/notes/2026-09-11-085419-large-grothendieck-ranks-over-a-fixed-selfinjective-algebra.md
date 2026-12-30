# Thick subcategories with arbitrarily large free Grothendieck groups

Date: 2026-09-11T08:54:19+09:00
Agent: /root; construction proposed by /root/last_layer_audit and independently developed with /root/dell_generator_cogenerator
Status: proved/agent; complete independent audits by /root/dell_generator_cogenerator and /root/fresh_pool_selection, with independent development and source audit by /root/last_layer_audit. The general conjecture already fails by a consequence of prior literature and is not counted as a new campaign resolution.

## 1. Exact target and statement

Osamu Iyama and Dong Yang, *Silting reduction and Calabi--Yau reduction of triangulated categories*, arXiv:1408.2678v5, source `references/items/arxiv/1408.2678v5/source/arxiv-source.tex`, lines 2024–2028, formally label the following assertion as Conjecture 6.2 (`Tachikawa 2`): if A is a finite-dimensional algebra with n isomorphism classes of simple modules, there is no thick subcategory T of Db(mod A) containing Kb(proj A) for which K0(T) is free abelian of rank greater than n. The field and finite-dimensional hypotheses are at lines 2004–2006; the right-module convention is explicit at line 285. There is no silting or admissibility hypothesis on T.

We prove the following counterexample, with all modules on the LEFT. Passing to A=S^op gives exactly the source's right-module convention.

**Theorem.** Let k be a field, q an element of k* of infinite multiplicative order, and

    S=k<x,y>/(x²,y²,xy+qyx).

For any r≥1 and nonzero parameters t_1,...,t_r in distinct q^Z-orbits, there is a thick subcategory T_r of Db(S-mod), containing per(S), such that

    K0(T_r) ≅ Z^(r+1).

The algebra S is four-dimensional, local and selfinjective. The group has a basis consisting of [S] and the classes of the two-dimensional modules C(t_i) defined below. In particular, the theorem with k=C, q=2 and t_i=2i−1 gives arbitrarily large finite free ranks over ONE fixed four-dimensional algebra with ONE simple module. Taking r=1 refutes the stated conjecture.

Here per(S)=Kb(S-proj), and K0 denotes the triangulated Grothendieck group with one relation [Y]=[X]+[Z] for each distinguished triangle X→Y→Z→X[1].

## 2. All stable morphisms between the band modules

Write z=yx. The basis 1,x,y,z has xy=−qz, and z annihilates the radical on both sides. The coefficient-of-z functional gives a nondegenerate associative bilinear form. Thus S is Frobenius and selfinjective.

For t∈k*, define C(t) on a basis e,f by

    xe=tf,  ye=f,  xf=yf=0.

The projective cover S→C(t), 1↦e, has kernel spanned by x−ty and z. On this ordered basis, x acts by qt and y by 1. Therefore

    ΩC(t) ≅ C(qt).

Since S is selfinjective, Ω is an equivalence of the stable category. Consequently this formula holds for all integer powers:

    Ω^n C(t) ≅ C(q^n t),   n∈Z.                         (1)

An S-map C(u)→C(v) has the form

    e↦ae+bf,  f↦af,  a(v−u)=0.

There is an injective map

    j_u:C(u)→S,  e↦x−(u/q)y,  f↦z.

Every map from C(u) through a projective factors through j_u, since a projective target is injective. Restricting the map S→C(v), 1↦ae+bf, along j_u gives the socle map with coefficient a(v−u/q). Because q≠1 and u,v≠0, this proves

    dim stableHom_S(C(u),C(v))
      = 1 if v=u or v=u/q,
      = 0 otherwise.                                    (2)

For v=u the surviving class is the identity; for v=u/q it is the map e↦f, f↦0. Combining (1) and (2), with [1]=Ω^−1 in the stable category, gives

    Hom_st(C(t),C(t)[n]) = k for n=0,1,
                          0 for all other n∈Z.           (3)

Parameters in distinct q^Z-orbits are totally orthogonal: every shifted morphism between their modules vanishes, in either direction. These are all-integer formulas, not finite Ext calculations.

## 3. An explicit dg model, including its multiplication

The cohomology dimensions in (3) alone do not identify a triangulated category. We identify the dg endomorphism algebra explicitly.

Let P_t be the cohomological complex with P_t^i=S for every integer i and differential

    d^i = r_(x−q^(-i)t y),

where r_a is right multiplication by a, an endomorphism of the LEFT regular module. Adjacent differentials compose to zero because

    (x−q^(-i)t y)(x−q^(-i−1)t y)=0.

Each differential has image and kernel of dimension two; explicitly its kernel is spanned by x−q^(1−i)t y and z, which is the preceding image. Thus P_t is acyclic. It is totally acyclic because S is selfinjective. Its cokernel coker(d^0) is C(t).

The cokernel functor identifies the homotopy category of such complete projective resolutions with the stable category S-mod. In particular,

    H^n End_dg(P_t) ≅ Hom_st(C(t),C(t)[n]).               (4)

For completeness, maps between the cokernels lift indefinitely to the left by projectivity and to the right by injectivity of the terms. A lift is null-homotopic precisely when the original map factors through a projective. This gives full faithfulness; choosing projective covers and injective envelopes gives essential surjectivity. Shifting the complex corresponds to taking a cosyzygy, as required by (4).

Set E=k[ε]/(ε²), with ε in cohomological degree one and zero differential. Define a degree-one endomorphism f of P_t by

    f^i=q^(-i) r_y.

The endomorphism differential in degree one is δ(f)=df+fd. Its component in degree i is right multiplication by

    q^(-i)y(x−q^(-i−1)t y)
      +q^(-i−1)(x−q^(-i)t y)y
      =(q^(-i)−q q^(-i−1))z=0.

Also f²=0 because y²=0. Hence 1↦id and ε↦f define a strict unital dg algebra map

    E → End_dg(P_t).                                    (5)

It is a quasi-isomorphism. In degree zero it induces the identity class. In degree one the induced map on cokernels is

    C(t) → coker(−d^1)=C(t/q),  e↦q^(-1)f,  f↦0,

which is nonzero in (2). There are no other cohomology groups by (3) and (4). This verifies the multiplicative dg model without an assumed formality statement.

The dg Yoneda functor and (5) therefore identify

    W_t := thick_st(C(t)) ≃ per(E),                     (6)

taking C(t) to E. To spell out the generation step: Yoneda is fully faithful on the generator and its shifts; exactness extends full faithfulness over cones in each variable, and then over direct summands. The stable category is idempotent complete, so its thick closure corresponds to the perfect closure of E.

## 4. The Grothendieck group of the dg model

Put R=k[w] and let L be the projective resolution

    ...→0→R --w→ R→0→...,

in degrees −1 and zero, of the module k=R/(w). The degree-one endomorphism of L with its only component id_R:L^−1→L^0 is closed and squares to zero. It induces the generator of Ext_R^1(k,k). Hence it gives another strict unital dg quasi-isomorphism

    E → End_dg(L),

since Ext_R^*(k,k) is k in degrees zero and one and zero otherwise. Applying the same Yoneda argument gives

    per(E) ≃ thick_Db(R-mod)(k).                        (7)

The category on the right consists exactly of bounded complexes of finitely generated R-modules whose cohomology is finite-dimensional and annihilated by some power of w. One inclusion follows because this property is preserved by triangles and direct summands. For the other, every such cohomology module has a finite filtration with factors k, and the standard truncation triangles reconstruct any bounded complex from its cohomology.

The Euler length

    [X] ↦ Σ_n (−1)^n dim_k H^n(X)

is an additive map on its Grothendieck group. The filtrations and truncations show that [k] generates, and the Euler length sends [k] to one. Thus

    K0(W_t) ≅ Z, with generator [C(t)].                 (8)

This argument includes closure under direct summands; it does not infer K0(per E)=Z merely from the existence of one generator.

## 5. Lifting the thick category to the bounded derived category

Let D=Db(S-mod), P=per(S), and

    Q:D → D/P ≃ stable(S-mod)

be the singularity quotient followed by the standard selfinjective equivalence. For the parameters in the theorem put

    W=thick_st(C(t_1),...,C(t_r)),
    T_r={X∈D : QX∈W}.

This full inverse image is thick and contains P. By the total orthogonality following (3), W is the product of the W_(t_i). Indeed cones of morphisms between finite sums split componentwise, since all off-diagonal morphisms vanish; idempotents split componentwise for the same reason. Therefore

    K0(W) ≅ Z^r, with basis [C(t_1)],...,[C(t_r)].       (9)

The restricted quotient is an actual equivalence

    T_r/P ≃ W.                                         (10)

For full faithfulness, a roof in D/P between two objects of T_r has its intermediate object in T_r: its image under Q is isomorphic to the image of the denominator's target. All refinements needed to compare roofs likewise stay in T_r. Essential surjectivity follows from the definition and essential surjectivity of Q. In particular, (10) involves no implicit idempotent completion of a quotient and no unproved lifting of idempotents.

The exact sequence of ordinary triangulated Grothendieck groups for (10) is

    K0(P) → K0(T_r) → K0(W) → 0.                        (11)

Here K0(P)=Z[S], since S is local. The first arrow is injective: its composite with K0(T_r)→K0(D)=Z[k] sends [S] to 4[k], which has infinite order. Combining this with (9), we obtain

    0 → Z[S] → K0(T_r) → Z^r → 0.

The classes [C(t_i)] lift the displayed basis of Z^r, so the sequence splits and these lifts together with [S] form a basis. This proves the theorem.

The inclusion T_r→D sends this basis to 4[k],2[k],...,2[k]. Its image is 2Z[k], and its kernel is free of rank r. In particular T_r is proper, since it cannot contain the simple module k. For r=1 the nonzero class [S]−2[C(t_1)] vanishes after inclusion into Db(S-mod).

## 6. No presilting object in the quotient

Every nonzero object X of W has Hom(X,X[1]) nonzero. Under (7), a bounded complex splits as a direct sum of its cohomology modules in their degrees, since k[w] is hereditary. A nonzero finite-length w-primary module has a cyclic direct summand R/(w^a), a≥1, with Ext_R^1(R/(w^a),R/(w^a))≅R/(w^a). This contributes a nonzero direct summand to Hom(X,X[1]). The argument applies componentwise for r parameters.

Thus W has no nonzero presilting object. This is a statement about this quotient; no claim that localization preserves presilting objects is needed.

## 7. Source ingredients and scope

- The conjecture is the formally labelled `Tachikawa 2` in Iyama--Yang, arXiv:1408.2678v5, source lines 2024–2028. The adjacent presilting conjecture is at 2020–2022 and has a different premise.
- The quantum exterior module and its stable-Hom computation were independently checked in the proof supporting homological-implications:148. Sections 2–3 above give the new all-integer and strict dg details needed here.
- The standard dg generation and quasi-isomorphism principles are source-matched in Bernhard Keller, *On differential graded categories*, arXiv:math/0601185v5, local `references/items/arxiv/math-0601185v5/source/arxiv-source.tex`, lines 790–797 and 844–865, and the Morita lemma and quasi-equivalence application at 1004–1026. The proof above also explains the specific Yoneda argument.
- No finite calculation is used to justify an infinite vanishing statement. The field C with q=2 is essential to this construction through an infinite multiplicative orbit; it does not trivialize the conjecture.

## Canonical implications

Iyama--Yang's thick-subcategory Grothendieck-rank conjecture is refuted, with counterexample evidence at proved/agent. Its stronger-rank bound fails by arbitrarily large finite amounts for a fixed four-dimensional algebra. The adjacent presilting conjecture, Auslander--Reiten conjecture, and Tachikawa's self-orthogonal-module conjecture are not resolved by this argument: C(t) has a nonzero first self-extension, and the proof produces no additional presilting object.

The [independent audits](2026-09-11-085419-grothendieck-rank-independent-audits.md) verify the full theorem, including the strict dg model, all-integer morphisms, idempotents, and the actual quotient.

The [prior-source deduction](2026-09-11-085419-iyama-yang-rank-bound-already-follows-from-xi-zhang.md) proves that Xi--Zhang's published positive-characteristic example already entails a rank-two counterexample to the general Iyama--Yang conjecture. Their singular object is exceptional; taking the full inverse image of its thick closure gives the rank excess. This consequence is not explicitly stated in that paper, so its derivation is recorded at proved/agent rather than attributed as an exact source theorem. The general target is excluded from further selection and this checkpoint does not complete the current free goal. The new characteristic-zero selfinjective construction remains a separate proved/agent theorem. Publication novelty of that strengthening is unassessed.
