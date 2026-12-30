# Producing the seed from an Auslander–Reiten fixed module

Date: 2026-10-19T23:49:16+09:00
Agent: /root
Status: proved/agent for the transfer theorem, its application and the resulting conceptual existence argument; not independently audited or owner-checked

This note supplies a representation-theoretic source for the seed hypotheses
in the [structural lifting criterion](2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md).
It uses the n=1 case of the Iyama–Solberg correspondence and the quantum
exterior module underlying Schulz's example. The result explains the
existing ten-dimensional seed without a multiplication-table verification.
It does not improve the final counterexample dimension or edit a manuscript.

Modules over the initial selfinjective algebra R are right modules. Set
C=End_R(G), with multiplication given by composition. Then Hom_R(U,G)
is a left C-module. All modules after passage to C are left modules.
Stable suspension is [1]=Omega^{-1}; D denotes k-linear duality.

## 1. From a tau-fixed module to a degree-two seed

Let R be finite-dimensional split basic selfinjective and M indecomposable
nonprojective. Assume

```text
stable End_R(M)=k,
tau M ≅ M,
stable Hom_R(Omega^{-j} M,M)=0 for every j≥1.
```

Put G=R⊕M, C=End_R(G), P_U=Hom_R(U,G) for U∈add G, and let S be the
simple top of P_M. The stable endomorphism hypothesis implies that the
residue division algebra of End_R(M) is k: maps through projectives lie
in its radical, and their quotient is already k. Hence C is split basic
and S is one-dimensional.

**Proposition.** C has injective dimension exactly two on both sides, and

```text
Ext_C^n(S,S)=0 for n>0,
Ext_C^n(S,C)=DS for n=2 and zero for every other n≥0,
```

with the stated right C-module identification.

### The stable self-Hom of M

The stable Serre functor is S_R=Omega nu=[1]tau. Thus S_R(M)≅M[1].
For H^n=stable Hom_R(M,M[n]), Serre duality gives D H^n≅H^(1-n).
The assumed backward-orbit vanishing is precisely H^n=0 for n<0.
Consequently

```text
H^n=k for n=0,1, and H^n=0 otherwise.
```

In particular Ext_R^1(M,M)=k and Ext_R^n(M,M)=0 for n≥2. This is a
statement about the object M, not a claim that the entire stable category
is Calabi–Yau or that a spherical twist exists on the whole category.

### The marked simple is exceptional

Take a minimal injective coresolution

```text
0 → M → I^0 → I^1 → I^2 → ...,
```

and write M_j=Omega^{-j}M. Since R is selfinjective, all I^j belong to
add R. Every map M_j→M for j≥1 factors through a projective, by the
backward-orbit hypothesis. Such a map extends across M_j→I^j because
projectives are injective. Maps M_j→R extend for the same reason.
Thus M_j→I^j is a left add G-approximation for j≥1.

For j=0 every radical endomorphism of M factors through a projective,
since stable End(M)=k. Therefore M→I^0 is a radical left add G-
approximation: maps into R and radical maps into M factor through it.
Applying Hom_R(-,G) gives an exact projective resolution

```text
... → P_(I^2) → P_(I^1) → P_(I^0) → P_M → S → 0.
```

No positive term contains P_M. In particular Hom_C(P_(I^j),S)=0, so
all positive self-Ext of S vanish. Minimality of this resolution is not
needed for that conclusion.

### The regular-target Ext is a shifted familiar Ext

For U∈add G, the contravariant Yoneda identification is

```text
Hom_C(P_V,P_U) ≅ Hom_R(U,V)       (V∈add G).
```

Applying Hom_C(-,P_U) to the displayed resolution gives exactly

```text
Hom_R(U,M) → Hom_R(U,I^0) → Hom_R(U,I^1) → ... .
```

This is the augmented injective-resolution complex for M, shifted by
one degree relative to the usual Ext complex. It follows that

```text
Hom_C(S,P_U)=Ext_C^1(S,P_U)=0,
Ext_C^n(S,P_U) ≅ Ext_R^(n-1)(U,M)       (n≥2).
```

The right side vanishes for U∈add R, while for U=M it is k exactly
when n=2. Thus Ext_C^2(S,C) is one-dimensional and supported at the
M-vertex. Its radical action is zero, giving the right simple DS.

### Why C is Gorenstein

G is a generator-cogenerator. The finite additive category add G is
functorially finite and closed under tau and tau^{-1}: tau fixes M,
and the projective-injective summands have zero translations. These
are exactly the 1-precluster tilting conditions; the positive Ext
vanishing condition in the general definition is empty when n=1.

The endomorphism theorem of Iyama–Solberg therefore gives

```text
domdim C ≥ 2 ≥ id_C C,
```

