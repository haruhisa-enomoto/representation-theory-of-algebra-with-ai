# Lifting and composition in the mixed-characteristic candidate

Date: 2026-09-16T06:39:52+09:00
Agent: Codex

Evidence status: `proved/agent` for the assertions proved below.
The octahedral axiom remains open. This is not an extriangulated
counterexample or a resolution of the realization question.

We use the additive category C and bimodule E from the
[candidate construction](2026-09-16-062447-mixed-characteristic-presentation-candidate.md).
In particular, p is any prime, End(M)=Z/p², t=p id_M, and

```
b u=ε_P,   u b=−t,   v a=ε_I,   a v=t.
```

All three socle elements annihilate the radical, and Hom(P,I)=Hom(I,P)=0.
The five proposed nonzero elementary sequences, with their extension labels,
are

```
δ:    P → 0 → I,
q:    P --ε_P→ P --u→ M,
−εδ:  P --u→ M --v→ I,
−r:   M --v→ I --−ε_I→ I,
e:    M --(b,v)→ P⊕I --(u,a)→ M.
```

The preceding note proves that every extension is endpoint-isomorphic to
a direct sum of these classes and zero extensions. Here we complete the
realization and lifting audit, and characterize the first and second maps
of its sequences without assuming (ET4).

## 1. Normal-form diagrams, including split summands

Add the elementary split sequences

```
L_X: X --1→ X → 0,
R_X: 0 → X --1→ X,
```

for X=P,M,I. A normal-form sequence is a direct sum of these and the five
nonzero types. In its two matrices every entry is radical except isolated
identity entries belonging to split summands. Each such identity entry is
the only nonzero entry in its row and column of that matrix.

Compare C with C_std=K^{[-1,0]}(proj F_p[ε]/(ε²)) using the digit bijection

```
z₀+p z₁ ↦ z₀+z₁t  on End(M),    0≤z₀,z₁<p,
```

and the identity on other elementary Hom groups. Extend it entrywise to
matrices. It is emphatically not additive or multiplicative in general.
It does, however, preserve:

1. products with a radical factor;
2. sums of such products;
3. an individual unrestricted matrix entry; and
4. the quotient through which E acts.

The first two statements follow directly from the multiplication table:
all resulting radical groups have exponent p. The isolated-identity
property now shows that an entry of a product with either differential
of a normal-form sequence is either one unrestricted entry or a sum of
products with radical factors, never a sum mixing several unrestricted
entries. Thus the bijection preserves each chain-map square between two
normal-form sequences, in both directions. It also preserves the equation
a_*η=c*η′ for their extension labels.

Consequently each of the following problems is equivalent to its standard
counterpart, and has a solution:

- given a morphism of extensions, lift it to a map of normal-form sequences;
- given the first commuting square, complete it as required by (ET3);
- given the second commuting square, complete it as required by (ET3)ᵒᵖ.

This argument includes all split summands. In particular, it does not
attempt to transfer arbitrary sums or compositions of the resulting
middle maps.

If the prescribed endpoint maps are isomorphisms, the transferred endpoint
maps are isomorphisms in C_std: invertibility in both categories is
detected by the same semisimple quotient. Choose a standard middle lift,
which is an isomorphism by the triangle two-out-of-three property. Its
digit lift is again invertible. This verifies independence of the chosen
endpoint normalization of an extension.

We can therefore define s(η) by transporting a normal-form sequence back
to its original endpoints. Different normalizations give equivalent
sequences with those fixed endpoints. A direct sum of normal forms is
again a normal form, so s is additive and realizes zero by split sequences.
The lifting statements above, conjugated by the endpoint and middle
isomorphisms, apply to all representatives of s.

Thus (C,E,s) satisfies (ET1), (ET2), (ET3), and (ET3)ᵒᵖ, for every prime p.
This conclusion does not use (ET4) or closure under composition.

## 2. An intrinsic criterion for the first maps

In this note an inflation means a first map of a sequence in s, without
presupposing that all extriangulated axioms hold. For any x:A→B,

```
x is an inflation  ⇔  Hom(B,I) --precompose x→ Hom(A,I) is onto.
```

Necessity holds for each of the elementary sequences by inspection,
and is preserved by direct sums and isomorphisms. We prove sufficiency
by actual matrix operations in C; no digit-map functor is used.

First split off every identity block from an I summand of A to an I
summand of B. Surjectivity forces this block to have full source rank
modulo the radical: maps factoring through P or M cannot produce a
unit in End(I). Gaussian elimination over the local ring End(I)
therefore removes all I summands of A. The property under consideration
passes to the remaining map.

The remaining source is P^r⊕M^s and target is P^R⊕M^S⊕I^T. Write x as

```
            P^r       M^s
P^R          X        B₀ b
M^S         A₀ u       Z
I^T          0        D₀ v
```

