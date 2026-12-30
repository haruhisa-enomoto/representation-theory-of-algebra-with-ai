# The actual nonsplit quotient and two flag-resolution modules

Date: 2026-10-14T21:45:21+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: a square-zero quotient with its actual actions, and a reduction of
the two required right resolutions for the degree-478 candidate. Neither
finite resolution is constructed.

## 1. The quotient of an ordinary flag

Let S be finite-dimensional symmetric, let M be a nonprojective finite
RIGHT S-module, and write

    0→M --i→J --π→C→0

for its injective-envelope sequence. Let e be an idempotent and assume

    I_S(C)∈add(eS).                                  (1)

Set P=eS⊕J and A=F(S,M,e), with new vertex f and augmentation ε. Its
underlying endomorphisms of P act on the embedded M by the scalar ε.
The module C is projective-free, since the envelope of M is essential.

Let P_S(U,V) denote maps factoring through a finite S-projective. Define

    G={b∈End_S(eS⊕C):
          b_CC-λ id_C∈P_S(C,C) for some λ∈k}.         (2)

The other three blocks are unrestricted. The projective-factor maps form
an ideal, and the cross-block products factor through eS, so (2) is an
algebra. Its augmentation is λ. The scalar is unique because C is
nonprojective. This is a scalar-stable endomorphism algebra, not necessarily
the full End_S(eS⊕C). Since C is projective-free, its projective-factor
endomorphisms lie in rad End_S(C). Thus fGf is local with radical
P_S(C,C) and residue k.

Quotienting P by its embedded M gives an actual algebra homomorphism

    ρ:A→G.

For example, a map J→eS has the form gπ and induces g:C→eS; a map
eS→J induces its composite with π. If a:J→J restricts to λ on M, then
a-λ id_J=hπ, so its induced endomorphism of C differs from λ by the
projective factor πh through J. Conversely any projective factor
C→Q→C lifts through π, since Q is projective; this lifts the new diagonal
block to A. The other blocks lift as well. Thus ρ is onto.

If an element of A induces zero on eS⊕C, its image is in M. Its scalar
on M must be zero: a nonzero scalar would split M off the projective P.
It therefore factors uniquely through P/M=eS⊕C. Consequently

    0→I→A --ρ→G→0,
    I=Hom_S(eS⊕C,M),       I²=0.                     (3)

This is an identification of actual bimodules. The left A-action on I
is through ε, and the right action is precomposition through G. In
particular _A I is a nonzero direct sum of copies of the left augmentation
simple. The kernel is not an unspecified square-zero correction.

## 2. The extension cannot be split

For any finite right S-module Y, write

    H(Y)=Hom_S(eS⊕C,Y),

with its right G-action, inflated along ρ when viewed as an A-module.
Condition (1) ensures that every projective-factor map out of C factors
through add(eS): extend its first map C→Q along C→I_S(C), using
injectivity of the S-projective Q. Hence

    (I/I rad G)f
       =Hom_S(C,M)/P_S(C,M)
       =stable Hom_S(C,M).                           (4)

The other products contributing to this top component are already
projective-factor maps. Symmetric stable duality gives

    stable Hom_S(C,M)≅D stable End_S(M),

since C=Ω_S^(-1)M. This space is nonzero because M is nonprojective.
Thus the right top of I contains the augmentation simple.

On the other hand (1) gives the actual ideal factorization

    ker ε=AeA=(AeA)²,
    Ext_A^1(k_ε,k_ε)=0,                              (5)

by extending each h:C→J through I_S(C); this is the argument already
used for the [degree-478 flag](2026-10-14-205856-a-realized-higher-flag-passes-the-joint-euler-tests.md).

If (3) admitted an algebra section, its radical would be the vector-space
sum of the section's radical and I. Since rad G acts by zero on the left
of I and I²=0, we would have

    I∩rad² A=I rad G.

The nonzero f-top in (4) would then supply an augmentation loop, contrary
to (5). Therefore (3) is NONSPLIT.

A unital k-linear section s:G→A still exists. Its actual multiplication
error

    κ(g,h)=s(g)s(h)-s(gh)∈I

is the retained Hochschild two-cocycle for (3), with the actions in (3).
Its extension class is nonzero. Replacing κ by zero would replace the
algebra by a different one with an augmentation loop. Neither a split
trivial extension nor a zero-pairing model is licensed here.

