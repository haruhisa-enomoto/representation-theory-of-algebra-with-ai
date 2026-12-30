# Filtrations at every stage and the inverse matrices of the two tilting faces

Date: 2026-12-29T12:47:02+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Work in the algebraically closed minimum model B⊂F of
[Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
Take a sufficiently late stage S so that the results on both sides
apply. All modules are finite and on the left unless specified. Use
the notation of the [two tilting faces](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md).
Thus (t,f) is the original cut, U₁,…,U_a are the negative S-simples
and T₁,…,T_b the positive S-simples, viewed also as B-modules. Put

    J = ker(S⊗_B −),      G = ker Hom_B(S,−),     V = {}^⊥G,
    ℰ = J^⊥ ∩ V,
    H₋ = J^⊥ ∗ J[−1],    H₊ = G[1] ∗ V.

The star denotes extensions with first term a subobject. In particular
J⊆t⊆V, and ℰ is the common part of these two finite hearts. We prove

    ℰ = Filt_B(U₁,…,U_a,T₁,…,T_b)                                      (1)

without the unit-column hypothesis of the
[earlier filtration result](2026-12-16-141633-filtrations-and-lifting-at-a-unit-column-of-the-induction-matrix.md).
All filtration multiplicities are unique since the simple restriction
classes form an integral basis. The simple objects for the induced
exact structure on ℰ are exactly the S-simples.

Write A,C for the nonnegative unimodular matrices of the two faces.
After reordering the face summands independently, there are nonnegative
integral nilpotent matrices N,M such that

    A⁻¹ = I−N,                 C⁻¹ = I−M.                             (2)

In particular each matrix A,C has a unit column. The associated
directed graphs of N,M have no directed cycles.

## A quotient in the kernel of induction

Suppose L⊆Y∈f, the B-module L admits S and Y/L∈J. Then Y=L.

Indeed for Y nonzero take a shortest nonzero f-quotient Q of Y,
a negative label. The map L→Q is nonzero since Y/L∈J⊆t. By an
S-composition series of L, some S-simple maps nontrivially to Q
over B. This must be a negative U_r and the map is monic. Thus Q
admits S by [nesting of the largest stages](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
Now L→Q is S-linear by its target sign. The cokernel is therefore
an S-module and a quotient of Y/L∈J. It vanishes, since an S-module
in J is zero by the induction adjunction. For K=ker(Y→Q) the module
L∩K admits S as an S-kernel, and

    K/(L∩K) ≅ Y/L.

Apply induction to L∩K⊆K∈f. This proves the assertion.

More generally if L⊆Y∈f with L admitting S, then Y/L∈J^⊥. Indeed
apply the assertion to the inverse image of its J-torsion radical.
Dually, if Y∈t and Y↠L is any quotient admitting S, then its kernel
belongs to V. These two conclusions do not require Y to admit S.

## Filtration

An S-module lies in ℰ by the defining Hom and tensor tests, and ℰ
is extension closed. Conversely suppose Y∈ℰ is nonzero. Its t-radical
and f-quotient are in ℰ. Indeed J^⊥ is submodule closed, V is quotient
closed and t⊆V, f⊆J^⊥. Thus for induction on ordinary length we can
suppose Y is in f or t.

For Y∈f the trace L of S in Y is nonzero, since Y∈V excludes
Hom_B(S,Y)=0. This trace is a quotient in f of a finite sum of
copies of S. Hence L admits S by the f-quotient test of Claim 95.
By the preceding assertion Y/L∈J^⊥, and it lies in V by quotient
closure. Filter L by an S-composition series and apply induction
to Y/L. Use the opposite argument for Y∈t. This proves (1).

All these short exact sequences are exact in H₋ and H₊ as well.
Conversely any exact sequence in either heart with all three terms
in ℰ is an ordinary short exact sequence, by ordinary cohomology.
Independence of the simple restriction classes now gives the
assertions on multiplicities and simple objects.

## The inverse of the lower matrix

Use the notation X_i, i=1,…,a for the lower tilting face. The
simples of H₋ are the T_s and a list L_i indexed so that X_i[−1]
covers L_i. By the two faces theorem each L_i embeds in some U_r.
Furthermore

    [U_r : L_i] in H₋ = dim Ext¹_B(X_i,U_r) = A_ir.

For any Y∈ℰ write u(Y),v(Y) as columns of its filtration
multiplicities in (1) on the U and T lists. Its multiplicities on
the L list in H₋ are A u(Y).

The class ℰ is quotient closed in H₋. Indeed J^⊥ is a torsion class
there. For a quotient X↠Y in H₋ with X∈ℰ, both terms are ordinary
modules in J^⊥. Its ordinary cokernel lies in J by the cohomology
sequence applied to the kernel in H₋. Its ordinary image belongs
to V by quotient closure. Thus Y∈V by extension closure and J⊆V.

Take an embedding L_i→U_r in H₋. Its quotient Y belongs to ℰ, so

    u(Y) = e_r − A⁻¹ e_i ≥ 0.                                      (3)

The vector A⁻¹ e_i must have at least one positive coordinate since
A is nonnegative. By (3) it has exactly one, in position r with
value one. In particular the index r is unique. There cannot be two
independent embeddings, since together they would embed L_i² and
give e_r−2 A⁻¹ e_i≥0. Also every row of A⁻¹ has a positive entry,
by A⁻¹A=I. Thus i↦r is a bijection.

This proves in particular that, after reindexing, the H₋-socle of
U_i is the single L_i. Indeed Hom_B(T_s,U_i)=0. We have A⁻¹=I−N
with N nonnegative integral and diagonal zero. For z=A1, where
1 has all entries one, we have z>0 and Nz=z−1. Along any arrow
i→j defined by N_ji>0 we get z_j>z_i. This proves nilpotence and
the existence of a unit column of A by taking a sink.

Apply the opposite argument for C. With R_s the corresponding
remaining simples of H₊, the top of T_s in H₊ is the single R_s.
This proves (2).

## Recovering the off-diagonal entries

After the same reordering, set

    Y_i = coker in H₋ of L_i→U_i,     Z_s = ker in H₊ of T_s→R_s.

Both belong to ℰ. The proof gives

    u(Y_i) = N e_i,                v(Z_s) = M e_s.

Moreover Y_i∈t and Z_s∈f. Indeed U_i is still a negative relative
simple in H₋ and its positive class there is t∩J^⊥. Apply the
opposite assertion for T_s. Thus a column i of A is a unit vector
exactly when Y_i is filtered just by the T_s. The dual description
holds for C. Nothing here requires extensions in ℰ to admit S.
