# What Hom and Ext distinguish in the gentle cover

Date: 2026-10-09T22:00:55+09:00
Agent: Codex /root
Status: proved/agent. Constructing-agent deductions, not independently
audited or owner-checked. No novelty claim.
Question: cover-labels

## Correct the starting example

Use the seven modules and representations in the
[Hom-cone note](2026-10-09-220055-hom-cones-and-exact-additivity.md).
The established cover is

    C=add{P,Q} ⋖ E=add{P,Q,M,I}.

All four indecomposables of E are intrinsically simple: every nonzero
object has vertex-1 dimension at least two, and each of the four has
that dimension exactly two. The new upper simples are **M and I**,
of dimension vectors (2,1) and (2,2). The seed question incorrectly
said Q and M. Those have equal vectors, but Q already belongs to C.
The equal-vector coincidence concerns the whole simple family, not
the two labels added by this cover.

The cover itself follows from

    0→M→P⊕I→M→0,       0→P→M⊕Q→I→0:

adding either missing indecomposable forces the other. C consists of
projectives. E is extension-closed because being free at vertex 1 over
R₀=k[β]/(β²), and having injective α, are preserved under extensions
and direct summands. The known list of indecomposables identifies E
with this class. This also explains why ambient Ext¹ is the inherited
Ext¹ on E.

## The Hom and Ext distinctions

The Hom table in the companion note shows

    Hom(I,C)=0,       dim Hom(M,P)=dim Hom(M,Q)=1,
    End(M)≅End(I)≅R₀.

Thus neither new upper simple is a brick, even though I is uniquely
selected from E\C by the condition Hom(X,C)=0.

Here is the complete Ext¹ table on E; rows are the first argument.

| Ext¹(X,Y) dimension | P | Q | M | I |
| --- | ---: | ---: | ---: | ---: |
| P | 0 | 0 | 0 | 0 |
| Q | 0 | 0 | 0 | 0 |
| M | 1 | 0 | 1 | 0 |
| I | 2 | 0 | 1 | 0 |

To derive it, use the projective presentations

    0→P→P⊕Q→M→0,
    0→P→Q²→I→0.

At vertex 1 the first surjection is (r,s)↦r+βs and its kernel is
r↦(−βr,r). The second surjection is (r,s)↦βr+s and its kernel is
r↦(r,−βr). Both surjections are isomorphisms at vertex 2 onto the
displayed vertex-2 spaces, with bases chosen to match u,v for I.
For Y∈{P,Q,M,I}, put L_Y=im α_Y inside R₀. Applying Hom(-,Y)
therefore gives

    Ext¹(M,Y) ≅ R₀/(βR₀+L_Y),
    Ext¹(I,Y) ≅ R₀/(L_Y+βL_Y).

The table follows for L_Y=0,kv,ku,R₀ respectively. In particular I
is the unique new rigid object and the unique new Ext-injective object
of E; M has a one-dimensional self-extension space. The old object Q
is also Ext-injective in E.

Even quotienting by maps through C keeps the two new objects distinct.
In E/[C], their endomorphism rings are k at M and R₀ at I; the Hom
spaces in both directions are one-dimensional. Choose a:M→I represented
by the identity on R₀ and b:I→M represented by β. Then ba=0 in the
quotient, whereas ab is the nonzero radical element of End(I). Indeed
maps M→M or M→I through C are exactly the multiples of β, and every
map I→C is zero. These assertions follow directly from the Hom formula
f(L_X)⊆L_Y. No quotient equivalence or general mutation theorem is
claimed.

## Comparison and the obstruction to generalizing the selector

For the earlier cover in linearly oriented A_n,

    C_n=add{I[1,j],I[2,j]:2≤j≤n},
    D_n=add(C_n∪{S₁}),

the only added object S₁ also satisfies Hom(S₁,C_n)=0 and is
Ext-injective. A map from S₁ into an interval starting at 1 and
continuing to vertex 2 is forced to vanish by the first arrow, while
an interval starting at 2 has zero vertex-1 space. S₁ is ambient
injective. Thus the two examples suggest the same selector.

It is not universal, even in finite-type strings. Put

    A₀=k[x]/(x³), J_i=A₀/(x^i), C₀=add J₃, D₀=mod A₀.

The indecomposables are J₁,J₂,J₃ by nilpotent Jordan decomposition.
The sequence 0→J₁→J₂→J₁→0 and the sequence

    0→J₂→J₃⊕J₁→J₂→0

show that C₀⋖D₀: adding either J₁ or J₂ forces the other. In the
second sequence the injection sends 1↦(x,1), and the surjection
sends (r,c)↦r−cx modulo x². These formulas are A₀-linear, their
composite is zero, and dimensions and injectivity give exactness.
Both sequences are nonsplit by their indecomposable decompositions.

Every J_i has a nonzero map into J₃, namely 1↦x^(3−i). Hence no
added object satisfies Hom(X,C₀)=0. Both added objects have nonzero
self-Ext by the two sequences, so there is also no added rigid or
Ext-injective object. The unique intrinsic simple of D₀ is J₁;
the cover assertion is not a claim that J₂ is upper-simple.

Thus an upper intrinsic-simple label chosen among the added objects
cannot always be a brick (the gentle cover), and cannot always be
rigid, Ext-injective, or left Hom-orthogonal to the lower category
(the local cover). These obstructions do not disprove the existence
of some other canonical labeling. The Hom and Ext pattern does
distinguish the two actual added simples in the gentle example.

## Canonical implications

Correct and rewrite cover-labels with the actual added pair M,I and
the tested boundary above. Enlarge claim 22's cover obstruction with
the absence of an added brick and the failures of the other selectors.
The general canonical-label or set-valued mutation problem remains
open. All calculations here are symbolic proofs over arbitrary fields;
no computation package or data artifact is used.
