# Degenerating the first relations to one colour

Date: 2026-11-20T03:18:04+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Suppose compatible finite rational M,N pass the general two-length residues of the rational elliptic graph at infinitely many good primes of unbounded order, with no nonzero finite rational common orthogonal. Work geometrically. Among the source-generated modules D in the torsion class whose endpoint dimensions satisfy 3y>7x, choose one of least source dimension x. Such modules exist by the [coinduced quotient theorem](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#a-quotient-with-the-full-coinduced-middle). If there are n independent last-arrow syzygies among its first relations then **13n>2x**. The argument deforms a quotient of D to a module mapping onto a submodule of a residue with kernel supported at the middle vertex. It excludes every source size through sixteen.

### A sufficient test for finite detection

Write H=H_X⊕H_Y for the first directions, W for the last directions and C=C_X⊕C_Y for the corners. On source S let R⊂H⊗S be the r-dimensional first relations, E=WR⊂C⊗S their e-dimensional space of multiples and K=ker(W⊗R→E) their n-dimensional last-arrow syzygies. Put g=4x−y−e. The two colour projections R_i of R are injective on R, by the [smaller high quotient argument](2026-11-20-025907-a-degree-two-bound-on-the-first-relation-pencil.md#excluding-five-sources). Write T_i for the span of their source coefficients and t_i=dim T_i. The X projection of E is C_X⊗T_X. Write L=E∩(C_Y⊗S), of dimension l=e−2t_X, and U for its source coefficient span, of dimension u. Form the ordinary Y pencil Q with source U, sink (C_Y⊗U)/L and its tautological arrows.

The following four conditions together exclude D:

1. t_X+u≤x.
2. The sources of Q can be embedded by a pencil map into b copies of I₃=(4,3).
3. y>4b and 3y>4u.
4. y>2t_X and 5y>4x.

Zero auxiliary spaces are allowed. In particular condition 4 always holds here, since 2t_X≤e≤4x−y<y. For condition 2 it suffices that Q have no summand I₀,I₁,I₂; one may then take b=u. Indeed a nonzero source vector in any preprojective P_j is detected by a map to I₃: take successive four-term windows of a scalar sequence of length j+3 defining the map on its monomial basis. For a regular block with one arrow invertible, use a functional and its first three iterates under the other arrow; the chart with the arrows exchanged covers the remaining parameter. For I_j with j≥3 the projections onto consecutive four-coordinate windows detect every source vector. This proves source separation by the Kronecker decomposition, and successive choices use at most u maps. If l>0 and l≠u, one can take b≤u−1 when u≥2. Otherwise every map on sources would have rank at most one. A linear space of rank-at-most-one matrices with zero common kernel on a source of dimension at least two has a common image line (apply the rank condition to sums). The two Y values of that line's generator are either independent, forcing L=0 by separation, or dependent, forcing L into one arrow line tensored with U. In the latter case L lies in a space of dimension u and its coefficient span has dimension at most l; hence l=u. At equality, failure to save one copy forces L to be that entire arrow line tensored with U, so Q is a sum of identical regular simples.

Here is the deformation. Move the Y coefficients by an arbitrary h∈GL(S), and multiply their first-arrow part by a parameter t. The new first relations are the image of z↦(z_X,t h z_Y). Their rank is constant including at zero. Split the projection E→C_X⊗T_X and denote the Y component of the splitting by A. As the forced corner equations use the subbundle

    {(v,t hA(v)+h w) : v∈C_X⊗T_X, w∈L}.

It has constant rank e. It equals the last multiples off zero and contains them at zero. At fixed multiplicity m take all corner maps from m copies of the quotient by this bundle to a sink of dimension my. With the middle given by the quotient by the first relations, these maps determine the native last arrows. This is a vector bundle over an irreducible base. Its fibre at h=1,t=1 contains D^m and so has outgoing Hom vanishing.

At zero choose h so hU is disjoint from T_X. On an order-d residue take m=⌈4d/y⌉. The Y pencil includes d−1 low copies of I₃, and the X first arrows kill the kernel of the free gluing map from the 5d-dimensional source to the 3d-dimensional X coefficient space. Embed the m copies of hU on their sources in bm separate low copies, preserving their Y relations. Their images span um dimensions. A general gluing kernel of dimension 2d misses this space, since um≤3d. Put the mt_X source vectors from T_X in that kernel and extend the resulting source injection freely to all mx vectors. All required dimensions fit at large d by the strict inequalities. The first relations now vanish, the X corner equations hold on T_X and the remaining equations hL hold by the pencil maps.

Use the residue's entire sink and the middle generated by these sources. The module built with the prescribed first relations and these corner maps surjects onto this residue submodule with identity on sources and sink. Its kernel consists of middle simples. Both the submodule and that kernel have zero Hom from M: the residue passes M, and M is generated by its source in a failure. This proves incoming vanishing. Add sink simples to reach my. At these fixed dimensions a nonzero incoming Hom minor lifts from one good geometric fibre in the affine space of allowable corner maps; all fixed subspaces and their ranks spread from a number field. Thus the characteristic-zero family has both nonempty opens. Their intersection gives a nonzero finite common orthogonal, descending by restriction of scalars. We use this argument also when only the source and relative-position conditions in this construction are known directly.

### Keeping the last syzygies fixed

For either colour i, view K in C_i⊗H_i*⊗R through the matrix presentation of W. Let V_i⊂H_i*⊗R be its coefficient span on contracting C_i, with v_i=dim V_i. Holding K fixed allows the two source coefficient maps to vary independently through

    P_i:(H_i*⊗R)/V_i → S.

On a nonempty open the first relations have rank r and their multiples have rank e: K is always killed and the given D attains these ranks. The allowable corner maps again form a vector bundle there. Outgoing vanishing is open and holds for D. Thus we may take both P_i of maximal possible rank and impose any additional nonempty generic conditions in this family. The resulting module is again torsion because it has zero Hom into N. In particular it satisfies the same minimality restriction on every smaller quotient. If a subspace of q relations has coefficients on s<x sources and its last multiples have dimension e₀≥5s/3, killing those sources gives a smaller high quotient: at most 4s−e₀ sinks are lost.

We also use the coefficient span of L. Let K_X be the kernel of the unquotiented map H_X*⊗R→S and R₀⊂R its coefficient span. Then U=T_Y(R₀), the Y source coefficients of this subspace. Indeed L is the image of C_X⊗K_X under multiplication in the Y presentation. For each member of K_X the tensor obtained by applying the Y source coefficient map and keeping the H_X* index is taken to its two C_Y-valued outputs by the [invertible change of matrix presentation](2026-11-20-025907-a-degree-two-bound-on-the-first-relation-pencil.md#the-two-matrix-presentations-of-the-rational-graph). An invertible change on these scalar factors preserves exactly the span in S. Taking all members of K_X proves the assertion.

### Modules with independent last multiples

On any source-generated torsion module with n=0 and x≥2r we must have y≤max(4r,4x/5). Otherwise in the family keeping K=0 choose independent X coefficients, so t_X=2r and L=0. The finite-detection test applies. This argument needs neither minimality nor colour injectivity of the original module. In particular y≤2x whenever n=0, also when x<2r since then y≤4x−4r<2x.

### A uniform bound from the relations occurring in last syzygies

For **any** source-generated torsion module let R₁⊂R be the smallest subspace with K⊂W⊗R₁, and put q=dim R₁. Then

    3(y−2x) ≤ 3n+5q ≤ 23n.

For a high module, 3y>7x gives the sharper **7x<153n**. In the minimal projective resolution the second syzygy consists of n sink simples: the middle projectives of the first syzygy contribute the map W⊗R→E, and its g independent sink generators have no further relations. Thus n=dim Ext²(D,S_sink).

Indeed q≤4n and v_X,v_Y≥q/2, since the two contractions of V_i on H_i* together span R₁. In the family keeping K fixed, let s be the generic source coefficient dimension of R₁. Its two colours have dimensions at most 2q−v_i, so s≤4q−v_X−v_Y≤3q. Also x−t_Y≤2g and t_Y≤2r−v_Y imply

    y ≤ 7x/2−3r+n−v_Y/2.

If x−s<2(r−q), substitution of r>q+(x−s)/2 and s≤4q−v_X−v_Y gives y−2x<n+3q−3v_X/2−2v_Y≤n+5q/4. Otherwise, after killing the source coefficients of R₁, the X coefficients of the other r−q relations can be made independent modulo the killed source space: prescribe them arbitrarily on a complement of H_X*⊗R₁. This is a nonempty open condition in the same affine coefficient family as above; the original outgoing-vanishing open meets it. Killing these s sources in that torsion member leaves x'=x−s sources with r'=r−q relations, all their last multiples independent. The quotient sink has y'≥y−4s+4q−n because the killed sources already support 4q−n independent multiples. The zero-syzygy bound gives y'≤max(4r',4x'/5), including the zero quotient.

In the first alternative y≤4s−8q+4r+n. Eliminating r with the displayed inequality and bounding s gives

    7(y−2x) ≤ 7n+24q−12v_X−14v_Y ≤ 7n+11q.

In the second alternative the bounds s≤3q and r≥q give respectively

    y−2x ≤ n+(28q−6x)/5,       y−2x ≤ n+(6x−13q)/4.

Their weighted mean with weights 5/9 and 4/9 gives n+5q/3. This proves the uniform assertion in all cases. At y>7x/3, the case x−s<2(r−q) gives x<18n. The first alternative gives 7x<21n+33q≤153n. In the second alternative 23x<15n+84q≤351n, which is stronger. Thus the number of last syzygies must grow even if the torsion quotient has more source generators than the minimum.

### Removing preinjective summands before the deformation

For a least high quotient it is impossible to have both

    t_X+l ≤ x,       4l < y.

This criterion does not assume the absence of small preinjectives in Q. Split off all I₀,I₁,I₂ summands of Q. If these have s sources in total and k summands, then their Y sinks have dimension s−k and their relation space has dimension s+k. Move the two colours independently in the first-relation family at t=1; on a nonempty open the s sources are disjoint from T_X since t_X+s≤x. Choose the corner maps simultaneously in the outgoing-vanishing open. Kill those s sources in this torsion module. The resulting torsion quotient has x'=x−s sources and y'≥y−3s+k sinks: at most 2s X values and s−k Y values are lost. Its X coefficient span still has dimension t_X, and its first relations still project injectively to X. In particular its pure Y multiples are exactly the projections of L, since the X projection of a multiple on T_X cannot be killed by this quotient. Their space has dimension l'=l−s−k with coefficient support u'=u−s and pencil the complementary summands of Q.

The remaining pencil has no sink-simple summand, as its sink is generated, and no P₁ summand: the source of P₁ supports no part of a relation, whereas U is the coefficient span of L. In each preprojective P_j, j≥2, a map to I₃ can have source rank at least two by the window formula. Its j sources are therefore separated by at most j−1 maps. On regular summands and I_j with j≥3 use at most their source dimension. In every case the number of copies needed is at most the number of relations of the summand. Thus source injection requires at most l' low copies of I₃. There are at least u'−l'=u−l+k preprojective summands, by the sink minus source dimension of the pencil.

In the new degeneration move the Y coefficients so that the source intersection with T_X has its smallest possible dimension h=max(0,t_X+u'−x'). We may prescribe this intersection on the Y side. When positive, h=t_X+u−x≤u−l. Mark the first source vector of h distinct preprojective summands and use their span for the intersection. These prescriptions concern the special fibre, while the identity colour change gives the outgoing member at parameter one. For each marked P_j the image of that first generator in the entire low source can be prescribed arbitrarily, by the first four entries of the window formula.

Take m=⌈4d/y'⌉. Use separate low blocks for the source embeddings of the surviving pencils. At most l'm blocks suffice because y'>4l'. Indeed y'≥y−3s+k and the removed relations number s+k. Also u'≤2l', so the unmarked source images use less than 3d dimensions at large order. Choose a gluing killing the hm marked vectors, injective on the span of the other source images, and surjective on the low source. This is possible because 4(d−1)−hm≥3d for large d, using h≤l' and y'>4l'. Over gluings surjective on the low source, the conditions on the marked images cut out a vector bundle of pencil maps: the variable maps send the distinguished generators independently to arbitrary low vectors, so the gluing equations have constant rank 3dhm. The successful independence and intersection ranks define a nonempty open in this bundle, whose image is open in the gluing parameters. Complete T_X inside the gluing kernel and then fill the remaining source vectors. The necessary bounds y'>2t_X and 5y'>4x' hold: the removed sink cost 3s−k is at most 2l since each removed index is at most two. Thus y'≥y−2l>2t_X by y>2x and t_X+l≤x, and y'>y/2>x by y>4l. This proves incoming vanishing in the special fibre as before and yields a contradiction.

For later use, when t_X+u≤x the same removal requires no marked vectors. If the remaining pencil is source-separated in b' copies of I₃, it suffices to check y'>4b', 3y'>4u', y'>2t_X and 5y'>4x'. Additional entire pencil summands may also be removed; a summand with s₀ sources and b₀ Y sinks costs at most 2s₀+b₀ native sink dimensions.

### A linear lower bound at the least high source size

Suppose 13n≤2x. Since 4r=e+n<5x/3+n<2x, the generic coefficient ranks in the fixed-syzygy family are t_i=2r−v_i. Both colour projections on R remain injective there. In the Y presentation, the two projections from K to V_Y form a Kronecker pencil with no I₀ or I₁ summands by the [last syzygy argument](2026-11-20-030559-seven-source-first-cuts-with-two-relations.md#last-arrow-syzygies-on-the-y-pencil). Every remaining summand has sink/source ratio at least 2/3, giving v_Y≥2n/3. Also v_X≤2n. Consequently l=2v_X−n≤3n and 4l≤12n<y. The inequality 2g≥x−2r+v_Y and the high slope give 3r<7x/6+n−v_Y/2. Hence

    t_X+l = 2r+v_X−n < 7x/9+v_X−n/3−v_Y/3
                      ≤ 7x/9+13n/9 ≤ x.

The preceding criterion rules this out. In particular a bounded second syzygy cannot be retained while the least high source dimension tends to infinity.

There must also be a **strict asymmetry of the two colour coefficient spaces**:

    129(t_Y−t_X) > 11x.

This conclusion holds on the original least high quotient, before maximizing the individual coefficient ranks. Write Δ=t_Y−t_X and t=t_X. The pure Y projective and free-row tests give g≥(x−t−Δ)/2 and g≥16(x−2t−Δ)/5; the latter is automatic when its right side is nonpositive. Substitute both bounds into e=4x−y−g. For e−t, the first upper bound decreases with t and the second increases. The same holds for e−2t. They cross at t=27(x−Δ)/59, giving

    e−t ≤ (193x+43Δ)/59−y,       e−2t ≤ (166x+70Δ)/59−y.

If 129Δ≤11x, the first right side is less than x by 3y>7x. The second is less than y/4: this follows from Δ≤11x/129<73x/840 and 3y>7x. These are precisely the two sufficient conditions just proved, since t+l=e−t and l=e−2t. This excludes the proposed gap. When the coefficient maps are taken of maximal generic rank and neither is truncated by x, Δ is v_X−v_Y. Thus the necessary asymmetry can already be tested on the two presentations of the last syzygies.

### The first dimension vectors

The [previous integer estimates](2026-11-20-030559-seven-source-first-cuts-with-two-relations.md#last-arrow-syzygies-on-the-y-pencil), the generic rank bounds and the new criterion have the following small range. Each row lists (y,r,e,g,t_X,t_Y) before inspecting the pencil. The source sizes 8 through 12 and 15 give no rows.

| x | Remaining tuples |
| --- | --- |
| 13 | (31,5,17,4,4,8) |
| 14 | (33,6,19,4,5,8), (33,7,19,4,5,8), (33,6,20,3,5,9), (33,6,21,2,6,10) |
| 16 | (38,7,22,4,5,10), (38,7,22,4,6,9), (38,7,22,4,6,10) |

For reproducibility, take 7x/3<y≤4x, 0≤e<4x−y, 2≤r≤e, g=4x−y−e and n=4r−e. Retain 13n>2x, 15x≤36r+12g−10n and 5x≤12r+4g−4⌈n/4⌉. Range each t_i from max(⌈r/2⌉, min(x,2r−2n)) to min(2r,⌊e/2⌋,⌊(2e−2r)/3⌋). The lower bound uses v_i≤2n and maximal generic rank of the coefficient maps. Require x−t_Y≤2g, and 5g>16p whenever p=max(0,x−t_X−t_Y)>0. Finally discard the rows with t_X+l≤x and 4l<y, where l=e−2t_X.

In the row (33,6,21,2,6,10) the generic kernel dimensions are v_X=6 and v_Y=2. Let q be the dimension of the R support of K. It is at most four by v_Y=2. At q≤3 the six X coefficient dependencies fill all of H_X*⊗R₁ or exceed its dimension, contrary to X injectivity on R. Thus q=4. By the coefficient-span formula above, U has dimension 2q−v_Y=6, since the full X coefficient kernel is V_X. In every row of the table we now have t_X+u≤x, and y−2l>max(2t_X,4x/5).

Remove the bad preinjectives as above. The resulting disjoint-source test only needs the low-block budget y'>4b': the other size conditions follow here from the displayed bounds and u'≤2b' when the bound b'=u' is used (or directly from u≤10 and the individual dimensions when saving one block). More explicitly, y'>4b' and u'≤2b' for any of the choices b'=u' or u'−1 below, except the vacuous zero pencil which uses no blocks. In all rows y−4u≥−3, including the exceptional row with u=6. If there is a bad summand, then y'−4u'≥y−4u+s+k≥0. The only possible equality is y=33, u=9 with one I₁ removed, leaving at most seven sources in the pencil and at least 28 sinks. Saving one low block suffices. If seven blocks are necessary then the remaining pencil consists of seven identical regular simples by the rank-one argument. Remove one further such source: at least 25 sinks remain and six blocks suffice. The corresponding X span has dimension five, and the quotient has eleven sources, so the other size conditions hold.

When there is no bad summand, y>4u−4 on every row. Thus b≤u−1 suffices, as does b=u when y>4u. Failure of both bounds requires a sum of u identical regular simples and l=u with 4u≥y. The only such entry has x=16, y=38, t_X=6 and u=l=10. Remove three simples, leaving at least 29 sinks on thirteen sources with seven low blocks required. This proves the exclusion of all rows. For x=17 the same integer bounds require y=40 and r=7 or 8. They do not assert the existence of a torsion quotient.
