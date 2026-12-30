# D4 extremum and nonhereditary hereditary-value examples in D5 and E6

Date: 2026-10-02T19:22:28+09:00
Agent: Codex (Astra, high)
Status: proved/agent with exact finite certificate; not independently audited
or owner-checked. General D/E upper bound remains open in this investigation.

The owner explicitly selected the Dynkin-derived case and requested live
repository synchronization. This note assumes basic derived and AR theory.
All algebras in the mathematical statements are finite-dimensional over
an algebraically closed field k of arbitrary characteristic. Right modules
are used; passing to the opposite preserves magnitude and global dimension.
The manuscript remains frozen.

## Results and structural significance

1. If B is connected and D^b(mod B) is equivalent to D^b(mod kD4), then
   chi(mod B) is 4 or 5, and

       chi(mod B)=5  if and only if  B is hereditary.

   In particular the conjectured upper bound is proved here in D4, including
   all iterated tilts, by a finite covering argument and exact arithmetic.
   The same check gives global dimension at most two in this class.
2. There are explicit connected nonhereditary representatives of the D5 and
   E6 derived classes with global dimension two and respectively

       (N,a,chi)=(19,26,7),  (35,53,11).

   They attain the *hereditary value* h-1. We have not proved that this is
   the global maximum in those two classes. Thus equality with h-1 does
   not imply hereditary in D5 or E6.
3. An explicit connected representative of the D5 class has global dimension
   three and (N,a,chi)=(10,10,5). It genuinely goes beyond classical tilting
   from a hereditary algebra, whose endomorphism algebras have global
   dimension at most two.
4. The two nonhereditary hereditary-value examples arise from the SAME
   operation: replace the length-two projective on a pendant arm by a
   quotient of its predecessor projective. Each loses one indecomposable
   and two AR arrows. This supplies a concrete local mechanism to study,
   not an equality classification for all Dynkin types.

Correction to discussion: the old outward-D4 test had 17 of 20 classical
tilting modules at value 5. It never established that their endomorphism
algebras were nonhereditary. The present global-dimension calculation shows
they are hereditary. Nonhereditary examples at h-1 are now established in
D5/E6, not by reinterpreting that D4 count.

## Characteristic-independent Hom and Ext input

Fix a Dynkin quiver Q and let M_x denote the indecomposable of positive-root
dimension vector x. These exist uniquely over every algebraically closed
field by Gabriel's theorem. Define

    <x,y>_Q = sum_v x_v y_v - sum_(u->v) x_u y_v.

Then

    dim Hom(M_x,M_y)   = max(<x,y>_Q,0),
    dim Ext^1(M_x,M_y) = max(-<x,y>_Q,0).

Here is why the positive/negative-part rule is valid in this setting.
The hereditary Euler identity gives their difference. They cannot both
be nonzero: if Ext^1(M_x,M_y) is nonzero, AR duality gives a nonzero map
M_y -> tau M_x. Together with a nonzero map M_x -> M_y and the two
nonzero maps through an indecomposable middle summand of the almost split
sequence ending in M_x, this would give a cycle of nonisomorphisms.
Dynkin hereditary module categories are representation-directed.
If M_x is projective, Ext vanishes immediately. The diagonal case has
End(M_x)=k and Ext^1(M_x,M_x)=0.

This is a short agent derivation from standard facts, not a scalar-extension
claim from a finite-field experiment. Its consequence is that the entire
Hom/Ext input used below depends only on positive roots and the oriented
Euler form, in every characteristic.

The script additionally computes all input Hom and Ext spaces with QPA
over GF(5) and checks the rule on all 144, 400 and 1296 ordered pairs
for D4, D5 and E6 respectively. Distinct nonnegative dimension vectors,
Euler square one and the known root counts certify the complete positive
root sets. QPA is a concrete check of this input; the argument above
supplies its characteristic independence.

## Why a finite D4 calculation covers ALL representatives

Take the fixed outward orientation 0->1, 0->2, 0->3. Its twelve positive
roots are the three leaf simples, the eight vectors (1,e_1,e_2,e_3)
with each e_j in {0,1}, and (2,1,1,1).

Let B be basic, connected and derived equivalent to H=kQ. Under an
equivalence, its regular right module is a tilting complex

    U = direct sum_(j=1)^4 M_(x_j)[s_j].

Hereditary complexes split into shifted modules, and B has four simples.
The roots x_j must be distinct: two different shifts of the same module
would give a nonzero Hom in nonzero degree.

