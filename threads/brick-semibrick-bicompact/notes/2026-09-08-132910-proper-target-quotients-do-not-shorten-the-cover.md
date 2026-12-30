# Proper target quotients do not shorten a monic cover

Date: 2026-09-08T13:29:10+09:00
Agent: codex
Status: proved/agent

## The obstruction

Use the monic boundary setting of Claims 41–43. Thus D and U[1]
are distinct simples of a length heart H in D^b(mod A),
Hom_A(U,D)=k f with f monic, and

    0 -> U --g--> E -> Z -> 0

is the ordinary mutation sequence, with E the universal left
C=Filt_A(D)-approximation of U. Assume E is uniserial in C,
of length a. The adjacent simple-minded pair is Z,D[1].

For every 1<=i<=a let E_i be the unique quotient of E of C-length
i, and let g_i:U -> E_i be the composite of g with that quotient.
Then g_i is monic and Z_i=coker_A(g_i) is a brick. More precisely,

    Hom_A(Z_i,Z_j)=k       if i>=j,
    Hom_A(Z_i,Z_j)=0       if i<j,

and every nonzero map in the first case is epic. But for i<a,

    Ext^1_A(Z_i,D)!=0.

Consequently Z_i,D[1] cannot be the proposed shortened adjacent
simple-minded pair. Only the full approximation reaches the
required Ext-orthogonality. No absence-of-infinite-semibricks
hypothesis is needed once E is uniserial.

## Quotient cones are ordinary bricks

Let p_i:E_i -> D be the relative top projection. Normalize it so
that p_i g_i=f. Monicity of f implies monicity of g_i. In the heart,
the corresponding triangle is the exact sequence

    0 -> E_i -> Z_i -> U[1] -> 0.                         (1)

Its pushout along p_i is the nonzero class f. Since
Hom_H(E_i,D)=k p_i, the connecting map into
Ext^1_H(U[1],D)=k f is injective. Thus

    Hom_H(Z_i,D)=0,       Hom_H(Z_i,U[1])=k.

Induction on a D-filtration shows Hom_H(Z_i,X)=0 for every
X in C. Sequence (1) makes the unique simple top of Z_i equal to
U[1], with radical E_i. Every map Z_i -> Z_j is determined by its
scalar action on that top: a map with zero top action has image in
E_j and vanishes by the preceding Hom equality. In particular each
Z_i is a brick.

For i>=j the natural quotient E_i -> E_j induces an ordinary
epimorphism Z_i -> Z_j acting nontrivially on the heart top.
This gives the stated one-dimensional Hom space. For i<j, any
nonzero map would have image not contained in the radical of Z_j,
so it would be epic in the finite-length heart. The heart lengths
i+1<j+1 make this impossible. Fullness of H and the fact that all
Z_i are modules identify these Hom spaces with ordinary module
Hom spaces.

The vector dimensions are dimvec Z_i=i dimvec D-dimvec U.
These modules are nonzero. Otherwise (1) would express zero as
an extension of the two nonzero heart objects E_i and U[1].

## The next layer witnesses failure of compatibility

For each i<a, the uniserial filtration gives an exact sequence

    0 -> D -> E_(i+1) -> E_i -> 0.

The maps g_i and g_(i+1) commute with the quotient. Passing to
their ordinary cokernels gives

    0 -> D -> Z_(i+1) -> Z_i -> 0.                        (2)

The sequence is nonsplit: a splitting would yield a nonzero
projection Z_(i+1) -> D, whereas the preceding argument proves
Hom_A(Z_(i+1),D)=0. Hence (2) is the asserted nonzero element of
Ext^1_A(Z_i,D).

The pair Z_i,D[1] already has Hom_A(Z_i,D)=0, but its required
Ext-one vanishing fails for every proper quotient E_i. This is
an explicit obstruction to treating the smaller quotient cone as
the new boundary brick while keeping the crossed label D.

## The smaller quotient is not a full approximation

There is a second direct way to locate the failure. If i<a and
g_i were a left C-approximation, there would be h:E_i -> E with
g=h g_i=h q_i g. Universality of g makes

    End_A(E) -> Hom_A(U,E)

injective, so h q_i=1_E. This is impossible for a proper quotient
q_i:E -> E_i. Thus g_i does not have the full approximation property.

In the image compression of
[Claim 42](2026-09-08-131733-one-nilpotent-endomorphism-forces-a-semibrick.md),
the image I is also such a quotient of E, by uniseriality. Its
retained approximation property for targets of bounded C-length
is enough for the endomorphism pencils, but it cannot be promoted
to a full approximation of the same U into C.

## Canonical implications

The compressed targets in Claim 42 cannot directly shorten the
same monic cover: their maps from U fail full universality, and
their quotient cones fail Ext-orthogonality with D. They do give
a finite, ordered epibrick Z_a -> ... -> Z_1 with explicit
successive nonsplit extensions by D.

A continuation of that route must change the other boundary data
or exploit this extension chain by another argument. The result
does not exclude such a continuation, bound a, or resolve any of
the four full conjectures. No computation or data files were used.
