# From word substitutions to orthogonal copies of a space of local systems

Date: 2026-12-16T16:57:56+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The circle in the [integral comparison](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md) can be replaced by a presentation complex. Use one rational matrix per letter of a positive substitution. Pull back each matrix by the power map of the corresponding word length, and on the other side compose the matrices in the word. There is one copy of the cotangent data per nonzero residue class modulo that length. A suitable distribution of these copies gives orthogonality of the different length marks, **even with arbitrary local coefficients**. What remains at equal lengths is the space specified by the words.

## 1. The topological input and the result

Let I be a nonempty finite alphabet, τ a permutation consisting of one cycle and o a distinguished letter. Use positive words written in the order of matrix multiplication, with rightmost letter applied first. Require

    w_i = a_{τ(i)} u_i,          d_i=|w_i| ≥ 2,
    total occurrences of a_j in the u_i = d_j−1.                           (1)

Let ε be 0 or 1. Define X by a single vertex, loops a_i and h, and one disk per equality

    h_i a_i = w_i h_i^ε,        h_o=h,       h_i=1 for i≠o.                 (2)

Let Y be obtained by attaching a disk along h. Cancelling that disk and its edge leaves the presentation a_i=w_i. We use actual complexes, with no assumption that their universal covers are contractible. A local system is a module over the fundamental group, with its fibre written at the unique vertex.

**Theorem.** There are two finite free ordinary ℤ-algebras Γ and A, directed on three layers and of global dimension at most two over fields, with A a quotient of Γ by one relation. They have exact families M_n of modules parametrized by local systems on X and Y respectively, for every n≥0. Restriction of scalars from A to Γ agrees with restricting the local systems. Over any commutative ring take finite projective fibres. Let L=Hom(U,V) with the conjugation action, and use cohomological grading.

* On Γ the derived maps M_x(U)→M_y(V) vanish for x≠y. For x=y they are naturally the cellular cochains of X with coefficients L, up to quasi-isomorphism.
* On A, the same statements hold with Y in place of X and **one copy of L in degree two** at unequal weights. The map at equality from pinned to common cochains is restriction along X→Y.
* At fixed ranks, the ordinary representations in the chart of §2 which are finite sums of these weighted local systems form an open and closed substack over ℤ, including infinitesimal structure. Where X is aspherical the common family also gives a fully faithful functor on derived categories of group modules with bounded finite-dimensional cohomology over a field, separately at each weight.

For a single letter and ε=1 this gives the mapping torus of the degree d map of the circle, including the original case d=2. Pinning gives the complex with one circle and a disk of degree d−1. For ε=0 the common space itself retracts up to homotopy to the circle. The two choices give the same pinned space. In greater rank ε=0 will give knot complements.

## 2. The diagrams

