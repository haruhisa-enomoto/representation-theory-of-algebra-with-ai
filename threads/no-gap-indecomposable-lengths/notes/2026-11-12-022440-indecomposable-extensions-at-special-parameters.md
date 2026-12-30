# Indecomposable extensions at special parameters

Date: 2026-11-12T02:24:40+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Statement

Let k be algebraically closed, in any characteristic, and let A be the
Kronecker algebra with arrows a,b:x→y. Use column-vector representations,
viewed as left modules. For n≥1 define P_(n−1) by

    (P_(n−1))_x=k^(n−1),   (P_(n−1))_y=k^n,
    a(v_i)=e_i,            b(v_i)=e_(i+1)  (1≤i<n).

Let S_x be the simple at x. Then:

1. Both P_(n−1) and S_x are accessible and indecomposable, of lengths
   2n−1 and 1.
2. Ext¹_A(S_x,P_(n−1)) is a vector space of dimension n+1, naturally
   identifiable, after the indicated choices, with homogeneous binary
   forms of degree n.
3. A nonzero extension has indecomposable middle term precisely when
   its binary form is a nonzero scalar times the nth power of one
   linear form.
4. The indecomposable-middle-term locus has dimension two. For n≥2 it
   is not open and contains no nonempty open subset of the extension
   space. Its codimension is n−1, and a dense open set of extensions
   has middle term a direct sum of n pairwise nonisomorphic modules
   of length two.

Thus existence of an indecomposable middle term does not imply generic
indecomposability, even for fixed accessible indecomposable end modules
and with a simple quotient. The extension spaces here are ordinary
linear spaces, without equations imposed by additional relations.

## 1. Coordinates on the extension space

Every extension

    0 → P_(n−1) → M → S_x → 0

has vertex spaces k^n,k^n. Choose a lift v_n of the specified quotient
basis. The first n−1 arrow columns are fixed as above, and the last
columns are arbitrary vectors a(v_n),b(v_n) in k^n.

Changing the lift by Σ_(i<n)c_i v_i adds Σc_i e_i to a(v_n) and
Σc_i e_(i+1) to b(v_n). There is therefore a unique normalized
representative with

    a(v_n)=s e_n,    b(v_n)=Σ_(j=1)^n b_j e_j.

These n+1 coordinates are linear coordinates on Ext¹. Equivalence of
extensions fixes both end modules, so only the changes of lift just
described are being divided out. At the origin the extension splits.

Write A_M,B_M for the two n×n arrow matrices. Expanding in their last
column gives

    q_M(z,w)=det(z A_M+w B_M)
      =s z^n+Σ_(j=1)^n (−1)^(n+j)b_j z^(j−1)w^(n−j+1).

The monomials displayed form a basis of the degree-n binary forms.
Consequently the determinant is a linear isomorphism from this
extension space to that space of forms. In particular every nonzero
extension has a regular matrix pencil: some linear combination of
its two arrows is invertible.

## 2. The pencil has one Jordan block at each eigenvalue

For any (z,w)≠(0,0), the first n−1 columns of z A_M+w B_M are

    z e_i+w e_(i+1),  1≤i<n.

They are linearly independent. If z≠0 this follows successively from
rows 1 through n−1; if z=0 it follows from rows 2 through n.
Thus every nonzero pencil combination has nullity at most one.

For a nonzero extension choose an invertible pencil combination C
and an independent combination D. After this invertible change of
arrow coordinates, and a change of basis at y, the representation
has arrows I,T, where T=C^(-1)D. Changing arrow coordinates preserves
the endomorphism equations, direct-sum decompositions, and submodule
lattice. Each eigenspace of T has dimension at most one, by the
previous paragraph. Over k, T therefore has exactly one Jordan block
for each of its distinct eigenvalues.

The endomorphism algebra of (I,T) is the centralizer of T. Distinct
generalized eigenspaces give its direct-sum decomposition. For a
single Jordan block of size n the centralizer is k[t]/(t^n), which is
local. Hence M is indecomposable exactly when T has one eigenvalue,
equivalently when q_M has a single projective root of multiplicity n.
This proves the binary-form criterion. More generally, the distinct
linear factors of q_M correspond to the indecomposable summands of M,
whose lengths are twice their factor multiplicities.

## 3. Geometry in every characteristic

In the projective space of binary forms, the locus just obtained is
the image of

    P¹ → P^n,    [a:b] ↦ [(az+bw)^n].

It is a closed irreducible curve: the map is projective, nonconstant,
and two forms in its image have the same projective class only if
their unique projective roots agree. These facts remain valid when
the characteristic divides n; the map may be inseparable, which
does not change the dimension of its image.

