# Removing all positive stage simples without orthogonality

Date: 2026-12-29T14:19:51+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

At a sufficiently late finite stage of the algebraically closed
minimum model use the
[filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md).
Thus ℰ=J^⊥∩V is filtered by U_i,T_s and 𝒲=Filt(T_s) is Serre
in H₋=J^⊥∗J[−1]. Write u(X),v(X) for the multiplicities of U_i,T_s
in ℰ, respectively. The simple objects of H₋ other than the T_s
are L_i, the socles of U_i there. We have

    ([X:L_i])_i = A u(X),       A=(I−N)⁻¹=I+N+N²+⋯,

with N nonnegative and nilpotent. Set

    ℰ₁ = ℰ∩𝒲^⊥.

This is the interval obtained by replacing the lower torsion class
J by its join with tors(𝒲), since the upper endpoint V contains both.

Write I_i∈𝒲 for the representing object of Ext¹_B(−,U_i) on 𝒲,
and E_i(P) for the extension of P by U_i corresponding to inclusion
P⊆I_i. Representability and the vanishing Hom_B(𝒲,E_i(P))=0
follow as in the
[orthogonal partial extension calculation](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md).
Here Hom_B(U_i,𝒲) need not vanish.

## Exact simples and their Hom spaces

The exact simples of ℰ₁ are precisely the objects E_i(P). There is no
repetition and

    hom(E_i(P),E_i(Q)) = 1 if P⊆Q and 0 otherwise,
    hom(E_i(P),E_j(Q)) ≤ A_ji.

In particular maps between distinct indices are possible only along
the strict order of N, from i towards j when j is a strict successor
of i. The subobject lattice of every I_i in 𝒲 is finite distributive.
All its subobjects are distinguished by their composition vectors.
These conclusions hold for the entire I_i, on either side of the
first change of sign.

Every object X of ℰ₁ is filtered there by the listed objects.
Indeed a nonzero X has an admissible subobject U_i in ℰ as the
first term of a filtration, since it has no map from T_s. In the
H₋-quotient X/U_i∈ℰ take its largest 𝒲-subobject P. The remaining
quotient belongs to ℰ by quotient closure in H₋, and belongs to
ℰ₁ by maximality. The preimage of P in X is an extension of P by
U_i in ℰ and has no maps from 𝒲, so the corresponding map P→I_i
is monic. This gives the desired first term. Conversely every
nonzero ℰ₁-object has nonzero u-vector, so its objects with u=e_i
are exact simple, proving the list.

The key observation is that for X∈ℰ₁ with u(X)=e_j, **every**
nonzero map from an object Y∈ℰ to X has H₋-image containing an
L_j factor. Indeed its H₋-image and cokernel belong to ℰ by
quotient closure there. The image has no maps from 𝒲 by inclusion,
so its u-vector is nonzero and bounded by e_j. This proves the
observation. More generally on any subobject of X in ℰ the same
argument applies.

Now restrict maps E_i(P)→X to U_i. This is injective on Hom
since X has no maps from 𝒲. If [U_i:L_j]=A_ji is zero the
observation excludes every map. For the full dimension bound use
the projective cover P_j of L_j in H₋. On Hom(U_i,X) the map

    Hom(U_i,X) → Homₖ(Hom(P_j,U_i), Hom(P_j,X))

is injective since every nonzero image has an L_j factor and the
projective test is exact. The two spaces inside Homₖ have dimensions
A_ji and one, respectively, as required.

For j=i, the inclusion U_i→E_i(Q) already spans the restriction
space by the bound. A nonzero E_i(P)→E_i(Q) consequently induces
a map P→Q commuting with the inclusions into I_i up to a nonzero
scalar by naturality. Thus P⊆Q. The converse is immediate by
pullback. This proves the Hom computations and nonrepetition.

Two subobjects of I_i of equal composition vector give E_i-objects
of equal ordinary class, lying in ℰ and hence in the ambient class
of the oriented equal-class test. It follows from the Hom computation
that the subobjects are identical. This proves finiteness. The
subobject lattice is modular, and failure of distributivity would
give a diamond with three intermediate objects of equal class. This
proves the assertion. The opposite argument applies on removing all
the U_i at the upper endpoint.

## The maximal extensions and their arrows

Put F_i=E_i(I_i). Then

    Hom(F_i,F_j) ≅ Hom(E_i(P),F_j) ≅ Hom(U_i,F_j)                   (1)

for every P⊆I_i, by restriction. Every composable sequence of
nonzero arrows among exact simples of ℰ₁ has nonzero composite.

Indeed Ext¹_B(𝒲,F_j)=0 by the universal extension. Explicitly, in
the long exact sequence the connecting map Hom(P,I_j)→Ext¹(P,U_j)
is onto for every P∈𝒲. An extension of P by F_j, after quotienting
by U_j, has middle in 𝒲. The resulting extension of P by I_j
splits, since the extension of its middle by U_j induces by
representability a retraction onto I_j. Thus Ext¹(P,F_j)=0.
The corresponding Hom vanishing gives (1).

