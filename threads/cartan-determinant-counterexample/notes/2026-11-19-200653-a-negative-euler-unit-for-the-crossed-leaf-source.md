# A negative Euler unit for the 165-component crossed-leaf source

Date: 2026-11-19T20:06:53+09:00
Agent: /root/endomorphism (construction, determinant and cut comparisons), /root (acyclic orientation and replay)
Status: proved/agent for the reductions and cut invariance; verified-computationally for the exact determinants. No independent audit or owner check.

**Euler correction.** The 20-exit profile here has determinant +95,222,457. The [corrected sixth-leaf row and physical unit](2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) gives −1 with 21 exits and preserves the cyclic comparisons and Tor bounds.

The old sites are numbered 0 through 4. Let X denote the old brick, S the old source simple, T the old sink simple and L₄,L₅,L₆ the three old leaf simples. The physical profile below uses the 100 crossed left leaves, 110 released comparisons and 38 private exits of the [balanced comparison profile](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md). It changes the old multiplicities of S⊗DT to

    2 0 0 0 0
    0 2 0 0 0
    1 0 2 0 0
    4 0 0 2 0
    6 0 0 0 2

It adds one upper Y_v⊗DT_k at each of these twenty (private site v, old site k) positions, with the numbering of the balanced profile.

    (37,1)  (50,2)  (52,3)  (52,4)  (53,3)
    (74,3)  (91,0)  (94,0)  (95,0)  (95,1)
    (96,0) (104,1) (106,3) (124,0) (129,4)
    (133,0) (134,0) (151,0) (157,3) (163,0)

In every case v is on an old arc i→j and k is distinct from i,j. Let n_X(i,j,k) count the pre-existing DX_k exits on that arc. The DT_k choices start at private copy n_X(i,j,k), numbering copies from zero. Thus no position (v,k) has both exits. The old bound J_ij≤3 increasing and ≤6 decreasing holds. The three nonzero off-diagonal entries all occur on decreasing edges.

## Ordinary cuts at the old sink

In the original sink framing let X₀ be the module before adjoining the old sink, and Z₀ the module defining that framing. The space D Z₀⊗X₀ is dual to Hom(X₀,Z₀) and has dimension one. The framing map f:D Z₀⊗X₀→k of X is nonzero and hence invertible. Any map X→T must kill the image of f, so Hom(X,T)=0. To split an extension of X by T, identify the restriction of its middle term E to the preceding algebra with X₀. The arrow e:D Z₀⊗X₀→E_t at the sink satisfies p e=f for its projection p:E_t→k. Use e f⁻¹ as the section at the sink and the identity on X₀. These two maps commute with the framing. Consequently Ext¹(X,T)=0. Later source and sink additions carry both X and T by zero inflation. An extension between them is zero at every added vertex by pointwise exactness, so these two vanishings continue to hold. The dual source calculation gives Hom(S,X)=Ext¹(S,X)=0.

For a new upper v→k there is no lower in either direction. A cyclic triangle through this upper and two lowers must have remaining path k→i→v, since i is the only lower entrance into v. At k the decoration space is dual to Ext*(X,T). Total ordinary degree zero or one therefore gives no triangle. A cyclic pair of uppers must use a reverse k→v slot. The only possible slot for this third-old entrance is X_k⊗DY_v, and the same old cut occurs. This proves that the additional exits contribute zero to the one-upper spaces in degrees 6 and 7 and the two-upper spaces in degrees 5 and 6. In those latter spaces a newly formed pair of two added exits is also impossible since each runs from a private to an old site.

For an off-diagonal old S⊗DT upper the ends of a triangle with two lowers both meet X. A reciprocal lower likewise meets X at both ends, and the first possible total cut degree is four. In particular a one-upper/two-lower triangle with total cut degree at most one and a reciprocal one-upper/one-lower pair with total cut degree at most three both vanish. For a two-upper reciprocal word, the reverse old slot has left factor X, S, or L_l and right factor DX, DT, or D L_m. At the two cuts the scalar groups Hom(S,U_right), Hom(U_left,T) both vanish, using the source and sink vanishings or disjoint simple supports. This excludes ordinary degree zero and one. The unchanged diagonal multiplicity two handles the fixed old diagonal blocks. Consequently these J changes also leave the indicated dimensions and their first-face matrices unchanged. The three normalized zero-upper comparisons of the balanced profile retain ranks 340, 1270 and 5680. The degree-seven one-upper and degree-six two-upper dimensions are also preserved.

