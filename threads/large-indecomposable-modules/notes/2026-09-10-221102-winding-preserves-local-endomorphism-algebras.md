# Winding preserves local endomorphism algebras with nilpotent radical

Date: 2026-09-10T22:11:02+09:00
Agent: GPT-6
Status: proved/agent

## Result and purpose

The finite matching-diagram theorem does not require the input to be a
brick. It suffices that its endomorphism algebra R be local with J(R)^n=0
for a positive integer n. The transported module has the same residue
division algebra, and its endomorphism radical has (mn)th power zero, where
m is the largest nonzero vertex fibre. This bound is sharp.

Thus the theorem can be applied after a preceding construction has already
introduced a nilpotent endomorphism ideal. The geometric hypotheses still
have to be checked at each application. This is an extension of the common
transport argument, not a removal of the structural covering input.

## 1. The block lemma with a local diagonal algebra

Let I be a finite nonempty set partitioned into fibres I_a, let V_i be
nonzero k-vector spaces, and put V=direct-sum_i V_i and m=max_a |I_a|.
Let E be a unital k-subalgebra of End_k(V) preserving each fibre sum.
Write delta(f) for the block-diagonal part of f. Assume delta(E) is
contained in E, and put R=delta(E). It is a unital diagonal subalgebra.
Assume R is local and J(R)^n=0. Finally assume ker delta is spanned by
noninvertible elements of E that are sparse, meaning that each has at
most one nonzero block per row and column.

Then

    N=delta^(-1)(J(R))=J(E),
    E/J(E) isomorphic to R/J(R),
    N^(mn)=0.

The quotient isomorphism is induced by f -> delta(f) modulo J(R).
The map delta itself is not assumed to be multiplicative.

### Noninvertible sparse elements are nilpotent

Let b in E be sparse and noninvertible. Every positive power b^d is
sparse. If delta(b^d) were a unit of R, all its diagonal blocks would
be invertible. These occupy every row and column, forcing
b^d=delta(b^d). This would make b invertible in E. Hence

    delta(b^d) belongs to J(R) for every d>=1.             (1)

Suppose b^(mn) has a nonzero block. Its unique chain of mn+1 block
indices lies in one fibre, so some index i occurs at least n+1 times.
Choose n+1 successive occurrences and let d_1,...,d_n be the positive
gaps between them. The intervening composition is the i-th diagonal
block of the product

    delta(b^(d_n)) ... delta(b^(d_1)).

This product is zero by (1) and J(R)^n=0, contradicting the nonzero
original composition. Thus b^(mn)=0. No dimension restriction on V_i,
Fitting argument or common multiple of cycle lengths is used.

### Products and the radical

As a vector space, N is spanned by J(R), whose elements are diagonal
and nilpotent, and the given sparse noninvertible generators of ker delta.
Every spanning element is therefore sparse and nilpotent.

Let P=b_l ... b_1 be a nonempty product of these spanning elements. If
delta(P) were a unit of R, sparsity would force P=delta(P) to be a unit
of E. Then b_1 would have a left inverse, impossible for a nilpotent
operator on the nonzero space V. Consequently

    delta(P) belongs to J(R).                            (2)

In particular N^2 is contained in N. Multiplication on either side by
a diagonal element r in R satisfies

    delta(rf)=r delta(f),    delta(fr)=delta(f) r.

Therefore RN and NR are contained in N. Since E=R+N, this proves that
N is an ideal. The inclusion R -> E induces E/N isomorphic to R/J(R).

If a product of mn spanning elements were nonzero, its unique nonzero
block chain would again visit some index i at least n+1 times. The n
intervening subproducts have diagonal parts in J(R) by (2); multiplying
these diagonal parts shows that the composition between the selected
visits is zero. This contradicts the nonzero full composition. Expanding
products of sums gives N^(mn)=0. A nilpotent ideal lies in the Jacobson
radical, and the division quotient gives J(E)=N.

## 2. The strengthened winding theorem

Let p:D -> Q be a morphism of finite quivers, injective separately on
incoming and outgoing arrows at every vertex. Let X be a nonzero,
possibly infinite-dimensional representation with R=End_D(X) local
and J(R)^n=0. Delete zero spaces and zero arrow maps to obtain D_X and
X_X. Form H=D_X times_Q D_X, pairing equally labelled vertices and
equally labelled arrows. Assume:

1. Both coordinate projections are injective on the vertices of each
   connected component of H, with connectivity in the underlying
   unoriented graph.
2. X_X is not isomorphic to sigma^*X_X for any nonidentity quiver
   automorphism sigma of D_X over Q, where sigma^* is precomposition.

