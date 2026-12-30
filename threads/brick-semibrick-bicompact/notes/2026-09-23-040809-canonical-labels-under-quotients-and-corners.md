# Canonical labels under quotients and corners

Date: 2026-09-23T04:08:09+09:00
Agent: /root
Status: proved/agent

## Statements

Let A be a finite-dimensional algebra over any field. The canonical lower
and upper labels of a torsion class T are denoted D(T) and U(T).

1. If I is an ideal, every member of D(T) annihilated by I remains a
   lower canonical label of T intersect mod(A/I). The same assertion
   holds for upper labels. No compactness assumption is needed for this
   label assertion. Bicompactness of the restricted class follows from
   Claim 82 when T is bicompact.
2. Suppose A is basic, e is a sum of primitive idempotents, C=eAe, and
   T is a bicompact torsion class of mod C. Let E be restriction to C,
   L and R its left and right adjoints, and c=image(L -> R) the
   intermediate extension. For the bicompact class T~=E^{-1}(T),

       D(T~) = c(D(T)) union S_K,
       U(T~) = R(U(T)),                                    (1)

   where S_K consists of the ordinary A-simples killed by e. The dual
   lift, defined by taking E^{-1} of the torsion-free half, has upper
   labels c(U(T)) union S_K and lower labels L(D(T)).

Consequently, nonexistence of a bicompact completion for a particular
brick can be transported through suitable quotients and corners. In
particular, the homogeneous augmentation obstruction in Claim 115
persists in every corner retaining both endpoint vertices of its
Beilinson algebra. It also persists for every algebra surjecting onto
such a corner, for the brick inflated from that corner.

These results exclude the quadratic presentation of the cubic Sklyanin
input described below. They do not resolve Asai's conjecture for that
algebra or at full scope.

## Quotients retain surviving labels

Write F=T^perp. A lower canonical label B is a minimal coextending
module for F. The conditions are:

- every proper submodule of B is in F;
- in every nonsplit sequence 0 -> F_0 -> X -> B -> 0 with F_0 in F,
  the middle term X is in F;
- Hom(B,F)=0.

These are the defining conditions in Barnard--Hanson, *Pairwise
compatibility for 2-simple minded collections*, arXiv:2010.08645v3,
`final_version.tex`, lines 479--485. Their interpretation as lower
labels is at lines 510--512. This exact source was checked directly.

Assume IB=0 and set T_0=T intersect mod(A/I), F_0=F intersect mod(A/I).
The torsion sequence of an A/I-module remains in mod(A/I), so these
are a torsion pair. Proper submodules of B are still A/I-modules and
belong to F_0. A nonsplit sequence in mod(A/I) is nonsplit in mod A:
the inclusion is full, so a splitting in either category is a splitting
in the other. The second condition above therefore puts its middle term
in F_0. The Hom condition also restricts. Thus B is a minimal
coextending module for F_0 and is a lower label of T_0. Duality gives
the upper-label statement.

For clarity, a quotient's module category need not be extension-closed
in mod A. The argument only applies the original condition to those
extensions whose middle terms already are A/I-modules. No assertion
of extension-closedness is used.

## Exact canonical boundaries for the corner lift

Use left modules here, so

    E(X)=eX,  L(Y)=Ae tensor_C Y,  R(Y)=Hom_C(eA,Y).

The [corner transport theorem](2026-09-22-223901-idempotent-corners-and-wide-approximation.md)
proves that T~=E^{-1}(T) is bicompact, with

    T~ = T_A(L(D) direct-sum A/AeA),
    F~ = F_A(R(U)),                                        (2)

where D and U denote the direct sums of the finite canonical semibricks
of the original pair. Both adjoints are fully faithful. In particular
R(U(T)) is a semibrick, and the second equality in (2) identifies it
with the canonical upper semibrick of T~.

For the lower boundary set W=Filt_C(D(T)). The same corner theorem
identifies the simple objects of E^{-1}(W) as

    c(D(T)) union S_K.                                     (3)

This is a finite semibrick. Its torsion closure is exactly T~. One
inclusion follows from E^{-1}(W) subset E^{-1}(T)=T~. For the other,
E^{-1}(W) contains L(D) and A/AeA, since their restrictions are D
and zero respectively. Equation (2) gives the reverse inclusion of
torsion closures. A finite semibrick generating a torsion class is its
canonical lower semibrick, by the finite-semibrick correspondence used
in Claim 4. Thus (3) is D(T~), proving (1).

The dual statement follows by applying this argument to the opposite
algebras and the dual torsion pair. Notice the asymmetry in (1): the
upper boundary uses the right adjoint R, whereas the lower boundary
uses c together with the deleted ordinary simples. Intermediate
extension is not assumed exact, and it is not substituted for R in (2).

## Endpoint corners of a Beilinson algebra

Let k be algebraically closed, let S be connected graded and generated
by its finite-dimensional S_1, and suppose S has a finite homogeneous
presentation with relations of degrees at most N, where N>=2. Put
R=S[e], with e central of degree one, and let A_N be its Beilinson
algebra on vertices 0,...,N. Thus the path space from i to j is
R_(j-i), for i<=j. Let B_N be its thin augmentation brick, with the
e-arrows acting as identities and all S_1-arrows acting as zero.

