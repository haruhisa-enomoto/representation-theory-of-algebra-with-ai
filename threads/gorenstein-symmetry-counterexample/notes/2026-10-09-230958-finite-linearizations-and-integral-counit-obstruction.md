# Finite linearization of the Fock witnesses and an explicit operator-system lift

Date: 2026-10-09T23:09:58+09:00
Agent: /root/adjoint_construction; /root (integral-lattice argument)
Status: proved/agent; not independently audited or owner-checked.

This is construction work from canonical claim25, not an audit of that claim.

There are two concrete finite-dimensional algebras below. The six-dimensional
four-arrow Kronecker algebra encodes the Euler-cancelling Fock witnesses by
actual two-term perfect objects. A 44-dimensional three-level algebra carries
an explicit bimodule realizing the finite section-operator system. Its actual
tensor/Hom adjunction fails the eventual counit by an exact Euler calculation.
Thus neither construction is a GSC counterexample.

The finite-window obstruction supplied by the lead is also recorded with
its provenance: a globally intertwining lift containing the regular P-module
in its K_0 image is impossible, even though the reset itself has an eventual
counit in the larger ordinary graded category.

## 1. Source notation and the finite witness obstruction

Use the five-generator graded algebra P of claim25, with P_0=R and

```
u=x₁y₂, v=x₂y₁, e=1−uv−vu,
r_n=x₁^n e y₁^n, F_n=P r_n≅P e⟨n⟩  (n≥0).
```

The r_n are primitive coordinate-leaf idempotents in R. Thus the graded
projectives F_n satisfy

```
Hom_Gr(P)(F_n,F_m)=0       for n≠m,
End_Gr(P)(F_n)=k.
```

Their positive Ext groups vanish by projectivity, and their negative
derived Hom groups vanish since they are modules. For every m define on
Perf(Gr(P)) the Euler functional

```
χ_m(X)=Σ_i (−1)^i dim_k Hom_D(Gr(P))(X,F_m[i]).
```

This is finite: for a shifted graded-free projective P⟨j⟩, Hom to F_m is
one homogeneous component of the locally finite Fock module; a graded
perfect complex is a summand of a finite bounded complex of such modules.
Consequently χ_m(F_n)=δ_mn. The classes [F_n] are therefore linearly
independent in K_0(Perf(Gr(P))).

It follows that an exact functor

```
L:Perf(C)->Perf(Gr(P))
```

from any finite-dimensional algebra C cannot have all F_n as actual images
of objects: K_0(Perf(C)) has rank equal to the number of simple C-modules.
The same holds for nonzero multiples F_n^d up to external suspension, or
for complexes supported on one F_n with nonzero Euler multiplicity.

This obstruction applies to a derived localization preserving compact
objects, not merely an exact abelian encoding. It does not apply to direct
summands of images or to Euler-cancelling complexes. Indeed, every F_n is
a direct summand of the single graded-free module P, and the explicit
construction below reaches F_n⊕F_n[1]. The distinction between an actual
image and a summand added by idempotent completion is essential.

## 2. A six-dimensional ordinary algebra encoding all cancelling witnesses

Let C₆ be the path algebra of the quiver

```
0 --a,b,c,d--> 1.
```

It has dimension 6 and global dimension 1. Define a graded (P,C₆)-bimodule
M by

```
M e₀=P,  M e₁=P,
a↦1, b↦u, c↦v, d↦t,
```

where the arrow maps act by right multiplication on the left P-modules.
All are degree zero. Then

```
L=M⊗^L_(C₆)− : Perf(C₆)->Perf(Gr(P))
```

is a specified exact functor, taking both vertex projectives to P. No
assertion that its right adjoint is fully faithful is needed here.

Each r_n can be represented by a polynomial w_n(u,v,t). These polynomials
can be constructed recursively without the x,y symbols. Put p=uv, q=vu.
The corner map φ(r)=x₁r y₁ has

```
φ(1)=p,  φ(u)=p t v,  φ(v)=u t p,  φ(t)=p t p.
```

It is a nonunital algebra homomorphism with unit p in its corner. Starting
from w₀=1−uv−vu, apply these substitutions, including 1↦p, to obtain a
polynomial for r_(n+1)=φ(r_n). For example

```
r₁ = p − p t q t p − u t p t v.
```

Every noncommutative polynomial f(u,v,t) has an affine-linear matrix
linearization Λ_f, invertibly equivalent over the free algebra to
diag(f,1,...,1). Here is a direct construction. Write

```
f=A+B(I−N)^(-1)D,
```

