# A finite complete quotient that no module evaluation realizes

Date: 2026-10-02T21:24:58+09:00
Agent: Codex (Astra, high)
Status: proved/agent, not independently audited or owner-checked.
QPA checks over Q and GF(5) and the finite lattice certificate have
the exact scope stated below. The symbolic argument works over any field.
Authority: the owner's requested bounded follow-through on exact quotient
realization, relayed by dot. Neither manuscript is changed.

Follow-up: [the trim-paper comparison](2026-10-02-214940-trim-lattices-and-torsion-observations.md) verifies that
the non-realizable eight-element quotient is trim; its realizable
nine-element source quotient is not trim.

## Result and significance

There is an eight-dimensional algebra A and an eight-element complete
lattice quotient q:tors A -> Q which is NOT equal, even at the level
of kernels, to T |-> t_T(N) for any finite-dimensional module N.

In particular:
- finite module-evaluation quotients form a cofinal family, but not
  the entire family of finite complete quotients;
- an uncontracted brick need not have constant torsion part on fibers;
- allowing arbitrary module summands does not repair this example;
- finite module-evaluation quotients are not closed under taking
  further lattice quotients.

The incompatible retained brick has composition length four. Length
four is minimal for failure of retained-brick compatibility: every
retained brick of length at most three is constant on fibers of every
finite complete congruence. The eight-element quotient is minimal among
finite complete quotients retaining this particular brick. No global
minimality in algebra dimension or target cardinality is asserted.

## 1. Check of the finite-quotient premise

The earlier finite-quotient statement is valid with its COMPLETE
hypothesis; no hidden arrow-determined assumption is needed.

For any complete surjection q:L->Q with Q finite, a retained completely
join-irreducible j is the minimum of its fiber. Indeed q(x)=q(j)
implies q(x meet j)=q(j), and x meet j<j would imply
q(j)<=q(j*)<q(j). Its image is join-irreducible, with predecessor
q(j*): lift y<q(j) to x and use x meet j<=j*.

Conversely, for join-irreducible y in Q, let j be the meet of its fiber
and z the join of the fiber of y*. Completeness gives q(j)=y,
q(z)=y*. Every x<j has q(x)<=y*, hence x<=z by maximality of z
in its fiber. Thus j meet z is the greatest strict predecessor of j.
This proves the required bijection, including surjectivity.

DIRRT arXiv:1711.01785v4 supplies exactly the compatible framework:
- Proposition 2.6, source/arxiv-source.tex 927--975: a complete
  congruence is arrow-determined iff its quotient is weakly atomic.
  A finite quotient is weakly atomic, so arrow determination is a
  consequence, not an extra assumption.
- Lemma labelled quotcomp, source 1247--1259: a retained completely
  join-irreducible maps to one; no arrow-determined hypothesis.
- Theorem 3.3(c),(d), source 1433--1451: bricks correspond to completely
  join/meet-irreducibles.
- Theorem 3.11, source 1564--1569: equal brick labels are forcing
  equivalent.

For the finite retained-brick set S, j_B=T(B) is minimal in its fiber,
so B in T iff q(j_B)<=q(T). Finite-lattice join generation then gives

    q(T)=q(U) iff T intersect S = U intersect S,
    |S| = |JI(Q)|.

These assertions remain intact. They concern membership, which the
counterexample separates from the actual torsion submodule of a brick.

## 2. Algebra and eight explicit modules

Work with right modules over any field k. Paths multiply in traversal
order. Let the quiver have vertices a,b and arrows

    x:a->b,  y:b->a,  z:b->a,

with relations yx=0 and xz=0. The surviving paths are

    e_a, e_b, x, y, z, zx, xy, zxy.

Thus A=kQ/(yx,xz) has dimension eight.

Use row-vector actions. Define the following modules, with rows and
columns in the displayed vertex order a,b:

