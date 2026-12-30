# The algebra preserving the negative submodule of the semistable middle

Date: 2026-12-29T18:16:42+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner review. No independent audit.

Work as in the [three-brick result](2026-12-29-171105-three-bricks-and-a-single-epimorphism-source-at-an-extreme-ray.md)
at a primitive ray a, with minimal projective resolution P of G,
the semistable category W, and the sequence

    0 → N → C → U → 0,              C∈W,    U∈L=Fac G,   N∈V^⊥,

where V=ker Ext¹(G,−). Use a sufficiently late ray so B embeds
in the finite localization D=B_P: every W-simple is faithful.
Write

    H = {z∈D : zN⊆N in C}.

Then B⊆H⊆D and

    D/H ≅ U ⊗ₖ DN                                                  (1)

as H-bimodules. Here DN denotes the vector-space dual of N.
The induced complex P_H=H⊗_B P is a projective resolution of U
and U is exceptional over H, in the sense

    End_H(U)=k,              Ext¹_H(U,U)=0,              pd_H U≤1.

Its translate over H is N. The universal localization of H at
P_H is still D, its semistables are exactly W, and H has the
same rank as B with unimodular restriction on composition classes.
Finally

    H/B∈L,      Dₖ(H/B)∈V^⊥,       as left B-modules,

where Dₖ denotes k-duality. In particular at a positive-side ray
the right dual belongs to f. The other sign here uses L, which
need not lie in t.

## Proof

Use Γ=End_B G and J=rad Γ. The [one-inverse presentation](2026-12-07-045610-a-linear-presentation-of-a-presilting-localization.md)
gives an isomorphism

    D/B ≅ Dₖ(τG) ⊗_Γ G,

with the outer actions on the indicated factors. The action of
the chain endomorphisms factors through Γ since the terms are a
resolution and chain homotopies vanish on the two cokernels.
Under this formula the evaluation z↦(N→C→U), using z in C,
is the balanced product of the two projections to their Γ-tops,

    Dₖ(τG) → DN,                  G → U.

Here are details. The maps on the second factor are the canonical
quotient G→U=G/JG. On the first factor use
Dₖ(τG)=Ext¹(G,B). The boundary

    Hom(G,U) → Ext¹(G,N)

is an isomorphism because Hom(G,C)=Ext¹(G,C)=0. Use its value at
the quotient G→U as the generator ξ of Ext¹(G,N). For x∈N, view
x:B→N as a module map. Pushout gives the scalar functional
Ext¹(G,B)→Ext¹(G,N)=kξ. These functionals identify DN as the
Γ-top of Ext¹(G,B). Indeed the dual of Ext¹(G,−) is represented
on modules by τG, by dualizing the projective resolution.
The nonzero map N→τG under this duality embeds N as the kernel
of all radical endomorphisms of τG, by the [two bricks of a ray](2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md).

For a tensor represented by l:P₁→B and b:B→P₀ the action
on x∈N is obtained by lifting x l through Hom(P,C), which is
invertible on evaluation, and composing the result with b and
then C→U. The composite G→U before applying b has boundary
the class of x l, by definition of the connecting map. This
gives the asserted product up to one choice of global sign.
In particular the map is onto and its kernel is H/B. It respects
the outer H-actions by the definition of H, proving (1).

The kernel on the balanced tensor is the image of either
Dₖ(τG) J ⊗_Γ G or Dₖ(τG) ⊗_Γ JG. It is therefore generated
on the left by G and on the right by Dₖ(τG). These are exactly
the two stated signs.

Apply derived tensor over B with G to (1). Tensoring D with
P makes the differential invertible. On the right in (1) we
have DN⊗_B G=0 and Tor₁^B(DN,G)=Dₖ Ext¹_B(G,N)=k.
The long exact sequence proves the resolution assertion.
The dual calculation of the Nakayama kernel gives N: indeed
Hom_B(H,τG) is Ext¹_B(U,τG)⊗N by applying Hom_B(−,τG) to
the sequence H→D→U⊗DN. Both Hom and Ext¹ from D into τG
vanish since D restricts into W, and Ext¹_B(U,τG) has dimension
one. Here one uses the dual projective resolution, an injective
coresolution of τG because Hom_B(G,B)=0. End_H(U)=k follows
from the B-brick property. Derived adjunction gives
Ext¹_H(U,U)=Ext¹_B(G,U)=0.

Every H-module whose restriction lies in W admits the D-action
from inversion of P, with the same H-action. Indeed the actions
agree on B and their difference at each vector factors as a
B-map from H/B into the module, necessarily zero by H/B∈L.
This also proves the universal localization assertion by using
the left regular module of any target inverting P_H and its
right multiplications. Thus W is the semistable category over H
by the evaluation test. Since P_H is indecomposable presilting,
its rank is one less than that of H. This proves equality of ranks.
The W-simple classes together with U form an integral basis over
B by the lower completion heart. They are all restrictions of
H-modules, proving unimodularity.
