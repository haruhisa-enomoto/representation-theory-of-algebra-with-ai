# Split inclusions in socle chambers give bricks at rank one or two

Date: 2026-11-18T13:31:34+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let Γ be a finite-dimensional algebra over an algebraically closed
field k, E a finite module and J⊆E a fixed submodule. A configuration
is a Γ-submodule K⊆E⊗V with morphisms given by linear maps on V.
Call it admissible when no nonzero v∈V satisfies J⊗v⊆K and no nonzero
linear form on V contracts K into J. This is the [socle quotient
model](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md).
No restriction on the coefficient multiplicities or endpoint overlap
is made here.

Let P be the sum of all scalar contractions of K in E, and let
L={u∈E : u⊗V⊆K}. These are Γ-submodules. Put T=P/L and use the inclusion

    U = K/(L⊗V) ⊆ T⊗V.                                               (1)

The contractions of U span T and no nonzero t∈T satisfies t⊗V⊆U.
Every scalar-space endomorphism preserves K exactly when it preserves
U, since K is the preimage of U in P⊗V.

**Theorem.** If an admissible brick has dim V≥3 and (1) splits over Γ,
there are infinitely many pairwise nonisomorphic admissible bricks of
one rank, either one or two, and one Γ-dimension vector of the submodule.
In a socle chamber this proves ordinary second brick Brauer–Thrall at
the original algebra. Without the splitting hypothesis, the occurrence
of two isomorphic indecomposable summands in T already gives the
rank-one family.

## Moving submodules in the interval

At rank one admissibility means incomparability with J. Distinct
submodules of E give distinct configurations, and only finitely many
dimension vectors can occur. Assume from now on that there are only
finitely many admissible rank-one submodules. For any nonzero admissible
configuration, J is not contained in L and P is not contained in J.

A submodule D⊆T corresponds to its preimage between L and P. That
preimage can contain J only when J⊆P, in which case it contains J
exactly when D contains I=(J+L)/L, a nonzero submodule of T. It can
lie in J only when L⊆J, in which case it lies in J exactly when D is
contained in I′=(P∩J)/L, a proper submodule of T. If both tests apply
then I=I′. When an irreducible algebraic family of submodules D of one
vector has positive-dimensional image in a Grassmannian, one of its
applicable inclusions must hold throughout the family. Indeed both
inclusions are closed; on a nonempty open complement the image would
still be positive-dimensional and give infinitely many rank-one bricks.
The same argument works on a nonempty constant-rank open parameter set.

Suppose T=T₀⊕T₀⊕T′ with T₀ nonzero. The graphs of the scalar multiples
of the identity between the two copies meet in zero and span T₀².
The first inclusion test cannot hold throughout these graphs. Consequently
L⊆J and I′ contains T₀². Adding T′ to each graph gives a family
spanning all of T, so the other test must apply: J⊆P and I⊆T′.
Now I=I′, a contradiction. Thus T is a sum of pairwise nonisomorphic
indecomposables, even when (1) does not split. A nonzero brick of rank
at least two has T≠0, since otherwise every scalar-space endomorphism
would preserve K.

## Graphs at rank two

Write D=End_Γ(T). For h∈D take the graph of h in T² and its preimage
in P². A scalar matrix with rows (a,b) and (c,d) preserves the graph
if and only if

    c1 + d h = a h + b h².                                             (2)

Thus this configuration is a brick precisely when 1,h,h² are linearly
independent. The graph fails the incoming test, when applicable,
exactly when h acts on I by a scalar. It fails the outgoing test,
when applicable, exactly when the composite T→T→T/I′ using h
is a scalar multiple of the quotient. These statements follow by
using an arbitrary line (or contraction) of k²; the identity first
coordinate of the graph eliminates the purely vertical incoming line
and the purely first outgoing contraction when the corresponding test
is applicable. They are closed linear conditions in D.

For an admissible *split* (1), neither applicable condition can hold
identically on D. Here are the details for the incoming test. If D
acts by scalars on I, its indecomposable summand projections show that
I lies in a single summand T_i. A nonzero map from another summand
T_j to T_i gives infinitely many scalar multiples with distinct
graphs in T_j⊕T_i. None contains I; none lies in I′ when that test
applies, since then I=I′⊆T_i. This would give the rank-one family.
Thus Hom(T_j,T_i)=0 for every j≠i.

Represent U as the image of an idempotent Π in Mat_r(D), where
r=dim V. On I⊗V this matrix acts as the identity on I tensored with
a scalar matrix. Its image there must be zero by admissibility,
since a nonzero image would contain I⊗v for some v≠0. Every entry
of Π consequently has zero residue on T_i: the scalar action of
End(T_i) on I has kernel its radical, since End(T_i) is split local.
There are no incoming maps from other summands. All contractions of U
therefore project into (rad End(T_i))T_i, which is proper by nilpotence.
This contradicts the definition of T. For the outgoing test apply the
incoming assertion to the dual coefficient E*, endpoint J-perpendicular
and subobject K-perpendicular in E*⊗V*. The two tests exchange places.
The new coefficient interval is P-perpendicular inside L-perpendicular
and its middle module is T*. Its inclusion is split as well.

