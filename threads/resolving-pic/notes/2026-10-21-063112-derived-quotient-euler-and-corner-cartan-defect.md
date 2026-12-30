# Finite-cohomology Euler classes in an idempotent derived quotient

Date: 2026-10-21T06:31:12+09:00
Agent: /root/nakayama_extension; integrated by /root

Status: proved/agent, with the specified derived-localization inputs from
Braun–Chuang–Lazarev. Constructing work, not an independent audit or an
owner-checked result.
Scope: finite-dimensional algebras over an arbitrary field, with no splitting
assumption. No all-Artin extension is asserted here.

## Statement and conventions

Let Γ be a basic finite-dimensional k-algebra of finite global dimension.
Choose its primitive orthogonal idempotents u_1,...,u_n. Let I be a subset
of size r, let J be its complement of size m=n−r, and put

    e=Σ_(i∈I) u_i,       Q=Γ/^LΓeΓ.

We use left modules and cohomological grading. Write L_i for the simple top
of Γu_i. Define the composition-factor Cartan matrix C by columns:

    C_ij=[Γu_j:L_i].

The map K_0(proj Γ)→G_0(Γ) is an isomorphism because Γ has finite global
dimension. Thus C is unimodular over Z. Reorder the vertices with I first
and write

    C=[[a,b],[c,d]],             C^(-1)=[[α,β],[γ,δ]].       (1)

The matrix a is the composition-factor Cartan matrix of eΓe. In particular
this identification requires no dimension weights and no split hypothesis:
the exact functor e(−) kills L_j for j∉I and sends the remaining simples to
the corresponding simple eΓe-modules. Applying it to the projectives Γu_i,
i∈I, gives precisely the projectives eΓe u_i.

Let D_fd(Q) denote the dg Q-modules with finite total k-dimensional
cohomology. For j∈J put v_j=[Qu_j] in K_0(per Q), and let Λ_Q be the
subgroup they generate. Then:

1. The v_j are independent, so Λ_Q≅Z^m.
2. D_fd(Q) is contained in per Q. Its Grothendieck group is freely generated
   by the classes of the surviving simple modules L_j, j∈J.
3. The image of K_0(D_fd(Q)) in K_0(per Q) lies in Λ_Q. In the indicated
   bases its matrix is exactly δ=(C^(-1))_(JJ).
4. There are isomorphisms of abelian groups

       ker δ ≅ ker a,
       Λ_Q / im K_0(D_fd(Q)) ≅ coker a.                    (2)

   In particular

       rank im K_0(D_fd(Q)) = m − nullity_Q Cartan(eΓe).   (3)

The assertion concerns the explicitly embedded vertex lattice Λ_Q; it does
not require any separate assertion that this lattice exhausts K_0(per Q).
It follows that the finite-cohomology Euler classes span Λ_Q rationally
exactly when the corner Cartan matrix is nonsingular. They span it integrally
exactly when that Cartan matrix is unimodular.

## Derived-localization inputs

We use Braun–Chuang–Lazarev, *Derived localisation of algebras and modules*,
arXiv:1505.01146v3, from the existing local source

    references/items/arxiv/1505.01146v3/source/localisation.tex.

The relevant source statements are:

- Lines 1497–1514 define the idempotent derived quotient and identify it with
  localization at 1−e.
- The module-localization definition at lines 706–709, the smashing
  localization proposition at lines 795–807, and its corollary at lines
  810–819 identify D(Q) with the full subcategory of D(Γ) on objects whose
  e-part has zero cohomology. Extension of scalars Q⊗^L_Γ− is the localization.
  The theorem labelled `thm:localisationscoincide`, starting at source line
  978, identifies the algebra and module localizations used in these statements.
- Lines 1555–1577 give the Drinfeld model

      Q=Γ⟨h⟩/(he=eh=h),        |h|=−1,        dh=e.         (4)

  The source uses homological degree +1. Its left-properness condition holds
  over any field, as explicitly observed at source line 346.
- The compact localization theorem at lines 1416–1433 identifies the
  idempotent completion of per Γ/thick(Γe) with per Q. We use this only when
  discussing the factorization of the previously constructed functor.

