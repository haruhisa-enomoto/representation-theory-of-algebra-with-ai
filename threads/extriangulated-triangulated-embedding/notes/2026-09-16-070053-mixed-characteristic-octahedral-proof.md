# The octahedral axiom for the mixed-characteristic construction

Date: 2026-09-16T07:00:53+09:00
Agent: Codex

Evidence status: `proved/agent`, not owner-checked.

For every prime p, the mixed-characteristic construction of the
[candidate note](2026-09-16-062447-mixed-characteristic-presentation-candidate.md)
is a nonalgebraic extriangulated category. This note proves the remaining
octahedral axiom. It does **not** prove nonrealizability in an arbitrary
triangulated category; that remains the campaign's unresolved target.

The [lifting audit](2026-09-16-063952-mixed-characteristic-lifting-and-composition.md)
established (ET1)–(ET3), the dual lifting axiom, composition closure of
inflations and deflations, and a duality. The
[isotypic base-change note](2026-09-16-065422-mixed-characteristic-isotypic-base-change.md)
verified the equivalent good-base-change test for each elementary type
in arbitrary multiplicity. We now reduce all mixed inputs to those cases
and one additional explicit square.

## 1. Notation and the test

The additive category C has indecomposables P,M,I and

```
End(P)=k[ε_P]/ε_P²,  End(I)=k[ε_I]/ε_I²,
End(M)=Z/p²,        k=F_p,  t=p id_M,
u:P→M,  b:M→P,  v:M→I,  a:I→M,
b u=ε_P,  u b=−t,  v a=ε_I,  a v=t.
```

All cross Hom groups displayed are one-dimensional over k, the other
cross groups vanish, and all remaining radical products vanish.
The nonzero elementary extensions are realized by

```
δ:    P → 0 → I,
q:    P --ε→P --u→M,
σ:    P --u→M --v→I,                σ=−εδ,
ρ:    M --v→I --−ε→I,              ρ=−r,
e:    M --(b,v)→P⊕I --(u,a)→M.
```

The bimodule relations include q=v*δ, r=u_*δ,
e=u_*q=v*r, a*q=εδ, and b_*r=εδ.

For an input A --x→B --y→C of class η and f:A→D, good base change
means choosing D --d→E --e₀→C of class f_*η and g:B→E such that

```
g x=d f,   e₀ g=y,
A --(-f,x)→D⊕B --(d,g)→E has class e₀*η.
```

