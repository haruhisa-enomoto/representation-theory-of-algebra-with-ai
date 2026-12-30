# A proof of the discrete subspace theorem

Date: 2026-12-16T09:14:49+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

**Theorem.** Let K be a separably closed field and D a finite field extension of K. Let C be a Hom-finite idempotent-complete additive K-category with an additive generator, and F a K-linear functor to finite-dimensional D-spaces. Suppose that for every X the group Aut(X) has finitely many orbits on the D-subspaces of F(X). Then the category of pairs (X,L⊆F(X)), with maps carrying L into the indicated subspace, has only finitely many indecomposables up to isomorphism.

The same holds if C is linear with finite-length Hom over a commutative Artin local ring of residue K and the ring acts on the spaces through K. This is the form used in the [reduction of Brauer–Thrall II by a simple right ideal](2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md).

**Plan.** Separate repeated rows of one indecomposable by finite cyclic gradings. A count then forces an order on the row operations. Finite approximations in that order give the equation Q(z)=1 for the multiplicities, after rescaling at unequal fields. To bound their support, grow two smaller solutions of the same equation from far apart vertices. One of them has so few row operations that a long path already yields infinitely many subspaces of one fixed size.

We use Krull–Schmidt, elementary facts on finite-dimensional algebras, linear algebra and dimensions of orbits. **For K algebraically closed**, put D=K, read only ordinary positions, skip Section 2 and omit the paragraphs marked *Imperfect fields*.

## 1. The rows

Use maps U→F(X) and commuting squares. The kernel in U splits off, adding just one indecomposable pure source. Call finiteness of classes at fixed X and dim_D U discreteness. Set aside lower indecomposables with zero fibre. Replace the remaining maps of C by their images under F. Squares lift and the kernel on the remaining lower maps is radical by locality, so this changes neither isomorphism classes nor direct sum decompositions. We have an effective K-linear category in either version of the theorem.

Call the indecomposable types of C labels and the maps between fibres operations. If i occurs n times in X, a basis vector of F(i) gives a row U→Dⁿ. We shall choose bases for which the diagonal blocks of any change on the n copies agree on these rows.

**At most three positions.** At i the endomorphism ring R is local. Its residue division algebra L is a purely inseparable field extension of K, since its center is separably closed. Put E=LD inside an algebraic closure. The only simple L–D-bimodule is E since the multiplication kernel in L⊗_K D is nilpotent. Write l=[L:K]/[D:K], f=[E:D]. Filter F(i) by powers of rad R and let the layers have bimodule lengths m_j.

In n copies, n even, choose an arbitrary D-subspace of half the dimension of each layer and lift their direct sum by a splitting of the filtration. Isomorphisms induce simultaneous equivalences on the layers under GL_n(L). Counting dimensions over K on the open Grassmannian cells gives

    f² Σ m_j² < 4l.

Indeed the cells have total dimension [D:K] n² f² Σ m_j²/4. The K-points are dense and every stabilizer contains the common scalars.

For L=D there are up to three one-dimensional layers with the same scalar action. Use one basis vector for each, called an ordinary position, and write V_i=Dⁿ for the multiplicity space. A generic radical element acts nontrivially at each adjacent step. Take a cyclic basis giving the lower shift N. In size three the radical contains DN² by multiplication by residue lifts, and the adjacent entries form a D-space containing (1,1). Thus the radical is either the full strict triangle or DN+DN². Call the latter shift tied. In size two the radical is the full strict triangle.

*Imperfect fields.* In the tied case the unique lift of a∈D with first column a e₁ is multiplicative by uniqueness. It has the form

    σ(a)=a 1−δ(a)T,      T=E₃₂,      N=E₂₁+E₃₂,

where δ is a K-derivation. In all other ordinary cases scalars lift as scalars. If L≠D, the ratio f²/l=[E:L][E:D] and the inequality force one position E, one field containing the other with index p=2 or 3 in characteristic p, and R=L by effectiveness. Call this position unequal. A nonzero space of operations between unequal positions has zero common kernel and spanning images by simplicity. Between an unequal label and an ordinary one the entries are independent full D-linear maps on a segment. Indeed for L⊃D the fibre and its D-dual are lines over L, and for L⊂D the scalar lifts at the ordinary end give every coefficient at the leading position. Shifts and subtraction give each entry separately.

