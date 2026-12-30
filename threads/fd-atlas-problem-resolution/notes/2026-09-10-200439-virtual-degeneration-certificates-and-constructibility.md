# Virtual-degeneration certificates and constructibility

Date: 2026-09-10T20:04:39+09:00
Agent: /root

## Statement and scope

Fix a finite-dimensional complex algebra A, a finite-dimensional left module
M, and d=dim M. Write Rep_d(A) for the affine variety of representations on
C^d. For N in this variety put

δ_N(X)=dim Hom_A(X,N)−dim Hom_A(X,M).

Let H_M be the set where δ_N(X)≥0 for every finite X, and let V_M be the
set of virtual degenerations of M. The incoming convention for H_M agrees
with the outgoing convention in FDA23-066 (Atlas p. 295). The following
statements are proved/agent, using the classical exact-sequence description
of virtual degeneration specified below.

An exact certificate for N is a short exact sequence
0→U→E→W→0 together with an isomorphism N⊕E≅M⊕U⊕W. Its size is dim E.
For s≥0 let C_s be the set of N admitting such a certificate of size at
most s. Then:

1. Each C_s is constructible, C_s⊆C_(s+1), and V_M=⋃_(s≥0) C_s.
2. V_M is constructible if and only if V_M=C_s for some finite s.
3. H_M is closed. Consequently H_M=V_M implies a uniform finite bound on
   exact-certificate size. If their minimum sizes are unbounded among
   virtual degenerations of this fixed M, FDA23-066 is false for this A.
4. Let N_t be an algebraic family on an irreducible complex curve T. If
   infinitely many N_t belong to V_M but each set {t:N_t∈C_s} is finite,
   then every N_t belongs to H_M and all but countably many fail to belong
   to V_M. For T=A¹ and the family, A, and M defined over a countable
   subfield k₀⊆C, every t transcendental over k₀ fails to belong to V_M.

These are construction and obstruction criteria. No family satisfying the
unboundedness premise has yet been constructed. In particular this is not
a resolution of FDA23-066.

## Exact certificates

Smalø–Valenta, *Finitely Presented Functors and Degenerations*,
Communications in Algebra 34 (2006), 1861–1889,
DOI 10.1080/00927870500542838, Proposition 2.1(a), printed p. 1865,
identifies virtual degeneration with the existence of a finitely presented
contravariant functor having dimension function δ_N. Their preceding
argument on pp. 1864–1865 turns its projective resolution into a short
exact sequence 0→U→E→W→0 with

[U]+[W]−[E]=[N]−[M]

in the split Grothendieck group. Equivalently N⊕E≅M⊕U⊕W by
Krull–Schmidt. Alternatively, a Riedtmann sequence for
M⊕Z≤deg N⊕Z immediately gives this identity, with
U=T, E=T⊕M⊕Z, W=N⊕Z. This is the classical necessity being used.

For sufficiency, scale the off-diagonal blocks of a vector-space splitting
of 0→U→E→W→0. This gives E≤deg U⊕W, and therefore

M⊕E ≤deg M⊕U⊕W ≅ N⊕E.

Thus the certificate itself supplies the stabilizer E. The construction
also covers M≅N, with the zero sequence. The prior allocation note proves
the same sufficiency for finite sums of exact-sequence relations; taking
direct sums packages them into this single sequence.

## Constructibility of bounded certificates

Choose structure constants for A and matrices for M. For each pair of
nonnegative integers u,w with e=u+w≤s, introduce matrix representations
of A on C^u,C^e,C^w, matrices i:U→E and p:E→W, and an invertible matrix
h:N⊕E→M⊕U⊕W. The algebra identities and all intertwining conditions
are polynomial equations. Require pi=0, rank i=u, rank p=w and det h≠0.
These are constructible conditions; the ranks and e=u+w make the
sequence exact. Projecting to the representation matrices of N gives a
constructible set by Chevalley's theorem. There are only finitely many
choices of u,w, so their union C_s is constructible. All equations and
projections can be defined over the field of definition of A and M.
This is a finite parameter-space argument, not an enumeration of all
isomorphism classes of U,E,W.

The exact-certificate characterization proves the asserted union V_M.
No numerical upper bound is assumed or inferred at this stage.

## Countable constructible covers over C

A constructible subset D of a complex variety cannot require infinitely
many members of a countable constructible cover: every such cover has a
finite subcover.

Here is a proof. First an irreducible positive-dimensional complex variety
cannot be a countable union of proper closed subvarieties. Collect the
coefficients defining the variety and those closed subvarieties into a
countable subfield k₀ of C. Pass to a nonempty affine open, and choose
Noether normalization over a countable extension of k₀. A tuple of
algebraically independent complex numbers over that field avoids the
images of all the proper closed subvarieties: those images are proper
closed sets under the finite normalization map. Any point over the tuple
avoids the countable union. A zero-dimensional irreducible variety is a
single point and satisfies the same non-covering assertion directly.

Now cover an irreducible locally closed variety by countably many
constructible sets. At least one is dense, since otherwise their closures
would give the forbidden countable closed cover. A dense constructible set
contains a nonempty open subset. The complementary closed subset has
smaller dimension, so induction gives a finite subcover of the complement.
This proves the assertion for an irreducible locally closed variety and
then for any constructible D by decomposing it into finitely many such
pieces. All covers here concern complex points.

