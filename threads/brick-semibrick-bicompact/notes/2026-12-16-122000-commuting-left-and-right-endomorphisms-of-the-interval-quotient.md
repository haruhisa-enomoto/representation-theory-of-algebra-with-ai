# Commuting left and right endomorphisms of the interval quotient

Date: 2026-12-16T12:20:00+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use [the natural map calculation](2026-12-16-121918-all-natural-maps-on-the-exact-torsion-modules.md)
at escape, retaining B, R, t, f, h, H, Q, ℒ and G. Put

    M = R/B,        C = End_{Bᵒᵖ}(M),         E = End_B(M).

The quotient here is a bimodule. Neither algebra of endomorphisms
requires linearity on both sides.

## Statements

Every element of C commutes with every element of E. They are
mutual commutants on M. Both are inverse limits of finite-dimensional
algebras with the topology of pointwise convergence on discrete M.
The natural actions include B in C and Bᵒᵖ in E. As right B-modules,

    C/B ≅ Ext¹_{Bᵒᵖ}(R,B) ≅ D Tor₁^B(R,DB),                         (1)

with a right R-action extending this right B-action. There is a
left analogue for E. Both quotients are infinite dimensional.

Every left submodule in lim→ t of any finite power of M is
preserved by C acting diagonally. All B-maps among these
submodules are C-linear. On the right use E and lim→ D f.
In particular every A/B for a subalgebra B⊆A⊆R with both
relative signs is preserved by the two algebras.

For every 0≠L∈ℒ there are canonical identifications

    C = Nat_ℒ(G_DB,G_DB) = End_{End_B L}(L),
    Eᵒᵖ = Nat_ℒ(G_{B[1]},G_{B[1]}).

Thus C acts faithfully on L, preserving all finite torsion
submodules, and all B-maps among those submodules are C-linear.
For each such T, letting C_T be the finite-dimensional image
on T and B_T the image of B, one has

    D((C_T)_{B}) ∈ t,            D((C_T/B_T)_{B}) ∈ f.             (2)

The same holds for T a finite left torsion submodule of a
finite power of M. The opposite conclusions apply by duality of
the setup. These are one-sided assertions about finite quotients.
We have not realized the quotients as subalgebras of R.

## The two boundaries

By [Claim 71](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
multiplication R⊗_B R→R is invertible and Tor₁^B(R,R)=0.
Thus R⊗_B M=0=M⊗_B R and Tor₁^B(R,M)=0=Tor₁^B(M,R),
by the two long exact sequences of 0→B→R→M→0.
In particular both boundary maps

    Tor₁^B(M,M) → M

are isomorphisms. They agree up to sign. For example represent
a class by a bar cycle Σ x_i[b_i]y_i with x_i,y_i∈M. Lift these
elements to r_i,s_i∈R. Then

    Σ (r_i b_i ⊗ s_i − r_i ⊗ b_i s_i)

lies in B⊗ₖR + R⊗ₖB. Write it as a sum from these two spaces.
Their products in R add to zero, and the two products modulo B
are the boundaries, as seen by reducing either the second or
the first factor modulo B.

On Tor₁^B(M,M), C acts on the first variable and E on the second.
Each action is identified with its given action on M by using
the boundary for the other variable. This proves commutation.
As C and E include the respective B-actions they are mutual
commutants. Those actions are faithful. For instance bM=0
would put bR inside B and hence give a finite-dimensional right
R-module, necessarily zero since R has no nonzero such modules.

If W⊆M^n is in lim→ t, the boundary Tor₁^B(M,W)→W is epic
in ordinary modules since R⊗_B W=0. By naturality of this boundary
and the calculation for M^n, C preserves W. For maps among such
submodules apply the assertion to their graphs. The opposite
statement follows in the same way.

## Finiteness on elements and the quotient by B

Each element of M belongs to a finite right submodule W in D f.
For this W, Hom_{Bᵒᵖ}(W,M) embeds in Ext¹_{Bᵒᵖ}(W,B) by
Hom_{Bᵒᵖ}(W,R)=0. Thus its dimension is finite, and so is the
C-orbit span of every element. The action on finite sums of
orbit spans gives an inverse system of finite images. A compatible
family defines a linear operator on M and commutes with B on the
right by testing on pairs of vectors. This proves the inverse
limit assertion and likewise for E.

In the right module category, Hom(M,R)=0=Ext¹(M,R), for instance
by the tensor calculation with R above and derived adjunction.
Thus the connecting homomorphism

    C → Ext¹_{Bᵒᵖ}(M,B)

is an isomorphism. Applying Hom_{Bᵒᵖ}(−,B) to the same short
sequence gives (1). Indeed Hom_{Bᵒᵖ}(R,B)=0 by the perpendicular
test, and the connecting classes of endomorphisms of B are those
of left multiplications on M. The final isomorphism is tensor
duality, valid also for infinite R. Now Tor₁^B(R,DB) is nonzero.
Otherwise by the [trace sequence](2026-12-16-071710-inverting-one-countable-presentation-and-taking-the-trace-in-the-large-heart.md)
DB would have no map to any shifted R-module, contrary to
[Claim 96](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)
applied to a shifted simple F-module. No nonzero R-module is
finite dimensional. This proves the dimension assertion.

## Actions on the exact torsion modules

For T∈lim→ t there is a canonical identification

    Q(T) = Tor₁^B(M,T)

with its map into T in H given by the boundary. Indeed in
the triangle from B→R→M after derived tensor with T the two
outer products R⊗_B T and M⊗_B T vanish in degree zero. The
ordinary cohomology sequence gives an extension of T by
Tor₁^B(R,T). Its class is the composite

    T → R⊗ᴸ_B T → Tor₁^B(R,T)[1]

up to sign, by truncation of the triangle. This is the unit
to the shifted R-module, as in the trace sequence. In particular
the identification is natural and for T=L∈ℒ the boundary
is invertible.

Now let c∈C act on L by its action on Tor₁^B(M,L). Under
[the formula for natural maps](2026-12-16-121918-all-natural-maps-on-the-exact-torsion-modules.md)
its natural transformation corresponds to

    Q(DB) = Tor₁^B(M,DB) → Tor₁^B(M,DB) → DB,

using c on the first factor and then the boundary. Indeed for
each b:L→DB this gives the action by precomposition on b, by
naturality of Tor. All such b determine the correspondence.
Under Hom_B(Q(DB),DB)=D Tor₁^B(M,DB) this is precisely the
connecting class of c in Ext¹_{Bᵒᵖ}(M,B), by duality of the
connecting maps. The isomorphism above proves the assertion
about C, including the ring structure since the action comes
from the first factor of Tor. That for E follows immediately
by Q(B[1])=M and reversed composition.

Every finite T⊂L in t is the image of a finite-rank endomorphism
of L since L maps onto T by [Claim 112](2026-12-16-061809-a-torsion-module-giving-an-exact-functor-and-propagation-of-escape.md).
Thus it is C-invariant. The graph argument in finite powers of L
proves the assertion about B-maps. Finally D(C_T) as a left
B-module is a quotient of T⊗ₖD T by the matrix coefficient map.
The second assertion of (2) follows from (1) since the dual of
a right R-module is in t^⊥ on the left. This also proves (2)
for the indicated T in M^n.

## Canonical implications

These identifications are conditional on escape. The commutation
argument itself works for any injective ring epimorphism with
vanishing first Tor of its target with itself.