**Rectangles.** Say p<q if some radical operation has a nonzero entry from p to q. Radical operations include every operation between distinct labels. Any two distinct positions on triples are comparable. Otherwise on two copies of each triple put the graph of the identity at the incomparable positions, and four lines on the remaining positions in separate column blocks. Reading a square at the two graph positions forces the diagonal basis changes of the two labels to agree. Reading each line block on its own row preserves the four lines, contradicting variation of their cross ratio.

Between distinct ordinary labels the support of the rectangle of operations extends down and left by the shifts. We claim that every entry strictly below a supported entry is available individually, with arbitrary coefficient. This follows by multiplying by matrix units and shifting left unless the target has tied shift. Write a≤b≤c for the last supported columns of its three rows, using zero for empty rows.

* Applying N² supplies the first a units of row three. Applying N proves the assertion if a=0 or a=b.
* If a<b=3, triple comparability gives a reverse entry from the first target to the last source position. The shifts give this corner unit separately. Composing with a forward entry at (2,3) separates E₂₁ at the target, impossible.
* There remains a=1,b=2. Modulo E₃₁ the two shifts of a matrix with diagonal (d₁,d₂,d₃) give the pairs (d₁,d₂) and (d₂,d₃) at (2,1),(3,2). Use d₃=0 if missing. These span D² unless c=3 and the diagonal image is a line. Indeed d₂ occurs, and confining both pairs to one line imposes two independent equations. In the exception there is a lower triangular invertible forward map, hence every reverse map is strictly lower triangular by composition. On graphs of diagonal matrices the diagonal triples then change only by a common rescaling and addition from that line. This leaves infinitely many classes.

*Imperfect fields.* Only two tied ends could prevent D-linearity here. All left and right shift multiples admit arbitrary D-multiples using respectively the target lift σ(a)+δ(a)N and the source lift σ(a), since the first row or last column vanishes. On leading entries multiplication by lifts gives usual scalar action. Thus the same proof works.

Transposing and reversing flags proves the assertion to the left, using annihilators for discreteness. The strict entries now absorb all errors from scalar lifts. After removing individual entries the remaining ones match distinct rows to distinct columns in increasing order. Three entries must be diagonal, and the preceding graph test excludes a line. Thus besides individual entries the only possible operations are a pair with proportional coefficients or a plane on three matching entries defined by one equation with all coefficients nonzero. Any two pair directions span that plane.

These generators are partial injections up to nonzero scalars. Thus comparisons compose. At an unequal intermediate position use spanning images and zero common kernel. Nilpotence of the radical makes the order strict.

**No alternating polygon.** There is no closed walk alternating a switch between different positions of one label and a switch between incomparable positions. Give each visit to a label its own multiplicity coordinate. Take one column per incomparable pair and put ones at its two indicated positions, changing one entry to λ≠0. All positions on the walk are ordinary. In a square between λ and μ each occupied entry sees only its diagonal multiplicity coefficient and the column diagonal, by incomparability and the different positions at each visit. Going around the walk forces these diagonals to vanish for λ≠μ. Even repeated labels cause no problem. If g_λ are isomorphisms to one representative, a fixed multiplicity diagonal of g_μ⁻¹g_λ gives the identity matrix on the parameters but factors through a space of fixed finite dimension. Thus infinitely many parameters cannot give one class.

## 2. Removing a scalar derivation (imperfect fields)

Fix a tied triple t. We may replace δ by zero there. In fact for every operation g into t from another label, or h out to another label, Tg and hT are available by the strict entries. Compositions returning to t through another label lie in the unchanged radical. Thus the replacement defines a category. We show it preserves discreteness and finite type.

**Other positions.** For each position q of a different label at least one of the following entries is available separately with every coefficient.

    first position of t → q,           q → last position of t.

A comparison with the middle suffices by shifting, so this holds for triples. At a single position any comparison suffices. If there were none, use n copies of t, m of this single label and source dimension 2n. The acting dimension less the parameter dimension, divided by [D:K], is n²+l m²−2f nm. Taking m=fn/l after clearing denominators contradicts strict positivity since f²≥l.