Apply this to a constructible V_M and its cover by the increasing C_s.
A finite subcover is contained in one C_s. Conversely, equality to a C_s
makes V_M constructible. This proves assertion 2. Uncountability is
essential to this step; the same argument does not apply to the algebraic
closure of a finite field or to Q-bar.

## Hom order and specialization

For each fixed finite module X, Hom_A(X,N) is the kernel of a matrix whose
entries are polynomial in the coordinates of N. Its dimension is upper
semicontinuous. Hence the condition δ_N(X)≥0 is closed, and their
intersection H_M is closed. In fact Noetherianity implies that this
intersection equals the intersection for some finite collection of X,
although this argument provides no effective bound or stopping test for
finding that collection.

Since V_M⊆H_M, equality would make V_M closed, hence constructible and
uniformly bounded by assertion 2. If certificate sizes on V_M are
unbounded, its closure has a point outside V_M; that closure is contained
in H_M. Such a point is a counterexample. Notice that A and M must remain
fixed: growth while changing them proves none of this conclusion.

For assertion 4, pull back each fixed-X inequality to T. A proper closed
subset of an irreducible algebraic curve is finite. Since the inequality
holds at the infinitely many virtual specializations, it holds on all T.
Doing this for every X gives N_t∈H_M for every t. The virtual parameters
form the countable union of the finite inverse images of C_s. Their
complement is nonempty and indeed uncountable. On A¹ over k₀, each such
finite constructible subset is defined over k₀, so its coordinates are
algebraic over k₀. This proves the transcendental-parameter conclusion.
It does not assert the premises for any presently constructed family.

## Source audit and a ruled-out family

The Smalø–Valenta source was found by targeted lookup in the Benson archive
under `maths-papers/si/smalo-valenta/`. No arXiv version was located in the
focused title search. The repository preparation tools produced the
page-delimited derivatives
`references/derived/text/smalo-valenta-functors-degenerations.txt`
(PDF pp. 1–9) and the corresponding `-rest.txt` (pp. 10–29), with metadata.
The metadata catalog was refreshed. PDF pp. 4–5 were inspected visually
for Proposition 2.1 and its proof, including the contravariant convention.
This exact criterion is proved/literature; its use is not a new resolution.
The source itself retains the full question on printed pp. 1863 and 1865.

A natural first family from the paper cannot provide the needed failure.
Let Λ_q=C⟨x,y⟩/(x²,y²,xy+qyx), q≠0, P its regular module, S its
one-dimensional simple, and R(a,n) the 2n-dimensional regular module with
arrow matrices given by I_n and the Jordan block J_n(a), allowing a=∞.
Proposition 4.2, printed p. 1882 (visually checked PDF p. 22), proves

P^n⊕S ≤deg R(a,2n)⊕S,
P^n⊕S ≤deg R(a,n)⊕R(b,n)⊕S

for every n≥1 and a,b∈P¹, over the source's algebraically closed fields.
Thus a single fixed simple stabilizes both full parameter families for
fixed n. The q-dependent restrictions in Theorems 5.3–5.4 concern ordinary
cancellation, not a failure of virtual degeneration. They cannot be reused
as a generic virtual counterexample. This improves the elementary
stabilizer S² mentioned during initial exploration to S.

There is a useful further corollary (proved/agent): for every regular module
R=⊕_i R(a_i,m_i) of dimension 4n, one has P^n⊕S≤deg R⊕S,
with this same single S. Here Σ_i m_i=2n, so the number of odd m_i is
even. Pair those odd entries. For each pair, Proposition 4.2 with n=1
replaces one P by R(a,1)⊕R(b,1), retaining S. Increase an odd block
from length k to k+2 using Proposition 4.1's first degeneration
P⊕R(a,k)⊕S≤deg R(a,k+2)⊕S. Create each even block of length 2h
using Proposition 4.2(1) with h projectives. Perform these operations
successively, leaving all other summands untouched and retaining the
same S at every step. They consume exactly Σ_i m_i/2=n projectives.
Transitivity gives the assertion. The proof permits repeated parameters,
arbitrary partitions and all q≠0; it does not require q to have finite
multiplicative order. Proposition 4.1 was also checked visually on PDF
p. 20. Thus no projective-to-regular comparison on this algebra can be
a virtual-degeneration counterexample, regardless of partition shape.

The constructibility criterion above is proved directly here. Its novelty
has not been established. No algebra/module computation is used.

## Canonical implications

Atlas Claim 9 records the uniform-certificate and curve-specialization
criterion. Allocation 46 remains open, with 46 allocations and 33
resolutions. The source comparison removes the proposed quantum-exterior
regular families from this counterexample route. The next construction
must prove unbounded minimal certificate size for one fixed A,M, or
produce a curve with infinitely many virtual parameters and only finitely
many for each size bound. Neither premise is supplied by bounded tests.
All owner exclusions and the pivot away from AUS-047 persist.
No new data/ artifact is produced; source derivatives remain in references/.
