# A single repeated simple: an intrinsic lattice criterion

Date: 2026-10-03T09:36:40+09:00
Agent: Codex (GPT-6)

Scope: the owner's fixed-module lattice classification question.
The new criterion and proof below are constructing-agent work, proved/agent,
not independently audited or owner-checked. Publication priority is
unestablished. No enumeration, computation certificate, or completion is used.

## 1. Why this family

Composition-multiplicity-free modules have every submodule solid, so
their solid poset is already the distributive submodule lattice.
The first departure is a single simple occurring twice.
The preceding length-four example has Loewy length two and exactly
this form; its obstruction is one map from the lower copy to the upper copy.

We therefore ask: for Loewy-length-two modules with multiplicity-free
top and radical, one common simple, and a nonzero self-extension component,
does the extension data itself characterize lattice existence?

The answer below is exact for this stated family. It does not classify
all Loewy-length-two modules or all distributive modules. In particular,
the nonzero self-extension component is essential to the proof and is
not silently omitted.

## 2. Assumptions and intrinsic extension data

Let A be a split basic finite-dimensional algebra over an arbitrary field k,
with Jacobson radical J satisfying J^2=0. Equivalently we may present
A=kQ/(all paths of length two), with right representations following arrows.

Let R=rad M and T=top M be composition-multiplicity-free semisimple modules,
and suppose the sets of their simple types intersect in exactly {S}.
Write

    R = direct sum of R_j,       T = direct sum of T_i.

Let xi in Ext^1_A(T,R) be the class of 0->R->M->T->0.
Let xi_{j,i} in Ext^1_A(T_i,R_j) be its pullback-pushout components.
Assume xi_{S,S} is nonzero.

For a top type i, put N(i)={j : xi_{j,i} != 0}. Define

    O = N(S),
    I = { i : xi_{S,i} != 0 }.

Thus O lists radical types receiving a nonzero component from the top S;
I lists top types sending a nonzero component to the radical S.
Both contain S. Only nonvanishing is used, so choices of identifications
of simple summands and rescaling do not change O or I.

## 3. The decisive Hom lemma

Every actual submodule U is uniquely described by two subsets

    B subset of the radical types, H subset of the top types,
    N(i) subset B for every i in H.

Here U intersect R is the sum over B and the image of U in T is the sum
over H. For these submodules,

    dim_k Hom_A(U,M/U) =
      1  if O subset B and H intersect I is empty,
      0  otherwise.                                      (1)

Proof. At every vertex other than S, M has dimension at most one.
At S it has dimension two, with its radical line k u and a lift v
of the top. The nonzero self-extension component means some loop sends
v to a nonzero multiple of u. Thus its invariant subspaces are precisely
0,k u,k u+k v. All submodule spaces are consequently fixed coordinate
choices; there are no extra diagonal lines or choices of lifts.
Arrow stability is exactly N(H) subset B. This proves the first assertion
and also identifies Sub(M) with the order-ideal lattice of the height-two
incidence poset (radical occurrences below adjacent top occurrences).
In particular Sub(M) is distributive.

A map U->M/U can have a nonzero vertex component only at S, because
every other simple occurs only once in M. This requires the radical
copy of S in U and the top copy outside U. Its only possible component
is a scalar map k u->k v.

Incoming arrows from included top types to the radical S force this
scalar to vanish unless H intersect I is empty. Outgoing arrows from
the top S to radical types remaining in M/U force it to vanish unless
O subset B. When both conditions hold, all arrow equations hold for
every scalar. The loop is zero on both these one-dimensional spaces.
This proves (1). The conditions already imply that the radical S lies
in U and the top S lies outside it, since S belongs to both O and I.

An equivalent geometric description of the excluded cuts is useful.
Let K be the semisimple radical submodule with types O, and let Z be
the inverse image of the sum of top types outside I. Then

    Sol(M) = Sub(M) minus the interval [K,Z].              (2)

Formula (2) is a consequence of the explicit Hom computation, not
a replacement of the question by a lattice-theoretic tautology.
The boundaries K and M/Z have lengths |O| and |I| respectively.

## 4. Exact criterion and operations

Under the assumptions in Section 2,

    Sol(M) is a lattice  iff  |O|=1 or |I|=1.             (3)

If |O|=1, Sol(M) is closed under ordinary submodule sums, so its join
is sum. Indeed O={S}. If a sum of two solid submodules were forbidden
by (1), one of its summands would contain the radical S. That solid
summand must contain a top type in I, and the sum would contain it too,
a contradiction. A finite sum-closed poset containing 0 is a lattice.
For the meet, take the ordinary intersection W. If W is forbidden,
delete its radical S coordinate. This remains a submodule because W
contains no top type in I. Every solid submodule below W must omit that
coordinate, so the deletion is precisely the intrinsic meet.

If |I|=1, Sol(M) is closed under ordinary intersections, so meet is
intersection. If an intersection were forbidden, each solid operand
would contain every radical type in O and therefore the sole top type
in I, namely S; its intersection would also contain S, a contradiction.
The intrinsic join is the usual sum W if it is solid. Otherwise add
the unique top-S-generated submodule E_S with radical types O and
top S (concretely E_S=M e_S A). Since W already contains O, this adds
only the missing top S. Every solid upper bound of W must include it.

For necessity suppose |O|>1 and |I|>1. Inside R choose

    U = radical S,
    V = sum of the radical types O minus {S}.

