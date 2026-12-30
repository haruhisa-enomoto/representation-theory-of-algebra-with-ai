# Fixed-module solid posets and standard generators

Date: 2026-10-03T09:09:55+09:00
Agent: Codex (GPT-6)

Scope: finite-dimensional algebras over an arbitrary field, finite right
modules, actual submodules ordered by inclusion. No completed module is
substituted for M. All new arguments below are symbolic proved/agent,
not independently audited or owner-checked; no novelty claim is made.
The older examples are identified explicitly. No computation or data
certificate is used or produced.

Owner direction relayed by dot: stop categorical detection and the
tau-rigid follow-up; first understand Sol(M) intrinsically, including the
simple, projective-generator and injective-cogenerator benchmarks.

## 1. The lattice question has a negative answer

For Q=(1->2->3), put X=[1,2], Y=[2,3], M=X direct-sum Y.
Let U=soc X=S2 and V=soc Y=S3, embedded in their specified summands.
Then U,V,X direct-sum V,U direct-sum Y are solid in M:

- M/U=S1 direct-sum Y, with no S2 in its socle;
- M/V=X direct-sum S2, with no S3 in its socle;
- M/(X direct-sum V)=S2, and Hom(X,S2)=Hom(S3,S2)=0;
- M/(U direct-sum Y)=S1, and Hom(S2,S1)=Hom(Y,S1)=0.

But W=U direct-sum V is not solid: M/W=S1 direct-sum S2 and
the S2 summand of W maps nontrivially to the S2 quotient.
The two displayed common upper bounds intersect in W. A join of U,V
would have to contain W and lie in that intersection, so would equal W,
a contradiction. Dually their meet would have to equal W and does not exist.

This is the existing example in
[the torsion-part note, Section 5](2026-09-03-090503-torsion-part-theory.md).
The argument above proves the failure directly, over every field, without
enumeration or transfer from an evaluation on a completed module.

Thus no universal join/meet formulas, modularity, or semidistributivity
statement can hold for the original Sol(M). Sum and intersection already
fail in this same example.

## 2. Even when Sol(M) is a lattice, identities fail

Take Q=(2<-1->3). Let X have dimension one at 1,2 and identity arrow,
and Y dimension one at 1,3 and identity arrow. Put M=X direct-sum Y,
a=S2<=X, b=S3<=Y, c=a direct-sum b.

Every solid submodule is fully invariant: compose its inclusion with any
endomorphism of M and then with the quotient map. In particular it splits
under the two summand projections. Each summand has just the three
submodules 0, its socle and itself. Among the resulting nine pairs, precisely
X direct-sum b and a direct-sum Y are not solid: their quotients are S1
and their domains have nonzero maps onto S1. The remaining seven are

    0, a, b, c, X, Y, M.

Their covering relations are

    0<a, 0<b;  a<c, a<X;  b<c, b<Y;  c<M, X<M, Y<M.

This is a lattice. It is not join-semidistributive:

    c join X = c join Y = M,
    X meet Y = 0,
    c join (X meet Y) = c != M.

The five elements 0,a,X,Y,M form an N5 sublattice, so it is not modular
either. Duality gives a fixed-module example failing meet-semidistributivity.
This is the symbolic three-vertex form of the outward-D4 example with one
zero leaf in the earlier census, not a new experimental discovery.

## 3. Standard modules: exact descriptions

### Simple representatives

If S is the sum of one representative of each simple module, its submodules
are exactly the sums of subsets of these representatives. Complementary
subsets are Hom-orthogonal, so Sol(S) is the Boolean lattice B_n.

For any semisimple M, solidity requires taking each isotypic component
either in full or not at all: a proper nonzero part of one component has
a nonzero map to its complement. Thus the same Boolean description uses
the distinct simple types occurring in M.

### Projective modules and the regular module

For a finite projective P and U<=P,

    U is solid
    iff U is fully invariant and Ext^1_A(P/U,P/U)=0.       (P)

Proof: solidity implies full invariance. Conversely assume full invariance.
Every map P->P/U lifts to an endomorphism of P, so its restriction to U
vanishes. Apply Hom_A(-,P/U) to 0->U->P->P/U->0. Since P is projective,
the connecting map is an isomorphism

    Hom_A(U,P/U) ~= Ext^1_A(P/U,P/U).

