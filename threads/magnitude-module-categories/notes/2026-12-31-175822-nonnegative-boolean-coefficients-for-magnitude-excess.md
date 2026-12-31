# Nonnegative Boolean coefficients for the magnitude excess

Date: 2026-12-31T17:58:22+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a basic finite-dimensional representation-finite algebra over an
algebraically closed field k. Use right modules. For a subset S of the
primitive vertices, write A_S for the quotient killing their complement.
Let χ denote the sum of entries of the inverse Hom-dimension matrix on
indecomposables, and σ(A)=χ(mod A)−|ind proj A|.

**Theorem.** The unique coefficients in

    σ(A_S) = ∑_{T⊆S} μ_A(T)

are nonnegative integers. This proves Claim 31, including nonnegativity of
all higher mixed differences. For directed A the proof gives labels T
whose multiplicities are exactly these coefficients.

## 1. Subspaces and induced subposets

For a finite poset P write P-sp for its category of spaces W with
increasing subspaces W_t. Assume this category has finite representation
type. For every induced subposet U the same holds, since extension by
W_t=∑_{u∈U, u≤t} W_u is fully faithful. Write K_D for the line with
support the upset D. We use [Claim 43](2026-09-22-180649-general-theory-inside-the-magnitude-proof.md),
parts 4–5. The AR quiver has source K_∅, sink K_P and common directed
path length L(P) from source to sink, and

    ε(P) := χ(P-sp)−1 = L(P)−|P|.

We prove that there is a multiset of subsets of P for which ε(U) counts
the members contained in U, for **every** U⊆P.

The width is at most three. Four incomparable points would allow four
distinct labelled lines in a plane with varying cross ratio, giving
infinitely many indecomposables. Choose a maximal point p. Differentiate
at p by removing p and adjoining a point a∨b for each unordered pair
a,b such that p,a,b are pairwise incomparable. Retain the other points as
singletons. Order singleton and pair labels by

    D ≤ F  iff  every d∈D satisfies d≤f for some f∈F.

Call this poset P^p. The Nazarova–Roiter differentiation theorem in the
form of Kleiner–Reitenbach, [arXiv:1109.4157v2](https://arxiv.org/abs/1109.4157v2),
subsection *Differentiation with respect to a principal ideal*, theorem
with source label `prinideal4` and its corollary, identifies P^p-sp with
the additive quotient of P-sp by spaces with W_p=0. The hypothesis holds
since the points outside ↓p have width at most two. The functor has
ambient space W_p, subspaces W_t∩W_p and (W_a+W_b)∩W_p. In particular
K_{ {p} } and K_P go to the source and sink of the new category.

An additive quotient by a set of indecomposables preserves irreducible
spaces between the remaining ones, since the factorization ideal there
lies in the square of the radical. The new category has strictly fewer
indecomposables since at least K_∅ disappears. The arrow K_∅→K_{ {p} }
is irreducible. Indeed in a factorization with composite 1 on the
ambient lines the last functional kills all subspaces other than W_p.
If it kills W_p too it retracts the first map, and otherwise a vector
in W_p gives a section of the last map. Lifting a source-to-sink path
in P^p-sp and adjoining this arrow gives

    L(P)=1+L(P^p),    ε(P)=# adjoined points + ε(P^p).           (1)

Iterate to the empty poset. Keep a separate label on each point, initially
its singleton in the original P. Give each newly adjoined point a∨b the
union of the current labels of p,a,b. Record one copy of this union at
each birth. For fixed U⊆P, retain at every stage just the points labelled
by subsets of U. When p is absent, the restricted poset is unchanged.
When p is present, it is still maximal and the restricted step is precisely
differentiation there. This follows from the displayed order criterion,
which only compares points of the two singleton or pair labels. Thus
(1) for U counts precisely the recorded copies contained in U, as claimed.

## 2. A source in the directed case

Suppose A is representation-directed. Then every indecomposable has
endomorphism ring k, and its ordinary quiver is acyclic, since ordinary
arrows give nonzero radical maps between indecomposable projectives.
Choose a source e. Set B=A/AeA and M=rad eA, a B-module. Write H=Hom_B(M,−).
A right A-module is a triple

    (V,X,f:V→H(X)),

with X a B-module, V a k-space, and morphisms (a,b) satisfying
H(b)f=f'a. The B-modules have V=0.

Call an indecomposable X of B active if H(X)≠0. Then dim H(X)=1.
Indeed the triples (k,X,u) with u≠0 are indecomposable and their
isomorphism types distinguish lines in H(X), since End X=k. Choose
a generator u_X of each nonzero H(X). The active modules form a poset P,
where X≤Y if some X→Y acts nontrivially under H. Composition proves
transitivity and directedness gives antisymmetry.

The opposite of the additive quotient D=(mod A)/[mod B] is equivalent
to P-sp. To see this, split X into indecomposables and write f as rows
indexed by copies of active modules, using the chosen generators. Take
V* and at t∈P the span of all rows indexed by s≤t. A map a occurs in
an A-morphism precisely when its dual preserves these subspaces. Indeed
the matrix entries of b can induce arbitrary scalars from s to t for s≤t,
and all other induced entries vanish. A map with a=0 factors through the
target's B-submodule (0,X',0). Finally, picking spanning sets at each t
realizes every P-space. This proves the equivalence and thus
χ(D)−1=ε(P).

