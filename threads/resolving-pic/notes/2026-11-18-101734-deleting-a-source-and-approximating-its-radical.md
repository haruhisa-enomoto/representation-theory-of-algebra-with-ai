# Deleting a source from a resolving subcategory

Date: 2026-11-18T10:17:34+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Over a field k let A be the one-point extension of D by a finite left
D-module M. Its modules are triples (U,N,θ) with U a k-space, N a
D-module and θ:M tensor_k U → N a D-map. Write jN=(0,N,0), and let
P=(k,M,id) and S=(k,0,0) be the new projective and its top. The old
projectives are j of the D-projectives. For a resolving C in mod A
define E={N : jN belongs to C}. This is resolving in mod D.

## The exact rank contribution

There is a natural direct sum decomposition

    K_0(C) ≅ K_0(E) ⊕ Z,

in which j induces the first inclusion and [P] generates the second
summand. Approximation finiteness is unnecessary. For X in C choose
a projective presentation

    0 → jK → P^h ⊕ jQ → X → 0,

where Q is D-projective and the map is an isomorphism at the source
(h=dim U). Projective covers have this property. Thus K belongs to E.
Assign ([Q]−[K],h) to X. Schanuel comparison makes the value independent
of choices: cancel the equal numbers of P summands in the comparison
isomorphism by Krull-Schmidt, leaving the old modules and their old
projective summands. Horseshoe presentations also induce isomorphisms
at the source and their kernel sequence lies in jE, so this assignment
is additive on exact triples. It is inverse to the two indicated
inclusions by the presentation itself.

## The obstruction to approximation descent

Suppose C is contravariantly finite in mod A. Then E is contravariantly
finite in mod D if and only if the single module M has a right
E-approximation. In particular this holds if M is in E, or if M is
projective. Here is the nontrivial implication.

Take a minimal right E-approximation U₀ → M. It is onto since E contains
the projectives. Its kernel L satisfies Ext_D^1(E,L)=0 by Wakamatsu's
lemma. For each X=(U,N,θ) in C, pull back P^h → S^h along X → S^h,
using a basis at the source. The pullback H sits in exact sequences

    0 → jM^h → H → X → 0,
    0 → jN → H → P^h → 0.

The second sequence splits. The extension class of the first lifts along
jU₀^h → jM^h because Ext_A^2(X,jL)=0: the displayed projective
presentation of X shifts this to Ext_A^1(jK,jL)=Ext_D^1(K,L)=0.
The last comparison holds since j takes D-projective resolutions to
A-projective resolutions.

The lifted extension has middle term H' in C, being an extension of
X by jU₀^h. The comparison H' → H is surjective with kernel jL^h.
Compose with H → P^h and take its kernel jN'. It is supported on D
because the composite is an isomorphism at the source, and N' is in E
because C is resolving. Comparing kernels gives

    0 → L^h → N' → N → 0.

This gives a special E-approximation of the D-component of every C-object.
For an arbitrary D-module W, approximate jW by an X in C. Every map
from jE to jW factors through X, and its first factor lands in jN.
Composing N' → N with the map N → W thus approximates W. This proves
the single-module test.

When the test holds, applying claim 22 to both categories yields

    |I_C| = |I_E| + 1,

where the notation counts isoclasses of indecomposable relative injectives.
Indeed s(A)=s(D)+1, while the two exact ranks differ by one. For an
arbitrary M the Grothendieck splitting still holds even when applicability
of claim 22 on the D side is unknown.

## Consequences for the campaign

A one-point extension by a projective module preserves PIC in the ascent
direction for every complete pair upstairs, regardless of how the pair
was obtained. More generally, a minimal counterexample over a fixed field
cannot have a source with projective radical; in a minimal counterexample
having a source with arbitrary radical, the radical must fail the
single-module approximation test for the restricted category. Here
minimality is by number of simple classes among failures over that field,
and the source has residue k. If D satisfies rank K_0(E)=s(D) for every
resolving E without an approximation hypothesis, all of its one-point
extensions satisfy PIC directly by the splitting. This applies, for
example, to any torsionless-finite D by claim 45.

Over the complex numbers a basic algebra with radical cube zero also
satisfies PIC directly by claim 46. Indeed lift vertex idempotents and
choose complements to e_w J² e_v inside e_w J e_v in each corner. Put
these complements in degree one and J² in degree two, with the vertex
algebra in degree zero. Products respect degrees since J³=0. Thus a
failure of smallest simple count can be sought among algebras of Loewy
length at least four subject to the source restriction above. This places
no restriction on the number of simples of the remaining connected core.