and its opposite-side statement gives the right injective-dimension
bound. The nonzero Ext_C^2(S,C) makes C nonselfinjective, so both
injective dimensions equal two. This completes the proposition.

## 2. The four-dimensional quantum exterior algebra supplies M

Let q∈k^× have infinite multiplicative order and let a∈k^×. Put

```text
R=k<x,y>/(x²,y²,yx+qxy),
M_a=R/(x+ay)R.
```

R has basis 1,x,y,xy. The coefficient of xy is a Frobenius functional,
so R is selfinjective. With basis m,n, the module M_a has actions

```text
m x=-a n,   m y=n,   n x=n y=0.
```

The short exact sequences

```text
0 → M_(qa) → R → M_a → 0,
0 → M_a → R → M_(a/q) → 0
```

give Omega M_a≅M_(qa) and Omega^{-1}M_a≅M_(a/q). The second injection
sends m to x+(a/q)y and n to xy. In the first injection the image is
(x+ay)R, which is identified with M_(qa) by sending its top to x+ay
and its radical generator to xy.

A map M_a→M_b sends m to c_0 m+c_1 n, with c_0(a-b)=0. Maps through
projectives are restrictions of maps R→M_b along the second injection,
since R is an injective envelope and every projective is injective.
That restriction sends the top to c_0(a/q-b)n. Consequently

```text
dim stable Hom_R(M_a,M_b) = 1 if b=a or b=a/q,
                          0 otherwise.
```

Here q≠1, so the two displayed exceptional parameters differ. The same
calculation shows End_R(M_a)=k[epsilon]/epsilon² and that its radical
consists exactly of maps factoring through R.

For M=M_a and j≥1, the target parameter a is neither q^{-j}a nor
q^{-j-1}a. Thus stable Hom(Omega^{-j}M,M)=0. This is the simple
orbit-separation mechanism behind exceptionalness of the marked simple.

For completeness, the Frobenius Nakayama automorphism is

```text
nu_R(x)=-q^{-1}x,       nu_R(y)=-q y,
```

with the convention f(uv)=f(v nu_R(u)). The right Nakayama functor is
- tensor_R DR, and DR≅R_(nu_R). Twisting the displayed two-dimensional
module and rescaling n gives nu(M_a)≅M_(a/q²). Hence

```text
tau M_a = Omega² nu M_a ≅ M_a.
```

All three hypotheses of Section 1 hold. Therefore

```text
C=End_R(R⊕M_a)
```

is a degree-two seed. The dimensions of its four corner spaces are
4,2,2,2, so dim C=10. No multiplication-table associativity check is
needed: C is an endomorphism algebra by definition.

## 3. The sign symmetry is induced by parity

Assume char k≠2 for the eigenspace interpretation. The formulas themselves
also make sense in characteristic two, where trace cancellation is ordinary
even-dimensional trace cancellation.

Let alpha:R→R send x,y to -x,-y. Define an alpha-semilinear involution
h_M on M_a by h_M(m)=m and h_M(n)=-n; on the regular module put h_R=alpha.
For G=R⊕M_a, conjugation by h=h_R⊕h_M defines a k-algebra involution

```text
theta(f)=h f h^{-1}       on C=End_R(G).
```

Semilinearity on both sides makes theta(f) R-linear. The involution fixes
the two primitive idempotents. Its corner traces vanish for structural
reasons:

| Hom space | +1 eigenspace dimension | -1 eigenspace dimension |
| --- | ---: | ---: |
| End_R(R) | 2 | 2 |
| Hom_R(R,M_a) | 1 | 1 |
| Hom_R(M_a,R) | 1 | 1 |
| End_R(M_a) | 1 | 1 |

The first row uses the even vectors 1,xy and odd vectors x,y. The second
uses evaluation at 1 and the even/odd vectors m,n. For the third row,
the possible images of m are spanned by the odd vector x+(a/q)y and
the even vector xy. The last row consists of the even identity and the
odd radical map m↦n. Hence T_theta=0 without a trace calculation on a
large algebra.

## 4. Completion of the conceptual existence proof

Set B=C tensor_k C and X=S tensor_k S, with the notation of Section 1.
Tensoring the finite dual-regular resolutions gives finite projective
dimensions of DB on both sides, bounded by four. The tensor products of
projective resolutions give

```text
Ext_B^n(X,X)=0 for n>0,
Ext_B^n(X,B)=DX for n=4 and zero otherwise.
```

The tensor-square automorphism theta tensor theta fixes the four
idempotents. Its trace on each corner is the product of the two zero
corner traces. Thus its corner-trace matrix is zero and the distinguished
character lies outside its row space.

Apply the structural lifting theorem with r=4. It supplies

```text
E=B⋉DB,       dim E=200,
Ext_E^*(X,X)=k[t], |t|=5,
```

