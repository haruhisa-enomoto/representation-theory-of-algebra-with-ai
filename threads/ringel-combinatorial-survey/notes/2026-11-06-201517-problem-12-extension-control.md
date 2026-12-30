# Control for orthogonal extension pencils

Date: 2026-11-06T20:15:17+09:00
Agent: Codex

Status: proved/agent. Constructing-agent argument, not independently audited
or owner-checked. No historical novelty is claimed. The sufficient control
criterion below is not shown to apply to every prescribed tame tube.

Let A be finite dimensional over an algebraically closed field k. Let U,V
be nonzero modules with Hom_A(U,V)=Hom_A(V,U)=0. Put

```text
B=End_A(U),    C=End_A(V),    E=Ext¹_A(V,U).
```

Regard E as a B–C-bimodule, with pushout on the left and pullback on the
right. Choose linearly independent e₀,e₁∈E and let F:mod K(2)→mod A
be their extension-pencil functor from
[the preceding construction](2026-11-06-200024-problem-12-brick-mouth-realization.md).
For Z=(X,Y;α,β), its extension class is

```text
e_Z=e₀⊗α+e₁⊗β ∈ Ext¹_A(V⊗X,U⊗Y).
```

Write [U,V] for the ideal of maps factoring through add(U⊕V).

## 1. The factors of a brick mouth are rigid

Suppose e₀ has middle module M, a brick mouth of a homogeneous stable
tube. Then U and V are rigid, and

```text
Ext¹_A(U,U)=Ext¹_A(V,V)=0,
E/(B e₀+e₀ C) ≅ Ext¹_A(M,M) ≅ k,
dim_k E = dim_k B + dim_k C.                          (1)
```

Indeed, Hom_A(M,U)=Hom_A(V,M)=0: composing a map in either space with
the inclusion U→M or projection M→V gives an endomorphism of the brick
M with proper image or nonzero kernel. Such an endomorphism is zero.

Since τM=τ⁻¹M=M, the two Auslander–Reiten duality formulas now give
Ext¹_A(M,V)=Ext¹_A(U,M)=0. Applying Hom_A(−,V) and Hom_A(U,−) to
0→U→M→V→0, and using Hom_A(U,V)=0, proves the two rigidity assertions.

The same long exact sequences give an exact sequence

```text
0 → End_A(M) → B⊕C → E → Ext¹_A(M,M) → 0,            (2)
                         (b,a) ↦ b e₀−e₀ a.
```

For clarity, Hom_A(M,V)≅C because Hom_A(U,V)=0, and
Ext¹_A(M,U)≅E/(B e₀) because Ext¹_A(U,U)=0. Applying Hom_A(M,−)
then identifies the remaining quotient with Ext¹_A(M,M), since
Ext¹_A(M,V)=0. The kernel in (2) is precisely the endomorphisms of
the extension; the cross-Hom vanishing makes these unique.
Auslander–Reiten duality bounds dim Ext¹_A(M,M) by dim End_A(M)=1,
and the almost split self-extension makes it nonzero. This proves (1).

In particular, the factors chosen for every brick mouth in claim 20 are
rigid. This strengthens that construction without adding a hypothesis.

## 2. Describe every morphism and every two-factor control map

Let Z=(X,Y;α,β), Z′=(X′,Y′;α′,β′). Every map FZ→FZ′ preserves
the submodule U⊗Y, since Hom_A(U,V)=0. It induces maps

```text
b∈B⊗Hom_k(Y,Y′),       a∈C⊗Hom_k(X,X′).
```

Conversely such a pair lifts to a map between the extensions precisely when

```text
b_* e_Z = a^* e_Z′                                  (3)
```

in E⊗Hom_k(X,Y′). The lift is unique because Hom_A(V,U)=0.
Thus (3) is an exact description of Hom_A(FZ,FZ′), not only a necessary
condition. This is the usual pushout-pullback criterion for a map of short
exact sequences, with uniqueness checked here.

A map represented by (b,0) factors through U⊗Y′ exactly when b_*e_Z=0.
Similarly a map represented by (0,a) factors through V⊗X exactly when
a^*e_Z′=0. These assertions follow from the same long exact Hom sequences,
or directly by splitting the indicated pushout or pullback. Therefore

```text
[U,V](FZ,FZ′)
 = {(b,a): b_*e_Z=0 and a^*e_Z′=0}.                 (4)
```

It follows that the Hom space modulo this ideal is canonically the
intersection of the two images in E⊗Hom_k(X,Y′):

```text
Hom_A(FZ,FZ′)/[U,V]
 ≅ im(b↦b_*e_Z) ∩ im(a↦a^*e_Z′).                   (5)
```

On Ringel's category L, the source Hom space always meets [U,V] trivially.
Indeed, for a source morphism (f_X,f_Y), membership in (4) implies

```text
e₀⊗f_Yα+e₁⊗f_Yβ=0.
```

