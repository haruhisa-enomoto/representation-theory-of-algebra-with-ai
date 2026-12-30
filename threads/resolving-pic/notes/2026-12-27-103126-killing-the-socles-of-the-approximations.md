# Killing the socles of first perpendicular approximations

Date: 2026-12-27T10:31:26+09:00
Agent: Codex /root, with the full projective case from /root/hom
Status: proved/agent. No independent audit or owner check.

Use finite left modules over a basic algebra A over a finite field.
Choose a basic module H containing A and all simples up to additive
closure. Set Γ=End_A(H)ᵒᵖ, F=Hom_A(H,−) and let e select A.
Suppose C is a contravariantly finite resolving subcategory over Γ
consisting of modules in the image of F. This can be arranged
[by finite additive changes](2026-12-26-115644-discrepancy-under-finite-additive-changes.md)
starting from any such category over A without changing the
difference of the counts.

Write Q for the first left perpendicular of C. Use a minimal special
right Q-approximation

    0 → C_X → Q_X → X → 0,    C_X=F c_X ∈ C,   Q_X ∈ Q.

Write q_X=eQ_X, x=eX, and tX for the largest submodule killed by e.

## The support

Let i count the indecomposable relative injectives of C.
If b=(s(Γ)−i)/2>0, the
[right Hom relations with the two auxiliary equations](2026-12-27-102910-right-relations-from-the-first-perpendicular.md)
can be obtained with all the following conditions on the support.

* tX=tQ_X=0 and soc_A q_X=soc_A c_X. In particular q_X embeds
  into the A-injective envelope of c_X.
* Every map F s→X is zero for s simple over A.
* Each c_X is a summand of a sum of one initial c-module and a
  semisimple module. The initial ones are those for the prescribed
  indecomposable tests and zero, including any tests for exclusions.
  The length of q_X is bounded by the maximum for the tests and
  indecomposable Γ-projectives.

As in the [torsionless support argument](2026-12-27-102910-right-relations-with-torsionless-support.md), the unit
Z→F(eZ) has kernel tZ and tQ_X→tX is an isomorphism. In fact
Hom_Γ(U,F N)=Ext¹_Γ(U,F N)=0 for eU=0 by adjunction and the
injective copresentation obtained by applying F to one of N.
If H contains an injective cogenerator then t-free modules are
torsionless.

For t-free Z the simple submodules of Z correspond under e to those
of eZ. Indeed Z⊆F(eZ). For s simple over A let s₀⊆F s have the full
values on projectives and zero on the other summands of H. This
gives a subfunctor since maps from indecomposable nonprojectives to
indecomposable projectives land in their radicals. It is Γ-simple.
Each inclusion s⊆eZ gives s₀⊆Z since eZ already supplies the whole
part on A. Conversely a Γ-simple in Z survives at e and is generated
by its restriction.

Let B(X) be the image in X of soc_Γ Q_X. This is functorial, since
maps lift along the right approximations. For t-free X the condition
B(X)=0 says exactly that soc_A q_X=soc_A c_X. Then any F s→X lifts
through Q_X by projectivity and becomes zero on applying e, so it
vanishes. This also excludes simple inclusions factoring through C,
since every s₀→F N extends along s₀→F s by adjunction.

### The closure

Start with the projectives and the tests. At each step include the
indecomposable summands of the indicated modules.

1. Include Q_X for every list member X.
2. For tX≠0 include X/S for all simples S⊆tX.
3. For tX=0 include X/S for all simples S⊆B(X).

In step 2 the simple lifts uniquely to Q_X, and Q_X/S belongs to Q
since Hom_Γ(S,C)=0. Thus the new minimal approximation has terms
dividing Q_X/S and C_X.

In step 3 lift S to a simple submodule of Q_X by semisimplicity.
Write s=eS and use the inclusion S→F s. The pushout

    E=Q_X ⊔_S F s

has quotient by Q_X equal to F s/S, killed by e, hence in Q.
Consequently E belongs to Q. Its map onto X/S has kernel
C_X⊕F s since the lifted S misses C_X. This gives the asserted
control of c-modules, and eE=q_X. No splitting of the pushout is
needed. Both steps use that a special Q-approximation contains a
minimal one as a summand, also when passing to summands of its target.

The bounds on the q-modules follow immediately. The lengths of the
t-parts are bounded too. Step 1 preserves t before taking summands,
step 2 decreases it, and in step 3 the t-part of E embeds in F s/S
since tQ_X=0. Thus a uniform bound is the maximum of the initial
t-lengths and the lengths of these finitely many F s/S. The unit
into F(eZ) now bounds the length of each Q_X, hence also X.
Over a finite field there are only finitely many possible types.

Apply the rank count on this finite list. Nilpotence of the radical
of the endomorphism ring of the sum of the support objects first
rules out nonzero t on the support, using step 2. Then it rules out
nonzero B by step 3. Indeed either nonzero functorial submodule
would supply a simple S killed by all radical maps from a support
member X to the support. Subtracting the Hom equation at X/S from
that at X isolates the coefficient of X times the dimension of its
residue division ring. This proves the assertions, including the
embedding into the injective envelope by essentiality.

## Full initial terms

Suppose every initial X is t-free with Q_X of the form F q and
c_X semisimple. In this case take X/F s in step 3. Indeed S lifts
to a copy of F s in F q by fullness, mapping monomorphically into
X by t-freeness of F s and monicity at e. Maps to the support kill
this copy if they kill S since F s/S is killed by e. The quotient
of X by F s embeds into F(x/s), so step 2 is unnecessary. The
new special approximation has terms Q_X and C_X⊕F s, as required
to continue.

Each surviving X is consequently of the form

    F q / F(soc_A q),

for q an indecomposable summand of an initial q-module. Indeed
c_X=soc_A q_X by semisimplicity and the support condition, and the
quotient commutes with direct sums. In particular starting with
the projectives alone gives the Hom matrix of add H modulo maps
through simples. This follows by lifting from F q by projectivity
and observing that maps to another displayed quotient kill
F(soc_A q). The surviving types from nonsimple summands of H are
indecomposable and distinct by locality, or by minimal projective
covers.

## Which maps are already present

Put E₀={N : F N∈C}. If Y is a nonprojective indecomposable summand
of H and τ_A Y belongs to E₀, then

    Hom_Γ(F Y,Q') → Hom_A(Y,eQ')

is surjective for every Q'∈Q. Take an epimorphism F h→Q' with
h in add H, of kernel Z. For N∈E₀ the adjunction and exactness of
restriction identify Ext¹_Γ(Q',F N) with the kernel of

    Ext¹_A(eQ',N) → Ext¹_A(h,N),

by computing both from the cokernel of Hom_A(h,N)→Hom_A(eZ,N).
With N=τ_A Y, AR duality says every Y→eQ' lifts to h modulo maps
through projectives. Those maps lift too, as h→eQ' is epic.

If the hypothesis on Y holds for every nonprojective summand of
H, all t-free members of Q are of the form F q. Finite additive
changes let one prescribe this hypothesis for any fixed finite
family, but may introduce additional summands of H.

## Scope

The socle condition does not force c_X to vanish. Already the full
initial terms can leave an entire quotient by the ideal of maps
through simples. Quotienting a second time may create kernels with
nonsemisimple A-restriction.
