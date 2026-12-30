# Simultaneous deformation of upper kernels around a cycle

Date: 2026-11-19T07:54:56+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Work over an algebraically closed field with the scalar tests having no finite witness. On basic old coefficients let B↠I↪T be the incoming span, shared module and outgoing quotient. Write Λ for the action on T. Use one representative C_i of each positive-source canonical upper, let N_i be its source, Q_i⊂T⊗N_i its attachment kernel and set

    K_i = Q_i ∩ (I⊗N_i),    D_i = (I⊗N_i)/K_i,    W_i = image of Q_i in (T/I)⊗N_i.

The C_i are pairwise Hom-orthogonal bricks. The scalar tests from the lower labels on a configuration lifted from T see precisely the intersection of its kernel with I tensored with its source. [Canonical scalar tests](../CLAIMS.md#59-two-orthogonal-submodules-of-tensor-powers-test-full-asai)

## The changes of source and the graph of deformations

For an ordered pair j,i let A_ij be the space of source maps N_j→N_i carrying K_j into K_i and W_j into W_i after tensoring with the relevant coefficient identity. Put H_ij=Hom_Λ(W_j,D_i). Set V_i=(T⊗N_i)/K_i and write s_i:W_i→V_i for the lift defined by Q_i/K_i. For a∈A_ij denote its maps on the kernel quotient, its projection and the central sink by a_V, a_W, a_D. Define

    δ_ij(a) = a_V s_j − s_i a_W  ∈ H_ij.

Its kernel is the space of ordinary maps C_j→C_i, since ordinary scalar maps preserve the full attachment kernels. Write j→i when H_ij/im δ_ij is nonzero.

**Theorem.** This directed graph is acyclic. A directed cycle would give a finite witness of source dimension the sum of the source dimensions on a simple cycle, including a loop if present. This concerns the indicated kernel deformations; the spaces in the graph can be proper subquotients of ordinary extension spaces.

Take a simple cycle with vertex set F. For each of its arrows j→i choose θ_ij∈H_ij outside im δ_ij and put all other components equal to zero. Use the direct sum on F of the fixed central kernels and projections. Replace the splitting of the projection by the map with j-th column

    s_j + t Σ_{i∈F} θ_ij    in    ⊕_{i∈F} V_i.

The projection to ⊕ W_i is the identity, so these maps define a kernel with exactly the original central intersection and projection, for every t. All maps are old-linear. Taking the full inverse image on the original coefficient gives a source-generated module C(t). Its incoming Hom vanishes for every t, by the fixed central intersection.

Fix any positive-source canonical upper C_i, allowing i outside F. A scalar map C(t)→C_i consists of a row (a_j) with a_j∈A_ij satisfying

    δ_ij(a_j) + t Σ_{h∈F} (a_h)_D θ_hj = 0       for j∈F.

Indeed preserving the intersection and projection is necessary, and these equations are exactly preservation of the deformed splitting. If there were a nonzero row over k(t), clear denominators and divide by the highest common power of t, obtaining a polynomial row nonzero at zero. Specialization gives a row ⊕ C_j→C_i. If i∉F every component is zero, a contradiction. If i∈F only component i survives, as λ times the identity for λ≠0. At the predecessor j of i in the cycle the coefficient of t in the equation gives

    δ_ij(a_j^{(1)}) = −λ θ_ij,

contrary to the choice of θ_ij. This also treats a loop. The finitely many systems thus have zero kernel on a common nonempty open of the affine line. Choose t there. There are no maps to old labels from the source-generated C(t). This gives the stated finite common orthogonal.

## The top of a projected kernel with semisimple central sink

If D_j is semisimple, then

    Hom_Λ(W_j,D_j)=0,       A_jj=k·1.

In particular the entire old top of W_j is disjoint in simple types from D_j. To prove it, suppress the index j and write A=A_jj, W=W_j, D=D_j. Suppose H=Hom_Λ(W,D)≠0. With m_i the multiplicities of the simple types in top W, put m=max{m_i : S_i occurs in D}; then m>0. Let U be the sum of exactly those isotypic components of top W whose types occur in D. It is stable under A, whose action commutes with Λ.

Every simple left A-module occurs in U. If a simple were missing, a primitive idempotent e for that type would annihilate U. Since U≠0, e≠1. On the faithful source the endomorphism a=1−e is nonzero and singular. The [proper quotient assertion](2026-11-18-193048-hyperplane-stabilizers-and-isotypic-shared-coefficients.md#proper-quotients-of-an-upper-label) gives w with aw=0 and δ_jj(a)(w)≠0. We have w=ew, so its image in U is zero. Since D is semisimple, every map W→D factors through U, a contradiction. Each simple left or right A-module consequently has dimension at most m, since U is a sum of simple old modules tensored with A-modules of dimensions at most m.

Choose a type i occurring in D with m_i=m. Take a nonzero covector in a simple right A-submodule of the dual of its multiplicity space in D. If that simple has dimension s, the [hyperplane inequality](2026-11-18-193048-hyperplane-stabilizers-and-isotypic-shared-coefficients.md#the-largest-multiplicity-in-the-top-of-the-projected-kernel) gives m_i≤s−1. This contradicts s≤m. Therefore H=0. The scalar kernel of δ_jj now gives A=k·1, and the top-support statement follows by semisimplicity. In particular the old submodule W_j is generated by its components at the vertices missing from D_j.

Assume now that both D_j and D_i are semisimple. Every nonzero a∈A_ij is injective on its source. Otherwise the quotient of C_j on aN_j with projected kernel (1⊗a)Q_j would be a nonzero proper quotient and hence torsion. If that projected kernel met I⊗aN_j only inside K_i, the inclusion aN_j↪N_i would show that no lower maps to the quotient, making it torsion-free. Thus some v∈Q_j maps into I⊗aN_j outside K_i. Writing w for its projection gives

    0 ≠ δ_ij(a)(w) ∈ a_D D_j.

But im δ_ij(a) has simple types from top W_j, all absent from D_j. So this intersection is zero. This proves injectivity. If i≠j and a≠0, δ_ij(a) is nonzero by the semibrick property. Choose a type h in its image. The type occurs in D_i and is absent from D_j. For every t in the h-component of I, the evaluation t⊗N_j→D_j vanishes. Therefore aN_j lies in the common kernel of the evaluations on this component for D_i, a proper subspace of N_i. It follows that dim N_j<dim N_i. In particular when dim N_j≥dim N_i and i≠j every nonzero H_ij gives an arrow. In equal source dimensions, the cycle test can be read directly from intersections of the top supports of W_j and the supports of the D_i.

## A simple type missing from all repeated source-line restrictions

Suppose I is semisimple. Assume each canonical upper restricts on I to a sum of copies of one fixed source-line configuration for that upper. Thus K_i=K_i⁰⊗N_i for some old submodule K_i⁰⊂I. A nonzero H_ij requires a type h in top W_j and D_i. It is absent from D_j. Choose a coefficient vector of type h whose image in I/K_i⁰ is nonzero. Its evaluation on N_i is injective and its evaluation on N_j is zero. Hence A_ij=0. The arrows are now exactly the nonzero H_ij.

Take the full subgraph on the positive-source uppers with dim N_j>1. At each such vertex W_j≠0, since otherwise its kernel on T would be just K_j⁰⊗N_j and the label would split into source lines. If this subgraph is nonempty, choose a vertex j with no outgoing arrow within it. Every simple type in top W_j is then absent from every central sink of source dimension greater than one. If those sinks collectively contain all types of T, this is impossible. More generally, on a common corner where the sinks of all uppers cover the old types, some type of top W_j is seen only by uppers of source dimension one. This argument applies with arbitrary multiplicities of the simple summands of I.

## Source lines forced by the two radical series

Return to an arbitrary central sink D on a geometric canonical upper with nonzero projection W. For each type i of largest multiplicity in top W, the [source stabilizer theorem](2026-11-19-074048-injective-evaluation-on-arbitrary-shared-modules-and-the-length-two-theorem.md#a-simple-submodule-detected-by-the-source-stabilizer) places every copy of S_i in D inside (rad A)D. The evaluation on the S_i-isotypic socle of I tensored with N therefore takes values in (rad A)D. Let l be the Loewy length of N as an A-module. Since D is a quotient of I⊗N as an A-module, (rad A)^l D=0. Choose any nonzero n∈(rad A)^(l−1)N. The evaluation on (soc_i I)⊗kn vanishes for every largest type i simultaneously. Transposition gives a nonzero functional f on the lower source whose projected incoming kernel has zero component on the top quotient of each corresponding largest type.

In particular suppose the old coefficient on the common basic corner has one simple type and the shared module I has Loewy length at most two. It is impossible to have both a canonical upper with nonzero projected kernel on T/I and a canonical lower with nonzero transposed projected kernel on B*/I*. Otherwise choose n,f as above. The lower kernel on the line f has image inside rad I. The upper source line n kills soc I, which contains rad I. Thus the scalar x↦f(x)n gives a nonzero cross map. It follows that either all upper kernels on T lie in I tensored with their sources, or all lower kernels on B are full inverse images of their kernels on I. In the first case the [two-span reduction](2026-11-19-074048-injective-evaluation-on-arbitrary-shared-modules-and-the-length-two-theorem.md#the-two-coefficient-spans) removes T/I, and in the second its transpose removes ker(B→I). This is a reduction of a failure. It also gives finite detection whenever both central sides have finitely many scalar section or quotient classes, using sections for each upper and quotients for each lower. Indeed on whichever side has no projected kernel any source section or quotient is determined by the central one. [Finite sections and their dual](../CLAIMS.md#60-finite-section-classes-on-one-side-give-finite-witnesses-in-the-subspace-test)
