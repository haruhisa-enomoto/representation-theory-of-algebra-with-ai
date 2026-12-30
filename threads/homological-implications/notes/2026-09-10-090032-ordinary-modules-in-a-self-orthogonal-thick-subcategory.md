# Ordinary modules in a self-orthogonal thick subcategory

Date: 2026-09-10T09:00:32+09:00
Agent: /root/fresh_nakayama_route, /root/fresh_arc_route and /root
Status: proved/agent; independently audited by all three agents. No publication-novelty claim.
Provenance: /root/fresh_nakayama_route proposed the stronger conclusion; /root/fresh_arc_route supplied the strict tensor realization and full proof; /root and /root/fresh_nakayama_route audited the frozen argument.

Let A be a finite-dimensional algebra over any field, and let M be a
nonzero indecomposable finite left A-module with
Ext_A^i(M,M)=0 for every i>0. Then

    thick_(D^b(A-mod))(M) intersect A-mod = add(M).

Here ordinary modules are embedded in degree zero. No self-orthogonality
condition is imposed on the module in the intersection. Thus the
conclusion strengthens the ordinary-module part of the
[previous internal reduction theorem](2026-09-10-083249-self-orthogonal-objects-inside-one-thick-subcategory.md).

## Proof

Put E=End_A(M), with composition as multiplication. This is a finite
local algebra. Evaluation makes M a left E-module commuting with its
left A-action. Tensoring a bounded complex of finite projective right
E-modules with M defines an exact functor

    F: K^b(proj-E) -> D^b(A-mod),   P -> P tensor_E M.

The induced maps Hom(E,E[s])->Hom(M,M[s]) are isomorphisms for all s:
at s=0 they identify the actual endomorphism actions, and at every other
s both groups vanish. Closure under shifts, cones and summands in each
variable proves that F is fully faithful. The source is idempotent
complete, so its essential image is exactly thick(M). No finite
projective dimension of M over A is required.

Every finite projective right E-module is free. Canceling contractible
unit entries therefore gives a bounded minimal free representative P
of any nonzero perfect E-complex. Its differential entries lie in
J=rad(E). Let a and b be its first and last nonzero term degrees, so
F(P)^i=M^(r_i), with r_a,r_b>0.

The nonzero finite left E-module M has nonzero socle. A nonzero element
annihilated by J, placed in one coordinate of F(P)^a, is killed by the
outgoing differential. There is no incoming term. Hence H^a(F(P)) is
nonzero.

At degree b the incoming differential has image contained in
(JM)^(r_b). Nakayama's lemma makes this a proper submodule of
M^(r_b), and there is no outgoing differential. Hence H^b(F(P)) is
nonzero as well. These statements concern the actual tensor complex;
they do not assume tensoring with M is exact on arbitrary E-modules.

If F(P) is an ordinary nonzero module, both extreme cohomology degrees
must be zero. Thus a=b=0 and F(P)=M^(r_0). The zero module and the
reverse inclusion are immediate. Since M is indecomposable,
Krull--Schmidt identifies add(M) with its finite direct sums. This
proves the assertion over every field, including a nonsplit residue
division algebra E/J.

The same argument identifies the least and greatest nonzero cohomology
degrees of P tensor_E M with the extreme term degrees of the minimal
free complex P. It is this preservation of both endpoints that rules
out a new module concentrated in degree zero.

## Scope and canonical implications

[HI91](../CLAIMS.md) now records the full ordinary-module intersection.
The existing classification of self-orthogonal complexes and of objects
in the symmetric stable-brick category retains its independent scope.
This result does not apply to introducing additional modules outside
thick(M), such as the regular module in an Auslander--Reiten attack.
It also does not assert that an indecomposable self-orthogonal module
is projective. The classical conjectures and resolution counts remain
unchanged.

Independent exact-text audit:
`.research-scratch/homological-implications/2026-09-10-negative-return/nakayama/ordinary-thick-intersection-delta-audit.md`.
No computation data files were produced.
