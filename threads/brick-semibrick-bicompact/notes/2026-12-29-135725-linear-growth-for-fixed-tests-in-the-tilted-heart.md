# Uniform growth for every fixed test in the tilted heart

Date: 2026-12-29T13:57:25+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the algebraically closed [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md),
the strict cut (t,f) and separator θ. Write |Y| for the dimension of
an ordinary finite module Y, p(Y)=|θ[Y]| and

    q(Y) = p(tY) + p(fY),

using its torsion submodule and torsion-free quotient. Thus q=p
on either side of the cut. Let h=f[1]∗t be the tilted heart and
write hom_D for dimension in the bounded derived category.

For **each** nonzero M∈h there is a constant C_M>0 such that for
every finite ordinary Y one has both bounds

    |Y| ≤ C_M (q(Y) + hom_D(M,Y[1])),
    |Y| ≤ C_M (q(Y) + hom_D(Y,M)).                               (1)

For example, along any sequence of modules on either side of the
cut with p(Y)=o(|Y|), and for any fixed nonzero U∈f and P∈t, each of

    hom(U,Y),   ext¹(Y,U),   hom(Y,P),   ext¹(P,Y)

is at least a fixed positive multiple of |Y| on a tail. The same
holds for Y of arbitrary sign with q(Y)=o(|Y|).

## Fixed objects of one sign

First take Y in t or f. For each fixed T∈t and F∈f,

    hom(T,Y) ≤ C_T p(Y),            hom(Y,F) ≤ C_F p(Y).          (2)

Indeed if Y∈t, the image I of evaluation from copies of T has
p(I)≤p(Y), since I and Y/I lie in t. It has a filtration by
quotients of T using successive summands. Nonzero such quotients
have p at least a fixed positive multiple of dimension, by
strictness and the finite list of composition classes for
quotients of T. Thus |I|≤C p(Y), and hom(T,Y)≤|T| |I|. If Y∈f
the Hom vanishes. The second argument is dual, using the image
of Y in a sum of copies of F by a basis of all maps to F.

For a sufficiently long negative label U and sufficiently long
positive label P, the [singleton versions of the two finite orders](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md)
give functorially finite torsion classes

    g = t ∨ tors U,          d = t ∩ {}^⊥P.

Take a finite generator G for g and a finite cogenerator H for
d^⊥. The module G has a fixed filtration by quotients of U and
members of t, while H has a fixed filtration by subobjects of
P and members of f. Consequently

    hom(G,Y) ≤ C(hom(U,Y) + p(Y)),
    hom(Y,H) ≤ C(hom(Y,P) + p(Y)).

The g-radical of Y is an image of copies of G, hence has
dimension at most |G| hom(G,Y). Its quotient vanishes if Y∈t.
If Y∈f this quotient belongs to g^⊥ and has p at most p(Y)
since the g-radical is then in f as well. Every member of g^⊥
has dimension bounded by a constant times its p, using the
filtration by subobjects of one finite cogenerator in f.
Dually the d^⊥-quotient embeds into copies of H, and the
d-radical has dimension bounded by a constant times p(Y).
This proves

    |Y| ≤ C(p(Y) + hom(U,Y)),
    |Y| ≤ C(p(Y) + hom(Y,P)).                                     (3)

The same estimates hold for any fixed negative or positive label.
Indeed a fixed negative embeds into a sufficiently long negative
U by the [long-label estimates](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
The cokernel lies in t by the label property of U. Restriction
of maps from U thus loses at most a constant times p(Y) by (2).
Dually one uses a surjection onto a fixed positive.

## First extensions

For any fixed positive P choose a negative label U with p(U)<p(P)
and Ext¹(P,U) nonzero. Such U exist by the same long-label
estimates applied to P∈h and the decay of p on labels.
A nonsplit extension E of P by U lies in t. Indeed if it has a
nonzero f-quotient, the map from U to this quotient must be
nonzero, hence monic. Its t-radical would therefore embed into
P, either zero or splitting the sequence. Both are impossible,
the first by θ[E]>0. Thus

    hom(U,Y) ≤ hom(E,Y) + ext¹(P,Y)

gives the required estimate for ext¹(P,Y) by (2) and (3).
Dually choose for each fixed negative U a sufficiently long P
with p(P)<p(U) and a nonsplit extension E of P by U. It lies in
f by the dual argument. Use

    hom(Y,P) ≤ hom(Y,E) + ext¹(Y,U).

For any nonzero T∈t take a filtration by positives. Its first
term P gives hom(Y,T)≥hom(Y,P). Its last
factor P′ has kernel K∈t in the quotient map from T, so

    ext¹(T,Y) ≥ ext¹(P′,Y) − hom(K,Y).

This gives the same estimates with T in place of P. The
filtration of a nonzero F∈f by negative labels gives the dual
statements.

## Passage to the heart and to arbitrary Y

Write an arbitrary nonzero M∈h in a short exact sequence in h

    0 → F[1] → M → T → 0.

If T≠0, then Ext¹(T,Y) injects into Hom_D(M,Y[1]). If T=0
the latter space is Hom(F,Y). Dually if F≠0, then Ext¹(Y,F)
injects into Hom_D(Y,M), and for F=0 one uses Hom(Y,T).
This proves (1) on either side of the cut.

Finally use 0→tY→Y→fY→0. Hom_D(M,tY[1]) injects into
Hom_D(M,Y[1]) since Hom_D(M,fY)=0. The first bound thus
controls |tY|. The dimension of Hom_D(M,fY[1]) is then
bounded by hom_D(M,Y[1])+hom_D(M,tY[2]), with the second
term at most a constant times |tY| by a fixed projective
resolution of M truncated in the relevant degrees. This
controls |fY| as well. The dual argument uses the injection
Hom_D(fY,M)→Hom_D(Y,M) and a fixed injective resolution of M.

## A consequence for partial extensions

Use [the orthogonal lists](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md)
and [the completion](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md).
Take a fixed nonempty positive list 𝒫, W=Filt 𝒫 and a module
A∈f with Hom(A,W)=0 and completion Â∈t. Recall that

    0 → A → Â → J_A → 0

is universal for extensions from W and Ext¹(W,Â)=0. The latter
vanishing follows by quotienting any extension of a W-object by
Â further by A. The resulting W-extension of that object by J_A
splits, since representability gives a retraction to J_A. Use
also injectivity of Ext¹(W,Â)→Ext¹(W,J_A) by universality.

Fix P∈𝒫. Applying (1) to A and Â with M=P gives

    |A| ≤ C p(A),             |Â| ≤ C p(Â).

In particular, if A≠0 then both p(A) and p(Â) are at least a
fixed positive multiple of p(J_A)=p(A)+p(Â). Indeed |J_A| is
at most a constant times |A| by testing representability on a
fixed projective generator of W. The constants here may depend
on the chosen list 𝒫.

## Two varying arguments

For comparison, if q(X)/|X| and q(Y)/|Y| both tend to zero, then

    (hom(X,Y)+ext¹(X,Y)) / (|X||Y|) → 0.                         (4)

Indeed combine the positive and negative filtrations of each
module. The sum of p over its factors is q. For each fixed
length cutoff, the factors through that length account for an
asymptotically negligible proportion of total dimension, since
strictness bounds their p away from zero. Both Hom and Ext¹
dimensions are subadditive along filtrations in either variable.
On pairs involving a short factor use the crude bound by a fixed
multiple of the product of dimensions. On the remaining pairs
apply [uniform subquadratic growth for long labels](2026-12-20-045701-uniform-subquadratic-first-extensions-on-the-tail.md).
Taking the cutoff arbitrarily large proves (4).
