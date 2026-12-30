# Torsion-interval transport and rank preservation

Date: 2026-10-25T15:26:59+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The cotilting model of Claim 152 preserves an entire interval of torsion
pairs, including functorial finiteness. Comparing mutation degrees then
shows that its algebra has exactly as many simple classes as the original
algebra. Thus this construction cannot provide a strict rank reduction for
a hypothetical minimal counterexample. Under finite-size uniqueness, its
cotilting class has finitely many relative simple objects, but those objects
need not form a semibrick. No bound on brick filtration length is obtained.

## 1. Transport of torsion-free classes

Work with finite left modules over a field k. Start with any nested
functorially finite torsion classes T_0 subset T_1 in mod A. Write
F_i=T_i^perp, with torsion radicals t_i and torsion-free quotients f_i.
Use the notation and exact equivalence of the
[cotilting-model note](2026-10-25-143028-cotilting-model-for-the-finite-boundary-intersection.md):

    H = T_1 intersect F_0,
    P = f_0(T),       Gamma = End_A(P)^op,
    F = Hom_A(P,-): H -> C = Sub_Gamma N.

Here T is the basic Ext-progenerator of T_1, and C contains all projective
Gamma-modules. Assume H is nonzero. There is an order isomorphism

    [F_1,F_0] in torf(A)  ->  [0,C] in torf(Gamma),
    E                    |-> F(H intersect E).                  (1)

It preserves and reflects functorial finiteness. Its inverse sends D to

    E_D = {X in F_0 : Hom_A(P,X) belongs to D}
        = (F^(-1)D) * F_1,                                    (2)

where X*Y denotes objects fitting into 0 -> X' -> Z -> Y' -> 0
with X' in X and Y' in Y. Categories are understood up to isomorphism.

### The order isomorphism

For X in F_0, every map P -> X factors through t_1(X), which belongs
to H. Consequently

    Hom_A(P,X) = F(t_1(X)).

Given a torsion-free class D contained in C, the first class in (2) is
closed under submodules and extensions: Hom_A(P,-) is left exact, and
D is closed under submodules and extensions. It contains F_1. The
torsion sequence 0 -> t_1(X) -> X -> f_1(X) -> 0 proves the extension
description in (2), including its converse.

Conversely let F_1 subset E subset F_0 be torsion-free. The exact
equivalence makes F(H intersect E) extension-closed. To prove submodule
closure, consider a Gamma-monomorphism F(Y) -> F(X) with X in H intersect E.
Submodule closure of C puts Y in H; fullness realizes the map by
u:Y -> X. If K=ker_A u, then t_1(K) belongs to H and

    F(t_1(K)) = Hom_A(P,K) = 0.

Faithfulness on H gives t_1(K)=0, so K belongs to F_1. The image of u
is a submodule of X, hence lies in E. Therefore Y lies in E as an
extension of this image by K. This proves submodule closure.

For X in F_0, the condition t_1(X) in E is equivalent to X in E:
one direction uses submodule closure, and the other the torsion sequence
with f_1(X) in F_1 subset E. This verifies both inverse identities.

### Functorial finiteness

First recall that T' intersect F' is functorially finite whenever T'
and F' are respectively functorially finite torsion and torsion-free
classes. A right F'-approximation can be restricted to its T'-torsion
submodule. A left T'-approximation can be followed by its F'-torsion-free
quotient. Submodule closure of F' and quotient closure of T' keep both
approximating objects in the intersection.

If E in (1) is functorially finite in mod A, this observation makes
H intersect E=T_1 intersect E functorially finite in mod A, hence in H.
Its image is functorially finite in C. Composing approximations with
those for C in mod Gamma proves functorial finiteness in mod Gamma.

For the reverse direction, if D is functorially finite in mod Gamma,
restrict its approximations to C and transport them to H. Since H is
functorially finite in mod A, F^(-1)D is functorially finite in mod A.
The extension product of two functorially finite subcategories of a
module category is functorially finite. Applying this to (2), with the
functorially finite class F_1, proves the assertion. This last input is
the Gentle--Todorov theorem and its dual; a source locator is below.

