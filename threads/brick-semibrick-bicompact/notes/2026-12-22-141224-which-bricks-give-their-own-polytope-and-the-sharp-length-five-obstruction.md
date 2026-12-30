# Which bricks give their own polytope and the sharp length-five obstruction

Date: 2026-12-22T14:12:24+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

For an E-finite algebra over any field write P_B for the
[canonical indecomposable polytope](2026-12-22-140719-one-indecomposable-lattice-polytope-per-brick-for-all-finite-torsion-quotients.md)
of B, and N(M) for the submodule polytope of M. Normalize
both with least vertex zero. A submodule L⊆M is solid if
Hom(L,M/L)=0.

## The criterion

For each brick C and finite module M, all possible jumps of
N(M) along C, measured in units [C], are the lengths in
Filt C of U/L in the following exact list:

    L ⊆ U ⊆ M,         U/L∈Filt C,
    Hom(L,C)=Hom(C,M/U)=Hom(L,M/U)=0.                           (1)

In particular for a brick B,

    N(B)=P_B    ⇔    for each brick C≠B there is a solid L⊆B
                     with Hom(L,C)=Hom(C,B/L)=0.               (2)

If equality fails, B has **two different** simple types that
occur at least twice, and length at least five. Both bounds
are attained over every field with just six bricks. In that
example a five-element lattice quotient cannot be realized
by the torsion radicals of any finite module. For an arbitrary
E-finite algebra if every retained label has length ≤4 then
the quotient is realized by the sum of its retained bricks.

This sharpens the length-three guarantee in
[ringel-brick-chain-filtrations Claim 27, section 6](../../ringel-brick-chain-filtrations/notes/2026-10-02-212458-nonrealizable-finite-torsion-quotient.md)
under E-finiteness. Their length-four obstruction for general
algebras uses parallel arrows and a nonprimitive brick class.
Here all arguments, including the example, are symbolic.

### Proof of the criterion

We can use a length cutoff at least the lengths of M and C.
The radical and exposure proof for the starting polytope in
Claim 319 works for M too, or add N(M) to that polytope and
use the same tests. On a C-cover x⋖y the two radicals L,U
meet (1) by the interval description. Conversely given (1)
take y=tors(L,C) and x=y∩{}^⊥C. Then y contains U and has
no maps to M/U. Every nonzero map from y to C is epic with
kernel in y by the generator test since L has no maps to C.
Thus x⋖y with label C. Also x contains L and has no maps to
M/L by its filtration by C and M/U. These are precisely the
desired radicals. Every such cover projects to an edge in
the cutoff and every edge lifts. This proves (1).

At B itself all jumps for N(B) are one. Those at bricks
longer than B or other bricks of equal length are zero.
By the minimum coordinates of the triangular construction,
equality with P_B is exactly the ability to get jump zero
at each other C. This is (2).

Suppose (2) fails at C. Taking L=0 and B gives nonzero maps

    C → B,                  B → C.

The first cannot be monic and the second cannot be epic,
since the nonzero resulting composite in either such case
would be an automorphism of B through a shorter module.
Take any C-cover x⋖y. The first image is a proper quotient
of C, hence belongs to x, and the second is a proper
submodule of C, hence belongs to y^⊥. Indeed any remaining
free quotient or torsion submodule respectively would belong
to Filt C and be too short. Thus L contains a nonzero
quotient of C while B/U has a nonzero submodule of C as
a quotient. Also U/L has at least one factor C since (2)
fails. This repeats a simple from the top and one from the
socle of C. They are distinct since C is a nonsimple brick.

Consequently length(B)≥length(C)+2≥4. In case of equality
at four, C has length two and [B]=2[C], contradicting
primitivity in Claim 319. Finally, if (2) holds for every
retained B, their sum has normal fan the quotient fan. For
the sum, equality of torsion radicals is then exactly equality
of vertices. Use any cutoff containing the retained bricks
and apply the simultaneous exposure argument of Claim 319.
In particular the positive assertion for length ≤4 follows.