A position q of a double cannot be incomparable with two positions u<v of t. To see this take multiplicities D⁴ at t and D²⊕D² at the double. At u,q put the graph of a surjection from a hyperplane of D⁴ onto the first D². At v,q do the same with the second D². Put the sum of two lines at the other double position and a plane at the unused triple position, in separate column blocks.

In an isomorphism the input on the second graph has zero output at u, hence its column map into the first graph vanishes. Reading at q forces the double basis change to preserve the second D². The two graph equations on the diagonal blocks, and the two lines by intersection and projection, therefore give two flags on the triple multiplicity space

    kernel ⊂ preimage of line ⊂ hyperplane.

Fix opposite full flags. Only diagonal transformations remain, and the four coordinate forms on the plane have a varying cross ratio. This contradicts discreteness. Thus a first double position incomparable with the middle is comparable with the last, and a second one is comparable with the first. The corner entries give the assertion.

**One complement.** Put W=U*. Record the image of Hom(X,−)→F(−)⊗_D W induced by the matrix. This is a system of K-subspaces M_i⊆F(i)⊗_D W stable under all operations, up to D-linear changes of W. Every system occurs by taking generators. By projective covers and Yoneda its minimal presentation by generators is unique up to change of X. Every other such presentation adds pure lower summands. Indeed the representable splits into the cover and a summand on which the presentation is zero. Each multiplicity needed is bounded at fixed W by the K-dimension of the corresponding space. Thus discreteness is finiteness of systems at each W, and it suffices to preserve their classes and direct sums.

In place of M=M_t⊆W³ keep just

    M⁻=M∩T⁻¹M,            M⁺=M+TM.

Both bounds are stable under both scalar actions, which commute with T and differ by a multiple of T. We have NM⁺⊆M⁻ by NT=0 and TN=N². Incoming maps land in M⁻ and outgoing maps are allowed on M⁺ by the observation about Tg and hT.

Let C₀={z : (0,0,z)∈M} and I⊆W/C₀ be the classes of middle entries of M. For either scalar action there is an exact sequence of D-spaces

    0 → I → M⁺/M⁻ → I → 0,
        z+C₀ ↦ [(0,0,z)],        [(x,y,z)] ↦ y+C₀.

Indeed T is projection followed by inclusion. Its kernel on the middle space equals its image since y∈C₀ on M precisely for elements of M⁻. The missing subspace M/M⁻ is a complement to the left copy. Conversely every complement for either action gives an admissible subspace with the same bounds.

All choices for a fixed action are isomorphic. The first projection A of M lies in C₀ by N² and maps D-linearly onto I by u(x)=y+C₀ for (x,y,z)∈M. This is well-defined by applying N to differences, and depends only on M⁺. Write π:W→W/C₀. For any D-linear s:W/C₀→A the automorphism 1+sπ preserves every other M_j. Indeed at each position the correction either kills the input or lands separately in M_j by the two possible entries above. On the middle quotient the correction gives

    [(x,y,z)] ↦ [(0,sπy,0)] = −u(sπy)  in the left copy,

by applying N to a lift of sπy in the first position. Thus it preserves both bounds and realizes every difference between splittings, since u is onto. The recorded data determine the class for either action, compatibly with direct sums. Repeat at each triple.

## 3. Separating the rows

Allow independent upper spaces U_v. Each position p is now an edge from an upper vertex v to a lower label i, with its row U_v→V_i. At an unequal label the row goes to E⊗_L V_i for an L-space V_i. Comparisons are at a common upper vertex. Initially there is one upper vertex.

**Cyclic gradings.** Give each position a weight w_p modulo a prime ℓ. Impose

    w_q−w_p = w_q′−w_p′

whenever p→q, p′→q′ form a pair. On a plane all three differences agree. The weights come from vertices if w_p=h_i−h_v.

Make ℓ copies of each vertex. The row p joins (v,n) to (i,n+w_p). Each generating operation moves lower indices by w_q−w_p on every entry it uses. These operations compose since shifts add. For instance the weights 0,1,2 on a tied triple send both additions in N from m to m+1.

We may retain just the occupied vertices by taking the full lower corner and projecting operations to the retained upper spaces. This projection is multiplicative. A pair may become a single entry, and a plane projects freely on fewer entries. At a given copy of either endpoint each original position occurs at most once. For each ordered pair of labels there still is at most one pair or plane besides individual entries. Comparisons are inherited exactly at a shared upper vertex, since every comparison lifts there. Thus the local description and polygon prohibition persist. On labels retaining a position the projection kills only a radical ideal, so isomorphisms lift. A label losing every position splits off as pure lower summands.