For every nonzero Hom(M_x,M_y), the vanishing of nonzero-degree self-Hom
of U forces s_y-s_x=0. For every nonzero Ext^1(M_x,M_y), it forces
s_y-s_x=1. Regard these as edge equations on the four chosen roots.
Their undirected graph must be connected: otherwise all maps between
two groups of summands of U vanish and End(U) is a product, contradicting
connectedness. Normalize the first shift to zero. Connectedness then
determines every shift uniquely; an inconsistent cycle rejects the subset.

Thus the 495 four-element subsets of the twelve roots, with these finite
equations, COVER all the algebras in question. We need no assertion that
every compatible set generates the derived category. Possible extra
candidates could only enlarge the set checked. The output is deliberately
called 69 connected compatible *candidates*, not 69 Morita classes or a
claimed classification of realizable tilting complexes.

For a genuine tilting complex, its module heart is characterized by

    Hom(U, X[t+j])=0 for every j != 0.

For each root x, collect s_i when Hom(M_(x_i),M_x) != 0 and s_i+1 when
Ext^1(M_(x_i),M_x) != 0. If these requirements agree, their common value
is the only possible shift t of M_x in the heart; if they disagree,
that root contributes no heart object. They cannot all be absent for
a genuine tilting generator. The script asserts nonemptiness even for
the covering candidates.

The heart Hom matrix has entries Hom_H for equal shifts, Ext^1_H when
the target shift exceeds the source by one, and zero otherwise.
Invert it over Q and sum its entries to obtain magnitude.

One also reads off its simples: the vector with i-th coordinate
dim Hom(U_i,X[t]) must be a unit vector, since U_i correspond to the
basic indecomposable projectives of B. For two such simples M_x[t]
and M_y[u], nonzero Ext degrees are t-u+d, where d=0 or 1 and the
corresponding hereditary Hom or Ext is nonzero. The maximum of these
degrees is gldim B. The script verifies the expected four simples and
nonnegative degrees for every covering candidate.

Exact result:

| chi | N | gldim | Number of covering candidates |
| ---: | ---: | ---: | ---: |
| 5 | 12 | 1 | 24 |
| 4 | 8 | 2 | 18 |
| 4 | 9 | 2 | 18 |
| 4 | 11 | 2 | 9 |

Every actual B is covered, so the table proves chi<=5, and chi=5 forces
gldim B=1. Conversely, a hereditary B in this derived class has magnitude
5 by BHK's Dynkin formula. This proves the stated D4 result.
No classification of the 69 candidates is needed for the conclusion.

This also explains why searching for a D4 representative of global
dimension at least three was unproductive: none exists under these
hypotheses. D5 is the next useful rank for that discriminator.

## Explicit hereditary-value examples

All arrow products in the following presentations are in traversal order.

Let C5 have vertices a,b,c,p,x, arrows

    a -> p,  b -> p,  c -> p,  p -> x,

and the single zero relation c->p->x. Let C6 be obtained by adding
a vertex d and an arrow d->a, with the same relation.

Their properties are:

| Algebra | Derived type | dim_k algebra | N | AR arrows | chi | gldim |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| C5 | D5 | 11 | 19 | 26 | 7 | 2 |
| C6 | E6 | 15 | 35 | 53 | 11 | 2 |

To certify derived type, take H5 with arrows
0->1,0->2,0->3,3->4. Let P_j be its right projectives and
X=P_0/P_3, with vector (1,1,1,0,0). Then

    U5 = P_0 + P_1 + P_2 + P_4 + X.

For H6 with arrows 0->1,1->2,0->3,3->4,0->5, take
Y=P_0/P_1 with vector (1,0,0,1,1,1), and

    U6 = P_0 + P_2 + P_3 + P_4 + P_5 + Y.

The Euler Hom/Ext rule checks Ext^1(Uj,Uj)=0. They generate: the short
exact sequence 0->P_i->P_0->P_0/P_i->0 recovers the missing projective
from their summands. Hence these are classical tilting modules.

We have C5=End(U5)^op and C6=End(U6)^op. Their displayed arrows are the
irreducible maps among the summands, namely inclusions between projectives
and the quotient map from P_0. The only vanishing composition is the
one through the removed arm. All other indicated paths are nonzero
inclusions followed by projections. The Hom-dimension totals are 11
and 15, agreeing with the dimensions of the presented bound path algebras;
thus these generators and relations describe the entire endomorphism
algebras. Opposites are used because a quiver of maps between right
projectives has the opposite orientation to the algebra quiver.
H5^op and H6^op have the same Dynkin types, so the claimed derived
equivalences follow in every characteristic.

