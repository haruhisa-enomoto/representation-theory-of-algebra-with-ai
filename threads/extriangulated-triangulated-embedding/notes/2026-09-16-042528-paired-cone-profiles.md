# Compatible pairings of cone profiles

Date: 2026-09-16 04:25:28 JST
Agent: Codex (`/root`)
Status: proved/agent for the construction and its stated limitation.
The pasting ingredient is identified and sign-checked in Section 7.

## 1. The construction obtained

Let C be essentially small and k-linear, with its specified
extriangulated structure. For f:A→B, the
[cone-profile theorem](2026-09-16-041307-intrinsic-cone-hom-profiles.md)
constructs the extension class of the prospective functor
H_f(X)=T(FX,cone(Ff)). Its dual, with the rotation sign normalized
below, supplies the prospective functor L_f(Y)=T(cone(Ff),FY[1]).

**Theorem.** These two profiles admit a natural k-bilinear pairing

```
λ_f : H_f(X) × L_f(Y) → E(X,Y)
```

compatible with both triangle boundary maps, provided either:

- C is Hom-finite and Ext-finite; or
- C has enough projective objects and enough injective objects,
  without a finiteness hypothesis on its Hom or E groups.

In the first case no enough-projective/injective assumption is used.
The pairing is not asserted to be unique or to determine an ambient
realization. Its existence constructs an additive category containing
old objects, formal successors, and paired cone profiles. Section 6
shows explicitly why that particular additive category is not in
general an extriangulated enlargement.

## 2. Boundary conventions, including the dual sign

Use representatives of the profile classes with exact sequences

```
C(-,A) → C(-,B) --q→ H_f --∂→ E(-,A) → E(-,B),

C(B,-) → C(A,-) --j→ L_f --ε→ E(B,-) → E(A,-).
```

These are the conventions for composition in a triangle
A --f→ B --g→ Z --h→ A[1]: q(b)=g b,
∂(x)=h x, j(c)=c[1]h, and ε(l)=l g.
The required identities are

```
λ_f(q(b),l) = b*ε(l),
λ_f(x,j(c)) = c_*∂(x).                         (2.1)
```

There is a sign to retain when constructing L_f by passage to Cᵒᵖ.
For a deflation p:P→B, choose a conflation

```
W --(a,b)→ A⊕P --(f,−p)→ B --τ⇢.
```

The cokernel C(P,-)→C(W,-) has the usual Hom–E boundary +τ_*.
For the normalization in (2.1), use instead

```
L_p = coker[C(P,-) --b*→ C(W,-)],
j(c)=[c a],           ε([y])=−y_*τ.            (2.2)
```

In particular the signed L-profile is the negative of the ordinary
dual cone-profile extension class, with the sign placed on its
projection to the extension kernel. This specifies the boundary
normalization left implicit in the dual-profile discussion of the
preceding note; it does not change the underlying cokernel functor.

One can check the sign directly in an ambient category. Backward
rotation gives Z[-1] --−h[-1]→ A --f→ B --g→ Z. The ordinary
opposite-category Hom profile has injection c↦−c h[-1] and
projection l↦l[1]g. Negating that projection and identifying its middle
functor with T(Z,-[1]) by l↦−l[1] gives exactly j and ε above.

## 3. A paired finite-piece model

Choose any inflation i:A→I and any deflation p:P→B. Good base and
cobase changes give the following diagram with both small squares
homotopy cartesian:

```
W --b→ P
| a    | p
v      v
A --f→ B
| i    | d
v      v
I --v→ D.
```

Our convention for a homotopy-cartesian square is that the column of
its two outgoing maps, followed by the difference of its two incoming
maps, is a conflation. Thus choose differentials τ and δ so that

```
W --(a,b)→ A⊕P --(f,−p)→ B --τ⇢,
A --(i,f)→ I⊕B --(v,−d)→ D --δ⇢.
```

Put u=−d, so the second conflation is also
A --(f,i)→ B⊕I --(u,v)→ D. The pasting theorem provides κ∈E(D,W)
realized by

```
W --(ia,b)→ I⊕P --(v,−dp)→ D --κ⇢,
```

and satisfying

```
a_*κ=δ,       d*κ=τ,       v*κ=0,       b_*κ=0.          (3.1)
```