Sum over indices to forget the grading. Conversely copy an object onto all sheets with the prescribed incidences. Every graded object is a summand of the copy of its sum, by projecting at each vertex onto the specified indexed summand. Each row commutes with these projections by the indexing rule. Hence discreteness passes to the graded problem by Krull–Schmidt, also after retaining vertices by extending by zeros. All these categories split idempotents on both components of the squares.

**Every indecomposable M lifts for sufficiently large ℓ.** Take ℓ different from the characteristic and larger than the number of classes of its shape. With ζ∈K a primitive ℓ-th root of unity, let W scale row p by ζ to the power w_p. It normalizes the operations, so its permutation of classes has order dividing ℓ and is trivial. Choose an isomorphism

    g W M = M f.

On the copy of M use ζⁿ f on upper sheet n and multiply each coefficient of the copied g on lower input sheet m by ζᵐ. This is an automorphism since m=n+w_p on the input row p. If the source is nonzero the upper part has at least ℓ distinct eigenvalues over an algebraic closure, hence at least ℓ primary summands over K since K is separably closed. But the sum over sheets of the copy is isomorphic to M repeated ℓ times. Indeed Fourier diagonalization of the shifts gives the ℓ twists by W. The primary projections are polynomials in the automorphism. Each nonzero summand has nonzero sum over sheets, so Krull–Schmidt forces exactly ℓ primary summands, each summing to M. Pure objects are immediate.

Iterate lifts of one indecomposable, retaining just occupied vertices. Maximize their number, bounded by total K-dimension, then minimize the number of positions. For a nonpure object the resulting incidence graph is connected. **Every grading at a sufficiently large prime now comes from vertices.** Otherwise a further lift with one index per vertex would lose a position, even if that row was zero.

**Counting equations.** In each radical space select pair directions giving a basis modulo individual entries and products of radical maps. Call the selected pairs short. Their equations suffice. Indeed they and individual operations generate by nilpotence. A product on a tied entry must retain both paths, since a single path gives an individual entry. Neither factor in such a product can come from a plane, since then one path could be suppressed. A product through an unequal position between ordinary positions gives an individual entry. Thus the product directions inherit the grading equations, and two directions suffice on a plane.

At any label join two starting positions for each short outgoing pair. This graph is a forest. For each target contributing short pairs mark the starts of all tied entries, two for a pair and three for a plane. Compare two such targets. If their outputs at a common start are comparable, composing into the later target gives a product on its tied entries. Thus the earlier space has just one pair direction and the later space is a plane with just one remaining direction modulo products. The product uses both starts of the earlier pair.

With two common starts a comparison is forced by the two-visit polygon. Hence without a contributing plane the starting pairs are distinct. Three would form a triangle with incomparable outputs at each common start, giving a three-visit polygon. A contributing plane allows only its product pair as another target's starts, and its own short pair differs from that pair. This proves the forest assertion. Reversal gives the incoming version.

Write d_i for the number of positions at i, t_i for the number of short incoming pairs, m_i for the number of minimal positions in their upper orders. With u upper vertices, counting variables and equations over the prime field of order ℓ gives

    Σ_i (d_i−1−t_i) ≤ u−1

since vertex gradings have dimension the vertex count minus one. If a label has a nonminimal position, the forest on its d_i−m_i nonminimal positions gives d_i−1−t_i≥m_i. As Σ_i m_i≥u, some label has all positions minimal. It is a source, with no incoming radical maps, and its positions lie at different upper vertices.

Delete any source. Every grading of the remainder extends, since the short outgoing pairs prescribe differences on a forest. Every grading thus still comes from vertices. Repeating the count on components with an edge shows that lower radical operations go strictly forward in the deletion order and each label meets an upper vertex at most once. Moreover the outgoing pairs at a source connect its positions meeting the same component after deletion. Otherwise put weight one on one of the two separate forest components and zero elsewhere. These weights cannot come from vertices since vertex weights must be constant on each remaining component.

## 4. The equation for the multiplicities