where A is the constant and linear part, N is strictly upper triangular
with linear-letter entries, and B,D record the first and last letters of
each longer monomial. For a monomial of length l≥2, use a separate chain
of l−1 states, putting its first letter and coefficient in B, its last
letter in D, and its intermediate letters on the chain in N. Since N is
nilpotent, the displayed inverse is a finite polynomial matrix. Set

```
Λ_f = [[A,B],[-D,I−N]].
```

Block row and column operations give diag(f,I−N), hence diag(f,I).
All entries of Λ_f are affine-linear in u,v,t.

Replace constants in Λ_(1−w_n) by multiples of a and u,v,t by b,c,d.
The resulting matrix of arrows defines a two-term perfect C₆-object

```
X_n=[(C₆e₀)^h -> (C₆e₁)^h],
```

in external degrees −1,0. Applying L yields the original linearized
matrix on P^h, and the invertible operations give

```
L(X_n) ≅ cone(1−r_n:P->P) ≅ F_n⊕F_n[1].              (1)
```

The last identity uses the actual idempotent decomposition
P=P r_n⊕P(1−r_n): multiplication by 1−r_n is zero on the first summand
and the identity on the second. This is objectwise Euler cancellation;
it is not a claim that L or an eventual tensor lift globally splits into
a doubled functor.

For n=0 one can take the explicit three-by-three arrow matrix

```
[[ 0, b, c],
 [−c, a, 0],
 [−b, 0, a]],
```

whose localized Schur complement is uv+vu=1−e.

The reset T of claim25 acts on (1) by lowering n until zero, and extends
to the external derived category because it is exact on ordinary graded
modules. An ordinary C₆-bimodule realizing this action and satisfying the
required counit has not been constructed.

## 3. A 44-dimensional algebra closed under the section operators

To construct an actual finite bimodule, enlarge the linear operator space
to span{1,u,v,t,w,z}, intended to satisfy w=uv and z=vu after localization.

Let C₄₄ have vertices 0,1,2 and six arrows

```
a_l,u_l,v_l,t_l,w_l,z_l : l -> l+1,   l=0,1.
```

Use left-to-right path multiplication and impose the seven relations

```
x₀a₁=a₀x₁                for x=u,v,t,w,z,
u₀v₁=a₀w₁,
v₀u₁=a₀z₁.
```

There are 3 length-zero paths, 12 arrows, and 36 paths of length two.
The seven relations are independent, so dim C₄₄=3+12+36−7=44. There
are no longer paths. The directed three-level presentation gives global
dimension at most 2.

Define Θ:C₄₄->M₂(C₄₄) by Θ(e_l)=I₂e_l and, on either arrow level,

```
Θ(a)=I₂a,       Θ(u)=E₁₂a,      Θ(v)=E₂₁a,
Θ(w)=E₁₁a,      Θ(z)=E₂₂a,
Θ(t)=[[t,u],[v,w]].
```

This is an algebra homomorphism. For each relation x₀a₁=a₀x₁, its
matrix entries reduce to the same five commutation relations, or to
zero. For u₀v₁=a₀w₁, both images are E₁₁a₀a₁; for v₀u₁=a₀z₁,
both are E₂₂a₀a₁. This verifies all defining relations explicitly.

There is also a graded (P,C₄₄)-bimodule with each vertex component P and
arrows a,u,v,t,w,z acting by 1,u,v,t,uv,vu, respectively. Its relation
checks are the displayed operator identities. Thus this finite algebra
is an actual finite linearization of the closed six-dimensional section
system, rather than an unspecified finite cover.

## 4. Its tensor functor, actual adjoint, and actual counit

Let Q be the ordinary (C₄₄,C₄₄)-bimodule C₄₄^(1×2), with usual left
scalar multiplication and right action

```
q·c=q Θ(c).
```

The two actions commute, so Q is a specified finite bimodule of dimension
88. Define on D^b(C₄₄-mod)

```
F=Q⊗^L_(C₄₄)−,
F^R=RHom_(C₄₄)(Q,−)=Hom_(C₄₄)(Q,−).
```

The last equality holds because Q is left-free of rank two. Finite global
dimension ensures the tensor functor and its right adjoint retain bounded
finite modules. The counit is the derived evaluation map

```
Q⊗^L_(C₄₄) Hom_(C₄₄)(Q,X) -> X,
q⊗f |-> f(q).
```

The right C₄₄-action on Hom is (c·f)(q)=f(q·c), so the displayed
evaluation is balanced. This identifies the map whose iterates must be
tested; an objectwise comparison is not being substituted for it.

## 5. The explicit lift fails the counit in every degree

For each vertex projective, Θ(e_l)=I₂e_l gives

