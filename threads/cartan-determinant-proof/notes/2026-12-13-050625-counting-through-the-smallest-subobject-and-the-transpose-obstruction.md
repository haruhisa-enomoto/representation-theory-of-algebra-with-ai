# Counting through the smallest subobject and the transpose obstruction

Date: 2026-12-13T05:06:25+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

All modules are finite-dimensional. First let k be a finite field of
order q. Given a finite list of pairwise nonisomorphic indecomposables
over a finite-dimensional algebra A, use the matrix

    H(X,Y) = dimₖ Hom(X,Y) / d_X,
    d_X = dimₖ End(X)/rad End(X).

## Kernel closure without a finiteness assumption

Let C be a full additive subcategory of mod A closed under direct
summands and kernels of maps between its objects. It can have infinitely
many indecomposables. For X,Y in C and f:X→Y write L(f) for the
smallest submodule of Y in C containing the image of f. It exists.
Indeed the intersection of U,V⊂Y in C is isomorphic to the kernel
of the difference map U⊕V→Y, and descending chains terminate.

Suppose a finite list in C contains the type of L(f) whenever L(f)
is indecomposable and the ends of f are on the list. Then

    det H = 1   mod q−1.                                          (1)

In particular one can take every indecomposable in C of dimension
at most N, or any finite list closed under taking indecomposable
submodules belonging to C. For example if gldim A≤g, g≥2, one can
use dimension bounds in the category of modules of projective
dimension at most g−2. A map in this category has image of projective
dimension at most g−1 as a submodule of its target, and hence its
kernel stays in the category.

For the proof take a field of representatives for the residue field
of End(X) and divide counts of nonzero maps out of X by the order
u_X=q^{d_X}−1 of its unit group. As in the
[ordinary image count](../../cartan-determinant-counterexample/notes/2026-12-03-082641-counting-rational-images-of-maps-and-the-cartan-sign.md),
the result for all nonzero maps to Y is H(X,Y) modulo q−1.
Each nonzero map factors through exactly one nonzero submodule U of Y
in C with the induced map f':X→U satisfying L(f')=U. Indeed if
it has this property then L(f)⊂U forces equality. The property is
invariant under automorphisms of U. For U decomposable the induced
map has a nonzero component in each of two nonzero summands. Scaling
just the first acts freely on the source-scalar orbits of these maps,
so such U can be omitted modulo q−1. This gives H=B T modulo q−1, with

    B(X,U) = #{ f:X→U | L(f)=U } / u_X,
    T(U,Y) = #{ submodules of Y isomorphic to U }.

The second matrix is unitriangular in order of dimension. Every map
counted by B is an epimorphism in C, since the kernel of any map it
annihilates on the right must be the whole target. A categorical
epimorphism from an object to itself is invertible here, by applying
the epimorphism property to its finite-dimensional endomorphism ring.
Thus every cycle of such epimorphisms consists of isomorphisms, by
applying this to all the cyclic composites. So in a possibly different
ordering B is triangular with diagonal |Aut X|/u_X≡1. This proves (1).
No implication from categorical epimorphism to ordinary surjectivity
was used.

## The two classes in global dimension at most three

Now assume gldim A≤3. The descriptions of the categories below work
over any field. Write D for vector-space duality and * for projective
duality Hom(−,A) on either side. On the right set

    B = { N | pd N≤2 },
    T = { M | Hom(M,B)=0 }.

Equivalently every nonzero quotient of a member of T has projective
dimension three, since B is closed under submodules. Let F on the left
be the extension closure of submodules of projectives. It is closed
under submodules by intersecting with the terms of a filtration.
Use the full left category

    K = { X in F | Ext¹(X,DN)=0 for every N in B }.

It is closed under sums, summands, extensions and kernels, and contains
the projectives. In fact for f:X→Y in K its image U lies in F, and
Ext²(U,DN)=0 by filtration and dimension shifting on submodules of
projectives, since id DN≤2. This gives the asserted kernel closure.
All members X of K have pd X≤1. Every first cosyzygy of a left module
has injective dimension at most two, so Ext²(X,−)=0 by the defining
vanishing.

For X of projective dimension at most one put

    T_X = Ext¹(X,A).

This is the transpose of X. The nonprojective indecomposables in K
correspond bijectively under X↦T_X to the indecomposables in T.
For all X,Y in K there is an isomorphism

    Hom(X,Y) / {maps factoring through projectives}
        ≅ Hom(T_Y,T_X).                                           (2)

