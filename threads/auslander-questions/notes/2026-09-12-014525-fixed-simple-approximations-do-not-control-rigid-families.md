# Fixed simple approximations do not control rigid families

Date: 2026-09-12T01:45:25+09:00
Agent: /root
Status: proved/agent; a finite-test obstruction, not a refutation of AUS-036

Use finite right modules over any field k. There is a fixed
186-dimensional connected elementary symmetric algebra Λ with
three simples and Loewy length four, and an increasing sequence
of rigid functorially finite subcategories R_r, r≥1, containing
proj Λ, with the following properties.

- Both relative indecomposable counts of R_r are r+6.
- All R_r have the same minimal left and right approximations
  of each of the three simple Λ-modules, including the maps.
- Those same six maps are minimal approximations by
  R_∞=⋃_(r≥1) R_r. This union is rigid and extension-closed,
  but it is not contravariantly finite: a specified
  two-dimensional extension of two simples has no right
  R_∞-approximation.
- Each of the three projective socle maps belongs to
  rad_(R_r)^(r+1), and hence to rad_(R_∞)^∞.

Thus neither simple approximations nor their fixed minimal data
control the size of the finite relative families. Even in the
symmetric class to which AUS-036 reduces, having approximations
of all simples does not imply having approximations of their
extensions. The infinite union fails a required AUS-036 hypothesis.

## The two trivial extensions and the rigid family

Start with the right-module version of the
[Beilinson family](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md).
On P²_k put T=O⊕O(1)⊕O(2), B=End(T), and
P_m=Hom(T,O(m)). The
[every-field argument](2026-09-11-220120-field-extensions-and-beilinson-obstructions.md)
justifies this construction over k. The algebra B has dimension
15 and three simples. For m,n≥0,

```
Ext¹_B(P_m,P_n)=0,
Hom_B(P_m,P_n)=H⁰(P²_k,O(n−m)).                         (1)
```

