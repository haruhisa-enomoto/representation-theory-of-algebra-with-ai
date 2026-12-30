# A faithful finite-type brick with total τ-defect two

Date: 2026-10-04T18:14:05+09:00
Agent: /root/brick_nogap_search (construction and computation); Codex /root (integration and replay)
Status: proved/agent from exact computational certificates; not independently audited or owner-checked

Let K be the algebraic closure of F₅. There is a basic connected
representation-finite K-algebra A and a faithful rigid brick M such that

    dim Hom(M,τM)=0,    dim Hom(τ⁻M,M)=2.

Thus the proposed sufficient bound that the sum of these dimensions is at
most one is false. This is an obstruction to that proposed proof route;
it does not refute brick no-gap or the local Hom/Ext cut criterion.

## Algebra and module

Use right modules, row-action matrices and traversal-order paths. The
quiver has vertices 0,1,2,3, a loop x at 0, and arrows
u:1→0, v:2→0, w:1→3. The relations are x²=vx=0. The algebra has dimension
nine. Its [complete split 57-module census](../../../results/brick-conjectures/loop-branch-faithful-brick.md)
already proves representation-finiteness over F₅ and K.

The new witness has dimension vector d=(3,2,1,1), total dimension seven.
Its matrices, in arrow order x,u,v,w, are

```text
x = [[0,1,1], [0,0,0], [0,0,0]]
u = [[0,1,0], [1,0,0]]
v = [[0,0,1]]
w = [[1], [0]]
```

The [new verifier and manifest](../../../results/brick-conjectures/faithful-tau-defect-two.md)
check the relations, End(M)=F₅, ann(M)=0, Ext¹(M,M)=0, the two τ-Hom
dimensions, and isomorphism with module 20 in that existing complete census.
The census is reused rather than recomputed.

## Numerical cut data

Write sᵢ=dim Hom(Sᵢ,M), tᵢ=dim Hom(M,Sᵢ),
eᵢ=dim Ext¹(M,Sᵢ), and fᵢ=dim Ext¹(Sᵢ,M). The exact vectors are

```text
s=(2,0,0,1),    t=(0,2,1,0),
e=(1,0,0,1),    f=(1,2,1,0).
```

Hence s−e=(1,0,0,0), t−f=(−1,0,0,0). The two weighted sums are
U=Σdᵢ(sᵢ−eᵢ)=3 and V=Σdᵢ(tᵢ−fᵢ)=−3. Their sum is zero, as predicted by
the [minimal-presentation identity](2026-10-04-181405-weighted-brick-cut-tests-and-faithfulness-obstructions.md).
The strict socle inequality at vertex 0 supplies a brick quotient of
dimension six by the existing local criterion. This example has no gap.

## Field and evidence scope

The direct calculation is over F₅. Hom and Ext commute with scalar
extension for these finite-dimensional modules. The split minimal
projective and injective presentations, and hence their τ-Hom dimensions,
are preserved by extension to K. The referenced complete split census
supplies representation-finiteness over K. No assertion in another
characteristic is made by this certificate package.

## Canonical implications

The sum of the two τ-Hom dimensions cannot be bounded by one for every
faithful brick in finite representation type. Weighted positivity is a
strictly less restrictive sufficient route and remains unproved in general.
The full brick no-gap question remains open.
