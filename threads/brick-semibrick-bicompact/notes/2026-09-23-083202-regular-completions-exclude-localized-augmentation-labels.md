# Regular completions exclude localized augmentation labels

Date: 2026-09-23T08:32:02+09:00
Agent: /root
Status: proved/agent, using the checked ring-theoretic inputs below

## Result and scope

For both localized cubic Sklyanin encodings A^+ and A^± over C, the
augmentation brick B cannot occur on either canonical boundary of a
bicompact torsion class. This excludes every completion retaining B,
with arbitrary additional labels and in all dimensions. In particular,
these two encodings do not give an Asai counterexample by completing B.

The algebras and B are defined in the
[localization note](2026-09-23-050442-localization-encodings-and-short-boundary-completions.md).
Their infinite open augmentation wide categories remain valid examples.
Other labels and other algebras are not excluded, and Asai's full
conjecture and the free-choice campaign remain open.

The new ingredient integrates the section derivations into matrices over
the complete algebra of Filt(B). A trace theorem then excludes their
nonzero linear traces. The argument has the following reusable form.

**Theorem.** Let k be algebraically closed, of arbitrary characteristic,
and A a finite-dimensional basic algebra with a source vertex 1 and no
loop there. Let B=P/K be a brick generated at vertex 1 with dim B_1=1,
where P=P_1. Put R=rad P, V=rad B, and let C be the vertex-deletion
algebra on the other vertices. Suppose Filt_A(B) is k-linearly and
exactly equivalent to the finite-length continuous right modules over
a local k-algebra Lambda, complete for its radical-adic topology,
with residue field k and finite-dimensional radical quotients. Suppose
also that Lambda is left noetherian and has finite left global dimension.

For every brick U with open A-orbit satisfying

    Hom_A(B,U)=Ext_A^1(B,U)=0,                              (1)

every composite

    K --q--> V --f--> U|_C                                (2)

is zero. If Hom_C(K,V) contains an epimorphism and V is nonzero, B
cannot be a canonical lower label of any bicompact torsion class.

No finite-dimensionality, commutativity, or polynomial identity is
assumed for Lambda. A dual statement applies to upper labels.

## The section space and its infinitesimal action

Write L=U|_C and define left E-modules by postcomposition:

    E=End_C(L), J=Hom_C(R,L),
    H=Hom_C(K,L), W=Hom_C(V,L).

Condition (1), applied to 0->K->P->B->0, identifies U_1 with H.
The first-arrow data of U give a section sigma of

    0 -> W -> J --pi--> H -> 0.                            (3)

Conversely every k-linear section supplies a module satisfying (1)
with this tail. These sections form an affine space of dimension
(dim H)(dim W). Two sections give isomorphic modules exactly when
they are in the same E^x-orbit. The stabilizer at a brick is k^x.
These source-vertex assertions are proved directly in the
[section-space note](2026-09-23-074148-upper-labels-as-sections-over-three-vertex-tails.md),
whose general argument does not use the particular localized relations.

An open A-orbit therefore gives

    dim E=1+(dim H)(dim W).

Consequently the linear map

    delta(a)=a_J sigma-sigma a_H : E -> Hom_k(H,W)          (4)

is surjective: its kernel is End_A(U)=k. For q:K->V let
i_q:W->H send f to f q. This is E-linear, and

    d_q(a)=delta(a)i_q : W -> W                            (5)

is a self-extension cocycle for the E-module W. In particular

    d_q(ab)=rho(a)d_q(b)+d_q(a)rho(b),

where rho is the action on W. The linear form

    lambda_q(a)=trace d_q(a)                               (6)

vanishes on idempotents and on inner cocycles, by the elementary
block calculation in the
[trace note](2026-09-23-081149-trace-obstructions-for-localized-upper-tails.md).

If i_q is nonzero, surjectivity of (4) makes (6) nonzero. Indeed,
the pairing Hom_k(H,W) x Hom_k(W,H)->k, (F,i)->trace(Fi),
is nondegenerate. It remains to prove lambda_q=0 for every q.

## A natural action over the complete algebra

Let Phi:fl Lambda -> Filt_A(B) be the exact equivalence, taking
the residue simple to B. The exact functor

    N |-> (Phi N)_1

is naturally isomorphic to the ordinary underlying-vector-space
functor. Here is a justification, including compatibility in the
completion. On modules over Lambda_n=Lambda/m^n, an exact k-linear
functor to finite vector spaces is tensoring with a finite projective
left Lambda_n-module: use its value on the right regular module and
a finite presentation of each input. That projective is free of rank
one, since Lambda_n is local and the functor takes its simple to k.
Restriction from n+1 to n identifies the corresponding tensor module
modulo m^n. Bases can be chosen compatibly, since units lift through
these nilpotent quotients. This gives the asserted natural isomorphism
on the union of the finite-length categories.

