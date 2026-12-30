# Finite-pd regular duals persist through the endomorphism tower

Date: 2026-09-14T03:21:06+09:00
Agent: /root
Status: proved/agent; the general Ext comparison is proved/literature

Let A be a nonzero finite-dimensional algebra over any field k,
and use finite left modules and ordinary composition of maps.
There is an exact finite-injective-dimension transport through a
self-orthogonal generator-cogenerator. Applied to A direct_sum DA,
it closes the iteration gap left in section 3 of the
[pure-power note](2026-09-14-030448-finite-pd-dual-and-all-canonical-tensor-powers.md).
The initial finiteness assumption remains an extra hypothesis.

## 1. The transport statement, including the module side

Let M be a self-orthogonal generator-cogenerator for mod A:

    A, DA belong to add(M),       Ext_A^{>0}(M,M)=0.

Set Gamma=End_A(M)^op and H=nu_A M=DA tensor_A M. Suppose
id_A H=t<infinity. Since DA belongs to add(H), H is nonzero
and t is a nonnegative integer. Then

    domdim Gamma=infinity,
    Ext_Gamma^{>0}(D Gamma,Gamma)=0,
    pd_(Gammaop) Hom_Gamma(D Gamma,Gamma)=t.             (1)

The last projective dimension is on the right. It is an equality,
not just an upper bound, under the stated finite-id hypothesis.
No corresponding equality with infinity is asserted here.

The source-checked comparison is

    Ext_Gamma^i(D Gamma,Gamma) ~= Ext_A^i(H,M), i>=0.    (2)

It comes from Hongxing Chen and Changchang Xi, *Virtually
Gorenstein algebras of infinite dominant dimension*,
[arXiv:2509.04990v1](https://arxiv.org/abs/2509.04990v1),
the lemma labelled WG and its proof. Exact local source:
`references/items/arxiv/2509.04990v1/source/VGADM-arxiv.tex`,
lines 431--451. These lines were reread. The
[initial host audit](2026-09-13-195402-the-canonical-endomorphism-host-retains-the-third-power.md)
normalizes the opposite-ring convention and checks the
projective-injective coresolution used for (2).

The degree-zero identification needed below preserves the
right Gamma-action, as can also be checked directly:

    Hom_Gamma(D Gamma,Gamma)
      ~= Hom_A(M tensor_Gamma D Gamma,M)
      ~= Hom_A(H,M).                                   (3)

For f in End_A(M), write gamma=f^op. The right action on
Hom_A(H,M) in (3) is h gamma=f composed with h. Indeed,
under Gamma=Hom_A(M,M), the left Gamma-action is
precomposition and the right Gamma-action is postcomposition.
The first map in (3) is tensor-Hom adjunction, natural in
the target M. The second uses
M tensor_Gamma D Gamma~=nu_A M, already checked in the
source and host audit. Thus projectivity on the right in
(1) is not inferred from a vector-space comparison.

## 2. A minimal projective resolution of the regular dual

Every finite injective A-module belongs to add(M), so
self-orthogonality implies

    Ext_A^{>0}(I,M)=0 for every finite injective I.       (4)

More generally, every finite module Y of finite injective
dimension has Ext_A^{>0}(Y,M)=0. To see this, dimension
shift in the first argument down a finite injective
coresolution of Y. Each injective term satisfies (4),
and the final cosyzygy is injective. The argument is
finite; it is not an acyclicity assertion for an
unbounded injective complex.

Choose a minimal finite injective coresolution

    0 -> H -> I^0 -> I^1 -> ... -> I^t -> 0.             (5)

All its cosyzygies have finite injective dimension. The
preceding vanishing and the long exact Hom sequences
therefore make the following sequence exact:

    0 -> Hom_A(I^t,M) -> ... -> Hom_A(I^0,M)
      -> Hom_A(H,M) -> 0.                              (6)

All terms preceding Hom_A(H,M) are projective right
Gamma-modules. This follows from the equivalence

    Hom_A(-,M): add(M)^op -> proj(Gammaop).

Moreover (6) is minimal. Minimal injective differentials
in (5) are radical maps between their finite injective
terms. These remain radical in the full Krull--Schmidt
subcategory add(M), and the displayed equivalence
preserves radical maps. The final nonzero I^t has
Hom_A(I^t,M) nonzero, since M is a cogenerator.
For t=0, (6) is simply an isomorphism onto a nonzero
projective module. This proves the projective-dimension
equality in (1) by (3).

Applying the finite-id vanishing to H also makes the
right side of (2) zero in every positive degree.
Infinite dominant dimension follows from the
self-orthogonality of M, as in the source comparison.
This completes the proof of (1).

## 3. The canonical tower, with one bound at every stage

Suppose now

    W=DA, E=Hom_A(W,A), Ext_A^{>0}(W,A)=0,
    pd_(Aop) E <= d < infinity, d>=0.                   (7)

The unconditional bimodule identity W tensor_A W~=DE
shows that, for M=A direct_sum W,

    H=nu_A M=W direct_sum (W tensor_A W),
    id_A H<=d.                                        (8)

This M is a self-orthogonal generator-cogenerator. Hence
(1) applies to its endomorphism algebra, carrying both
the Tachikawa hypothesis and the finite-pd bound forward.

More precisely, define recursively

    A_0=A,
    A_(r+1)=End_(A_r)(A_r direct_sum D A_r)^op,
    F_r=Hom_(A_r)(D A_r,A_r).

Induction using (1) and (8) gives, for every r>=0,

    Ext_(A_r)^{>0}(D A_r,A_r)=0,
    pd_(A_r op) F_r<=d,

and domdim A_r=infinity for every r>=1. All algebras
are finite-dimensional over the original field.

There is also an exact stabilized value. Put
t=id_A(W direct_sum (W tensor_A W)). Then

    pd_(A_r op) F_r=t for every r>=1.                  (9)

The first equality is (1). Each later step again uses
id(D A_r direct_sum D F_r)=t: F_r is nonzero by (3),
and the first summand is injective. If E is nonzero,
t=pd_(Aop) E. If E=0, t=0 and the first new regular
dual is nonzero projective. Thus (9) does not require
a convention for pd(0).

## Canonical implications

Claim 12 now includes persistence through the entire
canonical endomorphism tower, not just its first algebra.
Equation (1) supplies a reusable general finite-id
transport behind that conclusion.

Neither the unchanged bound nor infinite dominant dimension
is a termination argument: the algebras in the tower change.
The proof does not establish (7), virtual Gorensteinness,
or self-injectivity. In particular the universal Tachikawa I
goal remains open. No novelty claim, algebra-engine run,
data file, or manuscript edit is involved.
