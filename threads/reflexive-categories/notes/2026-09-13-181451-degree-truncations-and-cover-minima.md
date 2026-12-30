# Degree truncations, two-sided covers, and their minima

Date: 2026-09-13T18:14:51+09:00
Agent: /root
Status: proved/agent, except the explicitly identified literature definition

## Scope and notation

The owner asks whether retaining just degree 0, or degrees 0,1,2, in the
minimal-reflexive-algebra criterion describes minima for other equivalences.
There is an affirmative answer for explicit algebra operations. The naive
interpretations using equivalence of torsionless or 3-torsionfree categories
fail. No claim is made that the new operation equivalences have already been
characterized by equivalence of an intrinsic category.

Work with nonzero basic finite-dimensional k-algebras, over any field. Modules
are right modules; path products below are concatenated from left to right.
Let S_i and L_i be corresponding right and left simples. For r=0,1,2 put

K_r(A)={i : Ext^j_A(S_i,A) or Ext^j_{Aᵒᵖ}(L_i,A) is nonzero
             for some 0≤j≤r}.

For e a sum of primitive idempotents, call A→eAe an r-reduction when
K_r(A) is contained in the retained vertices. These are provisional labels.
The r=1 notion is exactly the previously established reflexive corner
equivalence. All three K_r are nonempty because the regular module has a
nonzero socle.

For B=eAe, write F=(−)e, R=Hom_B(Ae,−), and write the action maps as

λ:A→End_B(Ae),    ρ:Aᵒᵖ→End_{Bᵒᵖ}(eA).

## What the degree conditions mean

The following are equivalent descriptions of the three levels:

| r | Conditions on λ,ρ and the corner modules |
|---|---|
| 0 | λ and ρ are injective |
| 1 | λ and ρ are isomorphisms |
| 2 | λ and ρ are isomorphisms, Ext¹_B(Ae,Ae)=0, and Ext¹_{Bᵒᵖ}(eA,eA)=0 |

Consequently r=0 means restriction is faithful on projectives on both
sides; r=1 means it is fully faithful there; r=2 means it induces
isomorphisms on Hom and Ext¹ between projectives on both sides. The Ext¹
groups over A between projectives are zero, but their restricted images
need not be projective over B.

Here is a direct proof of the degree-2 addition. It also checks the shift
in indices, which is essential.

