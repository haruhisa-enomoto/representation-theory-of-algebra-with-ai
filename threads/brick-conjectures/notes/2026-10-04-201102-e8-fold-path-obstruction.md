# Archived proof memo: e8 fold path obstruction

Date: 2026-10-04T20:11:02+09:00
Agent: /root/brick_nogap_sources; archived by Codex (/root)

Provenance: constructing-agent return. Status: proved/agent only for the explicitly completed statements; no independent audit or owner check. Open parts and bounded computations retain their stated scope.

---

A path obstruction to faithful brick root orbits in an E8 folding
2026-10-04; constructing agent /root/brick_nogap_sources
Status: proved/agent for the algebraic statements below; not independently
audited or owner-checked. The finite census is separately identified.
Archived constructing-agent memo at the owner-requested pause.

1. General local statement, over an arbitrary field
---------------------------------------------------
Let A=kQ/I be a finite-dimensional bound-quiver algebra over any field.
Use right modules, row-action maps, and traversal-order path products.
Suppose i!=j, u:i->j is an arrow, x:j->j is a loop, and t is a path
h->i. The class of a path is also denoted by that path. Assume

  x^2=0,            t u x=0.

For every arrow a other than u and x require the following whenever
its indicated endpoint condition holds:

  source(a)=i:       t a=0;
  target(a)=i:       a u x=0;
  source(a)=j:       t u a=0;
  target(a)=j:       a x=0.

If an arrow meets more than one endpoint condition, impose each
applicable equality. These are sufficient local hypotheses, not a
claimed necessary characterization. The path t need not be an arrow;
there is no monomial, quadratic, finite-type, or grading assumption.

Then every brick M satisfies

  M_t=0  OR  M_(ux)=0.                                (1)

In particular, if t and ux are nonzero in A, no faithful A-module is a
brick. The statement uses brick=End_A(M)=k over an arbitrary field.

2. Full symbolic endomorphism proof
-----------------------------------
Suppose both M_t and M_(ux) are nonzero. Choose m in M_h with
l=m t!=0, and choose a linear functional psi:M_j->k which is nonzero
on the image of M_(ux). Define a vertexwise endomorphism F by

  F_i(y) = psi(y u x) l,       y in M_i;
  F_j(z) = psi(z x) l u,       z in M_j;
  F_v=0 for v other than i,j.

The choice of psi and l makes F_i nonzero. It is not necessary that
l u be nonzero; this is why (1) involves t itself rather than tu.

For the arrow u, the commutation equation is immediate:

  F_i(y)u = psi(yux) l u = F_j(yu).

For x, both sides vanish:

  F_j(z)x = psi(zx) l u x = 0,
  F_j(zx) = psi(z x^2) l u = 0.

For every other arrow, its interaction with F is zero on both sides.
An arrow leaving i kills l because ta=0; an arrow entering i has
a u x=0, so it is killed by the functional defining F_i. An arrow
leaving j kills lu because tua=0; an arrow entering j has ax=0,
so it is killed by the functional defining F_j. Arrows disjoint from
i,j have both components of F zero. This verifies every arrow
commutation equation, including arrows joining i and j in another
direction and additional loops at either vertex.

Finally psi(lux)=psi(mtux)=0. Hence

  F_i^2(y)=psi(yux) psi(lux) l=0,
  F_j^2(z)=psi(zx) psi(lux) lu=0.

Thus F is a nonzero square-zero endomorphism of M, contradicting
End_A(M)=k. This proves (1) and the faithful-module consequence.

The outgoing condition at j cannot be replaced by xa=0. Indeed,
F_j(z)a=psi(zx)l u a=psi(zx)m t u a, so the required vanishing
in this construction concerns tua. In the one-point extension R6 of
the M7 algebra, with t:*->c, u:c->0, x:0->0, v:0->e, w:c->b,
the relations x^2=xv=tux=tw=0 do not kill tuv. Thus the formula above
does not commute with v in general and gives NO exclusion of R6.
That candidate remains undecided by this argument. This is a boundary
of the construction, not a counterexample to the stated lemma.

