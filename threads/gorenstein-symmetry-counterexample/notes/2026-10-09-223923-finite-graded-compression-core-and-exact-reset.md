# A finite graded presentation with the exact recursive core and an adjoint reset

Date: 2026-10-09T22:39:23+09:00
Agent: /root/adjoint_construction; /root (reset construction and durable record)
Status: proved/agent, not independently audited or owner-checked.
The lead independently suggested the reset factorization during development;
the finite presentation and its core calculation are this strand's construction.

There is a five-generator, five-relation graded algebra whose degree-zero
core is exactly the previous three-generator compression algebra R.
Its ordinary graded module category supports an exact functor with the
desired arbitrarily long finite lifetimes and with its intrinsic counit
becoming an isomorphism after one application. The functor does not commute
with the internal grading shift. Thus this is a new finite graded encoding
and an abstract adjoint construction, not a finite-dimensional ordinary
counterexample or a bounded bimodule realization over a finite base.

## 1. Inherited recursive source

Let S=k⟨u,v,t⟩. Define

```
β:S -> k × M₂(S),
β(u)=(0,E₁₂),  β(v)=(0,E₂₁),
β(t)=(0, [[t,u],[v,uv]]).
```

Write ε:S->k for the scalar component and θ:S->M₂(S) for the matrix
component. Let π_N be the N-fold expansion

```
π_N:S -> (∏_{0≤j<N} M_(2^j)(k)) × M_(2^N)(S),
J_N=ker(π_N).
```

The inherited coordinate representation sends u,v,t to sequences of
matrices u_n,v_n,t_n, starting with u_0=v_0=t_0=0 and satisfying

```
u_(n+1)=E₁₂⊗I_(2^n),  v_(n+1)=E₂₁⊗I_(2^n),
t_(n+1)=[[t_n,u_n],[v_n,u_n v_n]].
```

Let R be their generated subalgebra of ∏_n M_(2^n)(k). The earlier
constructing argument in [the recursive kernel proof](2026-10-09-214120-recursive-compression-is-not-finitely-presented.md)
establishes

```
ker(S->R)=⋃_N J_N.
```

This exact kernel identity is used as an input below, without an independent
audit. The same source establishes that R is not finitely presented.

For use in the new construction, β is surjective. Its image contains the
matrix units via u,v, and the scalar component via 1−uv−vu. Set p=uv and
q=vu. The words ptp, ptqv and uqtp have matrix components E₁₁t, E₁₁u and
E₁₁v, respectively, and zero scalar components. Together with the matrix
units these generate M₂(S). Consequently the inherited isomorphism is
R≅k×M₂(R).

## 2. Five generators and five relations

Define the graded k-algebra P by generators x₁,x₂,y₁,y₂,t, degrees

```
|x₁|=|x₂|=1,  |y₁|=|y₂|=−1,  |t|=0,
```

and relations

```
y_i x_j = δ_ij                 (1≤i,j≤2),
t = x₁ t y₁ + x₁² y₂² + x₂² y₁² + x₂ x₁ y₁ y₂.
```

These are four Cohn relations and one recursive relation, all homogeneous.
One may regard P as a dg algebra with differential zero. Define elements

```
u=x₁y₂,   v=x₂y₁,   e=1−x₁y₁−x₂y₂.
```

Then uv=x₁y₁, vu=x₂y₂, e²=e, ex_i=0 and y_i e=0. The last defining
relation is equivalently

```
t = x₁t y₁ + x₁u y₂ + x₂v y₁ + x₂uv y₂.
```

In particular et=te=0, and e also annihilates u,v. If δ:S->P is the map
defined by these u,v,t, then for every s∈S one has the section identity

```
δ(s)=ε(s)e + Σ_(i,j) x_i δ(θ(s)_ij) y_j.                 (1)
```

It holds on the generators and unit, and its right side respects products
because y_i x_j=δ_ij and the e-corner is orthogonal to all matrix terms.

## 3. The degree-zero core is exactly R

Iterating (1) shows δ(J_N)=0 for every N. More explicitly, an N-fold
expansion of δ(s) has the finite coordinate matrices of π_N(s) on the
leaf corners, and the substituted tail matrix of π_N(s) at depth N.
Both parts vanish when π_N(s)=0. Hence the inherited kernel identity
gives a map

```
ι:R -> P_0.
```

