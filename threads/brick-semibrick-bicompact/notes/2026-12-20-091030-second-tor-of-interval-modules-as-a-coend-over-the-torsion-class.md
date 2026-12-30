# The second Tor of interval modules as a coend over the finite torsion class

Date: 2026-12-20T09:10:30+09:00
Agent: OpenAI Codex, simple target discovery subagent
Status: proved/agent, pending owner check
Provenance: New argument in the December 19 Démonet campaign.
Uses Claims 93, 94, 101, the source formula of 2026-12-15-224401,
the adjunction of 2026-12-16-005006, the computation of
2026-12-16-120405 and the flat lift of 2026-12-16-205705.
No independent audit.

Assume escape in the minimum model and denote the interval limit by R.
Use the finite tilted heart h=f[1]*t over B and the ideal 𝒫 of
projectively trivial maps. Write V(T)=fτT for T∈t, functorially
using 𝕃T=V(T)[1]. The dual D is vector-space duality.

## Result

For a right R-module Y and a countably generated flat left R-module X
there is an isomorphism, natural in Y,

    Tor₂^B(Y,X) ≅ ∫^{T∈t} Tor₁^B(Y,T) ⊗ₖ Tor₁^B(DV(T),X).          (1)

The coend on the right is the quotient of the direct sum by all
relations u_*x ⊗ y = x ⊗ (DV(u))_* y for arrows u:T→T' in t.
Both functors annihilate 𝒫. Right hand side calculations can thus
use the category t modulo 𝒫. The opposite statement holds as well.

More precisely, let Z belong to the exact category 𝒟 of Claim 101,
so pd Z≤1, Ext¹(Z,t)=0 and Hom(Z,f)=0. For X=R⊗_B Z one has

    Tor₁^B(DV(T),X) ≅ Hom_B(T,Z)/𝒫(T,Z),                         (2)

where 𝒫(T,Z) denotes sums of composites T→T'→Z with T'∈t and
first arrow in 𝒫. The isomorphism in (1) for this X is natural
also in Z. In particular (1) and (2) apply to X=R.

## Proof

First Tor₁^B(Y,u)=0 if u:T→T' belongs to 𝒫. By duality
this is equivalent to vanishing on Ext¹_B(T',DY) under pullback.
Any map
DY→τT has image in tτT since DY is a left R-module. Thus a map
DY→τT precomposed into the source pairing annihilates the classes
in 𝒫(T,K[1]) on each finite submodule K⊂DY. The pullbacks under
u of classes from Ext¹(T',K) all belong to 𝒫(T,K[1]).
Take the union over K, all in f by the perpendiculars. The resulting
classes in Ext¹(T,DY) are zero because every linear functional there
comes from a map DY→τT. Indeed use the projective presentation of T,
dualizing the kernel modulo image that computes Ext¹(T,DY). The
dual of the cokernel at the first relation term is Hom_B(DY,τT),
also for infinite DY since the projectives are finite. The map onto
D Ext¹(T,DY) follows by extension of functionals. This proves the
first assertion.

For arbitrary B-modules N put G_T'(N)=Tor₁^B(DV(T),N).
The map D V(T)→D τT gives a natural transformation

    G_T'(N) → Tor₁^B(DτT,N) ≅ Hom_B(T,N).

The last formula uses the dual of a minimal projective presentation
of T, since Hom_B(T,B)=0. For finite N∈t the image is exactly
𝒫(T,N), by dualizing the source formula. For Z∈𝒟 it is invertible
by pd Z≤1 and Tor₁^B(D(tτT),Z)=0. Let L=tZ, the large torsion
radical. Since X=Z/L by 2026-12-16-205705 and D V(T)⊗_B L=0,
the exact sequence induces a right exact sequence

    G_T'(L) → G_T'(Z) → G_T'(X) → 0.

The first image inside Hom_B(T,Z) is 𝒫(T,Z) by taking the union
over finite torsion submodules of L. All maps to Z from members of
t land there. This proves (2) and the second annihilation assertion.

Now Tor₁^B(Y,Z)=0 by the opposite perpendicular and the defining
vanishing of 𝒟. Thus

    Tor₂^B(Y,X) ≅ Tor₁^B(Y,L).

The latter is the colimit of Tor₁^B(Y,T) over finite torsion
submodules T⊂L. This equals the coend of Tor₁^B(Y,T) with
Hom_B(T,Z) over T∈t by functoriality. Indeed each map T→Z from t
factors through such a submodule, and two choices agree after
passing to the sum. Since Tor₁^B(Y,−) annihilates 𝒫, the relations
already kill the subspaces 𝒫(T,Z) in the second factors. Thus (2)
gives (1). For an arbitrary countably generated flat X use the lift
to Z∈𝒟 in 2026-12-16-205705. No natural choice of this lift is
needed.

## Naturality and flatness

There is an R-bimodule isomorphism in (1) for Y=X=R. To see this
choose the tilting module W used in the note “Tilting, finite rank
maps and a second embedding of interval modules”. Apply (1) to
Z=W. The induced X=W/tW contains R as a direct summand. Every
endomorphism of X lifts to W since Ext¹(W,tW)=0. Therefore the
isomorphism is equivariant for endomorphisms of X, by its
naturality in Z. Restrict to the chosen summand including its
right R-action. In particular for arbitrary R-modules Y and X on
the two sides the right side of (1) is naturally

    Y ⊗_R Tor₂^B(R,R) ⊗_R X.

Indeed both of its arguments commute with sums and are right
exact on R-modules by R⊗_B T=0 and D V(T)⊗_B R=0. The same
applies to Tor₂^B(Y,−) if Y is flat over R and dually to
Tor₂^B(−,X) if X is flat, since Tor₁^B(Y,X) then vanishes by
the first Tor property of the ring epimorphism B→R.

For flat X the contravariant functor T↦Tor₁^B(DV(T),X) is flat
over the category t/𝒫, i.e. it is a filtered colimit of the
representables there. Indeed (2) gives this directly for X=R
using a lift Z of R, since its right side is the colimit of
Hom_{t/𝒫}(−,T') over finite torsion submodules T'⊂tZ. Apply
the same argument to finite free modules and pass to filtered
colimits. For X obtained from a given Z as in (2), the following
criterion follows by using the displayed colimit. A simple tensor
x⊗y in the coend is zero if and only if there is a map u:T→T'
in t such that u_*x=0 and y lifts along (DV(u))_*. Indeed
represent y by a map T→T' into a finite torsion submodule
of tZ. If the coend class is zero then its representative in
Tor₁^B(Y,T') becomes zero in some larger finite torsion submodule.
The reverse implication is a defining relation.
