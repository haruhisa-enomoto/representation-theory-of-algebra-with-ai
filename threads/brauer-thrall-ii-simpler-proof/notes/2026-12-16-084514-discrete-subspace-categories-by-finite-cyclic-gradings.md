# Discrete subspace categories by finite cyclic gradings

Date: 2026-12-16T08:45:14+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

**Theorem.** Let C be a Hom-finite idempotent-complete additive category with an additive generator over an algebraically closed field k. Let F be a linear functor from C to finite-dimensional k-spaces. If Aut(X) has finitely many orbits on the subspaces of F(X) for every X, there are only finitely many indecomposable pairs (X,L⊆F(X)). Maps of pairs are maps in C preserving the subspaces.

Here is a shorter proof of [the subspace step in Brauer–Thrall II](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md). The local tests use methods of [Roiter–Sergeichuk](https://arxiv.org/abs/0709.2455v1) and [Tang](https://hexagonmath.org/2612.00327v2), with [local source details](2026-12-16-030717-local-rows-and-pair-bounds.md). We separate repeated rows of a single object. Finite approximations then show that its multiplicities form a root. Restricting the same object in two distant places bounds the support.

## 1. Rows and operations

Work with maps U→F(X) and commuting squares. The kernel in U splits off, adding only the one-dimensional pure source. The orbit hypothesis gives finitely many classes at each fixed X and dim U. Call this discreteness. Set aside summands with zero fibre and take the image of F on morphisms. Squares still lift and on the remaining labels the kernel is radical by locality. Isomorphism classes and indecomposability are unchanged.

Call the indecomposable types of C labels. A basis vector of F(i) is a position of label i. If i occurs with multiplicity space V_i, its positions give rows U→V_i. A change of basis of V_i acts simultaneously on them.

Filter F(i) by powers of the radical of End(i). Each nonzero layer has dimension one. Otherwise lines in a layer lift to infinitely many inequivalent lines since units act there by scalars. With four layers we could choose four lines in k² on the associated graded of two copies, with a common basis change, contradicting discreteness by the cross ratio. Thus each label has at most three positions. Call a label with three a triple. A generic radical element acts nontrivially at all successive steps. In its cyclic basis we have the lower shift N. On a triple the radical is either the span of N,N² (the tied shift case) or the full strict triangle.

Call two distinct positions comparable if a radical entry goes from one to the other. Any two triple positions are comparable. Otherwise take two copies of each of the two labels, put the graph of the identity on the incomparable positions and four lines on the remaining positions, in separate column blocks. Reading the square on those two rows forces the two changes of multiplicity basis (heads) to agree and the four lines recover the cross ratio.

**The matrix entries.** In each radical space the available operations are individual entries and pairs of entries with proportional coefficients. The only possible overlap is a plane on three matching entries, defined by one equation with all coefficients nonzero. Any two of its three pair directions span it.

To see this, in a rectangle between distinct labels the support extends down and left by the two shifts. Every position strictly below a supported entry is available individually. This is immediate by multiplying by matrix units and shifting left unless the target is a triple with tied shift. Write a≤b≤c for the last supported columns of its rows, using zero for an empty row. Applying N² gives the first a units of row three. Applying N gives the assertion if a=0 or a=b.

If a<b=3, the first target position must map back to the last source position by triple comparability. Shifts give the reverse unit E₃₁. Composing with a forward entry at (2,3) separates E₂₁ at the target, a contradiction. This leaves a=1,b=2. Modulo E₃₁ the two shifts of a forward matrix give its diagonal pairs (d₁,d₂) and (d₂,d₃) at (2,1),(3,2), with d₃=0 if missing. They span k² unless c=3 and the diagonal image is a line. If c<3 the nonzero second diagonal coordinate already supplies both directions using the two shifts. For c=3 two consecutive pairs constrained to be proportional to one fixed vector give two independent equations on the triple. In the exception all forward maps are lower triangular, one invertible, so all reverse maps are strictly lower triangular. On graphs of diagonal matrices the diagonal triples therefore transform only by a common rescaling and addition from the diagonal image. A line leaves infinitely many classes.

Transposing and reversing both flags gives the same assertion to the left. This symmetry preserves discreteness by taking annihilators. After discarding individual units, the remaining entries thus match distinct rows to distinct columns in increasing order. With three entries the diagonal test just given excludes a line. This proves the description. The generating operations are partial injections up to scalars, so comparisons compose and radical nilpotence makes the order strict.

**No alternating polygon.** No closed walk alternates changes of position at the same label with changes between incomparable positions. Use one multiplicity coordinate per visit to a label and one column per incomparable pair. Put ones at its two positions, changing a single entry to λ≠0. In a square between parameters λ and μ each occupied entry sees only its head diagonal and column diagonal, by incomparability and the different positions used on each visit. Going round forces these diagonals to vanish when λ≠μ. Even with repeated labels an infinite isomorphism class is impossible. For isomorphisms g_λ to one representative, a fixed head diagonal of g_μ⁻¹g_λ would give the identity matrix on the parameters, yet factors as a row times a column of bounded size.

## 2. Finite cyclic gradings

Allow independent upper spaces U_v. Each position p is an edge from an upper vertex v to a lower label i, carrying a row U_v→V_i. Comparisons are at a common upper vertex. Initially there is one upper vertex. A grading gives weights w_p modulo a prime ℓ with

    w_q−w_p = w_q′−w_p′

whenever p→q and p′→q′ form a pair. On a plane all three differences agree. A vertex grading has w_p=h_i−h_v.

Index all vertices by ℤ/ℓ. The edge p joins (v,n) to (i,n+w_p). Each radical operation has a definite shift w_q−w_p on lower indices and acts on both its entries together when paired. Composition respects shifts. We may retain any finite support by taking the lower corner and projecting the operations to the retained upper spaces, a multiplicative projection. A pair can leave an individual entry and a plane projects freely on fewer entries. Each original position occurs at most once at either endpoint of a lift. Comparability at a shared upper vertex is inherited exactly, since any comparison lifts at that index. A pair of lifted labels still sees at most one pair or plane in addition to independent entries. At a common upper vertex, positions on the same label are still comparable. Thus the local description and polygon prohibition persist.

There are two operations, summing over indices and copying onto every sheet. A graded object is a summand of the copy of its sum by projecting at each vertex onto the specified summand. Consequently discreteness passes to the graded problem by Krull–Schmidt, also after restriction by extending by zeros. Indeed, on labels retaining a position, projected coefficient maps lift and the omitted entries form a nilpotent ideal, so isomorphisms lift. A label losing every position splits off as pure lower summands. All our categories split idempotents on the two components of a square.

**Every indecomposable M lifts for ℓ sufficiently large.** Take ℓ different from the characteristic and larger than the number of classes of its shape. With ζ a primitive ℓ-th root of unity let W scale row p by ζ to the power w_p. This normalizes row operations, hence fixes each class since the permutation has order dividing ℓ. Write an isomorphism

    g W M = M f.

On the copy of M this gives an automorphism. Use ζⁿ f on upper sheet n, and multiply each coefficient of g on lower input sheet m by ζᵐ, sending it to the prescribed output sheet. The square holds since m=n+w_p on the input row p. The upper part already has at least ℓ distinct eigenvalues for a nonzero source, so primary decomposition gives at least ℓ nonzero summands. Summing the copy over sheets gives exactly ℓ copies of M up to isomorphism, since Fourier diagonalization of the shifts gives the ℓ twists of M. Each summand must therefore sum to M. Pure objects are immediate.

Iterate lifts retaining only occupied vertices. Maximize their number, bounded by total dimension, then minimize the number of positions. We may set aside pure objects. The support graph is connected by indecomposability. **Every grading at a sufficiently large prime now comes from vertex weights.** Otherwise a further lift with one index per vertex would lose a position, even if that row was zero.

## 3. Finding a source

In each radical space select pairs giving a basis modulo individual units and radical products. Call them short. By nilpotence these pairs and individual units generate all operations, so their grading equations suffice. Indeed a product hitting a tied coordinate must keep both paths, since one path alone gives a unit. Neither factor can belong to a plane since one path could then be suppressed. Thus its two paths impose the corresponding equality, and on a plane two directions suffice.

At each label the short pairs going out form a forest on its positions. Here is the check. At a target label mark the starting positions of all tied entries, two for a pair and three for a plane. Consider distinct targets contributing short pairs, using all their tied entries in this comparison. If at some common start their outputs are comparable, composition into the later target gives a product on tied entries. Hence the earlier space has just one pair direction and the later one is a plane with just one remaining direction modulo products. The product uses both starts of the earlier pair.

For two common starts such a comparison is forced by the two-visit polygon. Consequently in the absence of a contributing plane the starting pairs are distinct. Three would form a triangle whose outputs at each shared start are incomparable, giving a three-visit polygon. A contributing plane permits only the product pair as a second target's starts, and its own short pair differs from that pair. This proves the forest assertion, also for incoming pairs by reversal.

Let d_i count positions, t_i incoming short pairs and m_i minimal positions at i. With u upper vertices, counting variables and equations over the prime field of order ℓ gives

    Σ (d_i−1−t_i) ≤ u−1,

since vertex gradings have dimension equal to the vertex count minus one. If i has a nonminimal position, the forest on the d_i−m_i nonminimal positions gives d_i−1−t_i≥m_i. As Σm_i≥u, some label i has all positions minimal. It has no incoming radical map. Its positions lie at distinct upper vertices.

Delete such a source. Every grading of the remainder extends, since the short outgoing pairs prescribe differences on a forest. Thus every grading still comes from vertices. Repeating shows that the lower operations are directed with scalar endomorphisms and that incidences are simple. Also the outgoing forest at a source connects its positions meeting the same component after deletion. Otherwise putting arbitrary constants on the forest components and zero elsewhere would give a grading that cannot come from vertices.

## 4. The root equation by finite approximations

We show that in every problem obtained in Section 3 all indecomposables have only scalar endomorphisms and no self-extensions. Transpose the matrices and write them as f:G(L)→U where L belongs to the opposite lower category, G is the tuple of dual fibres and U a tuple of upper spaces. Use sequences split separately on each component. The projectives P_i=(i,G(i),1) and the pure upper projectives cover every object. Extensions of f by f′ are off-diagonal blocks modulo changes of splittings,

    Ext¹(f,f′) = Hom(G(L),U′) / { b f − f′ G(a) }.

In particular, a map surjective on the upper spaces induces a surjection in the second variable. On multiplicity vectors x the quadratic form

    Q(x) = dim End f − dim Ext¹(f,f)

is the acting group dimension minus the matrix space dimension. The diagonal coefficients are one. The positive cross coefficients count independent lower operations, and the negative ones count incidences with a minus sign. By discreteness there is a dense orbit, so common scalars give Q(x)≥1 for x≠0. Q is positive on the nonnegative real cone away from zero. Indeed by rational approximation it is nonnegative, and a zero off the origin would give a positive kernel vector on its supporting face, hence a rational one. Consequently there are only finitely many nonnegative integral vectors with Q=1, called roots.

Call a finite set of indecomposables initial if nonzero radical maps go forward in some order and every indecomposable mapping nontrivially into it belongs to it. In a nonsplit extension between indecomposables, the subobject precedes the quotient via a middle summand whenever the quotient is in the set. Indeed a zero component on either side would split off an end. Thus members have scalar endomorphisms and no self-extensions.

**Enlargement.** Suppose the set contains the projectives. For each outside indecomposable X choose a minimal right approximation E_X→X by its additive closure D. All such finite approximations exist by taking bases and removing redundant summands. A projective epimorphism factors through this map, so it is split surjective on each component. Its kernel K_X belongs to D by initiality and the kernel inclusion is radical by minimality.

Choose the earliest K among all kernel summands. Every summand of E_X receives a nonzero map from K_X, or would split off X. Thus all E_X are strictly later. Every map K→X lifts to E_X since Ext¹(K,K_X)=0. A minimal left approximation h:K→E for radical maps into D therefore factors every nonsection. It is split monic on both components since it factors the inclusion of a chosen occurrence K→E_X.

Put Y=coker h. Every nonretraction T→Y lifts to E. Otherwise the pullback is nonsplit and its kernel inclusion factors through h. The resulting endomorphism of E fixing h is invertible by minimality, giving a section of T→Y. Thus Y is indecomposable since otherwise its summand inclusions lift. Also Y is outside D. Otherwise the map Y→X induced by E→E_X lifts to E_X. Subtracting that lift composed with E→Y would factor the split inclusion K→K_X through h. Hence Y can be appended since all radical maps into it factor through E.

**Starting the list.** Induct on the number of lower labels. The case with only upper spaces is immediate. Delete any source i of Section 3. The smaller category is finite directed by induction. In the opposite lower category there are no maps from i to other labels. Take a minimal right approximation p:J→i for lower radical maps. Then

    T=(J,G(i),G(p)) → P_i

with components p and 1 factors every nonretraction, since a lower section lifts to one from P_i. T belongs to the deletion. It has at most one indecomposable summand in each remaining component. Indeed an idempotent (a,b) on T acts on G(i) by zeros and ones. Postcomposition by b preserves every G(rad(j,i)) by factorization through p. Hence the scalars agree on outgoing pairs and so throughout each component by Section 3. Where b vanishes, pa=0 by faithfulness, so a vanishes by minimality. Apply this also to the complement.

In the deletion let S consist of the summands of T and their predecessors along nonzero maps. For Y in S, directedness and the component assertion give Ext¹(Y,T)=0. For an indecomposable M using i, quotient out its iᵐ part together with its image in the upper spaces. The removed subobject W receives a map Tᵐ→P_iᵐ→W surjective on the upper spaces. Thus Ext¹(Y,W)=0, so the quotient has no summand Y in S, as it would split off M. All maps from M to the deletion factor through the quotient. Thus none reach S nontrivially.

Consequently S followed by P_i is initial. Take the union over all sources, adding the pure upper projectives, each initial by itself. Such a union remains initial since any cycle meeting a constituent stays in it. It contains all projectives by reversing paths from sources. Enlargement terminates since every listed vector is a root and discreteness bounds classes at each vector. This completes induction.

## 5. Two distant restrictions

Let B denote the polar form of Q. Two roots u,v have orthogonal supports if every pairing across the supports vanishes.

**Lemma.** If u+v≤z for three roots and the supports of u,v are orthogonal, at least one of those supports has no positive off-diagonal coefficient.

Otherwise below each root take a minimal root t retaining the endpoints i,j of a positive edge. On its support B(t,e_h) is 0 or ±1 by positivity on t±e_h. Positive terms can occur only at i,j with multiplicity one, by subtraction. Since B(t,t)=2, the two endpoint pairings are one and all others on the support vanish.

Call the two roots t₁,t₂. Following Claude's BT3 root chain, take a minimal root y between t₁+t₂ and z and write a=y−t₁−t₂≠0. Subtraction gives 0≥B(y,a)=Q(a)−1, so Q(a)=1 and B(a,t_i)=−1 by positivity on a+t_i.

Now b=2a+t₁+t₂ has Q(b)=2 and B(b,t_i)=0. On each of the two supports we can decrease its value. Indeed if no single coordinate change by ±1 decreases it, the pairings there have absolute value at most one. By parity they vanish except at the two endpoints, where they have opposite signs. Moving one unit from the positive endpoint to the negative decreases Q by B(e_i,e_j)>0. The two decreases are independent, giving value at most zero on a nonzero vector (it still contains 2a).

Let N be the original number of positions. An indecomposable with no positive off-diagonal coefficient on its support has diameter at most 2N in the incidence graph. A simple path in its connected support switches positions at each lower vertex and switches incomparable positions at each upper vertex. Otherwise there would be a positive coefficient. Repeating a position with the same traversal direction gives the forbidden polygon.

Take the extremal lift of our object, with all its occupied vertices. About an upper vertex s keep the upper spaces in a ball of radius R>2N and set the others to zero. **Keep the full lower category.** A summand meeting s in an indecomposable decomposition has support within distance R+1, since lower labels with no retained incidence split off. If some upper vertex is outside the ball, the summand must reach a lower label incident with a deleted upper space. Otherwise its projection, factoring through an object with zero fibre there, would extend by zero to a nontrivial idempotent before restriction. Its diameter is therefore at least R.

Two upper vertices at distance greater than 2R+4 would now give two such summands with orthogonal supports, since every nonzero pairing has distance at most two. Their vectors are roots in the very same category by Section 4 and sum to at most the original root. The lemma gives a contradiction.

Thus diameters and degrees are bounded, so there are boundedly many vertices. Only finitely many forms can occur, since all entries come from the fixed finite row data. Finiteness of roots bounds total dimension, preserved by the lifts. Discreteness finishes the proof.

## Scope and provenance

[Finite approximations](2026-12-16-083407-the-root-equation-by-finite-approximations.md) gives further details on Section 4 and its connection to Bongartz's separation method. [Two restrictions](2026-12-16-082936-two-restrictions-of-a-graded-subspace.md) gives the weighted lemma for unequal fields. For the [Artin companion](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md) the cyclic argument works over the separably closed residue field after removal of the derivations. Take ζ there. Fourier decomposition uses only that field. Distinct eigenvalues of the upper part give distinct primary summands over it since an irreducible polynomial there has a single distinct root. Keep the companion's local and normalization calculations in that case.
