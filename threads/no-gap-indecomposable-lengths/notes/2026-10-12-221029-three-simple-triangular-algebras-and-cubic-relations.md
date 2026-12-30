# Three-simple triangular algebras and the cubic relation case

Date: 2026-10-12T22:10:29+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked. No novelty claim.

## Outcome and scope

**Theorem.** Every finite-dimensional triangular algebra over a perfect field
with at most three isomorphism classes of simple modules satisfies no-gap for
indecomposable composition lengths. In representation-infinite type every
positive composition length occurs. There is no splitness or characteristic
restriction.

Here triangular means that the ordinary quiver of a basic Morita representative
has no oriented cycle. This is stronger than merely having no loops. All modules
are finite-dimensional left modules. The theorem is numerical no-gap; it does
not assert submodule/quotient shortening for individual modules.

Consequently the finite initial range left by the previous eventual no-gap
argument is now settled for **every wild concealed algebra with at most three
simples**. Concealed algebras are triangular because their defining
preprojective tilting summands form a directed category.

The new part is an exact analysis of the relations in a three-vertex chain.
A surviving partial relation between two small-valued arrows either makes a
projective injective, forcing finite representation type, or splits geometrically
into an explicit tame-concealed algebra of affine E_6 type. Thus the argument
does not discard the relation or transport a hereditary numerical length
through an arbitrary tilting functor.

The general perfect-field goal is still open. A triangular counterexample now
requires at least four simples. Section 8 also shows why the published
Happel–Unger vertex-deletion theorem cannot simply be restated for arbitrary
perfect-field concealed algebras.

## 1. Reducing a triangular three-vertex algebra

We use the preceding results at their recorded constructing-agent status:

- a nonuniserial corner bimodule gives indecomposables of every positive length;
- every perfect-field radical-square-zero or hereditary algebra has no gaps;
- a representation-infinite radical-square-zero quotient already gives every
  positive length for the original algebra;
- geometric finite-type/tame-concealed blocks imply loop-finiteness and no-gap;
- representation-finite algebras over every field have no gaps.

Pass to a connected basic algebra A and put J=rad A. There is nothing left to
prove if a corner is not uniserial, or if A/J^2 is representation-infinite.
Assume henceforth that all corners are uniserial and A/J^2 is finite type.
Since A is triangular, each diagonal corner is a division algebra D_i. Because
k is perfect, D_j tensor_k D_i^op is semisimple. Thus every nonzero corner
is a **simple** D_j-D_i-bimodule, not just an arbitrary uniserial module.

Every nonzero arrow block has valuation (1,1), (1,2), (2,1), (1,3), or (3,1).
Otherwise its two-vertex radical-square-zero quotient would be representation-
infinite. There are no parallel independent arrow constituents.

If a transitive triangle has an arrow 1 -> 3, its corner cannot also have a
nonzero length-two radical layer: its simple coefficient-bimodule structure
would then have a proper nonzero subbimodule. Hence the length-two product
vanishes and J^2=0. With fewer than three vertices, or with a fork rather than
a composable chain, J^2=0 as well.

The only remaining shape is

    1 -> 2 -> 3.

Write

    U = e_2 A e_1,       V = e_3 A e_2,       N = e_3 A e_1,
    W = V tensor_(D_2) U,
    mu: W -> N,          R = ker(mu).

U and V are simple coefficient bimodules. The multiplication mu is surjective
because there is no arrow 1 -> 3. If N=0, A is radical-square-zero. If R=0,
A is the hereditary tensor species. We therefore assume R and N are both
nonzero. In particular N is simple.

## 2. The dimension restriction on a partial relation

Put d_i=dim_k D_i. Every simple D_3-D_1-bimodule has k-dimension divisible
by both d_1 and d_3, hence by lcm(d_1,d_3). Also

    dim_k W = (dim_k V)(dim_k U)/d_2.                                 (1)

If either arrow is invertible on both sides, tensoring with it is a bimodule
category equivalence. W is then simple, contrary to R,N nonzero. Thus the
valuation products of the two arrows are p,q in {2,3}. Each arrow has rank
one on its larger-division-algebra side, so

    dim_k U=max(d_1,d_2),       dim_k V=max(d_2,d_3).

Here the ratios between neighboring d_i are p or 1/p, and q or 1/q.
If the d_i are monotone along the chain, (1) equals lcm(d_1,d_3). If the
middle d_2 is a local maximum or minimum, the quotient

    dim_k W / lcm(d_1,d_3)

is gcd(p,q). These assertions follow by writing the dimension triples,
up to a common factor, as (pq,q,1), (1,p,pq), (p,1,q), or (q,pq,p).
They also apply when p=q; the displayed triples need not be primitive.

