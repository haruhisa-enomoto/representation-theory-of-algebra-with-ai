# Finite injective support and finite-dimensional realization

Date: 2026-09-13T20:38:41+09:00
Agent: /root
Status: proved/agent

The owner asks for a characterization of categories realized as ref A
for finite-dimensional A, using the category-as-algebra viewpoint and
without a distinguished realization object in the hypotheses. The
criterion below uses injective resolutions in the large functor categories
and a locally finite version of reflexive completeness. This changes the
finite-presentation convention explicitly; no equivalence of the two
completeness conventions is asserted for arbitrary C.

## Conventions and the completeness condition

Let C be a nonzero essentially small, Hom-finite, idempotent complete,
k-linear additive category. It is Krull–Schmidt. Write

    h_X=C(−,X),       h^X=C(X,−),       D=Hom_k(−,k).

Mod C and Mod(Cᵒᵖ) are the abelian categories of all contravariant and
covariant k-linear functors to Vect_k. They have injective envelopes;
all injective resolutions below are taken in these large categories.
No weak-kernel, weak-cokernel, or abelianity assumption on mod C is made.

Call a functor locally finite if its value at every object of C is
finite-dimensional. This is not finite total dimension over all objects,
nor finite presentation. Define conjugacy by

    F∨(X)=Nat(F,h_X),       E∨(X)=Nat(E,h^X)

for contravariant F and covariant E. Let ref_lf C consist of F such
that F and F∨ are locally finite and the evaluation F→F∨∨ is an
isomorphism. The Yoneda image proj C lies in ref_lf C.

The completeness condition is

    ref_lf C = proj C,                                    (RC)

meaning that every such reflexive functor is representable. Unlike the
earlier condition, this quantifies over locally finite rather than only
finitely presented functors. Conjugacy itself is the Vect_k-enriched
Isbell construction: Avery–Leinster, arXiv:2102.08290v2, local source
`references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`, lines
290–375 and 954–1016. The recognition proof here is direct and does
not invoke the later unenriched completion theorems of that paper.

## A canonical finiteness condition in degrees zero and one

For each indecomposable P∈C, the standard injectives are

    I_P=D h^P ∈ Mod C,       J_P=D h_P ∈ Mod(Cᵒᵖ).

Indeed Nat(F,I_P)=D F(P), naturally, so I_P is injective; similarly
for J_P. These injectives are indecomposable: pointwise duality on
locally finite functors identifies their endomorphism rings with a
local endomorphism ring of P, up to the appropriate opposite.

Take minimal injective resolutions of all representables:

    0→h_X→I_X⁰→I_X¹→⋯,
    0→h^X→J_X⁰→J_X¹→⋯.

Impose the following condition:

(FI) Every I_X⁰,I_X¹ is a finite direct sum of standard I_P's,
and every J_X⁰,J_X¹ is a finite direct sum of standard J_P's.
Across all X and both sides, only finitely many indecomposable labels
P occur.

Let Σ(C) be exactly this finite set of labels. It is extracted from
the injective resolutions, not chosen as additional data. Both finite
multiplicity in each term and finite support across the whole category
are part of (FI). Injectives not of the displayed standard form must
not be silently ignored.

## Recognition theorem

**Theorem.** The following are equivalent:

1. C≃ref A for some finite-dimensional k-algebra A.
2. C satisfies (FI) and (RC).

When these hold, set

    G_Σ=⊕_{P∈Σ(C)} P,       A_Σ=End_C(G_Σ).

Then C(G_Σ,−) induces C≃ref A_Σ. Moreover A_Σ is the canonical
minimal basic representative of this reflexive equivalence class.
The last assertion uses the earlier minimum theorem at proved/agent.

The construction of G_Σ occurs in the conclusion. All conditions in
the statement are on C and its canonical functor categories.

## Finite injective support gives a finite fully faithful restriction

Assume (FI), and abbreviate G=G_Σ, A=End_C(G). Evaluation

    ev:Mod C→Mod A,       F↦F(G)

is exact. Its right adjoint is

    R(N)(X)=Hom_A(C(G,X),N),

