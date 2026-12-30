# Upper Sklyanin labels also have both homological dimensions two

Date: 2026-09-08T18:25:34+09:00
Agent: codex
Status: proved/agent

## Result

Use the algebra A and brick B of Claim 108. If a bicompact torsion
class T has B as a canonical lower label, every canonical upper
label U satisfies

    pd_A U = id_A U = 2,
    dim U_1 >= 2,       dim U_3 >= 2.                 (1)

Together with Claim 113's
[lower-label proof](2026-09-08-174134-sklyanin-bicompact-labels-have-both-homological-dimensions-two.md),
this puts both canonical boundaries in the same homological range.
Every label other than B is sincere, has nonsimple top and socle,
has a noninjective first four-arrow row, and has a nonsurjective
last four-arrow column. The Hom conditions on the two boundaries
remain different: another lower label is Hom-orthogonal to B in
both directions, whereas an upper label satisfies

    Hom_A(B,U)=Ext^1_A(B,U)=0.                        (2)

Maps from an upper label onto B are allowed. Every nonzero such
map is epic. If h=dim Hom_A(U,B), their evaluation U->B^h is
epic when h>0, and

    3h <= dim Ext^2_A(B,U).

The proof below uses no computation. It restricts this Sklyanin
completion problem and does not resolve a full campaign target.

## The complex at B and an Euler bound

Write dim U=(u,v,w), let X_x,X_y,X_z be its first non-e arrows,
and let Y_x,Y_y,Y_z be its second non-e arrows. The resolution of
B used in Claim 108 gives the Hom complex

    U_1 --X--> U_2^3 --M(Y)--> U_3^3,

where

               [ c Y_x   b Y_z   a Y_y ]
    M(Y) =     [ a Y_z   c Y_y   b Y_x ]
               [ b Y_y   a Y_x   c Y_z ]

By (2), X is injective and its image is the kernel of M(Y). Put

    e = dim Ext^2_A(B,U) = u-3v+3w,
    h = dim Hom_A(U,B).

The direct Hom identity at B says

    h = dim coker[Y_x,Y_y,Y_z].

Let L be the sum of the images of the three Y-arrows in U_3.
Each component of M(Y) has image in L. Its cokernel therefore
surjects onto (U_3/L)^3, giving

    e >= 3h.                                        (3)

This bound does not require openness or a homological-dimension
assumption beyond the displayed complex.

Recall the Euler form and the open-brick inequality:

    <a,b>=sum_i a_i b_i-4a_1 b_2-4a_2 b_3+6a_1 b_3,
    q_A(u,v,w)=u^2+v^2+w^2-4uv-4vw+6uw,
    q_A(dim M)>=1 for an open brick M.               (4)

The last assertion follows from the six-relation component-dimension
estimate, as proved in claims 112--113. Claim 100 makes it applicable
to U and to all neighboring canonical labels used below.

If either pd_A U<=1 or id_A U<=1, Ext^2_A(U,U)=0. The Euler
identity, brickness and (4) then force

    q_A(u,v,w)=1,       Ext^1_A(U,U)=0.               (5)

In particular U is rigid and Filt(U)=add(U) is functorially finite.

## Injective dimension one is already impossible numerically

Suppose id_A U<=1. Then e=Ext^2_A(B,U)=0, so
v=u/3+w. But

    q_A(u,u/3+w,w)=-2(w-u/3)^2<=0,

contradicting (5). Thus every upper label has injective dimension
two.

## Projective dimension one contradicts a neighboring open orbit

Suppose pd_A U<=1, and put t=dim Ext^1_A(U,B). Equations (3)
and (5) will make the upward cover at U impossible.

First set

    g=<dim U,dim B>=3u-3v+w.

We claim g>0. Indeed, e>=0 puts v<=u/3+w, and the quadratic
q_A(u,z,w) in z has nonpositive values at both

    z=u/3+w       and       z=u+w/3.

Its value at z=v is 1. Because v is no larger than the first
of those interior points, it is the smaller root of q_A(u,z,w)=1
and is strictly below both displayed points. In particular
v<u+w/3, proving g>0.

Projective dimension at most one and the Euler identity now give

    h-t=g>0.

Consequently h>0, and (3) implies

    e-t >= 3h-t = 3g+2t > 0.                        (6)

Choose a basis of Hom_A(U,B) and form its evaluation

    f: U^h -> B.                                    (7)

We spell out why its cone is a module or a shifted module in
this case. A nonzero map between an upper and a lower canonical
label is monic or epic, by Claim 4. The only nonzero proper
submodules of B are S_3 and the module R of dimension (0,1,1)
with e_2=1 and all non-e arrows zero. The latter has q_A=-2,
so it is not an open brick and cannot be U. Hence if any nonzero
map U->B is monic, U=S_3, h=1 and (7) is monic. In every other
case all nonzero maps U->B are epic, so (7) is epic.

