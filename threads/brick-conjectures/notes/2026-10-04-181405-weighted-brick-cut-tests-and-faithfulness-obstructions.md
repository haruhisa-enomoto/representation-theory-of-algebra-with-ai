# Weighted brick-cut tests and faithfulness obstructions

Date: 2026-10-04T18:14:05+09:00
Agent: /root/brick_nogap_structure (presentation and quadratic arguments); /root/brick_nogap_sources (one-sided faithfulness lemmas); /root/brick_nogap_search (radical-cube restriction); Codex /root (injective-to-projective argument and integration)
Status: proved/agent for the stated reductions; not independently audited or owner-checked

Let M be a faithful brick over a basic representation-finite algebra A
over an algebraically closed field. The [local cut criterion](2026-10-04-161543-numerical-criterion-for-brick-simple-cuts.md)
supplies a brick simple cut if some s_i>e_i or some t_i>f_i, where

    d_i=[M:S_i], s_i=dim Hom(S_i,M), t_i=dim Hom(M,S_i),
    e_i=dim Ext^1(M,S_i), f_i=dim Ext^1(S_i,M).

Write

    S=sum_i d_i s_i, T=sum_i d_i t_i,
    a=dim Hom(M,tau M), b=dim Hom(tau^- M,M),
    h=dim Ext^1(M,M).

Here tau is zero on projectives and tau^- is zero on injectives. A brick
has endomorphism ring k. None of the identities below assumes rigidity.

## Exact weighted identities

Let P1 -> P0 -> M -> 0 be a minimal projective presentation. The respective
projective multiplicities are e_i and t_i. From the transpose definition of
tau and the projective evaluation isomorphisms one obtains the exact
sequence of vector spaces

    0 -> End(M) -> Hom(P0,M) -> Hom(P1,M)
      -> D Hom(M,tau M) -> 0.

Explicitly, Tr M is the cokernel of P0* -> P1*, and tensoring with M
identifies Tr M tensor_A M with the displayed Hom cokernel. Its dual is
Hom(M,D Tr M). Consequently

    a = 1 - T + sum_i d_i e_i.

The dual minimal injective presentation gives

    b = 1 - S + sum_i d_i f_i.

Hence the two weighted local margins are exactly

    U=sum_i d_i(s_i-e_i)=S-T+1-a,
    V=sum_i d_i(t_i-f_i)=T-S+1-b.

In particular U+V=2-a-b. A positive U or V implies one of the corresponding
local inequalities and therefore, in finite type, a brick simple cut.

With delta=S-T, the sign-sensitive sufficient assertion is

    delta >= a  OR  -delta >= b.

The integer bounds matter: these are precisely U>0 or V>0. Failure of both
weighted tests is the interval condition

    1-b <= delta <= a-1.

Failure of every local inequality implies this interval condition; the
converse is not asserted. Thus a weighted criterion may miss an individual
positive margin, even when every displayed identity is exact.

## The total-defect bound fails

The stronger sufficient bound a+b≤1 is false for faithful finite-type
bricks. The [exact witness](2026-10-04-181405-faithful-brick-with-total-tau-defect-two.md) is a faithful brick of dimension
vector (3,2,1,1) over a nine-dimensional representation-finite algebra,
with (a,b)=(0,2) and (U,V)=(3,−3). The weighted criterion still passes.

## Quadratic restrictions from the syzygy and socle

Apply Hom(-,M) to 0 -> Omega M -> P0 -> M -> 0. Projectivity of P0 gives

    dim Hom(Omega M,M)=T-1+h.

Every map Omega M -> soc M is also a map into M. Since maps to a semisimple
module factor through the top, and top(Omega M) has multiplicities e_i,

    sum_i e_i s_i <= T-1+h.

Dually, applying Hom(M,-) to the injective-envelope sequence and then
considering maps from top M into Omega^- M gives

    sum_i f_i t_i <= S-1+h.

Consequently, if all local inequalities fail, then necessarily

    sum_i s_i^2 <= T-1+h,
    sum_i t_i^2 <= S-1+h.

In particular, for a rigid brick, either of

    T <= sum_i s_i^2,
    S <= sum_i t_i^2

forces one of the desired local inequalities. These are additional
sufficient conditions, not established universal bounds. They do not
replace the sign-sensitive weighted condition by an equivalent statement.

## A finite-type bound on self-extensions of a brick

Over an infinite field with End(M)=k, representation-finiteness implies
h<=1. Here is an elementary proof, supplied as part of the construction.

For a nonzero class xi in Ext^1(M,M), write its nonsplit extension as

    0 -> M --i--> E --p--> M -> 0.

In the Hom(M,-) sequence, the connecting homomorphism sends id_M to xi,
so Hom(M,E)=k i. Thus E has a unique submodule isomorphic to M. Every
endomorphism of E preserves this submodule and induces scalars lambda and
mu on its submodule and quotient. Compatibility with the extension class
gives lambda xi=mu xi, so lambda=mu. Endomorphisms inducing zero on both
factors are exactly the maps i c p, with c in End(M)=k. Therefore

    End(E)=k id_E + k(ip), (ip)^2=0,

and E is indecomposable. Moreover, an isomorphism between the middle terms
of two such extensions must preserve their unique submodules isomorphic
to M. It therefore identifies the extension classes up to nonzero scalar.
The projective space P(Ext^1(M,M)) injects into indecomposable isomorphism
classes of A-modules. If h>=2 this gives infinitely many classes, contrary
to finite type.

