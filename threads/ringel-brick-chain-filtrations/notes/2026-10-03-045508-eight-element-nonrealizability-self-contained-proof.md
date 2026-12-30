# The eight-element quotient: self-contained nonrealizability proof

Date: 2026-10-03T04:55:08+09:00
Agent: Codex; runtime model and reasoning settings unchanged
Status: proved/agent after the requested bounded constructing-agent check.
No gap found in the central nonrealizability assertion. This is not an
independent external audit or an owner check. Trimness, minimality, and
the later canonical examples are outside this check.

## Statement and conventions

Over EVERY field k, put

    A=kQ/(yx,xz),    x:a->b, y,z:b->a.

Paths multiply in traversal order: yx means first y, then x.
All modules are finite-dimensional RIGHT A-modules.
The surviving path basis is

    e_a,e_b,x,y,z,xy,zx,zxy,

so dim_k A=8. We construct a complete surjection
q:tors A -> Q8 with eight-element target for which NO finite module N
has the same observation kernel:
q(T)=q(U) iff t_T(N)=t_U(N).

The finite object below is a quotient of tors A, not an enumeration
of the entire module category or torsion lattice.

## 1. Eight modules and a finite subquotient-closed family

For a word in arrows, use the uniserial module with one basis vector
at each successive vertex of that path, consecutive indicated arrow
actions equal to one, and all other basis-vector arrow actions zero.
Define

| Name | Top-to-socle word | Dimension vector (a,b) |
|---|---|---|
| Sa | simple at a | (1,0) |
| Sb | simple at b | (0,1) |
| Cx | x | (1,1) |
| Dy | y | (1,1) |
| Dz | z | (1,1) |
| B | zxy | (2,2) |
| P | xy | (2,1) |
| Z | zx | (1,2) |

For example B has basis b2,a2,b1,a1 and nonzero actions

    b2 z=a2, a2 x=b1, b1 y=a1.

This fixes its presentation without a matrix-convention ambiguity.
P=e_a A is projective. The first six modules are bricks.
For B, a map is determined by the image alpha*b2+beta*b1 of b2;
the relation b2*y=0 forces beta=0, so End(B)=k.
The assertion for the other five is immediate from their single
nonzero arrow or simple presentation.

Every radical layer is simple, so these modules are uniserial:
a proper submodule lies in the unique maximal submodule, and induction
gives the unique submodule at every smaller length. The nonzero
submodules, in increasing order, are

    Sa: Sa;                  Sb: Sb;
    Cx: Sb,Cx;               Dy: Sa,Dy;      Dz: Sa,Dz;
    B: Sa,Dy,P,B;            P: Sa,Dy,P;     Z: Sb,Cx,Z.

The nontrivial quotients are

    Cx/Sb=Sa, Dy/Sa=Sb, Dz/Sa=Sb,
    B/Sa=Z, B/Dy=Dz, B/P=Sb,
    P/Sa=Cx, P/Dy=Sa, Z/Sb=Dz, Z/Cx=Sb.

Thus E={Sa,Sb,Cx,Dy,Dz,B,P,Z}, together with zero, is closed under
submodules and quotients up to isomorphism. These are symbolic
statements over every field.

## 2. Why restriction to E is a COMPLETE quotient

For a torsion class T define

    R_T=T intersect E,    F_T=T-perp intersect E.

Orthogonals in E use ordinary Hom_A. Then

    R_T=left-perp_E(F_T),    F_T=(R_T)-perp_E.                 (1)

If X in E does not belong to T, its nonzero quotient X/t_T(X)
belongs to E intersect T-perp; the quotient map disproves left
orthogonality. If Y in E does not belong to T-perp, the nonzero
submodule t_T(Y) belongs to E intersect T and its inclusion disproves
right orthogonality. This proves the nontrivial inclusions in (1).

Arbitrary meets of torsion classes are intersections, and
(join_i T_i)-perp=intersection_i T_i-perp. Consequently

    R_(meet_i T_i)=intersection_i R_Ti,
    R_(join_i T_i)=left-perp_E(intersection_i F_Ti).            (2)

The second expression is the least realized shadow containing all R_Ti:
if R_Ti is contained in R_U for every i, then F_U is contained in all
F_Ti, and (1) gives R_(join_i T_i) contained in R_U.
This includes empty families. Hence T -> R_T is a complete lattice
surjection onto its realized shadows, ordered by inclusion.

## 3. All nine shadows, with no census assumption