Both are solid by (1), and U+V=K is not. Choose i in I minus {S}.
There are solid common upper bounds

    L: radical types O, top types {S},
    W: radical types O union N(i), top types {i}.

Their intersection is exactly K: their top types differ and the radical
intersection is O. A join of U,V would have to equal K, impossible.
For the same reason L,W have no meet. This proves (3) over every field.

If both cardinalities are one, Sol(M) is closed under both ambient
operations, hence is a distributive sublattice of Sub(M).
No such distributivity claim is made here for all the other positive cases.
No assertion of lattice-operation preservation by torsion evaluation is
deduced from (3).

## 5. The small examples now have one explanation

For the preceding four-dimensional module

    x:1->1, a:1->2, b:3->1, c:3->2,
    x(v)=u, a(v)=w, b(z)=u, c(z)=w,

we have R=S1+S2, T=S1+S3, S=S1,
O={S1,S2}, I={S1,S3}. The criterion explains its missing join as
two-sided branching of the nonzero extension components around S1.
The arrow c can be zero without changing this obstruction.

For a smaller one-sided example retain only x:1->1 and a:1->2 and take
M1=k u+k v, M2=k w, with x(v)=u and a(v)=w.
Then O={S1,S2}, I={S1}. Sub(M) consists of
0,k u,k w,k u+k w,M. Only k u+k w is not solid.
Thus Sol(M)=B2: the intrinsic join of k u and k w is M, not their sum.
This positive example is indecomposable, non-semisimple, and has repeated
composition factors. It is not covered by submodule closure of add(M):
M is indecomposable and its nonzero simple submodules are not in add(M).

These examples are discriminators for the same structural criterion,
not a case-by-case enumeration. The extension data, rather than the
cardinality of Sol(M), explains the transition.

Correction to oral/chat wording: the earlier module with vertex spaces
(k^2,k,k) has composition length FOUR, not five. Its recorded definition,
Hom calculation and counterexample remain unchanged.

## 6. Incorporating the reported independent review

The verbatim inbound message is from dot, relaying an
independent bounded review. The full separate report and reviewer identity
were not supplied. Treat the following as reported review scope:

| Checked in the reported review | Not included |
|---|---|
| Fixed-M shadow sufficient criterion, order reflection, dual solid-quotient criterion | The hereditary arbitrary-projective trace argument and Boolean specialization |
| Regular-module nonlattice example, including failure of meet, over arbitrary fields | The indecomposable distributive-module counterexample, and the new criterion (3) |
| Fully invariant plus rigidity descriptions for projective/injective cuts | All other examples, novelty, formal verification or owner checking |
| Literal unrestricted shadow-map assertion fails for the one-arrow example | The specialized combinatorial theorems in the shadow paper |

The reviewed propositions remain proved/agent, with this bounded independent
check reported by dot. They are proved here using the known definition of
torsion shadows; priority is unestablished. Do not attribute these exact
fixed-module propositions to GMM.

For C=add(M), the shadow family has at most 2^r elements, where r counts
the indecomposable isomorphism types in M. Its operations can be proved
directly from the definition:

    meet_i S_i = intersection_i S_i,
    join_i S_i = Tors(union_i S_i) intersect C.           (4)

For the join, the displayed expression is a shadow containing all S_i.
Any upper shadow U intersect C contains their union, so its representing
torsion class U contains Tors(union_i S_i). This proves minimality.
It is NOT necessarily (join_i T_i) intersect C for arbitrarily selected
representatives T_i of the shadows.

An intrinsic meet also need not be ambient intersection. For
A=k(1->2), M=P1 direct-sum S2, add(M) is submodule-closed.
The solids P1 direct-sum 0 and rad(P1) direct-sum S2 intersect in
rad(P1) direct-sum 0, which is not solid; their intrinsic meet is 0.

GMM source scope: arXiv:1808.10346 has only v1 in the checked record,
Definition 6.1/Lemma 6.2, local source/main.tex 858--890.
The unrestricted lattice-map assertion fails for C=add(P1) over A2:
T(S1) and T(S2) have zero shadows but their join has full shadow.
Dot's reviewer reports the indexed Journal of Algebra 546 (2020),
390--431 text retains the assertion, but could not render the publisher
PDF and found no correction in a bounded search. This is reported
provenance, not a personally inspected publisher PDF or an exhaustive
erratum search. The special combinatorial theorem is not being critiqued.

Composition-multiplicity-free means each SIMPLE composition type occurs
once. A basic module with distinct indecomposable summands need not have
this property; the regular-module counterexample is already basic.

## 7. Present interpretation and gap

This is a tractable first classification family, selected by the smallest
departure from the composition-multiplicity-free positive case. Its Hom
space has only one possible component, so the obstruction is localized
in one row and one column of the module's extension class.

The next missing ingredient for a broader characterization is control of
several such components at once, or of repeated simples with a zero
self-extension component (where diagonal submodules can appear).
No general equivalence is asserted and no unbounded enumeration is begun.
The precise result (3), rather than a completion, is this checkpoint's
initial answer to the proposed question.

## Canonical implications

- Claims 33 and 34 retain proved/agent and gain only the specific reported
  review scope above.
- Add Claim 35 for the single-repeated-simple Hom lemma and exact criterion.
- Correct the length-four oral count and preserve the source caveat.
