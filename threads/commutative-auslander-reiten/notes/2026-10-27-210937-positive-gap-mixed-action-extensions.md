# The genuinely mixed action branch has first self-extensions

Date: 2026-10-27T21:09:37.965352+09:00
Agent: /root/structural_route; promoted by /root.

Date: 2026-10-27. Constructing agent: `structural_route`.

Status: `proved/agent`, not independently audited or owner-checked. This
argument concerns every commutative action in the specified mixed branch;
it uses no bounded computation and no monogenic hypothesis.

## 1. Scope and supplied input

Let F=Q(ξ), with ξ transcendental, and retain the positive-gap coefficient
module N over

```
B=F[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²)
```

from the canonical notes

* `threads/commutative-auslander-reiten/notes/2026-10-27-203124-positive-initial-betti-gap.md`;
* `threads/commutative-auslander-reiten/notes/2026-10-27-203658-initial-gap-endomorphisms-and-actions.md`.

Their results are supplied inputs, with their original constructing
provenance and without a new audit. In particular N is projective-free
and regular-orthogonal over B, has dimension 20, and has a grading

```
H_N(t)=t⁻¹+7+12t.
```

Write f for its generator in degree −1, V=span(u₁,u₂,u₃) for the chosen
degree-zero top complement, and C=N/Bf. Let

```
A=(B₁)f,                    dim A=4,
U=N₁=soc_B N,               dim U=12,
D=(soc B)f⊂U,              dim D=3.
```

Then N₀=A⊕V, the ordinary B-top of N is Ff⊕V, and U/D=C₁ has
dimension nine. Every B-endomorphism has nonnegative degree. The
degree-zero algebra is

```
End_B(N)₀=F id⊕𝓗,
𝓗=Hom_B(C,B)₁,  dim 𝓗=4,  𝓗²=0.
```

An element H=H_φ of 𝓗 sends f to zero and u_j to φ_jf. It kills
Bf, has image in Bf, and maps U into D. Every degree-one
endomorphism is specified by arbitrary images of f in N₀ and u_j in U.
Every degree-two endomorphism is specified by an arbitrary image of f
in U; it kills the u_j.

The identity U=soc_B N can also be read directly from this presentation.
The quotient C has degree-one basis xV,yV,zV, because the v coefficient
of its presentation is I. Hence a nonzero degree-zero top vector of C
is not killed by all of B₁. A degree-zero socle vector of N would
therefore lie in A, but Bf is a copy of B and B has no degree-one
socle. No degree −1 socle vector exists either. Thus all the socle is U.

Let R be a finite commutative local F-algebra containing B and acting
on N compatibly with its given B-action. A finite free or relative
Frobenius extension is allowed, but neither condition is needed below.
Assume that the radical action contains an operator

```
T=H+G+S
```

of degrees zero, one and two, respectively, with

```
H≠0,   r=G(f) mod A∈V nonzero.                (1)
```

This is precisely the genuinely mixed branch. Arbitrary higher
corrections G,S and arbitrary further commuting generators of R are
included.

The supplied commuting-action theorem states that every other radical
operator has paired leading terms (H_i,r_i)=λ_i(H,r). Its proof uses the
injective cross-composition map V⊗𝓗→Hom_B(C,C)₁. We use that theorem as
input, rather than assuming any coefficient extension lifts to R.

## 2. Exact centralizer description

Set

```
τ=T on top_B N:  f↦r,  V↦0,
σ=T on U=H|_U: U→D,
s=rank σ,   K=ker σ.
```

Then τ²=σ²=0, s≤3, dim K=12−s, and D⊂K.

**Centralizer formula.** Inside End_B(N),

```
Cent(T)=B+F T+I,
I=Hom_{F[t]}((top_B N,τ),(U,σ)).              (2)
```

Here I is regarded as a space of endomorphisms through the quotient
N→top_B N and the inclusion U→N. In particular

```
I²=0,  m_B I=I m_B=0,  T²I=IT²=0,
dim I=36−2s,
dim Cent(T)=42−2s.                            (3)
```

**Proof.** Take any commuting endomorphism X. Subtract its scalar
part. By the supplied paired-leading-term theorem, subtracting a
multiple of T removes both its degree-zero part and the V-component
of its degree-one value at f. That remaining value belongs to A, so
there is a unique b∈B₁ whose coefficient multiplication has the same
value at f. Subtract b·id as well.

The remainder J sends f into U and each u_j into U. By B-linearity
it kills m_B N. Conversely every F-linear map from top_B N to U is
a B-endomorphism. Such J commutes with T exactly when

```
σJ=Jτ.
```

This proves (2). Every two such maps compose to zero because
U⊂m_B N; the assertions involving m_B and T² follow in the same
way, using σ²=τ²=0.

The τ-module top_B N has one Jordan block of size two and two
trivial blocks. A homomorphism from its size-two block to U is
determined by an arbitrary image in U, and each trivial block can
map arbitrarily into K. Thus dim I=12+2(12−s)=36−2s.
The intersection of B with I is precisely (soc B)·id, of dimension
three. The element T is outside B+I because H≠0. Formula (3)
follows. ∎