Independence of e₀,e₁ gives f_Yα=f_Yβ=0. Since im α+im β=Y for
Z∈L, f_Y=0. The morphism equations then give α′f_X=β′f_X=0, and
ker α′∩ker β′=0 for Z′∈L forces f_X=0. Thus directness is automatic;
the remaining control question is whether (5) contains any extra maps.

## 3. A finite sufficient condition for global control

Choose vector-space complements

```text
B=k·1⊕B₀,      C=k·1⊕C₀,
W=k e₀⊕k e₁.
```

No multiplicative closure of B₀ or C₀ is assumed. Suppose the sum of
subspaces of E

```text
W + B₀W + WC₀                                      (6)
```

is direct. Then F|L is controlled by add(U⊕V).

To prove this, decompose a,b in (3) into their scalar and complementary
parts:

```text
b=1⊗f_Y+b₀,       a=1⊗f_X+a₀.
```

The W-component of (3), using (6), is precisely

```text
f_Yα=α′f_X,       f_Yβ=β′f_X.
```

Thus (f_X,f_Y) is a Kronecker morphism. The other two components of
(3) vanish separately, giving (b₀)_*e_Z=0 and (a₀)^*e_Z′=0.
By (4), the difference between the
original map and F(f_X,f_Y) factors through add(U⊕V). Section 2 proves
that the sum is direct. This proves control for every pair of objects of L.

Condition (6) is finite dimensional: it concerns just two endomorphism
algebras, one Ext space, and the multiplication of their basis elements
with e₀,e₁. It is sufficient, not asserted necessary.

## 4. A sufficient lift when both factors are indecomposable

Assume now that U,V are indecomposable and the middle module of e₀ is
a brick mouth M. Set R=rad B and S=rad C. Suppose there is e₁∈E with

```text
R e₁=0,       e₁ S=0,
e₁∉B e₀+e₀ C.                                      (7)
```

Then the extension-pencil functor is controlled by add(U⊕V) on L and
contains the entire tube of M.

Indeed, B=k·1⊕R and C=k·1⊕S. Equation (2), together with End_A(M)=k,
shows that k e₀, R e₀ and e₀ S have direct sum. The final condition in
(7) makes k e₁ independent of this sum. The first two conditions give
RW=R e₀ and WS=e₀ S, so (6) holds. The image of e₁ under the quotient
in (1) is a nonzero self-extension of M, hence is almost split up to an
isomorphism of extensions. Claim 20's first-extension test identifies all
the higher image modules with those in the prescribed tube.

Thus (7) is a finite sufficient test for the full controlled realization
of a prescribed brick-mouth tube. Existence of this lift, or existence of
a cut with both U and V indecomposable, is not proved in general.

## 5. The two factors do not always control an extension pencil

Here is a symbolic obstruction to using add(U⊕V) automatically, even when
ordinary regular parameters are not identified. Work over C with the
four-subspace quiver, all four outer vertices pointing to the central
sink. Put U=S_center² and V equal to the direct sum of the four outer
simples. Define F(Z), for Z=(X,Y;α,β), by putting X at each outer vertex
and Y⊕Y at the center, with arrow maps

```text
[α;0],       [0;α],       [α;α],       [α;2α+β].
```

This is an orthogonal extension pencil. On R_(t,1), the four lines are
(1,0),(0,1),(1,1),(1,2+t); their ordinary parameters are distinct as t
varies away from −2,−1. Its middle module at t=0 is a brick.

Take Z=P₁ with α=(1,0)^T, β=(0,1)^T and Z′=I₁ with
α′=(1,0), β′=(0,1). A target morphism has outer maps
a_i=(r_i,s_i)^T and a central 2×2 block matrix b, whose entries are
rows b_ij=(p_ij,q_ij). The first three arrow equations give

```text
p₁₁=p₂₂=r₁=r₂=r₃=r,       p₁₂=p₂₁=0.
```

The fourth gives

```text
r₄=r+q₁₂,       s₄=q₂₂−2q₁₂.
```

The eight free scalars are r, the four q_ij, and s₁,s₂,s₃. Thus
dim Hom_A(FP₁,FI₁)=8. A map through add U has all a_i zero; its free
scalars are q₁₁,q₂₁, so that subspace has dimension two. A map through
add V has b=0; its free scalars are s₁,s₂,s₃, so its dimension is three.
These two subspaces have zero intersection by (4). Therefore

```text
dim Hom_A(FP₁,FI₁)/[U,V] = 8−2−3 = 3,
dim Hom_K(P₁,I₁) = 2.
```

Consequently add(U⊕V) is not a control class for this F. This does not
exclude larger control classes or another choice of functor. It isolates
fullness, rather than directness, as the missing part of the two-factor
proposal. The calculation is an explicit linear proof, not a finite-field
experiment or a counterexample to Problem 12.

## Canonical implications

Claim 20 gains rigidity of its factors and the dimension formula (1).
The general extension-control criterion and the sufficient lift (7) give
a new route to controlled realizations. Directness for the two factors is
automatic, but their fullness is not: section 5 prevents assuming it from
faithful exactness or parameter separation. The full survey target remains
unresolved. No computational artifacts or new data files are produced.
