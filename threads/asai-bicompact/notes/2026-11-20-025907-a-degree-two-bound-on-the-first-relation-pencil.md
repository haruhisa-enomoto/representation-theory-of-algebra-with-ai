# A degree-two bound on the first-relation pencil

Date: 2026-11-20T02:59:07+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the rational elliptic graph, a failure on the general two-length residues requires a high endpoint quotient with **at least seven sources**. Here high means that its sink and source dimensions satisfy 3y>7x. In fact no source-generated module of the torsion class on at most six sources has this slope. The argument uses a degree-two obstruction for a matrix pencil of arbitrary size and a rank bound from the two multiplication maps of the rational curve.

### When one colour projection has a one-dimensional kernel

Keep the notation of the [first-relation estimates](2026-11-20-025109-five-sources-are-necessary-for-the-high-endpoint-quotient.md). The space R of first relations is contained in (H_X⊗S)⊕(H_Y⊗S). Write t_i for the dimension of the span T_i of its colour-i source coefficients, r=dim R and e=dim WR. The projection WR→C_i⊗T_i is onto. Assume both projections of R are injective. For either colour i form the pencil

    A(f): R → T_i,     z ↦ (f⊗1) z_i,     f∈H_i*.

Suppose e=2t_i+1. Then r≤t_i, with equality possible only if r≤2.

We prove this for i=Y. Write L for the one-dimensional kernel of WR→C_Y⊗T_Y, a line in C_X⊗S. Fix a geometric line l=ker f in H_Y. If 0≠z∈ker A(f), its Y projection is nonzero and supported on l. Let Π_l⊂W be the two-plane of last directions killing l in the Y presentation. The map w↦w_X z_X sends Π_l into L. If z_X had tensor rank two, this map would be injective on W. Rank zero is excluded by hypothesis, so z_X=h⊗s has rank one. Some w∈Π_l has w_X h≠0: the two planes killing l and h in the different presentations cannot coincide, since their projective lines would be common to the determinant quadrics. Consequently L=k(c⊗s) is decomposable. Once any kernel exists write L=kc⊗ka with both factors fixed.

For every l giving a kernel, each such z_X has the form h⊗a. Fix 0≠n∈C_X* killing c. Then n(w_X h)=0 for all w∈Π_l. For this fixed l the possible h form at most a line: otherwise every w∈Π_l would have X image in kc, again a common ruling line. Since R→H_X⊗S is injective, dim ker A(f)≤1. Moreover, as a functional on W, n⊗h belongs to the annihilator of Π_l, namely C_Y*⊗l. Hence [n⊗h] belongs both to the fixed X ruling line ℙ(n⊗H_X) and to the Y determinant quadric in ℙ(W*). Their intersection Z has length two because the quadrics share no line. Projection on the Y ruling from Z recovers l. There are thus only finitely many l with a kernel, proving r≤t_Y.

At equality A is square. Its determinant is a nonzero homogeneous polynomial of degree r, defining a divisor D on the parameter line. At each point of D the rank defect is exactly one. On the local ring of D an invertible (r−1)-minor therefore gives a kernel generator z by row reduction. Its Y component lies in l⊗S for the varying line l over this ring. Choose a fixed functional on S taking value one on a, and contract z_X with it to obtain h, nonzero modulo the maximal ideal. The pure tensor formula for z_X was needed only at geometric points. Over the local ring itself each w∈Π_l takes z into the constant line L, because the Y output is zero and the constant linear sequence defining L stays exact. Contracting with n and the chosen functional on S gives n(w_X h)=0. Thus [n⊗h] gives a point of Z over the local ring, whose projection to the Y ruling is the original infinitesimal l. These local maps on the disjoint finite local components of D give a factorization of D's closed inclusion in the parameter line through Z. The scheme-theoretic image of a length-two scheme has length at most two. It follows that r=length D≤2. This also proves the assertion at tangencies.

### Excluding five sources