Use a root space E, state spaces B_i and gates W_i=(r_i,b_i;c_i,D_i) on E⊕B_i. We use D_i for the state block here. For each i take d_i−1 copies of the [moment data](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#1-the-two-spaces-and-two-maps). Suppressing i, label them t=1,…,d−1 and impose

    [D,P_t]=Z_t b−c m_t,          V_t=Z_t r+P_t c,        l_t=r m_t+bP_t.

The last two definitions are abbreviations. The first system R_i acts on E⊕B_i^{d_i}. For input e,s₁,…,s_d put

    e' = e + Σ m_t s_t,
    R_i(e,s₁,…,s_d) = ( r e'+b s_d−Σ l_t s_t, c e'+D s_d, s₁,…,s_{d−1} ).

Its transfer at zero covector is H_i(z^{d_i}), with H_i(z)=r_i+z b_i(1−zD_i)⁻¹c_i. The nonzero residues in the powers of z use the other d_i−1 copies, just as in the [odd part of doubling](2026-12-16-163321-the-odd-part-of-doubling-is-the-poisson-tensor-on-a-space-of-monopoles.md#4-pullback-followed-by-one-odd-correction).

For the second system C_i use a separate state for every occurrence in w_i and compose from right to left. The leftmost occurrence uses W_{τ(i)}. Match the occurrences in the u_i bijectively with the copies of the moment data of their respective letters, possible by (1). For such an occurrence use the modified gate

    W(t) = ( r κ_t       b+r m_t D ),           κ_t=1+m_t c,
           ( c κ_t+V_t   D+c m_t D )

as in the [bundle extension](2026-12-16-163917-pasting-two-grassmannian-maps-and-the-remaining-frame-in-the-cascade.md#2-a-bundle-construction-of-the-second-factor). At zero covectors this gives the product w_i(H).

Use a root loop g and for each i a state matrix J_i from the states of R_i to those of C_i. Set g_o=g, g_i=1 at all other letters. Impose

    (g_i ⊕ J_i) R_i = C_i (g_i^ε ⊕ J_i).                                   (3)

The pinned version adds g=1. The open chart requires W_i, W(t), g and J_i invertible. It contains the following marks.

For a local system U take E=U and B_i=U^n. Let a_i act by X_i and h by H. Use g=H and the delay of length n with amplitude X_i as W_i. For n>0 the input e goes to the first state as X_i e, states advance one step and the last state gives the output. At length zero take W_i=X_i. Put every covector equal to zero. The two sides have d_i n states, in interleaved and consecutive orders. Put the product amplitude of the second delay at its input by multiplying each state by the product of all subsequent gates' amplitudes. In these frames J_i is g_i on every position. The only possible residual in (3) is (2) at the input. This description also specifies a trial point when the operators are arbitrary units before imposing (2).

For an ordinary finite presentation first replace the entries of every product by a quadratic presentation, adjoining a letter and its defining equality for successive subproducts until every equality has length at most two. Use the same auxiliary definitions for both versions. Make three layers of all vertex types with links and copies of all letters between adjacent layers. Impose the commutations with links and impose each equality from layer zero to layer two by padding with links. At a mark links are identities. One can invert links on an open and consolidate back to the given diagram. The independence needed for this presentation is proved below. Alternatively the [directed dg version](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#4-finite-diagrams-for-matrix-equations) with a free relation cell for each equality has exactly the same calculation on these objects.

## 3. Cancelling the nonconstant terms

First use the formal three-term complex of vertex variations, arrow variations and relation variations. It computes the derived maps by §4. Work from a mark of length x with operators X_i,H to a mark of length y with operators Y_i,K. All slots in the following reduced description are copies of L. Put s=x+y. Link and auxiliary slots eliminate by their defining equations. The remaining complex has

    degree 0     root change u,
    degree 1     gate polynomials A_i of degree ≤s,
                 d_i−1 moment variations with s slots each for letter i,
                 root variation T=δg,
    degree 2     one polynomial of degree ≤d_i s per letter.

The pinned complex has an extra degree-two copy receiving T. Indeed eliminate state changes by taking transfer variations at each delay. The moment rows split by the nilpotence of the shift, leaving s slots. Eliminate the variations of J_i by taking transfers on the d_i n delays, at the source and target lengths respectively. These are precisely the [rectangular eliminations](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#2-the-rectangular-complex). They use one system at a time and are independent of the words. The changes of frames act by units.

For detail set B_x(z)=(1,z,…,z^{x−1})ᵗ and L_y(z)=(z^{y−1},…,1), using empty arrays at zero. In the following formulas m_t,l_t,V_t refer to the variations, with rectangular matrix entries. The variation of R_i is

    A_i(z^{d_i}) + Σ z^t (z^{d_i y} Y_i m_t−l_t) B_x(z^{d_i}) X_i.

Indeed state t reads the input with delay t and the subsequent visits to the same register are d_i steps apart. The variation of an occurrence of letter j is A_j(z) plus, if modified,

    z^y Y_j m_t B_x(z) X_j + z L_y(z) V_t.

Multiply on the left by the target factors z^y Y_l at all subsequent gates and on the right by the source factors z^x X_l at all previous ones. This is just the differential of the cascade. The differential of (3) multiplies the R_i variation on the left by K_i and subtracts the C_i variation times H_i^ε on the right. Here K_i,H_i denote the two loop values at i, equal to identity away from o. Add at o the terms

    z^{d_o x} T X_o − ε z^{d_o y} w_o(Y) T.

The root change gives A_i=z^x u X_i−z^y Y_i u and T=uH−K u.

Suppose first x,y>0. For each i remove the end bands of degrees

    0,…,d_i−1,        d_i s−d_i+1,…,d_i s.

The extreme two rows pivot on the constant and top coefficients of A_i by the R_i formula. For each t the other two rows, at t and d_i(s−1)+t, pivot on the first l_t entry and the last m_t entry by units. These are independent by [cotangent insertion](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#3-insertion-as-extension-by-zero-on-two-normal-directions). Here is why the cascade leaves these pivots triangular. In a word of length d, an occurrence with j previous gates gives a gate term between degrees

    (d−1−j)y+jx       and       (d−1−j)y+jx+s.

It can reach only the innermost band positions and then only from an extreme gate coefficient. A modified occurrence has j≤d−2. Its m term begins at (d−j)y+jx and ends x−1 degrees later. Its V term begins at (d−1−j)y+jx+1 and ends y−1 degrees later. Both avoid the bands. So do the loop variations. After setting the pivot inputs to zero the whole preceding complex for x−1,y−1 is left. On it A_i=z A_i^old, m_t=(m_t^old,0), l_t=(0,l_t^old), V_t=(V_t^old,0), and the outputs are multiplied by z^{d_i}. These identities follow either from the formulas or the insertion of one delay at each letter.

At x=0<y use the coefficient of degree zero of all equations. Write a_i=A_i(0) X_i⁻¹. At i≠o the equations, up to right units, give a_i−a_{τ(i)}, by (2). The root gauge sets one a_i equal to zero. Since τ is a single cycle, the other r−1 rows now solve the remaining entries, where r=|I|. The row at o solves for T by its invertible coefficient X_o. In degrees 1,…,y solve the gate coefficients in increasing order. Indeed the R_i contribution comes from a smaller index, while the leftmost occurrence in each word gives A_{τ(i)} times an invertible constant. The other occurrences begin at y or later, with only already solved constants at y. Finally the V variations are free, since the source state is empty and V_t=Z_t X_j at letter j. In a word of length d they give disjoint intervals

    (d−1−j)y+1,…,(d−j)y,            0≤j≤d−2,

up to units, covering precisely the remaining rows.

At y=0<x begin with the highest coefficient d_i x and put a_i=[z^x]A_i · X_i⁻¹. The identical cyclic calculation works, including the gauge and T. Solve the next x coefficients in descending order, again using the leftmost occurrences. Indeed the row d_i x−l for 1≤l≤x receives from R_i only an already solved higher coefficient if d_i divides l. In C_i it receives the coefficient at x−l from the leftmost occurrence, and at the last step possibly known extreme coefficients from earlier gates. Now l_t=Y_j m_t, so the R_i correction vanishes. The independent m_t in the modified occurrences give the disjoint remaining intervals jx,…,(j+1)x−1. This proves acyclicity in both orders.

At x=y=0 the calculation is literally infinitesimal changes of the holonomies in (2) modulo conjugation, with the residuals of the equations. Dividing each variation on the right by the corresponding source holonomy, and each residual by the common source word, identifies this with cellular cochains of X with coefficients L. Each word gives the sum of edge variations transported by the preceding factors, the usual cellular boundary of a lifted disk. Pinning adds just the h disk. At all equal lengths the inclusion of this complex puts z^n on the variations and z^{d_i n} on the residuals for i. It is a quasi-isomorphism by the band calculation. At unequal lengths the added pin slot survives alone.

## 4. The finite algebras and the stack of weighted objects

There is no linear dependence among the common relation rows over any field. After padding, link commutations just identify the two copies of a padded letter, leaving a free quotient. For the other rows, a dependence would differentiate to one at the rectangular pair of trivial systems of lengths 1 and 2. At this pair all vertex dimensions are positive and the common differential onto the relation slots is surjective by §3, including all auxiliary definitions. The additional pin is independent as well. In the consolidated presentation set all primary variables to zero and every auxiliary variable to its definition. The common equations hold, including (3) since the output root rows and J_i then vanish, while g−1 does not. Thus the relation span is primitive over ℤ. The length-two relative bar resolution on three layers cancels to the stated complex by [the three-layer argument](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#1-the-functors). This proves the algebra and cochain statements, also for vertexwise projectives over commutative rings. If X is aspherical the cochains compute group Ext, and the identification is the one induced by the exact functor. Indeed the constructions are natural also on arbitrary group modules over a field, and agree on Hom. Universality of Ext in the second variable gives the result in all degrees, hence the derived assertion by truncations.

Here are details of the open and closed assertion. For each letter impose vanishing of the cotangent letters, nilpotence of D_i bounded by the state rank, and pairwise zero products of distinct coefficients of the polynomial H_i. As in [the single-letter reconstruction](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#4-recognition-over-rings), the sum of the coefficients at each letter is a unit and dividing the coefficients on the right by that sum gives orthogonal projectors for the weights. Impose equality of these projector lists across letters, padded by zeros, and commutation with g. These are closed conditions since the sums are already units on the preceding closed subscheme. The same reconstruction supplies the prescribed bases and amplitudes on all weights, with (2) forced by (3). Uniqueness of each J_i follows by reachability. The reconstruction and the splitting are functorial on maps.

For openness apply the [small extension argument](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#5-why-the-closed-equations-also-give-an-open). In a small Artin extension take trial lifts of all holonomies on each weight. Their sole defects are the residuals of (2) and the pin if present, in precisely the equal-weight cochain inclusions of §3. These inclusions are injective on H². Existence of a lift in the full diagram therefore lets us correct the holonomies. Differences from the given lift in H¹ come from the same inclusions, since unequal weights have zero H¹ also after pinning. After correcting by those differences only vertex changes remain. Thus every lift of a point satisfying the closed conditions satisfies them. Applying this to all maximal ideal quotients of the finite type chart with bases and using Krull intersection proves openness. No smoothness of the local system representations is needed.
