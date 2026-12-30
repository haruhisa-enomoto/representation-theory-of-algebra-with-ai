# The stable reflection and right Hom relations on torsionless modules

Date: 2026-12-20T10:43:12+09:00
Agent: Codex /root and /root/hom
Status: proved/agent. No independent audit or owner check.

For a complete hereditary pair (C,V) with basic core T, write
p=s(A), i=|T| and r=(p+i)/2. In this note assume A and End_A(T)
are split basic over a field k. Use left modules. Write h(X,Y)
for the k-dimension of Hom and h̲(X,Y) for its dimension modulo
maps through projectives. Put

    ρ(X) = ⋂ ker f,          f:X→A.

Vanishing of ρ means that X is torsionless, i.e. it embeds in
a finite sum of projectives.

**Theorem.** Suppose p>i. Every finite list of indecomposables
containing the projectives and closed under summands of the left
adjoint W of an exact special precover F has ordinary Hom matrix
of corank at least p−r. If k is finite, then among torsionless
members of C there are persistent **right** relations. More precisely,
fix any finite list of ambient tests and any finite exclusions. Every
sufficiently large finite set B of allowed indecomposables there,
ordered by inclusion, has at least p−r independent rational columns c
such that

    Σ_X c_X [X] = 0 in ℚ ⊗ K₀(C),
    v_c(M) := Σ_X c_X h(M,X) = 0

on the whole set and on all the prescribed tests. In the finite-field
proof one may start with all the C-objects without projective
summands up to a bound on h̲(−,G⊕T), where G is the sum of the
minimal C-precovers of the simples. Arbitrary torsionless additions
are allowed without that bound.

The adjoint reflection, the one-sided list test and the first use of
stable Hom as a bound for quotients are due to /root/hom. The
restriction by ρ and the persistence assertion are due to /root.

## Reflection modulo projectives

Use the [exact special precover](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
with sequence 0→D→F→Id→0. By the
[adjoint argument](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md),
W takes all modules into C, W X is X up to an extra projective
on C, and F X is X up to the extra summand D X in add T there.
Write Q for the left adjoint of D. There is a natural map
ι_M:M→W M with cokernel Q M by adjunction.

For X in C the restriction Hom(W M,X)→Hom(M,X) is onto, since
F X→X splits. It induces an isomorphism on Hom modulo projectives.
Indeed any map whose restriction factors through a projective
can be corrected by such a factorization on W M, using the same
surjectivity for that projective. The remaining map factors through
Q M. All maps Q M→X lift to a projective cover P_X→X. To see this,
the exact functor D carries its kernel sequence to a split sequence
in add T, so Hom(M,D P_X)→Hom(M,D X) is onto.

In particular, for every conflation L→U→N in C the dimension

    d(M) = h(M,L) − h(M,U) + h(M,N)

satisfies d(W M)=d(M). In fact d(M) is the cokernel dimension on
applying Hom(M,−) to U→N, unchanged on using Hom modulo projectives.
The reflection gives the assertion by naturality.

## The lists

On any finite list in C containing the projectives impose the
class equation on columns and vanishing of v_c on the list. The
class equation costs at most r conditions by the
[exact ranks](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
It gives all p projective rows for free. Also D on C takes values
in add T and carries conflations to split sequences, so
Σ c_X[D X]=0 even in the split group of add T. Consequently

    v_c(W M) = v_c(M)

for all M by adjunction. This proves the first assertion by using
the C-part of any W-closed list and zero coefficients on the rest.

Any fixed tests can be imposed on the C-list by including the
summands of their W-images. Finite exclusions can also be enforced
by fixed tests. Indeed the three-test construction of
[claim 79](2026-12-16-065356-extensions-and-support-of-hom-relations.md)
applied over the opposite algebra to the dual modules isolates the
coefficient of each prescribed indecomposable.

## Quotients inside ρ

Suppose k is finite. Put w(M)=h̲(M,G⊕T). For X in C without projective
summands, h̲(X,G) bounds the sum of the dimensions of Hom from X to
the simples. In fact maps lift to their precovers, and a map from
X to a simple through a projective is zero, since any map to an
indecomposable projective has image in its radical. Thus w controls
the dimension of X by the projective cover.

If 0≠S⊆ρ(X) for X in C, then

    w(W(X/S)) = w(X/S) < w(X).

Precomposition with the quotient induces an injection on Hom
modulo projectives into every target. Indeed any factorization
through a projective already kills S in its first map. For strict
decrease, some map X→T is nonzero on S by the relative injective
embedding. Its class cannot come from X/S.

Take the finite set of indecomposables in C with w≤n, and add
any finite list of torsionless indecomposables in C. Finiteness
of the starting set follows from the dimension bound and finiteness
of k, treating the projectives separately. Choose n large enough
for all fixed tests and exclusions above. Suppose a column c as
above has support containing an X with ρ(X) nonzero. The sum of
the ρ-spaces of the support is a nonzero module over the endomorphism
ring of its direct sum by functoriality. The radical is nilpotent,
so there is some X in the support with a nonzero submodule of ρ(X)
killed by every radical map from X to any support member. Indeed
take the common kernel of the radical, decompose by the primitive
projections and use that all maps are A-linear. Choose a simple
submodule S there.

All support maps out of X except its automorphisms now kill S.
It follows that

    v_c(X) − v_c(X/S) = c_X dim_k(End(X)/rad).

But X had w≤n, since all additional vertices have zero ρ. The
summands of W(X/S) are on the list by strict decrease, so both
terms on the left vanish. This contradiction proves that every
column is supported on torsionless objects. Discarding all the zero
coordinates, including the excluded ones, proves persistence.

## Canonical implications

The right relations for p>i allow arbitrary finite enlargements
by torsionless test modules in C. The argument does not require
their embeddings in projectives to have cokernels in C. The
quotient estimate uses containment in ρ, which leaves the next
step on torsionless modules open.
