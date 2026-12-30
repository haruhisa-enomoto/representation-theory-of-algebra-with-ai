# The Gorsky--Williams JHP conjecture over algebraically closed fields

Date: 2026-09-06T15:49:16+09:00
Agent: codex
Status: proved/agent

## Theorem and scope

Let A be a finite-dimensional algebra over an algebraically closed field k.
Use finite-dimensional right modules and the inherited exact structures on
torsion classes. Suppose every functorially finite torsion class has the
Jordan--Hölder property (JHP). Then:

1. A is tau-tilting finite, and every torsion class is functorially finite
   and has JHP.
2. Every brick B is uniserial. Its socle is a simple S occurring exactly
   once as an ambient composition factor of B. Every nonzero submodule of
   B is a brick.
3. Two maximal green sequences have the same set of brick labels if and
   only if they are equivalent under deformations across squares.

Part 3 proves Gorsky--Williams Conjecture 3.26 at the selected scope of all
finite-dimensional algebras over algebraically closed fields, in every
characteristic. The original statement has Artin scope; that extra
non-algebraically-closed scope is not claimed here. Part 1 was established
in the [preceding note](2026-09-06-141413-jhp-torsion-classes-force-tau-tilting-finiteness.md).
We prove the additional assertions below and give the square-equivalence
argument explicitly.

A relative simple of a torsion class T is a nonzero B in T with no nonzero
proper submodule in T. Quotients automatically belong to T. Every object of
T has a finite relative composition series, by induction on ambient length.
Write v(X) for the vector of ambient simple composition multiplicities of X.
After basic Morita reduction these are the usual dimension vectors.

## 1. A basis supplied by JHP

Let T be a functorially finite JHP torsion class, and let J be its support,
the set of ambient simple isomorphism classes occurring in its objects.
The vectors of the relative simples of T form a basis of the rational
coordinate space Q^J.

Indeed T=Fac M for a basic support tau-tilting module M, and Enomoto's
criterion gives exactly |M| relative simples. The support tau-tilting
summand count is |M|=|J|. To check that this count gives a basis in the
ambient coordinate space, first note that every vector of an object of T
is a sum of vectors of relative simples. Next choose an ordinary composition
series 0=X_0 < X_1 < ... < X_l=X of any X in T. Every X/X_i belongs to T,
and

    v(X_{i+1}/X_i) = v(X/X_i) - v(X/X_{i+1}).

Thus the span contains each coordinate vector corresponding to a simple
occurring in X. Varying X gives all of Q^J. There are exactly |J| spanning
vectors, so they are a basis. This argument uses ordinary composition
series only through quotients; it never assumes their submodules lie in T.

## 2. A relative simple has a socle occurring only once

Let B be relative simple in the class T of Section 1. Let f:Q^J -> Q be
the coordinate functional which is 1 on v(B) and 0 on the vectors of all
other relative simples. If Q is a proper quotient of B, then Q belongs
to T and every relative composition factor of Q has ambient length smaller
than B. In particular B cannot occur, so f(v(Q))=0.

Take an ordinary composition series 0=B_0 < B_1 < ... < B_l=B, and put
S=B_1. Since f(v(B))=1 and f(v(B/B_1))=0, we have f(v(S))=1.
For each i>=2, both B/B_{i-1} and B/B_i are proper quotients, so

    f(v(B_i/B_{i-1}))=0.

Consequently S occurs exactly once in B: no later composition factor can
be isomorphic to S. Also the socle is simple. If it contained another
simple submodule S' disjoint from S, apply the same argument using a series
starting at S': it gives f(v(S'))=1. But S' occurs in B/S, whose ordinary
composition factors all have f-value zero, a contradiction.

Hence Soc(B)=S and [B:S]=1. This strengthens the uniformity assertion of
the preceding note. It applies to any relative simple of a functorially
finite JHP torsion class, not only to cover labels.

By Part 1, T(B)=Filt(Fac B) is functorially finite for every brick B.
The proof in the preceding note that a brick is relative simple in T(B)
therefore applies, and every brick has the property just established.

