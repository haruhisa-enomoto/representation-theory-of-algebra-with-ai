# Criteria for joins and meets of reflexive representatives

Date: 2026-09-24T20:39:25+09:00
Agent: /root
Status: proved/agent

## Scope and existing inputs

Fix a completion E=ref_fp C in the essentially small Hom-finite,
idempotent-complete additive k-linear setting. P(E) consists of compatible
full replete additive summand-closed representatives inside E, ordered by
inclusion. Finite presentation in ref_fp is required on both sides.

The owner asks when joins and meets exist. We make the meet test explicit
and distinguish binary joins from arbitrary joins. The inputs are the
[restriction and common-enlargement theorem](2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md),
[coherence descent](2026-09-23-214405-coherent-representatives-and-reflexive-completion.md),
and the [intersection theorem and Kronecker pair](2026-09-24-193249-meets-and-a-kronecker-nonlattice.md).

## Binary operations and finite-presentation tests

For C,D∈P(E), their join always exists and equals add(C∪D).
Their meet exists exactly when U=C∩D belongs to P(E), and is then U.
The same intersection criterion applies to any family, including the empty
family, whose intersection and meet are E.

Suppose U contains a known representative L∈P(E). Then the restriction
theorem gives the following exact criterion:

    U∈P(E)
      ⇔ E(−,X)|U and E(X,−)|U are finitely presented for every X∈E.

Equivalently, for every X there are diagrams with all U_i,V_i in U,

    U₁→U₀→X,             X→V₀→V₁,

such that for every T∈U the following sequences are exact:

    E(T,U₁)→E(T,U₀)→E(T,X)→0,
    E(V₁,T)→E(V₀,T)→E(X,T)→0.

The first maps U₀→X and X→V₀ are right and left approximations;
the adjacent terms impose finite generation of their relations. These
diagrams do not presume any exact structure on E.

For an intersection of representatives in a class containing a
finite-dimensional algebra, the hypothesis L⊆U holds automatically:
take the canonical least projective category. For a general class, it
holds whenever there is a common lower representative. Without this
hypothesis the displayed finite-presentation test is not asserted sufficient.

## Coherent completions reduce the test to approximations

**Proposition.** Suppose E has weak kernels and weak cokernels, and
L⊆U⊆E with L∈P(E). The following are equivalent:

1. U∈P(E).
2. U is functorially finite in E.
3. U has weak kernels and weak cokernels.

Here functorially finite means that every object of E has both a right
and a left U-approximation.

**Proof.** (1) implies (2) by finite generation of the two restricted
Hom functors. It implies (3) by coherence descent.

For (2) implies (1), choose a right approximation q:U₀→X and a weak
kernel w:W→U₀ in E. Choose a right approximation a:U₁→W. For every
T∈U, every map T→U₀ killed by q factors through w and then through a.
Thus U(−,U₁)→U(−,U₀)→E(−,X)|U→0 is exact. This proves finite
presentation on the right, and weak cokernels with left approximations
prove it on the left. Apply the restriction criterion.

For (3) implies (1), one can use the coherent intermediate-category
criterion directly. Explicitly, X∈E=ref_fp L has a copresentation
0→X→L(−,L⁰)→L(−,L¹), obtained by dualizing a presentation of X*.
Applying Hom from objects of U identifies E(−,X)|U with the kernel
of U(−,L⁰)→U(−,L¹). Weak kernels make this kernel finitely presented.
Use the opposite copresentation for the other side and apply restriction. ∎

Consequently, in a coherent completion with a least representative,

    meet(C,D) exists ⇔ C∩D is functorially finite in E
                     ⇔ C∩D has weak kernels and weak cokernels.

More generally this holds for an intersection whenever a common lower
representative exists. Two-sided coherence of U is a sufficient condition
even without coherence of E, provided U contains a representative.

In particular, for E=mod B with B finite-dimensional, the meet exists
exactly when C∩D is functorially finite. Its inclusion of projectives and
injectives is automatic. This specializes the earlier module-category
classification; no new literature attribution is needed for the deduction.

## Arbitrary joins

For a family (C_i) let B be its set of common upper representatives.
This set is nonempty because E∈B. Set

    H=∩_{V∈B} V.

**Proposition.** The join of (C_i) exists if and only if H∈P(E),
and then equals H.

**Proof.** A join, if it exists, is the least member of B and therefore
the meet of B. The intersection theorem forces it to equal H. Conversely
H contains each C_i, so if H∈P(E), it is the least common upper
representative. ∎

This is an order-theoretic characterization, not an effective construction
of H. A useful sufficient condition is that add(∪_i C_i) is itself a
representative, in which case it is the join. For a nonempty family its
representative status can be tested using any C_i as the base L in the
finite-presentation criterion. Finite nonempty families always pass, by
iterating the common-enlargement theorem; infinite families can fail to
have any join, not merely fail this sufficient condition.

To prove this last assertion, use the earlier Kronecker representatives
C_even,C_odd with inadmissible intersection U and finite least
representative add G. For every finite set F of indecomposable labels in U,
put

    A_F=add(G∪F).

Each A_F is a representative by finite adjoining. They form a directed
family whose union is U. Both C_even and C_odd are upper bounds. If J
were their join, then

    U⊆J⊆C_even∩C_odd=U,

forcing J=U, a contradiction. This is a symbolic deduction from the
previously proved example, with no new computation or literature input.

## Finite algebra representatives

In an algebra class, write I=ind E and K for the finite set of compulsory
indecomposables. The finite representatives are finite K⊆T⊆I.
They have every nonempty meet, given by intersection. A family has a join
in this finite subposet exactly when its union is finite, in which case
that union is its join. The empty join is K; the empty meet exists
exactly when I is finite. Binary meets and joins always exist.

## Canonical implications

Claim 40 gains the approximation/coherence criterion for intermediate
categories in coherent completions and the exact arbitrary-join criterion.
Claim 94 gains failure of a directed join, strengthening its previous
failure-of-directed-union statement. The older evidence remains valid.
The finite-algebra observations are immediate consequences of claim 81.
