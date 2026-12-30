# Finite windows and maps between regular components

Date: 2026-12-20T16:08:23+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Keep [the wild quiver, meshes and bounded tests](./2026-12-20-160705-bounded-tests-detect-finite-support-in-wild-type.md).
Choose a nonempty finite set of distinct regular components C_i,
with quasi-simples S_{i,j} and intervals X_i[a,b]. Use the grids
from the bounded tests note. For brevity put

    Y_n = ⊕_i X_i[−n,n],          ω = ⊕_i ω_{C_i}.

The point of this note is to describe which finite-dimensional
linear maps appear on ω(G) and which subspaces of ω(G) can
be obtained from subobjects of G. All modules in the proof are finite.

## 1. Maps visible on an interval

Let a≤d. For large n consider

    Hom(X_i[−n,n], X_j[−n,n]) → Hom(X_i[a,n], X_j[−n,d]),             (1)

given by restriction and projection. This map is surjective for
every n with −n≤a≤d≤n. As n increases, the spaces on the right
are included in each other by precomposing with the projection
and postcomposing with the inclusion. Their stable value W_{ji}(a,d)
has dimension

    Σ_{p≥a, q≤d} hom(S_{i,p},S_{j,q}) − 1_{i=j}(d−a).                (2)

Indeed for intervals [l,r],[c,e] their Hom dimension is the sum
of the Hom dimensions between the individual quasi-simples, with
the following subtraction if i=j:

    #((l,r] ∩ [c,e] ∩ ℤ) + 1_{c≤l≤r<e}.                              (3)

First use the [mesh identity](./2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md) in the target and then
its dual in the source, where the exceptional term for Hom(−,Z)
is the left term of the almost split sequence. This gives (3).
For (1) first restrict in the source. The kernel consists of maps
from the quotient X_i[−n,a−1] to the full target. The subtractions
in (3) for full source, quotient and restricted source, in case
i=j, are 2n, a+n and n−a respectively. Thus restriction is onto.
Next project in the target. The kernel consists of maps from
the restricted source to X_j[d+1,n]. Here the subtractions for
target, kernel target and projected target are n−a, n−d and d−a.
This proves surjectivity, including the cases of empty kernels.
The infinite sum in (2) is finite by

    hom(S_{i,p},S_{j,q}) ≤ const_{ij} ρ^(q−p),

from the [regular Hom estimate](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).
This proves stabilization. The same lifting argument works with
any common surrounding interval in place of [−n,n].

For G in N, identify G(Y_n)=ω(G) by the grids for large n.
Then the image of End(Y_n) on ω(G) is eventually a constant
subalgebra E_G. Indeed choose a sufficiently negative and d
sufficiently positive that all needed grid maps are isomorphisms
on G for left endpoints ≤a and right endpoints ≥d. The action
of a map in (1) is computed by applying G to its image on the
right using these isomorphisms. Equations (1) and (2) give
the assertion, also for any finite direct sum of tests.

## 2. Regular modules that generate and separate tails

Two facts about trace will be useful. For any integer d we can
find a regular V with

    Hom(V,S_{i,q})=0 for all q≤d,
    tr_V X_i[l,r] = X_i[l,r] whenever l is sufficiently large.       (4)

The trace tr_V Z is the sum of all images V→Z. Also, for any d
we can find a regular T such that

    X_i[l,r] embeds into a sum of copies of T whenever r≤d.             (5)

In the other direction, for any a one can choose T cogenerating
all sufficiently negative intervals and satisfying
Hom(S_{i,p},T)=0 for p≥a, by the dual of (4).

Here is the construction. Write A for the regular left module
of the algebra and I=D_k(A_A). We show that, as needed, we can
choose regular middle and remaining terms in

    0→A→V→V'→0,                 0→T'→T→I→0,

