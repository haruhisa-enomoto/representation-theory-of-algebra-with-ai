# Stable equivalence of Morita type preserves corner global dimension at every level

Date: 2027-01-01T02:11:17+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A and B be finite-dimensional algebras over any field, without
semisimple direct factors, stably equivalent of Morita type. Then

    c.gldim A = c.gldim B.

More precisely, for every d≥1 the following minima agree, with an
empty minimum taken to be infinity.

    min { n(H)−n(A) : A=eHe, gl.dim H≤d }
    min { n(L)−n(B) : B=fLf, gl.dim L≤d }.

This resolves the stable-Morita question of CGD-006. The proof transfers
an arbitrary host. In particular it requires no reduction of the host to
a category of torsionless modules with specified duals.

## An extension associated to the equivalence

There is a finite-dimensional algebra T Morita equivalent to B and an
inclusion A→T with the following two properties.

1. T=A⊕U as A-bimodules, with U projective over A⊗ₖAᵒᵖ.
2. The kernel of multiplication T⊗_A T→T is projective over T⊗ₖTᵒᵖ.

Use right modules. As in the [stable-Morita transfer for self-orthogonal
families](../../self-orthogonal-pathologies/notes/2026-12-04-144842-stable-equivalences-and-self-orthogonal-summand-counts.md#stable-equivalences-of-morita-type),
remove projective bimodule summands from the two given bimodules.
The products involving a removed summand are projective bimodules, so
cancellation leaves the defining stable-Morita decompositions. No block
of the regular bimodule can be removed since a projective block would
be separable, hence semisimple. The resulting exact tensor functors
F:mod A→mod B and G:mod B→mod A are biadjoint by
[Hu–Xi, arXiv:1412.7301v1](https://arxiv.org/abs/1412.7301v1),
arxiv-source.tex lines 658–713, applied to opposite algebras. We use F
left adjoint to G.

The B-module M=F(A) is a finite projective generator. Indeed G(B) is
projective and FG(B) contains B as a summand. Take T=End_B(M), with
A→T induced by F. Under the Morita equivalence Hom_B(M,−), the functor
F becomes extension of scalars along A→T, by evaluation on the free
module and finite presentations. Thus G becomes restriction of scalars
by adjunction. We use these transported functors, still denoted F,G.
Their composite bimodules now satisfy

    GF(A) = T       ≅ A ⊕ P       as A-bimodules,
    FG(T) = T⊗_A T ≅ T ⊕ Q       as T-bimodules,

where P,Q are projective bimodules. In the second isomorphism the
Morita equivalence transports the old error bimodule by tensoring on
the two sides with inverse Morita bimodules, which preserves projectivity.

We need the particular maps in the two properties. The unit η_X:X→GFX
splits naturally at objects GY by Gε_Y, where ε denotes the counit.
At X=GF(A) this is an A-bimodule splitting by naturality for the left
A-action. Since A is an A-bimodule summand of GF(A), the unit at A also
splits as an A-bimodule map. Explicitly, for a splitting i:A→GF(A)
and p:GF(A)→A, the retraction is p Gε_{F(A)} GF(i). Dually the counit
at FG(T) splits by Fη_{G(T)}, and T is a T-bimodule summand of FG(T),
so the counit at T splits as a T-bimodule map. These two maps are the
algebra map A→T and multiplication T⊗_A T→T, respectively. Cancellation
in the displayed decompositions proves both properties.

## Enlarging only the indicated corner

Let H be any finite-dimensional algebra with A=eHe. Define

    L = H ⊕ (He ⊗_A U ⊗_A eH).

Write [x,t,y] for the image of x⊗t⊗y for x∈He, t∈T, y∈eH, where the
A-part of t is multiplied into H and the U-part is retained as a tensor.
Use the outer H-actions and the product

    [x,t,y] [x',t',y'] = [x, t (yx') t', y'].

This is balanced, and agrees with H-multiplication and the outer actions
when either middle entry lies in A. Associativity on triples follows
by the two successive multiplications in T with the intervening elements
of A. Thus L is a unital algebra containing H. We have eLe=T via
t↦[e,t,e], and

    L / LeL ≅ H / HeH.

Indeed all the new tensors lie in LeL, and projection to H/HeH kills
their products as well. The two equalities imply

    n(L)−n(T) = n(H)−n(A),

since simples killed by the idempotent are exactly those of the
corresponding quotient. Moreover L is projective on both sides over H,
as its new summand is a summand of a sum of He⊗ₖ eH.

## The relative multiplication kernel

For any inclusion S→D of unital algebras write Ω(D/S) for the kernel
of multiplication D⊗_S D→D, as a D-bimodule. We claim

    Ω(L/H) ≅ Le ⊗_T Ω(T/A) ⊗_T eL.

To see this, Ω(D/S) represents the functor taking a bimodule Z to the
space of k-linear derivations D→Z vanishing on S. The universal
derivation is d↦1⊗d−d⊗1. Given a derivation δ, the corresponding map
on the kernel takes Σ aᵢ⊗bᵢ to Σ aᵢδ(bᵢ). The rule is balanced and
right linear there by Σ aᵢbᵢ=0, which also proves the inverse identity.

For an L-bimodule Z, restricting a derivation vanishing on H gives a
derivation T→eZe vanishing on A. Conversely any such δ extends by zero
on H and by [x,t,y]↦xδ(t)y. This is well defined by the A-balancing and
the product formula proves the derivation rule. The constructions are
natural inverses. Bimodule tensor adjunction therefore gives the claimed
isomorphism. By property 2 above Ω(L/H) is projective as an L-bimodule,
since it is a summand of a sum of Le⊗ₖ eL.

## Global dimension

For any finite right L-module Z the multiplication sequence yields

    0 → Z⊗_L Ω(L/H) → Z⊗_H L → Z → 0.

It stays exact because the original sequence splits on the left over L.
The first term is projective over L by bimodule projectivity. The middle
term has projective dimension at most pd_H Z by inducing a projective
resolution, since L is projective as a left H-module. Consequently

    gl.dim L ≤ max(1, gl.dim H).

Finally replace the corner T by B through the Morita equivalence.
Explicitly, choose a projective generator of T with endomorphism algebra
B. Lift it from proj T to add(eL), then include one copy of every
indecomposable L-projective type outside add(eL). Their sum is a
projective generator of L. Its endomorphism algebra has the same
global dimension and simple count, with B as the indicated corner.

This transfers a host in either direction for every d≥1 without changing
the extra simple count. The level zero case for the dimension assertion
is immediate since a corner of a semisimple algebra is semisimple.

## Canonical implications

CGD-006 has a positive answer for stable equivalences of Morita type at
all levels and a negative answer for derived equivalences by the
[existing derived pair](2026-12-05-000824-special-biserial-and-generator-separations.md).
The minimum excess of the host simple count is preserved at each
positive level, including n₂−n when finite.