## A rank-two example

Use representations with arrows acting in the displayed
direction, and path words written in traversal order:

    x:1→1,         a:1→2,         b:2→1,
    xx=bx=bab=0.

The nontrivial paths left are x,a,b,xa,ab,ba,xab,aba,xaba,
so this is finite dimensional. Use a path word also to denote
the module on that path with a basis vector at each position
and all unnamed actions zero. The full brick list is

    S₁, S₂,     a, xa, xaba,     b.                              (3)

Here is a proof over any field. In a nonsimple brick the top
and socle are disjoint, so are supported at opposite vertices.
With top at 2 and socle at 1, generation at 2 gives V₁=im b
and x=0, by bx=0. No socle at 2 gives b injective. Thus b is
invertible, a=0 by bab=0 and we get the brick b.

For top at 1 and socle at 2, put V=V₂. Then a is onto and

    V₁ → V⊕V,       z ↦ (az,axz)

is injective, by the socle test and x²=0. On the image x acts
by (v,w)↦(w,0), and b acts by v↦(dv,0) with d=ab in **map
composition** order, d²=0. Put T={v:(v,0)∈V₁}. The image lies
in V⊕T and im d⊆T. If T≠V, take any nonzero map f:V/T→ker(d|T),
which exists since T is nonzero by nilpotence of x. View it
as an endomorphism of V. Then (f,f) on V₁ and f on V give a
nonzero square-zero endomorphism, impossible.

Thus T=V and V₁=V⊕K for a subspace K⊆V. Endomorphisms
are precisely the f commuting with d and preserving K, by
the injection above. If dim V=1 this gives a or xa. For
dim V>1 one must have

    K∩ker d=0,             K+im d=V.

Otherwise take a rank-one map into the intersection killing
im d, or one killing the sum with image in ker d. It follows
that V=K⊕dK and d maps K isomorphically to ker d=im d.
The endomorphism algebra is now End_k K, so dim K=1. A
basis k₀ of K gives the chain (0,k₀),(k₀,0),k₀,(dk₀,0),dk₀,
hence xaba. The endomorphism descriptions verify brickness
in all the cases. This proves (3) without any finiteness or
splitting assumption on the field.

## The two polytopes and nonrealizability

Put B=xaba, C=b. The only semibrick of size two consists of
the two simples by (3) and the full-size semibrick theorem.
Thus the forcing lower set of B consists of S₁,S₂,B, by
the pair filtration theorem. It gives a quotient q with
five points. In ordinary simple coordinates,

    P_B = conv{(0,0),(0,2),(3,2)},
    N(B)= conv{(0,0),(0,1),(1,2),(3,2)}.

Indeed P_B has its unit B-edge. The only other directions
allowed are the simples, each having jump zero somewhere.
The opposite chain from zero to [B] must use S₂ and then S₁,
since the B-edge lies on the chain starting by S₁. This gives
the first triangle. For the second formula every submodule
is a suffix of the path, since each radical layer is simple.
In particular the edge from (0,1) to (1,2) has the direction
of the omitted C. The quadrilateral even decomposes over
the reals. It is the half-sum of P_B and the triangle with
vertices (0,0),(2,2),(3,2), as is seen by their parallel
edges in cyclic order.

Suppose q were realized by x↦t_x M as actual submodules.
It contracts the step tors S₂⊊tors C. These two classes must
then give the same radical. If bv≠0 for some v∈M₂, the
submodule generated by v consists of v,bv and possibly abv
(in map order). It belongs to tors C, being C or an extension
of C by S₂. Its nonzero space at 1 rules out equality with
the tors S₂-radical. Hence b acts by zero on M. But any
change of radical on the retained B-edge exhibits B as a
subquotient, where b acts nontrivially. This is impossible.
In particular no ordinary submodule polytope of a module
can have the fan of this quotient, by the same radical
argument.