The last two identities follow from the displayed conflation itself.
Neither I being injective nor P being projective is needed here.

Set

```
H_i = coker[C(-,I) --v_*→ C(-,D)],
L_p = coker[C(P,-) --b*→ C(W,-)].
```

The formula

```
λ_{i,p}([x],[y]) = y_*x*κ                     (3.2)
```

is well-defined by the two vanishing identities in (3.1), and is
natural and bilinear. It has the required boundary identities:

```
λ_{i,p}([u r],[y]) = −y_*r*τ = r*ε([y]),
λ_{i,p}([x],[c a]) = c_*x*δ = c_*∂([x]).
```

The functor H_i extends the subfunctor
K_i=ker(E(-,f),E(-,i)) of ker E(-,f), by the full coker C(-,f).
Dually L_p extends ker(E(f,-),E(p,-)) by the full coker C(f,-),
with the sign in (2.2).

If I is injective and P is projective, these kernels are the whole
extension kernels. Hence (3.2) already proves the enough-object case
of the theorem.

## 4. Globalization in the Hom- and Ext-finite setting

Fix representatives H_f,L_f of the intrinsic profile classes. The
preceding note's gluing lemma implies that H_i is isomorphic, as an
extension, to the pullback of H_f to K_i. Indeed they have the same
restriction to every finitely generated subfunctor of K_i, and the
coefficient functor coker C(-,f) is pointwise finite-dimensional.
The same assertion holds for L_p with the signed normalization.

Any finite collection of elements of H_f and L_f lies in subfunctors
of these forms. For H_f, take the finitely generated subfunctor of
ker E(-,f) generated by their boundary values. Realizing a single
extension that combines its generators gives an inflation i killing
it. Dually, a deflation p kills the finitely generated subfunctor of
ker E(f,-) generated by the selected L_f boundary values. The full
Hom cokernels are already included in H_i and L_p.

Choose boundary-preserving isomorphisms identifying these local models
with the respective subfunctors of H_f,L_f. Formula (3.2) transports
to a natural pairing on those subfunctors satisfying (2.1).

Now introduce coefficients for a bilinear map
H_f(X)×L_f(Y)→E(X,Y) at each old pair. Impose linearity,
naturality, and (2.1). All these are scalar linear equations in the
pairing coefficients, since the two profile functors and their actions
have already been fixed. Ext-finiteness makes each output space
finite-dimensional, so no extra finite-support requirement is hidden.
Every finite collection of equations is solvable by the local model
just constructed, including every input vector appearing in those
equations. Linear compactness therefore supplies a global solution.
This proves the other case of the theorem.

Unlike the preceding profile-class theorem, this argument does use
Ext-finiteness. It has not removed that assumption when there are
no enough projective/injective objects.

## 5. What can be assembled additively