For P=A_A, full invariance says precisely that U is a two-sided ideal.
Consequently

    Sol(A_A) = { two-sided ideals I | Ext^1_A(A/I,A/I)=0 },

ordered by inclusion of ideals. This is rigidity of the factor algebra
AS A RIGHT A-MODULE, not a claim that A/I is a homological ring epimorphism
or that I is idempotent. For a basic projective generator use (P), or
transport the regular-module description by Morita equivalence.

Every idempotent ideal I is solid: f(xy)=f(x)y=0 for any map
f:I->A/I and x,y in I, and I^2=I. The converse is false in Section 4.

### Injective modules and the injective cogenerator

For a finite injective E and U<=E,

    U is solid
    iff U is fully invariant and Ext^1_A(U,U)=0.           (I)

Any map U->E extends to an endomorphism of E. Under full invariance its
composite U->E/U is zero. Applying Hom_A(U,-) to the short exact sequence
gives Hom_A(U,E/U) ~= Ext^1_A(U,U), since E is injective.
This proves (I), including the converse.

For E=D(_A A), duality gives the order anti-isomorphism

    Sol_A(D(_A A)) -> Sol_{A-op}(_A A),
    U |-> D(E/U) <= _A A.

Equivalently U=D(A/I), inside D(A), where I is a two-sided ideal such that
A/I is rigid as a LEFT A-module; the order on these ideals is reversed.
These projective and injective descriptions are elementary homological
facts proved here, not assertions of new literature theorems.

## 4. The regular and injective benchmark need not be lattices

Let A=k(1 --a-> 2 --b-> 3)/(ab), with products read as successive paths.
Thus P1=e1A=[1,2], P2=e2A=[2,3], P3=e3A=S3 and
A_A=P1 direct-sum P2 direct-sum P3.

For J subset {1,2,3}, write I_J=A(sum_{j in J} e_j)A.
Then the EXACT nine elements of Sol(A_A) are

    { I_J : J subset {1,2,3} } union { ka }.

The eight I_J are solid because they are idempotent.
As a right module, ka=S2 and A/ka=S1 direct-sum P2 direct-sum S3;
this quotient has no S2 in its socle. Thus ka is also solid although
(ka)^2=0.

For completeness, every two-sided ideal is a coordinate span in the basis
e1,e2,e3,a,b: multiplication by e_i and e_j isolates its components and
each nonzero e_i A e_j is one-dimensional. Including a vertex forces all
incident arrows into the ideal. There are thirteen possibilities.
Apart from the nine displayed solids, the four are

| Ideal | Nonzero map to its quotient |
|---|---|
| kb | S3=kb maps to the surviving e3A=S3 summand |
| ka+kb | S2=ka maps to e2A/kb=S2 |
| I_{1}+kb | kb=S3 maps to the surviving e3A=S3 |
| I_{3}+ka | ka=S2 maps to e2A/kb=S2 |

This exhausts actual ideals, and every solid is an ideal, so it also
exhausts actual solid submodules.

The order on the I_J is subset inclusion. The extra element ka is above 0
and below exactly those I_J with 1 in J or 2 in J.
In particular ka and I_{3} have two incomparable minimal common upper
bounds I_{1,3}, I_{2,3}. Their intersection is ka+I_{3}, which is not solid.
This proves directly that Sol(A_A) is not a lattice.

The opposite algebra is isomorphic to A by reversing the vertex labels.
Hence Sol(D(_A A)) is the opposite of this nine-element poset and is also
not a lattice. These conclusions hold over every field.

For comparison, for the unbound one-arrow algebra k(1->2), Sol(A_A) is B2:
0, Ae1A=P1, Ae2A=soc(P1) direct-sum P2, A.
Sol(D(_A A)) is also B2. Thus Boolean behavior of a small hereditary
example must not be generalized to arbitrary projective/injective generators.

## 5. Fibers, brick filtrations, and limits of the inclusion order

For every solid U, the exact fiber is the already known interval

    { T | t_T(M)=U } = [T(U), left-perp(M/U)].

The evaluation is monotone and surjective, but its fibers need not form a
lattice congruence. Even for the one-arrow algebra and M=P1=[1,2],
Sol(M) is the chain 0<S2<P1, while

    t_{T(S1)}(P1)=0,   t_{T(S2)}(P1)=S2,
    t_{T(S1) join T(S2)}(P1)=P1.

