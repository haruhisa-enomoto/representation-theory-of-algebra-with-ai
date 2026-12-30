# Automatic continuity of torsion lattice quotients over every field

Date: 2026-12-22T04:59:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let L=tors A for a finite-dimensional algebra over any field k.
Use ordinary lattice congruences and binary lattice maps unless
otherwise specified. Give L the topology of finite membership
tests. It is compact Hausdorff since torsion classes are defined
inside the product of copies of {0,1} by finitary closed
conditions. The finite quotients below have the discrete topology.

## The dichotomy

The following are equivalent.

1. A is E-finite.
2. Every congruence of L is determined by the covers it
   contracts, in the interval sense of DIRRT.
3. Every congruence of L is complete.
4. Every congruence of L is closed in L×L.
5. Every finite lattice quotient of L is continuous.
6. Every finite lattice quotient of L preserves arbitrary
   joins and meets.
7. Distinct finite-index congruences of L contract different
   sets of covers.

In the E-finite case **every quotient** is separated by
continuous finite quotients of L and is profinite with its
quotient topology. All congruences are classified by forcing
ideals of the brick labels.

If A is E-infinite, write κ=max(|k|,ℵ₀). There are

    2^{2^κ}

different congruences with one fixed finite quotient up to
isomorphism, all contracting the very same covers, all
incomplete. This is the maximum possible cardinality even
for arbitrary binary relations on L.

The forward implication uses the [calculation on all
intervals](2026-12-22-045741-ordinary-congruences-of-torsion-intervals-and-their-complete-closures.md). The finite quotient part of
the converse will use the [curve of bricks](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md)
and a bound over varying centers, since bounded ordinary
dimensions need not suffice.

## Keeping one brick in a small quotient

Here are the finite quotients used in both directions. The
recursive construction is [ringel-brick-chain-filtrations
Claim 26](../../ringel-brick-chain-filtrations/notes/2026-10-03-020536-core-finite-completion-proof.md)
(proved/agent). We give the details for the size issue.
Suppose a nonzero finite module B admits the commuting action
of a field F over k, with dim_F B≤d. There is a continuous
complete finite quotient retaining membership of B and of
size bounded in terms of **d alone**. Retaining membership
means that B∈x can be read off from the image of x as a set
test. The test itself need not be a lattice map.

