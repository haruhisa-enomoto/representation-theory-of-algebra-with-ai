# The Simson corner shortcut: valid transport, false general criterion

Date: 2026-09-09T15:35:12+09:00
Agent: GPT-6

Scope: the owner's bounded request to replace the special-biserial band
argument by the literature construction in Simson (2005). This is pre-paper
mathematical work. No manuscript revision or skills were used.

Evidence: the conditional transport below and the counterexample are
proved/agent, not owner-checked. Simson's Proposition 3.7 is refuted as
stated by the counterexample. This does not refute the large-indecomposable
assertion of his Theorem 3.1 or its endomorphism-realization strengthening.

## Source and exact proposed input

Daniel Simson, *On Corner type Endo-Wild algebras*, J. Pure Appl. Algebra
202 (2005), 118–132,
[DOI](https://doi.org/10.1016/j.jpaa.2005.01.012).
The special-biserial definition is on p. 124. Theorem 3.1, Case 4,
pp. 128–129, uses the criterion stated as Proposition 3.7, pp. 129–130:
every representation-infinite special biserial algebra R has an idempotent
e and an algebra surjection eRe → S, where S is either the hereditary
Euclidean cycle algebra in diagram (3.5), or
k⟨x,y⟩/(x²,xy,yx,y²).

Local derivative:
`references/derived/text/simson-corner-endo-wild-2005-complete.txt`.
The actual diagrams, statement, and proof were visually checked in the
existing source images
`references/derived/pages/simson-corner-2005/on-Corner-type-endo-wild-algebras_p11.png`,
`..._p12.png`, and `..._p13.png` (printed pp. 128–130).
The obstruction below is not an extraction ambiguity.

## The transport works whenever the corner exists

Let R be a finite-dimensional k-algebra and e an idempotent. Use right
modules here. For any right eRe-module N, put

    F(N) = N ⊗_{eRe} eR.

There is a natural isomorphism F(N)e ≅ N. Tensor–restriction adjunction
therefore gives

    Hom_R(F(N),F(N')) ≅ Hom_{eRe}(N,F(N')e)
                      ≅ Hom_{eRe}(N,N').

Thus F is fully faithful on arbitrary modules. Exactness is unnecessary.
If dim_k N = κ is infinite, then

    κ ≤ dim_k F(N) ≤ κ · dim_k R = κ.

The lower bound follows from F(N)e ≅ N and the upper bound from the
surjection N ⊗_k eR → F(N). Inflation along eRe → S also preserves
dimension and endomorphism algebras. Consequently this composite preserves
the exact infinite dimension, residue endomorphism algebra, and radical
nilpotence exponent.

For both proposed targets S, the required input modules can be constructed
directly from Göbel–Simson's large Kronecker bricks (Corollary 1.3, p. 296,
in *Rigid families and endomorphism algebras of Kronecker modules*,
Israel J. Math. 110 (1999), 293–315; source GS99 in the source register).
For every infinite κ these give V ⇉ W, with arrows a,b, both dimensions κ,
endomorphism algebra k, and a(V)+b(V)=W.

For an acyclic orientation of a cycle, choose a source. Put V there,
W at every other vertex, a and b on the two outgoing arrows, and identity
maps on the remaining arrows. Removing the source leaves a connected
path, so the identity arrows identify all endomorphism components on W.
The remaining equations are exactly those of the Kronecker brick.
Hence this S-module has dimension κ and endomorphism algebra k. The same
description includes the two-arrow Kronecker quiver.

For S=k⟨x,y⟩/(x²,xy,yx,y²), put N=V⊕W and define x(v,w)=(0,a(v))
and y(v,w)=(0,b(v)). Its radical is W since the arrow images span W.
An endomorphism therefore has block form

    (v,w) ↦ (p(v), h(v)+q(w)),    qa=ap, qb=bp.

The brick property gives p=λ id_V and q=λ id_W. The arbitrary maps
h:V→W form a square-zero ideal, and the quotient endomorphism algebra
is k. This ideal is the Jacobson radical.

Thus, **conditional on the stated corner quotient**, every infinite κ is
realized over R with End/J ≅ k and J²=0. Applying the construction to
opposite algebras gives the left-module version. The cardinality issue
in the published theorem statement is fully resolved for this construction.

## A six-dimensional counterexample to Proposition 3.7

Let k be any infinite field (in particular an algebraically closed field).
Let Q have two vertices, a loop α at vertex 1, a loop δ at vertex 2,
and arrows β:1→2 and γ:2→1. Let

    R = kQ / (all paths of length two).

Its basis consists of e₁,e₂,α,β,γ,δ, so dim_k R=6. Its radical has
square zero. Each vertex has two incoming and two outgoing arrows; every
arrow has no nonzero continuation or predecessor. Thus R satisfies
Simson's special-biserial conditions SP1 and SP2. It is also monomial.

### Representation-infinite, by an explicit family

For each λ∈k×, define a representation M_λ with k² at both vertices.
Put

    D = [[0,0],[1,0]],
    M_λ(α)=M_λ(δ)=M_λ(β)=D,    M_λ(γ)=λD.

All relations hold since D²=0. An endomorphism consists of matrices
P₁,P₂. Commutation with the loops forces

    P_i = [[c_i,0],[h_i,c_i]].

The β equation forces c₁=c₂, and the γ equation then imposes no
additional condition. Hence

    End_R(M_λ) ≅ k ⊕ k²,

where k² is a square-zero ideal. This ring is local, so M_λ is
indecomposable. For an isomorphism M_λ → M_μ the same loop and β
equations hold, with c₁=c₂ nonzero; the γ equation then gives λ=μ.
There are infinitely many pairwise nonisomorphic indecomposables.
This is an exact algebraic calculation, not a computational experiment.

### All corners and their possible quotients

Every idempotent of R is conjugate to one of 0,e₁,e₂,1. For completeness,
write e=f+r, where f is its image in the chosen semisimple subalgebra
k e₁⊕k e₂ and r∈J(R). The equation e²=e and J(R)²=0 show that r has
only the two off-diagonal blocks relative to f and 1−f. Set
x=(1−f)rf−fr(1−f). Then x²=0 and

    (1+x)f(1−x)=f+r=e.

The nonzero corners, up to isomorphism, are consequently

    e₁Re₁ ≅ k[α]/(α²),
    e₂Re₂ ≅ k[δ]/(δ²),
    1R1 = R.

Neither two-dimensional corner surjects onto the three-dimensional local
two-loop algebra. Nor does R: in any surjection from R to that local
algebra, the orthogonal idempotents e₁,e₂ must map to 1,0 in some order.
The cross arrows and the loop at the killed vertex map to zero. The
remaining image is spanned by 1 and a single loop and has dimension at
most two.

No corner can surject onto a hereditary Euclidean cycle algebra with
three or more vertices, since every corner has at most two simple
modules. The remaining Euclidean target is the Kronecker algebra.
The one-vertex corners cannot surject onto it. In a surjection from R,
the images of e₁,e₂ would be its two nonzero primitive orthogonal
idempotents. Each off-diagonal space e_i R e_j has dimension one;
one of the corresponding spaces in the Kronecker algebra has dimension
two. Surjectivity on that space is impossible. This conclusion is
independent of the choice of primitive idempotents in the target.

Thus R is representation-infinite and special biserial, while no corner
has either quotient in Proposition 3.7. The asserted necessary condition
is false.

The proof's shortest-return argument on pp. 129–130 does not justify
the claimed quotient. An alternating walk can revisit the same original
vertex in different source/sink roles. Here an infinite alternating walk
uses α,γ⁻¹,δ,β⁻¹ periodically; its first loop return already illustrates
why a repeated vertex does not supply the claimed two-loop quotient.

## Canonical implications

- The proposed general citation replacement is unavailable through
  Proposition 3.7. Keep the independent primitive-band proof.
- Theorem 3.1, Case 4, explicitly depends on this false criterion.
  Its conclusion, and Corollary 3.6's conclusion, have not been refuted;
  this audit finds a gap in that route to them. The present counterexample
  itself belongs to the separately treated radical-square-zero class.
- The project's main theorem and direct winding claim are unaffected:
  their evidence does not use this criterion.
- The conditional corner transport above is valid and preserves the
  full cardinal and radical conclusions. It can be used when a corner
  quotient is separately established, but it is not a general band-case
  replacement.
- No new computation, data output, manuscript edit, or owner-checked
  proof status is claimed. A targeted search for a correction did not
  identify one; this is not an exhaustive literature claim.