Thus evaluation fails to preserve joins even though its target is a lattice.
The lower endpoint U->T(U) is not monotone: S2<P1 but
S2 does not belong to T(P1)=add(S1,P1).

For solid U<=V, there exist T<=T' evaluating to U,V respectively if and
only if Hom(U,M/V)=0. Necessity follows from torsion orthogonality.
For sufficiency take T=T(U) and T'=T(U,V).
Thus actual inclusion alone does not encode liftable pairs.
For flags the pairwise cross-Hom condition is exactly the existing
[Claim 3 compatibility theorem](2026-09-05-101536-compatible-cuts-and-extension-refinements.md),
using Ringel's complete-chain theorem.

Every atom U of Sol(M) lies in Filt(B) for a brick B: refine the solid cut
0<U<M to a brick chain filtration, whose first nonzero term must be U
by minimality. Moreover T(U)=T(B), since U is B-filtered and has B as a
quotient; hence U=t_{T(B)}(M). Atoms need not themselves be bricks: Sol(S direct-sum S) has only two
elements. Nor is every solid brick an atom: [1,2] contains its solid S2.

There is no universal homogeneous interpretation of join-irreducibles
even when Sol(M) is a lattice. Let A=k(1 --a-> 2 --b-> 1)/(ba)
and M=e1A, uniserial of composition sequence 1,2,1.
All four submodules 0,soc M,rad M,M are solid, so Sol(M) is a chain
and M is join-irreducible. But M is not homogeneous: its composition vector
(2,1) forces any hypothetical expression M in Filt(B) to have one factor,
while M is not a brick (the top-to-socle endomorphism is nonzero nilpotent).
Also Hom(soc M,M/rad M)!=0, exhibiting a nonliftable inclusion.

## 6. Prior-art map and interpretation

| Exact primary source | What it supplies |
|---|---|
| Pavon, [2509.12983v2](https://arxiv.org/abs/2509.12983v2), Section 1.3; local source 2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex, lines 325--368 | The fixed-object partition by the actual torsion sequence, and its interval fibers. This is precisely torsion pairs indistinguishable on M. |
| Enomoto, [2609.10217v2](https://arxiv.org/abs/2609.10217v2), Proposition 2.3 and Theorem 2.5(2); source/main.tex 340--395, 463--499 | Solid cuts equal torsion parts, explicit fiber endpoints, and finiteness for fixed M. This is the owner's published result. |
| Ringel, [2411.18427v4](https://arxiv.org/abs/2411.18427v4), Sections 10.4, 11.1(2), Theorem 11.2; source/bricks5.tex 1539--1582, 1607--1655 | Summand restriction, complete torsion chains and compatible brick-chain filtrations; the input for the existing compatibility theorem and the atom statement above. |

The earlier
[prior-art map](2026-10-02-204102-finite-completion-prior-art-and-torsion-shadows.md)
also distinguishes M-TF weight equivalence, torsion shadows, interval
reduction, and ideal torsion pairs/preradicals. None supplies lattice
operations for arbitrary fixed-M actual parts.

A representation-finite additive generator recovers tors A by summand
membership. The sum of all bricks in the tau-tilting-finite case is another
known benchmark (Asai--Iyama--Mousavand--Paquette, Proposition 5.9, as
located in the existing trim/prior-art note). Neither benchmark implies
the same conclusion for the smaller projective or injective generator.

The useful structural connection here is the projective/injective
rigidity criterion, alongside the distinction between actual inclusion
and compatible torsion-chain occurrence. Completion changes this object;
its good lattice properties must not be attributed to the original M.
No new direction, classification, or novelty certification is proposed.

## Canonical implications

- Fixed-M Sol(M), not categorical detection, is the present owner priority.
- The universal lattice assertion is refuted, including for projective and
  injective generators. Conditional modularity and semidistributivity
  assertions are also refuted by explicit symbolic examples.
- Record the elementary projective/injective rigidity descriptions and the
  exact standard-module benchmarks in Claim 33.
- Existing completion, density, and categorical-detection results retain
  their evidence levels; their follow-up routes are not resumed here.