Membership of P is equivalent to membership of Cx: use
0 -> Sa -> P -> Cx -> 0 and the quotient Cx -> Sa.
Membership of Z is equivalent to membership of Dz: use
0 -> Sb -> Z -> Dz -> 0 and the quotient Dz -> Sb.

Record membership only of Sa,Sb,Cx,Dy,Dz,B, with respective bits
1,2,4,8,16,32. The complete list of shadows is

    0, 1, 2, 5, 10, 18, 50, 58, 63.                         (3)

Here is an exhaustive derivation. Cx forces Sa; Dy,Dz,B force Sb;
B forces Dz; and Dy together with Dz forces B through
0 -> Dy -> B -> Dz -> 0. Containing both simples forces all modules
by composition series. These implications leave exactly the nine
patterns in (3).

All nine occur, respectively, at

    0, tors(Sa), tors(Sb), tors(Cx), tors(Dy),
    tors(Dz), tors(B), tors(Dy+Dz), mod A.                    (4)

To check exclusions in (4), the required Hom zeros are elementary:

    Hom(Dy,Dz)=Hom(Dz,Dy)=Hom(Dz,B)=Hom(B,Dy)=0.

For the first two, the generator's vanishing arrow forces its image
to be zero. A map Dz->B sends its b-generator to alpha*b2+beta*b1;
the y and zx annihilation conditions force beta=alpha=0.
A map B->Dy vanishes because B's top generator is killed by y,
whereas Dy's b-generator is not.

The b-top modules have no maps to Sa: explicitly,
Hom(Dy,Sa)=Hom(Dz,Sa)=Hom(B,Sa)=0. Also Cx has no maps to Sb.
Since left Hom-perpendiculars are torsion classes, these zeros exclude
precisely the additional unwanted modules. The indicated quotients and
extensions give all desired inclusions. Thus (3)--(4) are a symbolic
exhaustiveness proof, not extrapolation from a finite-field search.

Call this nine-element complete quotient Q9. Its full Hasse diagram is
specified by the following ten covers:

    0<1<5<63,
    0<2<10<58<63,
    2<18<50<58.

Their brick labels are

    Sa: 0<1, 58<63;       Sb: 0<2, 5<63;
    Cx: 1<5;
    Dy: 2<10, 50<58;      Dz: 2<18, 10<58;
    B: 18<50.

Only the two critical labels Cx and B are needed below; the finite
order and the specified generating classes already define the quotient.

## 4. The eight-element complete quotient

Identify the two elements 1 and 5 of Q9 and nothing else.
This is a lattice congruence. With every element of the other branch
{2,10,18,50,58}, both 1 and 5 have meet 0 and join 63.
Within 0<1<5<63, merging adjacent interior elements respects min and max.
This checks all meet/join comparisons.

The quotient map pi:Q9->Q8 is complete because Q9 is finite.
Compose it with (2). Explicitly q(T) is its mask in (3), with masks
1 and 5 identified. This is the promised eight-element COMPLETE map.
It contracts the Cx cover 1<5 and retains all other displayed covers,
in particular 18<50 labelled B.

For the global B-cover, the standard brick theorem gives

    L_B=tors(B) intersect left-perp(B) < U_B=tors(B).

It is a cover labelled B. Since Hom(Dz,B)=0,

    tors(Dz) <= L_B < tors(B).

By (3)--(4), tors(B) has mask 50, while L_B has mask 18:
it contains Sb,Dz,Z and cannot contain B. Thus q retains this actual
cover of tors A, not only the corresponding finite diagram edge.

## 5. The contracted classes force Nx=0 for EVERY candidate N

Assume that equality of N's actual torsion parts has kernel ker(q).
Since tors(Sa) and tors(Cx) have masks 1 and 5,

    t_(tors Sa)(N)=t_(tors Cx)(N).                            (5)

We have tors(Sa)=add Sa and

    tors(Cx)=Fac(P),     P=e_a A.                             (6)

Indeed Cx is a quotient of P, while Sa is a quotient of Cx and
0 -> Sa -> P -> Cx -> 0 puts P in tors(Cx). Fac(P) is a torsion
class because P is projective, proving both inclusions in (6).

The torsion part for Fac(P) is the trace of P,

    t_(Fac P)(N)=N e_a A.

Its b-component contains every n*x with n in N e_a.
The other side of (5) is a sum of Sa's and has zero b-component.
Therefore Nx=0.

This argument applies to an arbitrary finite N, with arbitrary
indecomposable summands and multiplicities. It is not a check of
only sums drawn from E or only bricks.

## 6. Nx=0 forces the retained B-cover to collapse

