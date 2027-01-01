# Enlarging a generator by transposes of modules of different grades

Date: 2027-01-01T07:33:02+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be a finite-dimensional algebra with a finite generator U,
and let E=End_R(U) have finite global dimension g≥4. Assume E is
Auslander regular. We use the following formulation on both
sides: for every finite module N, every composition factor of
Ext_Eⁱ(N,E) has grade at least i. Here grade at least i means that
all Ext into the regular module vanish in degrees below i.
For example this holds when the j-th term of the injective
resolution of the regular module has projective dimension at
most j on both sides. Indeed a simple occurring in the indicated
Ext embeds into an injective summand of the resolution of the
opposite regular module in a degree j<i only if that injective
has nonzero Hom from Ext_Eⁱ(N,E). If I is this summand,
duality identifies this Hom with the dual of
Ext_Eⁱ(N,E)⊗_E DI, with sides ordered as appropriate. The latter
tensor equals Ext_Eⁱ(N,DI) when I is injective, since DI is
projective, and the Ext group vanishes by id DI≤j.

Choose a set of right simple E-modules Σ containing **all**
simples of grade at least g and contained in the simples of
grade at least three. Let B be the quotient supported on Σ,
i.e. kill all omitted primitive idempotents. Suppose V is a finite
generator over B such that all B-modules have proper add V
resolutions of length ≤b. Then

    gen.dim R ≤ max(g−1,b+2).                                     (1)

There is a specific generator W witnessing this. For each finite
E-module L choose Y_L with

    H Y_L=Ω_E² L,        H=Hom_R(U,−),

by taking the kernel between members of add U given by a
projective presentation of L. Set W=U⊕Y_V. Then every X for
which HX is a second syzygy over E has a proper add W resolution
of length at most max(g−3,b). This includes the kernels between
members of add W since the second syzygies over E are closed
under kernels.

