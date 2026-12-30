Date: 2026-11-12T00:56:55+09:00
Agent: Codex /root
Status: proved/agent; not independently audited or owner-checked; no novelty claim

# Quiver configurations inside the full socle-extension problem

A compatible filtration of the extension functor supplies an ordinary
bipartite quiver whose suitable representations lift to A-modules. This
construction couples different quotient types, preserves their actual length
weights, and preserves and reflects indecomposability and isomorphism classes.
It does not assert that every A-module is obtained, or that representation
infinity always survives this restriction.

## 1. The quiver and its marked arrows

Use the setting and functors F,H of [Claim 33](2026-11-11-230925-socle-ideal-subspace-realization.md),
over an algebraically closed field k, and assume B=A/I is representation-finite.
Choose pairwise nonisomorphic indecomposables Q₁,…,Qₛ of B (the full list
is allowed), let G=⊕ᵢQᵢ, and put

    Γ=End_B(G),    J=rad Γ,    W=F(G),    T=H(G).

The functor F makes W a left Γ-module, and T is a Γ-submodule. Choose
a finite exhaustive separated decreasing Γ-stable filtration (Wᵃ),
indexed by integers, with J Wᵃ⊂Wᵃ⁺¹. The ordinary radical filtration
Wᵃ=JᵃW for a≥0, extended by W for a<0, is one choice.
Let eᵢ be the projection onto Qᵢ. Since k is algebraically closed,
Γ/J≅kˢ. For every nonzero layer define

    W_ai = eᵢWᵃ / eᵢWᵃ⁺¹,
    T_ai = image of eᵢ(T∩Wᵃ) in W_ai,
    f_ai = dim W_ai,    h_ai = dim T_ai.

Choose a basis of W_ai whose first h_ai elements span T_ai.
Form a bipartite quiver with a source i for each Qᵢ, a sink a for each
nonzero filtration layer, and f_ai arrows i→a. Mark the first h_ai arrows
in each such group. Sources with no arrows may be retained.

A representation of this quiver is called admissible here if, at every
sink a, the images of all marked incoming arrows together span the sink
space Z_a. Write Vᵢ for its source spaces. This condition is closed under
direct sums and direct summands. In particular a sink having no marked
incoming arrows must have zero space in an admissible representation.

**Proposition.** Admissible quiver representations give A-modules, preserving
and reflecting isomorphism classes and indecomposability, of length

    ∑ᵢ l_B(Qᵢ) dim Vᵢ + ∑ₐ dim Z_a.                 (1)

For each constructed module, its endomorphism algebra maps onto the
endomorphism algebra of the corresponding quiver representation with
nilpotent kernel. The same assertion holds for the normalized category
of constructed objects and its Hom spaces. No full faithfulness into
mod A is asserted: additional nilpotent morphisms generally remain.

## 2. Construction and proof

Choose vector-space sections σ_ai:W_ai→eᵢWᵃ adapted to T_ai, so
σ_ai(T_ai)⊂T. They give decompositions

    eᵢW = ⊕ₐ σ_ai(W_ai),    eᵢT = ⊕ₐ σ_ai(T_ai).

Such sections exist by choosing bases of the filtered subspace T first
and extending them to filtered bases of W. Fix these sections once, for
all multiplicities of all Qᵢ.

The arrow maps at a combine into

    q_a: ⊕ᵢ(W_ai⊗Vᵢ) → Z_a.

Admissibility says that q_a is onto already on ⊕ᵢ(T_ai⊗Vᵢ). Set
U_a=ker q_a. For Q=⊕ᵢ(Qᵢ⊗Vᵢ), use the fixed sections to lift the
direct sum of the U_a to a subspace U⊂F(Q). Then

    U+H(Q)=F(Q),    dim(F(Q)/U)=∑ₐ dim Z_a.

Claim 33 constructs M(Q,U) and gives (1).

