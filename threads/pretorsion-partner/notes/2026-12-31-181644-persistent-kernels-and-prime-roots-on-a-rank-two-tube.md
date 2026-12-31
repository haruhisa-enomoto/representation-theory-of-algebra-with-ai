# Persistent kernels from proper quotients and maps on one simple submodule

Date: 2026-12-31T18:16:44+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over any field. Use an interval
[B,q] of submodule-closed additive categories and let X be indecomposable
in q outside B. Write R_X=r_B(X) and p_X=Cogen(B∪{X}).
The following tests for O6 use proper quotients of X and ordinary module
maps. They remove the quantifier over closed classes below q, give a
linear bound on the number of prime roots required, and determine the
directedness test in an explicit rank-two AR tube.

## 1. Local kernel and root-order tests

For each indecomposable proper quotient Y of X which belongs to q set

    L_Y = R_X ∩ ⋂_{h:X→Y} ker h.

Compute

    K_X = R_X ∩ ⋂_{Y as above, L_Y≠0} L_Y.                        (1)

Then p_X is join-prime in [B,q] if and only if K_X≠0. In that case
K_X is the least nonzero attained reject of Claim 58. To test nonvanishing
one may intersect inside soc R_X instead. The formula therefore requires
only the action of the indicated Hom spaces on a semisimple module.
Only quotients of smaller composition length occur. There can still be
infinitely many isomorphism types of these quotients over infinite fields.

Indeed each nonzero L_Y is the reject of X for the class Cogen(B∪{Y}).
Conversely suppose B⊆G⊆q and r_G(X)≠0. For every map X→G₀ with G₀∈G
the image is a proper quotient in G. Each indecomposable summand Y of the
image is again such a quotient and satisfies L_Y⊇r_G(X)≠0. Projection
onto those summands shows that the kernel of the original map contains
K_X. Thus (1) is exactly the intersection of the nonzero attained rejects.
Finite length realizes this intersection by finitely many factors, and
taking the join of the corresponding classes attains it. The prime
criterion follows from [Claim 58](2026-07-21-025928-persistent-reject-kernels-and-distributive-defect-deletion.md).

If X is prime, choose **any** simple submodule S_X⊆K_X. For every Y in q
one then has

    p_X⊆Cogen(B∪{Y})  iff  some map X→Y is nonzero on S_X.        (2)

In fact any nonzero reject of X contains S_X, while B kills S_X.
Consequently comparison of prime roots uses a single simple submodule,
with no search through the classes in [B,q]. These tests apply also to
the middle roots in Claim 61 without changing the ambient top q.

## 2. Sharper finite resolution

The number of terminal prime roots needed in Claim 60 can be bounded by

    length(soc R_X).                                              (3)

Indeed if (1) is zero, repeatedly choose a nonzero L_Y cutting down the
current intersection with soc R_X until it vanishes. The resulting
quotients Y jointly cogenerate X over B. Apply the same step to each
nonbase child which is not prime. Length strictly decreases. For a
middle root every child is in the same quotient-closed first half.
Now retain the terminal roots only. They jointly cogenerate X over B,
so one can again choose them greedily, each time strictly cutting down
the remaining submodule of soc R_X by all maps from X to that root.
This takes at most (3) choices. Joint cogeneration follows because a
nonzero submodule of R_X meets its socle. This proves (3) both for the
general and the middle-root versions of the
[finite resolution](2026-07-21-033414-finite-prime-resolutions-and-middle-root-limits.md).
The dual version uses proper submodules, the relative top and maps into X.

## 3. An infinite rank-two AR component

Consider the path algebra of

    1 --a--> 2 --b--> 3,       1 --c--> 3

over any field. Use the full subcategory of representations where c is an
isomorphism and ba is nilpotent after identifying the spaces at 1 and 3
by c. Here ba denotes composition of linear maps. In these coordinates
an object is

    (V,W,V, a:V→W, b:W→V, c=1).

