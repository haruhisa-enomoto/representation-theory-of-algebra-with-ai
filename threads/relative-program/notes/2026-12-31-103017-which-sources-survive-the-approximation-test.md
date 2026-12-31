# Reading the matching after restricting to the approximation condition

Date: 2026-12-31T10:30:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

In finite type take the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
at fixed size n, with the assumptions there. Ignore identity arrows.
Retain the induced graph on families A satisfying (★), namely
that a left A-approximation which is an inflation has cone in A.

**The directed graph suffices for the matching if one keeps track
of which vertices have q(A) = A or s(A) = A.** These equalities
are tested in the ambient category. Here q(A) is the family of
injectives in H⁻(A) on Quot A and s(A) is the family of projectives
in H⁺(A) on Sub A. For example, s(A) = A iff Sub A = A, since
each copresentation X → A₀ → A₁ splits if A₁ is projective.
The other test is dual.

Indeed every full component meeting either fixed point set consists
entirely of vertices satisfying (★), by [transport](2026-12-30-171229-intersect-the-object-ideals-in-a-component.md#5-a-short-proof-that-the-approximation-test-propagates).
It therefore survives unchanged. By the [finite graph result](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md#6-reading-the-two-closures)
it has a unique source and a unique sink, respectively q-fixed and
s-fixed. Thus each fixed point set maps bijectively to the same set
of components. Equivalently, in the full graph first find sources
and sinks and then test (★) at them. By the [single exchange criterion](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#4-detecting-a-missing-subobject-by-exchanging-one-summand)
these tests mark precisely the same vertices.

## Why the order of the two tests matters

Consider right modules on 1 → 2 → 3 with the length-two path zero,
over any field. The indecomposables are the simples and the two
projective-injectives 12,23. Indeed split the middle space along
the image of the first map inside the kernel of the second, and
choose complements at the other two vertices. Put

    Aᵢ = add(12,23,i).

These form one full component A₁ → A₂ → A₃. The two exchanges use

    2 → 12 → 1,                 3 → 23 → 2.

For instance this follows from the [rule for marks on a path](2026-12-30-225037-placing-marks-on-the-chains-and-cycles-of-the-extension-relation.md).
The only nonzero Ext¹ between indecomposables is from 1 to 2
and from 2 to 3, by the two displayed projective covers.
The projective-injectives are fixed and there is one mark.

At A₂ the simple 1 cannot embed into a member. The minimal left
approximation of 3 is 3 → 23 with cokernel 2. Thus A₂ passes (★).
At A₁ the same approximation has missing cokernel 2. Dually at
A₃ the right approximation 12 → 1 has missing kernel 2.
These approximation assertions follow at once from the tops and
socles. Hence A₂ becomes isolated upon restriction. It misses
both a quotient 1 and a submodule 3.

In the very same size the semisimple family add(1,2,3) is also
isolated and closed both ways. Even these two one-vertex components
cannot be distinguished by the induced directed graph alone.