Put I=(x) and Abar=A/I. Then

    BI=BxA=Dy,     B/BI=Dz.                                  (7)

For any finite module V and any ideal I, the elementary identity is

    tors_A(V) intersect mod(A/I)=tors_(A/I)(V/VI).             (8)

To prove it, recall tors_A(V)=Filt(Fac V).
If X on the left is filtered by quotients of finite sums of V,
all its filtration factors are annihilated by I. Each quotient map
therefore factors through a sum of V/VI. This gives the inclusion
into the right side. Conversely V/VI belongs to tors_A(V), and
extensions and quotients formed in mod(A/I) are also such operations
in mod A.

Applying (8) to B and Dz gives

    tors_A(B) intersect mod Abar
       = tors_A(Dz) intersect mod Abar.                      (9)

Every submodule of N is an Abar-module because Nx=0.
Consequently (9) implies

    t_(tors B)(N)=t_(tors Dz)(N).

Since tors(Dz)<=L_B<=U_B=tors(B), monotonicity sandwiches the
two parts at the retained cover:

    t_(L_B)(N)=t_(U_B)(N).

But q(L_B) and q(U_B) are the distinct masks 18 and 50.
This contradicts the assumed equality of kernels and proves the claim.

The contradiction itself can also use tors(Dz) and tors(B) directly;
thus the general algebraic-quotient/brick-contraction theorem is not
needed for nonrealizability.

## External dependencies and exact verification scope

The proof uses elementary torsion-pair facts, traces of projectives,
and tors(V)=Filt(Fac V), all explained where needed above.
The brick-cover terminology and the global cover identification use
Ringel, Brick chain filtrations. A report, arXiv:2411.18427v4,
Theorem 2.7, Theorem 2.8 and Corollary 2.9,
source/bricks5.tex 380--434. It is stated for artin algebras and
bricks with division endomorphism rings, so no algebraic-closure
hypothesis is needed. The same facts appear in DIRRT's brick theorem.
No theorem about a finite list of indecomposable A-modules is used.

On this date the qpa preflight passed, qpa-rust 0.1.0.
The TWO EXISTING scripts were copied unchanged into the isolated root

    .research-scratch/ringel-brick-chain-filtrations/
      2026-10-03-bounded-negative-proof-recheck/

and rerun with uv from the canonical repository. The existing canonical
data files and active sessions were not overwritten.

The generator recomputed the fixed eight presentations over Q and GF(5),
including the Hom matrix, radical layers, quotient identifications,
solidity and P's projectivity, and its fixed finite lattice checks.
The separate certificate verifier also passed. Both replay output hashes
equal the original durable certificates:

    generator:
    f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1
    verifier:
    591a0e5d5659b8c40161bf70beda4d578bf993ebf4c97e3071401a6e8df23419

Original programs:
experiments/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.py
experiments/ringel-brick-chain-filtrations/verify_nonrealizable_finite_quotient.py

Original durable data:
data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json
data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient_verification.json

No new durable data file is needed: the replay is byte-identical.
Replay does not constitute an independent module implementation.
The any-field and all-finite-module assertions come from Sections 1--6,
not from two-field agreement or the old bounded multiplicity/support tests.

## Canonical implications

Attach this bounded proof/check to Claim 27 and update the ledger's
central-negative verification boundary. No correction to the central
claim was needed. Do not mark the entire Claim 27 package independently
audited: trimness and the length-three/minimality assertions were not
newly checked, and no independent external audit occurred.
No manuscript or research direction is changed by this checkpoint.


## Subsequently reported bounded independent logical check

Date: 2026-10-03T05:13:41+09:00
Provenance: dot, the parent coordinator, reported a separate bounded
independent check of this explicit proof. The present agent did not repeat
that check or inspect an independent review artifact.

Reported verdict: no gap in the symbolic argument over arbitrary fields
and arbitrary finite N. Reported scope: the path basis, eight module
chains/quotients, Hom vanishings, endpoint-closed complete quotient
construction, nine membership patterns, contraction of 1<5, trace forcing
Nx=0, and the ideal-restriction identity.

The reviewer emphasized that mod(A/I) need NOT be extension-closed in mod A;
the filtration proof here correctly does not assume it. The short exact
sequence 0 -> Sb -> Z -> Dz -> 0 was already explicit in Section 3; the
three Hom-to-Sa vanishings are now spelled out as well.

Excluded from the reported review: formal verification, artifact or QPA
rerun, trimness, minimality, later canonical examples, and novelty assessment.
This does not upgrade the entire Claim 27 package or constitute owner checking.
