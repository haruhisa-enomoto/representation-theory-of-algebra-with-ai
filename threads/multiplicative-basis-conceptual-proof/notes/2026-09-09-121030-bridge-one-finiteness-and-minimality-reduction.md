Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root

# Bridge-one finiteness and the exact remaining minimality check

Proved/agent; independently audited, over any field. A(p,q,m) has vertices 1,2, loops
a,c and b:1→2, with a^p=c^q=0, ab=bc, a^m b=0.

For m=1 a module is an arbitrary linear map f:top X→soc Y, where X
is a direct sum of cyclic modules L_i, i≤p, and Y of L_j, j≤q.
Order the Jordan summands by increasing length at each vertex.

On top X, the induced automorphism group is the full block upper
triangular group for this length order: a map L_i→L_i′ can be nonzero
on top exactly when i≥i′, and every such coefficient is realized.
Its diagonal blocks are arbitrary invertible matrices. Consequently
precomposition permits adding a column from a shorter source summand
to a longer one, arbitrary operations within each fixed length, and
nonzero rescaling.

On soc Y the induced group is the full block lower triangular group:
a map L_j→L_j′ can be nonzero on socle exactly when j≤j′, and all
such coefficients are realized by maps of the cyclic modules. Thus
postcomposition permits adding a row from a shorter target summand
to a longer one, arbitrary operations at fixed length, and rescaling.

Reduce the matrix of f by these actual module automorphisms. Choose a
nonzero row of smallest length and, within it, a nonzero column of
smallest length. Normalize that entry to one. Clear its column using
the pivot row; all other nonzero rows have at least its length. Clear
its row using the pivot column; all other nonzero entries of that row
have at least the pivot column's length. This isolates one pivot.
Repeat with remaining rows and columns. Their zeros in earlier pivot
rows and columns ensure that earlier pivots are unchanged. The matrix
becomes a partial permutation.

It follows that every A(p,q,1)-module is a direct sum of pure cyclic
modules and modules L_i→L_j sending the generator to the nonzero
socle generator. There are only finitely many such pieces (at most
p+q+pq). In particular A(4,4,1) is representation-finite. Completeness
of the displayed direct-sum reduction suffices; no uniqueness or
indecomposability assertion for the listed pieces is needed.

For C=A(4,4,2), every two-sided ideal splits into its e_1/e_2 corners.
Its two diagonal corners are (a^i),(c^j), with 0≤i,j≤4, and its bridge
corner is (a^ℓb), with 0≤ℓ≤2. The compatibility condition is exactly
ℓ≤min(i,j,2). Thus the ideal lattice is closed under componentwise
minima and maxima and is distributive. Every nonzero ideal contains
one of the socle lines ka³, kc³, k ab.

Accordingly minimality of the already representation-infinite C is
equivalent to finiteness of C/(a³)=A(3,4,2), its opposite quotient
C/(c³)=A(4,3,2), and C/(ab)=A(4,4,1). The last is finite by the
preceding elementary reduction; the first two have equivalent
representation type by finite-dimensional duality. Thus just the
explicit finite-type assertion for A(3,4,2) remains. This note does
not prove it or certify minimality of C.