where X is over F_p[ε]/(ε²), Z is over Z/p², and A₀,B₀,D₀ are over
F_p. Surjectivity is exactly the full column rank condition on
the matrix with rows Z mod p and D₀.

Split off all invertible M-to-M blocks of Z, using ordinary invertible
row and column operations in C. Then Z=p T₀ and D₀ has full column
rank. Normalize D₀ to an inclusion. Since a v=p id_M, adding maps
I^T→M^S to the target basis eliminates p T₀ entirely. It changes no
P-source column because Hom(P,I)=0.

Next split off the unit blocks of X. If this reintroduces M-to-M entries,
they are multiples of p and can again be removed using the same
full-rank I component. We are left with X=ε X₀ and Z=0.

Independently rank-reduce B₀ and A₀. A basis change on M-source summands
can be accompanied by the corresponding change of I-target basis, so
the normalized inclusion D₀ is retained. The remaining allowed elementary
operations change X₀ by

```
X₀ ↦ X₀+B₀ L+K A₀.
```

The first term comes from adding P-source columns through u into
M-source columns, using b u=ε_P and v u=0. The second comes from
adding M-target rows through b into P-target rows, again using b u=ε_P.
Neither operation changes the already normalized other blocks.

Hence X₀ is supported only on the complementary rows to im B₀ and
complementary columns to the nonzero part of A₀. Rank-reduce this
remaining matrix. The result is a direct sum of the following maps:

```
P→0,   P --ε→P,   P --u→M,
M --v→I,   M --(b,v)→P⊕I,
identity maps, and 0→X.
```

These are exactly first maps of the elementary nonzero and split
sequences. This proves the criterion for all multiplicities and primes.
Every operation used an invertible matrix over one of the actual corner
rings or an elementary off-diagonal additive-category automorphism.
In particular, the proof did not assume a coefficient-field section
F_p→Z/p².

As a consequence, inflations are closed under composition: the induced
maps of Hom groups into I are composites of surjections.

## 3. Duality, second maps, and reduction to one octahedral axiom

There is an additive contravariant equivalence D:C→C given by

```
D(P)=I,  D(I)=P,  D(M)=M,
D(u)=−v,  D(b)=a,  D(v)=u,  D(a)=−b,
D(ε_P)=−ε_I,  D(ε_I)=−ε_P,  D(t)=t.
```

It acts identically on scalar integers. Reversing each of the four
nonzero radical products verifies the relations. Its square negates
all four cross arrows and fixes the corner rings; this is the inner
automorphism obtained by multiplying M by −1 and P,I by 1.
Thus D is an anti-equivalence for odd p as well as for p=2.

The natural isomorphism on extensions reverses the variables and is
specified by

```
δ ↦ δ,   εδ ↦ −εδ,   q ↦ r,   r ↦ −q,   e ↦ −e.
```

The relations q=v*δ, r=u_*δ, e=u_*q=v*r, a*q=εδ, and b_*r=εδ
verify its compatibility with the arrow actions; radical and scalar
actions give the remaining checks. Reversing each elementary sequence
under D gives a realizing sequence of the indicated transformed class.
Normal forms, additivity, and transport give the same statement for all
sequences in s.

Applying Section 2 under D gives, for any y:B→C,

```
y is a deflation  ⇔  Hom(P,B) --postcompose y→ Hom(P,C) is onto.
```

Deflations are therefore closed under composition as well. Moreover,
D interchanges (ET4) with (ET4)ᵒᵖ, including their extension identities.
It is enough to establish either one for this candidate.

## 4. The remaining gap

The only unverified extriangulated axiom is now (ET4), with its dual
equivalent by Section 3. Closure under composition is not a substitute
for this axiom.

For proposed conflations

```
A --f→ B --f′→ D   (class η),
B --g→ C --g′→ F   (class η′),
```

Section 2 ensures that g f is the first map of a proposed conflation
A→C→E. Section 1 supplies individual commuting-square completions.
What has not been established is a simultaneous choice of the class η″
and maps d:D→E, e:E→F for which

```
D --d→ E --e→ F realizes f′_*η′,
d*η″=η,      f_*η″=e*η′,
```

and the full octahedron commutes. Those requirements involve products
and sums of maps not restricted to the normal-form differentials of
Section 1. The digit bijection does not preserve that general arithmetic.

This is the next exact test. If (ET4) fails, the candidate is not an
extriangulated category. If it holds, the preceding note's conditional
nonalgebraicity argument applies, but a separate obstruction to arbitrary
triangulated realization would still be required to settle the campaign.

## Canonical implications

The realization and (ET3) gaps of the candidate note are closed at
`proved/agent`. The first and second maps admit the stated Hom-surjectivity
criteria and are composition-closed. The unresolved axiom test is reduced
to (ET4) alone by a verified duality. No claim is made that the candidate
is extriangulated. No software algebra computation or data output was used.