Consequently Q is nonpositive and H^0(Q)=Γ/ΓeΓ. Its simple H^0-modules are
exactly L_j for j∈J, regarded as dg modules through Q→H^0(Q). Each such
module is already local as a Γ-module, so

    Q⊗^L_Γ L_j ≅ L_j.                                    (5)

## Proof of the Euler matrix

The augmentation

    Q→H^0(Q)→H^0(Q)/rad H^0(Q)=∏_(j∈J) D_j

induces extension of scalars on perfect categories. Here D_j is the
division ring at vertex j. It sends Qu_j to the corresponding rank-one
projective over the semisimple algebra ∏D_j. Those projectives give the
standard independent basis of its K_0. Thus the v_j are independent.

Take a finite projective Γ-resolution of L_j. Its alternating projective
multiplicity vector is the jth column of C^(-1), since its image under the
Cartan map is [L_j]. Tensor the resolution with Q. By (5) it represents
L_j in D(Q). The terms Qu_i for i∈I vanish: the homotopy h in (4), or the
localization property itself, contracts Qe. The remaining terms are finite
sums of Qu_s, s∈J. Thus L_j is perfect and

    [L_j]=Σ_(s∈J) (C^(-1))_(sj) v_s.                     (6)

This is the jth column of δ.

The standard t-structure for the nonpositive dg algebra Q has heart
Mod H^0(Q). Restricted to D_fd(Q) it is bounded, with heart mod H^0(Q).
Finite truncations and composition series therefore build every object of
D_fd(Q) from the finitely many L_j. In particular all these objects are
perfect. The alternating-cohomology map identifies their K_0 with
G_0(H^0(Q)), freely generated by those simples. Equation (6) now gives the
whole Euler image, not just the image of a selected set of objects.

## Integral complementary-block calculation

All matrices in (1) are integral. The identities CC^(-1)=C^(-1)C=1 give

    γa+δc=0,       aβ+bδ=0,
    bγ=1−aα,       γb=1−δd.                              (7)

They show that

    coker a → coker δ,      [x]↦[γx],
    coker δ → coker a,      [y]↦[by]

are well-defined inverse homomorphisms. This proves the cokernel assertion
in (2), including torsion.

For kernels, x∈ker a is sent to cx∈ker δ. Conversely y∈ker δ is sent to
βy∈ker a. The identities αa+βc=1 and cβ+dδ=1 show that these maps are
inverse. Tensoring with Q gives equal nullities and hence (3).

Thus neither the rational deficit nor its integral torsion is an additional
invariant furnished by the finite-global-dimension enlargement. Both are
already the corresponding Cartan data of the corner being killed.

## A two-vertex corner with a missing Euler direction

Let A be the radical-square-zero algebra of the oriented two-cycle, over
any field k. Denote the simple modules by S_1,S_2 and choose labels so that
P_1 has top S_1 and socle S_2, while P_2 has top S_2 and socle S_1. Put

    M=P_1⊕P_2⊕S_1⊕S_2,       Γ=End_A(M)^op.

This is a generator-cogenerator; A is self-injective. Write
H_Z=Hom_A(M,Z). The following are projective resolutions of the four
Γ-simples:

    0→H_(S_2)→H_(P_1)→L_(P_1)→0,
    0→H_(S_1)→H_(P_2)→L_(P_2)→0,
    0→H_(S_2)→H_(P_1)→H_(S_1)→L_1→0,
    0→H_(S_1)→H_(P_2)→H_(S_2)→L_2→0.                  (8)

For the first two, every radical map from a summand of M into P_i factors
through its socle inclusion. For the last two, every radical map from a
summand of M into S_i factors through P_i→S_i, whose kernel is the other
simple. Applying Hom_A(M,−) gives (8). All displayed differentials are
radical and the length-two resolutions are minimal. Thus gl.dim Γ=2.

In the order P_1,P_2,S_1,S_2, the two Cartan matrices are

    C_Γ = [[1,1,1,0],        C_Γ^(-1) = [[ 1, 0,−1, 0],
           [1,1,0,1],                      [ 0, 1, 0,−1],
           [0,1,1,0],                      [ 0,−1, 1, 1],
           [1,0,0,1]],                     [−1, 0, 1, 1]].

