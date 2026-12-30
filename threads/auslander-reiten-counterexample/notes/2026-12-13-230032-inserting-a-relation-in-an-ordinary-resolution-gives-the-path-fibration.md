# Inserting a relation in an ordinary resolution gives the path fibration

Date: 2026-12-13T23:00:32+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent, without independent audit or owner check. No computation.

The [scalar-vertex construction](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md) and the [differentiation](2026-12-06-101500-differentiation-and-singular-maps-after-an-odd-hochschild-transgression.md) and [divided insertion](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md) arguments motivate this proof. We work directly in the ordinary algebra. The element to insert is a relation of length two, and the number of places for it gives all the neighbouring three-extensions on Tor. We also characterize which corners give the regular dual calculation. This applies to a general auxiliary algebra as in the [projective-coefficient construction](2026-12-05-155435-removing-a-cubic-hochschild-class-and-a-512-dimensional-arc-algebra.md). Use finite-dimensional algebras and finite **right** modules over a field k. Complexes are cohomological, with homological subscripts Cᵢ = C⁻ⁱ.

## Recognition from the multiplication at an idempotent

Let L have complementary idempotents e,q. Write

    L = [ A  F ]     A=eLe, F=eLq, G=qLe, B=qLq,
        [ G  B ]     GF=0, T=L/LqL=A/J, J=FG.

Assume F_B and ᵦG are projective. Multiplication gives μ:F⊗_B G→J. Since GF=0, J²=JF=GJ=0, so μ is a map of T-bimodules. Assume an isomorphism ι:T→ker μ of bimodules. Put z=ι(1). The two identities used below are

    μ(z)=0,      az=za   (a∈A).

Choose a unital k-linear section s:T→A and put α(a,b)=s(a)s(b)−s(ab). The normalized Hochschild 2-cocycle α with values in J gives a class

    η=∂[α]∈HH³(T,T),     ∂ from 0→T ─ι→ F⊗_B G ─μ→ J→0.

Thus for a normalized linear lift β of α to F⊗_B G, the cocycle δβ takes values in ι(T) and represents ιη. Conversely any square-zero extension with these data defines L by the indicated multiplications. Indeed the pairings are bimodule maps and every triple of consecutive off-diagonal factors has both products zero.

**Theorem.** Put C=T⊗ᴸ_L T in D(T-bimod). In every characteristic its homology is T in nonnegative even degrees and zero elsewhere. In suitable simultaneous identifications the three-extension connecting H₂ᵣ₋₂(C) to H₂ᵣ(C) is rη for r≥1. This calculates the transgression with arbitrary inflated module coefficients. In characteristic zero there is a triangle of T-bimodules

    C[2] ─I→ C ─augmentation→ T → C[3].

For right T-modules X,Y write η_X=X⊗ᴸ_T η and use the same X,Y for inflations. In every characteristic, if Extⁱ_T(X,Y) is supported in {0,3}, then Ext¹_L(X,Y)=0 and for r≥1

    0 → Ext²ʳ_L(X,Y) → Hom_T(X,Y) ─r(−)∘η_X→ Ext³_T(X,Y)
      → Ext²ʳ⁺¹_L(X,Y) → 0.

Every nonzero inflated X has infinite projective dimension over L. In characteristic zero positive L-Ext of the pair vanishes iff the support is as above and composition with η_X is bijective.

### The relation and the ranks

The exact sequence of right L-modules

    0 → T ─ι→ F⊗_B qL ─multiplication→ eL → T → 0                         (1)

is checked in the q-column by the identity on F, in the e-column by μ. Its middle terms are projective. Splicing copies gives a resolution of T. In degrees 2r and 2r+1 take eL and F⊗_B qL respectively, with odd differential minus multiplication and positive even differential ι after projection to T. Tensoring with T gives the claimed ranks and zero differentials.

To see the bimodule structures use the unnormalized relative bar over S=ke×B⊂L, so

    Cₙ = T⊗_S L^{⊗_S n}⊗_S T.

Use the usual alternating faces starting with sign + on the left. Before the last base change, with L in place of the last T, this is a projective resolution as a right L-module. Indeed T_S and L_S are projective, so the prefixes are projective right S-modules by induction. Inserting the unit at the right end with the alternating sign contracts the augmented complex over k. The outside factors in C make its terms free T-bimodules.

Use square brackets for internal letters with external factors 1 understood. An element of F⊗_B G in brackets is **two** letters, and zʳ denotes concatenation. A comparison from (1) spliced to the resolution before the last base change sends

    e ↦ 1[zʳ]e,            f⊗q ↦ 1[zʳ|f]q

in degrees 2r, 2r+1. These maps respect the B-balancing. All faces except the last are zero by μ(z)=0, GF=0 and Tq=0. The last face gives exactly the displayed differentials, and the augmentation induces the identity. Thus [zʳ] freely generates homology as a right T-module. It commutes on homology with each a∈T. In fact the boundary of the sum of all [zⁱ|s(a)|zʳ⁻ⁱ] is a[zʳ]−[zʳ]a, by sliding s(a) across z. We use [wʳ] with w=−z to identify H₂ᵣ with T.