Put m=max_q |{i:X(i)!=0 and p(i)=q}| and M=p_*X. Then

    End_Q(M)/J(End_Q(M)) isomorphic to R/J(R),
    J(End_Q(M))^(mn)=0,
    dim_k M=dim_k X.

In particular End_Q(M) is local and M is indecomposable.

To prove this, first note that a local ring has no nontrivial idempotents,
so X is indecomposable and D_X is connected. Deleting zero data preserves
R. The [finite matching-diagram proof](2026-09-10-212526-finite-matching-diagrams-and-tree-winding.md)
decomposes E=End_Q(M) into component spaces E_C. Its diagonal component
is now R, embedded by its vertex maps, rather than just k. In particular
delta(E) is contained in E and equals this diagonal copy of R.

Every E_C is sparse by Assumption 1. An invertible element in an
off-diagonal E_C would induce a labelled automorphism sigma and an
isomorphism X_X -> sigma^*X_X, exactly as in the earlier proof. That
argument used nonzero arrow maps and invertibility of the blocks, not
brickness. Assumption 2 therefore excludes such an element. Section 1
applies and proves the result. Dimension preservation is unchanged.

For finite trees, both hypotheses remain automatic. For cycles the
projection hypothesis remains automatic, with the same symmetry guard.
The finite-diagram reduction of a Galois covering also remains valid:
locality supplies connected support, and every other step uses only the
covering property and the isomorphism stabilizer. Its exponent is now mn.

## 3. The bound mn is attained

Fix m>=2 and n>=1. Let D be the directed cycle with vertices
0,...,m-1, and map every vertex to the sole vertex of Q and every arrow
to its loop t. Put k^n at each vertex of D. All maps are identities
except the arrow m-1 -> 0, whose map is the nilpotent Jordan block J_n,
defined on a basis by J_n e_1=0 and J_n e_j=e_(j-1) for j>1.

The identity arrows force every component of an endomorphism to equal
one map F; the remaining equation is FJ_n=J_nF. Such an F is determined
by F(e_n), since e_n is cyclic for J_n, and every possible value is
obtained by a unique polynomial in J_n of degree less than n. Hence

    R=End_D(X) isomorphic to k[z]/(z^n).

For n>=2 all arrow maps are nonzero. The matching components are the
graphs of the rotations of the cycle and have injective projections.
The unique noninvertible arrow forces any symmetry preserving X up to
isomorphism to fix that arrow, hence to be the identity. For n=1 the
zero closing arrow is deleted and D_X is a path, so the hypotheses are
automatic instead.

Downstairs, the action T of t moves successively through the m vertex
spaces and applies J_n when returning from m-1 to 0. Starting with e_n
at vertex 0, the vectors

    e_n, T e_n, ..., T^(mn-1) e_n

are exactly a basis of the direct sum, and T^(mn)e_n=0. Thus M is the
regular module over k[t]/(t^(mn)), with

    End_Q(M) isomorphic to k[t]/(t^(mn)).

Its radical has nilpotence index exactly mn. The input radical has
index n, and the largest fibre has m vertices. This is an algebraic
witness of sharpness over every field. For m=1 the same equality is
already attained by the identity winding of k[t]/(t^n).

## 4. Consequences for composition of constructions

If a first construction gives End(X)/J(End(X))=k and J(End(X))^n=0,
the winding theorem can now use X directly once its geometric hypotheses
are checked. It does not require End(X)=k. Repeated applicable windings
with fibre sizes m_1,...,m_r preserve the residue algebra and give the
bound n m_1 ... m_r. The theorem also preserves a residue division
algebra different from k.

For example, this makes the output condition of the socle-quotient
construction a sufficient endomorphism-algebra input for a subsequent
winding. It does not assert that every socle quotient admits the necessary
labelled diagram, or that the matching hypotheses persist automatically
under composition.

The diagonal map generally becomes an algebra homomorphism only after
passing to R/J(R). We have not asserted a homomorphism E -> R or a split
extension of R itself; those stronger properties require additional input.

## Canonical implications

Claim 2 is strengthened from brick input to local endomorphism algebra
with nilpotent radical, retaining the matching and symmetry hypotheses.
Its former statement is the case R=k and n=1. The explicit cycle proves
the new exponent sharp. The main large-indecomposable theorem is unchanged.

This is an agent proof, not owner-checked. It makes the transport result
applicable to outputs already carrying nilpotent endomorphisms, but does
not remove the remaining structural covering input. No manuscript edit
or literature novelty assertion is made.