## 3. Maps between submodules of such a brick

Let B have simple socle S with [B:S]=1. Every nonzero submodule U contains
S, since finite length makes S essential in B. If U,V are nonzero
submodules, a map h:U -> V that kills S must be zero: a nonzero image in V
would contain S, whereas it would be a quotient of U/S, which has no S
composition factor. Thus restriction to S is injective:

    Hom_A(U,V) -> End_A(S)=k.

In particular End_A(U)=k, so U is a brick. Furthermore Hom_A(U,B) is
one-dimensional, spanned by the inclusion. Composing any nonzero U -> V
with V -> B gives a nonzero scalar multiple of U -> B. It follows that
U is contained in V. Conversely containment gives a nonzero map. Hence

    Hom_A(U,V) != 0  if and only if  U is contained in V.

Here algebraic closedness is used through End_A(S)=k. We do not silently
extend this argument to nonsplit Artin algebras.

## 4. Incomparable submodules contradict global JHP

Suppose a brick B were not uniserial. Choose incomparable nonzero submodules
U,V, and write K=U intersect V and N=U+V. Section 3 shows that U,V are
nonisomorphic Hom-orthogonal bricks. Both contain S=Soc(B), so K contains S.
Since [B:S]=1, the proper quotients U/K and V/K have no S composition factor.

Let T be the smallest torsion class containing U,V. By Part 1 it is
functorially finite and has JHP. The objects U and V are relative simples
of T. For completeness, any nonzero object of T=Filt(Fac(U direct-sum V))
receives a nonzero map from U or V, by its first nonzero Fac term. If such
an object embeds into U, composition from V is impossible by Hom-orthogonality,
while composition from U gives an invertible endomorphism, forcing the
subobject to be all of U. The same argument works for V.

All terms of the following two exact sequences belong to T:

    0 -> U -> N -> V/K -> 0,
    0 -> V -> N -> U/K -> 0.

Here N is a quotient of U direct-sum V, and the two quotients are in T by
quotient closure. Refining the first sequence gives a relative composition
series of N containing U. Refining the second gives V and relative factors
of U/K, none of which can be U, since U contains S but U/K has no S
composition factor. These series contradict JHP.

There are therefore no incomparable submodules of B: every brick is
uniserial. This proves Part 2.

## 5. From uniserial bricks to square-equivalence

We recall and audit the extension argument underlying the earlier
[uniserial-extension criterion](2026-08-17-102349-gorsky-williams-jhp-partial-theorems.md).
A maximal green sequence is represented by a maximal backwards Hom-orthogonal
sequence C_1,...,C_r of bricks: Hom(C_j,C_i)=0 for j>i. Equivalent maximal
green sequences have the same brick set. For the converse we use the
following insertion argument.

Suppose L=C_i and D=C_k with i<k are Hom-orthogonal in both directions and
there is a nonsplit exact sequence

    0 -> L -> M -> D -> 0.

The extension lemma of Gorsky--Williams makes M a brick, so Part 2 makes it
uniserial. We claim M already occurs strictly between L and D.

If it occurs, the injection and projection force that position by backwards
Hom-orthogonality. Suppose it does not. Let I be the indices j with
Hom(C_j,M)!=0 and O those h with Hom(M,C_h)!=0. We have i in I and k in O.
Every j in I is <k: for j>k, composition to D vanishes and factors the
nonzero map through L, a forbidden map to C_i. For j=k, a nonzero
composition to D is invertible and splits the extension, while a zero
composition gives a forbidden map D -> L. Dually every h in O is >i.

If max I < min O, M can be inserted between these positions, contradicting
maximality. Otherwise choose j in I and h in O with h<=j and nonzero maps
l:C_j -> M and n:M -> C_h. Then i<h<=j<k. The submodules im(l), L, and
ker(n) are comparable because M is uniserial. If im(l) were contained in L,
there would be a forbidden map C_j -> C_i. If L were contained in ker(n),
there would be a forbidden map C_k -> C_h. Consequently

    ker(n) is properly contained in L, which is properly contained in im(l).