We prove that in each problem reached by this count the indecomposables form a finite list, with every nonzero radical map going forward. A uniform bound over the different graded problems will follow in Section 5.

Transpose the matrices and write objects as f:G(B)→U, with B in the opposite lower category, G the tuple of D-dual fibres and U a tuple of upper spaces. Use short exact sequences split on the two components separately. The projectives P_i=(i,G(i),1) and pure upper projectives cover every object. Extensions of f by f′ are off-diagonal blocks modulo changes of splittings,

    Ext¹(f,f′) = Hom(G(B),U′) / { b f − f′ G(a) }.

A map surjective on upper spaces therefore induces a surjection in the second variable. For the multiplicity vector x the quadratic form

    q(x) = (dim_K End f − dim_K Ext¹(f,f)) / [D:K]

is the acting dimension less the matrix dimension, divided by [D:K]. The diagonal coefficients are one at ordinary vertices. Positive cross coefficients count lower operations, negative ones count incidences with a minus sign, with dimensions in the same units. Discreteness and common scalars give q(x)>0 for every nonzero nonnegative integral x. Thus q is positive on the nonnegative real cone away from zero. Indeed it is nonnegative by approximation and if it vanished away from the origin, differentiation on that supporting face would give a positive kernel vector for a rational matrix, hence a rational one.

Call a finite set of indecomposables initial if nonzero radical maps go forward in some order and every indecomposable mapping nontrivially into it belongs to it. In a nonsplit extension of indecomposables the subobject precedes the quotient via a middle summand when the quotient belongs to the set. A zero component on either side would split off an end. Thus each member has division endomorphisms and no self-extensions, so

    q(x) = dim_K End f / [D:K].

The right side is one in the split case. In general the division algebra acts on each head multiplicity space, so its dimension is bounded linearly in the size. Strict positivity bounds q below quadratically. Hence only finitely many vectors, and by discreteness only finitely many classes, can ever be listed in this fixed problem.

**Enlarging the list.** Suppose it contains all projectives. For every outside indecomposable X take a minimal right approximation E_X→X by the additive closure of the list. Take bases of maps and discard redundant summands. A projective epimorphism factors through this map, so it is split surjective on both components. Its kernel K_X belongs to the list up to sums by initiality. The kernel inclusion is radical by minimality.

Choose the earliest indecomposable H among all kernel summands. Every summand of each E_X receives a nonzero map from K_X or it would split off X. Thus the E_X have only strictly later summands. A minimal left approximation h:H→E for radical maps into the list now factors every nonsection out of H, since maps to X factor through E_X. It is split monic on both components because the inclusion of a chosen occurrence H→E_X factors through it.

Put Y=coker h, nonzero since h is radical. Every nonretraction T→Y lifts to E. Otherwise its pullback extension is nonsplit and the kernel inclusion factors through h. This gives an endomorphism of E fixing h, invertible by minimality, and hence a section of T→Y. Thus Y is indecomposable since otherwise its summand inclusions lift. It is outside the list. Otherwise the map Y→X induced by E→E_X lifts to E_X. Subtracting this lift composed with E→Y would factor the split inclusion H→K_X through the radical map h, a contradiction. Thus Y can be appended since all radical maps into it factor through E.

**Starting the list.** Induct on the number of lower labels. With only upper spaces the claim is immediate. Delete any source i of Section 3. Its deletion is finite directed by induction. In the opposite lower category there are no maps from i to other labels. Take a minimal right approximation p:J→i for radical lower maps. Then

    T=(J,G(i),G(p)) → P_i

with components p and 1 factors every nonretraction, since a section on the lower part gives one from P_i. The object T belongs to the deletion.

In each remaining component the indecomposable summands of T are all isomorphic. For ordinary i there is even at most one. An idempotent (a,b) on T acts on the spaces of G(i) by zeros and ones. Postcomposition by b preserves every G(rad(j,i)) since these maps factor through G(p). So the values agree on outgoing pairs, hence throughout a component by Section 3. Where b vanishes we have pa=0 by faithfulness and a vanishes by minimality. Apply this also to the complement.

*Imperfect fields.* At an unequal label i, with residue field L and E=LD, the image of End T on G(i)=Hom_D(E,D) contains L since endomorphisms of i lift along p. The kernel is radical by the same idempotent argument. If L⊂D the image is a field. If D⊂L the space is a line over L and hence faithful simple over the image, making the image simple Artinian. This gives the requisite isotypy.