This map is injective. To see it, let F be the graded vector space with
basis all finite binary words. Its degree-n component F_n has the words
of length n as a basis, and F_n=0 for n<0. Let x_i prepend the letter i,
let y_i remove an initial i and give zero when that initial letter is
absent, and let t act on F_n by t_n. With lexicographic binary ordering,
the recursive matrix formula is exactly the last defining relation of P.
Thus F is a graded P-module. The restrictions of u,v,t to its homogeneous
pieces are the defining faithful coordinate representation of R. Therefore
ι is injective. We henceforth identify R with this subalgebra of P_0.

The R-subalgebra is closed under matrix insertions:

```
x_i r y_j ∈ R                     for every r∈R.
```

Indeed, represent r=δ(s). By surjectivity of β choose w∈S with
β(w)=(0,E_ij s). Equation (1) gives δ(w)=x_i r y_j. Iterating gives

```
x_α r y_β ∈ R whenever |α|=|β|,                       (2)
```

where x_α denotes prefix insertion by a word α and y_α its reverse-ordered
removal operator. In particular y_α x_β=δ_(α,β) for equal word lengths.

For completeness, every element of P is a sum of words

```
x_α r y_β,  r∈R.                                      (3)
```

The span of these words contains the algebra generators. It is closed
under multiplication: first cancel the middle removal/insertion word
y_β x_γ using the Cohn relations. Any remaining insertion word can be
moved left through r using

```
r x_j = Σ_i x_i θ(r)_ij,
```

and any remaining removal word can be moved right through the next
R-coefficient using

```
y_i r = Σ_j θ(r)_ij y_j.
```

These identities follow from (1) and descend to R. Each product therefore
again belongs to the span (3). A degree-zero word in (3) has |α|=|β|,
so (2) puts it in R. This proves

```
P_0 = R.                                               (4)
```

In particular P is an explicit finitely presented mixed-degree dg algebra
with H⁰(P)=R. It has no augmentation to R inducing this identity, consistently
with [the augmentation obstruction](2026-10-09-222704-finite-dg-augmentation-cannot-encode-compression.md).

## 4. Exact graded induction and coinduction

Work now in the ordinary abelian category Gr(P) of graded left P-modules
and degree-preserving homomorphisms. The internal grading is not being
used as a differential or as the triangulated suspension.

Let a:Gr(P)->R-Mod take degree zero. Its left and right adjoints are

```
I(Y)=P⊗_R Y,             J(Y)_j=Hom_R(P_(−j),Y).
```

Here P_(−j) is taken as a left R-module in the formula for J, and its P
action is induced by right multiplication on the argument. Directly,

```
aI=Id,   aJ=Id.
```

Both adjoints are exact. In fact, for m≥0,

```
P_m ≅ ⊕_(|α|=m) x_α R       as right R-modules,
P_(−m) ≅ ⊕_(|α|=m) R y_α    as left R-modules.
```

These sums are direct by multiplication with the opposite word operators.
For a fixed word α of length m, with p_α=x_α y_α, multiplication also gives

```
P_(−m) ≅ p_α R              as right R-modules,
P_m ≅ R p_α                 as left R-modules.
```

For the first isomorphism use z↦x_α z and inverse r↦y_α r; for the second
use z↦z y_α and inverse r↦r x_α. Thus every graded piece is finitely
generated projective on both sides of R, proving exactness of I and J.

Let Y_n=F_n be the n-th coordinate simple R-module. The multiplication
map identifies

```
I(Y_n) ≅ F⟨n⟩,    where (F⟨n⟩)_j=F_(j+n).             (5)
```

For j≥0, both sides have dimension 2^(n+j), since P_j is right-free of
rank 2^j. For j=−m, multiplication identifies the component with
p_α Y_n, whose dimension is 2^(n−m) if m≤n and zero if m>n. These are
exactly the corresponding Fock components. This also makes the map
componentwise bijective. Hence the induced witnesses are locally finite,
infinite-dimensional graded modules, all internal shifts of one Fock module.

## 5. The exact reset and its actual counit

Let H:R-Mod->R-Mod be the exact Morita compression for R≅k×M₂(R), and
let G be its exact right adjoint, namely column inflation. Then

```
HG=Id,   H(Y_(n+1))=Y_n,   H(Y_0)=0.
```

Define exact endofunctors of Gr(P) by

```
T=I H a,                 T^R=J G a.
```

The adjunctions I⊣a, H⊣G and a⊣J give T⊣T^R. Moreover

```
T T^R = I H a J G a ≅ I H G a ≅ I a.                  (6)
```

