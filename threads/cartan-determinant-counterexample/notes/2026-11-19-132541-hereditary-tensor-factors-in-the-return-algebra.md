# A hereditary tensor factor and a free cycle in return homology

Date: 2026-11-19T13:25:41+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

A hereditary algebra with a negative Euler pairing can reverse the
ordinary determinant calculation for a tower. The following return
calculation tests actual extensions after this change.

## Cochains for a specified extension class

Write A for a square-zero extension of Gamma by the external tensors
X_a tensor Y_a. Use right modules and let DX_a denote the vector-space
dual. Work in the dg category C of bar cochains of the modules Y_a,
DX_a. Its morphisms in degree n are normalized cochains on n algebra
entries with the two module endpoints, and composition is the bar cup
product. The extension components are closed degree-two arrows
alpha_a from DX_a to Y_a. Indeed the normalized Hochschild cochains
with coefficient X_a tensor Y_a = Hom_k(DX_a,Y_a) are exactly these
two-endpoint cochains. Take the augmented dg algebra with vertex
algebra k^m and reduced (a,b)-block

    C(Y_a,DX_b), placed two cohomological degrees higher.

The product of composable cochains f,g through vertex b is the cup
composition g alpha_b f (use the opposite algebra if indexing products
in traversal order). This shift is even, so the differential and
Leibniz rule agree with the unshifted Hom complexes. The linear dual
of its reduced bar, with the usual suspension signs, is precisely the
raw return model: the linear piece gives the two-endpoint bar
differential and dualizing the displayed composition splits a bar by
one insertion of alpha_b. In particular the binary operation includes
the specified class as well as the endpoint modules.

One may compute this algebra in dg Hom complexes on projective
resolutions. For bar resolutions a cochain acts by evaluating on a
prefix, leaving the suffix as a bar resolution of its target; this
respects composition by deconcatenation. Composing with augmentation on
the target is the identity on the cochains and a quasi-isomorphism on
Hom complexes by projectivity of the source resolution. To compare
with bounded projective resolutions one can split off the contractible
summands of projective resolutions over a finite-dimensional algebra.
Endomorphisms of resolutions preserving these summands give quasi-
isomorphisms on every Hom block, both to all maps and to maps of the
minimal resolutions. The same construction applies to a collection of
objects by using the corresponding splittings in all blocks.

A dg quasi-isomorphism on these Hom blocks induces an augmented
quasi-isomorphism on the displayed algebra with corresponding cocycles.
Changing a representative alpha to alpha+dh has the same effect up to
zigzag: tensor the Hom complexes with simplicial cochains on the
interval (with cup product), using alpha times 1 plus the differential
of h times the vertex-1 zero-cochain. The two endpoint maps recover
the desired classes and induce quasi-isomorphisms. Equivalently one may
use the induced minimal models of the augmented algebras. Their reduced
cohomology starts in degree two; the connected bar dual of a minimal
model therefore has generators in strictly positive degrees and computes
return homology. For precision in comparing nonconnective resolution
Hom complexes, the ordinary bar itself preserves augmented quasi-
isomorphisms by its exhaustive word-length filtration (use finite
length truncations and exact filtered colimits before taking the vector
space dual). At the connective endpoints each total degree contains
only finitely many word lengths. This avoids an assumption of finite
global dimension on A.

## A change of base that cannot kill an existing cycle

Let Gamma = Lambda tensor_k P, Lambda split basic of finite global
dimension, P split basic hereditary, and take the right endpoint modules

    Y_a = Y'_a tensor L_a,     DX_b = Z'_b tensor M_b.

Suppose the L_a and M_b are drawn from a collection of pairwise
Hom-orthogonal bricks over P with scalar endomorphisms, allowing
repeats. Draw an edge a->b whenever both

    Hom_Lambda(Y'_a,Z'_b) != 0,     Ext^1_P(L_a,M_b) != 0.

If this graph has an oriented cycle, **every** square-zero extension
with these endpoint modules has infinite global dimension.

To prove this, take tensor products of bounded projective resolutions.
The Hom complexes factor as tensor products of the two dg Hom
categories by the elementary Hom formula on finite projectives.
For the hereditary factor choose length-one resolutions for distinct
bricks, identities in degree zero, and cocycle representatives for
Ext^1 in degree one. Their composites in degree two are zero already
on these resolutions, so these spaces form a dg subcategory
quasi-isomorphic on Hom complexes. Use the same resolution for a repeat.
The cochain model now has a second grading p (hereditary Ext degree)
equal to zero or one. Its linear differential preserves p. Cocycles
alpha may be chosen as sums of terms with p=0 or p=1; no homogeneity
of alpha is assumed. A nonzero cochain product through alpha has output
p equal to the sum of its input indices plus the index of that component
of alpha. In the transferred minimal model every tree has this same
property, with the sum of the indices of all its insertions: choose
linear contractions preserving p. In particular a tree with at least
two inputs of p=1 always vanishes.

In the dual minimal return algebra kill all generators except the
p=1 generators dual to the two spaces on the displayed edges, more
precisely to their tensor product. This gives a dg map onto the free
path algebra on those generators with zero differential: a term in a
generator differential surviving the projection would have at least
two p=1 letters. The chosen generators have return degree two and are
cycles because the differential is decomposable and lowers degree.
The map is therefore surjective on homology. Repeating an oriented
cycle gives unbounded Tor over A by the return bar identity.

## A 1348-dimensional mixed example

Use the two-character cubic tower Lambda of the
[ten-step construction](2026-11-19-130653-two-character-cubic-tower-has-a-degree-four-loop.md),
but keep only levels 0..8 (field of characteristic different from 2).
Its interval dimensions are the cumulative counts of the six basis
degrees 0,1,2,4,5,6. Thus dim Lambda=140. The inverse-Cartan sum on
the thin modules is [z^8] 1/((1+z^4)(1-z³))=1. For P take the
three-arrow Kronecker algebra; the thin module L with arrow maps
(1,0,0) has End(L)=k, Ext^1(L,L) of dimension two, and Euler pairing
-1 (the two-term hereditary resolution has dimensions 2 and 3 in the
self-Hom complex). Put L_a=M_b=L throughout and choose the two reciprocal
tower pairs as above, so Y'_a and Z'_a are distinct point characters
while Y'_1=Z'_2 and Y'_2=Z'_1. All four full modules are thin on 18
vertices. The directed tensor base has determinant one and inverse-
Cartan sum -1 by Kronecker multiplication. Adding the two external
summands gives dimension 140*5+2*18²=1348, determinant 1+2(-1)=-1.

There are actual mixed extension classes. For distinct point characters
the truncated resolution in the cited note at 8 gives a first Ext
class from (i,j)=(0,1), and a second Ext class from (2,0). Thus in
each external summand the Kunneth decomposition of Ext² permits the
sum of a nonzero Ext²_Lambda tensor End_P class and a nonzero
Ext¹_Lambda tensor Ext¹_P class. The two cohomology components are
independent. Even with both active, the graph has arrows in both
directions; their products survive for every cocycle. In this construction
the hereditary factor changes the Cartan sign and also supplies the
classes preventing finite global dimension.