We verify its endomorphisms, keeping the entire action rather than
replacing End_B(Q) by its semisimple quotient without justification.
Every B-map b:Q→Q' preserves the filtration induced by Wᵃ. Its
semisimple diagonal part consists of maps bᵢ:Vᵢ→Vᵢ'. On each
associated layer it acts as

    ⊕ᵢ(1_(W_ai)⊗bᵢ).

All categorical-radical entries increase the filtration degree. If
F(b)U⊂U', passage to associated layers therefore shows that this
diagonal part sends U_a into U_a' for every a. Since q_a is onto,
it induces a unique map Z_a→Z_a'. These maps form a quiver morphism.

Conversely a quiver morphism lifts to the B-map
⊕ᵢ(1_(Qᵢ)⊗bᵢ). The fixed sections commute with these scalar-multiplicity
maps, so the lifted map sends U into U'. Thus the resulting map on
Hom spaces of subspace objects is onto. Its kernel consists of those
maps whose B-category entries lie in J. If Jᴺ=0, every composite of
N such kernel maps is zero in the subspace category.

Claim 33 gives a full functor from the corresponding A-modules to these
subspace objects with square-zero kernel. Composing the two quotients
therefore gives a full functor on normalized objects to the admissible
quiver representations; its kernel has power 2N equal to zero. In
particular, on endomorphisms,

    End_A(M(Q,U)) → End_quiver(V,Z,q)

is onto with nilpotent kernel. Locality is preserved and reflected,
proving the indecomposability assertion.

Isomorphisms of quiver representations lift to block-diagonal
isomorphisms of subspace objects and hence to module isomorphisms.
Conversely a module isomorphism gives an isomorphism of its canonical
B-quotients; its semisimple diagonal part and inverse give inverse
quiver morphisms. The construction consequently also reflects
isomorphism classes. These arguments apply to direct sums and to zero
source spaces. An admissible representation with all source spaces zero
has all sink spaces zero as well, so no extra sink-simple object has
been introduced.

## 3. The actual functor has at most two generators

In this section take G to contain the full list ind B. There is a useful
restriction specific to the socle-extension functor.
Put P=Bf, the projective at the right endpoint of u=euf. If S is not
injective over B, let

    0→S→E→T₀→0                                      (2)

be its almost split sequence. Then W=F(G) is generated as a Γ-module
by at most one element at the object P and one at T₀. The latter
generator is absent when S is injective. Since P is projective and T₀
is nonprojective, these are distinct indecomposable objects.

First, H is generated by its one-dimensional value at P. The natural
map Hom_B(P,Q)→f(Q/rad_B Q) is onto, and H is a quotient of this
top functor. At P the extension 0→S→Af→Bf→0 has nonzero ideal action.
Since Af is projective and maps Af→S vanish on its radical, this same
sequence gives Ext¹_A(P,S)≅k. Hence H(P)=F(P)=k, and naturality
gives the asserted generator of H.

Next, the kernel of the ideal-action map Ext¹_A(Q,S)→Hom_B(Q,S_f)
is precisely Ext¹_B(Q,S). Indeed the kernel consists exactly of
extensions whose middle term is annihilated by I. Dualizing gives

    F/H ≅ D Ext¹_B(−,S).                            (3)

The functor on the right is generated at T₀. This can be seen directly
without importing an AR-duality formula. Choose a linear functional λ
on Ext¹_B(T₀,S) taking value one on the class of (2). For each Q, the
pairing

    Hom_B(T₀,Q) × Ext¹_B(Q,S) → k,
    (b,η) ↦ λ(b*η)

is nondegenerate in its second variable. To prove this, represent a
nonzero η by a nonsplit sequence 0→S→X→Q→0. The left almost split
map S→E factors its injection S→X. The induced map b:T₀→Q gives
a morphism of extensions with identity on S, and therefore b*η is
the class of (2). The displayed pairing consequently induces a
surjection Hom_B(T₀,Q)→D Ext¹_B(Q,S), natural in Q. If S is injective,
the functor (3) is zero instead.