The degree-two zero relation gives simple projective dimensions
(1,1,2,1,0) for C5 in the order a,b,c,p,x, and the added source d has
projective dimension one in C6. Thus both global dimensions are two.

The heart computations give the displayed N and chi using the universal
Euler matrices. QPA independently realizes the displayed presentations
over GF(5), exhausts their AR components, computes Hom matrices,
simple resolutions and actual irreducible-arrow multiplicities.
All four quantities agree. This direct finite-field check supplements
the characteristic-independent derived construction and integer certificate;
it is not the source of an unjustified all-field extrapolation.

In both examples the heart loses exactly the root of the replaced
length-two projective. The hereditary AR data are (N,a)=(20,28) for D5
and (36,55) for E6. Losing (1,2) from these counts preserves
chi=2N-a-n. The old simple at the internal arm vertex moves to shift one.
Hence a local change on the arm can preserve the hereditary value while
introducing a relation and increasing global dimension.

## An actual iterated-tilt discriminator

Let J have vertices a,b,c,p,x and arrows

    a->p, p->b, p->c, c->x,

with every length-two path zero. This is the radical-square-zero algebra
on that orientation of the D5 tree. It has

    dim J=9, N=10, a=10, chi(mod J)=5, gldim J=3.

For the same H5, write Z for the module of vector (1,1,0,0,0), and
let S_i denote a vertex simple. The tilting complex

    V = S_1 + S_2[1] + S_4[2] + Z + S_3[1]

satisfies the shift compatibility equations. It generates because it
contains shifts of S_1,S_2,S_3,S_4, while the exact sequence
0->S_1->Z->S_0->0 supplies S_0.

Its degree-zero maps have quiver a->p,p->b,p->c,c->x and all length-two
composites vanish: the composites through S_1 vanish by the relevant
Hom/Ext groups, and the composite representing an Ext^2 group vanishes
by heredity. The total endomorphism dimension is 9. Thus
J=End(V)^op, proving its Dynkin derived type.

A radical-square-zero algebra on an acyclic quiver has simple projective
dimensions equal to maximal directed path lengths from the corresponding
vertices; here these are (3,0,1,2,0). Its separating quiver has only
type-A components, so BHK's radical-square-zero formula also gives chi=5.
The direct QPA checks agree with the characteristic-independent heart
certificate. This example tests iterated tilting without suggesting
that global dimension alone determines magnitude.

## Evidence, sources and resumable state

Run:

    uv run python experiments/magnitude-module-categories/dynkin_magnitude_extrema.py

The complete machine-readable certificate is
`data/magnitude-module-categories/dynkin_magnitude_extrema.json`
(ignored, reproducible). The
[execution manifest](../../../results/magnitude-module-categories/dynkin_magnitude_extrema.md)
records its hash and backend versions. All durable calculations are
small and exact; no E6 tilting enumeration or broad D/E scan occurred.

Load-bearing literature is the same as in the
[scope check](2026-10-02-183230-derived-magnitude-formula-check-and-decision.md):
Happel, *On the derived category of a finite-dimensional algebra*,
Lemma 4.1 (shifts), Theorem 5.12 (Dynkin derived class) and
Corollary 7.6 (directedness), plus standard AR duality and the hereditary
Euler identity; Rickard's tilting-complex equivalence; Gabriel's root
classification; BHK arXiv:2607.07555v1, Lemma 1.9, Theorem 4.3 and
Corollary 4.6. These are inputs, not novelty claims for the D4 statement.
A focused search did not locate a ready-made magnitude equality
classification; no exhaustive novelty audit was run.

The global upper bound for D_n with n>=5 and for E6,E7,E8 is not proved.
Nor is there an equality characterization in those cases. The computed
D4 covering theorem and the explicit D5/E6 examples are the current result.

The next structural question is whether replacing a length-two projective
on a pendant arm by the quotient of its predecessor always preserves
magnitude for Dynkin hereditary algebras, and which intrinsic AR
factorizations explain the observed loss of two arrows. Prove or refute
that LOCAL statement before enlarging a census. It could identify the
allowed nonhereditary extremal shapes. The two examples do not establish
that general local statement.

Discarded approaches: interpreting the old D4 value-5 tilts as
nonhereditary without computing global dimension; seeking a gldim>=3
D4 example; assuming object count alone controls magnitude. A disconnected
compatibility graph encountered while finding the D5 witness was excluded,
as connected target algebras require; this was a scope correction in the
scratch search, not an engine failure.

No independent audit, manuscript edit, remote push, model change or
schedule was made. Operational blockers: none.