with ev R≅Id. Thus R is fully faithful. For P∈add G, the
adjunction unit I_P→R(ev I_P) is an isomorphism. One way to see
this is the natural composition isomorphism

    C(G,X) ⊗_A C(P,G) ≅ C(P,X),

valid for P∈add G, together with tensor–dual adjunction.
It identifies R(D C(P,G))(X) with D C(P,X)=I_P(X).

The unit is therefore an isomorphism on I_X⁰ and I_X¹. Applying
ev and then the left exact R to 0→h_X→I_X⁰→I_X¹ shows that
the unit is an isomorphism on h_X as well. Consequently

    h_X ≅ R(C(G,X))                                       (2)

for every X. By adjunction and Yoneda, H=C(G,−):C→mod A is
fully faithful. Apply the same argument on the opposite side. It
shows that K=C(−,G):Cᵒᵖ→mod Aᵒᵖ is fully faithful and that

    h^X ≅ R_l(C(X,G)),
    R_l(L)(Y)=Hom_{Aᵒᵖ}(C(Y,G),L).                        (3)

Full faithfulness on both sides identifies, by composition pairings,

    (HX)*≅KX,       (KX)*≅HX,

and the resulting map HX→(HX)** is evaluation. Thus H identifies
C with a full subcategory proj A⊆H(C)⊆ref A. This proves the
embedding directly from the functor injective resolutions, without
assuming the earlier presentation axioms.

## Conjugacy after finite restriction

Still assuming (FI), let F be any contravariant functor and put M=F(G).
Equations (2),(3) and adjunction give natural isomorphisms

    F∨(X) ≅ Hom_A(M,HX),
    F∨(G) ≅ M*,
    F∨∨(X) ≅ Hom_{Aᵒᵖ}(M*,KX)
             ≅ Hom_A(HX,M**) = R(M**)(X).                 (4)

The second isomorphism on the last line is tensor–Hom adjunction,
using KX=(HX)*. The evaluation of δ_F at G is precisely the
ordinary algebra evaluation M→M**; these assertions follow from
the same composition pairings defining the units.

If F∈ref_lf C, then M is finite-dimensional, (4) makes M reflexive,
and δ_F identifies F with R(M**), hence with R(M). Conversely, if
M∈ref A, full faithfulness of R and (2) give

    R(M)∨(X)=Hom_A(M,HX)
             ≅Hom_{Aᵒᵖ}(KX,M*)=R_l(M*)(X).

Here the middle equality is duality on the finite reflexive A-modules
M and HX. Taking the conjugate again gives R(M**)≅R(M), compatibly
with evaluation. Both functors are locally finite. Therefore restriction
and coinduction give an equivalence

    ref_lf C ≃ ref A.                                    (5)

This holds already under (FI), before imposing (RC). If (RC) also
holds, every R(M) in (5) is some h_X. Evaluating at G proves
M≅HX, so H:C→ref A is essentially surjective. This proves
sufficiency in the recognition theorem.

## Necessity for every finite-dimensional algebra

Suppose C=ref B with B finite-dimensional. Let P₁,…,P_r be its
indecomposable projective modules, regarded as objects of C. Evaluation
at B has right adjoint R_B(N)(X)=Hom_B(X,N). In particular
R_B(X)=h_X for X∈C.

Take a finite injective copresentation 0→X→Q⁰→Q¹ of X in
mod B. Applying R_B yields an injective copresentation of h_X:
the functor R_B preserves injectives as right adjoint to an exact
functor, and

    R_B(D Hom_B(P_i,B)) ≅ D Hom_B(P_i,−)=I_{P_i}.

Every finite injective B-module is a finite sum of the modules in
this formula. Thus h_X has a copresentation by finite sums of I_{P_i}.
Passing to a minimal injective copresentation retains only summands:
the injective hull of h_X splits off Q⁰'s image, and the next hull
splits off Q¹'s image. Hence its first two terms have that same form.
Duality ref Bᵒᵖ≃(ref B)ᵒᵖ gives the analogous assertion on the
covariant side, with the same labels P_i. This proves (FI).