We need a further property specific to directedness.

**Lemma.** Every map between active modules on which H vanishes factors
through a sum of inactive modules. In particular the irreducible maps of
B between active modules occur with multiplicity one exactly along the
covers of P, and H is nonzero on each such irreducible map.

**Proof.** For active X write N=im u_X. We show X/N has no active
summand. Suppose W is one, and let g:X→W be the induced epimorphism.
Then H(g)=0, W is smaller than X and directedness excludes W→X nonzero.
If X and W are incomparable in P, the triple
(k,X⊕W,(u_X,u_W)) is indecomposable. Indeed an idempotent on it has
both diagonal entries on X⊕W equal to the scalar on k, and its remaining
off-diagonal part is strictly triangular. There is now a cycle of
nonzero nonisomorphisms

    (k,X,u_X) → (0,W,0) → (k,X⊕W,(u_X,u_W)) → (k,X,u_X),

using g, inclusion and projection. Thus X<W.

Exactly one indecomposable summand M_j of M contributes to H(X).
Since X<W, some M_j→W is nonzero. On the other hand
Ext¹_B(M_j,N)=0. Each indecomposable summand N' of N receives a
nonzero epimorphism from M_j. A nonsplit extension of M_j by N'
would give a chain of nonzero nonisomorphisms from N' back to M_j.
Indeed in a nonsplit short exact sequence both maps have radical
components, and a middle summand with nonzero component to M_j must
receive a nonzero component from N', since otherwise the middle
summand injects as a direct summand of the cokernel. This contradicts
directedness, also when N'≅M_j. Hence all maps M_j→X/N lift to X.
Each lift is a multiple of the component of u_X, so all such maps vanish.
This contradicts the summand W.

Every H-zero map out of X kills N, proving the factorization. The
quotient by inactive indecomposables is therefore the additive hull of
the linearized poset P, via H. Irreducible spaces between the active
objects are unchanged by this quotient. This proves the lemma. ∎

## 3. Exact contribution at a source

For each indecomposable B-module Y let X→U→Y be its sink sequence, with
X=τ_B Y for nonprojective Y and 0→rad Y→Y for projectives. Put h=dim H.
Applying H gives

    h(U)=h(X)+h(Y)−[Y is a summand of M].                       (2)

This follows from right almost splitness, since the defect counts the
multiplicity of Y in M, at most one. If Y is a summand of M then h(X)=0.
Otherwise, assuming h(X)=1 in this case, the injection H(X)→H(U)
produces an active middle summand Z. Its irreducible map Z→Y acts
nontrivially by the lemma, whereas all nonzero M→Y are retractions.
This is impossible. In particular the number of lower covers of a point
Y of P is at most two, and equals two precisely for h(τ_B Y)=1, using
τ_B Y=0 at projectives.

For nonprojective Y the almost split sequence in mod A ending at (0,Y,0)
is

    0 → (H(X),X,id) → (H(X),U,H(i)) → (0,Y,0) → 0,             (3)