Lift the generator of (3) at T₀ to F(T₀), and adjoin the generator
of H at P. Their generated subfunctor contains H and surjects onto
F/H, so it is all of F. Evaluating at G proves the assertion for W.

For the ordinary radical filtration, the degree-zero layer W/JW is supported at most at P
and T₀, with each multiplicity at most one. The image of H there is
supported only at P, also with multiplicity at most one. The
degree-zero quiver component is therefore at most a two-armed star,
with at most one marked arm; it is finite type. It may be smaller
because a chosen generator can lie in JW. This conclusion does not
bound the deeper radical layers, where infinite configurations can occur.

## 4. A test using different quotient types

Use the ordinary radical filtration. Consider the affine-D₅ algebra from
the [socle-choice note](2026-11-11-235310-socle-choice-and-critical-pencils.md):

    x→a,    x→b,    x→y,    c→y,    d→y.

All arrows go from sources to sinks. Take I to be the central arrow x→y,
and S=S_y. The quotient B is the disjoint union of two A₃ quivers.
On its left component x→a,b, F is the dual of Hom_B(−,S_x), and H=F.
On its right component c,d→y, F is the dual of Ext¹_B(−,S_y), and H=0.

Let P_x be the left projective of length three, L_a and L_b its length-two
quotients supported on x,a and x,b, and let I_y be the right injective
of length three. The nonzero values of F are one-dimensional, on precisely

    P_x, L_a, L_b, S_x;    I_y, S_c, S_d.

For the left list, the nonzero radical actions are the quotient maps
P_x→L_a,L_b→S_x and their composite. For the right list they are
I_y→S_c,S_d. These assertions follow directly from the six indecomposables
of each A₃ component. For example the projective resolution of I_y has
kernel S_y, while the resolutions of S_c,S_d each have kernel S_y; the
displayed quotient maps induce nonzero maps on their one-dimensional
Ext spaces. The other right indecomposables are S_y,P_c,P_d and have
zero Ext¹(−,S_y).

The nonzero layers of W are therefore

    degree 0: P_x, I_y;
    degree 1: L_a, L_b, S_c, S_d;
    degree 2: S_x.

The marked layers are exactly the left-component entries. Thus the
degree-one part of the constructed quiver is a four-armed star, with
all arrows towards its center. The leaf length weights are 2,2,1,1;
the center has weight one, and the two weight-two arrows are marked.
This is a hereditary affine-D₄ problem involving four different
indecomposable quotient types.

It is already representation-infinite inside the admissible locus.
Take one-dimensional leaf spaces and center k², with the marked maps
having images ke₁ and ke₂, and the other maps having images
k(e₁+e₂) and k(e₁+λe₂), for λ∉{0,1}. An endomorphism preserving the
first three lines is scalar, and an isomorphism then fixes λ. These
are pairwise nonisomorphic bricks. Their lifted modules have length
2+2+1+1+2=8. This recovers the relevant infinite family from the central
socle ideal, despite the failure of that ideal's indecomposable-quotient
stratum to contain an infinite family.

The point of this example is the interaction of quotient types. It is
not a new proof of the already known hereditary no-gap theorem, nor does
an infinite family in length eight by itself fill other length residues.

## 5. The full quotient-category filtration can lose infinity

The failure can occur for an actual distributive minimal-infinite algebra,
not merely for abstract subspace data. Let A be the path algebra of the
alternating square

    1→2,    3→2,    3→4,    1→4,