Let e select P_1⊕P_2, and let f_1,f_2 select S_1,S_2. Then eΓe≅A and

    Cartan(A)=[[1,1],[1,1]],
    H^0(Q)=kf_1×kf_2,
    δ=[[1,1],[1,1]].                                     (9)

One can also read the Euler calculation directly from the last two
resolutions in (8): after tensoring with Q the middle H_(P_i)-term vanishes,
and

    [L_1]=[Qf_1]+[Qf_2]=[L_2].                           (10)

The two vertex classes are independent. Nevertheless the Euler classes of
all finite-total-cohomology dg Q-modules span only the diagonal subgroup
Z([Qf_1]+[Qf_2]). Their kernel has rank one and their cokernel in Λ_Q is Z.

This also proves that Q does not have finite total cohomology. Otherwise
Qf_1 would lie in D_fd(Q), contradicting (10) and independence. In the
explicit model (4) every individual degree is finite-dimensional, so Q
has nonzero cohomology in arbitrarily negative degrees. No precise
multiplication law for that negative cohomology is needed or asserted.

For connection with the complete-pair hypotheses, take C=proj A, V=mod A,
and T=A. This is a finite complete hereditary pair with |T|=s(A)=2; its
projective-injective count already agrees. The example refutes the blanket
dg assertion that a finite-global-dimension ambient algebra makes
finite-cohomology Euler classes span all surviving vertices. It is not a
counterexample to PIC, or to the existence of a different useful generator.

## Application to the core quotient and the remaining boundary

Use the existing finite-ambient-action construction, without re-auditing it:
M contains A and T, Γ=End_A(M)^op has finite global dimension, and

    F=π_C q ε:D^b(mod Γ)→D^b(C)/K^b(add T),
    ε=M⊗_Γ−.

The idempotent corner killed by F is the **core corner** e_T, since
ε(Γe_T)=T. In general F does not kill the ambient-projective corner e_A:
its value there is qA, which need not vanish. Consequently the applicable
derived quotient for this construction is

    Q_T=Γ/^LΓe_TΓ,       e_TΓe_T≅End_A(T)^op.

At the triangulated level F factors through
per Γ/thick(Γe_T). By the cited compact localization theorem this quotient
has idempotent completion per Q_T. After idempotent-completing the target
there is the induced extension of this triangulated factorization. No
strict dg action on a bounded C-complex or dg enhancement of the original
projection is being inferred from this statement.

The theorem above identifies the finite-cohomology Euler matrix of Q_T as
the complementary principal block of C_Γ^(-1). Its vertex-lattice cokernel
is exactly coker Cartan(End_A(T)^op). Thus even a completely controlled
finite-global-dimension source does not supply a full-rank family of finite
Euler classes unless the corner Cartan matrix is already nonsingular.
That hypothesis is absent from the complete-pair assumptions and fails
in the elementary endpoint example above.

Moreover, a surviving simple dg Q_T-module is being considered through
restriction to Γ and derived localization. Its image under F is the image
of the corresponding finite Γ-module under the **ordinary exact**
evaluation ε, followed by q and π_C. It need not vanish. Being a
finite-cohomology object of Q_T is therefore not, by itself, a certificate
of an Euler relation in the internal exact category C.

This establishes a precise obstruction to obtaining the needed relation
rank solely from finite-cohomology objects of the derived quotient. It
neither rules out using infinite-cohomology perfect objects with additional
control, nor provides that control. No new inequality between |T| and s(A)
is proved. The construction isolates the corner Cartan defect rather than
removing it, and does not strengthen the existing complete-pair K_0 count.

## Provenance

The complementary-block criterion was suggested by /root after the
two-cycle example. The complete integral calculation, Euler-map proof,
and example above were developed here. /root also supplied the correction
that the general functor kills e_T rather than e_A. The finite-ambient-action
theorem and all complete-pair conclusions used in the final section are
inputs from the committed note
[the supporting note](2026-10-21-060823-finite-ambient-action-in-core-quotient.md).
No computational data were produced.

## Canonical implications

The finite-cohomology Euler image of the derived quotient has the same integral cokernel as the deleted corner’s Cartan matrix. This is a reusable exact boundary for the finite ambient algebra approach, not a count inequality.
