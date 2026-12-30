Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root

# Nonuniserial extension detection is not universal

Status: proved/agent, with independent mathematical audits; not owner-checked.

Over every algebraically closed field k, including characteristic two,
there exists a basic finite-dimensional distributive minimal
representation-infinite algebra with no nonzero indecomposable right
modules U,V such that Hom(U,V)=0 and Ext¹(V,U) is nonuniserial under
its actual End(U)-End(V) actions. Thus the corrected universal detection
assertion is refuted. The proof below obtains the minimal algebra as a
quotient of an explicit ten-dimensional algebra; the ideal defining that
minimal quotient has not been identified.

## The explicit algebra and the two elementary inputs

Let C have vertices 1,2, loops a,c, one arrow b:1→2, and relations

    a⁴=c⁴=0,    ab=bc,    a²b=0.

Its corners are k[a]/a⁴, k[c]/c⁴, and the two-dimensional bridge
span(b,ab), on which a and c act by the same nilpotent Jordan block.
Thus dim C=10, rad C has codimension two, and C is split basic.
Every ideal is determined by its three corner components, each belonging
to a chain; sums and intersections are componentwise. C is distributive.
The full ideal description is in
[the finite-quotient reduction](2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction.md).

The following inputs are proved directly and separately audited.

1. C has a polynomial affine family of pairwise nonisomorphic
   indecomposable modules of composition length 16. The
   [eight-space construction](2026-09-09-121030-bridge-two-graded-family.md) uses a
   commuting square and two arms. Its degree-zero endomorphisms are
   scalars. A finite-grading argument proves indecomposability and
   separates isomorphism classes after forgetting the grading. The
   [independent audit](2026-09-09-121030-bridge-two-graded-family-audit.md) checks these
   assertions in every characteristic. In particular C is infinite.
2. Every algebra A(p,q,2), p,q≥2, with the same presentation and loop
   bounds p,q has no corrected detector. The
   [exhaustive endpoint reduction](2026-09-09-121030-commuting-loop-endpoint-reduction.md)
   proves that a candidate pair must have one pure endpoint and an
   injective or surjective other endpoint. The
   [cyclic-domain proof](2026-09-09-121030-bridge-two-no-detector-audit.md) decomposes
   every inclusion X⊂Y with t²X=0 into pieces with cyclic X, using
   socle flags and triangular row and column operations. Its dual
   controls the surjective case. The resulting Ext is a subquotient
   of one cyclic module under the full action of the pure endpoint,
   so its subbimodules form a chain. This excludes every possible pair.

The second input concerns the whole Ext bimodule and all its stable
subbimodules. It therefore excludes the corrected criterion, not merely
the earlier condition on the top of the entire extension space.

## Passage to a minimal infinite quotient

For a quotient D=C/I, inflation is exact and fully faithful, preserves
the endpoint Hom and End spaces, and gives a natural injective map

    Ext_D¹(V,U) → Ext_C¹(V,U).

The map respects the actual endpoint actions. Its injectivity follows
because an equivalence between two inflated short exact sequences is
already D-linear. A nonuniserial Ext bimodule over D would consequently
be a nonuniserial subbimodule of the C-extension space with the same
Hom-separated indecomposable endpoints. This is impossible by input 2.
Thus absence of corrected detectors passes to every quotient of C.

Choose an ideal I of maximal dimension among those with C/I
representation-infinite. Such an ideal exists because C is finite
dimensional and zero is an eligible ideal. Every strictly larger ideal
has representation-finite quotient, so D=C/I is minimal infinite.
Quotients preserve split basicness and the distributive ideal lattice.
The preceding inflation argument proves that D has no corrected detector.
This proves the stated universal refutation in all characteristics.

The [independent descent audit](2026-09-09-121030-detector-free-minimal-quotient-descent-audit.md)
also rereads the cyclic-domain proof and endpoint actions. It confirms
the refutation and preserves the distinction between existence of this
minimal quotient and identification of its ideal.

## What the family requires beyond two indecomposable endpoints

The [matrix version of the family](2026-09-09-121030-bridge-two-jordan-embedding.md)
replaces its scalar parameter by the operator on a finite-dimensional
k[z]-module. It gives an exact faithful representation embedding into
mod C. In particular, for every r≥1 there is a polynomial affine family
of pairwise nonisomorphic indecomposables of composition length 16r.
Its [independent audit](2026-09-09-121030-bridge-two-jordan-embedding-audit.md) checks the
graded-local-ring argument and isomorphism reflection.

At each vertex the fixed cyclic type is B=L₄⊕L₃⊕L₁. These modules
are extensions with pure endpoints (0,B) and (B,0), repeated r times.
The endpoints have Hom vanishing in the kernel-to-quotient direction,
but are decomposable. The parameter survives interactions among their
summands. No Hom-separated indecomposable pair in C can replace that
construction. Thus a universal extension approach must allow larger
endpoint configurations, or change a different hypothesis. The finite
torsion-gluing theorem remains a valid framework; its reduction to a
single indecomposable pair is the assertion that has failed.

This is an explicit broader construction for C, not a universal
extraction theorem. Its arithmetic progression of lengths does not
establish consecutive lengths for all representation-infinite algebras,
nor a general BT II theorem.

## The remaining explicit-presentation requirement

The universal assertion is refuted without proving that C itself is
minimal. The active goal additionally requires an explicit minimal
presentation. That stronger requirement remains unmet here.

Every nonzero ideal of C contains one of ka³, kc³, kab. Hence C is
minimal infinite exactly when A(3,4,2), A(4,3,2), and A(4,4,1) are
representation-finite. The bridge-one matrix reduction proves the last
assertion for every pair of loop bounds, and duality identifies the
first two finite-type questions. Their
[independent audit](2026-09-09-121030-bridge-one-finiteness-and-minimality-reduction-audit.md)
therefore reduces explicit minimality to just this statement:

    A(3,4,2) is representation-finite.

It is not proved in this package. No finite-type table, classification
of covering categories, or standardness theorem is used to fill it.
The exact tool goal stays active for its explicit-presentation and
final-audit requirement; the universal mathematical assertion must no
longer be recorded as open.

## Dependencies and canonical implications

The proofs use finite modules over truncated polynomial rings, elementary
linear algebra, projective resolutions, Krull–Schmidt, finite-dimensional
radicals, and quotient inflation. The new graded-local-ring argument
uses the infinitude of k, available in every algebraically closed
characteristic. No external classification of invariant subspaces,
covering theorem, multiplicative-basis theorem, standardness theorem,
no-gap theorem, or Brauer–Thrall theorem is a load-bearing input.
No computer search or computational proof certificate was used.

The earlier whole-Ext-top refutation remains distinct: its barbell
algebra has a corrected detector, whereas C has none. The corrected
universal statement is now refuted at proved/agent. The finite-type
no-gap and nondistributive results are unchanged; the general no-gap
and BT II program remains open in every characteristic.
