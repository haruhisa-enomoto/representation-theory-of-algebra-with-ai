# The mixed-characteristic category has no stable enhancement

Date: 2026-09-16T07:14:03+09:00
Agent: Codex

Evidence status: `proved/agent`, not owner-checked.

The category C_p of the
[octahedral proof](2026-09-16-070053-mixed-characteristic-octahedral-proof.md)
cannot be realized in the homotopy category of any stable ∞-category.
In particular it is nontopological, not merely nonalgebraic. The proof
below does not exclude an arbitrary, unenhanced triangulated target.

## 1. Scalar annihilation in a coherent arrow category

Let D be a stable ∞-category, T=hD, and let

```
A --f→ B --j→ C --q→ A[1]
```

be a distinguished triangle. Suppose, for an integer n, that

```
n id_A = n id_B = 0,       T(A[1],B)=0.
```

Then n id_C=0.

Here is a proof that needs neither a field nor a connective
endomorphism algebra. Represent the triangle by a cofiber sequence
in D, and regard f as an object of the stable arrow ∞-category
Ar(D)=Fun(Δ¹,D). Write Map for mapping spectra. The mapping spectrum
of an arrow is the homotopy fiber in

```
Map_Ar(D)(f,f) → Map_D(A,A)⊕Map_D(B,B)
                         --(α,β)↦fα−βf→ Map_D(A,B).
```

Indeed a coherent square consists of its two vertical maps and a
homotopy between their composites with f. This describes that fiber;
the same description after all shifts gives the mapping-spectrum
statement. Its long exact sequence contains

```
T(A[1],B) → End_hAr(D)(f) → End_T(A)⊕End_T(B).
```

The last arrow is injective by the assumed vanishing. The image of
n id_f is (n id_A,n id_B)=(0,0), so n id_f=0. The cofiber functor
Ar(D)→D preserves finite colimits and is exact, hence induces an
additive functor on homotopy categories. Applying it proves
n id_C=0.

The same conclusion holds in any full triangulated subcategory of
hD. In particular it applies to topological triangulated categories
realized inside the homotopy category of a stable model category,
by passing to its underlying stable ∞-category. This proof identifies
the needed extra structure: the coherent arrow category, not the
ordinary category of commutative squares in T.

## 2. Application to C_p

Recall the relations

```
End(P)=End(I)=F_p[ε]/ε²,    End(M)=Z/p²,
u:P→M, b:M→P, v:M→I, a:I→M,
bu=ε_P, ub=−p id_M, va=ε_I, av=p id_M,
Hom(I,P)=0.
```

A realization identifies I with P[1] through the extension δ of
P→0→I. The extension q=v*δ then identifies its conflation with

```
P --ε_P→ P --u→ M --v→ P[1].                    (2.1)
```

Both copies of P are p-annihilated, and
T(P[1],P)=Hom_Cp(I,P)=0 by fullness. Section 1 would imply
p id_M=0 in any stably enhanced realization. Full faithfulness
contradicts p id_M≠0 in C_p. Thus no such realization exists,
even if one asks only for a fully faithful additive functor taking
this specified triangle to a cofiber sequence.

