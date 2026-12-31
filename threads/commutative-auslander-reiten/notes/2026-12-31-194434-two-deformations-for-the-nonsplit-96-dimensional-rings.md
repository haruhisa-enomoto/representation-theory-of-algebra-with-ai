# ARC for the nonsplit 96-dimensional rings by two independent deformations

Date: 2026-12-31T19:44:34+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

## Statement

Let (B,m) be a commutative Artinian local ring. Take a,c,b,d∈m and
α∈B. Define R over B by five commuting variables u,v,w,z,t and

    u²=v²=wz=(αu+v)w=(u+v)z=0,
    w²+(αu−v)(t−a)=bw,       z²+(u−v)(t−c)=dz,
    w(t−c)=z(t−a)=(t−a)(t−c)=0.                         (1)

This is finite free of rank twelve and local. It satisfies ARC for
every finite module under any of these conditions.

1. m³=0, in arbitrary characteristic, including mixed characteristic.
2. B is a split finite-dimensional local k-algebra and B⊗_k K satisfies
   ARC for every extension field K of k. This includes every such
   Gorenstein B with m⁴=0.
3. In place of an Artinian base, B is complete Noetherian normal local.

In the split case of 2 the conclusion also holds after every field
extension. Thus one may repeat (1) any finite number of times with
fresh choices of coefficients in the maximal ideal of each successive
ring. Conversely ARC(R) implies ARC(B) in all these constructions by
faithful flatness, since scalar extension transports the two Ext
vanishings and reflects projectivity.