Let S consist of the indecomposable summands of T and their predecessors along nonzero maps in the deletion. For Y in S, directedness and isotypy in its component give Ext¹(Y,T)=0. For any indecomposable M using i, quotient out its iᵐ part together with its image in the upper spaces. The removed subobject W receives a map Tᵐ→P_iᵐ→W surjective on upper spaces. Thus Ext¹(Y,W)=0, so the quotient has no summand Y in S, as it would split off M. All maps from M to the deletion factor through the quotient, so none reach S nontrivially.

Consequently S followed by P_i is initial. Take the union over all sources, adding the pure upper projectives, each initial by itself. This is initial since a cycle meeting a constituent would stay in it. All projectives occur by reversing paths from sources. Enlargement must terminate by the quadratic bound, proving the assertion.

## 5. Bounding the support by growing two roots

In the split case put Q=q and z=x for the indecomposable lifted in Section 3. Then Q(z)=1. Write B for the polar form of Q, and m_i=Q(e_i) for the weight of a vertex. All weights are one in the split case.

*Imperfect fields.* The diagonal entries f_i of q are the vertex field degrees over K divided by [D:K], hence 1,p or 1/p. Every cross coefficient is divisible by both endpoint weights by the two field actions. Set r=q(x). It is a power of p by Section 4 and pure inseparability. Since the endomorphism field acts on the head multiplicity spaces, f_i x_i/r is integral. Let g_i be the denominator of f_i/r in lowest terms. Set

    z_i=x_i/g_i,         Q(y)=q((g_i y_i)_i)/r.

Then z is integral and Q(z)=1. The weights m_i=max(f_i/r,r/f_i) are powers of p with nonnegative exponents. Each m_i divides B(e_i,−), since g_i/g_j when greater than one divides f_j/f_i.

Call any nonnegative integral vector of value one a root. Draw edges at nonzero pairings of different vertices. A root has connected support even using just negative edges, by positivity on each component. Let N be the original number of positions. **On a connected set with no positive edge the diameter is at most H=2N.** Indeed every edge there is an incidence. A simple path changes original position at each internal lower label. At each internal upper vertex it switches incomparable positions since comparisons lift and would give positive pairings. A repeated position with the same traversal direction would yield the forbidden polygon of Section 1.

**Two smaller roots.** Let u,v,z be roots with u+v≤z. Suppose every pairing across the supports of u and v vanishes. We claim that at least one of those two supports has only weights one and no positive edge.

On the support of any nonsimple root t we have B(t,e_i)∈{−m_i,0,m_i} by testing t±e_i and using divisibility. A positive pairing allows subtraction of e_i, leaving a root. Suppose both supports fail the claim. In each take a minimal root t below the given root retaining a vertex of weight greater than one if present, otherwise both ends of a positive edge. Positive pairings can occur only at the chosen vertices with multiplicity one. Thus among the contributions t_i B(t,e_i) of sum two there is either a single positive contribution or just two terms 1 at the two ends of the edge with zeros elsewhere.

Call the resulting roots t₁,t₂. Take a minimal root y between t₁+t₂ and z. Put a=y−t₁−t₂≠0. By subtraction,

    0 ≥ B(y,a) = Q(a)−1.

So a is a root and B(a,t₁)=B(a,t₂)=−1 by positivity on a+t_i. Hence b=2a+t₁+t₂ has Q(b)=2 and B(b,t₁)=B(b,t₂)=0.

We can decrease Q(b) on either support. Indeed fix t=t₁ or t₂. If neither sign of a single coordinate change decreases Q there, |B(b,e_i)|≤m_i. By parity after dividing by m_i we have B(b,e_i)=±B(t,e_i). Since B(b,t)=0, some subset of the contributions above sums to one. This is impossible with a single positive contribution since their total is two. In the other case b pairs by 1 and −1 with the two endpoints. Moving one unit from the positive endpoint to the negative decreases Q by their positive pairing. Thus two independent decreases are possible by orthogonality, giving a vector at least 2a of value at most zero. This proves the claim.