Here are details, including essential surjectivity for these particular
classes. A projective resolution P₁→P₀→X gives a presentation
P₀*→P₁*→T_X and hence T_X*=0. Also Hom(T_X,N) identifies with
Tor₁(N,X), dual to Ext¹(X,DN), so T_X lies in T. Conversely if
M*=0, dualizing a projective presentation of M and taking the
cokernel gives Tr M of projective dimension at most one. Taking a
minimal presentation fixes the choice, and arbitrary presentations
only add projective summands to the transpose, as is seen by splitting
off excess projectives from the two covers. Lifting maps to
presentations and dualizing gives (2). Explicitly a map T_Y→T_X
lifts to the two dual projectives at each end, giving a map X→Y on
dualizing. If X→Y acts trivially on T then its lift P₁(X)→P₁(Y)
factors through P₁(X)→P₀(X) by lifting the dual map into the image
of P₀(X)*→P₁(X)*. Subtract the corresponding homotopy. The remaining
map on P₀ then descends to X→P₀(Y), as required. Conversely maps
through projectives clearly act trivially. Thus nonprojective
indecomposables stay indecomposable and distinct, with residue
division rings replaced by their opposites.

To see that Tr M belongs to F for all M in T, let
E=Ext³_A(DA,A), computed on left modules. Then Hom(E,N)≅Tor₃(N,DA)
by the last differential of a projective resolution of DA. This
vanishes exactly on B. Indeed its dual is Ext³(N,A) on the right,
nonzero for pd N=3 by minimality of the last differential.
Consequently T consists of the modules filtered by quotients of sums
of copies of E. In one direction E lies in T and T is closed under
quotients and extensions. In the other direction take a largest
submodule with such a filtration, which exists by closure under sums.
A nonzero map from E to the remaining quotient would enlarge it. The
remaining quotient therefore belongs to B and must be zero for a
member of T.

The transpose of E is Ω²(DA) up to projectives, hence lies in F.
If M in T is replaced by a quotient M', present M' by adding
relations to a presentation of M. Since M*=0, the transpose from
this presentation is an extension of Tr M (up to projectives) by
a projective. Thus membership in F passes to the new transpose.
For extensions in T use the first two terms of the horseshoe
resolution and dualize. All three dual differentials are injective
by vanishing of the three *-duals, so their cokernels form a short
exact sequence. This proves the assertion for all of T, and the
Tor₁ description then gives membership in K. In particular K is
exactly the closure of the projectives under finite sums, summands,
kernels and extensions. Indeed any such class contains Ω²(DA) as
a kernel between projectives, and the same argument with quotients
and filtrations puts the transpose of every M in T there.

## A finite test and an unbounded path

Return to the finite field and take q≥4. Start with all indecomposable
left projectives. Close the list under the following operations, taking
only indecomposables up to isomorphism.

1. From X take a submodule Y in K.
2. From nonprojective X take the nonprojective Y in K corresponding
   to a nonzero indecomposable quotient of T_X.

In the second rule one may instead use indecomposable submodules
of T_X belonging to T. If either version yields a bounded list,
det C(A)=1.

Indeed take any finite list containing the projectives, satisfying
the L(f) condition for K and closed under indecomposable images
of maps between the corresponding transposes on the right. Each
of the two rules for transposes ensures the latter condition,
since T is closed under quotients. For every nonprojective Y in
the list subtract the projective columns P₀(Y)−P₁(Y) from its
column in H, using direct-summand multiplicities. This subtracts
exactly the maps through projectives. The projective rows in those
columns vanish, so over the integers

    det H = det C(A) · det H_T,

where H_T is the ordinary matrix on the listed transposes. Indeed
(2) transposes the unnormalized Hom matrix and the product of
the normalizing factors is unchanged. Now (1) applies on the left,
and ordinary image counting applies on the right. This yields
det C(A)≡1 mod q−1, enough since its only possibilities are ±1.
A bounded list is finite over a finite field.

Thus a negative example forces, for each version, a path from a
projective with no repeated type, unbounded dimensions and infinitely
many steps of each kind. Each vertex has finite outdegree, so if the
closure is infinite one can take an infinite branch of the tree of
simple paths. The first kind alone strictly decreases dimension on
such a path and the second alone strictly decreases transpose
dimension. The same test is available with sides reversed.

## Canonical implications

The bounded Hom determinant formula requires only kernel closure
of the ambient category. In dimension three it gives simultaneous
finite tests involving only K and T. No uniform bound on the paths
under the two alternating operations is established here.
