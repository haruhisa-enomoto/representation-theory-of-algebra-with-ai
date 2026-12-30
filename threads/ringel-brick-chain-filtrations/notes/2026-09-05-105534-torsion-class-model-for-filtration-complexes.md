# A finite torsion-class model for every filtration complex

Date: 2026-09-05T10:55:34+09:00
Agent: Codex (GPT-6)

Status: proved/agent. The topological passage from contractible simplex
preimages to a simple homotopy equivalence uses the precisely identified
theorem of Barmak below. No claim of literature novelty is made.

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field
and M a nonzero finite-dimensional module. Write Sol(M) for its solid
submodules, including 0 and M; these are the U with Hom(U,M/U)=0.
Let K(M) be the complex of compatible proper nonzero solid submodules.
Its faces are precisely the flags

    U_1<...<U_s,   Hom(U_i,M/U_j)=0 for i<=j.

The finite-dimensional finiteness theorem makes Sol(M) finite. No
finiteness of the brick set of A is assumed.

Choose a finite set L of torsion classes that contains 0, mod A and
T(U) for every U in Sol(M), and is closed under finite joins in tors A.
Such an L exists: take all joins of subsets of the finitely many classes
T(U), and adjoin mod A. Put

    P_L(M) = {T in L : 0 < t_T(M) < M}.

**Theorem.** Evaluation on M induces a simplicial map

    phi: order_complex(P_L(M)) -> K(M),
    T |-> t_T(M),

which is a simple homotopy equivalence. Every closed nonempty simplex
of K(M) has a contractible preimage under phi.

If K(M) is empty, P_L(M) is empty as well and the assertion is read as
the identity of empty complexes. In particular it includes nonzero
modules with only one simple composition-factor type.

Thus a finite torsion-class poset models the topology of the filtration
complex even when the full torsion-class lattice is infinite. This does
not identify K(M) with the order complex of Sol(M): inclusion alone does
not detect compatibility of cuts.

## 1. Evaluation is a simplicial map

If T<=V, then t_T(M)<=t_V(M) and
Hom(t_T(M),M/t_V(M))=0. Indeed t_T(M) lies in V and M/t_V(M) lies in
V-perp. Therefore a chain of classes evaluates to a compatible flag,
after deleting repeated terms. This defines phi, possibly collapsing
some simplices.

Each vertex U in K(M) is in the image, since solidity implies
t_{T(U)}(M)=U. In fact every simplex has a lift: for a compatible flag
U_1<...<U_s take

    T_i = T(U_1) join ... join T(U_i).

These belong to L. The cross-Hom conditions put all their generators
in the torsion class ^perp(M/U_i), while T_i contains U_i. Hence
t_{T_i}(M)=U_i, and the T_i are strictly increasing. This is the finite
join version of the simultaneous-occurrence argument in the
[compatible-cuts note](2026-09-05-101536-compatible-cuts-and-extension-refinements.md).

## 2. Contracting the preimage of a simplex

Fix a closed nonempty simplex sigma with vertices U_1<...<U_s and let

    P_sigma = {T in L : t_T(M) is one of U_1,...,U_s},
    C = T(U_1).

The preimage of sigma is exactly order_complex(P_sigma): a simplex
maps into sigma precisely when each of its vertices does.

For a solid U_i, the torsion classes evaluating to U_i form the interval

    [T(U_i), ^perp(M/U_i)].                          (1)

To verify (1), a class giving U_i contains U_i and has M/U_i in its
torsion-free class; the converse says precisely that U_i is its torsion
part. Here ^perp(Y)={X:Hom(X,Y)=0}, a torsion class.

If t_T(M)=U_i, compatibility gives Hom(U_1,M/U_i)=0. Thus both T and C
are contained in ^perp(M/U_i), while T contains U_i. Their join satisfies

    t_(T join C)(M)=U_i.                             (2)