Its affine cone has dimension two. Removing the vertex gives exactly
the indecomposable-middle-term locus. For n≥2 its closure is a proper
closed subset of the (n+1)-dimensional extension space, so it contains
no nonempty open subset and is itself not open.

Binary forms with n distinct projective roots constitute a nonempty
open subset in every characteristic: choose n distinct points of P¹
and multiply the corresponding linear forms. The block description
then gives n pairwise nonisomorphic length-two summands.

For n=2 the formula is particularly explicit:

    A_M = [1 0; 0 s],    B_M = [0 b_1; 1 b_2],
    q_M = s z²+b_2 zw−b_1 w².

The indecomposable locus is

    {b_2²+4s b_1=0} \ {(0,0,0)}.

In characteristic two its reduced support is the plane b_2=0 with
the origin removed. It is still a proper subset of the three-dimensional
extension space.

## 4. Accessibility and the Gabriel–Roiter distinction

For completeness, P_m is indecomposable without invoking the
classification of Kronecker modules. Write its arrows as the first
and last coordinate inclusions k^m→k^(m+1). If (X,Y) is an
endomorphism, the equations Y a=a X and Y b=b X agree on the
overlapping columns. The first-row and last-row boundary equations
kill the off-diagonals of X, and the overlap equations make all its
diagonal entries equal. They then determine Y as the same scalar.
Thus End(P_m)=k. The case m=0 is the simple S_y.

Let R_m=(k^m,k^m;I,J_m), with J_m e_i=e_(i+1) and J_m e_m=0.
Its endomorphism algebra k[J_m] is local. For m≥1, P_m has quotient
R_m by the simple submodule k e_(m+1) at y, and R_m contains P_(m−1)
as the submodule with source span(e_1,…,e_(m−1)) and full target.
The latter submodule has codimension one. Starting with P_0=S_y,
these two operations prove accessibility of every R_m and P_m.

The examples do not refute an assertion restricted to Gabriel–Roiter
inclusions. In fact, for n≥2 none of the indecomposable extensions
above has P_(n−1) as a Gabriel–Roiter submodule. Every nonzero source
vector of P_(n−1) has linearly independent a- and b-images: the two
shifted coordinate vectors cannot be proportional. Consequently
P_(n−1) has no indecomposable submodule of length two. Its
Gabriel–Roiter measure therefore contains 1 but not 2.

On the other hand, every indecomposable middle term in the theorem
contains a length-two indecomposable: use the eigenvector line of T
in the coordinates (I,T). Its measure is {1,2}, which exceeds the
measure of P_(n−1) in the Gabriel–Roiter ordering. Thus P_(n−1)
does not have maximal measure among the proper submodules.

## 5. What Gabriel–Roiter decomposition supplies

Ringel, *The Gabriel–Roiter Measure*, Section 2, Corollaries 2–3,
proves that the quotient by a Gabriel–Roiter submodule is
indecomposable. The proof uses the measure's direct-sum property:
every intermediate proper submodule splits over the Gabriel–Roiter
submodule; a decomposable quotient would then split the whole module.
This ingredient satisfies the campaign's dependency boundary. Source:
[author's preprint](https://www.math.uni-bielefeld.de/~ringel/opus/gr.pdf),
printed page 5; local derivative
`references/derived/text/ringel-gabriel-roiter-measure-ocr.ocr.txt`,
lines 211–236, with the main property and its proof on preceding pages.

It follows that every nonsimple indecomposable is an extension of two
smaller indecomposables. Recursing produces a binary decomposition
tree, but this alone does not shorten by one. For example, suppose
length n≥2 is missing and some indecomposable has length greater
than n. Descend in that tree to a minimal node whose length exceeds
n. Its two children have lengths at most n−1. This only locates an
indecomposable in the interval [n+1,2n−2]; it gives no contradiction
when n≥3. For n=2 the interval is empty, so that special case does
follow from the decomposition.

To use this route for the general target, one still needs a theorem
that interpolates lengths using the additional Gabriel–Roiter
condition, or an existential replacement construction that achieves
the same effect. No such theorem is proved here. Generic
indecomposability cannot be inferred merely from accessible end
modules and the existence of one indecomposable extension.

## Canonical implications

The general independent-proof campaign remains unresolved. The note
rules out a generic-extension shortcut in arbitrary size and isolates
the stronger condition that a Gabriel–Roiter approach would have to
exploit. This is a symbolic proof; no computation or data file was
produced. It is a route obstruction, not an additional no-gap class
or a counterexample to no-gap.