For a module Z include all the actual solid submodules and
their quotients, repeating recursively on proper nonzero
cuts. Here U is solid in Z when Hom_A(U,Z/U)=0, equivalently
it is a torsion part of Z. Every such U is fully invariant
and hence an F-subspace if Z has an F-action. It is solid
over A_F. By [Enomoto, the solid submodule bound, source
lines 652–673](https://arxiv.org/abs/2609.10217v2) the number
at any node is at most

    D(d)=Σ_{s=0}^d binom(d,s) 2^{s(d−s)}.

Use the opposite algebra for left modules. All descendants
retain the field action and along each proper step the
F-dimension decreases. Thus starting at B gives a set E
of at most Σ_{i=0}^d (2D(d))ⁱ modules including zero if
needed (one can just omit zero everywhere).

Take the membership vector x∩E. For each Z∈E its torsion
part and free quotient lie in E. Hence x∩E and x^⊥∩E are
mutual Hom annihilators in E, detected by the nonzero
torsion part or free quotient on failure. Thus the vector
determines also the free vector. Arbitrary intersections
on the torsion side give meets and the intersections on
the free side give joins. We have a continuous complete
quotient of size at most 2^{|E|} as required.

## Cover labels and closed congruences

Use the [DIRRT results](https://arxiv.org/abs/1711.01785v4),
in particular the description of the labels in an interval
(source lines 1427–1454), forcing equivalence precisely by
brick type (lines 1569–1614), and the forcing-ideal theorem
(lines 1025–1030, 1212–1240). A label of a cover in [v,w]
is a brick in w∩v^⊥, and each such brick occurs. In particular
its membership differs at the endpoints of that cover.
An ordinary congruence contracting one occurrence contracts
them all.

A quotient retaining membership of B keeps every B-cover.
If its defining membership list E is finite, the retained
labels are finite in number. For a direct argument, let
v⋖w be a retained cover with label C. For some Z∈E one has
Z∈w∖v. Then Z/τ_v Z is nonzero and in Filt C by DIRRT.
The quotient Z/τ_v Z is among the finite cut list. A nonzero
module in Filt C determines C. Indeed the composite through C
of a last quotient and a first inclusion has image C, which
belongs to every wide category containing that module.
The only brick in Filt C′ is C′, by the same endomorphism.
This proves the finiteness assertion. For an arbitrary
membership list one can complete it recursively as above.

In particular only finitely many labels force a given B
by taking the finite quotient at B. If Θ is arrow-determined
and keeps B, all labels forcing B are kept by Θ. The
congruence retaining just this finite forcing-closed
neighborhood on the retained side exists by DIRRT,
since its complement is closed under forcing. It contains
Θ and has a continuous finite quotient. Indeed for any
arrow-determined congruence with finite retained set S,
membership of S determines the quotient value. If x and y
agree on S, no cover in [x∧y,x] or [x∧y,y] can have label
in S, proving equality. Every pair distinguished by Θ is
distinguished by one of these coarser finite quotients,
by choosing a retained cover in [x∧y,x∨y]. Thus Θ is
closed. Its quotient embeds as a closed sublattice of
a product of finite lattices by compactness. The same
argument applied to equality also gives profiniteness
of L itself.

### A numerical restriction on forcing over any field

If C forces B and C≠B, then

    endolength(C) < endolength(B).                              (1)

Indeed in the construction at B all cut descendants carry
the action of D=End_A(B), a division ring, even if only k
was used to bound the list size. As C is retained, a
nonzero descendant N belongs to Filt C. The intrinsic
socle Cᵃ of N there is invariant under D. On Hom_A(C,Cᵃ)
of dimension a dimₖ End_A(C), the D-action is unital.
Hence a dimₖ End_A(C)≥dimₖ D. Also

    a dimₖ C ≤ dimₖ N < dimₖ B,

since equality of the latter two dimensions would give
N=B and B∈Filt C. Dividing proves (1). No claim that
D itself embeds into End_A(C) is needed.

## The E-finite direction

By [the ordinary congruence theorem](2026-12-22-045741-ordinary-congruences-of-torsion-intervals-and-their-complete-closures.md),
every congruence is arrow-determined and complete. The
preceding construction therefore gives all the closedness,
finite-quotient and profiniteness assertions. In particular
closedness implies continuity for a finite quotient since
its finitely many fibers are closed and hence also open.

## A family of finite quotients in E-infinite type

Use the [curve](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md). Its closed
simples contain a semibrick (B_i)_{i∈I} of size κ, with
dim_{F_i} B_i bounded, where F_i is its own endomorphism
center. Thus there is a fixed finite lattice Q and a fixed
subset C⊆Q, after thinning to κ indices, and continuous
complete surjections

    q_i:L→Q,       q_i(x)∈C  iff  B_i∈x.

Indeed there are only finitely many lattice tables of the
bounded size, up to relabeling. For every ultrafilter U on
I take the pointwise ultralimit q_U into this finite target.
This preserves binary operations. For S⊆I put
x_S=tors{B_i:i∈S}. Then

    q_U(x_S)∈C  iff  S∈U,

since S is exactly the trace of x_S on our semibrick by
orthogonality. Distinct ultrafilters give distinct maps.
If U is nonprincipal, x_I is the directed join of the x_S
for S finite. Their q_U-values have a greatest member among
them by directedness and finiteness. It lies outside C,
whereas q_U(x_I) lies in C. Thus even the surjection onto
the finite image fails to preserve directed joins. It is
discontinuous since that directed system converges in
finite membership tests. Its kernel is neither complete
nor closed, and cannot be arrow-determined by DIRRT.

For the count, a set of size κ has 2^{2^κ} ultrafilters.
Here is the standard independent-family argument. Use as
index set the pairs (E,H) with E a finite subset of κ
and H a subset of the power set of E. For each X⊆κ take
the event X∩E∈H. Every finite pattern on distinct X can
be realized by first distinguishing them on E. Thus every
total assignment of bits extends to an ultrafilter.
Discard the κ principal ultrafilters. Each kernel accounts
for only finitely many maps to Q. There are at most 2^κ
possible sets of contracted brick labels, since finite
matrices give at most κ brick types. We may therefore
require the same contracted covers and quotient type
and still retain 2^{2^κ} kernels. Explicitly, the binary
functions on a set of size 2^κ cannot be covered by
2^κ smaller families. Partition the domain into 2^κ blocks
of that size and on each block avoid the restrictions
of the corresponding family.

Finally |L|≤2^κ by the same count on finite modules.
This proves the upper bound, the sharp dichotomy and all
the equivalences.