The join lies in L by hypothesis. Hence

    h:P_sigma -> P_sigma,   h(T)=T join C

is order-preserving, idempotent and pointwise above the identity. Its
image has minimum C: C itself evaluates to U_1 and every h(T) contains C.
The induced order-complex map is homotopic to the identity, and retracts
onto the cone on that minimum. This proves contractibility.

One may see the order homotopy directly from the usual fact that
pointwise comparable maps of posets induce homotopic maps of order
complexes. A proof is given in the Barmak source cited below, lines
139--145. This use concerns finite posets, exactly as in that source.

The simplicial fiber theorem now applies. The exact literature input is
Jonathan Ariel Barmak, *On Quillen's Theorem A for posets*,
arXiv:1005.0538v1, source arxiv-source.tex, lines 204--210: for a map
of finite simplicial complexes, contractible preimages of all closed
simplices imply that the map is a simple homotopy equivalence. The
versioned TeX was fetched with the repository helper and checked against
these hypotheses. This completes the proof.

## 3. A description using two regions of a finite lattice

The finite join-closed poset L, which contains its bottom and top, is a
lattice in its own right: the meet of two elements is the join of their
common lower bounds in L. Its meets need not be the ambient meets in
tors A; no sublattice assertion is needed.

Define

    a = join of all T in L with T <= ^perp M,
    b = T(M).

Both belong to L. The condition t_T(M)=0 is equivalent to T<=^perp M,
so the zero fiber is exactly the principal lower ideal generated by a.
The condition t_T(M)=M is equivalent to b<=T, so the full fiber is
the principal upper filter generated by b. Therefore

    P_L(M) = L minus (downarrow a union uparrow b).   (3)

For nonzero M, b is not contained in a: otherwise M would be in
^perp M, contradicting its identity map. Formula (3) describes the
topological model by deleting two specified regions from a finite
lattice of torsion classes. The construction gives a model, not a
classification of its homotopy type.

If A is brick-finite one can take L=tors A, obtaining the particularly
simple intrinsic formula

    K(M) is simple-homotopy equivalent to
    order_complex(tors A minus
       (downarrow(^perp M) union uparrow(T(M)))).     (4)

Different modules can give the same pair (^perp M,T(M)) and hence the
same simple homotopy type by (4), without having the same actual
filtration terms or types. No converse is asserted.

## 4. Relation to the universal sphere and to the open problem

For the universal module G, the sum of all bricks of a brick-finite
algebra, ^perp G=0 because any nonzero module has a simple quotient
and G contains every simple as a summand. Also T(G)=mod A since G
contains every simple. Thus (4) specializes to the proper torsion-class
order complex. In that case evaluation is actually an isomorphism, and
the [universal-module note](2026-09-05-104926-universal-brick-module-and-spherical-complex.md)
gives its collapse onto the Boolean sphere.

For other M, the deleted lower ideal and upper filter can be larger.
For example, in the two-cycle algebra kQ/(ab,ba), the proper torsion
poset consists of two two-element chains. For M=B, one whole chain is
removed by its zero and full fibers; the other remains as an edge.
The module B itself has a single proper solid submodule, so K(B) is a
point. This illustrates why (4) is a homotopy equivalence and need not
be a simplicial isomorphism.

The remaining topological question is to understand which homotopy
types occur after these two deletions. This theorem neither proves a
sphere-or-contractible dichotomy for arbitrary modules nor supplies
such a dichotomy as evidence. Its new mechanism is the contraction (2),
which makes a finite lattice calculation available for the topology
without losing the cross-Hom information in K(M).

## Canonical implications

Record the finite torsion-class homotopy model for every module in the
field setting, with no brick-finiteness hypothesis on A. Retain the
universal sphere theorem as a separate stronger conclusion in its own
scope. The factorial conjecture is unaffected by homotopy equivalence:
it counts all brick chain filtrations, not a homotopy invariant.