Since U is rigid, Claim 93 transfers bicompactness to the upper
cover at U. The dual universal-extension construction in that
claim identifies the neighboring simple associated with B[-1].
In the old heart T^perp*T[-1], it is the coextension in the
triangle

    B[-1] -> E -> U^h --f--> B.

Thus if f is epic, ker(f) is an upper canonical label of the
neighboring class. If f is monic, coker(f) is a lower canonical
label there. The cone is nonzero: otherwise U^h would be
isomorphic to B, which is impossible for opposite boundaries of
a torsion pair. These neighboring labels must have open orbits.

Let d=dim U and b=dim B. The dimension vector of the new label
is either h d-b or b-h d. In both cases its quadratic value is

    q_A(h d-b)
      = h^2 q_A(d)+q_A(b)-h(<b,d>+<d,b>)
      = h^2+1-h(e+h-t)
      = 1+h(t-e) < 1,                               (8)

by (6). This contradicts (4). Projective dimension at most one
is impossible, proving the homological part of (1).

The monic special case U=S_3 illustrates the calculation: the
new lower label would be B/S_3 of dimension (1,1,0), with
quadratic value -2. The general argument also excludes projective
upper candidates mapping epimorphically onto B.

## Neither endpoint can be one-dimensional

Both endpoints are nonzero. A module supported on vertices 2,3
has projective dimension at most one, and one supported on 1,2
has injective dimension at most one.

We use a slightly stronger form of the endpoint observation in
the lower-label note:

    M an open brick, Hom(B,M)=0, dim M_1=1
      implies pd_A M<=1.                             (9)

To check it, the submodule G(M) generated by vertex 1 has an
open orbit. This is the block-matrix deformation argument in
that note; it does not need Hom(M,B)=0. Since G(M) has simple
top, Claim 112 gives G(M)=S_1,Q_12,P_1 or B. The cases S_1
and B contradict Hom(B,M)=0. In either of the other two cases
the four first arrows of G(M), and hence of M, are independent.
Its first four-arrow row is injective. The corner-adjoint
argument of Claim 113 then gives pd_A M<=1. Duality gives

    M an open brick, Hom(M,B)=0, dim M_3=1
      implies id_A M<=1.                             (10)

Applying (9) and (2) to U rules out u=1.

Suppose w=1. If h=0, (10) contradicts id_A U=2. If h>0, the
identity h=dim coker[Y_x,Y_y,Y_z] forces h=1 and all three
Y-arrows to vanish. Then M(Y)=0, and exactness in (2) makes

    (X_x,X_y,X_z):U_1 -> U_2^3

an isomorphism. Each X_i is therefore surjective. The commutation
relations e_2 X_i=Y_i e_1=0 force e_2=0 as well. All second
arrows vanish, so the nonzero vertex-3 space splits off as S_3.
Brickness would force U=S_3, already excluded. This proves w>=2
and finishes (1).

All nonzero maps U->B are now epic by the same monic-or-epic
alternative: U cannot be a proper submodule of the three-dimensional
B. If h>0, the map U->B^h obtained by collecting a basis of Hom(U,B)
is also epic. At each vertex, any nonzero linear combination of
its rows is the component of a nonzero epimorphism U->B, hence is
nonzero. Its h rows are therefore linearly independent at every
vertex. This proves the evaluation assertion stated at the start.

## A structural choice for the remaining sincere bricks

Every sincere brick M in this three-vertex algebra is generated
at vertex 1 or cogenerated at vertex 3. Here cogenerated at
vertex 3 means that its socle consists entirely of copies of S_3.

For a brick other than a vertex simple, the same vertex simple
cannot occur in both top and socle: a nonzero composite
M->S_i->M would be a noninvertible endomorphism. For a sincere
M, S_1 occurs in its top and S_3 in its socle. Consequently S_1
does not occur in its socle and S_3 does not occur in its top.
If S_2 does not occur in the top, M is generated at vertex 1.
If S_2 does occur there, it does not occur in the socle, so the
socle consists entirely of S_3 and M is cogenerated at vertex 3.

For a canonical label covered by (1) or Claim 113, generation at
vertex 1 makes the first four-arrow row surjective with a nonzero
kernel. Cogeneration at vertex 3 makes the last four-arrow column
injective with a nonzero cokernel. These alternatives need not
be disjoint.

## Canonical implications

Both boundaries of a proposed bicompact completion retaining B
must now consist of modules of projective and injective dimension
two. Except for B itself, both endpoint spaces have dimension at
least two. This excludes all nonsincere upper labels and both
homological-dimension-one cases without imposing any restriction
on the number or nature of the other labels.

A next complete exclusion for this model could come from classifying
the open bricks in B^{perp_0,perp_1}, meaning the modules satisfying
(2), or from excluding all remaining lower semibricks. Neither has
been done. No full campaign conjecture is resolved, and no data
files were produced.
