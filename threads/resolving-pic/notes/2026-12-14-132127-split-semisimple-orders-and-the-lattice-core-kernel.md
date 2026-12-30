# A split semisimple generic fiber and the kernel on lattice classes

Date: 2026-12-14T13:21:27+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary pair over a basic finite-dimensional
complex algebra A with basic core T. Use finite left modules, D for
complex vector-space duality, O=ℂ[[t]], K=ℂ((t)), B=End_A(T)^op.
Write p=s(A), i=s(B), r=(p+i)/2. Let M₁,…,Mₘ be nonzero objects of V
with both T and DA in the additive closure of their sum. Set

    R = ∏ End_ℂ(M_j),     Λ = A + t R[[t]] ⊂ R[[t]].

The embedding of A is by its actions. A Λ-lattice is a finite
Λ-module free over O. The following statements concern the inherited
exact structure on lattices.

* The pair lifts to a complete hereditary pair (L C, V_Λ) of
  Λ-lattices, where L X=Λ⊗_A X. Its core has basic generator L T.
  The generic fiber of Λ is split semisimple, with m simple labels.
* Write g_j for the class of M_j in K₀(V). Then

      K₀(L C) ≅ K₀(C),
      K₀(V_Λ) ≅ ℤᵐ ⊕ K₀(V)/⟨g₁,…,gₘ⟩.

  The first component in the second formula is the generic
  multiplicity vector. In particular the kernel of the signed
  diagonal map on the core into K₀(L C) ⊕ K₀(V_Λ) is exactly

      {x ∈ ℤⁱ : [T x]_C=0 and [T x]_V ∈ ⟨g₁,…,gₘ⟩}.           (1)

  Here T x denotes the virtual sum with coefficient vector x.
* Suppose the M_j generate K₀(V) and C_A is nonsingular. Then
  the rank of (1) is r−p. The dimensions of the rational spans of
  the generic classes of the projectives and of the core are p and
  r respectively. Both of these spans lie in ℚᵐ.

Consequently injectivity in (1) for these choices would suffice
for complex resolving PIC, by the [normalization](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md).
The perfect-pairing argument over a field does not itself give
this injectivity on lattices. We make the order comparison on
the other side of the core explicit below.

## Induction and saturation

Put I=t R[[t]]. As A-bimodules Λ=A⊕I. For X in C,

    Tor^A_n(R,X)=0   (n>0),
    R⊗_A X = ⊕_j M_j ⊗_ℂ D Hom_A(X,M_j).

These assertions follow by writing the j-th matrix block as
M_j⊗_ℂ D M_j, and using orthogonality. Evaluation X→R⊗_A X
is injective since DA belongs to the indicated additive closure.
Consequently L X sits inside (R⊗_A X)[[t]] as the inverse image of
X under reduction, and is a lattice. It satisfies I L X=I⊗_A X.
All these tensor computations commute with the displayed power
series, by finite presentations and finite terms in projective
resolutions. In particular L is exact on C. Inducing a projective
resolution gives

    Ext^n_Λ(L X,M) = Ext^n_A(X,M)                               (2)

for every lattice M, with restriction on the right. Ext in lattices
agrees with module Ext by free covers with lattice kernels.

For any lattice M set N=R[[t]] M inside K⊗_O M. This is a finite
R[[t]]-lattice and tN=I M ⊂ M ⊂ N. Write X(M)=M/tN. By matrix
units N is a sum of the M_j[[t]], with multiplicities the generic
ones. Its restriction to A, and likewise tN, is right orthogonal
to C in positive degrees. Indeed it is a sum of copies of the M_j
on restriction. Define V_Λ by vanishing of (2) for all X in C
and n>0. The exact sequence tN→M→X(M) shows that

    M ∈ V_Λ   ⇔   X(M) ∈ V.                                  (3)

More generally we can use this equivalence with tN replaced by
any lattice in V_Λ contained in M with quotient a finite A-module,
by the same long exact sequence.