In particular take the [eight-dimensional coefficient algebra and the
two-direction family](2026-10-28-045532-parameter-connections-and-varying-coefficient-algebras.md#3-a-relative-parameter-that-cannot-be-removed)

    B=k[b,x,y,s]/(b²,s²,xy,bx+2xs,by+ys,bx+y²,by−x²).

Set α=2, a=c=0, and d=λb in (1). This includes the
[original nonsplit ring](2026-10-28-062108-endomorphism-valued-seeds-and-scalar-extensions.md)
at λ=0 and the varying family at any scalar λ, over the fields of the
respective constructions. All satisfy ARC. The coefficient-restriction
assumptions, deformation tests on the module and multiplicity bounds
are unnecessary for this conclusion. It also covers the three
[residual tangent directions](2026-10-27-144759-negative-ring-deformations-and-unchanged-ext-tails.md)
and all their first-order combinations, by letting b,d,c be the three
coefficients times ε over the dual numbers and a=0.

## A free family

Use the same presentation over D=B[[X,Y]] with coefficients replaced by

    A=a+X,     C=c,     P=b+Y,     Q=d+Y

in the positions of a,c,b,d. Denote the resulting algebra by H and write
δ=A−C. Since B is complete, δ is a regular parameter by translation.
The following twelve elements generate H over D.

    1, u, v, uv, t, ut, vt, uvt, w, uw, z, uz.           (2)

Indeed t² reduces to a linear expression in t. Mixed products involving
both w,z vanish. In products containing w one can replace v by −αu and
t by C, and in products containing z replace v by −u and t by A.
The two remaining square relations reduce higher powers.

After inverting δ the two roots of the polynomial for t split the
ring into two factors. In the factor t=A we have w=0 and
v=u+(z²−Qz)/δ. The presentation becomes

    u²=0,     z(z²−Qz+2δu)=0.

The relation v²=0 follows from u²=0 and (v−u)(v+u)=0. Conversely these
two equations imply every original relation after substitution. For
t=C we have z=0 and v=αu−(w²−Pw)/δ. The presentation becomes

    u²=0,     w(w²−Pw−2αδu)=0.

Both are monic towers of rank six. The surjection from the free module
on (2) therefore becomes an isomorphism after inverting δ. Its kernel
is zero by regularity of δ on the free source. Reducing modulo (X,Y)
proves the basis assertion for R as well. Both H and R are local since
their closed fibers have nilpotent variables and residue ring the
ground field. In particular H is a complete local ring.

## The second splitting when the roots of t coincide residually

For a local Artinian D-algebra L suppose δ maps to a nonunit and
P,Q to units. In H⊗_D L the variables u,v are nilpotent. Modulo
the maximal ideal of L and u,v, the element t reduces to the common
root of its quadratic up to a nilpotent. Killing this nilpotent leaves

    w(w−P)=z(z−Q)=wz=0.

There are three local factors, distinguished by whether w is a unit,
z is a unit, or both lie in the maximal ideal. This follows also by
idempotent lifting modulo a nilpotent ideal.

* When w is a unit, z=0, t=C and v=−αu. The equation
  w(w−P)=2αδu gives w=P+2αδu/P, since u²=0. This factor is L[u]/(u²).
* When z is a unit, w=0, t=A and v=−u. Now z=Q−2δu/Q and the same
  presentation L[u]/(u²) results.
* In the remaining factor the equations determine w and z uniquely
  in the radical from u,v,t, which satisfy
  u²=v²=(t−A)(t−C)=0. Indeed over the local Artin algebra
  L[u,v,t]/(u²,v²,(t−A)(t−C)), the quadratics for w,z each have
  a simple residual root zero, which lifts uniquely. Their equations
  show that w is a multiple of (αu−v)(t−A) and z of (u−v)(t−C),
  because P−w and Q−z are units. Thus all other relations hold.
  Substitution gives inverse maps and this rank-eight algebra is the
  third factor.

No step divides by 2 or α. All factors, including those in the case
δ invertible, are successive monic extensions of L. In the invertible
case a monic polynomial may split further. Its local factors are
obtained by Hensel factorization at each step. When L has ARC, all
these factors have ARC. For clarity, in the two cubics the residual
polynomial is Z²(Z−r). Separate the zero root and the simple root
when r≠0. Every local tower therefore has the same residue field and
is cut out by monic distinguished polynomials after translating the
roots. Each step is a regular quotient of a formal power series
ring in one variable. The [complete regular-element equivalence](2026-10-27-093818-literature-and-status.md#checked-statements-and-scope)
(Claim 4) first gives ARC for that power series ring by killing the
variable, then for the quotient by the distinguished polynomial.

## Detecting all modules in codimension one

Both D and H satisfy S₂. For D this follows from Cohen–Macaulayness
in the Artinian case, and normality of formal power series rings over
a complete Noetherian normal local ring in case 3. For H use finite
freeness, equality of heights by integrality and flat going down,
and persistence of regular sequences. Let q be a prime of D of
height at most one. It cannot contain δ together with either P or Q.
Indeed each pair is a translated pair of power series parameters.

For B Artinian the primes correspond to primes of k[[X,Y]], where
k=B/m. If q has height one, take h lifting a generator of the
height-one prime in k[[X,Y]] and set L=D_q/hD_q. If q has height
zero set L=D_q. In the first case h is regular on D_q by the finite
filtration by powers of m, whose layers are free over the localized
residue power series ring. In both cases L is Artinian local with
maximal ideal mL. In case 1 it satisfies ARC by
[Huneke–Şega–Vraciu, Theorem 4.1(1)](2026-10-27-151332-all-module-arc-over-graded-short-coefficients.md#exact-literature-input).
In case 2 choose h in k[[X,Y]] itself. Then L=B⊗_k κ(q), so the
assumption gives ARC. The short Gorenstein case uses
[classical-conjecture-campaign:85](../../homological-implications/notes/2026-09-13-061034-tachikawa-for-all-short-commutative-gorenstein-algebras.md),
proved/agent, applied also after scalar extension. For case 3 the same
argument uses L=κ(q), killing a uniformizer of the DVR D_q at height
one.

In all cases, either δ is invertible in L or P,Q are both invertible.
The two splittings above prove ARC for every local factor of H⊗_D L.
When h was used it remains regular after tensoring with H and
localizing at a prime above q. Regular-element ascent therefore proves
ARC at **every** localization of H of height at most one. By
[Kimura's S₂ criterion](2026-10-27-093818-literature-and-status.md#checked-statements-and-scope)
(Claim 2), H satisfies ARC. Since X,Y are H-regular and H is complete,
Claim 4 gives ARC for H/(X,Y)=R. The two independent parameters ensure
that no height-one localization is left in the original unsplit case.

## Canonical and free idealizations

Suppose B is split Artinian with m³=0 and R is as in (1). It is
Frobenius over B. In the closed fiber use the functional taking the
uvt-coordinate in (2). For the pairing of degrees one and two, use
the pairs u with vt, v with ut, t with uv, w with uw, z with uz.
Their products all have uvt-coordinate one, and the off-pair
coordinates vanish by (1). The pairing between degrees zero and three
is also perfect. Lifting this functional over B makes the multiplication
pairing invertible by Nakayama. Thus, with D_k denoting k-duality,

    D_k R ≅ R⊗_B D_k B,       R⋉D_k R ≅ R⊗_B (B⋉D_k B).

The base B⋉D_k B is split Gorenstein with radical fourth power zero,
since m³=0. The second case of the theorem applied over this base proves
ARC for the canonical idealization. In particular the **192-dimensional**
canonical covers of the nonsplit 96-dimensional rings satisfy ARC for
all modules, of arbitrary width and with arbitrary action of the kernel.
Further canonical covers are just dual-number extensions since these
rings are Gorenstein. Free idealizations are also covered by
[Claim 92](2026-12-06-003748-free-idealizations-and-relative-gradings.md)
and the rank-one case by Claim 4.