| Module | Dimension | x | y | z |
|---|---|---|---|---|
| Sa | (1,0) | 0 | 0 | 0 |
| Sb | (0,1) | 0 | 0 | 0 |
| Cx | (1,1) | [1] | [0] | [0] |
| Dy | (1,1) | [0] | [1] | [0] |
| Dz | (1,1) | [0] | [0] | [1] |
| B | (2,2) | [[0,0],[1,0]] | [[1,0],[0,0]] | [[0,0],[0,1]] |
| P | (2,1) | [[0],[1]] | [[1,0]] | [[0,0]] |
| Z | (1,2) | [[1,0]] | [[0],[0]] | [[0],[1]] |

B is the uniserial with top-to-socle word zxy; P has word xy, and
Z has word zx. P is the indecomposable projective at a.

The first six modules are bricks. For B, an endomorphism has matrices
F_a,F_b commuting with x,y,z. Commuting with y forces their first
diagonal entries to agree and their relevant off-diagonal entries
to vanish; commuting with z does the same for the second entries;
commuting with x identifies the two diagonal values. Thus both
matrices are the same scalar identity. More generally all Hom
equations here identify individual matrix entries or set an entry
to zero: no rank assertion depends on the characteristic.

Put E={Sa,Sb,Cx,Dy,Dz,B,P,Z}. The nonzero submodules, in increasing
order, are exactly

    Sa: Sa                   Sb: Sb
    Cx: Sb,Cx                Dy: Sa,Dy
    Dz: Sa,Dz                B: Sa,Dy,P,B
    P:  Sa,Dy,P              Z: Sb,Cx,Z.

All eight are uniserial. Their subquotients also belong to E (or are
zero): notably B/Sa=Z, B/Dy=Dz, B/P=Sb, P/Sa=Cx,
P/Dy=Sa, Z/Sb=Dz, Z/Cx=Sb. Consequently E is closed under the
torsion submodules and torsion-free quotients of each of its objects.

All the listed cuts are solid. The Hom dimensions, in the above order,
are given by this reproducible table:

    1 0 0 1 1 1 1 0
    0 1 1 0 0 0 0 1
    1 0 1 1 1 1 1 1
    0 1 1 1 0 1 1 1
    0 1 1 0 1 0 0 1
    0 1 1 0 1 1 0 2
    1 0 1 1 1 2 2 1
    0 1 1 0 1 0 0 2.

## 3. A nine-element complete quotient

For a torsion class T write R=T intersect E and F=T-perp intersect E.
They determine one another by Hom orthogonality inside E.

To see the nontrivial direction, if X in E does not belong to T, its
nonzero torsion-free quotient lies in E and witnesses
Hom(X,F) nonzero. Dually, if X does not belong to T-perp, its nonzero
torsion submodule lies in E and witnesses Hom(R,X) nonzero.
Hence R=left-perp_E(F) and F=R-perp_E.

Every closed pair is realized by the global torsion class left-perp(F).
Thus T->R is onto the finite Hom-orthogonal concept lattice.
Membership R preserves arbitrary meets; membership F preserves arbitrary
joins on the torsion-free side. This proves that T->R is a COMPLETE
lattice quotient. This particular proof needs no finiteness theorem
or unverified assertion about unrestricted torsion shadows.

Membership of P is equivalent to membership of Cx: P is an extension
of Cx by Sa, and Sa is a quotient of Cx; conversely Cx is a quotient
of P. Similarly membership of Z is equivalent to membership of Dz.
We may therefore encode the quotient using only the six bricks, in
the order Sa,Sb,Cx,Dy,Dz,B, with bit values 1,2,4,8,16,32.

The nine shadows are

    0, 1, 2, 5, 10, 18, 50, 58, 63.

Their covers are

    0<1<5<63,
    0<2<10<58<63,
    2<18<50<58.

