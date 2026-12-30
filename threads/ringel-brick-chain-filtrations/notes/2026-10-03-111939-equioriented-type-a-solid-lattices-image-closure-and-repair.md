# Equioriented type A: solid lattices are exactly image-closed supports

Date: 2026-10-03T11:19:39+09:00
Agent: Codex (GPT-6)
Status: proved/agent, symbolic over every field. A bounded independent
no-gap check of the full equivalence and least repair was subsequently
reported by dot; [scope and literature boundary](2026-10-03-114100-type-a-solid-lattice-review-and-bounded-prior-art.md).
Not owner-checked or formally verified; novelty unverified.
No enumeration or computation.

## 1. Statement and why it is a structural classification

Let k be any field, A=k(1->2->...->n), and write a finite right module as

    M = direct-sum over [a,b] in S of I[a,b]^{m[a,b]},

where every displayed multiplicity is positive and S is the set of
distinct interval summand types. An interval has one-dimensional spaces
on its support, identity arrows there, and zero elsewhere. Set
C=add(M), with Fac(M) and Sub(M) consisting of quotients and submodules
of finite sums of M. Solid means Hom(U,M/U)=0, with actual inclusions.

**Theorem.** The following are equivalent:

1. Sol(M) is a lattice.
2. For U<=V in Sol(M), Hom(U,M/V)=0.
3. S is closed under nonempty intersections of intervals.
4. C is closed under images of maps between its objects.
5. add(M)=Fac(M) intersect Sub(M).

Equivalently, whenever I[a,b],I[c,d] occur with a<c<=b<d, the
intersection I[c,b] must also occur. Positive multiplicities do not
matter. The empty support gives the one-element solid lattice.

When these conditions hold, the intrinsic operations are

    U join V = t_{T(U direct-sum V)}(M),
    U meet V = t_{ ^perp_0 F((M/U) direct-sum (M/V)) }(M),

where T and F denote generated torsion and torsion-free classes.
No preservation of both operations by arbitrary torsion-class
evaluation is asserted.

Moreover, there is a UNIQUE smallest repair by adding summand types:
adjoin all missing nonempty pairwise intersections of intervals in S.
Up to additive equivalence the resulting category is

    Fac(M) intersect Sub(M).

Every module N containing M as a direct summand with lattice Sol(N)
must contain all these interval types. This is a repair of intrinsic
lattice existence, not the earlier complete-lattice-quotient completion
problem.

Thus a crossing pair is not a forbidden direct summand in isolation.
It is a crossing pair with an ABSENT image. The image itself is
necessary for repair; other summands cannot substitute for it.

## 2. Existing records and primary literature

Before the argument, the September records were checked:
[2026-09-03 torsion-part theory, Section 5](2026-09-03-090503-torsion-part-theory.md)
already records I[1,2] direct-sum I[2,3] as a seven-element nonlattice.
The [September type-A note, Section 3](2026-09-05-113620-one-point-cones-and-nonpure-projective-bricks.md)
already records the interval Hom rule. The September universal-module
notes treat the sum of all bricks. None of these is being rediscovered
as a new example or theorem here.