This leaves h=1 possible by the argument alone. It does not prove rigidity
for faithful bricks. The existing [Claim 8](../CLAIMS.md#8-a-faithful-open-brick-can-have-obstructed-self-extensions-and-a-faithful-tau-rigid-cover) concerns a faithful obstructed brick over a
representation-infinite algebra; faithfulness and an open orbit alone do
not establish rigidity.

## Faithfulness and maps involving projectives and injectives

The following elementary statements hold over any field for End(M)=k,
without representation-finiteness. Their constructing provenance is
/root/brick_nogap_sources for the one-sided vanishings and /root for the
injective-to-projective consequence.

Faithfulness gives an embedding A→M^r: choose a basis m₁,…,mᵣ of M and,
for right modules, send a to (m₁a,…,mᵣa). A nonzero map M→A would have
nonzero composition with some coordinate M of this embedding. That
composition is a nonzero scalar endomorphism, so M splits off A and is
projective. Thus Hom(M,A)=0 unless M is projective. Dually,
Hom(DA,M)=0 unless M is injective.

More generally, let I be indecomposable injective and P indecomposable
projective. Faithfulness and its dual give an embedding P→M^r and an
epimorphism M^s→I. A nonzero map I→P would give a nonzero composite
M^s→M^r. One matrix component M→I→P→M is a nonzero scalar, so M splits
off both I and P. Indecomposability gives M≅I≅P. Consequently

    Hom_A(DA,A) ≠ 0  ⇒  M is projective-injective.

Every nonzero quotient of a projective brick is a brick, by lifting its
endomorphisms to the projective. Dually every nonzero submodule of an
injective brick is a brick. Such M therefore has bricks of every smaller
positive dimension. A quotient-minimal gap algebra must satisfy
Hom_A(DA,A)=0, in addition to the earlier restrictions.

## The radical-cube-zero boundary

There is a stronger Cartan bound when J=rad A satisfies J³=0. For every
primitive idempotent eᵢ, any z∈eᵢJ²eᵢ commutes with all primitive
idempotents and is annihilated on both sides by J. Thus z is central.
Since a faithful brick implies Z(A)=k, this central nilpotent is zero.

In finite type, distributivity makes each local corner a truncated
polynomial algebra. Its radical square is contained in eᵢJ²eᵢ=0, so the
corner has dimension at most two. Each off-diagonal bimodule is cyclic
over one endpoint corner, hence also has dimension at most two. These
are the same distributivity inputs used in the
[general Cartan bound](2026-10-04-165628-cartan-entries-of-faithful-brick-quotients.md).
Consequently every Cartan entry is at most two when J³=0. This argument
does not require monomial relations and is independent of the finite
three-vertex discovery calculations.

## Interpretation using neighboring AR modules

The one-sided Hom vanishings give the defects an additional interpretation. For nonprojective
faithful M, Hom(M,tau M) equals stable Hom(M,tau M), since every map from M
to a projective is zero. Applying the stable-to-costable equivalence tau
and then AR duality gives

    dim Hom(M,tau M)=dim Ext^1(tau M,tau M).

If tau M is projective, both sides are zero, so this case causes no problem.
Dually, for noninjective faithful M,

    dim Hom(tau^- M,M)=dim Ext^1(tau^- M,tau^- M).

These neighboring modules need not be ordinary bricks, so the h<=1 bound
just proved for M cannot be applied to them. The finite-type example with
b=2 makes that limitation concrete.

## Remaining gap

One tempting replacement of the covering problem is false. The following
obstruction was constructed by /root/brick_nogap_sources, over every field.
Take the hereditary D₅ quiver with arrows

    1→0, 2→0, 3→0, 4→3.

Let X be thin on {0,3,4} and Y thin on {0,1,2}, with every arrow on each
support acting by one. They are bricks of equal dimension three, and
Hom(X,Y)=Hom(Y,X)=0: the arrows from the nonshared leaves force the
component at 0 to vanish. Their direct sum is faithful, since every
path is detected on one support and paths with specified endpoints are
unique. However, Y has projective presentation

    0→P₀→P₁⊕P₂→Y→0,

where the first map has sink coefficients (1,−1). As
Hom(P₁⊕P₂,X)=0 and Hom(P₀,X)=k, it follows that Ext¹(Y,X)=k.
Thus a nonsplit extension of equally sized Hom-orthogonal modules need
not strictly decrease their joint annihilator, even in directed finite
type. A covering argument must use the actual deck-translate structure;
joint faithfulness, equal dimension and Hom-orthogonality alone do not
give the required Ext vanishing.

No argument was found forcing delta>=a or -delta>=b for all faithful
finite-type bricks, or ruling out all individual local failures. The
faithful quotient restrictions and Cartan-entry bound do not by themselves
give the needed comparison between weighted top/socle multiplicities and
first syzygy/cosyzygy multiplicities. The new quadratic constraints sharpen
the necessary shape of an all-failure example, but their remaining range
was not eliminated. No assertion of full no-gap or universal accessibility
is made.

## Canonical implications

The exact weighted and quadratic tests supplement the local Hom/Ext
criterion; they do not replace it by a proved universal inequality.
A hypothetical quotient-minimal gap algebra has Hom(DA,A)=0, and every
brick above the gap satisfies both the interval and quadratic necessary
conditions above, with h≤1. No general faithful-rigidity theorem, weighted
positivity theorem, or no-gap theorem is proved here.
In the radical-cube-zero case the previous Cartan bound three improves
to two. The general no-gap question is still open even under J³=0.
