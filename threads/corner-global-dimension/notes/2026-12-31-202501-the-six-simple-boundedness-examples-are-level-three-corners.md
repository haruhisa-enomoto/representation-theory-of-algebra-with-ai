# The six-simple Boundedness examples are level-three corners

Date: 2026-12-31T20:25:01+09:00
Agent: Codex (constructing agent /root/fac)
Status: proved/agent, without independent audit or owner check

## Statement

The answer to CGD-022(b) is negative over every field. In fact for
each r≥7 there is a finite-dimensional A with six simple modules,
gl.dim A=4 and c.gldim A=3 carrying r distinct mutually
self-orthogonal bricks. Over a field with at least r distinct units
we take exactly the split [six-simple weighted-trace algebra](../../self-orthogonal-pathologies/notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md).
All r nonprojective third-syzygy types together give a host

    Γ = End_A(A ⊕ U₁ ⊕ ⋯ ⊕ Uᵣ),     gl.dim Γ=3.

This also gives r mutually self-orthogonal bricks of the same
dimension vector on the r+6 simple types of Γ. It leaves the
ordinary summand bound in global dimension three undecided. The
argument uses the cited results of self-orthogonal-pathologies at
their proved/agent level.

## The enlargement and its test

Write D for vector-space duality. Recall the coefficient algebra B
of the six-simple construction. It adjoins the source s to the
Kronecker quiver H on u⇉v by M=⊕ₗRₗ, where Rₗ is the
one-dimensional-at-each-vertex regular simple of slope λₗ. In B let
Xₗ be the thin extension of Rₗ with source k using projection onto
Rₗ as its structure map. Let Q(Y) be the pure target diagram,
W(D₀) the pure source, and V(P) the source-induced projective for a
B-projective P. We follow the convention of the six-simple note,
with covariant diagrams on B and ordinary right modules on A.
The two copies of B are joined by

    F = Cone(Θ → 1 ⊕ σ*),

as functors, where Θ acts by inverse Serre duality and σ scales
the source arrows. For an ordinary A-module Z write D_Z for its
ordinary source, Y_Z for its target complex in degrees 0 and 1,
N_Z=H¹Y_Z and L_Z=N_Z|H.