An order isomorphism of intervals preserves covers. These are also covers
in the full torsion-free lattices: every class between two members of
an interval belongs to that interval. This observation will let us compare
mutation degrees, rather than just the order on functorially finite classes.

## 2. A cofinite interval forces equality of ranks

Now impose the hypotheses of Claim 152: A is basic and brick-infinite,
has n simple classes, and has only finitely many unfaithful brick classes.
Take the canonical endpoints

    T_0=T(DA),       T_1={}^perp A.

The preceding notes give finitely many torsion-free classes outside
I=[F_1,F_0], all functorially finite. They also give r<=n for the number
of simple Gamma-classes. In fact,

    r=n.                                                       (3)

To prove this, use the mutation graph of functorially finite torsion-free
classes. It is n-regular for A: deleting any one of the n summands of a
support tau-tilting pair gives precisely one other completion. Its edges
are covers in the full torsion-free lattice. The latter assertion uses
Demonet--Iyama--Jasso's mutation theorem, which allows the intervening
torsion class to be arbitrary, together with the usual mutation/Hasse
correspondence.

There are infinitely many vertices, since brick-infinitude is equivalent
to tau-tilting infinitude. Only finitely many vertices lie outside I.
Since each has degree n, only finitely many vertices inside I are adjacent
to an outside vertex. Choose a vertex inside I with all n neighbors
inside I. The isomorphism (1), including preservation of functorial
finiteness, sends its n edges to n distinct mutation edges at a vertex
for Gamma. The latter graph has degree r. Thus n<=r, proving (3).

No connectivity of the mutation graph is needed. The argument is over
an arbitrary field and does not assume U(A). In particular, infinitude
does not repair the possible lack of a rank drop illustrated by D4:
under the cofinite-faithfulness hypothesis it rules out a rank drop.

## 3. A finite list of relative simple objects

A relative simple object of C means a nonzero object S with no exact
sequence 0 -> X -> S -> Y -> 0 having nonzero X,Y in C. These are
simples for the inherited exact structure, not necessarily ordinary
Gamma-simple modules.

Every nonzero map S -> X with X in C is monic. Indeed, its kernel and
image are submodules of objects of C and hence belong to C. A nonzero
proper kernel would contradict relative simplicity. In particular, S
is a brick. Since S embeds into a finite sum of N, one nonzero component
S -> N is monic, and therefore

    dim_k S <= dim_k N.                                        (4)

Distinct relative simples of equal k-dimension are Hom-orthogonal:
a nonzero map would be an isomorphism. Thus if every semibrick in C has
at most w members, the number m of relative simple classes satisfies

    m <= w dim_k N.                                            (5)

This does not require brick-discreteness. Every object of C has a finite
filtration by relative simple objects, by induction on ordinary dimension.

There is also a lower bound m>=r whenever m is finite. The inclusion
C -> mod Gamma induces an isomorphism on Grothendieck groups. Explicitly,
for a projective presentation

    0 -> K -> Q -> M -> 0,

both K and Q belong to C, and [M] is sent back to [Q]-[K]. Schanuel's
lemma proves independence of the presentation, and the horseshoe lemma
proves additivity. For M in C the short exact sequence is a relation
in K_0(C), so this is an inverse. Hence K_0(C) has rank r. Relative-simple
filtrations generate K_0(C) by m classes, proving m>=r. No Jordan--Hölder
property or independence of these m classes is asserted.

Under U(A), every semibrick in H, hence in C, has at most n-1 members.
An n-element semibrick would have to be the ordinary A-simples, but a
simple submodule of A does not belong to T_1. Combining (3)--(5) gives

    n <= m <= (n-1) dim_k N.                                   (6)

