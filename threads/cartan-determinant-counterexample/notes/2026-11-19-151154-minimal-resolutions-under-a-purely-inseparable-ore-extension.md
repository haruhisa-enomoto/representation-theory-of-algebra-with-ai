# Purely inseparable two-head lifts and the first non-socle curvature

Date: 2026-11-19T15:11:54+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

## A finite-resolution test in arbitrary Loewy length

Let Γ be split basic and finite-dimensional over k of characteristic p>0.
Let δ be a k-derivation preserving the radical J and inducing zero on
Γ/J. Suppose δ^p=ad(z), δ(z)=0 for z∈J. Over K=k(t) form

    A = (Γ_K)[u;δ] / (u^p−t−z),      ua−au=δ(a).

The defining monic polynomial is central: commutation with Γ_K uses
δ^p=ad(z), and commutation with u uses δ(z)=0. Ore division gives free
modules of rank p on either side over Γ_K, with basis 1,…,u^{p−1}.
Since δ preserves J, the ideals J^n A equal A J^n at every n (extend
scalars in J), and their products give the same power filtration.
The quotient by J A is a product of copies of the field
D=K[U]/(U^p−t), hence rad A=JA. The original vertex idempotents remain
primitive: they map to the distinct primitive idempotents in this
quotient. In particular A has the same Loewy length as Γ.

Induction −⊗_(Γ_K) A takes each original simple to the single simple
at the same vertex, since its right module is e_i(A/JA). It takes
each projective to its corresponding projective and preserves exact
sequences by left freeness. Every original minimal differential stays
radical, so the induced simple resolutions are minimal. Scalar
extension from k to K preserves the original simple resolutions
because Γ was split. Therefore the simple Betti numbers, global
dimension and entire Cartan matrix agree for Γ and A. For the Cartan
claim apply induction to a composition series of each projective.
This argument uses neither centrality of z nor vanishing of Jz. It
also works for repeated such lifts whenever the induced simples stay
simple and all primitive idempotents are retained.

## A nonsplit negative Loewy-four example

Take k=F_2. In Γ take y:2→1 and eight arrows x_1,…,x_8:1→2. The
nonzero paths of length at least two are precisely

    x_1 y, x_3 y, y x_1, y x_2, x_1 y x_1, x_1 y x_2.

All unlisted paths of length at least two vanish. The list is closed
under subwords. Write x=x_1, c=x_2, d=x_3. The Cartan matrix of Γ
is [[3,10],[1,3]], of determinant −1. Its third radical power is
nonzero and its fourth vanishes. Define δ_0(x_7)=x_8, zero on all
other arrows and vertices. This is a derivation because x_7,x_8 are
annihilated on both sides by the radical. It squares to zero, and is
outer: on the arrow tangent space an inner derivation scales an entire
Peirce component by a single scalar. Put

    s=x+y,    δ=δ_0+ad(s),    z_0=dy,    z=z_0+s²=dy+xy+yx.

Here z_0 is central and belongs to the two-sided socle, δ_0(z_0)=0
and δ_0(s)=0. In characteristic two these facts give δ²=ad(z) and
δ(z)=0. The curvature z is neither central nor socle: zc=xyc≠0
and cz=0. In the resulting degree-two Ore lift, v=u−s commutes with
the vertices, [v,a]=δ_0(a), and v²=t+z_0. The part z_0 cannot be
removed even at the first vertex. Its corner has a commutative
square-zero radical spanned over D by xy,dy, on which δ_0 vanishes.
Every lift of the fixed residue root at this vertex has the form
e_1 v+q with q radical. Its square is t e_1+dy≠t e_1. Hence there
is no K-algebra section of this vertex residue field. The noncentral
part s² is an inner change of Ore coordinate; δ_0 is still outer
after the change. None of the finiteness or sign claims depend on
choosing an irreducible presentation of the curvature.

Here is a direct obstruction even without the general inheritance of
the determinant. For right modules put P_i=e_iΓ, S_i=top(P_i), and
Q=x_3Γ. Then Ω S_2=yΓ, with basis y,yx,yc. Its projective cover P_1
acts by left multiplication by y. The kernel is the internal direct sum

    xyΓ ⊕ Q ⊕ (⊕_{i=4}^8 x_iΓ)
      ≅ Ω S_2 ⊕ Q ⊕ S_2^5.