Let T={Y:Ye=0}. Vanishing against its simples through a specified degree
is equivalent to vanishing against all its objects through that degree,
by induction on composition length. From the
[localization lemma](2026-09-13-174422-minimal-reflexive-representative.md#one-sided-localization-lemma),
the unit η_N:N→R(FN) has kernel and cokernel in T, and is an isomorphism
exactly when Hom_A(T,N)=Ext¹_A(T,N)=0. Its kernel is the largest
T-submodule of N. At N=A this gives the degree-0 injectivity assertion
and the degree-0,1 isomorphism assertion for λ.

Assume λ is an isomorphism. Take 0→A→I→C→0 with I the injective
envelope. The socle of I contains only retained simples. Each indecomposable
summand I_i=D(Ae_i) has i retained, hence I_i e=D(eAe_i) is injective
over B and R(I_i e)=I_i. Therefore FI is injective and η_I is an
isomorphism. Moreover Hom_A(T,C)=0, by the long exact sequence and
Hom_A(T,I)=Ext¹_A(T,A)=0. Apply F and then the derived functors of R:

0→A→I→R(FC)→Ext¹_B(Ae,Ae)→0.

The induced map C→R(FC) is η_C. Its kernel is zero, and thus

coker η_C ≅ Ext¹_B(Ae,Ae).

Consequently Ext¹_B(Ae,Ae)=0 iff C is T-closed, iff
Ext¹_A(T,C)=0, iff Ext²_A(T,A)=0. Apply the same argument to Aᵒᵖ
to prove the other half of the table. The preceding localization result
identifies the two isomorphisms with reflexivity of Ae and the canonical
dual identification (Ae)*=eA; no extension-closure assumption is needed.

## Concrete inverse operations in degree 2

For M a reflexive right B-module containing B as a direct summand, put
Γ=End_B(M), and let e correspond to the B summand. Then

Γe=M,    eΓ=M*=Hom_B(M,B),    eΓe=B.

The enlargement lemma and the table show that Γ→B is a 2-reduction
exactly when

Ext¹_B(M,M)=0=Ext¹_{Bᵒᵖ}(M*,M*).

Conversely every 2-reduction arises this way, since λ identifies A with
End_B(Ae). Thus its inverse operations have a description that does not
refer to simple-module tests: adjoin a reflexive generator that, together
with its algebra dual, has no self-extensions.

It is not enough to require only Ext¹_B(M,M)=0 in arbitrary algebras.
No redundancy of the opposite-side condition is asserted here.

## Unique minima for the operation equivalences

Fix r∈{0,1,2}. Define ≈_r on basic algebras by finite zigzags of
r-reductions and algebra isomorphisms. For arbitrary algebras first pass
to a basic Morita representative. This definition is through explicit
operations, not through the category whose classification is sought.

**Theorem.** Every ≈_r class has a unique terminal basic algebra, up to
k-algebra isomorphism. It has the least number of simples in the class.
An algebra A is terminal iff K_r(A) is the entire vertex set.
A finite algorithm computes the terminal algebra: repeatedly replace A by
e_{K_r(A)}Ae_{K_r(A)} until the retained set is all vertices.
Two algebras are ≈_r-equivalent iff their resulting algebras are isomorphic.

The uniqueness assertion is substantive: arbitrary deletion systems need
not have unique minima. Its proof here uses a diamond property.

First establish a factoring property. Suppose A→fAf is an r-reduction,
and f≤e≤1 are sums of the same primitive idempotents. Then
eAe→fAf is an r-reduction. For r=0, if x∈eAe annihilates eAf,
then xAf=xeAf=0, so x=0 by injectivity of λ for A→fAf.
The other action is dealt with in the same way. For r=1, restrict the
two double-centralizer isomorphisms to their e corners. Explicitly,

e End_{fAf}(Af)e = End_{fAf}(eAf).

For r=2 also use that eAf is a direct summand of Af, and fAe a
direct summand of fA: their self-Ext¹ groups vanish as summands of the
corresponding self-Ext¹ groups for Af and fA.

Now suppose A admits two reductions to eAe and fAf. In a fixed
primitive decomposition let g be their vertex intersection. Both sets
contain K_r(A), so A→gAg passes. The factoring property gives
eAe→gAg and fAf→gAg. This proves the diamond. Different primitive
decompositions cause no problem: in a basic algebra, idempotents selecting
the same projective isomorphism classes are conjugate, which gives the
corresponding corner isomorphisms.

Proper reductions strictly decrease the number of simples. Induction on
that number, using the diamond, proves that all terminal reductions of
one algebra are isomorphic. Each edge of a zigzag therefore has the same
terminal algebra on both ends. Conversely equal terminal algebras supply
a zigzag. Terminality is exactly K_r(A)=all vertices, because a missing
vertex can be deleted. Every other algebra reduces to the terminal one,
which proves the least-number assertion and its uniqueness.

This proof deliberately uses repeated reductions; it does not assert that
a single K_r cut is terminal for r=0 or r=2. The earlier, stronger
one-step theorem remains available for r=1. Nor does this proof identify
≈_0 or ≈_2 with equivalence of a naturally assigned module category.

## Degree 0 does not give torsionless equivalence

Under the two degree-0 conditions, Ae is torsionless over B: if p∈Ae
is nonzero, faithfulness of the right action on eA gives x∈eA with
xp≠0 in B. A finite k-basis of eA gives an embedding Ae→B^m by
these multiplication maps. Hence F sends torsionless A-modules to
torsionless B-modules. It is faithful there, since a morphism killed by
F has image in T inside a torsionless module, and Hom_A(T,A)=0.
It is dense there: for Z⊆B^m⊆A^m, take the torsionless A-submodule
ZA; then (ZA)e=Z. Fullness nevertheless fails in general.

For A=k(1→2→3), the right socle detects only vertex 3 and the left
socle only vertex 1. Thus K_0(A)={1,3}. The resulting corner is
B=k(1→3), using the original length-two path as its arrow. These are
hereditary, so their torsionless categories are their projective categories,
with three and two indecomposables respectively. They are not equivalent.
The same observation shows ≈_0 is strictly coarser than reflexive equivalence.

## Degree 2 does not give 3-torsionfree equivalence

Here is a symbolic example, valid over every field; no software computation
is used. Let A have arrows

1 --a→ 2 --b→ 3 --c→ 1,

with relations ab=ca=0. Its basis is e₁,e₂,e₃,a,b,c,bc. The right
indecomposable projectives Q_i=e_iA have composition series

Q₁=[S₁/S₂],    Q₂=[S₂/S₃/S₁],    Q₃=[S₃/S₁].

Take e=e₁+e₂. Then B=eAe is the radical-square-zero oriented
two-cycle, of dimension four. In particular it is self-injective.

The omitted simple S₃ has projective resolution

0→Q₃ --b→ Q₂ --a→ Q₁ --c→ Q₃→S₃→0,

where each map denotes left multiplication by its path. Applying
Hom_A(−,A) gives

Ae₃ --(−)c→ Ae₁ --(−)a→ Ae₂ --(−)b→ Ae₃.

The images, in order, are span(c,bc), span(a), span(b).
The first map is injective and the next two kernels are the preceding
images. Thus Ext^j_A(S₃,A)=0 for j=0,1,2, whereas Ext³_A(S₃,A)=L₃.
The algebra has an anti-automorphism interchanging vertices 1,2,
interchanging b,c, and fixing a and vertex 3. The same vanishing holds
for L₃ on the left. Vertices 1 and 2 occur in the right socle, so
K_2(A)={1,2}, and A→B is a 2-reduction.

For completeness, check the 3-torsionfree categories explicitly. Recall
that X is 3-torsionfree if Ext^i_{Aᵒᵖ}(Tr X,A)=0 for i=1,2,3.
The transpose sequence gives the equivalent condition

X is reflexive and Ext¹_{Aᵒᵖ}(X*,A)=0.

Indeed the first two transpose Ext groups are the evaluation kernel and
cokernel, while the third is Ext¹(X*,A) by dimension shifting in
0→X*→P₀*→P₁*→Tr X→0.

Since A is Nakayama, its seven indecomposables are the three projectives,
three simples, and U=[S₂/S₃]. S₃ has zero dual; U is not torsionless
because its socle S₃ does not occur in soc A. Also
S₁*=span(c,bc)≅Ae₃, so S₁**≅Q₃ and S₁ is not reflexive.
On the other hand S₂*=ka≅L₁, and Hom_{Aᵒᵖ}(L₁,A)=ka≅S₂;
evaluation is nonzero and hence an isomorphism. Therefore

ref A=add(Q₁⊕Q₂⊕Q₃⊕S₂).

The left projective resolution 0→Ae₃ --(−)c→ Ae₁→L₁→0
shows Ext¹_{Aᵒᵖ}(L₁,A)=e₃A/kc≠0. Consequently S₂ is not
3-torsionfree and the 3-torsionfree A-modules are exactly proj A,
with three indecomposables. Over the self-injective B, every module is
3-torsionfree, and mod B has four indecomposables. These additive
categories are not equivalent despite the passing degree-0,1,2 corner.

## The degree-2 relation is strictly finer than reflexive equivalence

Put R=k[ε]/(ε²), S=R/(ε), and C=End_R(R⊕S). Earlier results show
that ref C≃ref R, and that the only proper reflexive corner of C is R.
But Ext¹_R(R⊕S,R⊕S) contains Ext¹_R(S,S)=k. The sole possible
proper 2-reduction of C therefore fails. Both C and the local algebra R
are terminal for ≈_2, so the uniqueness theorem shows C not≈_2 R.
Thus ≈_2 is strictly finer than reflexive equivalence, even though the
seven-dimensional example shows it is still weaker than Morita equivalence.

## Literature identification and attribution boundary

Tiago Cruz, *On Noetherian algebras, Schur functors and Hemmer–Nakano
dimensions*, Representation Theory 28 (2024), 189–274,
arXiv:2208.00291v2, defines i-covers as Schur functors inducing Ext^j
isomorphisms on projectives for 0≤j≤i. Exact source:
`references/items/arxiv/2208.00291v2/source/document.tex`, lines 737–751;
the general resolving-subcategory formulation is at the same locator.
Public source: https://arxiv.org/abs/2208.00291v2.

After changing the source's left-module convention to the right-module
convention here, the r=1 maps are two-sided 0-covers, and the r=2 maps
are two-sided 1-covers. This identification of terminology is checked
against the definition. Rouquier's i-faithful highest-weight covers use
standard-filtered modules, as Cruz explains immediately afterwards;
that stronger choice of subcategory is not being imposed here.
Cruz's (-1)-subcategory-cover definition additionally assumes the map is
already a cover, so it must not be used as a name for our r=0 condition.

The degree-2 simple criterion, the normal-form theorem for zigzags, and
the counterexamples above are recorded with their direct agent proofs.
They are not attributed to Cruz, and no novelty or folklore determination
has been made for the normal-form theorem. The equivalence of covers in
Cruz's source, lines 1089–1101, is a different notion involving Morita
equivalences of the source and target; it is not the zigzag relation here.

## Canonical implications

The simple-degree hierarchy has an operation-theoretic minimum at each
of the three levels considered. Degree 0 gives faithful corner actions,
and degree 2 gives two-sided 1-covers or, inversely, reflexive enlargements
with vanishing self-Ext¹ on both sides. Their minima satisfy precisely
the corresponding simple detection conditions. Equivalence of torsionless
or 3-torsionfree categories is not the interpretation of these two levels.
Finding an independently defined intrinsic categorical interpretation
remains a further question, rather than a proved consequence of the
degree tests.