the finite separately projective connecting bimodule F, and a finite
nonprojective Gorenstein-projective ARC witness over [[E,0],[F,E]].
Over Q one can take q=2 and any nonzero a, and choose two dual scalings
with ratio 2. This is a complete theoretical existence route with no
new QPA calculation. It does not give a new modest numerical bound for
F or the final algebra.

The conceptual dependencies are now

```text
quantum syzygy orbit and tau-fixed module
    → endomorphism algebra of a generator-cogenerator
    → exceptional marked simple with pure regular Ext in degree 2
    → tensor product raises that degree to 4
    → trivial extension gives the degree-5 Yoneda generator
    → parity obstructs perfect factorization of the character
    → stable duality supplies the bimodule lifts
    → two scalar actions eliminate positive self-Ext after gluing.
```

The two uses of an infinite-order scalar are distinct: q prevents the
syzygy parameters from returning to the marked parameter, while the ratio
of the two final scalings makes all positive comparison determinants
nonzero. They can be chosen in the same field, including Q.

## 5. Identification with the previously recorded seed

Let c denote the parameter of the ten-dimensional multiplication table
in the [signed-seed note](2026-10-07-202606-signed-seed-and-lifting-obstruction.md).
Its corner eCe satisfies yx=c^{-1}xy. Put q=-c^{-1}; then this corner is
the R above. Its right module fCe has basis t,j with t x=j and t y=c²j,
so it is M_a for a=-c^{-2}, using m=t and n=c²j.

Left multiplication gives a map from that recorded algebra C to
End_(eCe)(Ce), where Ce=eCe⊕fCe. It is injective: an element annihilating
Ce has zero e-column, and its remaining coefficients in f,u,v,n are
detected by multiplying by t, whose images t,y+cx,cz,cj are independent.
Both algebras have dimension ten, so the map is an isomorphism. Thus this
construction explains the recorded seed itself, with its parameter
conventions made explicit. For the current c=2 seed, use q=-1/2 and
a=-1/4. Changing the scalar of h_M changes only the off-diagonal signs
of the induced involution, not the zero corner traces.

## Sources and attribution

- Rainer Schulz, *Finite Generation of the Extension Algebra Ext(M,M)*,
  Journal of the Australian Mathematical Society 59 (1995), 366–374,
  Example 7. The local original is
  `[local literature archive: sa/schulz_r/finite-generation-for-the-extension-algebra-ExtRMM.pdf]`;
  an existing reading derivative is
  `references/derived/text/schulz-finite-generation-ext-1995.txt`,
  pages 7–8. The two-dimensional nonperiodic module and positive Ext
  phenomenon are classical. Section 2 gives an independent elementary
  derivation in our quotient and parameter conventions; no delicate
  formula is taken solely from the text extraction.
- Osamu Iyama and Øyvind Solberg, *Auslander–Gorenstein algebras and
  precluster tilting*, arXiv:1608.04179v2, published in Advances in
  Mathematics 326 (2018), 200–240. Checked source:
  `references/items/arxiv/1608.04179v2/source/arxiv-source.tex`:
  definition `defin:n-precluster`, lines 914–925; opposite invariance,
  lines 1384–1420; endomorphism theorem `prop:endoring`, lines 1436–1480.
  Apply it with n=1 to right R-modules, equivalently left R^op-modules.
  All hypotheses are checked in Section 1. This theorem input is
  proved/literature; the seed-transfer proposition is the deduction here.
- Alex Dugas, *Resolutions of mesh algebras: periodicity and Calabi–Yau
  dimensions*, arXiv:1003.4960v2, local source
  `references/items/arxiv/1003.4960v2/source/arxiv-source.tex`, Section 2,
  line 145, states the stable Serre functor Omega nu and tau=Omega²nu.
- The [quantum-plane generator-family note](2026-10-16-200736-quantum-plane-generator-families-retain-regular-ext-two.md),
  Sections 1–2, already uses the stable Hom calculation and the radical
  approximation mechanism. The [single-summand obstruction](2026-10-13-083749-endomorphism-seed-obstructions.md),
  Section 1, records the shifted Ext mechanism. Their provenance is
  retained; the present argument organizes them as a sufficient seed
  construction and joins them to the structural lifting theorem.

The phrase “spherical module” is avoided here because it also denotes an
Auslander–Bridger finite-projective-dimension condition in other sources.
The precise object-level assertions used here are S_R(M)≅M[1] and stable
self-Hom concentrated in degrees zero and one. No global spherical-twist
realization or new categorical equivalence is asserted.

## Canonical implications

The conceptual investigation now has a full chain of theoretical input
starting from a four-dimensional quantum exterior algebra and its
two-dimensional module. The seed's exceptional simple, Gorenstein bound,
and zero corner traces have representation-theoretic explanations.
This supports an existence exposition independent of the final dimension
certificates.