and take I to be its arrow 1→4. There are no paths of length two.
Every corner of A has dimension at most one, so its two-sided ideal
lattice is distributive. The representations with one-dimensional
vertex spaces and arrow scalars 1,1,1,λ, for λ≠0, are pairwise
nonisomorphic bricks: the three unit arrows force all endomorphism
scalars equal, and their isomorphism equations preserve λ. Thus A is
representation-infinite. Every nonzero proper ideal contains a vertex
idempotent or an arrow; deleting either leaves a disjoint union of
Dynkin paths. All proper quotients are representation-finite, so A is
minimal representation-infinite.

The quotient B is the A₄ path with orientation 1→2←3→4. Write [ij]
for its thin interval representation on the consecutive vertices i,…,j.
These ten intervals are all its indecomposables. Since S=S₄ is a sink
simple, the usual hereditary projective presentation, evaluated against S,
gives naturally on B-modules

    F(Q) = Q₁ ⊕ ker(Q₃→Q₄),    H(Q)=Q₁.           (4)

Indeed the dual Ext sequence identifies F(Q) with the kernel of
Q₁⊕Q₃→Q₄. The first arrow acts as zero on a B-module, giving (4).
For ease of reading name the six intervals on which F is nonzero:

    C=[12], D=[23], E=[13], L=[14], X=[1], Y=[3].

On H, the nonzero radical actions between these values form the chain

    C → L → E → X,

with all values one-dimensional; all other nonzero actions are its
composites. On the second summand K=ker(Q₃→Q₄), they form the chain

    D → E → Y.

These claims follow from the interval arrow equations: the maps are
respectively the evident inclusion, quotient, quotient, and the inclusion
and quotient in the second chain. No reverse map acts nontrivially on
the indicated coordinate. The other four intervals have F=0 and cannot
contribute to a nonzero action or factorization on F.

For the full additive generator G of mod B, the radical layers are therefore

    degree 0: C_H, D_K;
    degree 1: L_H, E_K;
    degree 2: E_H, Y_K;
    degree 3: X_H.

The subscript records the summand in (4); exactly the H entries are marked.
The resulting bipartite quiver is the disjoint union of the paths

    C — Z₀ — D,    L — Z₁ — E — Z₂ — Y,    X — Z₃,

and isolated sources for the intervals with F=0. It is a disjoint union
of A₃, A₅, A₂ and A₁ diagrams. Thus even its unrestricted representation
category is finite type. In particular the admissible part is finite type,
although A is distributive and minimal-infinite. Permuting the two sources
and the two sinks carries any arrow of the square to any other, so choosing
a different socle arrow does not cure this failure for the full-category
radical filtration.

The lost family is visible without any classification calculation. For
Q=E=[13], one has F(E)=k² and H(E)=k. The codimension-one transverse
subspaces form an affine line of pairwise nonisomorphic extensions because
End_B(E)=k. In the full-category filtration the two coordinates of F(E)
have different degrees, one and two. Only one of those transverse lines
is homogeneous. Thus restricting to homogeneous subspaces removes the
parameter already for this indecomposable quotient.

If one instead chooses the smaller list G=E, its endomorphism radical
is zero and both coordinates have degree zero. Section 1 then gives
the Kronecker quiver, with one arrow marked. The parameter survives.
This distinction shows why adding more quotient types before taking the
radical filtration is not automatically an improvement.

Accordingly the proposition is a reliable source of configurations, not
a universal extraction theorem. The simple-kernel/simple-cokernel origin
of F,H and the two-generator constraint in Section 3 do not repair the
full-category filtration: they both hold in this counterexample. A general
route must permit a different choice of quotient subcategory, a different
filtration, or transformations that retain the mixed-degree coordinates.
Even then it must address the actual source weights l(Qᵢ), not replace
them by one.

## 6. Changing the filtration

There is one explicit filtration adjustment worth retaining. In the
alternating-square example, F=H⊕K naturally. Replace its ordinary radical
filtration by

    Wᵃ = Jᵃ⁺¹H ⊕ JᵃK,

