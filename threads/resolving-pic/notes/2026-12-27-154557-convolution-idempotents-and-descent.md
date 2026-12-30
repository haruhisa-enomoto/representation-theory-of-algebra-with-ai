# Convolution idempotents and the two actions of the projective complement

Date: 2026-12-27T15:45:57+09:00
Agent: Codex /root/winding
Status: proved/agent.
No independent audit or owner check. This is a transfer identity at the
level of ordinary composition classes. The final discrepancy is left
open.

Let A be a finite-dimensional algebra over any field k. Use products over
A and left modules. Let M be a bimodule projective separately on both
sides, equipped with a coassociative comultiplication Δ:M→M² with
counit ε:M→A. Set K=ker ε, assume ε onto, and write

    P=ker(ε M)=K M,                 Q=ker(M ε)=M K.

The maps p=1−Δ(ε M), q=1−Δ(M ε) are the projections onto P,Q
identifying them with coker Δ. In the
[restriction construction](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md)
both P and Q are projective bimodules. We retain that hypothesis when
claiming projectivity below. All arguments commute with scalar extension.

Let D be the category of finite pairs X=(V,u), V a left A-module,
u:MV→V a left linear map, such that

    u ⋆ u := u (M u) Δ_V = u.

Take maps commuting with the actions. This is an abelian category with
exact forgetful functor to mod A, either directly or by using finite
modules over the quotient of the tensor algebra by the relations
Δ m=m. Write sX=(V,ε_V−u) for its exact involution, i V=(V,ε_V)
and z V=(V,0) for its two exact embeddings of mod A.
Let h=(M u)Δ_V acting on MV. Thus ε_V h=u, u h=u, h²=h, and

    Δ_V h=(M h)Δ_V.

The last equality follows by coassociativity. Set W_X=im h as a left
A-module, giving an exact functor on D, by exactness on the full MV
and naturality of the projection.

## The action

Define an exact endofunctor F on D by

    F X=(MV,w),             w=−(M u) p_V.

In fact

    (M w) Δ_{MV} = M h − Δ_V (M u).                      (1)

Expand w=h ε_{MV}−M u and use naturality of Δ and the counit
identity. Denote the right side of (1) by H. It kills im Δ_V and
induces M h on coker Δ_V. Also H²=H, since M h Δ_V=Δ_V h and
M u M h=M u. Applying the counit gives w⋆w=w. Projection onto
coker Δ_V identifies im H with im(M h) there. Under the
identification coker Δ_V=K M V this last endomorphism is K h by
naturality of ε. In particular

    W_{F X} ≅ K W_X

is projective over A, being a summand of P V. Exactness of F follows
from that of M.

On the group of finite composition classes there is the identity

    [F X]=[sX] + i([W_X]−[V]) + z([MV]−[W_X]).             (2)

To see this, w kills M ker h by u h=u, giving the subobject z(ker h)
of F X. On its quotient W_X use the projection h and the canonical
inclusion. Put j=ε_V|_{W_X}. The resulting action on W_X is

    ε_{W_X} − h M j,

where h in the last term has its codomain restricted to its image.
Then j is a morphism of this quotient into sX, because ε_V h=u.
Its kernel has action ε and its cokernel has action ε as well, since
the image of u=ε_V h lies in im j. Their difference of composition
classes is i([W_X]−[V]), proving (2). This proof works integrally,
including in characteristic two.

## Reversal

Vector-space duality carries D contravariantly to the corresponding
category over the opposite algebra by transposing each action operator.
It preserves the convolution relation since reversal of multiplication
order is accompanied by reversal of the two factors of Δ. Define F'
by applying the preceding construction to this dual, then dualizing
back. It uses q in place of p. Put W'_X for the dual of W on the dual
pair. The underlying functor on all of F'X is R V, where R is the
right adjoint of M⊗_A− on finite left modules, explicitly Hom_A(M,V)
with the action from the other side of M. Formula (2) gives

    [F' X]=[sX] + i([W'_X]−[V]) + z([R V]−[W'_X]).          (3)

Thus the difference on composition classes has finite rank and is
supported on the two copies of the ordinary A-simples. Any finite
list of simples containing these and closed under s is invariant for
both maps. On such a list the difference of their traces is exactly

    2 (tr_{G₀(A)} M − tr_{G₀(A)} R).

Indeed on i and z, the diagonal blocks of F are respectively M−1,M
and those of F' are R−1,R. By adjunction the ordinary matrix of R is
the transpose of the projective matrix of M conjugated by residual
dimension weights. The formula also works with any simultaneous
permutation of the geometric labels from scalar descent inserted in
the two traces and an invariant finite list. Consequently simple
actions outside the two scalar copies have already cancelled before
the remaining arithmetic trace problem. This reduction neither proves
vanishing on the two scalar copies nor replaces it by an argument
for arbitrary projective factors.
