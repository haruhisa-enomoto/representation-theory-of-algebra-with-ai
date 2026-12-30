# A test for linear multiplicities after applying a bimodule

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Work in the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over an algebraically closed field. Use the notation of the
[projection argument](2026-12-29-171105-linear-multiplicities-on-both-sides-of-an-opposite-torsion-pair.md), with B basic and ordinary
modules on the left. In particular for weights g sufficiently
near the direction of θ, every nonzero module of weak positive
sign at g and weak negative sign at θ is faithful. The same
holds interchanging g and θ. Weak signs use all quotients and
submodules respectively. For integral g in this neighborhood
let M_g be the presilting cokernel and N_g its translate.
The presilting is a resolution, with Nakayama image an
injective coresolution shifted by one.

## A single test

Let L be any finite-dimensional algebra and P a finite L–B-bimodule.
No projectivity or faithfulness is assumed. Put

    R(Y) = Hom_L(P,Y),              D = R(P),
    K = t D,                        I = {b∈B : ρ_b∈K},

where t means torsion radical at θ, and ρ_b is the map on P given
by right multiplication by b. Postcomposition by every L-linear
endomorphism of P preserves K. Thus I is a two-sided ideal.

If I≠0 then in a whole neighborhood of θ the strict and weak
torsion radicals on R(Y) are t R(Y), **simultaneously** for all
finite left L-modules Y. In particular

    hom_L(P⊗_B M_g,Y) = g[t R(Y)].                                  (1)

Consequently the modules P⊗_B M_g belong to one fixed finite additive
closure and their multiplicities there are integral linear functions
of g. The neighborhood can be chosen using just the faithfulness
test and the strict signs at the single fixed module D.

Indeed shrink so that both radicals on D equal K, as follows from
the strict signs on its fixed torsion radical and quotient. For
u:P→Y postcomposition maps D to R(Y), respecting B. Hence
b u = u ρ_b belongs to each torsion radical in the assertion
for b∈I. Each quotient by one of these radicals is therefore
nonfaithful. The image of either radical in the other quotient
has the two weak signs, so is zero. Adjunction now gives (1):
every map from M_g lands in the strict radical and there are no
maps from this radical to N_g. The two-term pairing proves the
formula.

For each indecomposable Y over L use a right almost split map W→Y
in finite modules, using the radical inclusion at a projective.
The multiplicity of Y is the alternating sum of (1) at Y,W and
the kernel. Only finitely many of the linear forms are nonzero,
as one sees by evaluating on a basis of real weight space chosen
among integral points of this same open cone.

A dual statement holds for P⊗_B M_g replaced by the corresponding
construction on the opposite side with the module dual to N_g.

## Corners

For an idempotent e take L=eBe and P=eB. Then either

    D = Hom_L(eB,eB)  belongs to f as a left B-module,               (2)

or the conclusion of (1) holds for eM_g. Indeed eK is nonzero
whenever K≠0: maps u:eB→eB with u(eB)≠0 admit some b∈B
with (e b u)(e)=u(eb)≠0. Moreover eD identifies with eB by
evaluation at e, with inverse x↦ρ_x. Thus K≠0 gives I≠0.
In (2) one has Hom_L(eM_g,eB)=0 throughout a neighborhood of θ,
by adjunction and strict negativity on all submodules of D.
A nonfaithful eB already gives I≠0, independently of (2).

In particular for **every primitive idempotent e** the classes of
eM_g in the split Grothendieck group of eBe are integral linear.
Indeed eM_g is nonzero at every such integral g. Its ordinary
dimension is evaluation of the e-row of the Cartan matrix on g,
since the presilting is a resolution. This nonzero linear form
is nonnegative on a full open neighborhood by integral coverage
and homogeneity, hence strictly positive there. The algebra eBe
is local, so there is a nonzero map eM_g→eB by passing from
the top of the first to the socle of the second. This excludes (2).

Dually eN_g has the same split linearity for every primitive e.
One may simply apply the argument to the opposite algebra with
the opposite sign on the weights, the dual cut and the shifted
projective dual of the presiltings. The faithfulness property for
the two weak tests dualizes as well. All simultaneous assertions
for the fixed basic vertex list follow by finite intersection.

## An entire neighborhood on a unital subalgebra

For a unital subalgebra L⊆B use P=B, so the modules in (1) are
the restrictions of M_g. Here I captures the full obstruction
used in the argument: the map B→D/K on the left regular module
has kernel I. Equivalently I≠0 means that D/K is nonfaithful.
Indeed I kills D/K by postcomposition, and every annihilator
element kills the class of the identity.

In none of these assertions does equality of multiplicities on
several restrictions imply an isomorphism on B itself. In
particular (2) holds at e=1 by the regular sign.

## The actual maps in the resolutions

In fact the same criterion fixes the **differentials themselves**
up to isomorphism and direct sums, after applying P⊗_B−. Write
σ_g:B₁(g)→B₀(g) for the actual minimal projective presentation.
When I≠0 the class of

    P⊗_B σ_g

in the split Grothendieck group of the category of arrows of
L-modules is integral linear in g on a full neighborhood. This
concerns actual arrows, including their identity summands.

Indeed the proof of (1) applies to every quotient Q of any R(Y).
Its radical quotient at θ or a nearby g is annihilated by I,
using the argument there followed by the projection to Q.
Thus hom_B(M_g,Q)=g[t Q] uniformly. Fix any L-linear u:X→Y,
write R(u):R(X)→R(Y) and put Q=coker R(u). By adjunction and
the projectivity of both terms B_i(g),

    hom_Arr(P⊗_B σ_g,u)
      = hom_B(B₁(g),ker R(u)) + hom_B(B₀(g),im R(u)) + g[t Q].

In detail, a map of arrows has a degree-zero component
B₀(g)→R(Y) whose composite into Q kills the image of σ_g.
Every map M_g→Q is obtained this way, with differences measured
by the middle summand. For every such degree-zero component
there is a lifting in degree minus one, with differences measured
by the first summand. The terms B_i(g) have integral linear
multiplicities since the signs of the coordinates are fixed
and the minimal presilting has disjoint terms. The arrow category
is the module category of a finite-dimensional triangular matrix
algebra. Use the same almost split argument there.

In particular in the one-negative model, with e the only negative
vertex, the actual monomorphisms

    (eBe)^{−g_e} → ⊕_{i≠e} (eBe_i)^{g_i}

have this property under independent changes of basis by all
eBe-linear isomorphisms. The allowed changes on the right can
be more general than the restrictions of B-projective changes
of basis.