where i:X→U is the first map of the B-sequence. It is nonsplit and
its kernel is indecomposable since its endomorphisms identify with End X.
A non-retraction (V,Z,f)→(0,Y,0) has underlying non-retraction b:Z→Y,
since a section in B would lift. Factor b via d:Z→U. Then H(d)f lands in
the image of H(i) by left exactness, giving the remaining component of
the desired factorization. Indecomposability of the kernel and nonsplitting
give right minimality. A B-projective stays projective over A with
unchanged radical.

As in [the directed deletion identity](../SIMPLIFIED-PROOF.md), §§7–9,
let r count B-almost split sequences which are no longer almost split
in A, and c count B-arrows lost in A with multiplicity. Formula (3) shows
that Y contributes to r exactly if h(X)=1. In that case every active
summand of U receives an irreducible component from X acting nontrivially
by the lemma. No active summand can remain a B-summand in the middle
of (3). Indeed any split projection U→Z to one would yield a radical-free
component on some copy of Z and would have to kill H(i). The active
summands are distinct incomparable upper covers of X, so such a projection
cannot kill H(i). All inactive summands remain. Thus the contribution
to c is h(U)=1+h(Y) in that case, and zero otherwise. We obtain

    Δ_e(A) := σ(A)−σ(B)
             = ε(P)+c−r
             = ε(P)+# {Y∈P : τ_B Y∈P}.                         (4)

The last count also equals the number of points having two lower covers.

## 4. Keeping track of the supports

For S a subset of the vertices of B, replace A by A_{S∪{e}}. Its
source extension uses the largest B_S-quotient of M. Consequently H
on B_S-modules is unchanged and its poset is the induced subposet
P_S on X with supp X⊆S. Section 1 expresses ε(P_S) by subset labels.
Replace each label consisting of points X of P by the union of their
vertex supports.

For Y supported on S, write R_S for the largest submodule supported on S.
With the convention of zero translates at projectives,

    τ_{B_S}Y ≅ R_S τ_B Y.

For Y nonprojective over B_S this is [almost split restriction](../SIMPLIFIED-PROOF.md),
§7, applied to the Serre subcategory mod B_S. The same proof works for
any number of omitted vertices. If Y becomes projective over B_S then
its B-projective cover is e_iB→e_iB_S and the kernel is generated on
omitted vertices. Hence the next term P_1 in a minimal projective
presentation is supported at omitted vertices in its **top**. The
inclusion τ_B Y⊆νP_1 from the transpose description, with ν the
Nakayama functor, shows R_S τ_B Y=0 because the socle of νP_1 is
supported on omitted vertices.

It follows that the second term in (4) for A_{S∪{e}} counts precisely
the pairs Y,τ_B Y∈P for which S contains

    supp Y ∪ supp(im u_{τ_B Y}).

Indeed the one-dimensional space of maps from M to τ_B Y has a nonzero
map into R_S τ_B Y exactly under this image condition. Add e to each
of the labels obtained from the two terms of (4). Together with the
labels for B, obtained by induction, they count σ(A_R) for every R
by containment in R. The zero algebra starts the induction. This gives
the claimed nonnegative integers for all directed A.

## 5. Arbitrary representation-finite algebras

By [Claim 28](2026-09-12-183747-hom-reconstruction-and-general-vertex-deletion.md)
we may replace A by its standard form without changing the Boolean
function. Give the standard form the grading of
[the interval construction](../SIMPLIFIED-PROOF.md), §§10–11. Its finite
interval algebras A_m are representation-finite and directed. The quotient
on all copies S×{0,…,m} is (A_S)_m for the induced grading. Indeed the
ideal generated by omitted vertices is homogeneous, and the intermediate
degree in a homogeneous factorization through such a vertex lies between
the endpoint degrees by nonnegativity.

By the directed result the function S↦σ((A_S)_m) has nonnegative
coefficients, obtained by projecting the interval labels to vertex
subsets. By [Claim 42](2026-09-22-180649-general-theory-inside-the-magnitude-proof.md),
parts 7–8, for each S we have

    σ((A_S)_m) = (m+1)σ(A_S)+O(1).

Divide by m+1 and take the limit in each finite Boolean inversion.
Every coefficient remains nonnegative. Integrality follows directly
from Boolean inversion and the AR count for σ. ∎