with V, respectively T', having no maps to S_{i,q} for q≤d
(respectively q≤d+1). The first sequence gives generation for
large l by Ext¹(V',X_i[l,r])=0. The second gives (5) since
Ext¹(X_i[l,r],T')=0 for r≤d and I is an injective cogenerator.

Use the derived translation, and fix a positive integral vector z
strictly inside the fundamental region, with a regular module Z
of vector z, as in the proof of the regular Hom estimate. Choose
m large enough that Hom(Z,S_{i,q−m})=0 for q≤d+1. Let P be either
τ^(−m)A or τ^(1−m)A. It is a preprojective module with Ext¹(P,P)=0.
For a sufficiently large integer t we claim there is a sequence

    0→P→U→U'→0

with U and U' regular, U of vector tz, and Hom(U,S_{i,q−m})=0
for q≤d+1.

Indeed both tz and tz−dimvec P are strictly inside the fundamental
region with strictly positive entries, so both have nonempty open
sets of indecomposable regular representations by the split-locus
argument in the regular Hom estimate. In Rep(tz) restrict to the
open set Ext¹(P,U)=0. This contains the regular open as well as
the split sum of P with a general regular quotient. Maps P→U form
a vector bundle there by the Euler formula, so their total space
is irreducible. Inside it the injective maps with quotient in the
specified open form a nonempty open by the split example and local
frames on the quotient. We can therefore impose also that U be
in the regular open. For regular U all but finitely many of the
desired Hom vanishings are automatic uniformly in this vector
by the regular Hom bound. The remaining finitely many open
conditions on U are simultaneously nonempty by Z^t and hence
can also be imposed. This proves the claim.

Apply τ^m in the derived category. The first choice of P gives
the first sequence. The second choice gives the second sequence
after rotation, since τA=I[−1]. Translation on regulars gives
the required vanishings. This proves (4) and (5).

In particular ω_{C_i} is nonzero. Take a regular V generating
all sufficiently positive intervals, fix c large enough for
generation on [c,n], and take T as in (5) for d=c. The functor

    P_{V,T}(Z) = tr_V Z / (tr_V Z ∩ ⋂_{f:Z→T} ker f)                  (6)

with underlying k-spaces belongs to N. It is coherent by
evaluation from V⊗Hom(V,Z) and into T⊗D_k Hom(Z,T), the latter
coherent by an injective copresentation of T. It has zero size
at both endpoints by regularity of V,T and AR duality, or by the
two opposite eventual Hom vanishings on one orbit and additivity
of normalized sizes. On X_i[−n,n] the trace contains X_i[c,n].
Its image under projection to X_i[−n,c] contains S_{i,c},
and this target embeds in a sum of copies of T. This gives
a nonzero value in (6) for large n.

## 3. Subspaces from subobjects

**Theorem.** For G in N, the subspaces of ω(G) coming from
subobjects in N are precisely its E_G-submodules. This holds
simultaneously for every finite set of components as above.

Necessity follows by naturality. For sufficiency it is enough
to realize E_G x for x in a single summand ω_{C_i}(G), since
the component idempotents belong to E_G and sums of finitely
many subobjects suffice.

Use (2) of the bounded tests note, with L there and T₀=τW, so
there is an actual map B_L→G inducing surjections on regulars
and an embedding G|R→D_k Hom(−,T₀)|R. Choose a,d as in §1 with
Hom(L,S_{i,p})=0 for p<a and Hom(S_{j,q},T₀)=0 for q>d
for every j. Take V as in (4) for this d. Choose b≥d so large
that V generates intervals starting at b+1 and
Ext¹(L,S_{i,q})=0 for q>b. In U=X_i[a,b] represent x by a
map f:L→U. For n large f lifts to X_i[a,n] by the Ext vanishing.
After inclusion into X_i[−n,n] this gives a representative f_n
of x in the grid identifications.

For any module Z take the following subspace of Hom(L,Z):

    {z : L→Z | the map L→Z/tr_V Z induced by z factors through f}.

It is a coherent subfunctor. Indeed take the preimage of the
image from Hom(U,Z/tr_V Z), using the coherence of the trace
and the kernel description of Hom. Let K be its image in G.
It contains x upon applying ω, since X_i[b+1,n] lies in the
trace and the projection of the lift to U equals f.

Conversely take such a z with target X_j[−n,n]. All maps from
V to X_j[−n,d] vanish. Hence the projection of z to X_j[−n,d]
has the form h f with h:U→X_j[−n,d]. Compose h with the
projection from X_i[a,n] to U and use (1) to lift the result
to a map w:X_i[−n,n]→X_j[−n,n]. Now z and w f_n agree after
projection to X_j[−n,d]. Applying G to this projection gives
an isomorphism by choice of d. Thus the image of z in G equals
G(w)x. We obtain ω(K)=E_G x, as required.

## 4. All the windows are visible

The spaces W_{ji}(a,d) are also recovered from the actions on
bounded tests. More precisely, for any fixed a≤d a single test
can be chosen so that for large n any map on Y_n acting by zero
on it has zero image in every (1).

Choose V generating all intervals with left endpoint ≥a and T
cogenerating all intervals with right endpoint ≤d. Existence of
V is the dual of (5). For (6), if the map acts by zero, its
restriction to X_i[a,n] lands in the common kernel of all maps
to T. The projection to X_j[−n,d] therefore kills this restriction.
The converse control, with a,d chosen for a given test, was
proved in §1. These two implications give cofinal systems of
linear conditions on maps.