Choose a vertex idempotent f containing both vertices 0 and N, put
C=f A_N f, and let B_C=f B_N (or B_N f for right modules). Then

    c(B_C)=B_N.                                            (4)

Indeed, every nonzero quotient of B_N has a nonzero component at
vertex 0, and every nonzero submodule has a nonzero component at
vertex N. This follows immediately from its identity e-chain.
Consequently B_N has neither a nonzero submodule nor a nonzero
quotient killed by f. These two properties characterize the image of
intermediate extension, and prove (4).

If B_C were a lower label of a bicompact torsion class of C, (1) and
(4) would make B_N a lower label of a bicompact class of A_N. For an
upper label use the dual lift instead. Hence Claim 115's necessary
matrix identities transfer without any change to S: for some b>=1,

    L^(br)=0 for every r>=1 and every L in M_r(S_1).         (5)

All consequences of that claim, including its stable-nil consequence,
apply. In particular a nonnilpotent product in S_1, an infinite
one-sided noetherian quotient, or any of its other listed obstructions
excludes B_C on either boundary.

Finally, if A' surjects onto C and B' is B_C inflated along that
surjection, a hypothetical bicompact completion of B' restricts to a
bicompact completion retaining B_C, by the quotient result. Thus the
same exclusion applies to B'. This conclusion concerns a specified
label, not all bicompact torsion classes of A' or C.

## A quadratic encoding is excluded by an endpoint corner

Work in characteristic zero with the [checked cubic Sklyanin algebra](2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md)

    S=k<x,y>/(y^2 x+x y^2+3yxy+2x^3,
               x^2 y+y x^2+3xyx+2y^3).

It is a noetherian domain, and its nonzero x is not nilpotent. Introduce
four auxiliary generators u,v,w,z with

    u=x^2, v=y^2, w=xy, z=yx.

The two cubic relations become

    vx+xv+3yw+2xu=0,
    uy+yu+3xz+2yv=0.                                       (6)

Together with the four definitions, these give a quadratic-linear
presentation of exactly S, by eliminating the auxiliary generators.

Now define A' on three vertices with arrows e,x,y,u,v,w,z at each of
the two successive steps. Subscripts specify the step. Use traversal-
order products and impose

    e_1 a_2-a_1 e_2=0                 (a=x,y,u,v,w,z),
    u_1 e_2-x_1 x_2=0, v_1 e_2-y_1 y_2=0,
    w_1 e_2-x_1 y_2=0, z_1 e_2-y_1 x_2=0,
    v_1 x_2+x_1 v_2+3y_1 w_2+2x_1 u_2=0,
    u_1 y_2+y_1 u_2+3x_1 z_2+2y_1 v_2=0.                 (7)

These twelve length-two relations are independent: first pivot on the
six e_1 a_2 terms, then on u_1 e_2,v_1 e_2,w_1 e_2,z_1 e_2,
and finally on v_1 x_2,u_1 y_2. There are no longer paths. Hence
dim A'=3+14+49-12=54. Let B' have dimension (1,1,1), with identity
e-arrows and zero other arrows. On the chart where both e-arrows
are invertible, normalization to identity identifies A'-modules with
finite-dimensional S-modules using the displayed presentation.

Take the Beilinson algebra A_4 of R=S[e] on five vertices, and its
corner C on vertices 0,2,4. There is a surjection A' -> C given at
each successive step by

    e |-> e^2,  x |-> xe,  y |-> ye,
    u |-> x^2,  v |-> y^2,  w |-> xy,  z |-> yx.            (8)

The seven images form a basis of R_2: S has no quadratic relations.
The multiplication map R_2 tensor R_2 -> R_4 is surjective because
R is generated in degree one. Thus (8) generates every corner path
space. The six commutation relations and four defining relations in
(7) vanish in R. The last two map to e times the defining cubic
relations of S, so they vanish too. This proves the surjection directly.
The Hilbert series of the checked S gives dim R_4=22, hence dim C=39;
this dimension is explanatory, not needed for the transport argument.

The augmentation brick of C inflates to B'. If B' were on either
canonical boundary of a bicompact pair, quotient restriction and the
endpoint-corner lift would put B_4 on such a boundary. Claim 115
would make x nilpotent, a contradiction. Therefore no such completion
exists, for any choice or dimensions of the additional labels.

The quadratic presentation retains its infinite augmentation extension
category, but it does not evade the canonical-boundary obstruction.
The proof does not use the exploratory QPA translate calculations,
which failed for this presentation and gave no translate evidence.

## Canonical implications

Strengthen Claim 82 with survival of annihilated canonical labels,
Claim 129 with the exact boundary formulas, and Claim 115 with
endpoint corners and algebras surjecting onto them. These are reusable
transport statements; the 54-dimensional example is an application
in this note rather than a new catalog entry.

Delayed-relation encodings which surject onto the original homogeneous
Beilinson algebra while retaining the augmentation brick are excluded
by the quotient argument as well. Neither this observation nor the
quadratic example excludes arbitrary other finite-dimensional
encodings or other canonical labels. All eight full campaign targets
remain unresolved.