If R is self-injective the result also bounds its representation
dimension. Unlike the [top grade criterion](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
we allow tests of grade three and above to occur together. The
proof uses the filtration of the double dual by Ext groups.

## Second syzygies

Write * for the regular dual into E. Every second syzygy M is
reflexive. Indeed write M=ker(P→P′) between projectives and put
J=im(P*→M*). Then M*/J is a second Ext into E and has grade
at least two. Thus M**=J* embeds into P. Its image contains M
and maps to zero in P′ because P′*→P*→J is zero. This proves
reflexivity.

A kernel between two reflexive modules over E is a second
syzygy. For f:N→N′ between reflexives use its dual and identify
the kernel with (coker f*)*. Any dual is a second syzygy by
dualizing a projective presentation.

For (1) only the second-syzygy assertion is needed. Consequently
a bound on the proper resolutions claimed above bounds
gl.dim End_R(W) by two more, by taking kernels between
representables.

## The first two degrees of the dual complex

Write M=HX, so M*=Hom_R(X,U), and set

    Tⁱ(M)=Ext_Eⁱ(M,E),        Qʲ(M)=Ext_Eʲ(M*,E).

For i,j>0 these have all composition factors of grade at least
i+2 and j+2 respectively, since M and M* are second syzygies.
We write Q=Q¹ and t for the largest submodule supported on Σ.
For a B-module L one has

    Q(H Y_L)=L,             pd (H Y_L)*≤1,
    Hom_R(Y_L,X)/[U] = Hom_E(L,Q(M)).                              (2)

Here [U] denotes the maps factoring through add U. Indeed a
projective presentation P₁→P₀→L has dual P₀*→P₁* with zero
kernel and cokernel (Ω² L)* by the grade-three assumption.
Dualizing again gives the first identities. For the last use
full faithfulness of H and reflexivity to work with the duals.
A map L→Q(M) lifts on P₀ to the degree-one cycles of the dual
of a projective resolution of M*. The induced map on P₁ takes
values in the degree-one boundaries, so lifts to degree zero.
Dualizing gives a map M*→(H Y_L)*. A map inducing zero on Q
factors through a projective by subtracting the homotopy
provided by the lift through the degree-one boundaries. This
gives (2), as in the top grade criterion.

Take a right add W approximation W₀→X and put P=H W₀ and
N=H ker(W₀→X). We have a short exact sequence

    0 → N → P → M → 0,

and Q(P)→Q(M) is a right add V approximation by (2).
In particular its image is tQ(M), since V generates B.
Set J=im(P*→N*) and D=ker(T¹(M)→T¹(P)). Then

    0 → M* → P* → J → 0,        0 → J → N* → D → 0.               (3)

Every composition factor of D has grade at least three. Thus
Q(N)=Ext_E¹(J,E) and Q²(N) embeds into Ext_E²(J,E). The
first sequence in (3), using pd P*≤1 and reflexivity, gives

    Q(N)=ker(Q(P)→Q(M)),        Ext_E²(J,E)=Q(M)/tQ(M).

Since Q²(N) is supported on Σ while the latter quotient has
no submodule supported there, Q²(N)=0. In particular Q(N)
is supported on Σ and follows an ordinary proper resolution
of tQ(M) on iterating the argument.

## The higher degrees

We spell out the step controlling D when Q(M) is supported on
Σ and

    Qʲ(M)=0        for 2≤j≤a,       a≥1.

The range is empty for a=1. Then D has composition factors
of grade at least a+3. To see this let

    C_M=τ_{≥1} RHom_E(M*,E).

The triangle M→RHom_E(M*,E)→C_M and derived biduality give
a natural identification

    T¹(M) = H² RHom_E(C_M,E).

Here derived biduality is immediate from a finite resolution by
finite projectives. The truncation triangle with left term
Q(M)[−1] gives a natural map

    T¹(M) → Ext_E³(Q(M),E)

whose kernel has composition factors of grade at least a+3.
Indeed it is a quotient of a submodule of the degree-two dual
cohomology of τ_{≥a+1} C_M. By successive truncations the
latter has a filtration by subquotients of
Ext_E^{j+2}(Qʲ(M),E) with j≥a+1, giving the claim by the
Auslander condition. For P the same natural map is an
isomorphism since pd P*≤1. Also Q(P)→Q(M) is epic with
kernel of grade at least three, so the induced map on third
Ext into E is injective. This proves the assertion about D.

Write Mₙ for the nth successive kernel after applying H.
For n≥1 we claim

    Qʲ(Mₙ)=0              if 2≤j≤n,
    Qⁿ⁺¹(Mₙ) has no nonzero submodule supported on Σ.

The first approximation gives the assertion for n=1.
For the step from n to n+1, use a=n and M=Mₙ in the
argument just given. Thus D in (3) has grade at least n+3.
The degree-two group of Mₙ₊₁ vanishes since Q(Mₙ) is
supported on Σ. For 3≤j≤n+2 the second exact sequence in
(3) injects Qʲ(Mₙ₊₁) into Ext_Eʲ(J,E)=Q^{j−1}(Mₙ),
using the vanishing of Ext_Eʲ(D,E). This proves the induction.

For n=g−3 the last possible positive group above degree one
is Q^{g−2}(Mₙ) since Mₙ* is a second syzygy. It has no
nonzero submodule supported on Σ by the induction, and is
itself supported on Σ since its simple factors have grade
at least g. Hence all Qʲ for j≥2 vanish at this step and
at every subsequent step.

After max(g−3,b) steps Q belongs to add V by proper resolution.
Since the current M* has projective dimension at most one,
the first argument of (2) identifies the current object with
a lift Y_L for L∈add V up to add U summands. Explicitly dualize
a length-one projective resolution of M* to obtain a projective
presentation of Q with second syzygy M, and split off the
contractible pairs. Thus the current object belongs to add W.
This proves the claimed bounds.