For (RC), equations (2)–(4) also hold directly with G=B: the
contravariant equality is the definition of h_X, and the covariant
one follows from reflexive duality. If F∈ref_lf C, they identify it
with Hom_B(−,M)|C for the finite reflexive module M=F(B). Since
M∈C, this is h_M. This proves necessity and strengthens the earlier
finite-presentation completeness assertion to locally finite functors.

The same argument for a full intermediate category between proj B and
ref B proves (FI) there as well. Thus (FI) exactly captures existence
of a finite fully faithful restriction on both sides; (RC) supplies
the missing objects.

## The support is the canonical minimum

Now C is known to be a reflexive category. Identify it with ref D for
the canonical minimal basic algebra D. The necessity proof shows that
Σ(C) is contained in the indecomposable summands of D. Consequently
G_Σ is a basic direct summand of D in this realization.

The equivalence C(G_Σ,−):ref D→ref End_D(G_Σ) carries G_Σ
to the regular module. The earlier minimum theorem says that the
inverse image of a regular module under such an equivalence must
contain D as a summand. Thus D∈add G_Σ. Since G_Σ was already
a basic summand of D, it follows that G_Σ≅D. In particular
End_C(G_Σ) is the minimal basic algebra, not just some realization.

There is an equivalent description of the labels using simple functors.
For indecomposable P, put S_P=h_P/rad_C(−,P) and
S^P=h^P/rad_C(P,−). The standard injectives I_P,J_P are their
injective envelopes: they are indecomposable injectives, and
Nat(S_Q,I_P)=D S_Q(P), nonzero precisely when Q≅P.
In a minimal injective resolution the differentials kill the socles.
Under (FI), it follows that P∈Σ(C) exactly when, for some X and
j∈{0,1}, one has

    Ext^j_{Mod C}(S_P,h_X)≠0
    or Ext^j_{Mod(Cᵒᵖ)}(S^P,h^X)≠0.                       (6)

Thus the same degree-zero-and-one detection pattern identifies the
canonical minimum in the functor categories. All Ext groups in (6)
are taken in the large abelian functor categories, even when mod C
is not abelian. Finiteness of the set detected by (6) alone does not
replace the full injective-term condition (FI).

## Checks and limits of the statement

In finite additive type, (FI) is automatic: mod C is the module
category of a finite-dimensional endomorphism algebra. Locally finite
functors are then exactly finite modules, and the criterion reduces
to the earlier ref C=proj C characterization.

The category N of finite-dimensional nilpotent k[t]-modules fails (FI).
Indeed every nonzero representable h_M has zero socle. If B_n=k[t]/t^n,
a map S_{B_n}→h_M corresponds to a map B_n→M annihilating all
radical maps into B_n. In particular it annihilates the nonsplit
epimorphism B_{n+1}→B_n, so it is zero. These S_{B_n} are all
simple functors, proving the zero-socle assertion. A finite sum of
standard injectives has essential socle, so h_M cannot embed into
one. Already its injective envelope fails the required form.

The six-dimensional example whose reflexive category has no weak
kernels is allowed. Its minimal algebra is local, so Σ(C) consists
of its regular module alone; all the first two injective terms of
representables use that single standard injective type on each side.
This does not require the finitely presented functor category to be
abelian.

The theorem uses (RC) with locally finite functors. It has not been
proved here that the earlier weaker finite-presentation completeness
condition plus (FI) suffices. Under (FI), the possible gap is explicit:
R(M) for a finite reflexive A-module M is always locally finite and
reflexive, but need not be known finitely presented on C if M is not
already represented. Do not silently apply the old condition to it.

## Canonical implications

There is now a recognition theorem using only C and the two large
functor categories: locally finite reflexive completeness together with
finite standard injective support in degrees zero and one is equivalent
to finite-dimensional-algebra realization. The same support constructs
the canonical minimal algebra. This is an agent proof and carries no
claim of literature novelty or of optimality of the finiteness axiom.
The version retaining only the earlier finite-presentation completeness
condition remains a separate unresolved question.
