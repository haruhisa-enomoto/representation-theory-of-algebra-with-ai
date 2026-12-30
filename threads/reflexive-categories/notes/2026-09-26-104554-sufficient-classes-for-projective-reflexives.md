# Sufficient classes for projective reflexives

Date: 2026-09-26T10:45:54+09:00
Agent: /root (Codex)
Status: proved/agent for the proofs below; Ramras's results are classical

Here ref-rigid means ref A=proj A. The question is which broad sufficient
conditions extend beyond gl.dim A≤2. The latter is always sufficient:
every reflexive module is a second syzygy, and all second syzygies are
projective when global dimension is at most two.

## 1. Truncated path algebras with branching

Let Q be a finite quiver, J its arrow ideal, n≥2, and A=kQ/J^n over
any field. Count arrows with multiplicity, allowing loops. Then each of
the following conditions suffices for ref A=proj A:

- Every vertex has outdegree zero or at least two.
- Every vertex has indegree zero or at least two.

These conditions are alternatives, not a requirement to impose both.

### Proof

Use the monomial path-annihilator classification in claim 106, proved in
[the preceding note](2026-09-26-094603-nakayama-and-monomial-tests-for-projective-reflexives.md#4-a-finite-path-annihilator-classification).
Paths multiply in traversal order. For a positive-length surviving path
q:u→v of length l<n, its relative left annihilator is

    L(q)={a∈Ae_u : aq=0}
        =span{paths ending at u of length at least n−l}.

Consequently every path of length l starting at u is annihilated by L(q).
Under the outgoing-arrow hypothesis, change the last arrow of q to a
different arrow with the same starting vertex. This gives a different
surviving path q' of length l starting at u. Thus

    q'∈{b∈e_uA : L(q)b=0},       q'∉qA.

The second assertion holds because the homogeneous degree-l component of
qA is the one-dimensional span of q. Hence the second annihilator equality
in claim 106 fails for every positive-length path. That claim implies
ref A=proj A. Apply the argument to the opposite algebra for the
incoming-arrow hypothesis; reflexive duality exchanges the two sides.

This is a symbolic proof, not a finite census. It includes

    k⟨x₁,…,x_r⟩/(all words of length n),       r≥2, n≥2,

and quivers with arbitrarily many vertices. The Loewy length is not bounded
across this class. The radical-square-zero degree criterion of claim 79
is sharper when n=2; its source and sink exceptions remain useful.

## 2. Ramras's sufficient condition from Betti numbers

Let (R,m,k) be a commutative Noetherian local ring, and write
β_i(M)=dim_k Tor_i^R(M,k). Ramras calls R BNSI if, for every finitely
generated nonfree module M,

    β_1(M)<β_2(M)<β_3(M)<⋯.

The sequence starts at degree one. No comparison with β_0 is required.

**Classical theorem (Ramras).** Every finitely generated reflexive module
over a BNSI ring is free.

### Proof of the implication needed here

Suppose N is a nonzero reflexive module with no nonzero free direct
summand; any nonfree reflexive has such a summand after removing its free
summands. Reflexive duality shows that N* also has no free direct summand.
Choose a minimal free presentation

    R^b → R^a → N → 0,       a=μ(N),

where μ denotes the minimal number of generators. Dualizing gives

    0 → N* → R^a → R^b → Tr N → 0.

The displayed presentation of Tr N is minimal. The map R^a→R^b has
entries in m. Also N* lies in mR^a: otherwise a coordinate projection
onto R would split off a free summand of N*. It follows that

    β_1(Tr N)=a,       β_2(Tr N)=μ(N*).

Since a>0, Tr N is nonfree. The BNSI condition yields μ(N*)>μ(N).
Repeating the argument for N* gives μ(N**)>μ(N*), contradicting
N≅N**. Thus every reflexive module is free.

## 3. A large explicit commutative class

**Classical construction (Ramras).** Let (S,m) be a commutative
Noetherian normal local domain, and let 0≠I⊆m be an ideal contained in
no height-one prime of S. Then R=S/(mI) is BNSI, so ref R=proj R
for finitely generated modules.

Here is a complete proof of the growth statement used in this note.
For a nonfree R-module M, take a minimal free presentation and write

    K=ker(R^b→R^a),       b=β_1(M)>0.

The matrix has entries in the maximal ideal of R, so the image of I in
R annihilates it. Therefore I R^b⊆K⊆m_R R^b. Let T⊆S^b be the
inverse image of K. Then

    I S^b⊆T⊆m S^b,       K=T/(mI)S^b.

Since (mI)S^b⊆mT, one has K/m_RK≅T/mT. Hence

    β_2(M)=μ_R(K)=μ_S(T).

The S-rank of T is b, because I is nonzero. Thus μ_S(T)≥b. If equality
held, a surjection S^b→T would have a rank-zero kernel inside the
torsion-free module S^b. It would be an isomorphism, making T free and
therefore reflexive. For each height-one prime p, the hypothesis on I
gives T_p=S_p^b. The intersection description of reflexive lattices
over a Noetherian normal domain would then give T=S^b, contradicting
T⊆mS^b. It follows that β_2(M)>β_1(M).

This strict inequality holds for every nonfree M. No nonfree module
has finite projective dimension: a last nonprojective syzygy of such a
module would have β_1>0 and β_2=0. Applying the inequality to successive
syzygies therefore proves the full BNSI condition.

### Finite-dimensional specializations

Let S=k[[x₁,…,x_r]], r≥2, and let I be any proper m-primary ideal.
Then I lies in no height-one prime, and S/(mI) is a finite-dimensional
k-algebra with only projective reflexives. Taking I=m^(n−1) gives

    A=k[x₁,…,x_r]/(x₁,…,x_r)^n,       r≥2, n≥2.

Its Loewy length is n. It is a commutative Artinian local nonfield,
so its global dimension is infinite. Thus these sufficient conditions
allow unbounded Loewy length and do not require finite global dimension.

### Source and evidence scope

Mark Ramras, *Betti numbers and reflexive modules*, in Robert Gordon
(ed.), *Ring Theory*, Academic Press (1972), pp. 297–308,
DOI: 10.1016/B978-0-12-291350-1.50022-X.

The author-uploaded original is available at
[ResearchGate](https://www.researchgate.net/profile/Mark-Ramras/publication/268645217_Betti_numbers_and_reflexive_modules/links/5a8a0243458515b8af94ceee/Betti-numbers-and-reflexive-modules.pdf).
The relevant locators are the definition on p. 299; Corollary 2.5 on
p. 300; the generator-growth proof in Proposition 2.7 on p. 301;
Theorem 3.2 on pp. 303–304; and Corollary 3.3 on p. 304.

The original's machine-readable text was read, including the proofs.
The scan contains OCR ambiguities in inequalities; downloading it locally
was denied and screenshot attempts did not provide inspectable images.
For that reason the canonical evidence here is the explicit agent proof
above, which verifies the exact scope without relying on ambiguous OCR.
The attribution to Ramras is retained; no literature-novelty claim is made.

## 4. Other recorded sufficient conditions

For a split local algebra A/J=k with J³=0 which is not self-injective,
put e=dim_k J/J² and a=dim_k J². Ringel–Zhang's Theorem 1.1 gives

    a≤1 or a≥e   ⇒   ref A=proj A.

In particular this holds whenever e≤2 under those hypotheses. This is
the contrapositive of their necessary condition 2≤a≤e−1 for a
nonprojective reflexive module. See claim 80 and its linked exact source
check; no new claim is needed for this reformulation. The self-injective
exclusion is essential.

All the sufficient classes above extend under Morita equivalence and
finite products. The equation ref A=proj A is also invariant under
passing to Aᵒᵖ, by reflexive duality.

## Canonical implications

Extend claim 106 by the elementary branching condition for truncated
path algebras. Add claim 107 for the classical BNSI implication and
normal-local quotient construction, with the agent proofs supplied here.
The short-local numerical conditions are already contained in claim 80.
These are additional sufficient mechanisms; they do not resolve the
classification for arbitrary finite-dimensional algebras.