It follows that whenever dim D≥4 and some element has minimal
polynomial of degree at least three, a nonempty open set of h gives
admissible bricks. Their graph locus has dimension dim D and every
scalar GL₂-orbit has dimension three. Finitely many orbits cannot
contain this open set, giving the rank-two family with submodule class
2[L]+[T].

## Algebras without a degree-three element

We exclude the remaining possibilities for a split admissible brick
of rank r≥3 under the rank-one finiteness assumption. First suppose
D has an element of minimal-polynomial degree at least three but
dim D≤3. Then D=k[h] has dimension three and is commutative. Its
indecomposable summands T_i are Hom-orthogonal, since every
endomorphism of T commutes with its summand projections. Split (1)
and Krull–Schmidt give multiplicities u_i of T_i in U and r−u_i in
the complement. For a brick the map Endₖ(V)→Hom_Γ(U,(T⊗V)/U),
induced by restriction and projection, has kernel the scalars. But

    dim Hom_Γ(U,(T⊗V)/U)
       = Σᵢ dim End(T_i) u_i(r−u_i) ≤ 3r²/4 < r²−1.

This is impossible. The same bound applies whenever D is a product
of Hom-orthogonal factors of total dimension at most three.

Suppose now that every element of D has minimal-polynomial degree at
most two. By taking distinct scalars on the summands of T there are
at most two summands. If there are two, their endomorphism rings must
both be k: a nonzero nilpotent on one summand, with a different scalar
on the other, would give degree at least three.

If both spaces of maps between the two distinct summands T₁,T₂ are
nonzero, take all graphs T₁→T₂ and all graphs T₂→T₁. Each family
varies. For each, either I lies in the intersection of its graphs,
inside its domain summand, or I′ contains their span, which contains
the whole domain summand. The two containment choices cannot both
be intersections, since I≠0, and cannot both be spans, since I′≠T.
A span choice and an intersection choice require both endpoint tests,
so I=I′ and a whole nonzero summand would lie in the other summand.
This rules out arrows in both directions. Zero arrows give the
Hom-orthogonal dimension bound.

It remains to treat H=Hom(T₁,T₂)≠0 with Hom(T₂,T₁)=0. The split
idempotent Π has diagonal scalar matrices A,B on the two summands
and a lower off-diagonal matrix with entries in H. Total contractions
force A≠0 and the common pure-submodule condition forces B≠1.
Both diagonal matrices are idempotents. If I lies in every graph,
then it is a submodule of T₁ killed by every member of H. For
nonzero v∈im A, the idempotent fixes I⊗v, violating admissibility.
If I′ contains the graphs, it contains T₁ and all the H-images.
Contract U by a nonzero functional vanishing on im B. Its value lies
entirely in T₁ plus the H-images, violating the outgoing test.

Finally suppose T is indecomposable, so D is local. Every element
s of its radical R satisfies s²=0 by the degree bound. If R²≠0,
the submodules im s vary in positive dimension on a constant-rank
open set of R. Otherwise the generic image would be one fixed
submodule W. Generic s would map T into W and kill W, and these
linear conditions would hold for all s. This would give R²=0.
For the varying images, the rank-one containment test forces either
RT⊆I′ or I⊆im s⊆ker s for generic s. The first makes the D-action
on T/I′ scalar, and the second makes it scalar on I, since RI=0 by
linearity. Both possibilities were excluded for an admissible split
inclusion. This argument includes characteristic two.

If R²=0, U is isomorphic to Tᵘ and its complement to T^(r−u), with
0<u<r by normalization. Reduce a split injection Tᵘ→Tʳ modulo R
in its matrix over D. Its scalar reduction has rank u. A scalar
change of basis on V puts that image in the first u coordinates.
The top square block is invertible over the local algebra D. In these
coordinates U is the graph of a matrix F of size (r−u) by u with
entries in R. For any nonzero scalar matrix b of size u by (r−u)
the upper off-diagonal shear with upper-right block b and all other
blocks zero preserves the graph, since F b F=0. This contradicts
brickness. All cases have now been accounted for.

## Canonical implications

In a counterexample to ordinary second brick Brauer–Thrall, every
admissible socle configuration of rank at least three that is a brick
has nonsplit inclusion (1), including in chambers with overlapping
endpoint supports. For every nonzero admissible interval the quotient
T is multiplicity-free as a sum of indecomposable Γ-modules. Here this
means absence of repeated isomorphic summands; individual vertex
multiplicities can still exceed one. The ordinary A-class of an
admissible configuration of rank s is s[J]−[K] in the heart basis,
so fixing the rank and submodule vector in either family fixes the
ordinary dimension vector as claimed.