For X,X' in C, (2) identifies positive Ext between the induced
objects with Ext between X,X'. This identification is induced by L
since L X'=X'⊕(I⊗_A X') on restriction and the extra term is
orthogonal. Thus extensions of induced objects are induced up to
isomorphism of extensions. The induced class is summand closed.
Indeed reduction modulo I recovers X, and an endomorphism of L X
invertible on reduction is invertible by Nakayama and O-freeness.
Here I is in the Jacobson radical by the geometric series.
Consequently L preserves indecomposables by the local endomorphism
ring criterion, and the assertion follows by Krull–Schmidt over the
complete local base. L C contains all projectives, and inducing
syzygies proves syzygy closure, hence resolving closure by pullback.

Choose a special precover X→X(M) over A. It lifts to an A-map
X→M by orthogonality to tN. The resulting Λ-map L X→M is onto by
Nakayama. On I-multiples it induces a surjection

    t(R⊗_A X)[[t]] → tN.

This map is R[[t]]-linear by extending the original map to the
generic fiber. Its kernel is again an R[[t]]-lattice. The kernel
of L X→M is therefore an extension of the finite original kernel
in V by such a lattice and belongs to V_Λ. This proves special
precovers. The usual splitting argument gives the other cotorsion
identity, and (3) gives L C ∩ V_Λ=add L T. For preenvelopes one
can push out a core inflation L X→L T₀ with cokernel in L C
along the precover L X→M. The resulting middle object is a
quotient of L T₀ by the precover kernel, lies in V_Λ by heredity,
and is a lattice because it extends the old cokernel by M.

## The two groups

Reduction on L C is exact since every conflation there is induced
up to isomorphism. This proves the first group formula.

For M in V_Λ use the pair of invariants

    (generic multiplicities of M, [X(M)] mod ⟨g_j⟩).

For a conflation M'→M→M'' the saturations have N→N'' onto.
Set D₀=ker(N→N'')/N'. This is an R-module killed by t since
t ker(N→N'') ⊂ M'. The kernel-cokernel sequence on reducing
by the t-multiples of the saturations is

    0 → D₀ → X(M') → X(M) → X(M'') → 0.

Here multiplication by t identifies D₀ with the relevant middle
homology of the sequence of t-multiples. The left term is in add
(⊕ M_j), and its cokernel in X(M') belongs to V by coresolving
closure. Thus the invariants are additive.

Conversely take the generic basis to the classes of M_j[[t]].
For Z in V, regarded as a Λ-module killed by I, choose a presentation

    0 → L₁ → L₀ → Z → 0

by two lattices in V_Λ and take [L₀]−[L₁]. Such a presentation
exists by embedding Z in a finite R-module on restriction and taking
its inverse image under reduction of the corresponding R[[t]]-lattice.
Use (3) or its variant above for that inverse image. Independence
follows by the pullback of two presentations, which is a lattice in
V_Λ by extension closure. For an exact triple in V, use a presentation
of its middle term and the inverse image of the subobject. This gives
additivity by the same extension argument. The resulting homomorphism
kills each g_j, by multiplication by t on M_j[[t]].

The constructed maps are inverse. For the presentation of Z we may
take the ambient R-module to be generated by Z, by shrinking it to
the R-span before lifting. The inverse image then has reduction X
equal to Z. In the other direction use tN→M→X(M), with tN isomorphic
to N. This proves the second group formula.

On L T x the generic multiplicity at j is the linear combination
of dim Hom_A(T_a,M_j) with coefficients x_a. It vanishes for
[T x]_C=0. This proves (1). By the [perfect pairing](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md),
the generic map on K₀(C) is injective if the g_j generate K₀(V).
We may always arrange generation by a finite choice. Then (1) is
just the kernel of the core map to K₀(C). When C_A is nonsingular,
the [Cartan kernel sequences](2026-10-21-013939-cartan-kernel-sequences.md)
give rank p for the projectives in K₀(C) and rank r for the core.
This proves the asserted ranks since i−r=r−p.

## The two orders and their lattice pairs

Put H_j=Hom_A(T,M_j) in Y, where (Y,Z) is the
[counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
over B. All H_j are nonzero by the equivalence V≃Y. Set

    R' = ∏ End_ℂ(H_j),       Γ = B + t R'[[t]].

The action map of B is injective since DT=Hom_A(T,DA) is in the
additive closure of the H_j. The previous construction with right
B-modules, the pair (DZ,DY) and the modules D H_j applies to Γ^op.
Indeed the H_j also contain B up to additive closure. Apply
O-duality to the resulting pair and call the left Γ-lattice
pair (Y_Γ,Z_Γ).

In fact Γ=End_Λ(L T)^op. On the generic fiber every endomorphism
is linear over K⊗R, and preserving L T implies preserving its
saturation (R⊗_A T)[[t]]. Since

    R⊗_A T = ⊕ M_j ⊗_ℂ D H_j,

the opposite endomorphism ring of the saturation over R[[t]] is
R'[[t]]. Preserving L T now means preserving T in the reduction.
An R-linear endomorphism on reduction with this property is determined
by its restriction to T since T generates the reduction over R.
Conversely every A-endomorphism of T extends by induction. This
proves the formula. It also shows

    L T ≅ T⊗_B Γ

as right Γ-modules with the left A-action. In degree zero this is T.
In the positive coefficients the isomorphism uses T⊗_B H_j≅M_j.
The evaluation maps identify both copies of T in the matrix modules.

We give details that the two lattice pairs have exact equivalences

    V_Λ ≃ Y_Γ,         L C ≃ Z_Γ.                            (4)

For a Γ-lattice N we have the following useful test. It belongs
to Y_Γ if and only if it lies between tN₀ and N₀ for some
R'[[t]]-lattice N₀ with N₀/N in Y. Indeed dualize
tN₀⊂N⊂N₀ over O. The quotient of the dual of N by the dual of N₀ is
D(N₀/N), as seen using the coefficient of t⁻¹ in the dual pairing.
The dual of N₀ is in the right orthogonal for the right B construction,
so the variant of (3) gives sufficiency. Necessity follows by taking
the dual of the t-multiple of the saturation of the dual of N as N₀.
In this test N/tN₀ belongs to Y by kernel closure.

For M in V_Λ choose its saturation M₀. Then M₀/M belongs to V by
coresolving closure applied to M/tM₀ in M₀/tM₀. The functor

    Hom_Λ(L T,M) = Hom_A(T,M)

is exact on V_Λ by (2). It puts the image between the t-multiple
and the whole of N₀=Hom_A(T,M₀), whose R'[[t]]-module structure on
the H_j[[t]] summands is the one just computed. The quotient is
Hom_A(T,M₀/M) in Y. Conversely, for N as in the test use T⊗_B N.
This is L T⊗_Γ N and it sits inside T⊗_B N₀ since N₀/N is in Y
and Tor₁^B(T,Y)=0. It contains the t-multiple and its quotient by
that multiple is T⊗_B(N/tN₀) in V, so the result belongs to V_Λ.
The unit and counit are isomorphisms by applying the usual comparison
on the full matrix lattices and on the finite quotients. On the full
lattices the comparisons are coefficientwise. Exactness of the tensor
inverse follows as well from Tor₁^B(T,N)=0, using the extension of
N/tN₀ by tN₀ and finite terms in a projective resolution of T_B.

For the other equivalence use X↦Hom_A(X,T) on C, an exact
contravariant equivalence onto DZ. There is a natural isomorphism

    Hom_A(X,T) ⊗_B Γ ≅ Hom_Λ(L X,L T).

For its positive coefficients use
Hom_A(X,T)⊗_B H_j≅Hom_A(X,M_j), by a presentation of M_j by
add T with successive kernels in V and exactness of Hom_A(X,−)
and Hom_A(T,−) there. In degree zero the comparison is identity.
The same comparison with any X' in C in place of X shows that the
morphism map for dualizing induced objects by Hom_Λ(−,L T) is
bijective. To see this explicitly, morphisms L X→L X' have constant
term Hom_A(X,X') and positive coefficients

    ⊕_j Hom_ℂ(D Hom_A(X,M_j), D Hom_A(X',M_j)).

For induced right Γ-modules in the reverse order the constant
term agrees by the contravariant equivalence and the coefficient
spaces agree by the comparison with H_j and duality over ℂ.
Precomposition gives these identifications. Induced right modules
exhaust the left class of the right B construction. Dualizing next
over O proves the asserted exact equivalence onto Z_Γ. Exactness
and reflection of conflations use the description of all induced
conflations above on both sides.

The left kernel on the Γ side is computed by (1) on right modules.
If the M_j generate K₀(V) it consists of the relations among the
ambient projectives in K₀(C), via C≃DZ. It is therefore zero when
C_A is nonsingular. In particular the two kernels need not be
treated as formally identical in an argument for counting.

## Canonical implications

The lattice comparison (4) is available even though the special-fiber
pair required in [defect invariance](2026-11-18-105144-deformation-invariance-of-the-counting-defect.md)
has not been constructed. In that theorem injectivity over the
special fiber supplied injectivity for both lattice presentations.
Here the special fiber of Λ is A⋉(R/A), and the corresponding one
for Γ is B⋉(R'/B). Both have split semisimple generic deformations.
The kernel on the Λ side, with spanning tests and nonsingular C_A,
has exactly the unknown half-defect as rank. The lattice pairs alone
do not settle whether this rank vanishes.