Every nonzero map E_i(P)→E_j(Q) has H₋-image containing the
distinguished copy of U_j. Indeed the image belongs to ℰ₁ with
u-vector e_j, hence has such a subobject, and the embedding
U_j→E_j(Q) is unique up to scalar by the Hom formula.
The next nonzero map restricts nontrivially to U_j, proving the
claim on composites.

Moreover i is a sink of N exactly when it has no nonidentity
arrows to other indices among the F_i. If it is not a sink then
there is an immediate successor j with F_i→F_j nonzero and
F_j∈t. More generally every F_j receiving a nonzero map from
a different index belongs to t.

In fact let Y_i=U_i/L_i in H₋ and divide Y_i by its largest
𝒲-subobject in H₋. The quotient Y' belongs to ℰ₁ and has
u(Y')=N e_i. When nonzero, an ℰ₁-filtration gives a quotient
E_j(Q) for some j with N_ji>0. This ordinary quotient belongs
to t by Y_i∈t. Composing the H₋-epimorphism U_i→Y_i with this
quotient and the inclusion in F_j gives the desired arrow by (1).
For the converse use the Hom bound. To see the last assertion,
a nonzero map U_i→F_j with i≠j requires A_ji>0 so A_ij=0. Thus
it kills L_i and factors through Y_i∈t. The H₋-image is in t
as well. Indeed the ordinary cokernel of an H₋-epimorphism between
ordinary J^⊥-modules belongs to J⊆t. The quotient in H₋ of F_j
by this image belongs to ℰ with zero u-vector, hence belongs to
𝒲. The ordinary sequence in ℰ now gives F_j∈t.

## A recursion for the maximal extensions

Write H for the nonnegative matrix with columns v(I_i) and E'
for the matrix with columns v(Y_i). For each i let J_i∈𝒲 represent
Ext¹_(H₋)(−,L_i) on 𝒲 and put G'=(v(J_i))_i. Write θ for the
original strict separator. Then

    0 ≤ H+E'−G' ≤ HN.

With q_i=θ[F_i], for every nonsink i one has

    q_i < Σ_j N_ji q_j.                                          (2)

There is a sink i with F_i∈t. Dually there is a sink on the
positive list whose corresponding maximal extension belongs to f.

To see the matrix bound consider the H₋-quotient F_i/L_i in ℰ.
Its largest 𝒲-subobject is J_i. Indeed the long exact sequence
on Hom from 𝒲 gives the representing functor by the two vanishing
tests on F_i above. Passing to the quotient by this largest
subobject therefore gives R_i∈ℰ₁ with

    u(R_i)=N e_i,       v(R_i)=(H+E'−G') e_i.

Applying an ℰ₁-filtration now proves the inequality. For a nonsink
the H₋-kernel X of F_i→R_i has unique socle L_i and all its
other factors in 𝒲. It admits no map from ℰ. Indeed a nonzero
one would have nonzero H₋-image in ℰ, containing as subobject
some U_k or T_s. Only U_i is possible by the socle, and this is
excluded by its L-multiplicities A e_i since N e_i≠0. Consequently
X[1] belongs to 𝒟 and has strictly positive θ-value. We obtain

    θ[F_i] < θ[R_i] ≤ Σ_j N_ji θ[F_j],

using again the ℰ₁-filtration and positivity of θ on 𝒲.

There are nonzero members of ℰ₁∩t. Indeed sufficiently long
positive labels admit S, and receive no nonzero maps from the fixed
positive T_s by the epimorphism property of maps of positive labels.
Thus the ℰ₁-filtration gives some positive F_i by taking a quotient
to the last factor E_i(P). If i is a nonsink, (2) gives a positive
strict successor. Nilpotence proves the assertion.

## Two strict systems of inequalities on later stages

For every X∈ℰ₁ one has

    v(X) + (ext¹_B(T_s,X))_s ≤ H u(X).                            (3)

Indeed Ext¹_B(−,X) on 𝒲 is represented by a finite object I_X
as above. Its universal extension X̂ lies in ℰ₁ and has the same
u-vector as X. Applying the ℰ₁-filtration to X̂ gives
v(X)+v(I_X)≤H u(X). The socle multiplicities of I_X give (3).

Write H' for the matrix on the opposite side, in the original
indexing with rows i and columns s. At fixed S there is a constant
c>0 such that every sufficiently long label X of either sign satisfies

    H u(X) − v(X) ≥ c |X| 1,         H' v(X) − u(X) ≥ c |X| 1,      (4)

where 1 denotes all-ones columns and |X| is ordinary dimension.
Indeed X lies in both ℰ₁ and its opposite counterpart by the stage
and label tests. Apply (3), its opposite and the
[fixed extension bounds](2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md).
By additivity (4) holds on the extension closure of all such labels,
in particular on all objects of ℰ for every sufficiently late stage
containing S, with the coordinates still taken at S.

Consequently HH' and H'H both have spectral radius strictly greater
than one. In fact the nonnegative block matrix with H,H' in the
lower-left and upper-right corners and zero diagonal blocks strictly
expands some strictly positive vector componentwise. For this take
the sum of the class columns of all simples at a sufficiently late
stage. All its entries are positive by the nonnegative unimodular
change of basis. The assertion follows by iterating either diagonal
block of the square of this matrix.
