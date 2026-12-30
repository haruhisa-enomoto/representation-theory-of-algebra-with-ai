# Rigid quantum-exterior singular objects admit finite color gradings

Date: 2026-09-11T19:33:35+09:00
Agent: /root/last_layer_audit
Status: proved/agent

Original audit: 2026-09-11T19:23:18+09:00.
Canonical copy finalized by /root, preserving the auditor's argument and verdict.
The broader prescribed-weight extension and the complete count argument are
checked in [2026-09-11-193335-quantum-exterior-cluster-independent-audit.md](2026-09-11-193335-quantum-exterior-cluster-independent-audit.md).

Provenance: bounded independent audit of /root's proposed rigidity-to-multigrading step. The infinite-color quotient, tensor and cluster-subcategory steps were expressly outside this assignment. No canonical files or Git state changed.

**Verdict: PASS over every field, with the explicit successive finite-cover construction below.** Applying the one-weight theorem independently to each coordinate without preserving the previous choices would leave a gap. Encoding the already chosen weights as covering vertices avoids that issue.

## 1. Exact setting and conclusion

Let E be a quantum exterior algebra over k, with presentation

    x_i^2 = 0,
    x_i x_j = c_ij x_j x_i,  c_ij in k^*, c_ij c_ji = 1,

and give every x_i a positive even cohomological degree q_i. Its differential is zero. Give it also the independent standard color grading by Z^r, with color(x_i)=e_i. Suppose its Nakayama automorphism is trivial, as in the proposed count route, so that its homogeneous Frobenius trace gives DE=E[L], L=sum_i q_i.

If X in C=pvd E/per E satisfies Hom_C(X,X[1])=0, then it is isomorphic in C to a finite E-module with zero differential carrying both:

1. its cohomological grading;
2. a compatible Z^r color grading in which x_i acts with color e_i.

The color lifting preserves the initial cohomologically graded E-module up to an actual degree-preserving E-module isomorphism. All gradings have finite support on the resulting module. No algebraic closedness or root-of-unity hypothesis on the c_ij is needed.

The trivial Nakayama hypothesis is sufficient for the stated ambient cluster application. This lifting proof itself uses only the earlier positive Frobenius orbit/lifting input and the existence of the compatible color grading on E; the finite-cover portion does not use Frobenius or symmetry.

## 2. From singular rigidity to ordinary graded Ext rigidity

Claim 162 supplies a finite cohomologically graded zero-differential representative M for X. Its orbit formula, also applied to the graded stable suspension, gives an injection of the zero orbit component

    Ext^1_gr-E(M,M)
      = Hom_grstab-E(M,Omega^(-1)M)
      -> Hom_C(M,M[1]).                                  (1)

Hence Ext^1_gr-E(M,M)=0. This is an injection of graded Ext, not an assertion that ordinary ungraded Ext^1_E(M,M) vanishes. The latter assertion is unnecessary and would not follow merely by naming the zero component.

Projective summands of M cause no problem: E is graded Frobenius, so the indicated stable Hom computes Ext^1 and the projective contributions vanish in the relevant positions.

## 3. The finite cohomological covering algebra

Let [a,b] contain the cohomological support of M. Define a finite algebra B with vertices j in [a,b] and blocks

    e_j B e_l = E_(l-j),   a <= j,l <= b,

with multiplication induced by E whenever the middle vertex matches, and zero otherwise. Here E_t=0 for t<0. For right modules, e_j B e_l acts from the component at j to that at l. Equivalently B is the finite portion of the cohomological cover, with arrows

    (i,j): j -> j+q_i

whenever both endpoints belong to the interval, and the induced quantum-exterior relations.

Finite cohomologically graded E-modules supported in [a,b] are equivalent to finite right B-modules. Positivity guarantees that a product whose endpoints belong to the interval has all its intermediate cohomological degrees there too. For the reverse construction declare every component outside the interval zero. E's homogeneous relations hold, including products exiting the interval, whose action is zero.

This supported subcategory is extension-closed: a degreewise exact sequence with endpoints supported in [a,b] has its middle term supported there. Every graded extension of M by M therefore occurs in that subcategory. Thus

    Ext^1_B(M,M) = Ext^1_gr-E(M,M) = 0.                   (2)

The equality is the Yoneda equality through the exact supported-category equivalence, not a generally false assertion about Ext for an arbitrary idempotent corner.

All arrows of B strictly increase j, and its diagonal is a product of copies of k. Thus B is finite-dimensional and directed, with finite global dimension. For example, successive projective covers of a simple move their top composition factors strictly forward in this finite vertex order. Hence M is perfect as a module over the ordinary dg algebra B concentrated in dg degree zero.