Consequently a nontrivial partial relation is possible only when p=q and

    d_1=d_3=d,
    d_2=d/p or p d,
    dim_k U=dim_k V,
    dim_k W=p d.                                                     (2)

Since N is simple and R,N are both nonzero, dim_k N=a d for an integer
1<=a<p. Therefore there are exactly two kinds of surviving case:

- dim_k N=d, for p=2 or p=3;
- p=3 and dim_k N=2d, in which case dim_k R=d.

No enumeration over fields or division-algebra isomorphism types is hidden
in this reduction. It is only divisibility and the five allowed valuations.

## 3. An invertible surviving product makes the algebra finite type

Assume dim_k N=d. Then N has rank one on each endpoint side and is invertible.
Let P_1=Ae_1. Its three components have k-dimensions

    (d, dim_k U, d).

Its socle is precisely N, a simple at vertex 3. Indeed the set

    { u in U : V u=0 }

is a D_2-D_1-subbimodule of the simple bimodule U. It cannot be all of U because
mu is nonzero, so it is zero. Every nonzero middle component of a submodule of
P_1 therefore produces a nonzero vertex-3 component. A nonzero vertex-1
component generates P_1. Thus N is an essential simple socle.

The indecomposable injective I_3=D_k(e_3 A), where D_k is k-duality, has
component dimensions

    (dim_k N, dim_k V, d).

They equal those of P_1 by (2). Extend an embedding soc(P_1) -> I_3 to a map
P_1 -> I_3. Essentiality of the socle makes this map injective, and equal
component dimensions make it an isomorphism. Hence P_1 is projective-injective.

Regard N=e_3Ae_1 as a two-sided ideal. If an indecomposable module M satisfies
NM!=0, choose x in e_1M on which N acts nontrivially. The corresponding map
P_1 -> M is nonzero on its essential simple socle, hence injective. Since
P_1 is injective it splits, so M is isomorphic to P_1. All other indecomposables
are annihilated by N and are modules over

    A/N = A/J^2.

This quotient is representation-finite by the standing reduction. Thus A
is representation-finite as well. The finite-type no-gap theorem applies.

## 4. The remaining cubic case

Assume now

    p=3,       dim_k N=2d,       dim_k R=d.

Both R and N are semisimple coefficient bimodules. Their dimensions imply
that R is simple and invertible, while N is simple of rank two on each
endpoint side. Use R to identify D_1 and D_3 with a common division algebra D.
There are two orientations of the dimension ratio in (2).

### 4.1 The endpoints are the larger division algebras

Write E=D_2, with dim_k D=3 dim_k E. Choosing generators for the rank-one
sides of U and V identifies

    W = D tensor_E D,

initially with possibly different embeddings of E into the two copies of D.
Since R is a direct summand isomorphic to the regular D-D-bimodule, there is
a nonzero D-D-bimodule map W -> D. Such a map has the form

    a tensor b -> a c b,

where c is a nonzero intertwiner between the two E-embeddings. D is division,
so c is invertible. Conjugate one embedding to make the two embeddings equal.

The decomposition W=R direct-sum N contains exactly one regular D-D summand:
N has twice its dimension and is simple. The usual evaluation at 1 tensor 1
gives

    Hom_(D-D)(D tensor_E D,D) = C_D(E).

As a vector space over Z(D), this Hom space has dimension one. Hence

    C_D(E)=Z(D).                                                      (3)

### 4.2 The middle division algebra is larger

Write E=D_2, now with dim_k E=3 dim_k D. The rank-one arrow identifications
give W=E as a D-D-bimodule, initially for two embeddings D -> E. The invertible
subbimodule R is generated by a nonzero intertwiner in the division algebra E.
Conjugating one embedding and changing this generator identifies both endpoint
embeddings and makes R the embedded copy of D.

Since E=D direct-sum N as a D-D-bimodule and N is simple of twice the
k-dimension of D,

    Hom_(D-D)(D,E) = C_E(D)

has dimension one over Z(D). Thus

    C_E(D)=Z(D),       R=D subset E.                                  (4)

The argument uses separability only for the coefficient-bimodule splitting;
it does not suppose that the given division algebras are fields or central
under the original ground field.

## 5. Splitting the cubic case: the actual geometric algebra

Let Omega be an algebraic closure of the perfect ground field. All the division
algebras split into products of matrix algebras. Their commutants commute with
scalar extension: this is the base change of the finite system of linear
commutation equations. We describe their inclusion matrices explicitly.

### 5.1 Consequence of (3)

Write

    E_Omega = product_a Mat_s(Omega),
    D_Omega = product_b Mat_t(Omega).

All blocks of a fixed division algebra have the same matrix size. In each
D-block the natural t-dimensional module restricts to E_Omega with
multiplicities m_ba. Its commutant has dimension sum_a m_ba^2. Equation (3)
says that this commutant is just the scalar algebra in each D-block.
Consequently each D-block restricts to exactly one E-block, with multiplicity
one, and t=s. Since D is free of rank three over E, each E-block meets exactly
three D-blocks.

