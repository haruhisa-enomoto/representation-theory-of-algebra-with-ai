# Minimal covers and the eventual regular-Ext class

Date: 2026-09-14T01:07:06+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over any field k, W=DA, and assume
Ext_A^{>0}(W,A)=0. Let S be the class of all right modules Z
with Ext_Aop^{>0}(Z,A)=0, including arbitrary modules.

For every finite right module N, an S-cover g_N:G_N->N exists.
Here a cover is a precover tested against all of S, with the
additional condition that g_N t=g_N forces t to be an
automorphism of G_N. Existence uses Holm--Jorgensen,
*Cotorsion pairs induced by duality pairs*,
[arXiv:0905.0776v1](https://arxiv.org/abs/0905.0776v1), with the
exact application checked in the [dual-approximation note](2026-09-14-005445-dual-approximations-purity-and-the-cover-kernel.md),
section 3. The source theorem and proof at lines 1044--1094 of
references/items/arxiv/0905.0776v1/source/arxiv-source.tex were
rechecked for this argument. They do not impose finiteness on G_N.

The minimal cover has the following properties:

    G_N and ker g_N are pure-injective;
    G_N is finite iff Ext_Aop^r(N,A) eventually vanishes.     (1)

Thus minimality does not remove the finite-factorization
condition of Claim 9. For N=D(A/rad A), the finiteness in (1)
is equivalent to the self-injectivity conclusion.

## 1. The actual cover is a summand of the constructed precover

Put M=DN. Use Claim 9 and its dual refinement to obtain a
special S-precover

    p: DH_M -> N,
    ker p=DC_M.

Both DH_M and DC_M are pure-injective. Since g=g_N and p
are precovers and their domains belong to S, there are maps

    a:G_N->DH_M,       b:DH_M->G_N,
    p a=g,            g b=p.

It follows that g b a=g, so t=ba is invertible by the cover
condition. Set r=t^(-1)b. Then

    r a=1,            g r=p.

The second equality uses g t=g and hence g t^(-1)=g.
Consequently

    DH_M ~= G_N direct_sum L,
    p=(g_N,0),
    DC_M ~= ker g_N direct_sum L,                          (2)

where L=ker r. This proves pure-injectivity of G_N and its
kernel: both are direct summands of the corresponding k-duals.
It also transfers all-degree S-orthogonality of DC_M to
ker g_N, so the cover is special without an additional appeal
to a minimal-approximation lemma.

The summand argument removes dispensable terms of the
precover. It supplies no bound on the dimension of G_N.

## 2. Finiteness detects eventual regular Ext

For any S-cover g:G->N, the following are equivalent:

    G is finite;
    g factors through a finite member of S.                (3)

Only the reverse direction needs proof. If g=v u with
G->Z->N and Z finite in S, the precover property of g gives
c:Z->G with g c=v. Then g c u=g, so c u is invertible.
Thus G is a summand of the finite module Z.

Since g=p a and p=g b, finite factorization through S of
either p or g gives it for the other. The finite-factorization
criterion in the dual-approximation note therefore identifies
(3) with eventual vanishing of Ext_A^r(W,M). For M=DN,

    Ext_A^r(W,DN) ~= Ext_Aop^r(N,A).

This proves (1). All factorizations here are ordinary module
maps, as established by the purity argument in that note.

One must distinguish this criterion from splitting. The
sequence 0->ker g_N->G_N->N->0 is pure exact if and only if
N belongs to S, in which case g_N is an isomorphism. Indeed,
a pure epimorphism onto the finitely presented N splits;
then N is a summand of G_N and belongs to S. A cover of an
object already in S is an isomorphism, by lifting its identity
and applying minimality. The converse is immediate. Pure-
injectivity of the middle term and kernel does not itself
assert that this short exact sequence is pure.

## 3. The finite-cover locus and the semisimple test

The class of finite right modules with finite S-cover is exactly

    E = {N in mod-A : Ext_Aop^r(N,A)=0 for all large r}.      (4)

This is a thick subcategory of mod-A: apply the long exact
sequence to any short exact sequence, and use closure under
direct summands. It contains the finite projectives, and also
the finite injectives under the opposite-side Tachikawa
hypothesis, which is equivalent to the given hypothesis by
finite duality. These facts do not assert that E is all of
mod-A or that the bound is uniform across E.

For N=D(A/rad A), eventual vanishing in (4) is equivalent to
eventual vanishing of Ext_A^r(DA,A/rad A). The minimal
projective resolution test in Claim 9 then gives

    G_(D(A/rad A)) is finite iff A is self-injective.        (5)

In any hypothetical counterexample this actual minimal cover
is therefore infinite-dimensional and pure-injective, with a
pure-injective kernel, and its map has no finite factorization
through S. At least one simple right module also has an
infinite-dimensional cover. Otherwise (1), finite additivity,
and the finitely many simple types would give eventual regular
Ext vanishing for D(A/rad A), contradicting (5).

This is a conditional statement about any counterexample,
not construction of an algebra violating Tachikawa I.

## Canonical implications

The existence and right-minimality of covers, including the
pure-injectivity of their terms, have now been accounted for.
Finiteness of the minimal semisimple cover remains equivalent
to the target. Further work on this route would need a new
input forcing that finiteness, rather than another existence,
summand, or minimality argument. There is no such input here.
The universal conjecture is still open; no novelty claim,
new computation, data file, or manuscript edit is involved.
