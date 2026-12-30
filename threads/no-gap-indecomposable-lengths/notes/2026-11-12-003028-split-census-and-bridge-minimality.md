Date: 2026-11-12T00:30:28+09:00
Agent: Codex /root
Status: verified-computationally over F₅; proved/agent for the scalar-extension deduction and characteristic-five minimality; not independently audited or owner-checked

# A split finite census and the commuting-loop minimality question

The algebra B=A(3,4,2) has exactly 48 indecomposable modules over F₅,
and each has endomorphism residue field F₅. Consequently B has exactly
48 indecomposables over every algebraically closed field of characteristic
five. This establishes minimal representation-infinite type for
C=A(4,4,2) in that characteristic. It does not establish the same
finiteness assertion in other characteristics or the campaign's universal
independent no-gap theorem.

The notation uses representations X→Y with nilpotent operators a on X
and c on Y, satisfying ba=cb and ba²=0, with a³=c⁴=0 for B.
The computation encodes the same representations as right modules with
row matrices and paths multiplied in traversal order; its relations are
a³=c⁴=0, ab=bc and a²b=0. This change of multiplication notation does
not change the represented category or composition lengths.

## The exact finite computation

The [census manifest](../../../results/no-gap-indecomposable-lengths/bridge-342-census-f5.md)
records the input and reproducible commands. Its certificate consists of
the arrow matrices of 48 pairwise nonisomorphic modules. The verifier checks:

- the relations and dimension vectors;
- that every endomorphism algebra has one-dimensional semisimple quotient;
- pairwise nonisomorphism and inclusion of projectives, injectives and simples;
- closure under every irreducible predecessor and successor, using the
  source-faithful QPA engine.

The last check gives a finite AR component containing the projective
seeds. Auslander's finite-component theorem gives completeness for this
connected algebra. This is the ordinary AR-theoretic completeness criterion
specified in COMPUTATIONS.md; no ray-standardness or Bongartz covering
criterion is used. All 48 endomorphism algebras have residue field F₅.
The realized lengths are precisely 1 through 15.

## Why this finite-field census transfers

Here is the elementary transfer argument used, separated from the
computation. Let k be perfect, let D be a finite-dimensional k-algebra,
and suppose its complete list of indecomposables is M₁,…,Mₛ, with

    End_D(Mᵢ)/rad End_D(Mᵢ) = k.

Then the same list, after scalar extension, is the complete list of
indecomposables over an algebraic closure k̄.

First, the Mᵢ remain indecomposable over every field extension L/k.
Indeed finite-dimensional Hom commutes with scalar extension, and
the extension of rad End(Mᵢ) is a nilpotent ideal with quotient L.
The extended endomorphism ring is therefore local. Applying the same
argument to End(⊕ᵢMᵢ), whose semisimple quotient is kˢ, shows that the
extended modules remain pairwise nonisomorphic.

For a finite extension L/k and a D_L-module N, separability splits the
natural epimorphism

    L⊗ₖ Resₖ N → N.

Explicitly, if ∑ⱼuⱼ⊗vⱼ is a separability idempotent of L/k, its section
is n↦∑ⱼuⱼ⊗vⱼn. The centralizing identity for the idempotent makes this
section L-linear, and it is D-linear. As a D-module, Resₖ N is a direct
sum of the Mᵢ. Thus N is a direct summand of a sum of their scalar
extensions. Krull–Schmidt and the preceding paragraph show that these
are all the indecomposables over L.

Every finite-dimensional D_k̄-module is defined over some finite extension
L/k: its finitely many matrix entries are algebraic over k. The preceding
paragraph therefore proves the assertion over k̄.

The conclusion also holds over any algebraically closed extension K of
k̄. For each fixed dimension vector there are only finitely many possible
direct sums of the Mᵢ of that dimension. Their isomorphism orbits are
constructible subsets of the representation variety over k̄ and cover
all its k̄-points. Their constructible complement is empty, because a
nonempty constructible set over an algebraically closed field has a
rational point. This finite orbit cover persists after base extension
to K. Indecomposability and pairwise nonisomorphism persist by the same
endomorphism-ring argument. This establishes the claimed transfer to
every algebraically closed field of characteristic five.

This is a scalar-extension proof for a split complete census, not an
inference from agreement between a few finite fields. No conclusion in
another characteristic follows from it.

## Minimality of C in characteristic five

The [earlier elementary reduction](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction.md)
shows that every nonzero ideal of C contains one of the three socle
lines ka³, kc³ or kab. Their quotients are respectively A(3,4,2),
A(4,3,2), and A(4,4,1). The second has the same representation type
as the first by duality. The third is representation-finite over every
field by the explicit partial-permutation reduction in that note.
All three are therefore representation-finite in characteristic five.
Every proper quotient of C is a further quotient of one of them and
is representation-finite.

The [independent affine-E₇ construction](2026-11-11-230104-independent-affine-e7-bridge-no-gap.md)
already supplies unbounded indecomposables for C in every characteristic.
Hence C is minimal representation-infinite in characteristic five.
Together with the earlier detector-exclusion argument, this identifies
an explicit minimal-infinite counterexample to the Hom-separated
nonuniserial-Ext detector in that characteristic. The stronger universal
detector assertion was already refuted in all characteristics by quotient
descent; this checkpoint does not strengthen that universal refutation.

## Consequence for the independent-proof campaign

For this explicit characteristic-five minimal-infinite algebra, the finite
quotient B and its entire list of 48 quotient types are now available.
Thus the failure of the single length-15 quotient stratum to fill lengths
occurs inside an actual minimal-infinite example, rather than merely an
infinite algebra whose minimality has not been checked.

This does not extract a suitable family from an arbitrary minimal-infinite
algebra. The unresolved general step remains a reduction of the whole
finite quotient category, including morphisms between distinct quotient
types, that preserves actual lengths and yields every positive length.
The census alone supplies neither that reduction nor a general finiteness
criterion. Further enumeration of similar examples would not resolve it.

## Canonical implications

- Retain the universal campaign as unresolved.
- Record characteristic-five minimality of C and the split 48-object
  quotient census as an auxiliary boundary, with the exact computational
  and scalar-extension scopes distinguished.
- Qualify the older conceptual-proof ledger's unresolved minimality
  statement by this characteristic-five result. Do not infer minimality
  in other characteristics.