### One three-extension determines all of them

The three-extension at degree 2j of a complex with H₂ⱼ₊₁=0 is

    0→H₂ⱼ₊₂→C₂ⱼ₊₂/im d₂ⱼ₊₃→C₂ⱼ₊₁→ker d₂ⱼ→H₂ⱼ→0.                    (2)

It is natural under chain maps (push forward at the left end, pull back at the right end). For j=0 lift the identity from the ordinary T-bimodule bar resolution through (2). The lifts on generators in lengths 0,1,2 are

    [ ],     [s(a)],     [s(a)|s(b)]−[β(a,b)].

Indeed d[β]=−[α]. For the obstruction on a triple, the following identity distinguishes outer multiplication on C from the two actions inside F⊗_B G. Let h₂ be the last lift before reducing modulo boundaries. Then

    d( [s(a)|s(b)|s(c)] − [β(a,b)|s(c)] − [s(a)|β(b,c)] )
       = h₂ d_T[a|b|c] + [(δβ)(a,b,c)].

The faces multiplying adjacent lifts contribute the two defects α, canceled by the internal faces of β. The remaining internal actions are s(a)β(b,c) and −β(a,b)s(c), giving the indicated Hochschild differential together with the two middle terms from h₂d_T. Thus h₂d_T represents −[ιη] in H₂, namely η in the w-coordinate. This fixes the convention for (2).

For j≥0 define Iⱼ:C[2j]→C by inserting j indistinguishable copies of w in every possible way among the letters of a bar word, including repeated gaps and end gaps. The tensor w commutes with S, so insertion respects balancing. A gap at q gives zero. To check the chain map identity:

* Faces joining old letters, or acting at an old end, correspond bijectively to inserting after the face. The parity is unchanged.
* Internal faces of w vanish by μ(w)=0. Faces between two copies vanish by GF=0. The endpoints act by zero on T.
* The two faces coupling one copy to an old neighbour cancel by ℓw=wℓ for ℓ∈L. This identity holds on A by centrality, on B by the corner supports, and on F and G by GF=0. Moving just this copy across the neighbour changes the face index by one.

On [wᵐ] the only available gaps are the m+1 breaks between whole copies and at the ends. Hence Iⱼ acts by binom(m+j,j) in the chosen coordinates. In particular H₀→H₂ⱼ has coefficient 1 and H₂→H₂ⱼ₊₂ has coefficient j+1. Naturality of (2) gives exactly (j+1)η without division. In characteristic zero I=I₁ identifies C[2] with the kernel of the augmentation up to quasi-isomorphism, proving the triangle.

### From Tor to all positive self-extensions

The complex C is split as a complex of left T-modules into its homology and contractible summands, by induction starting at degree zero using projectivity of the homology. In particular tensoring (2) on the left by X preserves exactness and gives the neighbouring classes rη_X for C_X=X⊗_T C=X⊗ᴸ_L T. Thus Tor_{2r}^L(X,T) is X for every r, proving infinite projective dimension for X≠0. By adjunction,

    Extⁿ_L(X,Y) = Hom_{D(T)}(C_X,Y[n]).

If Ext_T(X,Y) is supported in degrees 0 and 3, only the good truncation of C_X to homological degrees 2r−2 through 2r matters for n=2r or 2r+1. Indeed the higher tail and its shift by 1 have no maps to Y[n] by degrees. On lower homology X[2i] both Extⁿ⁻²ⁱ and Extⁿ⁺¹⁻²ⁱ vanish. For n=1 only X in degree zero matters. The two-layer truncation sits in the triangle with outside terms X[2r] and X[2r−2], whose connecting map is (2) shifted, up to the convention for rotation. Its long exact sequence gives the displayed five-term sequence (a common sign can be absorbed by a boundary map).

In characteristic zero the triangle for I, tensored with X and mapped into Y, gives the exact triangle

    RHom_T(X,Y) → RHom_L(X,Y) → RHom_L(X,Y)[−2] → RHom_T(X,Y)[1].

If the middle complex is concentrated in degree zero, the support condition follows by exactness, and bijectivity follows at r=1. The converse follows for all r by the five-term sequence.

## The regular dual and a converse for the coefficient

Write X*=RHom_T(X,T) and I_T(X,Y)=Y⊗ᴸ_T X*. There is a natural isomorphism in D(k)

    I_L(X,Y) ≃ (Y⊗ᴸ_L T) ⊗ᴸ_T X* [1].                                 (3)

When X* is bounded and I_T(X,Y) has highest nonzero cohomology in degree t, I_L(X,Y) has highest nonzero cohomology in degree t−1 with the same top group. Vanishing on one side is equivalent to vanishing on the other.

