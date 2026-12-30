# Quotient pencils force interior boundary support

Date: 2026-09-23T06:54:01+09:00
Agent: /root
Status: proved/agent

## The localization construction

Work over C, with right modules and traversal-order path products. Let A
be either of the two algebras A^+, A^± in the
[localization construction](2026-09-23-050442-localization-encodings-and-short-boundary-completions.md).
Its vertices are 1,2,3,4, with arrows e_i,x_i,y_i,v_i:i->i+1.
The quadratic relations are

    e_i a_(i+1)=a_i e_(i+1),               a=x,y,v,
    v_i e_(i+1)-y_i e_(i+1)-y_i v_(i+1)=0,

for i=1,2. The two-sided version also has

    v_i y_(i+1)=y_i v_(i+1).

The two cubic relations are

    y_1 y_2 x_3+x_1 y_2 y_3+3y_1 x_2 y_3+2x_1 x_2 x_3=0,
    x_1 x_2 y_3+y_1 x_2 x_3+3x_1 y_2 x_3+2y_1 y_2 y_3=0.

Let B have one-dimensional spaces at every vertex, e_i=1 and
x_i=y_i=v_i=0. The earlier construction establishes that Filt(B) is
an infinite one-simple wide category with open membership in every
dimension and without either approximation property.

We prove the following additional restriction, without bounding the
dimensions or the number of partner bricks.

**Proposition.** If B is a canonical lower label of a bicompact torsion
class, then for each j=2,3 some other canonical lower label D satisfies
D_j!=0. If B is a canonical upper label, then for each j=2,3 some other
canonical upper label U satisfies U_j!=0.

In particular, additional lower labels all supported on vertices 3,4
cannot complete B. The result also recovers the exclusion when all of
them are supported on vertices 1,2. The same support restrictions hold
for an upper completion. Partners covering both interior vertices are
not excluded by this result.

## A finite family test

We use the canonical-boundary dictionary in
[Claim 4](../CLAIMS.md#4-asais-conjecture-is-a-canonical-semibrick-pair-thick-generation-problem).
For a bicompact torsion pair (T,F), its finite canonical semibricks
D,U satisfy

    T=T(D),       F=F(U),       Hom(D,U)=0.

Here T(D) is closure under finite sums, quotients and extensions, while
F(U) is closure under finite sums, submodules and extensions. Every
nonzero object of F(U) maps nontrivially to some U in the finite set U:
take a nonzero final submodule-filtered quotient and then its embedding
into a finite sum of the U. Dually, every nonzero object of T(D)
receives a nonzero map from some D in D.

For a fixed finite module M and a polynomial one-parameter family X_t,
the Hom spaces in either direction are kernels of finite matrices with
polynomial entries in t. If such a Hom space is zero at t=0, it is
zero except at finitely many parameters. Indeed, a maximal-rank minor
which is nonzero at zero remains nonzero away from its finite zero set.
Finitely many fixed modules impose only finitely many exceptions in total.

This elementary rank test will supply an actual nonzero finite object
in both Hom-perpendiculars of a proposed finite pair. It requires no
classification of open or rigid modules.

## Proper quotient pencils for lower labels

For j=2 or 3 and t in C, define X_t^(j) with k at vertices 1,...,j
and zero elsewhere. On arrows internal to this prefix put

    e_i=1,       x_i=t,       y_i=v_i=0.

All remaining arrow maps are zero. These are A-modules. The quadratic
commutation relations hold, the inverse relations vanish, and every
cubic path acts as zero because the support has at most three vertices.
This verification applies to both versions of A.

The module X_0^(j) is a quotient of B, obtained by removing the final
vertices. For t!=0,

    Hom_A(B,X_t^(j))=0.                                    (1)

Indeed, the first x-arrow equation kills the first component of a map,
and the e-arrow equations then kill all its components. Each X_t^(j)
is nonzero and is a brick, since its identity e-arrows force a common
scalar endomorphism.

For any A-module D with D_j=0,

    Hom_A(D,X_t^(j))=0               for every t.            (2)

The component of a map at j is zero. Moving backwards along the identity
e-arrows of the target forces the components at j-1,...,1 to be zero
as well. No restriction on D outside the prefix is needed.

Suppose B belongs to the lower canonical semibrick and every other
lower label has zero j-component. Equations (1)--(2) put X_t^(j) in F
for every nonzero t. For every upper label U, Hom(B,U)=0. Since
B surjects onto X_0^(j), precomposition gives

    Hom_A(X_0^(j),U)=0.

The finite family test therefore gives a nonzero parameter t for which
Hom_A(X_t^(j),U)=0 for every upper label. This contradicts the nonzero
map property of F(U). The asserted lower-boundary restriction follows.

More generally, the same argument shows that at least one other lower
label must map to X_t^(j) for generic t. Nonvanishing of its j-component
is a necessary consequence, not a sufficient test for a completion.

## Proper submodule pencils for upper labels

For j=2 or 3 define Y_t^(j) on vertices j,...,4 by the same internal
arrow values e_i=1, x_i=t, y_i=v_i=0. These are again nonzero bricks
over either algebra. Now Y_0^(j) is a submodule of B. For t!=0,

    Hom_A(Y_t^(j),B)=0.                                    (3)

The x-arrow equation kills a component, and the identity e-arrows
identify all the components of the map. If U_j=0, then

    Hom_A(Y_t^(j),U)=0               for every t,            (4)

because a map is determined by its component at the generating vertex j.

Suppose B is an upper canonical label and all other upper labels have
zero j-component. For every lower label D, inclusion into B gives
Hom_A(D,Y_0^(j))=0. Outside finitely many parameters this remains zero
simultaneously for all lower labels. At a nonzero such parameter,
Y_t^(j) belongs to F, while (3)--(4) give zero Hom to every upper label.
This is the same contradiction and proves the upper-boundary assertion.

No identification of A with its opposite is used. In particular, the
argument for A^+ does not replace its right-inverse relation by the
different left-inverse presentation.

## Canonical implications

The localization construction still supplies no bicompact counterexample.
The new obstruction excludes all completions whose other labels omit
either interior vertex, on either boundary. It strengthens the current
map of this construction without adding a new catalog claim for a closed
route. Other partners, including collections covering both interior
vertices, remain possible. No full campaign node is settled.

This proof is symbolic. It needs neither a finite module census nor
the finite path-space computations used for the earlier truncated-projective
completion exclusion.