The P_m are pairwise nonisomorphic indecomposables. If m≥3,
then Hom_B(P_m,B)=0. Let A=T(B)=B⊕DB and let U_m be
P_m inflated to A. The
[trivial-extension comparison](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md#when-trivial-extension-inflation-preserves-first-extensions)
therefore gives Ext¹_A(U_m,U_n)=0 for m,n≥3.

The algebra A is symmetric of dimension 30, with three simples.
Its projectives can be adjoined to this rigid family without
introducing extensions. No U_m is projective, since DB kills
U_m but kills no nonzero projective A-module.

Apply the three-layer construction to A:

```
Γ=Γ(A) = [ k·1_A     A       A   ]
         [   0     k·1_A     A   ]
         [   0       0     k·1_A ],
Λ=T(Γ),       H(M)=M³ inflated from Γ to Λ.
```

The [symmetric reduction](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md)
proves that H is exact and fully faithful, has wide image and
both adjoints on finite modules, and preserves Ext¹. It also
proves that Λ is connected, elementary and symmetric, with
three simples, dimension 6+6·30=186 and Loewy length four.

Define

```
R_r=add(HA ⊕ HU₃ ⊕ HU₄ ⊕ ⋯ ⊕ HU_(r+2) ⊕ Λ),
R_∞=add({HA,Λ}∪{HU_m:m≥3}).                            (2)
```

These are rigid. The cross extensions with HA vanish because
A is projective-injective and H preserves Ext¹; those with Λ
vanish because Λ is projective-injective. Thus they are also
extension-closed. Each R_r is the additive closure of one
finite module and is functorially finite.

There are r indecomposables HU_m, three indecomposable summands
of HA, and three ordinary projectives of Λ. Full faithfulness
preserves the first two sets and their disjointness; the last
set is disjoint because all H-image objects are annihilated by
DΓ. Consequently each R_r has exactly r+6 indecomposables,
all relatively projective and relatively injective. The union
R_∞ has infinitely many indecomposables.

## The same minimal approximations of every simple

Let T_0,T_1,T_2 be the simple Λ-modules in the three Γ positions,
and put Q_i=e_iΛ. For any finite A-module M, the unit arrows
in H(M) give the natural identifications

```
Hom_Λ(HM,T₀) ≅ D M ≅ Hom_A(M,DA),
Hom_Λ(HM,T₁)=Hom_Λ(HM,T₂)=0,

Hom_Λ(T₂,HM) ≅ M ≅ Hom_A(A,M),
Hom_Λ(T₀,HM)=Hom_Λ(T₁,HM)=0.                           (3)
```

For example, a map HM→T₀ has an arbitrary linear functional
at position 0 and zero other components. For a map HM→T₁,
compatibility with the unit arrow 0→1 forces the component at
position 1 to vanish; position 2 works in the same way. The
dual statements follow using the unit arrows leaving positions
0 and 1. All objects involved are inflated Γ-modules, so
the DΓ-action adds no condition.

Let p:H(DA)→T₀ have first component f↦f(1_A), and let
a:T₂→H(A) send 1 to 1_A in the final component. The six
approximations are

| Simple | Right approximation | Left approximation |
|---|---|---|
| T₀ | p:H(DA)→T₀ | T₀↪Q₀, its injective envelope |
| T₁ | Q₁↠T₁, its projective cover | T₁↪Q₁, its injective envelope |
| T₂ | Q₂↠T₂, its projective cover | a:T₂→H(A) |

These are approximations for every R_r and for R_∞. Indeed,
DA≅A because A is symmetric, so H(DA) belongs to all the
categories in (2). Equation (3) proves the factorization
property on H-image objects. The map p is epic, so maps from
ordinary projectives to T₀ lift through p. The map a is monic,
so maps from T₂ to ordinary projectives extend across a, since
those projectives are injective. For the other four entries,
(3) gives zero maps involving the H-image, and the ordinary
projective or injective property supplies the rest.

The maps are minimal. Covers and injective envelopes are
minimal. For p, suppose pH(e)=p for e∈End_A(DA).
Then e(f)(1)=f(1) for every f. By A-linearity,

```
e(f)(b)=e(f·b)(1)=(f·b)(1)=f(b)          (b∈A),
```

so e=1. Full faithfulness shows that these are all endomorphisms
of H(DA). Similarly an endomorphism H(e) fixing a has
e(1_A)=1_A and hence e=1_A. Thus p and a are minimal too.
The algebras, objects and six maps are independent of r.

## Failure at a two-dimensional extension of simples

Let L be the simple right B-module corresponding to the summand
O(2) of T, and let V be its inflation to A. Then dim_k V=1.
In the right-module convention the arrows of B go from 2 to 1
and from 1 to 0. Hence the component at position 2 of a map
P_m→L can be any linear functional, and

```
Hom_A(U_m,V)=Hom_B(P_m,L)≠0                 (m≥3).       (4)
```

Every composition U_m→A→V is zero: for a trivial extension,
maps between two inflated modules which factor through an
ordinary projective vanish. This was proved in the stable-Hom
calculation in the symmetric reduction note. Equation (1) also
gives Hom_A(U_m,U_n)=0 when m>n.

Define the Γ-module N_V to have vertex spaces (V,V,0).
An element bE₀₁ acts by right multiplication by b on V;
the other off-diagonal entries act as zero. The multiplication
relations hold because all products of two off-diagonal actions
are zero. Inflate N_V to Λ and call the resulting module N.
There is a nonsplit sequence

```
0 → T₁ → N → T₀ → 0,       dim_k N=2.                  (5)
```

It is nonsplit because the unit arrow 0→1 acts as the identity.
For every M, compatibility with that arrow identifies the first
two components of a map HM→N. Compatibility with bE₀₁ then
says that this common component is A-linear. Therefore

```
Hom_Λ(HM,N) ≅ Hom_A(M,V),                               (6)
```

naturally in M. Any composition HM→Q→N with Q projective
over Λ is zero, since both HM and N are inflated Γ-modules.

Suppose q:X→N were a right R_∞-approximation. By (2), X is
a sum of summands of HA and Λ and finitely many HU_n.
Choose m larger than all those n. Every composition

```
HU_m → X → N
```

is zero. For a summand HU_n this follows from (1); for a
summand of HA it follows from (6) and the vanishing of
U_m→A→V; and for a projective Λ-summand it follows from
the preceding stable-Hom observation. But (4) and (6) give
a nonzero map HU_m→N. This contradicts the approximation
property. Thus N has no right R_∞-approximation. ∎

This is an explicit obstruction already for one extension of
two simples, despite all six minimal simple approximations being
available. It does not invoke an incomplete search for a failure.

## Why the simple approximations do not extend by a horseshoe argument

Put K=rad Q₁, the kernel of the fixed right approximation
Q₁→T₁. For every X∈R_∞, the approximation property and
injectivity of Q₁ give

```
Ext¹_Λ(X,K)=0.
```

However, pulling (5) back along p:H(DA)→T₀ gives a nonzero
class in Ext¹_Λ(H(DA),T₁). If it were zero, p would lift
to N. By (6), such a lift would amount to an A-linear map
DA→V whose underlying functional is f↦f(1_A). Write
χ:A→k for the one-dimensional representation V. A-linearity
would require

```
f(b)=χ(b)f(1_A)                 for every f∈DA and b∈A.
```

This forces b=χ(b)1_A for all b, contrary to dim A=30.
The pullback class is therefore nonzero. Since Q₁ is injective,
the sequence 0→K→Q₁→T₁→0 identifies it with a nonzero
class in Ext²_Λ(H(DA),K). Thus the first-Ext vanishing for
these approximation kernels does not supply the second-Ext
vanishing needed to lift extensions through the simple
approximations. Both K and H(DA) are fixed throughout the
finite truncations and the infinite union.

## Arbitrarily long factorizations of each projective socle map

For each i choose a nonzero socle map σ_i:Q_i→Q_i.
Here e_iΓe_i=k and

```
e_iΛe_i=k e_i ⊕ k σ_i.
```

Multiplication by a fixed nonzero homogeneous coordinate, say
x₀, gives maps P_m→P_(m+1) whose successive composites are
nonzero over every field. These induce a chain in R_r,

```
HU₃ → HU₄ → ⋯ → HU_(r+2),
```

with nonzero composite g (the identity if r=1). Each vertex
component is the same nonzero underlying linear map.
Thus choose t:Q_i→HU₃ for which gt≠0. The symmetric
pairing identifies Hom_Λ(HU_(r+2),Q_i) with
D((HU_(r+2))e_i), so there is u:HU_(r+2)→Q_i with
ugt≠0. More explicitly, choose the corresponding functional
to be nonzero on the element representing gt.

The map u has image in DΓ, because its source is inflated
and the annihilator of DΓ in Λ is DΓ. Hence ugt is a
nonzero scalar multiple of σ_i; rescale u to make it σ_i.
All r+1 factors are radical maps between nonisomorphic
indecomposables. It follows that

```
σ_i∈rad_(R_r)^(r+1)            for every r≥1 and i=0,1,2.
```

Since R_r⊆R_∞, all three σ_i lie in rad_(R_∞)^∞. The
finite R_r nevertheless have nilpotent radicals. Thus their
radical nilpotency cannot be bounded by Λ and the fixed six
simple approximations either.

## Canonical implications

This construction strengthens the finite-test obstruction: even
all minimal simple approximation maps, together with rigidity
and the ordinary projectives, leave the relative counts
unbounded. The infinite union passes those tests but fails
contravariant finiteness at the two-dimensional module (5).
Any argument using the socle criterion must therefore use
more of functorial finiteness than its values on the simples.

Claim 39 records this obstruction, including the fixed minimal
approximation data and the two-dimensional failure target.

The result does not provide an infinite functorially finite
rigid category and does not settle AUS-036. It is an analytic
construction using the checked Beilinson family and Claims
33–34, with no numerical computation or new `data/` output.
