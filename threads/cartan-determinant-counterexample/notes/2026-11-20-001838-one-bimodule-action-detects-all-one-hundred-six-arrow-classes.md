# A simultaneous repair of the one hundred six-arrow necklaces

Date: 2026-11-20T00:18:38+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Use the five-site monomial ordinary algebra B, the normalized relative cyclic bar over the vertex algebra, and the sign and color conventions of the [original six-arrow calculation](2026-11-20-001200-six-arrow-cyclic-classes-lift-through-all-semisimple-two-degree-extensions.md). Changing the coefficient dimensions allows all one hundred primitive degree-three classes of expanded length six to be obstructed, together with twenty independent old degree-three classes of length five. The resulting two-stage algebra still has vanishing reduced cyclic homology in degrees zero, one and two.

At each vertex x take the following multiplicities in K, specified by the offset of the terminal vertex from x. The table uses only the copies needed for the construction.

| Offset | 0 | +1 | −1 | +2 | −2 |
|---|---:|---:|---:|---:|---:|
| Copies | 12 | 13 | 1 | 4 | 0 |

One may add arbitrary passive copies at offsets ±2 without changing the comparisons here. All sums of vertices are modulo five. The signed determinant of this new table is not prescribed.

## The common pair of coefficient generators

Use the dual cobar notation in which x_a=a denotes the degree-one arrow letter and y_ab is present for each legal two-arrow path, with differential d y_ab=ab. If ab,bc are legal, put h_abc=y_ab c+a y_bc; then d h_abc=0. For an open physical word ABCDEF with AB,BC,DE,EF legal, introduce a pair of degree-two coefficient generators U,S. Start both at the initial vertex of A; end U at the end of D and S at the end of E. Put

    dU=h_ABC D,       dS=U E−h_ABC y_DE.

The action part is the one right radical action along E from the primal U coordinate into its S coordinate. Both differentials square to zero. An individual pair supports as many tests as there are allowed physical F specified below. For each such F the degree-three cyclic expression S F−U y_EF is closed under the ordinary coefficient differential, and its full differential is

    d(S F−U y_EF)=−h_ABC h_DEF.

The four terms place one dimer at AB or BC and one at DE or EF. They are a nonzero cycle on the square joining these two pairs in the legal-bond independence complex. If the only legal bonds are AB,BC,DE,EF, that square is the entire complex. If CD is legal as well and FA is forbidden, the edge {BC,DE} is in no two-simplex, so the same four-term cycle remains nonzero. Via the [one-coefficient cyclic comparison](2026-11-20-001200-the-sharp-rank-of-nonsemisimple-readings-at-fixed-pentagon-dimensions.md), either reading is nonzero on the associated old one-dimensional matching H¹. All words specified below have primitive physical sign orbits, so passing to signed cyclic words identifies none of the four distinct coordinates.

## Eight diagonal pairs per old site read the eighty words with two forbidden bonds

For each vertex x use the sign sequence

    A B C D E F = + − − + + −

starting at x. Denote colors by 0 and 1. Independently choose a,b,d∈{0,1} and set

    (col A,col B,col C,col D,col E)=(a,b,1−b,d,1−d).

For each of these eight choices take its own U_(x,x) and S_(x,x+1), with the common differentials above. Take both colors on F. The bonds AB and EF are +−, BC and DE join opposite colors of equal sign, and CD and FA are −+. This exhausts the sixteen such necklaces per x. The +−− beginning is unique in the sign orbit; the uncontracted physical vertices and colors therefore distinguish all eighty tested words over the five sites.

The very same eight U's also receive eight independent diagonal readings in degree one. Rotate the first four arrows to DABC with signs ++−−. Its positive colors d,a are arbitrary, and its two negative colors b,1−b are different. The ordinary degree-two class [D|AB|C] is the isolated middle dimer of this four-arrow word. Its evaluation on dU=h_ABC D contains just the y_AB C D term, with unit coefficient. The original positive start of D is x−1. Hence, as x varies, these U's cover all forty diagonal readings whose two negative colors differ, each on its own physical four-arrow word.