**Growing a root.** From any vertex s of weight one in z we can grow e_s to z one unit at a time through roots. Work backwards. Until we reach e_s we can subtract at a positive pairing and retain s, since the contributions sum to two and a single protected copy of s accounts for at most one. Forwards, each added vertex is adjacent to the existing support by its negative pairing with the current root.

If two vertices of weight one were at distance greater than 2H+3, grow a root from each, stopping on first reaching distance H+1 from its start. Their supports are orthogonal and they sum to at most z. The claim bounds one diameter by H, a contradiction. In the split case this gives the bound 4N+3 for the whole support.

*Imperfect fields.* Successive subtraction at positive pairings ends in a simple root, so some m_i=1. Thus r is one of the f_i and m_i≤p². Here is why the bound for weight one bounds all distances. Induct on the largest exponent of p among the weights, using the same H on induced subgraphs. For s of weight m>1 take a minimal root t≤z retaining s. Then t_s=1, B(t,e_s)=m, and all other pairings on the support are nonpositive. Subtract units at positive pairings, starting at s. Stop just before the first vertex of smaller weight would be removed, counting the final simple root as the last removal. The part c already removed satisfies

    Q(c)=B(t,c)≤m

since t and t−c are roots. All its weights are multiples of m, so Q(c)=m. On its support Q/m has smaller largest exponent and c is a root. The next vertex is adjacent to this support because it pairs nonpositively with t and positively with t−c. Thus every vertex of weight greater than one is at bounded distance from a vertex of smaller weight. Descend to weight one.

Finally the graph has bounded degree, since each incidence uses a different original position at either end and any comparison requires a shared upper vertex. Bounded diameter gives bounded size. Only finitely many forms occur on these supports, since the coefficients come from fixed finite data. Positivity bounds the roots of each. This bounds the original total dimension, preserved by lifting. Discreteness proves the theorem.

## Provenance and further details

The local tests draw on [Roiter–Sergeichuk](https://arxiv.org/abs/0709.2455v1) and [Tang](https://hexagonmath.org/2612.00327v2), whose Hexagon submission declares no human author. See [the local sources](2026-12-16-033453-two-shifts-and-normalization.md). [Choosing a complement](2026-12-16-090349-removing-a-scalar-derivation-by-choosing-a-complement.md) proves also that corresponding classes can use the same matrices at every shape. The [finite cyclic grading proof](2026-12-16-084514-discrete-subspace-categories-by-finite-cyclic-gradings.md) and [finite approximations](2026-12-16-083407-the-root-equation-by-finite-approximations.md) explain the relation to Bongartz's separation method. Section 5 uses Claude's BT3 root chain in [the diameter argument for weighted forms](2026-12-16-090803-grow-two-roots-inside-one-multiplicity-vector.md).

## Addendum on the number of sheets

Added 2026-12-16T09:18:06+09:00 by Codex. This is an alternative for Section 3 with the same conclusions.

**Two sheets suffice outside characteristic two, and three suffice in characteristic two.** Fix the corresponding prime ℓ throughout. Work with rational grading equations. If a grading does not come from vertices, subtract vertex weights making it zero on a spanning tree. Clear denominators and divide by the gcd of the remaining entries. Reduction modulo ℓ still gives a grading that does not come from vertices, since it is zero on the tree and nonzero somewhere.

For these integral weights w_p, scaling each row by λ to the power w_p gives an action of K* on classes of the given shape. The ℓ-power roots of unity act trivially. Indeed every one has ℓᵐ-th roots in this group for all m, whereas the finite image is an ℓ-group of bounded exponent. Thus the twist by ζ fixes the class, and the copying argument applies with our fixed ℓ. A further lift must increase the number of occupied vertices or, at equal vertex count, lose a position. At the extremum all rational gradings therefore come from vertices. Count and extend the equations over the rationals in the rest of Section 3.

There is also a shortcut in Section 4. Two distinct objects in an initial list cannot have the same vector x. The extension formula for the two objects in either order gives the same positive difference [D:K] q(x) between the dimensions of Hom and Ext¹. Nonzero maps both ways contradict the order. So finiteness of the vectors alone stops enlargement.

## Canonical implications

This is a single proof for the split and Artin subspace steps. It uses no idempotent deletion assertion for ditalgebras, no classification of large modules and no normalization of pairs over constants.