For one such triple, after taking basic idempotents, W=D tensor_E D has a
one-dimensional corner at every ordered pair of its three D-blocks. R is the
regular D-D summand, so it occupies exactly the three diagonal corners. The
six off-diagonal corners survive in N.

### 5.2 Consequence of (4)

Write D_Omega=product_i Mat_s(Omega) and E_Omega=product_j Mat_t(Omega), and
let m_ji be the restriction multiplicities. The commutant of D_Omega in
E_Omega has dimension sum_(j,i) m_ji^2. Equation (4) makes this equal to the
number of D-blocks. Each D-block occurs at least once, since the inclusion is
unital and injective. Thus each occurs in exactly one E-block, with multiplicity
one.

If an E-block contains a D-block, let a be the number it contains. All simple
D-block sizes are s and all E-block sizes are t, so a=t/s is the same for
every E-block. The dimension ratio dim E/dim D equals a, whence a=3.
Thus each E-block contains exactly three D-blocks, diagonally embedded in a
matrix algebra of three times their matrix size.

After basic reduction, E as a D-D-bimodule again has one-dimensional corners
at all nine ordered pairs within one triple. R=D occupies exactly the three
diagonal corners, and N the six others.

### 5.3 The common presentation

In either case, every block of a basic Morita representative of A_Omega is
the following algebra B, or equivalently its opposite:

    u_i --a_i--> c --b_i--> w_i,       i=1,2,3,

where all three u_i point to the same c, and c points to all three w_i. Its
only relations are

    b_i a_i=0,       i=1,2,3.                                         (5)

All six products b_j a_i for i!=j are nonzero. There are no paths of length
three and no other relations. This is an algebra description, not just an
Euler-form comparison: the one-dimensional path corners and the support of
R determine the displayed zero-relations exactly.

## 6. An explicit affine E_6 preprojective tilt

We show directly that B is tame concealed, over every splitting field and
in every characteristic. Let H be the path algebra of the affine E_6 quiver
with three arms

    c -> v_i -> u_i,       i=1,2,3.

Use left modules. Let P_c be its projective at c, let S_i be the simple
projective at the leaf u_i, and put

    X_i = P_c/P_(v_i).

The quotient X_i has one-dimensional components at c and at v_j,u_j for
j!=i, and zero components on the i-th arm. All its nonzero arrow maps are
identities. It is indecomposable. It is preprojective: the first two inverse
Coxeter steps starting from S_i have vectors e_(v_i) and dim X_i. The
corresponding inverse AR translates exist, and uniqueness of the affine
preprojective real-root modules identifies X_i with tau^(-2)S_i. Equivalently,
its positive defect against the affine null root identifies it as preprojective.

Set

    T = P_c direct-sum (direct-sum_i S_i) direct-sum (direct-sum_i X_i).

This has seven pairwise nonisomorphic preprojective summands. The resolutions

    0 -> P_(v_i) -> P_c -> X_i -> 0

give, for any module Y,

    Ext^1_H(X_i,Y)=coker(Y(c) -> Y(v_i)).

This cokernel vanishes for Y=P_c, for every S_j, and for every X_j: the
relevant arrow map is either an isomorphism or has zero target. The remaining
summands of T are projective. Hence Ext^1_H(T,T)=0, and the hereditary tilting
criterion makes T a tilting module.

The nonidentity irreducible maps among its summands are

    S_i -> P_c -> X_j.

Each indicated Hom space is one-dimensional; their composition is zero for
i=j and nonzero for i!=j. All other off-diagonal Hom spaces either vanish or
are these factorizations. Thus End_H(T)^op has the presentation (5), up to
reversing the arrows and exchanging the two sets of leaves. That reversal
preserves the isomorphism type of B.

Therefore every geometric block in Section 5 is tame concealed. The previously
proved geometric-form theorem makes A loop-finite over the original perfect
field and supplies no-gap there, including characteristic two. A is in fact
representation-infinite, since B is and finite separable splitting preserves
finite representation type.

This completes every case of the theorem in the Outcome.

## 7. Consequences and boundaries

- Every perfect-field triangular algebra with at most three simples has
  numerical no-gap; infinite type supplies all positive lengths.
- Every concealed algebra with at most three simples is covered, so the
  eventual-no-gap theorem no longer leaves a finite initial range in that rank.
- In the reduced three-vertex setting with simple corner bimodules, Dynkin
  separated species, and a nonzero proper relation, the algebra is either
  representation-finite or a geometric affine-E_6 tame-concealed form. In
  particular the relation cannot hide a new wild concealed obstruction there.
