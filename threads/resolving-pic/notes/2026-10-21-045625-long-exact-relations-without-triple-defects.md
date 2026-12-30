# Long exact relations can be essential for a fixed ordinary generator

Date: 2026-10-21T04:56:25+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: an elementary family over every field, using finite left modules.
No computational or literature input is needed for the construction.

## The distinction

For a finite ordinary resolution generator E in a resolving category C,
the bounded-exact-complex presentation of K_0(C) cannot in general be
replaced by relations of short exact sequences whose three terms lie in
add E. This fails even when End_A(E) has finite global dimension and E is
an ambient generator-cogenerator. In the family below every such short
exact sequence splits, whereas the full relation subgroup has rank one.

Equivalently, the quotient-simple finite-projective-dimension test can
hold while there is no nonzero quotient module of projective dimension
at most two. Thus the finite-pd Euler criterion and its restriction to
defects of short exact sequences must be distinguished.

## The algebra and generator

Fix a field k and an integer n≥3. Let A be the radical-square-zero path
algebra of the line

    1 -> 2 -> ... -> n.

We use the convention in which finite left modules are representations
of this displayed quiver; path composition is from right to left.
Write S_j for the simple at vertex j. The indecomposable projectives are

    P_j=[j,j+1] for 1≤j<n,       P_n=S_n,

where [j,j+1] has k at the indicated vertices and identity on their
connecting arrow. The indecomposable injectives are

    S_1, P_1, ..., P_(n−1).

Indeed the projective at j has basis the paths starting at j, while the
injective at j has the dual basis of paths ending at j. Both descriptions
have length at most two. Let C=mod A and take the basic object

    E=P_1⊕...⊕P_n⊕S_1.

Thus add E=add(A⊕DA), and |E|=n+1. Since ΩS_j=S_(j+1) for j<n,
while S_n is projective, pd_A S_j=n−j. Composition series and the
horseshoe construction give gl.dim A=n−1. Consequently every object of
C has an ordinary add E-resolution of length at most n−1.

## The endomorphism algebra and its sole quotient simple

The nonzero Hom spaces between distinct summands of E are precisely the
one-dimensional spaces spanned by the consecutive maps in

    P_n -> P_(n−1) -> ... -> P_1 -> S_1.                  (1)

For the maps between projectives, take the quotient onto S_j followed
by its inclusion as the radical of P_(j−1). The last map is the top
quotient P_1→S_1. To see the Hom assertion directly, a map from P_j is
determined by its value at vertex j. Only P_j and P_(j−1) have a
nonzero space there, except that S_1 is also available for j=1.
A map from S_1 to any projective is zero: its only possible component
is at vertex 1, and commutation with the first arrow forces that
component to vanish. Each summand has endomorphism ring k.

Every composition of two consecutive maps in (1) is zero, since the
first image is the radical of the intermediate projective and the
second map kills that radical. It follows that

    Γ=End_A(E)^op

is, up to reversing the displayed orientation, the radical-square-zero
line algebra on n+1 vertices. Its global dimension is n, by the same
successive-simple-syzygy argument as for A.

Let H=Hom_A(E,−), and let e select P_1,...,P_n. Then

    Σ=Γ/ΓeΓ≅k.

Denote its unique simple, considered as a Γ-module, by L. Its minimal
projective resolution is

    0 -> H(P_n) -> H(P_(n−1)) -> ... -> H(P_1)
      -> H(S_1) -> L -> 0.                               (2)

For completeness, this exactness can be seen componentwise at the
summands of E. At a projective P_j, the two nonzero adjacent Hom spaces
are both k and the indicated map between them is an isomorphism.
At S_1, only H(S_1) and L contribute, again with an isomorphism.
All the maps between the projectives in (2) are radical and all its
terms are nonzero. Hence (2) is minimal and

    pd_Γ L=n.

In particular every quotient simple has finite projective dimension,
but every nonzero finite Σ-module has projective dimension exactly n,
because it is a nonzero finite direct sum of copies of L.

## All short exact sequences inside add E split

Suppose

    0 -> X -> Y -> Z -> 0

is an ambient short exact sequence with X,Y,Z∈add E. Its defect

    F=coker(H(Y)→H(Z))

has a projective resolution

    0 -> H(X) -> H(Y) -> H(Z) -> F -> 0,

so pd_Γ F≤2. Restriction to e is exact on the original sequence, since
e represents ambient projectives. Thus eF=0 and F is a Σ-module.
As n≥3, the preceding calculation forces F=0. Surjectivity of
Hom_A(E,Y)→Hom_A(E,Z) then implies surjectivity of
Hom_A(Z,Y)→Hom_A(Z,Z), because Z∈add E. The identity of Z lifts,
so the short exact sequence splits.

Consequently every relation supplied by an exact triple in add E is
zero in its split Grothendieck group. There are no nonzero pd≤2
Σ-modules from which such a relation could be obtained.

## A nonzero longer relation

On the other hand, (1) extends to the ambient exact sequence

    0 -> P_n -> P_(n−1) -> ... -> P_1 -> S_1 -> 0.         (3)

At an interior term P_j, the incoming image and outgoing kernel are both
S_(j+1), with the corresponding endpoint assertions immediate.
Its Euler vector, with the sign chosen
to agree with (2), is

    v=[S_1]−[P_1]+[P_2]−...+(-1)^n[P_n].

This is a nonzero primitive element of K_0^split(add E)≅Z^(n+1).
The ambient Grothendieck group is Z^n on the simple classes. Moreover
[P_j]=[S_j]+[S_(j+1)] for j<n and [P_n]=[S_n], so the projective
classes themselves are an integral basis. Thus the map from the split
group on E to K_0(C) is surjective with kernel exactly Zv.

The longer exact complex (3) therefore supplies the entire relation
subgroup, while all short exact sequences inside add E supply zero.
For n=3 this is already the four-term sequence

    0 -> S_3 -> P_2 -> P_1 -> S_1 -> 0.

## Canonical implications

The general ordinary-resolution presentation needs bounded exact
complexes. Its reduction to short exact triples under finite syzygy
type uses additional hypotheses and does not extend to an arbitrary
fixed ordinary generator. Likewise, finite projective dimension of all
quotient simples does not imply that pd≤2 quotient modules supply
enough Euler relations for this same generator.

This does not refute a finite-enlargement theorem: for instance, adjoining
the missing simple modules makes the constituent short exact sequences
of (3) available. It also does not refute PIC, which holds here with
p=i=n. The construction separates proposed tests for a chosen E; it
does not decide whether every complete resolving category admits a
finite enlargement satisfying one of those tests.