Consequently C_p has no exact ∞-enhancement in the small setting
either: Klemenc's stable hull would give the excluded realization.
The precise stable-hull statement and source locators are recorded
in the [initial survey](2026-09-15-204224-initial-literature-survey.md#positive-embedding-results).
No linearity over F_p is assumed of the enhancement or target.

This does not conflict with the integral dg example in
[the first-cone note, Section 5](2026-09-16-044013-first-cone-square-zero-kernel.md).
There, Hom(A[1],B)=F_p: in the displayed morphism complex its
generator is the class of u−v. It is precisely the group whose
vanishing is used above.

## 3. What any unenhanced realization must do

Assume now only a realization in an arbitrary triangulated T.
Multiplication by p on (2.1) is the morphism of triangles

```
(0,0,t),                 t=p id_M≠0.
```

It cannot extend to a 4×4 diagram with distinguished rows and
columns and the usual anticommuting bottom-right square. In the
terminology of Christensen–Frankland it is not *middling good*.

The source is J. Daniel Christensen and Martin Frankland,
*On good morphisms of exact triangles*,
[arXiv:2008.03643v3](https://arxiv.org/abs/2008.03643v3), local
`references/items/arxiv/2008.03643v3/source/arxiv-source.tex`.
Definition `def:middling-good`, lines 444–460, gives the 4×4
condition. Proposition `pr:ZeroVerdierGood`, lines 2148–2205,
proves that a morphism (0,0,h) has that property if and only if
it is a *lightning flash*, meaning h=j'θq for some θ:A[1]→B'.
For the endomorphism of (2.1), this would say

```
t=u θ v,                 θ:I→P.
```

But Hom(I,P)=0 and t≠0. The same proposition also excludes
goodness and Verdier goodness for this particular morphism.

The obstruction can be expressed without this terminology as the
following forced Toda bracket, in the iterated-cofiber convention:

```
⟨v, p id_M, u⟩ = −id_I + F_p ε_I  ⊂ End(I).       (3.1)
```

To check the sign and indeterminacy, use the rotated triangle

```
P --u→ M --v→ I --−ε_I→ I.
```

The map a:I→M extends p id_M along v, since av=p id_M.
Composing with v gives va=ε_I=(−id_I)(−ε_I); hence −id_I is
in the bracket. The indeterminacy is

```
v T(P[1],M) + T(M[1],I) u[1]
 = v(F_p a) + (F_p b)[1] u[1]
 = F_p ε_I.
```

Here I=P[1] identifies T(M[1],I) with Hom_Cp(M,P).
Thus (3.1) is exactly the stated coset, and it does not contain
zero for any prime p. This agrees with the Toda-bracket criterion
in the cited proposition.

The triangulated axioms provide a good completion of the two zero
endpoint maps, namely the zero map on M. They do not require
the prescribed completion p id_M to be good. No closure theorem
for scalar multiples of identity morphisms of triangles is being
assumed. Proving such a condition in this specific situation, or
constructing an unenhanced target that violates it, is still open
in this investigation.

## 4. Scope checks on nearby literature

Muro–Schwede–Strickland, *Triangulated categories without models*,
[arXiv:0704.1378v2](https://arxiv.org/abs/0704.1378v2), local
`references/items/arxiv/0704.1378v2/source/arxiv-source.tex`,
lines 564–590, exclude a nonzero triangle
E --n→E --n→E→E[1] except for the indicated 2-primary case.
The repeated-object, repeated-scalar hypothesis is not available
here; it cannot be substituted for an obstruction to (2.1).

Pauksztello, *Generalised Moore spectra in a triangulated category*,
[arXiv:0903.5232v2](https://arxiv.org/abs/0903.5232v2), local
`references/items/arxiv/0903.5232v2/source/arxiv-source.tex`,
Setup `mainsetup`, requires finite global dimension of the
endomorphism algebra and a corresponding range of shifted Hom
vanishings. The algebra F_p[ε]/ε² has infinite global dimension;
the theorem does not give a comparison functor for our cone.

There is a typographical correction in Section 2 of the octahedral
note: the five defects in the order J₃,Q₂,R₂,S_P,S_M are
V_δ,V_q,V_ρ,V_σ,V_e. The σ and ρ labels in that one correspondence
sentence were interchanged. Their presentations, kernel-top checks,
and the mixed-square calculation use the correct maps and are
unchanged.

## Canonical implications

Claim 28 strengthens from nonalgebraicity to nonexistence of any
stably enhanced realization, for every prime p, at `proved/agent`.
The all-target question remains open. Any realization must allow
the explicit non-middling-good scalar endomorphism and the nonzero
Toda bracket (3.1); these are restrictions, not an all-target
nonexistence proof. No computational evidence or data files were
produced. The newly fetched source is local under
`references/items/arxiv/0903.5232v2/`.
