# The discrepancy at a finite cut of the Auslander–Reiten quiver

Date: 2026-12-27T13:49:48+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let C be a contravariantly finite resolving subcategory of finite
modules over an Artin algebra A. Use the [numerical adjunction](2026-12-27-134948-an-integral-numerical-adjunction-on-finite-modules.md)
and write P for the list of indecomposable projectives, I for the
list of relative injectives. Let p,i be their sizes. All matrices
below are indexed by indecomposable types, and H(X,Y) is the base
length of Hom(X,Y). Write d_X for the base length of the residue
division ring of an indecomposable X.

We give a sufficient condition for counting using the quiver of
C and certain Hom lengths along that quiver. The result concerns
arbitrary Artin algebras, without a splitness hypothesis.

## A locally finite matrix

There is a matrix D on C with finite support in every row and
column, specified except in the finite rectangle I×P by either of
the following rules.

* At a nonprojective Y, column Y is the vector

      ([Y] − [B] + [τY])/d_Y

  of the relative almost split sequence τY→B→Y, in split classes.
* At a noninjective X, row X is the transpose of

      ([X] − [B] + [τ⁻¹X])/d_X

  for the relative almost split sequence X→B→τ⁻¹X.

Outside I×P these prescriptions agree where they overlap. One can
put any values in the rectangle for the result below.

Here is a proof including the choice in the rectangle which we
will use for computation. Start on the entire module category.
Let Q be the corresponding matrix of ordinary almost split sequences,
using for a projective column the vector

    ([P_a] − [rad P_a])/d_{P_a}.

Use ambient Hom lengths in the rest of this paragraph. The formula
for the cokernel of the right almost split map gives H Q=1. Dually
a row prescription gives Q' H=1, using for an injective row the
analogous quotient by the socle. Q has finite columns, Q' has finite
rows, so Q'=Q'HQ=Q. In particular both are locally finite.

Now form F Q with F from the numerical adjunction acting by the
column multiplicities of its values. It has finite columns and
H(F Q)=Wᵗ. Thus F Q=Q Wᵗ by Q H=1, and F Q has finite rows as
well. Each multiplication here involves only finite sums, since
F,W have finite columns and Q has finite rows and columns.
The matrix is supported on C×C, by the values of F,W. Call its
restriction D. Restricting also H to C×C, we have

    D H = F|C,          H D = (W|C)ᵗ.                           (1)

For a nonprojective Y∈C, lift the ambient almost split sequence by
the special presentations at the ends as in the numerical adjunction.
The resulting C-conflation has split Euler vector d_Y times column Y
of D. Its defect vanishes at every indecomposable of C except Y,
where its value has length d_Y. This follows by comparing the Hom
sequences from any U∈C and using exactness of Hom(U,G(−)) along the
lifted sequence. The defect is therefore the simple at Y. Thus its
Euler vector is precisely that of the relative almost split sequence,
by computing in mod C with either length-two projective resolution
of the simple and using the independence of projective Euler vectors.

For a noninjective X the relative source prescription gives a row
whose product against H is the unit row at X, as does (1). The
difference is supported on P. To see the prescribed row agrees
also there, one can instead work against **all ambient columns**.
For the relative source prescription the product against the ambient
column at M computes

    [h(X,M) − h(B,M) + h(τ⁻¹X,M)] / d_X.

It is unchanged upon replacing M by F(M), since Hom(−,G(M)) is
exact on C and Hom(U,F(M))→Hom(U,M) is onto for every U∈C.
With this replacement the displayed value is precisely the
multiplicity of X in F(M). This equals the product with the row
of F Q by Q H=1. The ambient rows are independent since H Q=1.
This establishes both rules.

## The cut formula

For every finite set S of vertices containing I and P,

    (p−i)/2 = Σ_{X∈S, Y∉S} ( D(X,Y) H(Y,X) − D(Y,X) H(X,Y) ).   (2)

Indeed the right side is the sum of diagonal entries of D H − H D
on S, because terms internal to S cancel. By (1) the diagonal
vanishes elsewhere. Its total equals tr F−tr W=(p−i)/2, using
the finite corrections in the numerical adjunction. No trace of
either infinite identity matrix is being taken. The finite rectangle
does not affect (2).

For distinct vertices, a nonzero term D(X,Y)H(Y,X) crossing
the cut requires one of the following.

* There is an irreducible X→Y and a nonzero map Y→X.
* There is a relative almost split sequence X→B→Y and a nonzero
  map Y→X.

Call the undirected graph retaining just such pairs G. It is
locally finite by almost split maps in both directions. Thus if
the components of G meeting I or P are finite, then p=i by taking
their union in (2). This only tests backwards Hom spaces on certain
edges, and does not require finite type or directedness of C.

There is a directed variant. Put

    J(X,Y)=D(X,Y)H(Y,X)−D(Y,X)H(X,Y)

for distinct vertices, choosing for instance zero in the rectangle.
Orient each pair with positive J(X,Y) from X to Y. If p>i there
is an infinite simple directed path starting at the boundary
P∪I. Indeed if the reachable set were finite its outgoing sum in
(2) would be nonpositive. Apply finite branching to the tree of
simple paths. For i>p the analogous statement holds with all
directions reversed.

## Removing sums of products of length functions

In the preceding argument one can replace H by

    H'(Y,X) = H(Y,X) − Σ_l a_l(Y)b_l(X)

for any finite list where a_l is a rational linear combination of
length functions of finitely presented contravariant functors on C,
and b_l is such a combination for covariant functors. Enlarge the
finite boundary to contain the supports of D a_l and b_lᵗ D, which
are finite as proved below. The same graph criteria apply with this
new boundary and H' for the weights. For the undirected graph retain
pairs with nonzero H' instead of nonzero reverse Hom.

Indeed it suffices to treat a(Y)=h(Y,L), b(X)=h(M,X) with arbitrary
ambient L,M. Every contravariant presentation extends to the ambient
category by taking the same cokernel presentation, and that cokernel
has a length-two representable resolution using the ordinary kernel
of the presenting map. This expresses each length function as a
finite combination of the stated ones. Use ordinary cokernels in
the other variance. For these a,b one has D a=[F(L)] and
bᵗ D=[W(M)]ᵗ by the ambient construction, proving finite support.
The correction to (2) is precisely

    bᵗ (D a) − (bᵗ D) a = h(M,F(L)) − h(W(M),L) = 0.

The last equality is the numerical adjunction. Formal cyclicity
would be insufficient since a,b themselves need not have finite
support.