Indeed all three groups have disjoint monomial supports and, together,
span the kernel by the displayed path list. The map yΓ→xyΓ multiplying
by x is injective on all three basis vectors. Exact induction to A
gives the same syzygy summands, so the negative lift has infinite
global dimension.

## A finite non-socle control

Keep characteristic two and use two vertices. Order arrow types as
X<y<c<r, with X a three-dimensional arrow space from 1 to 2 with
basis x,x',x'', y,r from 2 to 1 and c from 1 to 2. Allow exactly
the strictly increasing composable words. In particular this is a
quadratic monomial algebra. For any arrow a, the kernel of the cover
of aΓ is the sum of bΓ over the composable next arrows b for which
ab is forbidden; the path bases show this sum is direct. The type
therefore strictly decreases at each step of the minimal resolution.
The four-level forbidden chain r,c,y,x realizes the upper bound
and gives global dimension four. Counting increasing paths yields
Cartan [[11,7],[3,2]], of determinant one, and Loewy length five.

Set δ_0(x')=x'', zero otherwise, s=x+y, z_0=xr, and use the same
formulas δ=δ_0+ad(s), z=z_0+s². The map δ_0 respects the quadratic
ideal because x' and x'' have identical types. The path xr is central
socle since x has lowest and r highest type, while zc=xyc≠0 and
cz=0. The general test now proves global dimension four for the
nonsplit Ore lift with outer derivation. For clarity, the first vertex
again has no K-section: modulo the cube of the extended radical, a
lift of the residue root is v+q, where q in this corner has path
length at least two. Its square differs from t by xr+δ_0(q),
and δ_0(q) cannot have an xr-coordinate, because every path in
its image contains x''. This example has a finite Anick resolution,
a genuinely nonsplit central residue parameter, and noncentral
curvature outside the socle. Neither a finite nor an infinite Betti
tail changes under this lift.

## The shorter cube-zero boundary and its provenance

The determinant-one conclusion for left artinian rings with J³=0 is
already Fuller and Huisgen-Zimmermann, *On the generalized Nakayama
conjecture and the Cartan determinant problem*, Theorem B and its
Corollary (1). The local primary text is
references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt,
lines 580–603, as cited in counterexample Claim 2. In fact the result
gives determinant one for the radical-filtered Cartan matrix. This
is not a new sign theorem.

A direct way to compute simple Betti numbers at this boundary works
even without a coefficient section. For a right module M killed by
J² write S=A/J, V=J/J², W=J², T=M/MJ, U=MJ, and let
β:T⊗_S V→U be the actual multiplication. With K=ker β, the radical
of ΩM is the image R of K⊗_S V in T⊗_S W under multiplication.
Its top is isomorphic over S to K⊕((T⊗_S W)/R). The arrow action
on the first summand is the map just given and on the other it is
zero. Indeed for a projective cover P→M the kernel contains PJ²,
and its image in PJ/PJ² is K. The identifications PJ/PJ²=T⊗_S V
and PJ²=T⊗_S W follow from projectivity. Modulo R the short exact
sequence onto K splits as one of semisimple right S-modules. Iteration
from a simple computes identical Betti numbers for A and gr_J A.
The formula is included as a self-contained computation, without a
priority claim for the recursion.

A small nonsplit example uses K=F_p(t), D=K[U]/(U^p−t),
T=K[X]/((X^p−t)^2), corners T,D, upper module V=D, and lower
module Z=D^m acting through the residues. Give VZ the value in the
socle of T from the first Z-coordinate and ZV value zero. The
Cartan is [[2,1],[m,1]] and the first vertex has no K-section.
Directly ΩS_2=S_1^m, and the cover P_2→rad P_1 has kernel
S_1^(m−1). Thus m=1 gives global dimension two and m=3 gives
determinant minus one and exponential even-degree Betti numbers.
As abstract rings these particular cube-zero examples also admit
a coefficient field nonlinearly over K, by sending the transcendental
element U to X. The Loewy-four example and the general Ore argument
above locate the flat-induction obstruction outside the known
cube-zero sign boundary.