Equivalently it is a nilpotent operator t on V⊕W interchanging the two
grades, with components a and b. Its indecomposables X_{i,n} are Jordan
chains of size n≥1 with last vector of grade i∈{0,1}, where V is grade
zero. The usual Jordan construction works with homogeneous vectors:
the spaces ker t ∩ im t^j form a graded flag, and bottom vectors from
a basis adapted to this flag can be lifted homogeneously to the indicated
chain lengths. Morphisms are grade-preserving maps commuting with t.

Here are details ensuring that the calculation concerns an ambient AR
component. The standard projective resolution for a path algebra has
vertex term V⊗P₁ ⊕ W⊗P₂ ⊕ V⊗P₃ and arrow term
V⊗P₂ ⊕ W⊗P₃ ⊕ V⊗P₃ for a,b,c. Each arrow term maps by the arrow in
the source summand and minus the corresponding linear map in the target
summand. Applying the Nakayama functor and taking the kernel computes τ
by DTr, with any contractible summands harmless. The result is

    τ(V,W,a,b,1) = (W,V,b,a,1).                                (4)

For example at 3 the two coordinates w,v satisfy v=−bw. At 2 the
additional coordinate u gives w=au and v=−bw. At 1 the I₃ components
are indexed by the two paths c and the path through 2. Writing their
coordinates as w_c,w_{ab} and v_c,v_{ab}, the equations are

    u+v_c=0,     w_{ab}=au,     v_c=−bw_c,     v_{ab}=−bw_{ab}.

The free coordinate at 1 is therefore w_c, inducing u=bw_c at 2 and
w_c at 3 under c. This proves (4). No chain object is projective,
and the translation interchanges the grades. The subcategory is
extension-closed by the isomorphism condition and nilpotence on the
two diagonal blocks of an extension. Thus the ambient almost split
sequence ending at a chain lies entirely in the subcategory.

Within it the sink at X_{i,n} has two components, its radical inclusion
from X_{i,n−1} and the quotient from X_{1−i,n+1} by the bottom vector,
omitting size zero. A map from a chain which is not surjective factors
through the radical, and a noninvertible surjection lifts to the
lengthened chain by lifting the homogeneous generator. Each nonzero
component is necessary. The quotient cannot factor through the radical,
and a lift of the radical inclusion to the longer chain would require
a generator of length at least n. This proves minimality and right
almost splitness, hence identifies the ambient sink as well. By (4)
these are all meshes and the chains form a whole stable tube of rank two.

## 4. Directedness on rays

Set B=0 and let q be the submodule-closed hull of both rays, or of just
one ray, a ray being the sequence X_{i,n} with i fixed. For a quotient
of X_{i,n} lying in q, c is surjective by passage to the quotient and
injective by membership in q. It therefore remains an isomorphism and
nilpotence descends. Thus all proper nonzero indecomposable quotients in
q used in (1) are shorter chain quotients. For one ray the quotient
must have that same bottom grade, since embedding in a sum of those
chains preserves the grade of the vector killed by t.

Every map to a shorter chain kills at least the bottom vector. The
shortest possible nonzero kernel is exactly the bottom vector for
both rays, obtained by removing one vector. For a single ray remove
two vectors to keep the same bottom grade. When a nonzero shorter
quotient of that kind does not exist, the kernel is the whole object.
All maps to the given shorter quotient kill at least the indicated
number of vectors by nilpotence. It follows from (1) that **every**
X_{i,n} in the chosen rays is prime. Its persistent kernel is the
bottom chain of size 1 for two rays and of size min(2,n) for one ray,
viewed as an ambient submodule.

The chain roots are ordered by fixed bottom grade and increasing size.
Indeed a map nonzero on the bottom chain vector must be injective,
and conversely a shorter chain embeds in a longer one with the same
bottom grade. This is also (2), taking a simple ambient submodule of
the last graded vector. Notice the distinction at grade zero, where
the last vector represents a length-two ambient module on 1→3.

These chain roots are cofinal among *all* prime roots below q. A prime
point hull is compact, so being below the join defining q puts it below
one of the generating chains by primeness. Thus for one ray the prime
order is directed without a greatest element and q is a noncompact
binary join-irreducible. For both rays the prime order is not directed,
since a common upper prime would be below one chain and could not
dominate the two different bottom grades. This gives the same examples
in fixed-first-half partners by taking T=mod A.