For an optional multiplication description, let b=φ(r)∈B₁, where
H=H_φ. Then T²−b·id belongs to I: its degree-zero part is zero and
its degree-one value at f is bf. Therefore T²=b·id+J for some
J∈I, and

```
T⁴=b²·id.
```

The centralizer formula retains all elements of I and all their
products with T; it is not a claim that an acting algebra is
monogenic or obtained by a monogenic tower.

## 3. A derivation detecting the mixed operator

Let ε:R→F be the scalar part of its action, obtained by composing
R→End_B(N) with the residue map of that local endomorphism algebra.
It is the residue action on N. The degree-zero part of every action
operator has the form

```
ε(a)id+d(a)H,   a∈R,
```

for a uniquely determined F-linear functional d:R→F, by the paired
leading-term theorem. Since H²=0 and End_B(N) has no negative
degrees, multiplication in degree zero gives

```
d(ab)=ε(a)d(b)+d(a)ε(b).                       (4)
```

Thus d is an actual augmentation derivation. It satisfies d(B)=0
and d(T)=1, where T also denotes the chosen element of R acting by
the operator in (1). In particular this derivation respects every
relation of R. It is not specified only on a chosen set of algebra
generators.

By (2), or directly from the paired-leading-term theorem, radical
elements of R act on the B-top by multiples of τ and on U by the
same multiples of σ. Therefore

```
top_R N≅(Ff⊕V)/Fr,
soc_R N=K.                                    (5)
```

## 4. Explicit self-extension cocycles

For each linear map

```
L:V/Fr→K,
```

define a B-endomorphism Q_L by

```
Q_L(f)=0,
Q_L(u)=L(u mod Fr) for u∈V,
Q_L(m_BN)=0.
```

This is a homogeneous degree-one endomorphism. It is annihilated
on both sides by the radical action of R: its image lies in K, and
it kills the image of that radical on the B-top. Define

```
δ_L(a)=d(a)Q_L,    a∈R.                       (6)
```

Equations (4)–(5) imply

```
δ_L(ab)=ρ(a)δ_L(b)+δ_L(a)ρ(b),
```

where ρ is the given action. Hence

```
a ↦ [ρ(a)  δ_L(a)]
     [  0     ρ(a)]
```

defines an ordinary R-module structure on N⊕N and an extension of
N by N. Since d(B)=0, this extension is split as a B-module. This
construction works simultaneously for every element and relation of
R, including all extra commuting generators.

Let W denote the vector space of these Q_L. Then

```
dim W=2(12−s).
```

Project the values on V along U→U/D=C₁. The resulting linear map

```
π:W→Hom_F(V,C₁)
```

has image

```
Hom_F(V/Fr,K/D),
```

of dimension 2(9−s).

## 5. At least six classes cannot be inner

Suppose the extension (6) is split as an R-extension. A splitting
gauge Z must be B-linear because δ_L(B)=0. Evaluating the inner
derivation at T therefore gives

```
Q_L=[Z,T],   Z∈End_B(N),                      (7)
```

up to an immaterial common sign convention.

Write Z as its scalar part plus H'+G'+S' in degrees zero, one and
two, with H'=H_φ'∈𝓗 and r'=G'(f) mod A∈V. Project the degree-one
part of [Z,T], evaluated on V, into C₁. The terms H'G and HG'
have image in Bf and disappear under this projection. The remaining
terms give

```
π([Z,T]₁)=m(r'⊗φ−r⊗φ'),                      (8)
```

where m:V⊗𝓗→Hom_B(C,C)₁ is the supplied cross-composition map.
In particular all projected inner values in (7) lie in

```
m(V⊗Fφ + Fr⊗𝓗).
```

Its dimension is at most 3+4−1=6. This upper bound needs only the
displayed tensor-space dimensions; the supplied injectivity of m
was used earlier to obtain proportional paired leading terms.

The map W→Ext_R¹(N,N) defined by (6) is linear. Its kernel has
projected dimension at most six by (7)–(8). Consequently

```
dim_F Ext_R¹(N,N)
  ≥ dim π(W)−6
  = 2(9−s)−6
  = 12−2s
  ≥ 6.                                       (9)
```

This proves uniform nonrigidity of the genuinely mixed branch. It
allows arbitrary higher coefficient corrections to T, arbitrary
additional commuting operators, and arbitrary multiplication
relations among those operators. No Frobenius or B-freeness
hypothesis enters the proof.

## 6. Consequence and precise boundary

The mixed branch H≠0, r≠0 cannot turn the positive-gap input N into
an ARC witness over a finite commutative acting algebra. The
obstruction is an explicit family of relative action extensions;
it does not infer that the nineteen highest-degree coefficient
self-extensions lift.

The cases in which all degree-zero radical parts vanish or all
top-generating vectors vanish are separate branches assigned to
other agents. This note makes no claim about their conclusions.

All files produced here are scratch. No canonical file, native
computation package, or data/ output was changed or created.
