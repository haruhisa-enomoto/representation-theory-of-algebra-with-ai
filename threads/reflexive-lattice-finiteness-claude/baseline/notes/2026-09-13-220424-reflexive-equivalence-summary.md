# Reflexive equivalence: minimum algebras and finitely presented completion

Date: 2026-09-13T22:04:24+09:00
Agent: /root
Status: synthesis of the cited results; the classification and completion
theorems have status proved/agent, not proved/owner-checked.

This account assumes finite-dimensional module theory, projective and
injective resolutions, and modules over an additive category. The central
results are an explicit classification of finite-dimensional algebras with
equivalent reflexive categories and an idempotent reflexive completion of
Hom-finite additive categories. Exact attribution of the assembled
classification remains unresolved. The report adds no new theorem.

## Category-module conventions

Let k be any field. Categories C are essentially small, k-linear, additive,
Hom-finite and idempotent complete unless otherwise stated. Algebra modules
are finite-dimensional right modules. Endomorphism rings multiply by
composition; equivalences are k-linear.

We use the conventions of Enomoto, *Classifications of exact structures and
Cohen–Macaulay-finite algebras*, Section 2.1, arXiv:1705.02163v4:

- Mod C is the category of all right C-modules, that is, contravariant
  k-linear functors to vector spaces.
- P_X=C(−,X) and P^X=C(X,−) are the right and left representables.
- Hom_C(F,G) denotes morphisms of C-modules.
- mod C consists of finitely generated modules; mod₁ C consists of
  finitely presented modules, admitting P_X→P_Y→F→0.
- proj C consists of finitely generated projective C-modules. Yoneda
  identifies C with proj C under the idempotent-completeness assumption.

Define the left C-module

    F* = Hom_C(F,C),       F*(X)=Hom_C(F,P_X).

For a left module L, define L*=Hom_{Cᵒᵖ}(L,C), with
L*(X)=Hom_{Cᵒᵖ}(L,P^X). In particular P_X*=P^X. Reflexivity means
that the canonical evaluation δ_F:F→F** is an isomorphism.
The vector-space dual D=Hom_k(−,k) is a different operation.