With the already proved composition closure, this property is equivalent
to (ET4), by Kong–Lin–Wang, [arXiv:2112.06445v1](https://arxiv.org/abs/2112.06445v1),
Theorem `thm3`; the exact assumptions and local locators are recorded
in the isotypic note. The verified duality then gives (ET4)ᵒᵖ.

We may remove split summands from the input and restore them afterward,
as proved in Section 5 of that note. Also, f may be changed by m x:
the good-square sequence changes by a middle shear, with g replaced
by g+d m. In particular, only the class of f modulo maps through x
matters. This reduction does not use (ET4).

## 2. Covariant defects and allowable normalizations

Write h^X=Hom_C(X,−). For a minimal input, define its covariant defect

```
V_η = coker(h^B --precompose x→ h^A).
```

The Hom–E exact sequence identifies V_η(D) with the subgroup of
E(C,D) consisting of the pushforwards f_*η. Thus f gives a natural
map h^D→V_η, and two such maps are equal exactly when their
representatives differ by m x.

Every elementary V_η vanishes on I. It is therefore a module over the
quotient additive category C/[I]. On P and M this quotient has

```
End(P)=k[ε]/ε²,  End(M)=k,
Hom(P,M)=k u,   Hom(M,P)=k b,
b u=ε,         u b=0.
```

Let Λ denote its two-object category algebra, using covariant modules.
A Λ-module is equivalently a Z/2-graded vector space V=V_P⊕V_M with
a degree-switching operator N given by u and b, satisfying

```
N³=0,    N² V_M=0.
```

Its five indecomposable modules, written by their composition factors
from top to socle, are

```
J₃ = (P,M,P),  Q₂ = (P,M),  R₂ = (M,P),
S_P = (P),     S_M = (M).
```

They correspond respectively to V_δ,V_q,V_ρ,V_σ,V_e. This follows
directly by taking the five cokernels. The two indecomposable projective
Λ-modules are J₃=h^P and R₂=h^M/[I]. Homogeneous Jordan chains give
the stated module decomposition; the relation N²V_M=0 rules out a
length-three chain starting in degree M.

There are two lifting facts needed to use module normal forms.

**Input automorphisms.** Every automorphism of V_η lifts to an
isomorphism of the input sequence, allowing automorphisms of all three
terms. Indeed, view V_η as a module over the Artinian ring
End_C(P⊕M⊕I). The presentation h^B→h^A→V_η is minimal at both
projective terms: h^A covers V_η and h^B covers its presentation
kernel. This can be checked on each elementary sequence. The tops of
the nonzero presentation kernels for q,σ,ρ,e are respectively P,M,I,
and P⊕I; for δ the kernel is zero. Automorphisms lift to isomorphisms
of these two projective covers. Yoneda gives isomorphisms of A and B
commuting with x, and (ET3) completes them to a map of sequences.
The pre-extriangulated two-out-of-three property makes the last map
an isomorphism too. No octahedral axiom is used here.

**New-endpoint automorphisms.** The I summands of D may be discarded:
their component of f has zero pushforward and factors through x.
For D in add(P⊕M), the map h^D→V_η factors through the projective
Λ-module Q_D=Hom_{C/[I]}(D,−). If U is its image, the epimorphism
Q_D→U is isomorphic to a projective cover of U plus a zero map
from a projective complement. This is the elementary uniqueness and
splitting property of projective covers over an Artinian ring.
Every automorphism of Q_D lifts to an automorphism of D: the kernel
of End_C(D)→End_{C/[I]}(D) consists of matrices of multiples of t
in the M corner and is square-zero. The zero component again factors
through x and may be removed by a shear.

Consequently it suffices to classify submodule inclusions U⊂V_η.
An isomorphism of such inclusions is legitimate input normalization
by the first lifting fact. Their projective covers are legitimate
new-endpoint normalizations by the second. Equality after these
normalizations is equality modulo x, which suffices for good base change.

## 3. The fifteen submodule configurations

Every inclusion of finite-dimensional Λ-modules is a direct sum of:

1. the inclusions rad^j L⊂L for one of the five uniserial modules L,
   with 0≤j≤length(L); and
2. the following single mixed configuration:

```
R₂ → J₃⊕S_M,
its top generator ↦ (the middle vector of J₃, the generator of S_M).
```

In the second configuration the socle generator maps to the socle
of J₃. There are fourteen configurations of the first kind and one
of the second. The assertion is valid over every field, with the
indicated grading, not merely after forgetting the grading.

Here is a homogeneous basis proof. Regard the inclusion as an invariant
graded subspace U of a graded nilpotent space V.

First split off all length-three chains in U. A length-three chain
necessarily has type J₃; this module is injective as well as projective
over Λ. Thus a copy contained in U splits from V and from the pair.
After removing these full inclusions, N²U=0.

Next remove length-two chains of U whose images under N have nonzero
components in the socles of length-two summands of V, modulo N²V.
Row reduction on those components gives a graph over a direct sum of
length-two summands of V. Because N²U=0, its components in length-three
summands of V lie in their radicals and are homomorphisms from those
length-two chains. Components in shorter summands are homomorphisms
as well. Subtracting these graph maps splits off full inclusions of
length-two modules. All these operations respect the two degrees.
We may now assume NU⊂N²V.

Every remaining length-two chain of U has type R₂. Its top vector has
degree M and can have components only in the middle of J₃, in the
socle of Q₂, and in S_M. Its J₃-middle components are independent,
since their N-images form a basis of NU. Normalize these components
to distinct J₃ summands. Maps J₃→Q₂ remove all Q₂-socle components
of these generators. Their remaining form is

```
middle vector of J₃ + a vector in the S_M summands.
```

Choose the additional semisimple generators of U modulo NU. In degree
M they lie in soc Q₂⊕S_M. The automorphisms induced by maps
S_M→soc Q₂, together with the two diagonal general linear groups,
put this subspace into coordinate form. Remove its Q₂-socle pickets
and full S_M summands. Subtract the full S_M generators from the
length-two generators, and remove any Q₂-socle components reintroduced
by this normalization using maps J₃→Q₂ again. The latter maps kill
J₃ socles and leave the semisimple generators unchanged. Thus the
length-two generators have no components in the removed summands.
On the remaining S_M space the coefficient matrix in the
last display can be rank-reduced. A zero column gives rad J₃⊂J₃;
a nonzero pivot gives exactly the mixed configuration above.

In degree P the remaining semisimple generators lie in
soc J₃⊕soc R₂⊕S_P, modulo NU. The J₃ socles already used by NU
are removed from consideration by subtracting elements of NU.
The remaining three spaces form a height flag: maps R₂→J₃ and
S_P→R₂ or J₃ allow row reduction from lower to higher height.
They put the subspace into coordinate form, splitting off the socle
inclusions into J₃ and R₂ and the full S_P inclusions. These operations
can be confined to the J₃ summands not used by NU and do not alter
the length-two configurations already obtained. Every remaining
summand of V has zero intersection with U and contributes 0⊂L.
This proves the decomposition.

For comparison only, the ungraded nilpotency-three invariant-subspace
classification is pictured in Ringel–Schmidmeier,
[arXiv:math/0608666v2](https://arxiv.org/abs/math/0608666v2), Section 6.3,
local `references/items/arxiv/math-0608666v2/source/arxiv-source.tex`,
lines 5583–5727. The proof above supplies the graded version needed
here; no descent from ungraded decompositions in characteristic two
is being assumed.

## 4. The fourteen unmixed configurations

If V=L is uniserial, then it is the defect of a single elementary
input. Choose a projective cover of U⊂L. Section 2 realizes its map
to L by a base-change map f from the first object of that elementary
input. The isotypic base-change theorem applies to this f, with arbitrary
target. This covers all fourteen unmixed configurations, and their
direct sums with separate target summands.

More concretely, the proper nonzero radical inclusions are exactly the
four nontrivial elementary squares of the preceding note: rad J₃,
soc J₃, rad Q₂, and rad R₂. Zero inclusions have zero pushforward;
full inclusions use the corresponding projective covers. Thus the
reduction has introduced no new unverified elementary cases.

## 5. The mixed square and its extension class

The defect of δ⊕e is J₃⊕S_M. Its mixed submodule is generated at M
by the element represented by

```
f=(u,1):P⊕M→M.
```

Indeed its image at P is generated by (ε,0), so the image is R₂
and the map from Q_M=R₂ is its projective cover.

Write the input with first object A=P⊕M, middle B=P⊕I, and last
object C=I⊕M. Its maps and label are

```
x = [[0,b],[0,v]],
y = [[0,0],[u,a]],
η = [[δ,0],[0,e]].
```

The pushforward is f_*η=(r,e). Choose output middle E=I⊕M and

```
d = (-v,0):M→I⊕M,
e₀ = [[−ε_I,−v],[0,1]]:I⊕M→I⊕M,
g = [[0,−1],[u,a]]:P⊕I→I⊕M.
```

The output realizes (r,e): start with the r sequence
M --−v→I --−ε→I plus 0→M --1→M, and change the last coordinates
by the inverse of [[1,v],[0,1]]. Since v*r=e, the transformed class
is exactly (r,e). Direct multiplication gives g x=d f and e₀ g=y.

The good-square sequence has matrices

```
z = [[−u,−1],[0,b],[0,v]] : P⊕M→M⊕P⊕I,
k = [[−v,0,−1],[0,u,a]] : M⊕P⊕I→I⊕M.
```

Its prescribed label θ=e₀*η is

```
θ = [[−εδ,−q],[0,e]] ∈ E(I⊕M,P⊕M).
```

We verify the label while cancelling split summands. Change source
coordinates by S=[[1,0],[−u,1]], so z becomes zS and the class becomes
S^{-1}_*θ. The latter has zero M row because u_*q=e and u_*(εδ)=0.
In the middle, writing coordinates as (d₁,p₁,i₁), replace them by

```
(d₁, p₁+b d₁, i₁+v d₁).
```

The M-source column is now an isolated −1 into the first middle
summand. The other column is (0,−ε_P,0). This splits off an identity
sequence on M. In the remaining second map, change last coordinates
by T=[[1,0],[a,1]]. It becomes the direct sum of −1:I→I and u:P→M.
Precomposing the remaining label row (−εδ,−q) by T^{-1} gives
(0,−q), since a*q=εδ.

Thus the residual nonzero sequence is precisely

```
P --−ε_P→P --u→M,
```

with class −q. The cancelled parts are split sequences on M and I.
This proves that (z,k) realizes θ, as required. The calculation uses
u b+a v=0 and works for every prime, including odd primes with the
displayed signs.

## 6. Completion of the axiom and nonalgebraicity

For arbitrary η,f, remove split input summands and pass to the image
U of Q_D→V_η. Sections 2 and 3 reduce this image inclusion to direct
sums of the fifteen configurations by operations that lift to input
and new-endpoint isomorphisms, plus changes f↦f+m x. Sections 4 and 5
supply good squares for all configurations. Add their squares, undo
the lifted isomorphisms and shears, and restore the split summands.
This proves good base change for every η,f.

The equivalent-axiom theorem gives (ET4), and the previously verified
duality gives its opposite. Therefore (C,E,s) is extriangulated.

Its projectives are add P and injectives add I. The sequences
P --ε→P→M and P→0→I provide projective resolutions of length at
most one; every projective inflates into zero. Thus C is reduced
0-Auslander, with Hom(inj,proj)=0. Chen's algebraic 0-Auslander theorem
would give C≅K^{[-1,0]}(proj k[ε]/ε²) if C were algebraic. That is
impossible: every Hom group on the right is annihilated by p, whereas
p id_M=t≠0 in C.

The theorem is used over the commutative base ring Z, not by pretending
C is k-linear. The checked source is Chen,
[arXiv:2406.11226v1](https://arxiv.org/abs/2406.11226v1),
`Exact_dg_categories_II_Embedding_Theorem.tex`, base convention at line
885 and Theorem `thm:FGPPP` at lines 3853–3863. The original candidate
note records the same conditional argument; the condition is now proved.

Nonalgebraicity excludes realization in an algebraic triangulated
category. It does not exclude an arbitrary triangulated target, and
no such exclusion is claimed here. In particular, this Z-linear
construction is not automatically a counterexample to a separately
formulated question restricted to categories linear over a field.

## Canonical implications

The candidate's extriangulated structure and nonalgebraicity are now
`proved/agent`. The live task is realization in an arbitrary triangulated
category, no longer verification of (ET4). The submodule reduction and
the sole mixed square are explicit enough for a further proof audit.
No computational evidence or data files were produced. The newly fetched
comparison source is local under `references/items/arxiv/math-0608666v2/`.