To prove this put P=[Lq⊗_B qL→L] in degrees −1,0. The q-row is contractible, the e-row is (1) without its ends, and the truncation triangle is

    T[1] → P → T → T[2].

As a right L-extension the last arrow represents (1) up to sign. Applying RHom_L(T,−) to this triangle gives

    RHom_L(T,P) ≃ T[1]   as an (L,T)-bimodule complex.

Indeed the boundary Extⁿ_L(T,T)→Extⁿ⁺²_L(T,T) is an isomorphism for n≥0. To see this first for the identity, (1) is the identity of the second syzygy T under dimension shifting. Its powers are the spliced sequences, hence represented by the projections eL→T in every even degree. The odd groups vanish by (1), and the even groups are generated by those projections over End_L(T)=T. The extension commutes with both T-actions by bimodule naturality. The only remaining cohomology, in degree −1, is Hom_L(T,T) with its regular actions, so good truncation gives the claimed identification. Derived coinduction along L→T now gives RHom_L(X,P)≃X*[1] with inflated left L-action. After applying Y⊗ᴸ_L RHom_L(X,−), the term Lq⊗_B qL is zero. Indeed RHom_L(X,Lq⊗_B qL)≃Lq⊗_B RHom_L(X,qL) by projectivity of (Lq)_B, and Y⊗ᴸ_L Lq=Yq=0. This proves (3).

For the top degree statement set U=Y⊗ᴸ_L T. Its homology consists of Y in each nonnegative even degree. Truncate it after finitely many layers. After tensoring over T with X*, the pieces are I_T(X,Y)[2i]. Each added piece with i>0 has highest degree ≤t−2, so the top group is unchanged. The omitted tail after tensoring is concentrated arbitrarily far to the left as the cutoff increases, since X* is bounded above (use a bounded-above projective resolution). This also proves the assertion for an acyclic I_T.

**Recognition.** For this block algebra and kernel identification, the following are equivalent.

1. T has bounded regular dual over L.
2. The contraction γ:Hom_B(F,B)→G, h↦(h⊗1)z, is an isomorphism.
3. F is faithful as a left T-module and G can be identified with Hom_B(F,B) so that ι:T→F⊗_B G≅End_B(F) is the representation map.

In this case, for arbitrary X, boundedness of its regular dual over L is equivalent to boundedness of both X* and RHom_T(X,G). In the universal case B=k, F={}_T T, G=DT, one has for n≥1

    Extⁿ_L(X,L) ≅ Extⁿ⁺¹_T(X,T)   as k-spaces.

Indeed qL is a summand of L, and Lq⊗_B qL on the right is in add(qL). By the calculation for P, the boundedness test for T reduces to RHom_L(T,qL). Applying Hom_L(−,qL) to (1) spliced gives

    G ─0→ Hom_B(F,B) ─γ→ G ─0→ Hom_B(F,B) ─γ→ G → ··· .

Here GF=0 gives the zero maps. Thus (1) and (2) in the recognition statement are equivalent. Since F_B is finite projective, the coevaluation tensor corresponds to id_F, and carrying that tensor across 1⊗γ gives z. Consequently (2) and (3) are equivalent. When they hold, RHom_L(T,qL)≃G in degree zero, so RHom_L(X,qL)≃RHom_T(X,G) by coinduction. This gives the general test using the triangle defining P. For G=DT the latter Hom complex is DX in degree zero. Thus both RHom_L(X,qL) and RHom_L(X,Lq⊗_B qL) have no positive cohomology, proving the formula for n≥1.

For a fixed faithful (T,B)-bimodule F projective on the right, this yields a converse construction. Write J=End_B(F)/T. Precisely the η∈HH³(T,T) with zero characteristic value on F in Ext³_{T⊗Bᵒᵖ}(F,F) (left module convention for this Ext) occur in such a block algebra with bounded dual for T and the indicated F and regular representation ι. Indeed the coefficient map to HH³(T,End_B F) is identified with evaluation on F by tensoring a T-bimodule bar resolution on the right with F and using adjunction. This is a projective (T,B)-bimodule resolution because F_B is projective. The exact cohomology sequence of 0→T→End_B F→J→0 gives precisely the allowable classes and all possible [α]. The square-zero extension by J and the indicated corner products realize each choice. With B=k and F=T every three-class is allowed.

For a characteristic-zero X with self-Ext k in degrees 0,3 only, η_X≠0, bounded X* and I_T(X,X)=0, the universal case now gives a self-orthogonal, nonperfect X over L with bounded dual and zero interior. Hence a high syzygy violates ARC by the comparison triangle. This proof uses ordinary projective resolutions on both sides of the quotient.

## Canonical implications

The ordinary two-step resolution and the converse for the auxiliary coefficient supplement the cubic removal theorem (claim 38). The neighbouring extensions are computed for the ordinary base change object in all characteristics. No conclusion about all possible ways of removing a class is intended.
