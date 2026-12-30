# Categorical minimality: corrected target and a direct obstruction

Date: 2026-09-13T18:37:14+09:00
Agent: /root
Status: scope correction; mathematical counterexample proved/agent

## The owner's intended question

The owner clarified that the desired generalization starts with a naturally
attached category C_r(A), defines A∼B by C_r(A)≃C_r(B), and asks whether
minimal representatives are exactly the algebras satisfying K_r(A)=all
vertices. Here K_r detects Ext in degrees 0 through r of right or left
simples into the regular module. The established r=1 example is C_1(A)=ref A.

The corner operations and their unique normal forms in the
[preceding note](2026-09-13-181451-degree-truncations-and-cover-minima.md)
do not answer this question. They remain true operation-theoretic results.
No natural categorical interpretation has been established for r=0 or r=2.
The owner's clarified target remains open in this investigation; this is not
a literature claim that no such interpretation is known.

There is also a logical distinction between two possible counterexamples:
failure of a prescribed corner to preserve a category does not by itself
refute the proposed characterization of minimal algebras for that category.
For the 3-torsionfree candidate, the following stronger example refutes the
minimality characterization itself.

## K_2 sincerity does not characterize minimal 3-torsionfree realizations

Let R=k[ε]/(ε²), let S=R/(ε), and let C=End_R(R⊕S), with multiplication
by composition. All assertions hold over every field. Write TF_3 for the
additive category of modules X satisfying Ext^i(Tr X,A)=0 on the opposite
side for i=1,2,3.

R is self-injective on both sides, so TF_3(R)=mod R=add(R⊕S).
The functor Hom_R(R⊕S,−) gives an equivalence mod R≃proj C.
We check below that gl.dim C=2. Every reflexive module is a second
syzygy, so every reflexive C-module is projective. Since 3-torsionfree
implies reflexive, it follows that TF_3(C)=proj C. Consequently

TF_3(C)≃TF_3(R).

But C has two simples and R has one. Thus C is not minimal among
algebras with the same additive 3-torsionfree category.

Nevertheless K_2(C) is the entire vertex set, as follows directly from
the presentation. Take vertices 1=R and 2=S, arrows a:1→2 and b:2→1,
and relation ba=0; products are concatenated left to right. Then
C has basis e₁,e₂,a,b,ab. Its right projectives are

Q₁=[T₁/T₂/T₁],    Q₂=[T₂/T₁].

The right simples have projective resolutions

0→Q₂ --a→ Q₁→T₁→0,
0→Q₂ --a→ Q₁ --b→ Q₂→T₂→0.

Here a and b denote left multiplication. This proves gl.dim C≤2.
Applying Hom_C(−,C) to the second resolution gives

Ce₂ --(−)b→ Ce₁ --(−)a→ Ce₂.

The first map is injective with image span(b,ab). That is the kernel
of the second map, whose image is ka. Thus

Hom_C(T₂,C)=Ext¹_C(T₂,C)=0,
Ext²_C(T₂,C)=Ce₂/ka≠0.

Also Hom_C(T₁,C)≠0 since T₁ occurs in soc C. Both vertices are
therefore in K_2(C), even using only right simples. This proves the
counterexample without relying on the new operation-minimum theorem.

The same pair rules out the literal analogous minimality criterion
K_r(A)=all vertices for equivalence of (r+1)-torsionfree categories for
every r≥2: K_r(C) remains all vertices, all higher torsionfree modules
over C are projective, and all modules over R are higher torsionfree.

No software computation or literature discovery was used. The module
equivalence and the second-syzygy fact are already established in the thread;
the explicit resolutions above supply the additional homological checks.

## Canonical implications

Correct the ledger's description of the corner-operation result as answering
the degree-truncation question. It does not answer the clarified categorical
question. The 3-torsionfree candidate, and its higher analogues just stated,
fail at the level of the minimum characterization itself. The search for
another natural category remains unresolved. The degree-zero torsionless
corner counterexample alone does not settle the corresponding minimum
characterization and must not be presented as doing so.