3. Relation to the existing Hom(DA,A) obstruction
------------------------------------------------
This calculation has an explicit injective-to-projective realization;
it should not be presented as independent of the campaign's previously
proved Hom(DA,A) reduction.

Let P_h=e_hA and I_j=D(Ae_j), regarded as a right module. At vertex v,

  (I_j)_v = D(e_v A e_j).

For a functional f on the indicated path space define Phi:I_j->P_h by

  Phi_i(f)=f(ux)t,
  Phi_j(f)=f(x)tu,
  Phi_v=0 otherwise.

For an arrow a:p->q the action on I_j is (f a)(r)=f(ar). Thus on u
the two sides of the module-map equation both equal f(ux)tu; on x
they vanish by x^2=tux=0; and on every other arrow they vanish by
the four incident-arrow hypotheses in Section1. Therefore Phi is an
A-homomorphism. If t and ux are nonzero, Phi_i is nonzero, because
there is a functional with f(ux)!=0. In particular Hom_A(DA,A)!=0.

For a module M, the chosen psi corresponds to M->I_j and the chosen
m corresponds to P_h->M. Their composite through Phi is exactly F
from Section2. The direct proof additionally shows that this composite
is always square-zero, so the statement excludes faithful bricks
without leaving a projective-injective exception.

4. The explicit finite-type E8 folding
--------------------------------------
Take vertices (0,1,2,3,4,5), arrows

  x:0->0, u:1->0, v:2->0,
  t:3->1, r:4->3, s:5->4,

and relations

  x^2=0, vx=0, tux=0.                                 (2)

Its path basis has dimension19. Section1 applies with i=1,j=0,h=3.
The only arrows incident with i,j besides u,x are t entering i and
v entering j. Their required zero products are exactly tux=0 and
vx=0. There are no additional outgoing arrows at i or j to check.
The arrows r,s have endpoints outside {i,j}. Both t and ux survive,
so the algebra has no faithful brick over any field.
The complete finite-type census over F5 and its algebraic closure is
recorded in Section7; the all-field assertion here is the algebraic
obstruction, independently of that census.

For its path-length grading, denote a lifted vertex by label_degree.
The degree cover contains the following full convex hereditary window:

  1_-1 -> 0_0 -> 0_1 <- 2_0,
  5_-3 -> 4_-2 -> 3_-1 -> 1_0 -> 0_1.

Its center is 0_1 and its arms have lengths2,1,4: it is E8. No
defining relation of (2) is contained in this window. It is full:
the only arrows between its listed vertices are the displayed ones.
It is convex because every oriented path moves down the input chain
toward vertex0 and then forward along the loop copies; no such path
can leave these listed vertices and return to another listed vertex.

The extra relation tux is essential to this construction. At the lower
copy 1_-1 the predecessor 3_-2 cannot be included together with the
path 1_-1->0_0->0_1 in a relation-free hereditary window. At the
upper copy 1_0, the input chain of length four remains. This prunes
one repeated arm while leaving the other, unlike the previously
discarded unpruned tails that contain an affine subtree.

5. An explicit shifted Hom, not merely root-height failure
----------------------------------------------------------
Let X be a representation supported on this E8 window, extended by
zero to the cover, and let M be its pushdown. If the path ux on the
lower arm acts nontrivially and t on the upper arm acts nontrivially,
choose m and psi as in Section2, using the upper t-image in degree0
at vertex1 and a functional on the lower ux-image in degree1 at
vertex0. Then

  F_1: X_(1,-1) -> X_(1,0),
  F_0: X_(0,0) -> X_(0,1),

and all other components are zero. Thus F has homogeneous degree+1.
It is a nonzero Hom between X and a nonidentity deck translate
(equivalently a nonzero degree+1 endomorphism after pushdown).

