# Class-zero objects with finite deformation hulls

Date: 2026-09-25T13:23:35+09:00
Agent: codex /root
Status: `proved/agent`; the exact rational checks for n=2,...,6 are
`verified-computationally`. The uniform proof below is not owner-checked.
Publication novelty has not been established. No named conjecture is settled.

## Statement and relevance

Let k be a field of characteristic zero. For every
integer n>=2 there is an explicitly presented ordinary algebra A_n with
three simple modules, dimension 2n+7, and global dimension two, and an
object X_n in D^b(mod-A_n), such that

    [X_n]=0 in K_0(D^b(mod-A_n)),
    dim Hom(X_n,X_n[i]) = 1 for i=0,1,2,3,
    Hom(X_n,X_n[i]) = 0 otherwise,
    H^0(RHom(X_n,X_n)^!) = k[t]/(t^n).

Here ! means the completed Koszul dual of an augmented minimal model.
In particular, X_n is a nonzero brick, has no negative self-Homs, and has
an isolated, nonreduced formal deformation space of length n.

More precisely, its minimal strictly unital A-infinity algebra has basis

    1, x, y, z,     degrees 0,1,2,3,

with the single nonunit operation

    m_n(x,...,x)=y.                                      (1)

Consequently a completed deformation dg algebra is

    D_n = k<<t,u,v>>,
    |t|=0, |u|=-1, |v|=-2,
    dt=0, du=t^n, dv=0.                                 (2)

This is an application of simultaneous design: build a module with a
prescribed obstructed deformation, and an exceptional module of the same
dimension vector, then project through the exceptional module. A full
phantom category is unnecessary for this particular class-zero pattern.
The construction does not assert that X_n belongs to a phantom category.

For the Extension Conjecture, the nonzero first self-Hom and vanishing
above degree three have the desired pattern, and the degree-zero
deformation hull is finite. The missing condition is that X_n be realized
as an ordinary simple module over a finite-dimensional algebra with its
derived endomorphisms preserved. This is a substantial additional demand.

## The algebra and two modules

Use right representations, row matrices, and traversal-order paths. The
quiver and relations are

    1 --a,b--> 2 --c_0,...,c_(n-1),e--> 3,

    a c_(i+1) - b c_i = 0       (0<=i<n-1),
    b c_(n-1) = 0,
    a e - b e = 0.                                     (3)

There are n+1 independent relations among 2(n+1) length-two paths, and
there are no longer paths. Thus

    dim A_n = 3 + (n+3) + (n+1) = 2n+7.

Write P_i=e_i A_n and S_i for the corresponding projectives and simples.
The simple resolutions are

    0 -> P_3^(n+1) -> P_2^2 -> P_1 -> S_1 -> 0,
    0 -> P_3^(n+1) -> P_2   -> S_2 -> 0,
    S_3=P_3.

Independence of the relations makes the first map injective. These
minimal resolutions prove gldim(A_n)=2.

Define U and E, both of dimension vector (1,1,1), by

| Module | a | b | c_0 | c_1,...,c_(n-1) | e |
|---|---:|---:|---:|---|---:|
| U | 1 | 0 | 1 | 0,...,0 | 0 |
| E | 1 | 1 | 0 | 0,...,0 | 1 |

All relations hold. The following is the complete Ext table:

| Source, target | Hom | Ext^1 | Ext^2 |
|---|---:|---:|---:|
| U,U | 1 | 1 | 1 |
| E,E | 1 | 0 | 0 |
| U,E | 0 | 0 | 1 |
| E,U | 0 | 0 | 1 |

All higher groups vanish by global dimension. In particular E is
exceptional and [U]=[E].

### Uniform verification of the Ext table

For two thin modules M,N, the usual vertex-arrow-relation complex has
dimensions

    3 -> n+3 -> n+1.                                   (4)

Its cohomology computes Hom, Ext^1, Ext^2. This follows directly from the
length-two projective bimodule resolution: its relation term injects
because there are no overlaps of length three. For arrow variations
delta a, delta b, delta c_i, delta e, the relation differential is

    N(c_(i+1)) delta a + M(a) delta c_(i+1)
       - N(c_i) delta b - M(b) delta c_i,
    N(c_(n-1)) delta b + M(b) delta c_(n-1),
    N(e)(delta a-delta b) + (M(a)-M(b)) delta e.

The ranks of the two differentials in (4), in the displayed table order,
are

    (2,n), (2,n+1), (3,n), (3,n).