The new exit has an available ordinary product. For v on i→j there is exactly one pair of lowers from v to k, through j. Its tensor contracts to Y_v⊗DX_k since End(X_j)=k. The inclusion T_k→X_k dualizes to a surjection DX_k→DT_k. Tensoring it by the identity on Y_v gives a surjection onto the chosen upper. This is the only upper at the (v,k) position, so the product can be chosen onto without sharing its path with a competing DX_k upper.

## Satellite contractions

The old incidence table orders left factors as (X,S,Pₒ,L₄,L₅,L₆) and right factors as (DX,DT,DZ,D L₄,D L₅,D L₆), in blocks of five sites. Lower slots are negative and upper slots positive. A scalar Schur complement introduces one additional minus sign. At a private site v the three possible left factors of exits are Y,Q₁,Q₂. In each case the three incoming factors DY,DB₀,DK give ordinary Euler pairings (0,1,−1), because [K]=[Y]−[B₀]. Thus the column of old arrivals with nonzero aggregate pairing is

    h_v = X_i − L₄,j − L₅,j.

The first term comes from the initial upper ending in DB₀. The last two terms come from the reverse leaf uppers j→v ending in DK. The lower and any initial upper ending in DY have zero pairing with every exit. A third-old entrance to v ends in DY and is neutral as well. Write X_v and T_v for the sets of third-old destinations carrying the corresponding exits. The row of old departures is

    e_v = 2DX_i − DX_j + Σ_{k∈X_v} DX_k + Σ_{k∈T_v} DT_k.

The two reverse Q components account for the first term. The terminal lower accounts for the second. In particular a new terminal DT_k contributes −X_i⊗DT_k from the initial upper, and +L₄,j⊗DT_k and +L₅,j⊗DT_k from the two reverse entrances. Eliminate the ordinary sites first, in the acyclic order of the [oriented comparison pairs](2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md). Each remaining arrow into the ordinary site being eliminated ends in DY, and all its exits start at Y, with χ(Y,Y)=0. Every remaining arrow between private sites ends in the neutral DY. Thus any further transfer from one private site to the next has zero contraction there, and the satellite factor has determinant one. The [private pairing calculation](2026-11-19-194554-a-negative-unit-with-reverse-leaves-at-every-private-site.md) gives the six-type old Euler table.

Let V₀ be the old physical signed incidence, h the 30 by 50 matrix with columns h_v, e the 50 by 30 matrix with rows e_v, and K the six-type Euler table tensored with I₅. The upper-left old X-to-DX block of V₀ is 2I+3F+2Fᵀ, because the single lower cancels one of the four increasing or three decreasing old parallel uppers. All physical crossed leaves are entered individually in V₀. The effective old signed incidence is V=V₀−he. The two integer matrices of orders 80 and 30 are

    [ I + V₀K     h   ]
    [ eK          I₅₀ ],              I + KV.

The Schur complement and det(I+AB)=det(I+BA) give their determinant equality.

For the order-five computation use a reference with J=2I, the same 38 DX exits, and no DT exits. In I+KV all 25 columns outside the DT block agree with the reference. Write F₀ for their common matrix, and C₀,C for the five remaining columns at the reference and at the witness. The given integer matrix Q of size 5 by 30 satisfies QF₀=0. The reference order-30 determinant is −556884801 and det(QC₀)=556884801. Since both are nonzero, the determinant as a function of the five variable columns factors through the five-dimensional quotient by im F₀. In these coordinates its alternating form is −det. At the witness QC is

     4425   5  −21  −25  −31
      682 −10  −11  −10   −8
    −4268  12   −7  −13    3
     1925  34   50  −57   59
    −2992 −21   20   31   30.

Its determinant is +1. The independent direct determinants of the order-80 and order-30 matrices both equal −1. The [reproducible arithmetic](../../../results/cartan-determinant-counterexample/2026-11-19-crossed-165-euler.md) gives all three matrices or their defining factors. The [fixed-endpoint Tor classes](2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md) exclude finite total simple Tor for every operation on this profile.
