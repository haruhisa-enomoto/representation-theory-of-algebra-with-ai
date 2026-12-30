# Modules carried by the finite-grade corner

Date: 2026-11-18T09:47:35+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let n=id(_A A)<∞ and let A be basic. Use e, the sum of the primitive
idempotents of finite-grade left simples, and B=eAe as in the
[corner reduction](2026-11-18-094020-gorenstein-symmetry-descends-to-the-finite-grade-corner.md).
The left B-module eA is a generator and

    id_B(eA)=n,    Ext_B^p(eA,eA)=0 for p>0,
    A ≅ End_B(eA)^op by right multiplication.

If j is omitted from e, M_j=eAe_j is an indecomposable nonprojective
left B-module of finite injective dimension satisfying

    Ext_B^p(M_j,M_j ⊕ B)=0   for every p>0.

The modules for distinct omitted vertices are nonisomorphic. Each one has
infinite Gorenstein-projective dimension. Thus when e is proper the
smaller algebra also fails the Auslander–Reiten conjecture. This
conclusion requires a simple of infinite grade in A; failure of
Gorenstein symmetry alone does not provide one.

On the right, D(eA) is then a finite-pd self-orthogonal B-module
with more indecomposable summand types than B has simple types. The
number of summand types is the number of simple types of A. This
follows by k-duality from the assertions about eA.

## Restricting the injective resolutions of the projectives

Write I_i=D(e_i A). The exact restriction X↦eX on left modules sends
I_i, for e_i≤e, to D(e_i B). It is fully faithful on their additive
closure: by k-duality this is the equivalence from add(eA_A) to
the right B-projectives obtained by multiplying by e on the right.
It therefore identifies the bounded homotopy category of this additive
closure with that of finite injective left B-modules.

The minimal left injective resolution of every Ae_j is a bounded
complex in this additive closure, since Ae_j is a summand of A.
Its restriction resolves eAe_j by left B-injectives. Minimality is
preserved: the additive equivalence preserves radical maps between
indecomposables, including at repeated summands. In particular the
minimal injective resolution of eA has the same length as that of A.

For any left projectives P,P' and any p≥0, compute the morphisms from
P to P'[p] by their bounded injective resolutions. Full faithfulness
of restriction on complexes and on homotopies gives

    Ext^p_A(P,P') ≅ Ext^p_B(eP,eP').

This is the map induced by restriction and respects composition.
With P=P'=A this gives the asserted endomorphism algebra and
self-orthogonality. The direct summand eAe=B makes eA a generator.
The distinct indecomposable projectives Ae_j retain their local
endomorphism rings and remain pairwise nonisomorphic by full faithfulness.
The restricted summands for e_j≤e are the complete list Be_j of
indecomposable B-projectives. This proves the nonprojectivity assertion
for every omitted vertex.

Finally a module of finite Gorenstein-projective dimension with vanishing
positive regular Ext is Gorenstein-projective, by shortening its resolution
one step at a time as in the
[consecutive Ext note](2026-11-18-085724-consecutive-regular-ext-and-evaluation-kernels.md).
A Gorenstein-projective M of finite injective dimension is projective.
Indeed use 0→M→P→G→0 in a complete resolution. Repeated dimension
shifts along the projective coresolution of G give Ext¹_B(G,M)=0.
The displayed sequence splits. Applied to M_j this excludes finite
Gorenstein-projective dimension.

There is also a short proof of the asymmetry transfer when e is
proper. The left regular injective dimension of B is at most n since
B divides eA. If id(B_B) were finite, all finite left B-injectives
would have finite pd by k-duality. A finite injective resolution of
M_j would give it finite pd, contrary to what was just proved.

## Canonical implications

Claim 84 records the recovered endomorphism algebra and the individual
Auslander–Reiten witnesses when the corner is proper.