## 3. The augmentation kernel reduces to one omitted projective type

Let Y_flag=(J,k,i) and U=(eS,0)⊕Y_flag in the defining triangular module
category. There is a natural identification

    Hom(U,(Q,0))=H(Q)

for every right S-module Q: the new component consists of maps J→Q
annihilating M, namely maps C→Q. Under this identification

    0→H(J)→fA→k_ε→0                                (6)

is the actual augmentation sequence. Additivity gives a direct-sum
decomposition of H(J), not just an Euler identity.

Suppose J has only one omitted projective type P_τ, with multiplicity
ℓ>0. Put V=H(P_τ). Since H(P_i) is an old A-projective for each retained
type, (6) becomes

    0→(old projectives)⊕V^ℓ→fA→k_ε→0.              (7)

For the specified candidate, τ=p_- and ℓ=160; V is nonzero. Therefore

    pd((k_ε)_A)<∞  iff  pd(V_A)<∞,
    pd((k_ε)_A)=pd(V_A)+1 when finite.               (8)

This is a reduction to one actual right G-module with its inflated
A-action. It is not a proof that V has finite pd.

## 4. The second resolution module is the square-zero kernel

Use the actual unitizer data

    R=End_S(P),       X=Hom_S(P,M)⊂R.

Restricting a map P→M to the embedded M defines a right A-map to
End_S(M), with the target acted on by the scalar ε. Its kernel is I in
(3). Its image consists exactly of projective-factor endomorphisms of M:
any factor through an S-projective Q extends through J because Q is
injective. Thus, for t=dim P_S(M,M), there is an actual exact sequence

    0→I_A→X_A→(k_ε)_A^t→0.                          (9)

Assume p=pd((k_ε)_A)<∞. Then X_A has finite pd if and only if I_A does.
Moreover a strict gap above p is equivalent on the two modules:

    pd(X_A)>p  iff  pd(I_A)>p,
    pd(X_A)=pd(I_A) in that case.                    (10)

These assertions follow by dimension shifting in (9), including the
nonvanishing at the highest finite degree.

Combining (8)--(10), the strict-gap route for the degree-478 candidate
amounts to proving

    v=pd(V_A)<∞,
    r=pd(I_A)<∞,       r>v+1.                        (11)

The [unitizer theorem](2026-10-14-064004-a-finite-projective-dimension-gap-would-certify-the-unitizer.md)
would then give the finite-left/infinite-right conclusion. Both modules
in (11) factor through G, but their projective dimensions are over A,
with the NONSPLIT multiplication cocycle retained. Replacing pd_A by pd_G
would be unjustified.

## 5. A finite augmentation resolution cannot end at its new vertex

Suppose p=pd((k_ε)_A) is finite and positive. Tensor a right projective
resolution of k_ε with the left-module sequence (3). Its long Tor sequence
gives

    Tor_p^A(k_ε,I)=0,

because Tor_(p+1)^A(k_ε,G)=0 and A is left free. As _A I is a nonzero
sum of left augmentation simples, this implies

    Tor_p^A(k_ε,k_ε)=0.                              (12)

For a minimal right resolution, (12) says that its final projective term
contains no copy of fA.

The augmentation is not projective: its projective cover fA has the
nonzero submodule I in its augmentation kernel. For the actual candidate,
its Cartan matrix is nonsingular and the unique augmentation Euler row
has last coefficient205441. Equation (5) makes
the first positive self-Ext zero. If pd k_ε were at most2, (12) would make
the last coefficient equal to1, a contradiction. Hence

    pd((k_ε)_A)<∞  ==>  pd((k_ε)_A)≥3.               (13)

In particular a two-step augmentation resolution cannot certify this
input. No upper bound follows from (13).

## Canonical implications

The candidate now has a concrete nonsplit square-zero quotient and two
specified resolution modules V and I. The finite-gap question reduces
to (11), with their actual A-actions retained. An augmentation resolution,
if finite, must have length at least3 and finish on retained vertices.

The extension cocycle is indispensable: discarding it would introduce a
loop and change the algebra. No finite resolution of V or I, finite regular
side, or counterexample has been established.