The corresponding cover labels are:

    0->1 Sa, 1->5 Cx, 5->63 Sb,
    0->2 Sb, 2->10 Dy, 10->58 Dz, 58->63 Sa,
    2->18 Dz, 18->50 B, 50->58 Dy.

This list can also be read directly from the Hom table; its computation
is a finite verification of an explicitly stated nine-element lattice.

## 4. The eight-element quotient and the failed brick

Identify only the two elements 1 and 5 in the nine-element lattice.
This is a lattice congruence: they are the two interior elements of
the separate chain 0<1<5<63. With every element of the other branch,
both have meet 0 and join 63; inside their chain the identification
respects min and max. Its target Q has eight elements.

Compose with the complete quotient of Section 3. Since the second
map has finite source, the composite q:tors A->Q is complete.

The brick Cx is contracted, and Sa,Sb,Dy,Dz,B are retained.
In particular T(B) has shadow 50, while its unique lower cover
T(B) meet left-perp(B) has shadow 18. These are not identified.

However, for T=T(Sa) and U=T(Cx), the shadows are 1 and 5, so
q(T)=q(U), while

    t_T(B)=Sa,         t_U(B)=P,

the actual length-one and length-three submodules of B.
The retained-brick compatibility assertion is therefore false.

There is no conflict with DIRRT's forcing results:
Cx does not force B. Indeed this complete congruence contracts Cx
but retains B. The example also makes strict the earlier containment
of forcing predecessors inside the recursive brick-filtration tests:
Cx is a label in the filtration (Sa,Cx,Sb) of B, yet does not force B.

## 5. Why no other finite module can realize this kernel

Suppose N had ker(T->t_T(N))=ker(q). The identified classes above imply

    t_(T(Sa))(N) = t_(T(Cx))(N).

Now T(Sa)=add(Sa), while T(Cx)=Fac(P), where P=e_a A is projective.
Indeed Cx is a quotient of P and 0->Sa->P->Cx->0, with Sa a
quotient of Cx. These show both inclusions; Fac(P) is a torsion class.

The torsion part for Fac(P) is the trace of P in N, namely N e_a A.
Its b-component contains the entire image N_a x. The torsion part
for add(Sa) has zero b-component. The displayed equality therefore
forces N_a x=0, i.e. N is an A/(x)-module.

For such N, torsion evaluation factors through

    tors A -> tors(A/(x)),   T -> T intersect mod(A/(x)),

because all submodules of N are annihilated by x. DIRRT Theorem 5.15
states that this algebraic quotient contracts a brick-labelled cover
exactly when the brick is not annihilated by the ideal. Since Bx is
nonzero, it contracts the B-cover T(B)*<T(B). Consequently evaluation
on N identifies these two classes as well.

But q retains that cover. This contradiction rules out EVERY finite
N, without any restriction on indecomposability, filtration, or brick
summands. It is stronger than the finite support computation.

This is non-realizability of this specific quotient map/kernel. It
does not assert that the abstract eight-element lattice cannot occur
from some different evaluation map.

## 6. Structural positive results and size boundary

For a retained brick D in any finite complete quotient, both statements

    t_T(D)=D,     t_T(D)=0

are constant on each fiber. The first follows from the retained
join-irreducible j_D=T(D); the second from the retained meet-irreducible
m_D=left-perp(D). The dual of the minimum-fiber argument gives
T<=m_D iff q(T)<=q(m_D). DIRRT's equal-label forcing equivalence
ensures retention on both sides.

Moreover every simple composition factor of D is retained.
This is already DIRRT Proposition labelled topbottomlatsimpleforce(d),
source 1627--1651: a simple S forces a brick D iff S is a subfactor.
One can also see it directly: the join of the retained simple torsion
classes has the same q-image as the top. Minimality of j_D then puts
D in the Serre subcategory generated by those retained simples.

Suppose comparable T<=U in one fiber have different torsion parts on D.
The common zero/full status forces

    0 < t_T(D) < t_U(D) < D.