For example, for U,U the nonzero relation rows are
delta c_(i+1)-delta_(i,0) delta b and delta e, of rank n;
the terminal b c_(n-1) row is zero. For E,U, the first n rows are
delta c_(i+1)-delta c_i-delta_(i,0) delta b and
delta c_(n-1), and the last row is zero. They have rank n.
The other two cases are equally triangular. End(U)=End(E)=k and the
two cross Hom spaces vanish by the arrow commutation equations.
This proves every entry for all n, independently of the finite check.

## The exceptional projection

Choose a nonzero f in Ext^2(E,U), and set

    E[-2] --f--> U --j--> X_n -> E[-1].                 (5)

This is the exceptional left mutation L_E U. Applying RHom(E,-) shows
RHom(E,X_n)=0: the map on the unique degree-two classes is an isomorphism.
Thus X_n lies in E^perp. The projection L_E has a dg enhancement, and
its adjunction gives

    RHom(X_n,X_n) ~= RHom(U,X_n).

Applying RHom(U,-) to (5) yields the triangle

    k[-4] -> RHom(U,U) -> RHom(X_n,X_n) -> k[-3].        (6)

Since RHom(U,U) is supported in degrees 0,1,2, this proves exactly the
four self-Hom dimensions in the statement. In particular the comparison
from RHom(U,U) induced by L_E is an isomorphism in degrees 0,1,2.
Also (5) gives [X_n]=[U]-[E]=0. Its identity survives, so X_n is nonzero.

## The finite deformation hull and the higher operations

First consider ordinary deformations of U over an Artinian local base R.
The deformed arrows a and c_0 are invertible. Vertex basis changes set
both to 1. Write t for the remaining arrow b. Relations (3) then force

    c_i=t^i,     t^n=0,     (1-t)e=0.

Since t is in the maximal ideal, 1-t is invertible and e=0. The only
remaining datum is t with t^n=0, up to simultaneous conjugation. Therefore
the one-point completed noncommutative deformation hull of U is
k<<t>>/(t^n)=k[t]/(t^n). In the commutative case the residual conjugation
is trivial. This also exhibits the first nonzero obstruction at order n.

Here is a minimal-model argument that establishes the full assertion (1),
not just the dimensions or a necessary relation count. In a minimal
strictly unital model of RHom(U,U), choose x in degree one and y in degree
two. Every nonunit higher operation is of the form

    m_r(x,...,x)=alpha_r y,      r>=2:                  (7)

an input y would put the output in degree at least three. By the
Maurer--Cartan presentation, its completed dual is

    k<<t,u>>,     du=q(t)=sum_(r>=2) alpha_r t^r.

The preceding explicit deformation calculation gives (q(t))=(t^n).
Hence q(t)=t^n h(t), with h(0)!=0. Replacing u by u h(t)^(-1), and
rescaling y, gives the model with only m_n(x,...,x)=y.

Now take the two-object minimal category on E,U. Its only other nonunit
morphisms are alpha:E->U and beta:U->E, both of degree two. An operation
containing one of these arrows and at least one other nonunit input would
have output degree at least three; an operation containing both would
have output degree at least four. All are zero. Thus the normalization
of (7) extends to this two-object category without introducing cross
operations.

Represent (5) as the twisted sum U+E[-1], with differential alpha. Its
endomorphism complex consists of the two identity maps, x,y, alpha in
degree one, and the reverse arrow beta in degree three. The differential
maps the difference of the two identities onto alpha. Their sum, x,y,
and the shifted beta form a strictly unital A-infinity subalgebra. It has
zero differential and the single operation (1), and its inclusion is a
quasi-isomorphism. Call the shifted beta z. Dualizing proves (2).

The reference for the Maurer--Cartan presentation is Booth,
*The derived deformation theory of a point*, arXiv:2009.01590v2,
source/part1.tex lines 771--784. The identification of derived deformations
with the derived endomorphism algebra's Deligne functor occurs at lines
1200--1218. The construction and the minimal-model argument here are
agent proofs, not claims attributed to that paper.

## A concrete categorical consequence

Let C_n=thick(X_n). Since X_n is a nonnegative brick generating C_n,
it is a one-object simple-minded collection. The general
simple-minded-to-t-structure proposition of Koenig--Yang gives a bounded
t-structure on C_n whose heart is Filt(X_n). The exact source is
arXiv:1203.5657v4, source/arxiv-source.tex lines 1130--1149; it explicitly
allows a Hom-finite Krull--Schmidt triangulated category.