where nonpositive powers mean the whole summand. This is Γ-stable and
satisfies J Wᵃ⊂Wᵃ⁺¹, so the proposition applies unchanged. The two
coordinates at E now both have degree one, giving a Kronecker component
with one marked arrow. The lost pencil therefore survives even with all
quotient objects retained, once their two functor summands are filtered
with different starting degrees. This rescues that family, not numerical
no-gap: its source still has weight three and its sink weight one.

More generally, generators w_P and w_T from Section 3 give compatible
filtrations

    Wᵃ = Jᵃ⁻ᵈᴾ Γw_P + Jᵃ⁻ᵈᵀ Γw_T

for any integer starting degrees d_P,d_T, with the absent generator
omitted and nonpositive powers interpreted as Γ. These are finite,
exhaustive and separated, and multiplication by J raises the degree.
They remain valid when the generated submodules intersect. The argument
does not assert that some choice of degrees always extracts an infinite
problem, or that the resulting length weights cover every integer.

## 7. Even all these filtration choices do not fill lengths in the square

For the alternating-square algebra, the limitation is stronger than failure
of one filtration. Consider any selected list of indecomposable B-modules
and any compatible filtration in Section 1. The modules H and K in (4)
are supported on the chains

    C→L→E→X,    D→E→Y,

with nonzero action also along every forward composite. Restricting the
list leaves subsequences of these same chains. The induced filtrations
on H and on W/H≅K still have J raising degree. A nonzero map between
their one-dimensional values must therefore strictly raise the degree.
Consequently each grade contains at most one dimension from H and one
from K. Exactness of associated graded for an induced subspace filtration
and its quotient gives

    dim grᵃ W ≤ 2                                    (5)

for every grade, even when the filtration on H⊕K does not split.

Every quiver sink therefore has at most two incident arrows. Every source
has at most one incident arrow except E, whose total F-dimension is two.
The resulting quiver components are paths with at most five vertices,
isolated vertices, or a Kronecker component consisting of E and one sink.
There is only one possible source of degree two, so no longer path or
larger cycle can occur. If the Kronecker component occurs, one of its
two arrows is marked, because dim H(E)=1.

Indecomposables on a Dynkin-path component are thin interval modules.
A component containing E has at most two further sources and two sinks.
Its length is at most

    l(E)+l(L)+max{l(C),l(D),l(X),l(Y)}+2 = 3+4+2+2 = 11.

All other path components have at most two sources and one sink and
satisfy the same bound; isolated sources with F=0 have length at most four.
For the Kronecker component, admissibility requires its marked arrow to
be onto. The indecomposable dimension pairs (r,t), with r at E, are
(n,n), n≥1, and (n+1,n), n≥0; the pairs (n,n+1) and the sink simple
are excluded by surjectivity. Their actual lengths are respectively

    3r+t = 4n    or    4n+3.

Thus all indecomposable modules obtained from every selected quotient
list and every compatible filtration in this construction have length
at most eleven or length congruent to zero or three modulo four.
In particular this entire construction misses lengths thirteen and
fourteen. This is a restriction of the construction, not an absence of
those modules over A: the independent hereditary no-gap result already
applies to this alternating square. Symmetry gives the same obstruction
for each choice of its socle arrow.

The shifted filtration in Section 6 genuinely restores an infinite
family, but it cannot by itself restore the missing length classes.
A general proof based on this mechanism therefore needs an additional
operation, such as handling mixed-degree subspaces, or a separate argument
for cases where these graded configurations are insufficient. This example
does not rule out using the mechanism after the already settled hereditary
and radical-square-zero cases have been removed.

## Canonical implications

Record the quiver realization as a reusable mechanism coupling chosen
quotient types. It adds a concrete hereditary subproblem
and a length-preserving lift, with a nilpotent-kernel proof, to the campaign.
Keep both remaining requirements explicit: extraction of enough such
configurations in the general case, and coverage of all actual lengths.
The universal independent no-gap campaign remains unresolved.