The source is checked in the local versioned TeX at
`references/items/arxiv/1705.02163v4/source/arxiv-source.tex`, lines
519–524; [public version](https://arxiv.org/abs/1705.02163v4).
The notation mod C varies between the author's papers: *Classifying exact
categories via Wakamatsu tilting*, arXiv:1610.07589v3, lines 319–334,
uses resolutions with finitely generated projectives in every degree;
*Relations for Grothendieck groups and representation-finiteness*,
arXiv:1806.07650v1, lines 324–327, uses finitely presented modules.
Using mod₁ C here makes the required finiteness unambiguous.
Earlier proof notes in this thread use mod C for finitely presented
modules and F∨ for F*; their statements retain those local conventions.

## Equivalence of reflexive categories of finite algebras

For a finite-dimensional algebra A, write

    ref A = {M∈mod A : M→Hom_{Aᵒᵖ}(Hom_A(M,A),A) is invertible}.

No exact structure is part of the equivalence relation
ref A≃ref B. No extension-closure or Auslander condition is assumed.

The elementary operation is

    A ↝ End_A(A⊕X),       X∈ref A.

The functor Hom_A(A⊕X,−) induces an equivalence of reflexive categories.
Conversely, ref A≃ref B if and only if there exist X∈ref A and Y∈ref B
with

    End_A(A⊕X) ≅ End_B(B⊕Y).

Thus every equivalence has a common enlargement, and these operations
and their inverses generate exactly reflexive equivalence.

[Proof and literature derivation](2026-09-13-161838-reflexive-enlargements-and-common-endomorphism-algebras.md);
[checked relationship with Ma–Sauter and classical centralizer tests](2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md).

## The canonical minimum and all algebra realizations

Take A basic, choose primitive orthogonal idempotents e_i, put J=rad A,
and let S_i=e_iA/e_iJ and L_i=Ae_i/Je_i be the corresponding right
and left simples. Define

    K(A)={i : Extʲ_A(S_i,A)≠0 or Extʲ_{Aᵒᵖ}(L_i,A)≠0
              for some j∈{0,1}}.

Here Ext⁰ means Hom. For a sum e of the chosen idempotents,

    (−)e:ref A→ref(eAe) is an equivalence
        ⇔ e contains every vertex in K(A).

Consequently the single corner

    A_min=e_K A e_K,       e_K=Σ_{i∈K(A)}e_i,

is already minimal. It requires no iteration. Every sequence of proper
natural corner reductions preserving ref ends at this algebra, up to
isomorphism. For basic finite-dimensional A and B,

    ref A≃ref B ⇔ A_min≅B_min.

In particular, a basic algebra is minimal precisely when every vertex
is detected by at least one of these four Hom/Ext¹ groups. The minimum
is the unique Morita class having the least number of simple modules.

If B₀ is this minimum, every finite-dimensional algebra in the class is
of the form End_{B₀}(B₀⊕X), X∈ref B₀. This describes all realizations,
though different X can give isomorphic or Morita-equivalent algebras.
For basic reflexive generators, isomorphism of their endomorphism
algebras is precisely equivalence under an automorphism twist of B₀.
Moreover the group of k-linear autoequivalences of ref B₀, up to
natural isomorphism, is Out_k(B₀).

[Minimum theorem](2026-09-13-174422-minimal-reflexive-representative.md);
[homological description](2026-09-13-180112-homological-characterization-of-minimal-algebras.md);
[symmetries and orbits](2026-09-13-194110-symmetries-realizations-and-next-questions.md).

Two small illustrations are useful. The dual numbers k[ε]/(ε²) have
exactly two Morita classes of reflexively equivalent algebras: the dual
numbers and their five-dimensional Auslander algebra. In contrast,
hereditary finite-dimensional algebras and k(1→2→3)/J² are ref-rigid:
reflexive equivalence forces Morita equivalence.

## Finitely presented reflexive completion

For a category C as above, define

    ref_fp C={F∈mod₁ C : F*∈mod₁(Cᵒᵖ), δ_F:F→F** is invertible}.

Both finite-presentation conditions are part of the definition. The
completion theorem states that ref_fp C is again essentially small,
Hom-finite, additive and idempotent complete, and that Yoneda gives

    C ↪ ref_fp C,
    ref_fp C ≃ ref_fp(ref_fp C).

The second equivalence is the Yoneda embedding of ref_fp C. Equivalently,
every two-sided finitely presented reflexive module over ref_fp C is
representable. For finite-dimensional A,

    ref_fp(proj A) ≃ ref A.

This places finite algebras and Hom-finite categories in the same theory.
If equivalence is defined by ref_fp C≃ref_fp C', their common completion
is itself a representative, and each C embeds into it through Yoneda
and the chosen equivalence. This is the precise sense in which it is a
canonical largest representative. For classes containing a finite algebra,
the minimum theorem supplies a canonical smallest finite algebra, viewed
as its projective category. A smallest category for every general class
has not been established.

The mechanism preserving Hom-finiteness is short: an epimorphism P_X→F
gives Hom_C(F,G)↪G(X), which is finite-dimensional. Idempotence follows
by restricting finite presentations on E=ref_fp C to C: representables
of E restrict to finitely presented C-modules, and their duals do so too.
A reflexive module on E then becomes represented by its restriction.

[Full completion proof](2026-09-13-213135-finitely-presented-completion-and-duality-analogies.md).
This result needs no weak kernels, weak cokernels, dualizing property,
or finite injective-support assumption. It does not yet assert a
reflector or functoriality on arbitrary k-linear functors.

The alternative ref_lf C requires F and F* to have finite-dimensional
values, without finite presentation. It can have infinite-dimensional
Hom spaces. Its iteration theory differs: the double construction is a
Hom-finite idempotent enlargement, whereas the single construction can
participate in a strict two-cycle. The inclusion ref_fp C⊆ref_lf C can
be strict. These facts concern different definitions and do not obstruct
the one-step idempotence of ref_fp.

## Intrinsic structure and finite-dimensional realization

The necessary intrinsic completeness condition is now concise:

    C≃ref A ⇒ ref_fp C=proj C.

It is sufficient when C has only finitely many indecomposable objects.
It is not sufficient in general: finite-dimensional nilpotent
k[t]-modules give a complete category with no finite-dimensional algebra
realization of the required kind.

There is a full recognition theorem using the locally finite convention.
For an indecomposable U∈C, the standard injectives are D P^U in Mod C
and D P_U in Mod(Cᵒᵖ). Define finite injective support as follows:
the first two terms in the minimal injective resolutions of every P_X
and every P^X are finite sums of these standard injectives, and only
finitely many labels U occur across all X and both sides. Then

    C≃ref A for a finite-dimensional A
        ⇔ finite injective support and ref_lf C=proj C.

The occurring labels form a canonical finite set Σ, and the minimum
algebra is End_C(⊕_{U∈Σ}U).

For a dualizing k-variety C, there is a cleaner finitely presented version.
Let S_U and S^U be the simple tops of P_U and P^U, respectively, and set

    Σ(C)={U : Extʲ_C(S_U,P_X)≠0 or Extʲ_{Cᵒᵖ}(S^U,P^X)≠0
                for some X and j∈{0,1}}.

Then C is ref A for a finite-dimensional A if and only if
ref_fp C=proj C and Σ(C) is finite. Again End_C(⊕Σ(C)) is its minimum
algebra, where ⊕Σ(C) means one representative of each label.
For arbitrary Hom-finite C, replacing ref_lf by ref_fp in the general
recognition theorem is still an unresolved step. It is justified when
C has both weak kernels and weak cokernels.

[General recognition](2026-09-13-203841-finite-injective-support-and-realization.md);
[dualizing recognition](2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md).

The weak properties cannot be assumed for all ref A. For
R=k[x,y,z]/(x²,y²,yz,z²), ref R is an extension-closed Frobenius category
but lacks both weak kernels and weak cokernels. Thus mod₁(ref R) and its
opposite-side counterpart are not abelian. More generally, ref A is a
dualizing k-variety exactly when it is functorially finite in mod A.

[Six-dimensional example](2026-09-13-202907-reflexive-category-without-weak-kernels.md).

## Rigidity, exact structures, and higher variants

For basic finite-dimensional A, the established rigidity criterion is

    A is ref-rigid ⇔ ref A=proj A and K(A) is the full vertex set.

This separates projectivity of all reflexive modules from minimality.
The criterion includes quasi-tilted algebras. A more structural general
classification of algebras with ref A=proj A remains open in this work;
the Auslander–Bridger Ext-vanishing reformulation alone does not settle it.

Ambient extension-closure of ref A is not invariant under additive
reflexive equivalence. By contrast, its maximum exact structure is
intrinsic. These exact structures can differ substantially even when
ref A=proj A. Hanihara's checked theorem identifies quasi-abelianity of
ref A with the two-sided (2,2)-condition. The unrestricted equivalence
and completion results above do not require this condition.

[Rigidity](2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md);
[extension-closure tests](2026-09-13-170407-ext-tests-and-extension-closure.md);
[intrinsic exact structures and Hanihara](2026-09-13-172352-intrinsic-exact-structure.md).

Higher torsionfree categories give a different refinement. Here n-torsionfree
means Extⁱ_{Aᵒᵖ}(Tr M,A)=0 for 1≤i≤n, with Tr the transpose from a
finite projective presentation. Torsionless (1-torsionfree) categories
already determine the Morita class. For n≥2, equivalence of the
n-torsionfree categories implies reflexive equivalence. However, retaining
degrees 0,1,2 in the simple-module criterion does not characterize
3-torsionfree equivalence; explicit obstructions are recorded. The
right-only degree-0,1 test describes arbitrary generator enlargements,
but an independent canonical category realizing that operation relation
has not been found.

[Higher transport and torsionless reconstruction](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md);
[degree-truncation obstructions](2026-09-13-185347-obstructions-to-categorical-degree-generalizations.md);
[one-sided version](2026-09-13-192007-one-sided-degree-conditions.md).

## Questions left by the finitely presented theory

1. Can finite-dimensional realizability be characterized using ref_fp
   completeness and intrinsic homological finiteness alone, without weak
   kernels, weak cokernels, or locally finite completeness?
2. Which equivalence classes of general Hom-finite categories admit a
   least representative? Is there an analogue of the finite-algebra
   degree-0,1 construction when infinitely many indecomposables occur?
3. Which functors extend canonically to ref_fp completions, and on that
   class of functors does the completion satisfy a universal property?
4. If F is finitely presented and reflexive, must F* be finitely
   presented? The example constructed so far has F finitely presented
   and F* not even finitely generated, but that F is not reflexive.

For the last distinction, the established unrestricted criterion is:
every finitely presented right C-module has finitely presented dual if
and only if C has weak cokernels. It does not by itself decide the
question restricted to reflexive F.
[Example and criterion](2026-09-13-215616-finitely-presented-functor-with-nonfinite-conjugate.md).

These are remaining questions, not conclusions or newly activated campaigns.
