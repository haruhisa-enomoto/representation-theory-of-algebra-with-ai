# Completing an extension detects saturated defect ranks from AR data

Date: 2026-09-16T09:31:38+09:00
Agent: /root
Status: proved/agent for the completion criterion; computational scope is
specified in the accompanying result record.

## Statement and scope

Let A be a representation-finite finite-dimensional k-algebra such that
End(T)/rad End(T)=k for each indecomposable T. No standardness or
self-injectivity assumption is made. Write h_X(T)=dim Hom(T,X).
For a prospective exact sequence `0→U→E→V→0`, put

```text
δ = h_U+h_V−h_E.
```

Choose an injective envelope and a projective cover:

```text
0→U→I(U)→ΣU→0,               0→ΩV→P(V)→V→0.
```

The following is a necessary AR-only test for E to occur. The defects of
both proposed triples

```text
0→E→V⊕I(U)→ΣU→0,            (positive completion)
0→ΩV→U⊕P(V)→E→0             (negative completion)
```

must have flat zero sets for their respective endpoint pairs. Here flat
means the quotient-Hom condition in the
[defect-support theorem](2026-09-16-083757-defect-support-flats-from-ar-quotients.md).
The end terms of these triples can be decomposable. Over finite fields,
positive class count is a further necessary test; mere flatness suffices
for the refinement examined here.

The new defects are complements of the old one:

```text
δ⁺(T) = dim Ext¹(T,U) − δ(T),
δ⁻(T) = dim underline Hom(T,V) − δ(T).
```

Thus their zero sets record where the old defect attains its Ext or
stable-Hom bound. Their flat tests contain information about positive
values of δ, beyond its original zero set.

## Proof of the completion identities

Suppose `0→U --i→ E --p→ V→0` is exact and `j:U→I(U)` is the
injective envelope. Injectivity extends j to a map a:E→I(U), with ai=j.
The map `(p,a):E→V⊕I(U)` is injective: an element in its kernel lies
in i(U), where a is j. In its cokernel every V-coordinate can be removed
using a lift along p. The remaining I(U)-coordinates are identified
exactly modulo j(U). Thus its cokernel is ΣU and the positive completion
is exact.

Let q:P(V)→V be the projective cover. Projectivity supplies a lift
b:P(V)→E with pb=q. The map `(i,b):U⊕P(V)→E` is surjective.
Projection of its kernel to P(V) identifies that kernel with ker q=ΩV:
for x∈ΩV, b(x) lies in i(U) and determines the unique cancelling
U-coordinate. This proves exactness of the negative completion.

Their defects, computed directly from the three terms, are

```text
h_E+h_(ΣU)−h_V−h_(I(U))
    = (h_U+h_(ΣU)−h_(I(U)))−δ,

h_(ΩV)+h_E−h_U−h_(P(V))
    = (h_(ΩV)+h_V−h_(P(V)))−δ.
```

Applying Hom(T,−) to the envelope sequence identifies the first
parenthesis with dim Ext¹(T,U). For the cover sequence, the second is
the dimension of Hom(T,V) modulo maps factoring through P(V). These
are exactly the maps factoring through any projective: every map from
a projective to V lifts to P(V). This gives the stated identities.

The constructions in this section work over any Artin algebra. The
finite split hypothesis is used for the ensuing AR flat calculations.

## Flat calculations with additive end terms

For any finite modules L,R, extend τ⁻ additively, killing the injective
summands of L. For a set Z of indecomposable vertices define

```text
d_(L,R)(Z) = dim ((mod A)/[add(Z∪proj A)])(τ⁻L,R).
```

The zero set Z of the defect of an extension `0→L→M→R→0` satisfies

```text
d_(L,R)(Z∪{T}) < d_(L,R)(Z)       for every T∉Z.
```

Indeed AR duality gives Ext¹(R,L)=D underline Hom(τ⁻L,R), including
for additive end terms. The connecting maps are paired with composition
through T. Their vanishing is precisely annihilation of the corresponding
factorization subspace. An annihilator's zero set is a flat, exactly as
in the cited support proof. No indecomposability of L or R is used.

Compute the positive completion test with `(L,R)=(E,ΣU)` and the
negative one with `(L,R)=(ΩV,E)`. All numbers are determined from the
marked AR graph. The projective cover and its kernel are the minimal
right add(proj A)-approximation of V; the injective envelope and its
cokernel are the dual approximation of U. Quotient τ-ladders compute
each d. Neither actual maps nor a mesh-category equivalence are required.

## What the criterion certifies

Start with any complete necessary candidate set for an original realized
defect flat. Discard every middle failing either completion test. Since
every genuine extension has both completions, none is discarded. If one
candidate remains, the existence supplied by the original flat theorem
certifies that candidate. This is an additional sufficient *certificate*
with a checkable singleton hypothesis, not a general sufficiency theorem
for the two tests themselves.

Over an infinite field every original flat is realized. Over F_q one
uses its positive Möbius count. A unique surviving middle receives the
whole class count of that flat. Multiple surviving candidates still
require a further argument. In particular, no assertion that separately
realizable completed triples are mutually compatible is needed or made.

For computation, one may first enumerate all necessary candidates and then
check which of their zero sets are flats. This avoids independently
enumerating the whole abstract flat lattice. The resulting poset F′
contains every realized flat, since every actual middle is a candidate.
Over an infinite field it is the entire flat lattice. Over F_q, any
omitted flats have zero actual class count. For every Z∈F′ one still has

```text
q^(d_Z) = Σ_(Y∈F′,Y⊇Z) number of classes with zero set Y.
```

Consequently the same descending counting recurrence on F′ is exact
at that field size. This reduction uses completeness of the necessary
candidate enumeration; it would not be valid for a sampled candidate list.
The computation below uses this reduction and keeps the full candidate
search. It is an implementation of the support theorem, not an additional
unrestricted realization criterion.

## A nonrigid pair separated by the new test

The D(3) calculation uses U=M₁₂, V=M₁₇ in the deterministic 48-vertex
catalog of the accompanying data. Both have self-Ext dimension 2 and
dim Ext¹(V,U)=4. Two necessary candidates have the same original
defect zero set:

```text
E_bad  = P₀⊕M₄₂,                 δ_bad(V)=2,
E_good = P₀⊕M₁₅,                 δ_good(V)=3.
```

Here I(U)=P₀² and ΣU=M₁₈. For E_bad the positive completion has
zero set

```text
Z⁺ = {0,1,2,3,5,8,9,10,11,12,15,19,20,21,22,23,24,25,26,27,32,37,39,46}.
```

The quotient ladders give

```text
d_(E_bad,M₁₈)(Z⁺) = d_(E_bad,M₁₈)(Z⁺∪{4}) = 2,
δ⁺(M₄)=1.
```

This violates flatness, so E_bad cannot be an extension middle. It is
an AR-only impossibility certificate, valid whenever this marked graph
is realized under the theorem's hypotheses. The remaining E_good occurs;
over F₄ it accounts for 96 classes in both the standard and nonstandard
presentations. The direct QPA oracle constructs all 256 extension classes
for this pair, including the split class, and confirms the distinction.

The [result record](../../../results/extension-closed-subcategories/ar-completion-flats.md)
contains the algebra presentations, reproduction commands, precise full
scan scope and data manifest. General complete AR-only reconstruction
for arbitrary pairs remains open.

## Canonical implications

Add the completion-flat criterion as an independently useful refinement
of the support theorem. The remaining higher-rank question now includes
the possibility of using saturation zero sets, rather than only original
defect supports. The D(3) computation has only its explicitly recorded
graph scope and does not establish general sufficiency.