## Four offset-two pairs per site read the twenty words with one forbidden bond

At each x use ABCDEF with signs +++--- and colors

    (a,1−a,a,d,1−d,d),       a,d∈{0,1}.

For these four choices use a different U_(x,x+2) and S_(x,x+1) in each case. Here E is a negative step. Exactly one color on F makes EF legal, namely d, as displayed. These are all four old classes at x and all twenty over the five sites. Their sign pattern distinguishes them from the eighty words above. There are five consecutive legal bonds, including CD. The common four-term cyclic expression is nonzero as proved above.

For a given pair U,S in this family, let F' have the opposite color from F on the same closing arrow. Then EF' is illegal. The alternative primitive reciprocal trace [S|F'] is an actual boundary, because [U|E|F'] has only the action face [S|F']. The left action on U vanishes. Thus this S supplies one independent degree-two target, exactly matching its one new six-arrow test.

## Complete the lower comparisons

Add four diagonal generators at each site j for the old cyclic word WXYZ of signs ++−− starting at j, when W and X have different colors and Y,Z have equal colors. These are the remaining four old degree-two words per start. The corresponding differential h_WXY Z has value one, up to sign, on [W|XY|Z]. Together with the forty reused diagonal generators this gives sixty separate readings on the sixty-dimensional HC₂(B,E), whose ordinary calculation is in the [five-site note](2026-11-20-001200-three-vanishing-reduced-cyclic-groups-on-five-old-sites.md).

Finally add one further coefficient generator P_(s,s−ε) for each s and each sign ε=±1, with no radical actions. Its ternary differential uses four consecutive arrows of sign ε from s; take the sum over m∈{0,1} of h_abc d for colors (m,1−m,m,m). This is the homogeneous length-four prescription of the five-site note. Its two reciprocal primitive arrows detect the old length-five necklaces of colors (m,1−m,m,m,m). The unique minority fixes the start and the color. This supplies twenty independent target readings. The corresponding cyclic functionals have pure expanded differential of length five. For the earlier S readings the tested differentials have pure length six. Thus neither system can cancel a reading in the other. All additional coefficient differentials, if any, are zero. Each nonzero radical action has one of the S copies as image, and all radical actions out of S vanish, so rad²(Bᵉ)K=0. In particular the prescribed formulas define one simultaneous two-stage algebra.

## Dimensions and consequences

Let L be the kernel of the cyclic projection to B. The degree-one one-K homology consists exactly of the diagonal singleton traces of the twelve diagonal generators per vertex. None can be removed by an endpoint action, since all nonzero K action images in the construction are adjacent off-diagonal S's. Thus dim H₁(L)=60.

In degree two, modulo boundaries, every target is a combination of primitive-arrow reciprocal traces: replacing [k,uv] by the two outer action terms follows by differentiating [k,u,v]. Only the adjacent S and P copies can contribute. At each site the first eight S give at most 16 targets, the next four S give at most four by the forbidden-color boundary, and the two further P give at most four. Therefore dim H₂(L)≤5(16+4+4)=120. The hundred distinguished six-word readings together with the twenty length-five readings prove dim H₂(L)≥120 and that the connecting map is onto. Their cobar tests have old differentials supported on mutually distinct old necklaces. Consequently these 120 old classes do not lift, even in combination with each other. Any ordinary lifts with additional components must also vanish in their individual tested coordinates.

The old HC₀(B,E) and HC₁(B,E) vanish. The map HC₂(B,E)→H₁(L) is an isomorphism by the sixty diagonal readings, and HC₃(B,E)→H₂(L) is onto by the one hundred twenty readings. Exactness gives HC₀=HC₁=HC₂=0 relative to the vertices in the repaired model. Thus the entire primitive six-arrow sector is removed from the image in old HC₃ without producing cyclic homology through degree two. The computation leaves the other degree-three sectors and finite simple Tor open.