In particular, some two distinct relative simples admit a nonzero map.
Under F^(-1) they are still relative simples and bricks, but such a map
need not be an ambient A-monomorphism. For any nonzero map between these
relative simples in H, its ambient kernel belongs to F_1 and its ambient
cokernel belongs to T_0. For the kernel, apply the construction in the
proof of (1): t_1(ker u) is an admissible subobject in H and must vanish.
For the cokernel Q, the epimorphism from the target to f_0(Q) has kernel
in H, so relative simplicity forces f_0(Q)=0. Thus Q belongs to T_0.

These defects explain why a list of at least n relative simple objects
is not yet the competing semibrick required by the conjecture. The D4
example in the previous note already has this behavior.

## 4. Both homological dimension bounds are sharp under U

Continue under the canonical hypotheses and U(A). The previous model
gives id_Gamma N<=1 and pd(P_Gamma)<=1. In fact,

    id_Gamma N=1,       pd(P_Gamma)=1.                          (7)

If N were injective, its cotilting sequence

    0 -> N_1 -> N_0 -> D Gamma -> 0

would split, so D Gamma would belong to add N. Then C=Sub N=mod Gamma.
The n ordinary Gamma-simples would give an n-element semibrick in H,
contradicting the observation preceding (6).

Suppose instead that the right Gamma-module P were projective. Then
E=P tensor_Gamma - would be exact on all of mod Gamma. For any M choose
0 -> K -> Q -> M -> 0 with Q projective. The submodule K belongs to C.
Applying E gives an exact sequence

    0 -> E(K) -> E(Q) -> E(M) -> 0.

Here E(K) belongs to H and E(Q) belongs to add P. Since P is relatively
Ext-projective in H, Ext^1_A(P,E(K))=0. Applying Hom_A(P,-) and using
the unit isomorphisms for K,Q identifies the natural unit

    M -> Hom_A(P,E(M))

with an isomorphism. By adjunction E is fully faithful on all Gamma-modules.
It sends their n ordinary simples to an n-element A-semibrick, which U(A)
forces to be precisely the ordinary A-simples. Choose a simple S in the
socle of A. For the corresponding Gamma-simple L, the unit gives

    Hom_A(P,S) = Hom_A(P,E(L)) != 0.

Composing a nonzero map P -> S with S -> A contradicts P in {}^perp A.
This proves (7). The argument does not assume that the image of a fully
faithful exact functor is extension-closed.

## 5. Literature inputs and the remaining problem

- Xiao-Wu Chen, *On extensions of covariantly finite subcategories*,
  [arXiv:0809.3387v2](https://arxiv.org/abs/0809.3387v2), local
  `source/arxiv-source.tex`, lines 94--124, Theorem `mainthm`. This states
  the Gentle--Todorov theorem for an abelian category with enough
  projectives. Applying its dual, using enough injectives, supplies the
  contravariant half used in Section 1.
- Demonet--Iyama--Jasso, *Tau-tilting finite algebras, bricks, and g-vectors*,
  [arXiv:1503.00285v6](https://arxiv.org/abs/1503.00285v6), local
  `source/content.tex`, lines 243--245 (arbitrary-field conventions),
  349--401 (theorem `tau-tilting-theory`, proposition `arrows-mutations`,
  and the explicit regularity conclusion), 475--488 (finiteness of the
  functorially finite torsion and torsion-free sets), and 505--529
  (theorem `main-torsion-classes`). The mutation results there attribute
  the two-complement and Hasse statements to Adachi--Iyama--Reiten.

The remaining configuration is an infinite, brick-discrete cotilting
class over an n-simple algebra, with finitely many relative simple
objects and semibrick size at most n-1, arising from the canonical
interval of the original A. Its brick filtrations may have unbounded
length. The statements above neither bound that length nor transport
U(A) to all Gamma-modules. They do not resolve finite-size uniqueness.

## Canonical implications

Strengthen Claim 152 with the torsion-free interval correspondence,
rank equality, finite relative-simple bound and the exact dimensions (7).
Update the active map to exclude strict rank reduction through this
particular construction and retain the full arbitrary-rank proof target.
All new assertions retain constructing-agent provenance. No independent
audit or new data file is part of this checkpoint.