Define an additive category of paired functors. Its objects are triples
(H,L,λ), where H:Cᵒᵖ→Mod k and L:C→Mod k are additive and λ is
a natural bilinear pairing H(X)×L(Y)→E(X,Y). A morphism to
(H',L',λ') is a pair

```
s:H→H',       t:L'→L,
λ'(s x,y') = λ(x,t y').
```

Composition is (s',t')∘(s,t)=(s's,tt'); direct sums have diagonal
pairings. This construction is purely additive.

It contains two fully faithful additive images of C:

```
J A = (C(-,A), E(A,-), pullback evaluation),
S A = (E(-,A), C(A,-), pushforward evaluation).
```

Here S is notation for a formal-successor embedding, not an
autoequivalence of this paired category. Yoneda gives

```
Hom(JX,JY) = C(X,Y),       Hom(SX,SY) = C(X,Y),
Hom(JX,SY) = E(X,Y).
```

For every paired profile P_f=(H_f,L_f,λ_f), it also gives

```
Hom(JX,P_f) = H_f(X),      Hom(P_f,SY) = L_f(Y).          (5.1)
```

For example a morphism JX→P_f is determined by x∈H_f(X);
its other component is necessarily l↦λ_f(x,l). The proof of the
second identity is the covariant Yoneda argument.

The boundary maps define a sequence

```
JA --Jf→ JB → P_f → SA.
```

Its consecutive composites vanish. Applying Hom(JX,-) or
Hom(-,SY) gives the corresponding exact Hom–E sequences in Section 2.
This does not assert exactness under other test objects.

If f is an old inflation A→B→Z, we can identify H_f=C(-,Z).
Then λ_f determines a natural map L_f→E(Z,-) by evaluation at
id_Z. The identities (2.1) compare the two short exact sequences
with the same Hom cokernel and extension kernel. The short five lemma
makes this map an isomorphism. Naturality in the first argument then
identifies the whole paired object P_f with JZ. Thus the additive
construction really recovers old cones, not merely their dimensions.

## 6. Why this full paired category cannot be the enlargement

Its maps SX→JY are precisely the compatible visible pairs

```
α:E(-,X)→C(-,Y),       β:E(Y,-)→C(X,-),
α(e)*ζ = β(ζ)_*e.
```

Thus they are the bifunctor M already examined in the
[invisible-repair note](2026-09-15-224754-invisible-negative-repair.md#2-the-family-and-its-visible-actions).
That note's example with R=k has old objects X,Q, endomorphism rings
k, maps i:X→Q and p:Q→X with ip=pi=0, and the conflation
X --i→ Q --p→ X. Its nonzero extension group is E(X,X)=kδ.
The underlying category is already known to be algebraic.

In the paired category,

```
Hom(SX,JX)=M(X,X)=0,
Hom(SX,JQ)=M(X,Q)=k,
```

and postcomposition by Jp kills the latter space, since p i=0.
Consequently the old conflation would give, on applying Hom(SX,-),

```
0 → k → 0,
```

which is not exact at its middle term. No extriangulated structure
on this full paired category can retain that old conflation. Adding
more paired objects does not change these Hom spaces and cannot
repair the failure.

This refutes the particular full paired-functor completion, not
realizability of C. It shows that the next construction must retain
additional maps that both visible profiles fail to detect. The
pairing theorem does not remove this requirement.

## 7. Pasting source and sign audit

The pasting ingredient is He–Xie–Zhou,
*Homotopy cartesian squares in extriangulated categories*,
[arXiv:2206.11429v1](https://arxiv.org/abs/2206.11429v1), published
in Open Mathematics 21 (2023), article 20220570,
[DOI 10.1515/math-2022-0570](https://doi.org/10.1515/math-2022-0570).
The versioned source is
`references/items/arxiv/2206.11429v1/source/arxiv-source.tex`.
Lines 198–220 define the differential convention; lines 360–376 state
pasting with its two differential identities. Transposition gives the
vertical form used in (3.1). There is no extra finiteness, projectivity,
injectivity, or enhancement hypothesis.

Two sign omissions in the arXiv proof need care. Under its displayed
convention, Lemma `y3` (lines 293–306) must read
θ=−(y')*δ, rather than θ=(y')*δ. For instance when the lower
inflation is 0→C, its square conflation has second map −b while
the completed top row has second map +b. Also, interchanging the
two middle summands while negating the second map at lines 400–428
changes the differential to −θ_L, not θ_L. The two corrections
cancel in the final pasting identities, which retain the stated signs.

For a direct audit of the first correction, apply the dual shifted
octahedron proposition to the square conflation, the split conflation
A'→A'⊕B→B, and the chosen bottom conflation A'→B'→C'. It gives
an E-triangle A→B --−y'b→C' with class ε satisfying
(y')*ε=θ and a_*ε=−δ'. Changing the last object's sign gives
δ=−ε, hence a_*δ=δ' and θ=−(y')*δ. This uses
Nakaoka–Palu, arXiv:1605.05607v4, `source/arxiv-source.tex`,
proposition `PropShiftOctahedron`, lines 1778–1845.

With this correction, the auxiliary square in the pasting proof has
differential −[θ_L,0]. The corrected lemma gives
−[θ_L,0]=−(y',−c)*θ_P, and hence (y')*θ_P=θ_L;
its morphism-of-extensions identity gives x_*θ_P=θ_R.
This verifies the precise signed ingredient used here rather than
silently importing the intermediate sign errors.

## Canonical implications

- Cone profiles admit compatible composition pairings under either
  hypothesis of Section 1; pairings are not claimed unique.
- The signed covariant boundary is now explicit.
- A full paired-functor completion recovers old objects and old cones
  but fails the old Hom-exactness test on the known algebraic example.
  An enlargement must add invisible maps, not just additional paired objects.
- The campaign question remains open.