Use the [third-syzygy calculation at all marked slopes](../../self-orthogonal-pathologies/notes/2026-12-05-045022-third-syzygies-at-the-marked-kronecker-slopes.md#all-fourth-extensions-split-over-the-r-marked-slopes).
The following are the needed conclusions.

- L_Z is a direct sum of preinjectives and copies of the Rₗ.
  The only maps L_Z→Rₗ come from those copies.
- There are modules Jₗ representing Hom_H(L_Z,Rₗ) as Hom_A(Z,Jₗ).
  More precisely, if C is the derived right adjoint to target
  restriction, Jₗ=H⁰_A C(Xₗ[−1]). The truncation map induces an
  isomorphism on targets onto Xₗ[−1]. In this identification an
  A-map Z→Jₗ induces the corresponding map L_Z→Rₗ.
- Hom_A(Jₗ,J_m)=δₗₘ k. The Uₗ=τ_A⁻¹Jₗ are the distinct
  nonprojective third-syzygy summand types, of projective dimension
  one, with stable endomorphism algebra kʳ for their sum. For all
  ordinary T,Z the fourth extension bifunctor has the form

      Ext⁴_A(T,Z) ≅ ⊕ₗ Bₗ(T) ⊗ D Hom_A(Z,Jₗ)

  naturally in Z, for finite vector spaces Bₗ(T).

Apply the [old-projective test for a hereditary category of new morphisms](../../self-orthogonal-pathologies/notes/2026-12-05-150215-testing-global-dimension-three-after-adjoining-a-hereditary-algebra-of-morphisms.md)
with K=kʳ and all the Uₗ. This uses the full stable endomorphism
algebra, giving the ordinary endomorphism ring displayed above.
Its injectivity condition over K holds automatically. Its other
condition is that the comparison maps

    Extᵐ_A(S,P) → ⊕ₗ Extᵐ_A(S,Jₗ) ⊗ D Hom_A(P,Jₗ)

induced by all maps P→Jₗ be onto for m=3 and isomorphisms for m=4,
for old simples S and projectives P. Indeed the derived Hom over
the semisimple K reduces to ordinary componentwise Hom. Degree
four follows immediately from the natural fourth-extension formula
and the displayed Hom spaces among the Jₗ. We prove surjectivity in
degree three even with P replaced by any ordinary Z.

## The six simples

The three target simples are Q(S_w), w=s,u,v, with S_w denoting
the coefficient simple. The three source simples have source S_w
and target

    T₂(S_w)[−1],     T₂(D₀)=H²(Θ D₀),

with structure map the top projection F S_w→T₂(S_w)[−1].
Here F of an ordinary module has no cohomology above one, and its
top cohomology is T₂, by the cone formula. For w=s,u this target
vanishes, since T₂ is given by Ext²_B(DB,−) and these two simples
have injective dimension at most one. For w=v write Sᵛ for the
source simple with the indicated target.

For a direct verification, in the tilting generator use the minimal
extensions of Q(P_w) by source columns, where P_w is the coefficient
projective. In the triangle

    V(B_w) → U′_w → Q(P_w) → V(B_w)[1]

the extension is specified by a projective cover of the right
coefficient module E_w=(H¹F(B))_w. More explicitly choose B_w so
the right projective Hom_B(B_w,B) covers E_w and use the element
of H¹F(B_w)_w corresponding to that cover. The resulting map on
Hom into a source column V(P) is onto in the connecting degree
for every projective P by additivity. Thus these triangles kill
all first extensions into the source columns, giving the same
tilting construction as in the six-simple note. Equivalently a
nonminimal choice only adds split source-column summands.

For a coefficient simple S_i the map

    Hom_B(B_w,S_i) → T₂(S_i)_w

is an isomorphism, since it tensors the minimal projective cover
with S_i. Here T₂(S_i)_w=E_w⊗_B S_i by right exactness and the
value on projectives. For the indicated source diagram this map is
precisely the connecting map from the triangle, by the chosen top
projection. Thus all its evaluations on U′_w vanish, and on V(P_j)
only the line at i occurs in degree zero. For Q(S_i) the roles are
reversed, with just one line on U′_i. These six degree-zero
evaluations give the six distinct simples, since the basic algebra
has six split simple types.

## Two source simples giving zero in degree three

We first check

    Ext³_A(W(S_s),Jₗ)=0,     Ext³_A(Sᵛ,Jₗ)=0.

Let ν be the Serre functor of B. The source D_C of C(Xₗ[−1]) fits
in the triangle

    D_C → (Xₗ ⊕ (σ*)⁻¹Xₗ)[−1] → ν Xₗ[−1] → .

This is the right adjoint of the crossing evaluated at Xₗ[−1].
Now H^{−i}(ν Xₗ)=D Extⁱ_B(Xₗ,B). There is no Hom from Xₗ to any
projective. Into P_u,P_v this follows from generation at s, and
into P_s from the other nonzero source arrows of P_s. Further,
D Ext¹_B(Xₗ,B) is a sum of copies of the injective simple S_s.
Indeed the kernel of P_s→Xₗ is the sum of R_t at t≠l, and no
R_t maps to P_u or P_v. It follows that D_C has cohomology only
in degrees zero and one, with

    H¹D_C ≅ D Ext¹_B(Xₗ,B) ⊕ Xₗ ⊕ (σ*)⁻¹Xₗ =: N′ₗ.

The splitting uses injectivity of the first summand. Because the
map Jₗ→C(Xₗ[−1]) induces the isomorphism on targets, and because
source restriction commutes with cohomology by evaluation on the
source projectives, its triangle is

    Jₗ → C(Xₗ[−1]) → W(N′ₗ)[−1] → .

For W(S_s) all maps to shifts of the middle term vanish by the
target adjunction. Hence the degree-three group in question equals
Ext¹_B(S_s,N′ₗ). This is zero. For Xₗ the restriction map
Hom_B(P_s,Xₗ)→Hom_H(M,Rₗ) is onto, and the twist is isomorphic to
Xₗ. The remaining summand is injective.

For Sᵛ the preceding group in the long exact sequence is
Ext¹_B(S_v,N′ₗ)=0 by source restriction and projectivity of S_v.
The degree-three group to the middle term is
Ext³_B(T₂(S_v),Xₗ)=0 by target restriction and gl.dim B=2.
This proves the other vanishing.

## Surjectivity in degree three

For a target simple Q(S_w), the target inclusion and restriction
adjunction gives

    Ext³_A(Q(S_w),Z) = Ext²_B(S_w,N_Z).

Indeed the target complex has cohomology in degrees 0,1 and B has
global dimension two. Only w=s contributes, and then the right
side is Ext¹_H(M,L_Z) by the resolution of S_s. For Z=Jₗ this is
Ext¹_H(M,Rₗ). The map to the required direct sum is onto by the
splitting of L_Z into its regular summands and preinjectives.
In detail, choose a decomposition with the marked summands grouped
as Rₗ⊗Vₗ. Then Hom_A(Z,Jₗ)=D Vₗ and the maps in any dual basis
are the separate projections on the copies. Applying Ext¹_H(M,−)
gives all coordinates independently.

It remains to treat S=W(S_u). For any ordinary Z there is a
natural surjection

    Ext³_A(S,Z) → Ext¹_H(S_u,L_Z)²,

which is an isomorphism for Z=Jₗ. To see this, the diagram fiber
identifies the left side with H² RHom_B(F S_u,Y_Z), since
pd_B S_u=1. The crossing Hom complex is the fiber

    RHom_B(S_u ⊕ σ*S_u,Y_Z) → D RHom_B(Y_Z,S_u).

The dual term vanishes above degree one. Thus in degree two we
surject onto the two branch groups, which equal Ext¹_B(S_u,N_Z)
each since the twist fixes S_u. They also equal Ext¹_H(S_u,L_Z)
because the projective resolution of S_u is supported on H.
For Z=Jₗ the degree-one cohomology of the dual term is
D Hom_B(Xₗ,S_u)=0 by generation at s. This gives the asserted
isomorphism. The same separate projections from L_Z onto the
marked summands now give the desired surjection on both branches.

This completes the old-projective test. Therefore gl.dim Γ≤3.

## Consequences

Since r>6, the [level-two corner bound](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md)
and gl.dim A=4 imply c.gldim A≥3. Thus c.gldim A=gl.dim Γ=3.
The old marked modules have ordinary target, so Hom_A(−,Jₗ)
vanishes on them. As pd Uₗ=1 we have
D Ext¹_A(Uₗ,−)=Hom_A(−,Jₗ), so derived coinduction into Γ is
ordinary on the marks. It preserves their Hom spaces and all Ext
by the old idempotent adjunction. The new coordinates agree for
all marks by the Euler formula applied to Uₗ and their common
class. In particular, the host has r pairwise nonisomorphic
mutually self-orthogonal equal-vector bricks on r+6 simples.

For a finite field take a sufficiently large finite extension and
regard both A and Γ over the ground field. The underlying rings,
idempotent, module categories, simple counts and global dimensions
are unchanged, and the mark endomorphism rings remain division
rings. This gives the asserted negative answer over every field.