The primary source checked for the interval calculations is Hugh Thomas,
[The Tamari lattice as it arises in quiver representations,
arXiv:1110.3040v1](https://arxiv.org/abs/1110.3040v1).
Local source: references/items/arxiv/1110.3040v1/source/tamari-arxiv.tex.
The field is arbitrary (87--90); interval indecomposables are described
at 267--276, the Hom rule at 333--345, extensions at 349--354, and
the direct-summand detection of interval quotients at 477--502.
The torsion-class/bracket-vector theorem and Tamari interpretation are
at 547--586. That theorem describes ALL torsion classes, not the
actual inclusion poset of their parts in an arbitrary fixed M.

Enomoto,
[Rigid modules and ICE-closed subcategories in quiver representations,
arXiv:2005.05536v3](https://arxiv.org/abs/2005.05536v3),
source/arxiv-source.tex 469--496, proves
Fac(P) intersect Sub(P)=add(P) for rigid P over hereditary artin
algebras. Our type-A criterion recognizes exactly this image-closure
property even for NONRIGID M. Its necessity for Sol(M), rather than
its sufficiency for rigid modules, is the additional content.

Pavon [2312.04384v1](https://arxiv.org/abs/2312.04384v1),
source/torsion-simple.tex 434--465, supplies solid=torsion-part.
The finite-dimensional finiteness input is Enomoto
[2609.10217v2](https://arxiv.org/abs/2609.10217v2),
source/main.tex 340--395 and 463--499.
GMM's torsion shadows and the existing submodule/quotient-closed
sufficient conditions do not identify arbitrary actual solid posets;
the [earlier caveat](2026-10-03-092309-when-solid-parts-form-a-lattice-prior-art-and-criteria.md)
remains applicable. No blanket shadow join-preservation statement is used.

A bounded forward-citation search for Thomas returned 24 merged records
(Semantic Scholar: 21/21; OpenAlex: 13/13; provider pagination complete,
not exhaustive scholarly coverage). The closest additional primary
source was Krause--Stoye,
[Multisets of finite intervals and a universal category of poset representations,
2601.22649v2](https://arxiv.org/abs/2601.22649v2).
Its source, references/items/arxiv/2601.22649v2/source/intervals.tex,
419--471, classifies the scope as closure under quotients, subobjects,
cokernels, kernels and extensions; its lattice assertion concerns
SUBCATEGORIES with such properties. This is not the fixed-module
solid-part poset considered here. The abstract of Crawley-Boevey--Ma--
Rognerud--Sauter
[1905.00613v2](https://arxiv.org/abs/1905.00613v2) was also screened:
its announced classification is of faithfully balanced modules.
No claim about absence from its full text is made.

These are exact inputs and nearby statements. The interval/category
equivalences are elementary background-level consequences, not offered
as novelty. The additional assertion is their equivalence with the
intrinsic solid-lattice condition and the persistent obstruction proving
necessity. Its novelty is unverified.

## 3. Interval facts, multiplicities, and image closure

The interval Hom rule is

    Hom(I[a,b],I[c,d]) != 0 iff c<=a<=d<=b.              (H)

The Hom space is then one-dimensional and every nonzero map has image
I[a,d]. Submodules of I[a,b] are its tails I[s,b], allowing s=b+1
for zero; the corresponding quotient is I[a,s-1].

Torsion radicals commute with finite direct sums. Since every solid
part is a torsion part, its restriction to every copy of I[a,b] is
the same tail. Thus passing to one copy of each summand gives an order
isomorphism Sol(M)~=Sol(direct-sum_{I in S} I). This explains why
positive multiplicities do not matter.

For any additive category C=add(M),

    C image-closed iff C=Fac(M) intersect Sub(M).       (I)

Indeed, a module in the intersection is the image of the composite
M^r ->> Z -> M^s. Conversely any image of a map in C belongs to
both Fac(M) and Sub(M).

For intervals, (3) implies (5) as follows. Let H=I[u,v] be an
indecomposable summand of Z in Fac(M) intersect Sub(M). Since H has
simple top, an epimorphism from a finite sum of intervals in S to H
has an epimorphic component. Similarly, because H has simple essential
socle, a monomorphism H into a finite sum has a monomorphic component.
Hence there are intervals I[u,b],I[a,v] in S with a<=u<=v<=b.
Their intersection is H, so H belongs to S. Every summand of Z
therefore belongs to C.

Conversely, if I[a,b],I[c,d] occur with a<c<=b<d, the nonzero map

    I[c,d] -> I[a,b]

has image I[c,b]. Image closure forces that interval into S.
All other nonempty intersections are one of the original intervals.
This proves (3)<=> (4)<=> (5), including images of arbitrary matrices
of maps, not merely maps between two indecomposable modules.

The same component argument WITHOUT assuming intersection closure
shows that the indecomposables of Fac(M) intersect Sub(M) are exactly
the nonempty pairwise intersections of intervals in S. Each such
intersection is a quotient of one operand and a submodule of the
other (and is already an operand in the nested case).

## 4. Intersection closure forces compatibility of all nested cuts

Assume S is intersection-closed and U<=V are solid in M.
For an interval I=[a,b], denote the starting points of its U and V
tails by u_I and v_I, so

    a<=v_I<=u_I<=b+1.

Suppose Hom(U,M/V) is nonzero. Select a nonzero matrix component
from the U-tail of I=[a,b] to the V-quotient of J=[c,d].
By (H),

    c<=u_I<v_J<=b+1.                                   (2)

Since U is solid and u_J>=v_J, we must have u_J>b+1:
otherwise the same Hom rule gives a nonzero map from U's I-tail
to its J-quotient. In particular d>b.

Since V is solid and v_I<=u_I<v_J, we must have v_I<c:
otherwise its I-tail maps nontrivially to its J-quotient.
In particular a<c. Thus the two observed intervals properly cross,

    a<c<=b<d,

and H=[c,b] is in S.

Solidity of U forces u_H<=u_I. If u_H>u_I, the I-tail of U
would map nontrivially to its H-quotient, by (2) and (H).
But then

    c<=v_H<=u_H<=u_I<v_J<=b+1,

so the H-tail of V maps nontrivially to its J-quotient.
This contradicts solidity of V. Hence Hom(U,M/V)=0.

For completeness, this compatibility gives joins without any additional
closure hypothesis. Put W=t_{T(U,V)}(M). It contains U,V. Every solid
upper bound L satisfies Hom(U,M/L)=Hom(V,M/L)=0, so T(U,V) is contained
in ^perp_0(M/L), forcing W<=L. The dual torsion-free construction
gives the meet. This is the universal-property argument from
[Claim 37, Section 3.3](2026-10-03-103513-rigid-hereditary-solid-lattices-and-exceptional-covers.md),
which uses only compatibility at this stage.
This proves (3)=>(2)=>(1).

## 5. A missing intersection forces failure despite all other summands

Suppose X=I[a,b] and Y=I[c,d] occur, with a<c<=b<d, but
H=I[c,b] does NOT occur. Put D=I[b+1,d].

The key observation is that H is the ONLY indecomposable interval Z
for which

    t_{T(H)}(Z) is not contained in t_{ ^perp_0 H}(Z).   (3)

Here T(H)=Fac(H), consisting of the prefixes I[c,q], c<=q<=b,
and their sums. One can see extension closure directly from the
interval extension rule, or from hereditary rigidity of H.

To prove (3), write Z=I[p,q]. Its T(H)-part is zero unless
p<=c<=q<=b, in which case it is I[c,q].
If q<b, Hom(Z,H)=0 and the ^perp_0 H-part is all of Z.
If q=b and p<c, the same is true. The sole remaining case is
p=c,q=b, namely Z=H. Here the first part is H while the second
is zero: every nonzero tail of H embeds into H.
This proves (3) over every field.

Since no summand of M is H, (3) gives inclusion of the actual parts
t_{T(H)}(M)<=t_{ ^perp_0 H}(M). Define four solid parts of M:

    U=t_{T(H)}(M),          V=t_{T(D)}(M),
    L=t_{ ^perp_0 H}(M),    R=t_{T(H,D)}(M).

We have U,V<=R by torsion-class inclusion, U<=L by (3), and
V<=L because Hom(D,H)=0 implies T(D) contained in ^perp_0 H.

Fix one X and one Y summand, and restrict to M_0=X direct-sum Y.
The four restrictions are exactly

    U_0=H direct-sum 0,      V_0=0 direct-sum D,
    L_0=X direct-sum D,      R_0=H direct-sum Y.

For R_0, use the nonsplit sequence 0->D->Y->H->0, so Y belongs
to T(H,D). Every object of T(H,D) is supported on [c,d],
forcing the part in X to be exactly H. The other three formulas
follow immediately from the tail description.

Every solid W in M is invariant under all summand projections:
the composite W->M->M/W after any endomorphism is zero.
Thus W splits across M=M_0 direct-sum M_1, and its restriction W_0
is solid in M_0 (or equivalently use additivity of torsion radicals).

If a solid W were above both U,V and below both L,R, its restriction
would necessarily be

    W_0=H direct-sum D,

since U_0+V_0=L_0 intersect R_0. This is impossible: its quotient
in M_0 is I[a,c-1] direct-sum H, and the H summand maps identically
to that H quotient. Hence no such solid W exists. The pair U,V
has no join and L,R has no meet. In addition U<=L fails compatibility,
because its component H -> Y/D=H is nonzero.

This proves (1)=>(3) and (2)=>(3), and completes all equivalences.
It also proves the persistence statement: adding ANY collection of
other intervals without adding H cannot repair this crossing pair.

## 6. Smallest repair and examples

Let S_cap contain all nonempty intersections of pairs from S,
including a pair of an interval with itself. It is already intersection-
closed: an intersection of any finite set of intervals is determined
by one largest left endpoint and one smallest right endpoint, hence
by a pair from the original set. No iterative search is needed.

Adjoin one copy of each missing interval in S_cap. The theorem gives
a lattice. Conversely, any lattice-producing summand extension has
intersection-closed support and must contain S_cap. This is the unique
smallest support repair. Its additive category is Fac(M) intersect Sub(M),
by the image-closure argument in Section 3.

- For M=I[1,2] direct-sum I[2,3], adding S_2 repairs the failure.
  Adding any number of S_1,S_3, or I[1,3], without S_2, does not.
  In fact, for an ARBITRARY module over equioriented A3,

      Sol(M) lattice iff m[1,2]=0 or m[2,3]=0 or m[2,2]>0.

- All simples do not suffice in longer type A. Over A4,
  I[1,3] direct-sum I[2,4] direct-sum S_1 direct-sum ... direct-sum S_4
  still fails because I[2,3] is missing. Adding I[2,3] repairs it.

- The repaired A3 module is still nonrigid, and its add-category is
  neither submodule-closed (S_3 is missing) nor quotient-closed
  (S_1 is missing). Thus image closure is a genuinely weaker
  sufficient condition here than either earlier shadow hypothesis,
  and the classification goes beyond the rigid theorem.

- The full additive generator certainly repairs every example, but
  S_cap identifies exactly which summand types are actually forced.

The first example refines the already recorded A3 obstruction rather
than rediscovering it. These consequences are symbolic applications of
the theorem, not a new census. Generic algebra classification remains
open; no extension to other orientations or algebras is asserted.

## Canonical implications

Add Claim 38 with the exact equioriented type-A iff and smallest
support repair. Preserve Claim 33's general and length-minimal
obstructions, Claim 34's general shadow results, and Claim 37's
all-hereditary rigid result: none is subsumed in full.
Update the intrinsic overview, retaining proved/agent with the subsequently
reported bounded independent check and its explicit limits.
