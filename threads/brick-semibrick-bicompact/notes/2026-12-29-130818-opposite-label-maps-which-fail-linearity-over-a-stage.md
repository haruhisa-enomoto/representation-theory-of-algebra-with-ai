# Morphisms of opposite labels which fail linearity over a stage

Date: 2026-12-29T13:08:18+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation and statements of [filtration lemma](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md), in particular

    ℰ = J^⊥ ∩ V = Filt_B(U_i,T_s),
    A⁻¹=I−N,     C⁻¹=I−M.

The arrows of N are i→j for N_ji>0. Those of M use the same
convention. Write L_i=soc_{H₋}(U_i), R_s=top_{H₊}(T_s) and

    Y_i = U_i/L_i in H₋,      Z_s = rad_{H₊}(T_s).

These belong to ℰ, with Y_i∈t and Z_s∈f. Write u,v for the column
vectors of filtration multiplicities in ℰ on the U,T lists. The
arguments use the [deviation tests](2026-12-15-233518-lifting-through-the-torsion-radical-and-finiteness-of-the-double-centralizer.md)
and the [two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md).

## A relative simplicity statement

Write 𝒟=G[1]∗J, a full subcategory of the original tilted heart h
with the induced exact structure. We have torsion pairs (𝒟,ℰ)
in H₊ and (ℰ,𝒟[−1]) in H₋. Indeed in H₊ use the standard
G[1],V sequence and then the J-torsion radical of its V-quotient.
That radical belongs to V and the residual quotient lies in ℰ.
The Hom vanishing is immediate. Apply the opposite calculation in H₋.

Let L be a negative label and P a positive label admitting S. Any
B-map a:L→P failing S-linearity is monic in H₊ and epic in H₋.
Its cone W belongs to 𝒟 and is simple in the indicated exact structure.

Indeed the ordinary kernel lies in G. A nonzero map from S to this
kernel would give a nonzero S-map to L by the target sign. It would
exhibit a nonzero S-submodule on which a is linear, contrary to the
deviation test. Dually the ordinary cokernel lies in J. The cone
therefore lies in 𝒟 and the two heart assertions follow.

Suppose 0→W'→W→W''→0 is exact in 𝒟 with W'' nonzero. Pull it back
in H₊ along P→W to obtain a proper subobject Z⊂P with quotient W''
and 0→L→Z→W'→0. Then Z∈ℰ since ℰ is subobject closed in H₊. Also
Z∈f because P remains a positive relative simple at the transported
cut. The ordinary kernel of L→Z belongs to G and its ordinary
cokernel to J. The image is in f, so is an S-quotient of L by the
f-quotient test of Claim 95. This makes the kernel an S-module,
hence zero. The quotient lemma of [filtration lemma](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md) now implies that
the image is all of Z, proving W'=0.

## Matrices and the strict orders

Use the lower and upper tilting summands X_k, Y'_l from the two
tilting faces theorem. For any W∈𝒟 the derived Hom spaces from these
summands are concentrated in degree zero since their projective
shifts cover the corresponding finite hearts. For W≠0 neither list
of dimensions is zero. Indeed vanishing of all the X_k-tests gives
a filtration by T_s[1] in H₋[1], impossible since 𝒟∩ℰ[1]=0.
Use the opposite argument for Y'_l. For the cone of a above, the
vectors of these dimensions are therefore

    0 ≠ A(u(L)−u(P)) ≥ 0,         0 ≠ C(v(P)−v(L)) ≥ 0.               (1)

For each U_i in the S-socle of L the restriction U_i→P still fails
linearity by the deviation test. Consequently

    A u(P) ≤ A e_i,        A u(P) ≠ A e_i.                           (2)

Every negative S-factor U_j of P therefore lies at a **strict**
successor j of i in the transitive closure of N. In fact A is
the sum of the powers of N. Any occurrence of U_i itself would
force equality in (2), by nonnegativity and the diagonal entries.
Dually every positive S-factor T_l of L lies at a strict successor
l of **each** S-top vertex s of P in the transitive closure of M.

In particular when U_i corresponds to a sink of N the label P
must be S-simple. Otherwise P has a nonzero S-simple subobject and
each such subobject must be negative by relative simplicity. This
recovers the unit-column conclusion of
[the lifting test](2026-12-16-141633-filtrations-and-lifting-at-a-unit-column-of-the-induction-matrix.md).

## Universal factorization at a fixed source or target

For any positive S-label P, precomposition with the H₋-quotient
U_i→Y_i gives a linear bijection onto the indicated set,

    Hom_B(Y_i,P) ≅ {0} ∪ {B-maps U_i→P failing S-linearity}.          (3)

Each nonzero map on the left is an ordinary epimorphism. Indeed
Y_i∈t and P is a positive label. A map failing S-linearity is
epic in H₋ and not an isomorphism by signs. Its nonzero kernel
contains the simple socle L_i, giving the factorization.

For the converse, a nonzero map Y_i→P is also epic in H₋ since
its ordinary kernel is in J^⊥. Thus the composite is epic there.
If it were S-linear its ordinary cokernel would be an S-module
in J, hence zero. An ordinary surjection U_i→P over S is impossible
by simplicity and signs. This proves (3). The right hand set is
accordingly a linear subspace. The opposite assertion uses Z_s
in H₊. For instance T_s receives nonzero B-maps from U_i exactly
when T_s is a quotient of Y_i, or equivalently U_i is a submodule
of Z_s. In the latter assertion the map U_i→Z_s is an ordinary
monomorphism since Z_s∈f.