- A remaining triangular minimal counterexample needs at least four simples.
  No such lower bound is asserted for algebras with oriented cycles.

The proof does not classify larger triangular algebras. Relations on different
three-vertex supports can interact, and a finite three-vertex quotient does
not control a larger sincere module. A general suitable quotient/cover remains
missing in the residual non-loop-finite class.

## 8. Why the split wild-concealed deletion theorem does not directly extend

Happel–Unger, *Factors of Wild, Concealed Algebras*, Math. Z. 201 (1989),
477–483, proves over an algebraically closed field that a wild concealed algebra
with more than two simples has a primitive-idempotent quotient which remains
representation-infinite and concealed. The field assumption is explicit on
printed p. 477. Its argument uses a proper affine subquiver of the underlying
wild ordinary quiver. That combinatorial premise fails for valued species.

There is an exact family refuting the **unqualified perfect-field extension
of this auxiliary deletion statement**, not the no-gap target. Let

    k=F_q,       E=F_(q^2),       D=F_(q^6),       k subset E subset D,

for any prime power q. Take the hereditary tensor species on

    D -> E -> k,

with arrow bimodules _E D_D and _k E_E. Its path bimodule is _k D_D. Explicitly
it is the lower triangular matrix algebra with diagonal (D,E,k), entry D in
positions (2,1) and (3,1), and entry E in position (3,2), with the usual products
through the displayed field inclusions. It has k-dimension 23.

Its quadratic form is

    q_H(x)=6x_1^2+2x_2^2+x_3^2-6x_1x_2-2x_2x_3,

and q_H(1,2,1)=-1. Its valued graph has consecutive edge products 3 and 2,
so it is indefinite and representation-infinite. It is wild hereditary, hence
wild concealed with T=H.

The path corner N=e_3He_1 is a simple coefficient bimodule and is contained in
every nonzero two-sided ideal. Indeed projection by primitive idempotents
reduces any nonzero ideal to a nonzero corner; every corner here is simple,
and multiplication from any such corner reaches N. The quotient H/N has
radical square zero and separated components of finite types G_2 and B_2,
besides isolated vertices. It is representation-finite. Every proper quotient
of H is therefore representation-finite.

Thus H is a three-simple **minimal representation-infinite wild hereditary
algebra over a finite perfect field**. In particular no primitive-idempotent
quotient remains infinite. This is a theoretical proof for the whole family,
not a sampled computation. These algebras themselves satisfy no-gap by the
hereditary theorem and by the present theorem.

A possible replacement for Happel–Unger must allow such small valued terminal
algebras, or use a different reduction. The theorem proved here settles the
three-simple terminal scope, but does not construct that higher-rank reduction.

## Evidence and dependencies

- [Socle gluing and the corner reduction](2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md),
  Sections 1–4, supplies the nonuniserial-corner case; reused at its recorded
  constructing-agent status, not independently audited.
- [Hereditary species and radical-square-zero no-gap](2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md),
  Sections 3–7, supplies the hereditary and first-radical-layer cases. Finite
  separated-species type uses the classical Dynkin species classification.
- [Tame-concealed shortening and geometric forms](2026-10-12-213414-nonsplit-tame-concealed-shortening-and-loop-finite-no-gap.md),
  Sections 5–6, supplies the perfect-field geometric-form conclusion. Section 6
  above constructs the actual geometric tame-concealed model, rather than
  assuming it from an affine quadratic form.
- The finite-type no-gap proof is catalog
  `multiplicative-basis-conceptual-proof:48`, recorded in this thread.
- The division-bimodule dimension argument, projective-injective splitting,
  matrix-block analysis, and explicit tilting module are supplied here.
  The hereditary tilting criterion and affine preprojective root uniqueness
  are classical inputs already used in the preceding notes.
- The Happel–Unger source was read in full; its first page was visually checked
  at `references/derived/pages/factors-of-wild-concealed-algebras_p1.png`.
  Text: `references/derived/text/happel-unger-factors-wild-concealed.txt`.
  Original: `[local literature archive: ha/happel-unger/factors-of-wild-concealed-algebras.pdf]`.
  It is used to delimit the prospective higher-rank reduction, not as evidence
  for a nonsplit extension of its theorem.

No QPA operation, computational census, data output, manuscript edit, or
independent audit was performed. Section 8 is an explicit algebraic obstruction
to an auxiliary reduction, not a counterexample to the active goal.

## Canonical implications

- Add the triangular-at-most-three-simple perfect-field no-gap theorem.
- Close the finite initial length range for concealed algebras in that rank.
- Strengthen the necessary counterexample boundary: if triangular, at least
  four simples are required.
- Keep higher-rank concealed reduction and algebras with oriented cycles open.
  Retain the explicit small-valued obstruction to a verbatim Artin-scope
  extension of Happel–Unger so that it is not reused as an automatic input.