Under (6), the actual counit T T^R->Id is the counit I a->Id. This
follows by writing the counit of a composite adjunction: the aJ and HG
counits are the stated identities, leaving exactly the induction counit.
Applying a to that map gives the identity because aI=Id. Therefore

```
T(counit): T²T^R -> T
```

is an isomorphism on every graded module. This is the intrinsic eventual
counit condition after one application, not merely an objectwise identity
on the selected witnesses.

Also T^m=I H^m a for m≥1, so the induced witnesses have exactly the
required finite lifetimes:

```
T^m I(Y_n) ≅ I(Y_(n−m))  for 0≤m≤n,
T^(n+1) I(Y_n)=0.
```

Thus the finite graded encoding does retain an exact adjoint pair and
arbitrarily long finite orbits once degree-zero reset is included.

## 6. Why this is not yet a finite derived bimodule construction

The reset fails internal-shift covariance in the strongest possible way.
Equation (5) says I(Y_1)≅I(Y_0)⟨1⟩. But

```
T I(Y_0)=0,          T I(Y_1)=I(Y_0)≠0.
```

Hence T cannot commute with internal grading shifts. Every tensor functor
given by a graded P-bimodule commutes with those shifts, so T is not such
a tensor functor. More generally no shift-commuting lift can reproduce
these different lifetimes on the induced witnesses, since they are all
shifts of the same object.

If the displayed grading of P is interpreted as cohomological grading in
a dg module category, the obstruction is stronger: an exact triangulated
functor must commute with that suspension, while the degree-zero reset
does not. Taking the ordinary degree-zero part is not a triangulated
operation on dg modules. Thus the abelian calculation in Section 5 must
not be substituted into the finite-dimensional derived-tensor criterion.

One may instead derive the exact functor T on the abelian category Gr(P).
It then commutes with the external derived suspension while still failing
the separate internal grading shift. This is a legitimate abstract
construction, but does not identify Gr(P) with a finite-dimensional base
or make T a finite bimodule over one. A further encoding that retains
this distinction between the two shifts is still required.

The unreset corner functor also does not solve the problem. On all of P,
the map r↦x₁r y₁ identifies P with the corner pPp, p=x₁y₁. Its Morita
compression is implemented by an internal grading shift because
y₁x₁=1. It is an autoequivalence and has no nonzero finite orbits.
Its apparent killing of the degree-zero Y_0 only moves the surviving
Fock module into different degrees. Reset is what restores nilpotence,
and reset is precisely what breaks internal-shift covariance.

## 7. Finite and periodic witness obstructions

P has no nonzero finite-dimensional ungraded modules. On any such module
W, the map

```
W⊕W -> W,   (w₁,w₂) |-> x₁w₁+x₂w₂
```

is split injective, with left inverse w↦(y₁w,y₂w). Thus
2 dim W≤dim W, forcing W=0. A finite-dimensional ordinary base encoding
would therefore have to localize finite objects into infinite-dimensional
P-modules, rather than reuse a finite P-representation recipe.

There is also no nonzero locally finite periodic graded P-module. For
each j, the same map gives a split injection

```
W_j⊕W_j -> W_(j+1),
```

so dim W_(j+d)≥2^d dim W_j for every d>0. An internal period d would make
these dimensions equal and hence force every W_j to vanish. In particular,
the induced Fock witnesses are locally finite but not periodic. Passing
to periodic modules with finite-dimensional homogeneous pieces cannot
repair this particular encoding.

## 8. Campaign consequence and remaining gap

The old non-finite-presentation obstruction for the ordinary source does
not prevent a finite graded presentation with exactly that source as its
degree-zero core: Sections 2–3 construct one explicitly over every field.
Sections 4–5 also supply an actual exact adjoint reset satisfying the
eventual counit on all ordinary graded modules, with unbounded finite
witness lifetimes.

The remaining gap is a finite-dimensional ordinary derived realization
of that reset. A graded P-bimodule realization is impossible by internal
shift covariance, and a dg interpretation using the same grading is
impossible by suspension covariance. Neither statement rules out an
additional finite encoding with a distinct internal grading, but no such
encoding is constructed here.

No computational assertion is used. The inputs are the earlier recursive-
source theorem and the explicit algebra and module maps above.

## Canonical implications

Claim25 records the finite graded presentation, its exact core and the
actual reset adjunction. This advances the finite-source encoding beyond
claim15 while preserving its ordinary non-finite-presentation conclusion.
The mathematical GSC target remains open. A finite-dimensional ordinary
derived realization must preserve the distinction between the internal
grading and the external derived suspension; none is constructed here.