In this example its heart can be identified without a reconstruction
assumption:

    Filt(X_n) ~= mod-k[t]/(t^n).                        (8)

Indeed, an iterated extension of U has invertible a and c_0, so it has
the same normal form as above, now with an arbitrary nilpotent matrix T
satisfying T^n=0. All morphisms are exactly matrices commuting with T.
Thus Filt(U) is mod-k[t]/(t^n). For any V,W in Filt(U), induction on
filtrations gives RHom(E,V) and RHom(V,E) concentrated in degree two.
The analogue of (6) therefore says that L_E preserves Hom and Ext^1
between V,W. Every extension of their images lifts, so L_E identifies
Filt(U) with Filt(X_n), proving (8).

The unique simple of this heart is X_n. In its own abelian category it
has a one-dimensional self-Ext in every nonnegative degree: the usual
resolution over k[t]/(t^n) alternates multiplication by t and t^(n-1).
In C_n its self-Homs vanish above degree three. The extra degree-three
class in (6) is not a Yoneda three-extension in the heart: the heart
inclusion factors through the exact embedding Filt(U) into mod-A_n,
where all three-extensions vanish because gldim(A_n)=2.

Thus a finite length heart need not recover its ambient triangulated
category by taking its ordinary derived category. The inclusion
K_0(C_n)=Z -> K_0(D^b(mod-A_n))=Z^3 is zero, since its generator [X_n]
maps to zero. In particular C_n is not an admissible subcategory of the
ambient derived category. The category E^perp is admissible and has
Grothendieck-group rank two; it is not asserted to be a phantom.

## What remains for the named targets

The Extension Conjecture concerns an ordinary simple module S over an
ordinary finite-dimensional algebra Gamma. The source statement is
Igusa--Liu--Paquette, arXiv:1103.5361v1, source/arxiv-source.tex lines
639--647. A counterexample would follow from an ordinary realization

    RHom_Gamma(S,S) ~= RHom(X_n,X_n).

In a marked idempotent approach, the construction would have to
realize the completed dg algebra (2), including its negative cells.
Replacing D_n by H^0(D_n) restores the infinite self-Ext tail just
described. Merely changing the bounded length heart therefore does not
provide the required realization. Moreover [X_n]=0 prevents any derived
equivalence from making X_n a nonzero ordinary module over another
finite-dimensional algebra: a nonzero module has nonzero K_0 class.

This family also does not give a Boundedness counterexample. In fact
the highest-Hom theorem applies with D=3, so C_n contains no nonzero
presilting object. Its hypotheses and proof were checked in the
[highest-Hom note](../../boundedness-counterexample/notes/2026-09-08-173026-highest-hom-obstructs-presilting.md).

The earlier [Pagoda construction](2026-08-05-091833-pagoda-finite-h0-central-slice-obstruction.md)
already supplied a finite degree-zero deformation hull with the same
self-Ext dimensions, over an infinite-dimensional ordinary host. The
present result supplies a small finite-dimensional ambient algebra and a
class-zero object, with a different derived deformation algebra:
Pagoda has dv=[t,u], whereas (2) has dv=0. No priority claim is made for
these categorical properties or their combination.

A September 25 forward-citation query of arXiv:1103.5361v1 retrieved all
25 records reported by OpenAlex, but Semantic Scholar returned HTTP 429;
the combined audit is incomplete. No full-scope resolution is claimed.
The existing withdrawn-proof warning remains applicable. The new 2026
Kaufman thesis found in public discovery is already in the local catalog
and concerns the Koszul case.

## Verification and canonical implications

The QPA verifier checks n=2,3,4,5,6 over Q: dimensions 11,13,15,17,19,
simple projective dimensions (2,1,0), and all twenty Hom/Ext triples for
U,E. It does not compute higher A-infinity products or certify the
infinite family by enumeration; those assertions use the proofs above.

- [Verifier](../../../experiments/phantom-counterexample/verify_fatpoint_projection.py)
- [Computational manifest](../../../results/phantom-counterexample/fatpoint-projection.md)
- Local output: `data/phantom-counterexample/fatpoint-projection.json`.

Class-zero, nonnegative bricks with a finite, nontrivial completed
deformation hull are now an explicit reusable input. For this family the
remaining Extension step is the ordinary-simple realization of (2), not
finiteness of its degree-zero hull. This changes the construction map
without settling either named conjecture.