```
F(C₄₄e_l)=Qe_l≅(C₄₄e_l)^2.
```

Hence the induced map on K_0 is A=2I₃. The Euler pairing on K_0 is
nondegenerate over Z because C₄₄ is directed of finite global dimension.
Adjunction therefore gives (F^R)_*=2I₃ as well: in any basis with Euler
matrix E, the right-adjoint matrix is E^(-1)A^T E=2I₃.

For every a≥0 the source and target of the iterated counit have respective
K_0 maps

```
(F^(a+1)F^R)_*=2^(a+2)I₃,
(F^a)_*=2^a I₃.
```

Their difference is 3·2^a I₃, which is nonzero over the integer Grothendieck
group in every characteristic. Equivalently, the cone of that counit has
class −3·2^a I₃. Thus no iterate is an isomorphism of functors.

This is a complete obstruction for this explicit Q, including its actual
adjoint and evaluation map. Adding relation arrows to make the section
operators linear did not repair the finite-side defect.

## Integral-lattice lemma (constructed by /root)

Let A,B be integer n-by-n matrices with A^(a+1)B=A^a for some a≥0.
The identity persists when a is increased. Increase it until the kernels
of A^a and A^(a+1) on Q^n coincide, and put K=ker(A^a).
For x∈K, the identity gives A^(a+1)Bx=0, so Bx∈K. Both A and B
therefore descend to the lattice

    Λ=Z^n/(K∩Z^n).

The intersection K∩Z^n is saturated, hence Λ is free of finite rank.
On Λ, the map induced by A is invertible over Q, and
A^a(AB−Id)=0 implies that the induced maps satisfy Abar Bbar=Id.
Their determinants are integers with product one. Thus Abar is
unimodular. The nonzero eigenvalues of A are exactly the eigenvalues
of Abar: A on K is nilpotent, and the quotient removes its entire
zero-primary component. Each nonzero eigenvalue and its reciprocal
are consequently algebraic integers. Every nonzero eigenvalue is an
algebraic unit.

For an exact endofunctor F of Perf(C) whose right adjoint also preserves
perfect objects, the Grothendieck-group matrices of F and F^R are
integer matrices on the free finite-rank group K_0(Perf(C)). An eventual
counit gives the displayed identity. This proves the claimed constraint
without assuming that C is split or has finite global dimension.

## 6. Scope of the stronger finite-window obstruction

The following extension was supplied by the lead during this construction
and is recorded with that provenance; its integral-lattice proof appears above. If integer matrices A,B satisfy

```
A^(a+1)B=A^a
```

for some a, then every nonzero eigenvalue of A is an algebraic unit.
In particular, an eventual counit over a finite-dimensional base forbids
an eigenvalue 2 on its finite-rank K_0. For the eigenvalue 2 alone there
is also an immediate argument: a nonzero left 2-eigenvector w would give
wB=(1/2)w, impossible for an integer matrix B.

Suppose a compact-preserving functor L from Perf(C) to Perf(Gr(P))
globally intertwines an ordinary finite-base tensor functor F with the
reset T, including maps:

```
LF≅TL.
```

If the K_0 image of L contains [P], then the induced map on that image
has eigenvalue 2, because T(P)≅P² and [P]≠0. The image is a quotient of
the finite-rank K_0(C), so F_* itself has eigenvalue 2. Therefore F cannot
have eventual counit.

Both finite linearizations above take vertex projectives to P, so this
obstruction applies to any globally intertwining correction of them, not
only to Q from Section 4. Likewise it applies to finite windows containing
P,P⟨1⟩,...,P⟨m⟩ when their classes occur as actual localized images.

To escape, a finite realization must change this global relation, or use
a localization complex whose relevant K_0 image is invisible. Objectwise
cancelling witnesses such as (1) meet the necessary numerical condition;
they do not establish the required functor or counit. A correction with
globally zero localized output preserves LF≅TL and therefore cannot
remove this obstruction when [P] remains in the image.

## 7. Exact result and remaining task

The bare Fock witnesses cannot all be images of perfect objects over a
finite-dimensional base. Their cancelling doubles admit the explicit
six-dimensional hereditary encoding above. The closed section-operator
system admits an explicit 44-dimensional base and an actual finite
bimodule with tensor/Hom adjunction, but its eventual counit is impossible.

No finite-dimensional derived realization of the reset has been obtained.
The next viable construction must use nontrivial localization defects or
a genuinely nonsplit localization complex so that the forbidden regular
class [P] is not carried by a globally intertwining K_0 image, while
retaining the witnesswise action and controlling the actual adjoint.

No algebra-engine computation is used in these arguments.
