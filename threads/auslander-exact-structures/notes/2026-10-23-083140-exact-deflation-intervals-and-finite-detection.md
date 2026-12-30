# Exact deflation intervals, finite detection, and information beyond AR sequences

Date: 2026-10-23T08:31:40+09:00
Agent: Codex (constructing agent)

The arguments below are proved/agent, not independently audited or owner-checked.
They apply existing Auslander, Enomoto, and Schlegel results. No priority or
new-classification claim is made. All examples are analytic; no computational
certificate or data output was produced.

## Literature boundary

The local catalog was checked before focused web discovery. The following
primary sources were read in their existing local versioned TeX sources:

- Ringel, *The Auslander bijections: How morphisms are determined by modules*,
  [arXiv:1301.1251v2](https://arxiv.org/abs/1301.1251v2),
  `references/items/arxiv/1301.1251v2/source/arxiv-source.tex`, lines 164--218
  (bijections), 788--818 (correct determiner formula), 3180--3210 (comparison
  with the AR picture). The full formula uses projectives almost factoring
  through a map, not the incorrect unrestricted cokernel formula.
- Enomoto, *Classifications of exact structures and Cohen-Macaulay-finite
  algebras*, [arXiv:1705.02163v4](https://arxiv.org/abs/1705.02163v4), source
  `references/items/arxiv/1705.02163v4/source/`, theorem labels `main`,
  `2regularcorresp`, and the paragraph at lines 618ff identifying defects.
  Theorems classify exact structures by defect subcategories and admissible
  structures by sets of permitted simple defects.
- Schlegel, *Exact Structures and Purity*,
  [arXiv:2406.19952v2](https://arxiv.org/abs/2406.19952v2),
  `references/items/arxiv/2406.19952v2/source/main.tex`, lines 906--959,
  labels `ideall`, `exideal` (projectivity ideals); lines 1031--1043,
  label `alm` (AR-generated exact structure and infinite radical).
  The classification by ideals, and the fact that all AR sequences can miss
  part of an exact structure, are already in this source.

Searches for exact structures, Auslander bijections, projective morphisms,
and the infinite radical found this direct overlap. They do not establish
novelty of the applications or examples below. We did not select an external
conjecture or start a resolution campaign.

## 1. Exact deflations form an explicit interval

Fix a finite-dimensional algebra A over k. All modules are finite-dimensional
left modules. Write H=Hom_A(C,Y) as a left End_A(C)^op-module. Denote by
L_C(Y) the lattice of right C-determined maps into Y modulo mutual
factorization. Auslander's bijection is

    eta_CY : L_C(Y) -> Sub_End(C)^op H,
    [f:X->Y] |-> Im Hom(C,f).

For an exact structure E on mod A, let P_E be its projectivity ideal:
p:Z->Y is in P_E if it lifts along every E-deflation ending in Y.
Equivalently, all E-defect functors annihilate p. In particular P_E contains
all maps factoring through ordinary projective modules.

**Proposition.** A right C-determined map f:X->Y is an E-deflation if and
only if P_E(C,Y) is contained in Im Hom(C,f). Consequently

    eta_CY({E-deflations in L_C(Y)}) = [P_E(C,Y), H].

Proof. Necessity is the definition of P_E. Conversely, suppose the stated
containment holds. Let p:Z->Y belong to P_E. For every h:C->Z, the composite
ph is in P_E(C,Y), hence factors through f. Right C-determination says that
p itself factors through f. Thus every P_E-map into Y lifts along f.
Since P_E contains all maps from ordinary projectives, f is an epimorphism.
For any p:Z->W in P_E and any a:W->Y, the map ap is in P_E(Z,Y), so ap
lifts along f. Hence the defect coker Hom(-,f) annihilates P_E. Schlegel's
exact-structure/ideal correspondence now says that f is an E-deflation. QED.

The interval is isomorphic to the submodule lattice of H/P_E(C,Y). Over an
algebraically closed field, its fixed dimension-vector pieces are the usual
quiver Grassmannians of this quotient, with the appropriate dimension shift.
This last observation supplies coordinates, not a new moduli theorem.

The endpoints determine E because they specify the whole ideal P_E; the
ideal correspondence recovers E. This is the useful connection to the
owner's defect classification: it converts a condition in the functor
category into a concrete interval for each pair of finite modules.

## 2. When can finitely many determiners detect all exact structures?

Here a finite list C_1,...,C_r detects exact structures if equality of their
right C_i-determined deflation sets for every target Y forces equality of
the exact structures. This fixes the test modules but permits all targets.

**Proposition.** Such a finite list exists if and only if A is
representation-finite. In finite type even the single pair (G,G), where
add G=mod A, suffices.

Proof in finite type. The interval at (G,G) recovers P_E(G,G). Every object
is a summand of a finite sum of G, so the two-sided ideal P_E is recovered
from this component by matrices, inclusions, and projections. Section 1
then recovers E.

Proof in infinite type. Put C=C_1+...+C_r. Choose a nonprojective
indecomposable X outside add C; this is possible since there are only
finitely many ordinary indecomposable projectives. The AR sequence ending
at X has simple defect

    S_X = Hom(-,X)/rad(-,X).

Let E_X be the exact structure whose defects are the finite filtrations
by S_X. This exists by the admissible defect classification and is the
smallest exact structure containing that AR sequence. For every Z in add C,
S_X(Z)=0, since a map from Z to X cannot be a split epimorphism. Evaluation
is exact, so every E_X-defect also vanishes at Z. Hence every E_X-deflation
f is Hom(C_i,-)-surjective. If f is additionally right C_i-determined,
testing 1_Y shows that f is split epic. Thus every observed interval is
the singleton [1_Y], just as for the split exact structure. Yet E_X is
not split. QED.

This is an obstruction to a proposed finite-observation method, not an
obstruction to using the full family of Auslander bijections. It also
explains why representation-finite tests alone hide an important difficulty.

## 3. Joins need information outside one interval

Work in representations of 1 -> 2 -> 3 over any field. Write [i,j] for the
representation with k on vertices i,...,j and identity maps inside that
interval. The six indecomposables are these interval modules. Put

    C=[1,2], Y=S_1, P=[1,3], d:P->S_1.

Hom(C,Y)=k and Hom(C,P)=0. The map d is right C-determined: among
indecomposables Z, a nonzero map Z->S_1 occurs only for Z=S_1,C,P.
The P-case factors through d. The other two are detected respectively
by C->S_1 and 1_C; neither resulting nonzero C->S_1 factors through d.
For direct sums the assertion holds componentwise. Thus eta_CY(d)=0,
and L_C(Y) has just two elements, [d] and [1_Y].

The defect F=coker Hom(-,d) takes value k on S_1 and C, and zero on
the other four indecomposables. Its composition factors are precisely
the two simple functors S_{S_1} and S_C, each once. Indeed evaluation
at each indecomposable is exact, each simple is supported at that object,
and the endomorphism division rings here are k.

Let E_1 and E_2 be the exact structures generated by the AR sequences
ending at S_1 and C, respectively. Their defect categories are
Filt(S_{S_1}) and Filt(S_C). Their join has defect category
Filt(S_{S_1},S_C). Therefore d is a deflation for their join, but for
neither E_1 nor E_2. We obtain

    eta(E_1 at C,Y) = eta(E_2 at C,Y) = {k},
    eta(E_1 join E_2 at C,Y) = {0,k}.

The same input intervals {k},{k} also arise from two split exact
structures, whose join still has interval {k}. Hence no rule using only
the two input intervals at this pair can always compute the join interval.

The global explanation is already visible in Schlegel's ideal theory:
meets of exact structures correspond to sums of projectivity ideals;
joins require the largest fp-idempotent ideal inside their intersection.
This closure condition is global. The example isolates its effect in
the smallest possible nontrivial submodule lattice.

## 4. A projective line invisible to the AR-generated exact structure

Let k be algebraically closed and use the Kronecker quiver 1 ==> 2.
Write P_n for the preprojective of dimension (n,n+1), with the two
arrow maps the first-n and last-n coordinate inclusions. Thus P_0=S_2
and P_1 is the projective at vertex 1. Set C=P_2 and Y=S_1.
For [a:b] in P^1(k), let R_[a:b] have dimension (1,1) and arrow maps a,b.
There are epimorphisms

    P_1 -> S_1,       R_[a:b] -> S_1,       1_{S_1}.

Their kernels are S_2^2, S_2, and 0. The standard preprojective AR
sequence 0->P_0->P_1^2->P_2->0 gives tau^- S_2=P_2, so the determiner
formula makes all these maps right C-determined. Direct arrow-matrix
compatibility gives

    End(C)=k, Hom(C,S_1)=k^2, Hom(C,P_1)=0,
    Im Hom(C,R_[a:b]->S_1)=k(a,b).

For the last equality, write a map C->R as rows u=(u_1,u_2) and
v=(v_1,v_2,v_3). Compatibility says
v_1=a u_1, v_2=a u_2=b u_1, v_3=b u_2, hence u is a multiple of (a,b).
Consequently these maps exhaust the whole submodule lattice of k^2:
zero, all lines, and k^2. They are all ordinary deflations.

Let E_AR be the smallest exact structure containing every AR sequence.
Its defects have finite length (Enomoto's admissible classification;
Schlegel's example `alm`). None of the above nonsplit epimorphisms
is an E_AR-deflation. Here is a direct check rather than an inference
from a drawing of the AR quiver.

For n>=2, Hom(P_n,S_1) has dimension n and Hom(P_n,P_1)=0. For each
[a:b], compatibility as above gives Hom(P_n,R_[a:b]) dimension one,
and its composite to S_1 is nonzero. Thus the two kinds of defects
take dimensions n and n-1 on P_n, respectively. A finite-length
functor has support on finitely many indecomposables, since its simple
factors each have singleton support. These defects have infinite
support, so cannot belong to E_AR.

Therefore the E_AR interval at (P_2,S_1) is only {k^2}, whereas the
ordinary exact structure gives Sub(k^2), including a whole P^1(k).
Both structures contain all the usual AR sequences and have the same
ordinary projective objects: every nonprojective indecomposable is the
endpoint of a nonsplit AR deflation. This is a concrete illustration of
exact data beyond the AR sequences, not a new claim that their quivers differ.

## Canonical implications

Create the authorized thread and its three claims: the interval description,
the finite-detection boundary, and the join obstruction. The Kronecker
calculation is explanatory evidence, not an extra independent catalog claim.
The global ideal classification and infinite-radical description retain
literature attribution. No existing thread, owner priority, or conjecture
status is changed.
