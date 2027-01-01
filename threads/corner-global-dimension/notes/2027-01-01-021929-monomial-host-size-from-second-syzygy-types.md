# Bounding the number of extra vertices for all monomial algebras by second syzygy types

Date: 2027-01-01T02:19:29+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=kQ/I be any finite-dimensional split basic monomial algebra over
any field. Let s be the number of nonprojective indecomposable summand
types of second syzygies of finite right modules. Then

    n₂(R) − n(R) ≤ 2ˢ − 1.

Thus the minimum number of extra vertices cannot grow unboundedly for
monomial algebras with fixed s, even if their dimensions and numbers of
simple modules grow. The opposite side gives a second bound. We prove
a more precise estimate by chains of continuation sets. This extends
the [quadratic monomial compression](2026-12-05-001942-schur-corners-flags-and-quadratic-monomials.md#compressing-quadratic-monomial-algebras).

Use traversal-order products. Remove zero arrows and call a path legal
if it is nonzero in R. Include each trivial path. For a legal path w
ending at i define

    T(w) = {p starting at i : wp is legal}.

For each i let Sᵢ consist of the distinct proper subsets T(w) of T(eᵢ)
for paths w ending at i with this property:

    w is a nonempty minimal right annihilator of a legal path u,
    meaning uw is zero but uw' is legal for every proper prefix w' of w.

Write sᵢ=|Sᵢ|. We show

    n₂(R) ≤ Σᵢ 2^(sᵢ),            Σᵢ sᵢ ≤ s.

Indeed wR is a summand of the kernel of the map of vertex projectives
given by u. The kernel is the direct sum of the right ideals of all the
minimal right annihilators, by the path basis. This is a second syzygy
since u has positive length and the image uR has simple top. The ideal
wR is indecomposable with simple top at i and is nonprojective precisely
when T(w) is proper. Isomorphic such ideals have equal continuation sets:
an isomorphism takes a generator to a nonzero multiple of the other
generator plus radical terms. Multiplication by a legal continuation of
the latter cannot cancel its lowest-length term. Apply the inverse for
the other inclusion. This proves the second inequality and explains why
only the specified types are counted.

## A host with vertices given by chains

The construction begins with a variant of the
[append and delete host](../../self-orthogonal-pathologies/notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md).
For every legal word w ending at i take the chain C(w) of the sets T(v)
for suffixes v of w, starting with T(eᵢ), ending with T(w) and omitting
repetitions. The sets are nested by inclusion, largest first. Use a
single vertex for each distinct chain. Write D≼C if D is an initial
segment of C. Every nonempty initial segment of C(w) is C(v) for some
suffix v of w. The one-entry chains are called roots.

For a chain C=C(w), a path p is allowed at C if wp is legal. In that
case put C·p=C(wp). This depends only on C and p. In fact the new chain
consists of C(p) followed by the successive sets

    T / p = {q : pq∈T}       for T in C,

again omitting repetitions. In particular if D≼C then every p allowed
at C is allowed at D and D·p≼C·p.

Define an algebra B by a basis of paths from C to D indexed by all p
allowed at C with D≼C·p. A trivial path label thus allows any initial
segment as target, with the identity when the target is C. Multiply
composable basis elements by concatenating their labels when the
concatenation is allowed at the starting chain, and by zero otherwise.
The preceding initial-segment property makes the product well defined.
It is associative since allowance of the whole word implies allowance
of each intermediate product at the required chain, and either nonzero
bracketing requires allowance of the whole word. This finite algebra is
split basic. The nonidentity basis elements span a nilpotent ideal:
a nonzero product has bounded total path length, and consecutive
nonidentity steps of length zero strictly shorten chains.
The corner on the roots is R, by the unique basis element for each
legal path between them.

Write P_C for the right vertex projective at C. The subspace of P_C
on nonempty path labels is a projective submodule

    L_C = ⊕_{a allowed at C} P_{C·a},

where a runs over single arrows. The embedding prefixes a, and the
direct sum follows from the basis. For a root this is the radical.
Otherwise write C⁻ for C with its last entry removed. Prefixing by
the length-zero step C→C⁻ and adding the inclusion gives an epimorphism

    P_{C⁻} ⊕ L_C → rad P_C.

Its kernel projects isomorphically onto L_{C⁻} in the first component.
Indeed all nonempty labels in P_{C⁻} map into L_C or to zero, while
its length-zero basis goes injectively to the nonidentity length-zero
basis in P_C. This proves gl.dim B≤2 by the simple resolutions.

## Keeping only the necessary chains

Retain the roots and the C(w) with w a minimal right annihilator as
above. Call this set of chains D and its idempotent f. Every nonempty
suffix of a minimal right annihilator is itself a minimal right
annihilator: transfer the discarded prefix to the path on the left.
Thus D is closed under initial segments. At i its chains consist of
T(eᵢ) followed by a strictly decreasing subset of Sᵢ, so there are at
most 2^(sᵢ) of them.

We prove that fBf still has global dimension at most two. For a map

    h: ⊕ᵢ P_{Mᵢ} → ⊕ⱼ P_{Nⱼ}

with all Mᵢ,Nⱼ retained, its B-kernel K is projective. We show its top
is supported on D. This suffices: each projective presentation over fBf
lifts to such a map and the restricted kernel is then projective.

Fix an omitted chain Z. A basis vector of the domain at Z consists of
an index i and an allowed path p with Z≼Mᵢ·p. The label p has positive
length since Mᵢ and all its initial segments are retained. Split any
element of K at Z according to the last arrow a of its labels. Each
part still belongs to K, since h acts by prefixing paths or by zero.
Fix one such part and write its nonzero terms as r=(i,p'a) with
nonzero scalar coefficients. Put Eᵣ=Mᵢ·p'. Thus Z≼Eᵣ·a.

Write each matrix entry of h as a sum of basis elements with their
coefficients, and consider a term q:Nⱼ→Mᵢ in that entry. We use the
following observation:

    If qp' is allowed at Nⱼ, then qp'a is also allowed there.

Indeed Eᵣ≼Nⱼ·(qp') by the initial-segment property. Choose a word w
representing this latter chain and a suffix v of w representing Eᵣ.
If the assertion failed, wa would be forbidden but va would be legal.
Then va would be a minimal right annihilator of the prefix of w left
after removing v, since w is legal. Hence Eᵣ·a=C(va) would be retained,
as would its initial segment Z, a contradiction.

Group the terms r by the connected components of the following graph.
Join two terms if their nonzero outputs under h share a basis coordinate
(j,qp'a), using the individual nonzero matrix coefficients. Outputs
of distinct components are disjoint, so each component separately has
image zero. For adjacent terms the chains Eᵣ are comparable: both are
initial segments of the same chain Nⱼ·(qp'), since the common output
word has a unique prefix after removing its last arrow. In each component
a chain E of least length is therefore an initial segment of every Eᵣ
in that component. To see this, follow a path from a shortest chain:
an extension preserves this initial segment and a shortening cannot
remove it without going below the minimum length.

For the chosen component replace each coordinate (i,p'a) by (i,p')
at E with the same coefficient. This gives a vector in the domain at E
since E≼Eᵣ. The new vector is in K. Indeed the nonzero outputs are
exactly the previous nonzero outputs with the last a removed, by the
observation, and all cancellations are preserved. Since E is itself
one of the Eᵣ, there is a basis element E→Z labelled by a. Multiplication
by this element recovers the component at Z. It is a radical element.
Summing over components and final arrows proves K at Z is contained
in K rad B, as required.

This proves the first inequality. Finally
Σᵢ(2^(sᵢ)−1)≤2^(Σᵢ sᵢ)−1 by expanding the product of the 2^(sᵢ),
which proves the stated bound.

## Canonical implications

CGD-026(a) has a negative answer to unbounded growth at fixed second
syzygy count for the full monomial class. The same construction gives
an upper comparison for CGD-026(b) by the number of realized chains
of active continuation sets, with no restriction on relation lengths.
No optimality of the exponential bound is asserted.