Fix this identification and write F(N)=(Phi N)|_C. There is a natural
exact sequence of A-modules

    0 -> F(N) -> Phi N -> S_1 tensor_k N -> 0.              (7)

Every Phi N has a B-filtration. Induction on this filtration and
(1) give Hom_A(Phi N,U)=Ext_A^1(Phi N,U)=0. The connecting map
for (7) is consequently a natural isomorphism

    Hom_C(F(N),L) -> Ext_A^1(S_1 tensor N,U)
                  = Hom_k(N,W_0),
    W_0=Ext_A^1(S_1,U).                                    (8)

At N=k it identifies W_0 with W. In particular (8) is exact as a
contravariant functor of N. No endomorphism of L is assumed to extend
to U: use (8) simply to transport the natural E-action on its left
side to its right side.

For a finite-dimensional algebra D, natural endomorphisms of the
contravariant functor N |-> Hom_k(N,k) on mod D form D. One may
dualize and evaluate the underlying-vector-space functor on D_D;
naturality with its left-multiplication endomorphisms determines
the transformation, and naturality with D->N determines it on N.
Thus, after choosing a basis of W, compatible evaluation on Lambda_n
in (8) gives an algebra homomorphism

    beta:E -> Mat_w(Lambda),     w=dim W.                  (9)

The constant coefficient of beta is rho. For w=0, conclusion (2)
is immediate, so assume w>0 from now on.

## Its linear coefficients are the section cocycles

The source hypothesis and dim B_1=1 give an identification

    Ext_A^1(B,B)=Hom_C(K,V).                               (10)

Indeed Hom(P,B)=k and its restriction to K is zero. For a chosen q
in (10), its extension N_q is the pushout of 0->K->P->B->0 along
K->V->B. Its tail is

    F(N_q)=(V direct-sum R)/{(-qz,z):z in K}.

