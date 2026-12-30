# Literature names for the higher module categories

Date: 2026-09-14T11:33:18+09:00
Agent: /root
Status: proved/literature for the stated definitions and their scopes;
the index conversion below follows directly from the transpose sequence.

The owner asks whether the symmetric construction has an established name
or an expression as an intersection of familiar subcategories. There are
exact literature matches for its module conditions. This note does not
attribute the categorical completion or extremal theorems to those sources.

## Noncommutative terminology

Tokuji Araya and Ryo Takahashi, *On reducing homological dimensions over
noetherian rings*, arXiv:2010.10765v1, considers left and right noetherian
rings and finitely generated right modules. Its definition is

    G_{m,n}(A) = {X : Ext_A^i(X,A)=0 for 1≤i≤m,
                      Ext_{Aᵒᵖ}^j(Tr X,A)=0 for 1≤j≤n}.

Its objects are called (m,n)-torsionfree modules. This is directly applicable
to arbitrary finite-dimensional algebras, with no Auslander or Gorenstein
assumption. Exact source:

- `references/items/arxiv/2010.10765v1/source/arxiv-source.tex`, lines
  102–105: name and definition; lines 183–199: scope, notation, intersection
  formula, and relation to ordinary torsionfreeness and total reflexivity.
- [Versioned public source](https://arxiv.org/abs/2010.10765v1).

For q≥0, the Auslander–Bridger evaluation sequence and dimension shifting
give

    TF_{q+2}(A) = {X∈ref A : Ext_{Aᵒᵖ}^{1,...,q}(X*,A)=0}.

Indeed Ext¹ and Ext² of Tr X are the kernel and cokernel of evaluation,
and Ext^{j+2}(Tr X,A)≅Ext^j(X*,A) for j≥1. Consequently

    Ψ_{p,q}(A) = G_{p,q+2}(A)
               = TF_{q+2}(A) ∩ {X : Ext_A^{1,...,p}(X,A)=0}.

In particular Φ=Ψ_{1,1}=G_{1,3}, the (1,3)-torsionfree category, and

    Φ(A)=TF₃(A) ∩ {X : Ext¹_A(X,A)=0}
        ={X∈TF₃(A) : X*∈TF₃(Aᵒᵖ)}.

For the last equality, X∈TF₃ is reflexive, its dual is reflexive, and
X**≅X. Thus the extra condition on X* is exactly Ext¹_A(X,A)=0.
The apparent asymmetry of the indices (1,3) comes from the two-degree
shift between the transpose and the algebra dual. This is not G_{3,3}.

Araya–Takahashi also gives a dual-exact finite-projective-complex
characterization, and proves stability when its projective terms are
replaced by G_{m,n} objects: source lines 204–220. This statement concerns
complexes of modules over a fixed ring; it is not itself the assertion
Ψ_{p,q}(Ψ_{p,q}(C))≃Ψ_{p,q}(C) about functor categories.

## Symmetric terminology in commutative algebra

Runar Ile, *Stably reflexive modules and a lemma of Knudsen*,
arXiv:1110.3909v3, defines an n-stably reflexive module M by reflexivity
and Ext_A^i(M,A)=Ext_A^i(M*,A)=0 for 0<i<n. Thus its n=2 condition
is exactly Φ in the commutative setting, and its general n condition
is Ψ_{n−1,n−1}. Exact source:

- `references/items/arxiv/1110.3909v3/source/arxiv-source.tex`, line 292:
  all rings are commutative; lines 412–422: definition, duality, and the
  all-degree relation to Gorenstein dimension zero.
- [Versioned public source](https://arxiv.org/abs/1110.3909v3).

The phrase “2-stably reflexive” is therefore an existing name with exactly
the symmetric formula. Applying that terminology to noncommutative algebras
would extend this source's convention; G_{1,3} or “(1,3)-torsionfree” has
an exact noncommutative source already.

The infinite intersection of Ψ_{t,t}(A), t≥0, is the category of totally
reflexive modules (equivalently, finite Gorenstein-projectives). Φ imposes
only the first positive degree on each dual side, not the all-degree
condition. Also, “torsionfree” here is Auslander–Bridger torsionfreeness,
not the assertion that the category is a torsionfree class of a torsion pair.

## Canonical implications

The finite-algebra categories Ψ_{p,q} are established G_{p,q+2} categories;
the symmetric choice Φ is G_{1,3}, and matches Ile's 2-stably reflexive
condition in his commutative scope. The literature status of the completion,
equivalence-class, and gap theorems remains separate. No novelty or absence
of novelty for those theorems follows from identifying their module classes.
