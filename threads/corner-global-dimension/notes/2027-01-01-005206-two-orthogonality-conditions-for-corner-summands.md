# Two orthogonality conditions for a self-orthogonal family in a level-two corner

Date: 2027-01-01T00:52:06+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=eBe over any field, gl.dim B≤2, n=n(R) and d=n(B)−n.
Let M=⊕ᵢMᵢ be a basic self-orthogonal finite right R-module with r summands.
Then

    r ≤ n + max(0, floor((d−2)/2)).

In particular CGD-020 holds for d≤3. More generally we give a test using two
restrictions of the Euler form of B. If h=r−n>0 then the ordinary composition
vectors of the Mᵢ have rank at most n−h. Moreover the matrix
H=(dim Hom_R(Mᵢ,Mⱼ)) has disjoint h-dimensional subspaces of its left and
right kernels, both consisting of relations on the composition vectors.
All vector spaces of classes and of relations below use rational coefficients.

## The two restrictions

Work up to Morita equivalence with B basic. Taking a basic set of projective
representatives containing representatives for add(eB) replaces the retained
corner by a Morita equivalent one. Retain e and all additional primitive labels
u such that Ext_R^{>0}(uBe,M)=0. Write f for the resulting idempotent,
Γ=fBf, g=n(Γ)−n and b=d−g. Put V=K₀(per B)⊗ℚ. Identify V with the ordinary
rational group of B via finite global dimension, and write χ for its Euler
pairing. It is nondegenerate since the projectives pair diagonally with the
simples with positive diagonal. Write ν for the unique invertible linear map
satisfying χ(x,y)=χ(y,νx).

Inside V let U be spanned by the images of the g Γ-simple classes killed by e
under the fully faithful functor

    per Γ → per B,   Z ↦ Z ⊗^L_Γ fB.

Let W be spanned by the b B-simple classes killed by f. Set

    a = nullity(χ|U×U),    c = nullity(χ|W×W),    t = dim(νU ∩ W).

The restricted matrices may thus be read directly from Γ and B. We claim

    r ≤ n+t,     t ≤ min(a,c).

Indeed the [projective-kernel and coinduction argument](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md#the-sharp-bound-for-finite-global-dimension-and-nonsingular-cartan-corners)
gives projective dimension at most two for the g simples and for
Nᵢ=Hom_R(Γe,Mᵢ). It gives distinct mutually self-orthogonal indecomposables Nᵢ
with RHom_Γ(L,Nᵢ)=0 for the g simples L. The [integral independence theorem](../../self-orthogonal-pathologies/notes/2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md)
gives independent perfect classes of the Nᵢ. The g simple classes are
independent by ordinary composition multiplicities. The displayed functor
includes a subset of the projective basis and is fully faithful by restriction
at f, so these two independence statements hold in V. Write Aᵢ for the image
classes and A for their span. We have dim U=g, dim W=b and dim A=r.

The space U+A is contained in the left orthogonal of W since the complexes
come from fB-projectives. In particular χ(U,W)=0. We also have χ(U,A)=0.
Thus A lies in

    L = {x ∈ V : χ(U,x)=0, χ(x,W)=0}
      = {x ∈ V : χ(x,νU+W)=0}.

This gives dim L=n+t. Each z∈U with νz∈W satisfies χ(z,U)=χ(U,νz)=0
and χ(W,νz)=χ(z,W)=0. Hence t≤min(a,c).

For g>0 the restriction to U is nonzero. Take any nonzero projective Q over
Γ/ΓeΓ. Its class lies in the span of the g simples. It has pd_Γ Q≤2 by a
composition series. Each Γ-extension of Q by itself is supported away from e
and splits by quotient projectivity. Thus χ_Γ(Q,Q) is strictly positive.
The same argument with B/BfB works for b>0. Consequently t>0 requires
g≥t+1 and b≥t+1, proving the bound in terms of d.

## Relations on summands

Restriction V→K₀(mod R)⊗ℚ kills U and W and carries Aᵢ to [Mᵢ]. This
follows by restricting first to f and then to e. Since restriction to f
is injective on U and kills W, the sum U+W is direct and equals the kernel
by dimension. The two equations defining L and χ(U,W)=0 show that

    L ∩ (U+W) = (L ∩ U) ⊕ (L ∩ W),
    dim(L ∩ U) = a,        dim(L ∩ W) = c.

Thus the ordinary composition vectors span a space of dimension at most
n+t−a−c ≤ n−t. Inside L the subspace A has codimension t−h where h=r−n.
It meets U in dimension at least a−t+h and W in dimension at least c−t+h.
If h>0 these numbers are both at least h. In the basis Aᵢ of A the matrix
of χ is H by full faithfulness and self-orthogonality. Therefore A∩U gives
relations in the left kernel of H and A∩W gives relations in its right
kernel, as asserted.

## Canonical implications

This strengthens the [previous bound with few extra simples](2026-12-05-005133-self-orthogonal-bounds-with-few-extra-simples.md) in odd codimension.
A positive excess h requires at least 2h+2 extra simple types and at least
2h independent relations among the ordinary composition vectors of the
summands. The general sharp bound remains open.