Thus n l is nonzero. If h<j, this contradicts backwards Hom-orthogonality.
If h=j, n l is an invertible endomorphism of C_j, making C_j a direct
summand of the brick M. Then M is isomorphic to C_j, contrary to the
assumption that M does not occur. This also checks the coincident-obstruction
case explicitly. The insertion claim follows.

Now consider two maximal green sequences with the same brick set. If their
orders differ, choose an adjacent inverted pair X,Y in the first sequence,
with Y before X in the second. The two orders imply both Hom(X,Y)=0 and
Hom(Y,X)=0. If Ext^1(X,Y)!=0, choose a nonsplit extension

    0 -> Y -> M -> X -> 0.

The insertion claim forces M into the second sequence between Y and X.
It therefore belongs to the first sequence as well. But its injection and
projection force Y before M before X there too, contradicting X before Y.
Hence Ext^1(X,Y)=0. The Gorsky--Williams brick square criterion permits
swapping this adjacent pair across a square. The swap decreases the number
of inversions relative to the second sequence. Repeating finitely many
times transforms the first sequence into the second. This proves Part 3.

## Sources and proof audit

The new steps are Sections 1--4. Part 1 is the previously recorded argument
using Cao and Demonet--Iyama--Jasso; their precise versioned-source locators
are in the preceding note. Section 5 audits and applies the existing
uniserial-extension criterion, including the case of coincident incoming
and outgoing insertion obstructions.

- Haruhisa Enomoto, *The Jordan-Hölder property and Grothendieck monoids of
  exact categories*, arXiv:1908.05446v3; Adv. Math. 396 (2022), 108167.
  Local `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`,
  lines 1392--1400, corollary `tautilting`: JHP for T=Fac M is equivalent
  to the relative-simple count |M|. The ambient-vector basis in Section 1
  is proved here from that count and quotient closure.
- Takahide Adachi, Osamu Iyama, and Idun Reiten, *Tau-tilting theory*,
  arXiv:1210.1036v4. Local `source/TAUTILTING5.tex`, lines 215--220:
  tau-tilting and support tau-tilting definitions; lines 641--655,
  proposition `sincere`: tau-tilting modules are sincere. Together these
  justify |M|=|support M|. The torsion-class correspondence is also
  quoted in GW at lines 380--387 of the source below.
- Mikhail Gorsky and Nicholas J. Williams, *A structural view of maximal
  green sequences*, arXiv:2301.08681v3. Local
  `references/items/arxiv/2301.08681v3/source/2023-04-25.tex`:
  Conjecture 3.26 at lines 1144--1148; nonsplit Hom-orthogonal brick
  extensions at lines 830--855; the brick square criterion at lines
  870--881; the Nakayama insertion and comparison proofs at lines
  1916--1948, whose use of uniseriality is isolated in Section 5.

The local catalog and versioned primary sources were used. The previous
turn's forward-citation and focused public search found no matching general
resolution but did not certify novelty. This proof is recorded as an agent
proof, not a publication-novelty verdict or an owner-checked result.

The authoring-agent audit checked the support count, spanning via quotients,
positivity of relative composition multiplicities, exclusion of repeated
socle factors, scalar restriction of submodule maps, relative simplicity of
the generating semibrick, both competing composition series, and both
insertion-obstruction cases. The known hereditary incoming fork passes the
socle-once condition but is excluded exactly by Section 4; it therefore
remains a useful check that Section 4 uses more than uniformity. No finite
computation is being promoted to infinite scope, and no new data output
was produced.

## Canonical implications

Strengthen paper-conjecture-resolutions Claim 38 to the present theorem,
retaining its independently useful local and left-finite assertions. Claim
13 retains its arbitrary split-field positive cases and its JHP-free
extension criterion, while Claim 27 retains its local Artin-scope cover
transition theorem. Neither is subsumed in its complete stated scope.

The eleventh target of the union campaign is resolved positively at its
selected algebraically closed field scope. The total becomes eleven
resolutions, eight positive and three negative. General Artin scope remains
open. No manuscript editing or new thread is part of this checkpoint.