Here N_q also denotes its corresponding length-two Lambda-module.
A map from this tail to L is a pair (f,g), with f in W, g in J,
and pi(g)=i_q(f). Writing

    g=sigma(i_q(f))+j(w'),

where j:W->J is the inclusion in (3), identifies the resulting
self-extension of the E-module W with the block action

    a |-> [[rho(a), d_q(a)], [0,rho(a)]].                  (11)

On the Lambda side the same length-two extension corresponds to a
linear functional eta_q:m/m^2->k. It is obtained by restricting the
regular two-dimensional module along

    Lambda -> k[epsilon]/(epsilon^2),
    c+z |-> c+epsilon eta_q(z mod m^2).

Specializing (9) along this homomorphism produces (11), up to a
change of the vector-space splitting of the extension. Such a change
adds an inner cocycle and leaves its trace unchanged. Therefore

    lambda_q(a)=eta_q((trace beta(a))_linear),              (12)

where the subscript means the class of the nonconstant part in m/m^2.
This verifies the needed first-order identification without treating
an arbitrary infinitesimal deformation as integrable. Integrability
here comes from the actual natural action (8) on all finite modules.

## Finite global dimension kills these traces

We use the following form of Lenzing's trace theorem: in a left
noetherian ring of finite left global dimension, every nilpotent
element lies in the additive commutator subgroup. It applies also
to matrix rings, by Morita invariance of the two hypotheses.
In particular, for any nilpotent matrix T over Lambda,

    trace(T) belongs to [Lambda,Lambda].                  (13)

The bracket denotes the k-linear span of additive commutators,
not a two-sided ideal. Matrix trace sends a matrix commutator to
this span. Every commutator in Lambda has zero linear part, since
Lambda/m=k. Thus (13) has zero image in m/m^2.

For nilpotent a in E, beta(a) is nilpotent, so (12)--(13) give
lambda_q(a)=0. The form lambda_q also vanishes on idempotents by
(5). Every element of the finite-dimensional algebra E is a sum
of a nilpotent and a linear combination of idempotents: apply the
primary decomposition to its minimal polynomial in k[a]. Hence
lambda_q is identically zero on E.

Comparison with the nondegenerate pairing after (6) forces i_q=0
for every q, proving (2).

If q:K->V is an epimorphism, precomposition i_q is injective. Thus
every open brick satisfying (1) has Hom_A(V,U)=0. But if B were a
lower label of a bicompact pair, V would be a nonzero object of its
torsion-free class. Indeed every map from any lower label to the
proper submodule V would, after inclusion in B, contradict either
Hom-orthogonality or End(B)=k. Some finite canonical upper label must receive
a nonzero map from V: otherwise Hom(V,-) would vanish on all of
their submodule-and-extension closure, including V itself. Every
such upper label is open and satisfies (1), by Claims 4 and 99.
This contradiction proves the canonical assertion.

## Application to both localized cubic encodings

For A^+ and A^±, the source is vertex 1, B_1=k, and V=rad B is
nonzero. The complete model of Filt_A(B) is the augmentation
completion Lambda of

    S=C<x,y>/(y^2 x+x y^2+3yxy+2x^3,
               x^2 y+y x^2+3xyx+2y^3).

The inverse relation formally eliminates v as y/(1-y), with or
without the second inverse relation. On nilpotent finite modules
this is a finite sum. Thus the equivalence and its source fibre are
the explicit ones in the localization note.

The checked input is a connected graded noetherian Sklyanin algebra
of global dimension three. Its degree completion has associated
graded ring S, so Lambda is left noetherian and has left global
dimension at most three. Noetherianity can also be seen directly:
lift finitely many generators of the initial ideal of any left
ideal, and successively remove leading terms; completeness makes
the coefficients converge and gives finite generation. The global
dimension comparison is the filtered-ring theorem checked below.

There is an epimorphism q_x:K->V taking the first positive generator
x_1 to the generator of V at vertex 2 and taking y_1,v_1 to zero.
The presentation in the section-space note verifies this map:
the inverse relation has no x_1 term, and every coefficient of x_1
in the cubic relations kills V. Its image generates V along the
identity e-arrows. The theorem excludes every lower completion of B.

For the opposite algebra reverse the vertices. The inverse relation
becomes (v-y)e-vy=0; formally and on nilpotent finite modules it has
the same unique solution v=y/(1-y). The cubic relations are invariant
under word reversal, and the same q_x is an epimorphism onto the
proper tail of the dual brick. The argument therefore also excludes
every upper completion of B.

## Checked literature inputs

1. H. Lenzing, *Nilpotente Elemente in Ringen von endlicher globaler
   Dimension*, Mathematische Zeitschrift 108 (1969), 313--324,
   [DOI 10.1007/BF01112536](https://doi.org/10.1007/BF01112536).
   Satz 5, printed page 322, applies to a nilpotent a whenever every
   left ideal Lambda a^n has a finite resolution by finitely generated
   projectives. The preceding paragraph explicitly gives left
   noetherian rings of finite left global dimension as sufficient.
   Matrix rings satisfy the same hypotheses. Sections 2 and 4 explain
   the trace extension and its additivity; filtering by powers of a
   proves the nilpotent assertion. The statement and hypotheses were
   checked against the image of page 322, not inferred from a citation.
   The preserved Benson original has SHA-256
   `20cf208d33364adb1705f4ac6f7f398003a424de64b98c6fe4b9a2382e7ba035`;
   the prepared derivative is
   `references/derived/text/lenzing-nilpotent-finite-global-dimension.txt`,
   source page 10, with its matching metadata file.
2. C. Nastasescu and F. Van Oystaeyen, *Graded and Filtered Rings and
   Modules*, Lecture Notes in Mathematics 758, Springer, 1979,
   Chapter I, Corollaries 7.8--7.10, printed page 30. Corollary 7.10
   assumes an exhaustive complete filtration and left-noetherian
   associated graded ring, and gives global dimension at most the
   graded global dimension of that ring. These hypotheses apply to
   the augmentation-adic filtration of Lambda; the nonzero graded
   pieces are indexed in the reversed direction under their ascending
   filtration convention. Reindexing does not change graded global
   dimension. The hypotheses and inequality were checked against the
   page image. The prepared derivative is
   `references/derived/text/nastasescu-vanoystaeyen-filtered-homological.ocr.txt`,
   source page 39, with its matching metadata file. The original is
   the Benson copy under `maths-papers/n/nastasescu-vanoystaeyen/`,
   with SHA-256
   `56144165566c85986ea690ba244eab9b19525b1b612a0214ac29d345b40eab37`.
3. The noetherian Sklyanin input and its finite-simple property have
   the exact sources and parameter verification in the
   [input note](2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md).
   Noetherianity is also explicit in Rogalski--Sierra--Stafford,
   [arXiv:1308.2216v2](https://arxiv.org/abs/1308.2216v2), source
   `arxiv-source.tex`, lines 560--573: the proposition applies to the
   central elliptic quotient specified for both cubic and quadratic
   Sklyanin algebras at lines 528--536. Global dimension three is
   the scope of De Laet's cubic section, source lines 408--421,
   checked in the input note.
   Only its ring properties and its augmentation category are used
   here; its earlier undecided-completion statement was historical.

## Canonical implications

Claim 130 records the general complete-algebra obstruction. It is
independent of the homogeneous prolongation hypothesis of Claim 115
and applies to the inhomogeneous localization encodings. The earlier
support, dimension, and endomorphism restrictions for these two
encodings are subsumed as completion exclusions. Their abstract
section model with an open orbit remains correct: it cannot arise
from the actual tail data, because it lacks the natural action (9)
over this regular completion.

There is no further search for partners of B to perform in either
localized encoding. A counterexample attack must change the label
or construction, or use a complete model outside these hypotheses.
This result is a construction closure, not a resolution of any of
the eight full campaign nodes. No new computation or data file is
used, and the goal remains active and unachieved.