The nonzero middle module H=t_U(D)/t_T(D) belongs to U intersect
T-perp and has length at most length(D)-2. If length(D)<=3,
H is simple. It is a composition factor of D and hence retained;
but H belongs to U and not T, contradicting constancy of retained
brick membership. Any two members of a complete fiber can be compared
with its minimum and maximum, so this proves:

**Positive theorem.** If all retained bricks of a finite complete
quotient have length at most three, the quotient is realized exactly
by their finite direct sum. In particular length four is minimal
for an incompatible retained brick. This is attained by B above.

More generally, DIRRT Theorem 3.4 and Lemma modgivesbrick show that H
contains a brick image of an endomorphism; this brick labels a cover
inside [T,U], and so is contracted. Any counterexample therefore has
a contracted NONSIMPLE brick subfactor in this proper middle layer.

Two other genuine sufficient regimes are:
- finite algebraic quotients tors A -> tors(A/I): every retained brick
  is annihilated by I, so its parts depend only on the restriction;
  the finite sum of all such bricks realizes the quotient;
- A tau-tilting finite and all retained bricks multiplicity-free:
  DIRRT Corollary labelled elemforc, source 2041--2051, says every
  brick subfactor of a retained brick forces it. A nonzero H would
  contain a retained brick in a contracted interval, a contradiction.

The eight-element target is minimal for retaining this B. Dy forces
B because its canonical cover T(Sb)<T(Dy) changes B from zero to
its Dy submodule; constancy of the zero test above proves forcing.
Dz forces B dually: at the cover left-perp(Dz) below
left-perp(Dz) join T(Dz), B changes from proper to full, since
0->Dy->B->Dz->0 and Hom(Dy,Dz)=0. Sa and Sb force B by the simple
subfactor result. Thus every finite complete quotient retaining B
must retain Sa,Sb,Dy,Dz,B. Restrictions to these five bricks already
have eight different values in Section 3, so such a quotient has
at least eight elements.

Within the nine-element quotient there are exactly thirteen
congruences. The certificate verifier checks all of them and all
256 supports of sums of E. The other twelve quotients are realized,
with the actual inclusion order; this one is the only failure.
These are bounded minimality statements, not a census of all algebras.

## 7. Reproducibility and status

The source-faithful QPA preflight passed: qpa-rust 0.1.0.
The generator constructs the algebra and eight modules over Q,
checks relations, dimensions, Hom spaces, brick endomorphism dimensions,
radical layers, every nonzero prefix inclusion and its quotient,
solidity, and P's projectivity. The identical certificate is obtained
over GF(5). The symbolic matrix argument above supplies the any-field
scope; field sampling alone is not its proof.

The host then checks all 256 subsets of E for Hom closure, the nine
shadows, their traces and covers, all 729 congruence triples, and all
32 sums of retained bricks. A separate small verifier reads the
saved certificate and checks all thirteen congruences and 256 module
supports, including order reflection. It is a constructing-agent
verification, not an independent audit or module implementation.

Commands:

    uv run python experiments/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.py
    uv run python experiments/ringel-brick-chain-filtrations/verify_nonrealizable_finite_quotient.py

Outputs, both ignored:
- data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json
  SHA-256 f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1.
- data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient_verification.json
  SHA-256 591a0e5d5659b8c40161bf70beda4d578bf993ebf4c97e3071401a6e8df23419.

This resolves the requested missing implication negatively and
distinguishes cofinal completion from exact realization. A full
classification of the realizable subfamily remains open. The earlier
finite brick-sum criterion remains valid, but is not presented as a
structural classification. No further search is started.

Primary source: Demonet--Iyama--Reading--Reiten--Thomas,
*Lattice theory of torsion classes: Beyond tau-tilting theory*,
https://arxiv.org/abs/1711.01785v4; exact source locators above.
No publication priority or exhaustive novelty claim is made.