Suppose a source-generated torsion module has x=5 and y≥12. All smaller high quotients are excluded by the [four-source argument](2026-11-20-025109-five-sources-are-necessary-for-the-high-endpoint-quotient.md#up-to-four-sources). An entirely single-colour first relation would kill both corners of that colour on each of its nonzero source coefficients, by the matrix units. Killing one such source line loses at most two sinks and gives a smaller high quotient. Both colour projections of R are therefore injective. Write g=20−y−e for the remaining independent corner relations. The same earlier note gives r≥2, g≥1, and t_Y≥5−2g. If p=5−dim(T_X+T_Y)>0, the free-row quotient after killing T_X+T_Y gives g>16p/5. Also 2t_i≤e≤7.

If both t_i≤2, then p≥1 forces g≥4 and e≤4. In fact p=1: at p≥2 we would have g≥7 and e≤1, impossible for a nonzero first relation. Thus both t_i=2 and e=4. The projection WR→C_X⊗T_X is an isomorphism. As r≥2, the two-by-two X matrices z_X include a nonzero singular matrix, by the determinant and injectivity. Its multiples project to dimension two on X, whereas their joint dimension is at least three. Indeed its Y projection is nonzero; at Y rank two it gives four dimensions, and at rank one the two ruling kernels cannot coincide. This contradicts the isomorphism.

It follows that some t_i=3 and e≥6. Suppose e=6 and use the colour i with three coefficients. The projection of WR to that colour is an isomorphism. Put K_i=ker(H_i*⊗R→T_i), of dimension 2r−3. This kernel contains no nonzero decomposable tensor f⊗z. Otherwise the entire two-plane C_i⊗f in the last directions kills z in colour i and hence jointly. A rank-two projection in the other colour has zero annihilator in W, while a rank-one projection has a different ruling plane as its annihilator. The rank-one locus in ℙ(H_i*⊗R) has codimension r−1, so dim K_i≤r−1, giving r=2. Now K_i is generated by f₁⊗z₁+f₂⊗z₂ with both pairs independent.

Write o for the other colour. Consider the linear map H_o⊗H_i*→Hom(C_i,C_o) which sends h⊗f to the map c↦(c⊗f)_o h, viewing c⊗f as a last direction in presentation i. Its kernel has dimension at most one. A decomposable tensor in it would identify the i-ruling plane C_i⊗f with the o-ruling plane killing h; any two-dimensional subspace of two-by-two tensors contains a decomposable tensor geometrically. For every functional v on S, the tensor

    ((1⊗v)z₁,o)⊗f₁ + ((1⊗v)z₂,o)⊗f₂

is in this kernel: the i-projection of the corresponding sum of last multiples is zero for every c, and the projection of WR to i is an isomorphism. As v varies these tensors span t_o dimensions, since f₁,f₂ are independent. Thus t_o≤1 and p≥1. This would force g≥4 whereas e=6 gives g≤2.

Finally e=7 forces g=1, y=12 and t_Y=3. The degree-two pencil bound gives r≤2, hence r=2. The two first relations z₁,z₂ have a joint last-arrow syzygy w₁z₁+w₂z₂=0, since W⊗R has dimension eight. On a general residue of dimensions (5d,12d,4d), every nonzero last direction has rank at least 4d−1. Its Y matrix contains a nonzero Y corner in its image, and that corner has full rank on the low blocks and cokernel at most one on the high block. [Y-pencil ranks](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-y-corner-pencil-on-an-isomorphic-line-block)

Choose the five images of the source generators in this residue. The two first equations have combined rank at most 24d−(4d−1), because their output lies in the kernel of the last row (w₁,w₂). The one further corner equation has rank at most 4d. The 25d input dimensions consequently leave at least d−1 nonzero-map parameters. A generating presentation identifies this kernel with Hom into the residue. This contradicts the torsion placement: over a number field the module has a finite filtration by quotients of sums of the incoming generator, which spreads to sufficiently good primes. Hom from every such module to a residue passing the incoming test must vanish there. This finishes the five-source exclusion.

### The two matrix presentations of the rational graph

For either ordering i,o of the two colours, the map

    H_o⊗H_i* → Hom(C_i,C_o),     h⊗f ↦ (c ↦ (c⊗f)_o h)

is an isomorphism on the rational model. To see this, recall H_i*=H⁰(B_i), C_i=H⁰(A_i), and W=H⁰(L) using either multiplication isomorphism. A nonzero kernel element would give an invertible D:H⁰(B_o)→H⁰(B_i), since decomposable tensors were excluded above. For a general point p∈E take a nonzero section c of A_i vanishing at p. Define T_c:H⁰(B_i)→H⁰(B_o) by multiplying by c, rewriting in the o presentation and evaluating the A_o factor at p, with the fibre trivialized. The kernel equation says tr(D T_c)=0 by contraction (ordinary matrix trace).

The image of T_c is contained in the line of B_o sections vanishing at p, since c(p)=0. Its kernel consists of the B_i sections vanishing at the other point p' of the A_o fibre through p: the product must be divisible by the A_o section vanishing on p+p', and c is nonzero at p' for general p. Thus T_c has rank one and both lines have the stated descriptions. A traceless rank-one endomorphism has its image in its kernel. Therefore D carries the vanishing line for B_o at p to that for B_i at p'. The two maps from E to these projective lines agree up to the fixed isomorphism, giving B_o≅ι_o*B_i, where ι_o exchanges the two points of each A_o fibre. In the [rational model](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md) the classes of A_X,B_X,A_Y,B_Y are 0,2P,3P,−P with P nontorsion. The class of ι_o*B_i is twice the class of A_o minus the class of B_i. For o=X this gives P instead of 2P, and for o=Y it gives 4P instead of −P. This proves invertibility in both presentations.

Assume again both colour projections of R are injective. The composite from H_i*⊗R into C_i*⊗C_o⊗S, first using the o projection of R and then the displayed isomorphism, is injective. On the kernel K_i of coefficient evaluation into T_i, its image lies in C_i* tensored with the kernel of WR→C_i⊗T_i: for every c the combined i output is zero. Comparing dimensions gives

    2r−t_i ≤ 2(e−2t_i),     or equivalently  2r+3t_i ≤ 2e.

This also bounds the outgoing middle socle in all dimensions. Choose a high incoming quotient with least x, so the projections of R to both colours are injective by the source-line argument. Put t=max(t_X,t_Y). We have t≥x−2g, while the free-row inequality implies 2t≥dim(T_X+T_Y)≥x−5g/16, including full support. The minimum of g+3t/2 under these two lower bounds is 113x/118: the two affine bounds meet at g=16x/59 and have opposite slopes. Thus

    r ≤ 4x−y−113x/118 < 251x/354.

For an outgoing submodule with effective source a, sink b and middle socle dimension j the [lifting inequality](2026-11-20-023942-the-endpoint-density-cost-of-a-middle-socle.md#the-lifting-calculation) gives ax≤(4x−y)b+rj. Consequently 354a<590b+251j whenever b+j>0.

### Excluding six sources, and the first seven-source dimension vectors

For x=6 with y≥15 every smaller high quotient has already been excluded, so both projections of R are injective as before. Now g+e≤9. If g≥4 then e≤5, both t_i≤2 and the free-row quotient has at least two sources. Hence g≥7, e≤2 and both t_i≤1, which would force g≥13. If g≤3 then T_X+T_Y=S by the same free-row inequality. At g=1 we have t_Y≥4, e=8 and the new matrix bound gives r≤2. The 30d source parameters exceed the 24d+4d possible equations on a residue. At g=2 or 3 we have e≤7 and both t_i=3 since their sum spans six sources. The matrix bound with r≥2 forces e=7, r=2 and g=2. One last syzygy then leaves at least 30d−24d+(4d−1)−8d=2d−1 map parameters. Thus no six-source example passes the residues.

For use in testing seven sources put n=4r−e. On a residue, at least ⌈n/4⌉ separate last equations have combined rank at least ⌈n/4⌉(4d−1). Indeed order the r coefficient slots of a syzygy, filter the n-dimensional space by its first nonzero slot, and select one row from each nonzero graded piece. The pieces have dimension at most four. The resulting triangular subsystem has those nonzero last directions on its diagonal. Hence 5x≤12r+4g−4⌈n/4⌉ is necessary on unbounded orders. The integer tests with x=7 leave just

| y | r | e | g |
| --- | --- | --- | --- |
| 17 | 2 | 7 | 4 |
| 17 | 2 | 8 | 3 |
| 17 | 3 | 9 | 2 |

For an explicit way to reproduce the finite arithmetic, let y range from 17 to 28, e from 0 to 28−y, and r from 2 to e. Set g=28−y−e and t=min(2r,⌊e/2⌋,⌊(2e−2r)/3⌋), an upper bound for either t_i. Require n≥0, g≥1, r≤2t, 7−t≤2g and the preceding residue inequality. If p=max(0,7−2t)>0 also require 5g>16p. These conditions give precisely the table. They are necessary numerical tests. Additional restrictions on the first cut can still force finite detection.