Consequently these positive-root modules fail the actual orthogonality
condition Hom(X,gX)=0, irrespective of their root height. If one of
the two paths acts as zero, their pushdown is already unfaithful for
the algebra (2), and belongs to a proper faithful quotient instead.
No claim that every full-support E8 root module is faithful was needed.

This example is a concrete admissible finite-type E8 folding, but it
cannot be the faithful support of a gap brick. Checking Hom(DA,A)
before enumerating its roots would have detected this obstruction.

6. Reduction of all bricks of this algebra to smaller quotients
---------------------------------------------------------------
Section1 says every brick kills t or ux. If a brick kills ux and has
x!=0, then all incoming arrow images at vertex0 are killed by x:
u x=v x=0. The loop image also lies in ker x because x^2=0. Hence
the top at vertex0 is nonzero: a vector on which x acts nontrivially
cannot lie in the incoming images plus im x. The socle at0 is also
nonzero because im x is nonzero and x is the only outgoing arrow.
A top quotient onto S_0 followed by a socle embedding from S_0 is
then a nonzero proper-image endomorphism, contradicting brickness.
Thus a brick killing ux must also kill x.

If x=0, all relations disappear and the resulting quotient is the
hereditary A6 path algebra on

  5->4->3->1->0<-2.

If x!=0, the preceding argument forces ux!=0 and hence t=0. Killing
t separates {0,1,2} from {3,4,5}. A brick is indecomposable, and its
nonzero x-action selects the component {0,1,2}. This component is
the previously studied three-vertex algebra

  x:0->0, u:1->0, v:2->0,       x^2=vx=0.

Thus EVERY brick of (2) is inflated from the hereditary A6 quotient
or from this old three-vertex quotient. This quotient reduction is
valid over every field. The earlier complete split census of the
three-vertex algebra has eight bricks, with the two x-active ones
of vectors(2,1,0) and(2,1,1); that is inherited computational evidence,
not independently audited here. Over the established algebraically
closed scope, the union has21+8-6=23 bricks, with dimensions1 through6.
The hereditary A6 quotient itself supplies every one of those lengths.
No broader classification of E8 foldings or of bound directed covers
has been established by this example.

7. Exact pilot computation and its scope
----------------------------------------
The source-faithful QPA pilot over F5 completed an AR knitting census:
117 indecomposables, all End/rad End dimensions1, and23 bricks of
dimensions1,2,3,4,5,6. Every nonsimple brick vector had a coordinate
predecessor among the recorded brick vectors. There were no faithful
bricks. The guarded cap250 was not reached; runtime was104.5 seconds.
Together with the established split-census descent argument, this gives
the finite-type and complete-catalog scope over the algebraic closure
of F5. The original matrix/quotient arguments above hold over any field.

Program and output in this scratch directory:
  e8_asymmetric_input_fold.py
  e8-asymmetric-input-fold.json

Invocation from the repository root:
  PYTHONPATH=. uv run python .research-scratch/brick-conjectures/
    2026-10-04-brick-nogap-sources/e8_asymmetric_input_fold.py

Backend: qpa-rust Python binding0.1.0; exact F5; right row-action
modules; traversal-order relations. No independent audit was done.
The numerical count117=120-3 is not used to infer a bijection with
E8 roots or prove completeness; completeness comes from AR closure.

A subsequent cut-diagnostic script was drafted, but its first run
stopped at a quiver-constructor input-schema error before constructing
modules. The parent then stopped that diagnostic because the absence
of faithful bricks already settles this candidate's role. There is
no cut-diagnostic result or JSON, and no claim of testing inaccessible
cuts beyond the vector-level check in the completed census.

Return boundary
---------------
The new reusable item is the explicit primitive-path map I_j->P_h and
its square-zero composite on any module activating t and ux. The
cover calculation translates it into a concrete forbidden shifted Hom
for root-orbit brickness. The full no-gap question and a classification
of all admissible hereditary D/E foldings remain open.