B retains E's Z^r color grading; every vertex idempotent has color zero, and each lifted x_i-arrow has color e_i. The coordinate colors are separate from the integer vertex labels j.

## 4. One color coordinate gives an actual finite module

Take the first coordinate as a Z-weight on B. By (2), M is a rigid perfect dg B-module. Apply the audited all-field weight-lifting theorem 162. It gives a weight-graded perfect dg B-object whose underlying object is M in D(B).

Because B is an ordinary algebra concentrated in dg degree zero, take ordinary cohomology. All degrees except zero vanish after forgetting the weight, hence vanish in the weight-graded category as well. Its H^0 is an actual weight-graded B-module whose underlying B-module is isomorphic to M. It is finite-dimensional, so only finitely many weights occur. This passage does not assert that the initial equivariant perfect complex itself had zero differential.

The new grading preserves the existing cohomological vertices: all e_j have weight zero, and all B-linear maps and isomorphisms respect their components.

There is a useful rigidity guard for the next step. For finite graded modules, forgetting a chosen weight gives an injection

    Ext^1_weighted-B(M,M) -> Ext^1_B(M,M).                (3)

Indeed a graded extension that splits ungraded has an ungraded B-linear splitting. Decompose that finite-dimensional map into weight-homogeneous components; its weight-zero component is a graded splitting, since the quotient map has weight zero and the identity does also. The same proof works with any previously chosen finite collection of gradings. Thus the newly weighted module is still rigid in its graded module category.

## 5. Preserve earlier coordinates by another finite cover

Choose a finite interval containing all first-coordinate weights of the lifted module. Encode these weights as additional vertices of a finite covering algebra B_1. Its vertices have the form (j,c_1). Lifted x_i-arrows go to

    (j+q_i, c_1+delta_(i1)).

The module category supported in this rectangle is equivalent to the corresponding finite B_1-module category, and it is extension-closed in the first-coordinate-graded category. Thus (3) gives Ext^1_B_1(M_1,M_1)=0 for the corresponding module M_1.

The algebra B_1 is still directed: every nontrivial path strictly increases the original cohomological vertex j, irrespective of its color coordinates. Hence it has finite global dimension. It retains the remaining color coordinates as algebra gradings, with all already encoded vertex idempotents of those remaining weights zero.

Apply the one-coordinate construction to the second color on B_1. Taking H^0 again gives an actual finite module. An isomorphism of B_1-modules preserves both j and c_1, so the new step cannot undo the cohomological grading or the first color grading. Encode the second finite support interval as another covering coordinate and continue.

At stage t, the vertices have the form

    (j,c_1,...,c_t),

and every generator still strictly increases j. Finiteness, directedness, finite global dimension and Ext^1 rigidity therefore hold at every stage. There are only r coordinates, so the induction terminates after finitely many applications. The resulting module carries all the colors simultaneously, preserving the original cohomological grading. Its finite support supplies the claimed finite multigraded lift.

For these quantum-exterior colors every increment is zero or one in each coordinate, so the rectangular finite covers are convex along all paths. More general gradings with positive and negative coordinate increments would require quotienting by paths through omitted vertices; that extra generalization is not being silently used here.

## 6. Exact comparison with the proposed literature route

Direct reading of Darpö--Iyama arXiv:1702.01866v3, `source/arxiv-source.tex:1783--1840`, confirms the stated route over algebraically closed fields. The lemma preceding their gradability proposition takes a finitely generated Z-graded algebra and a rigid finite module. Their proposition covers a finitely generated free abelian group acting admissibly on a locally bounded Krull--Schmidt category and proves lifting of rigid modules by induction on the group rank. Both displayed statements explicitly assume algebraic closedness.

The quantum-exterior color cover of the finite B above satisfies the relevant cover hypotheses: it is locally bounded, the color translations act freely on its vertices, and the degree-zero vertex endomorphism rings are k. Thus that proposition is an alternative proof over an algebraically closed field.

It is not a source for the all-field assertion. The independent finite-directed-cover iteration in Sections 3--5 instead uses the separately audited all-field theorem 162 at each step and supplies that scope without changing the source's assumptions.

## 7. What this audit does not establish

The result supplies the proposed finite color lift of every rigid downstairs object. It does not establish the infinite-color singular Hom decomposition, conservativity or essential-image description for forgetting all colors in a Verdier quotient, nor the cluster-tilting property of the infinite additive subcategory generated by all trivial characters. In particular no finite induction object is manufactured for Z^r.

Those are distinct remaining steps of the proposed count route. No universal constant-summand resolution or even the completed quantum-exterior count theorem is asserted in this bounded audit.

No computation or data file was produced.
