# A cotilting model for the finite-boundary intersection

Date: 2026-10-25T14:30:28+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The intersection in Claim 152 has a finite algebra model that preserves
Hom spaces and bricks. Its image is a cotilting torsion-free class, rather
than the entire module category. This improves the description of the
remaining problem in every rank. It does not establish a smaller-rank
reduction or transfer finite-size uniqueness to the new algebra.

## 1. The general construction

Let A be a basic finite-dimensional algebra over any field, with n simple
classes. Use finite left modules. Let T_0 subset T_1 be functorially finite
torsion classes, with partners F_i=T_i^perp, torsion radicals t_i and
torsion-free quotients f_i. Suppose

    H = T_1 intersect F_0

is nonzero. Equip H with the exact structure inherited from mod A. Take
the basic Ext-progenerator T of T_1 and the basic Ext-injective cogenerator
U of F_0, and put

    P=f_0(T),        G=t_1(U),        Gamma=End_A(P)^op.

Then the following statements hold.

1. P is a finite Ext-progenerator of H, and G is a finite Ext-injective
   cogenerator. In particular, every X in H occurs in exact sequences

       0 -> X' -> P_X -> X -> 0,
       0 -> X -> G_X -> X'' -> 0,

   with X',X'' in H, P_X in add P and G_X in add G.
2. The functor F=Hom_A(P,-) is fully faithful and gives an exact
   equivalence from H to a full subcategory C of mod Gamma. This
   subcategory is closed under submodules and extensions and contains
   every projective Gamma-module.
3. For N=F(G), one has C=Sub_Gamma(N). The module N is a classical
   cotilting Gamma-module of injective dimension at most one. Thus C is
   functorially finite. Bricks, semibricks, Hom spaces and short exact
   sequences are preserved and reflected by H -> C.
4. The map End_A(T) -> End_A(P) is surjective. Consequently Gamma has
   at most n simple classes. The numbers of indecomposable summands of
   the basic modules P and G both equal the number r of those classes.
5. The evaluation map P tensor_Gamma F(X) -> X is an isomorphism for
   every X in H. The right Gamma-module P has projective dimension at
   most one. This is a statement about the right Gamma-action; no bound
   on pd_A P is asserted.

Items 1 and the underlying intersection construction are standard relative
homological algebra: Kalck's proposition and Enomoto--Sakai's discussion
are identified in Section 5. We give the arguments, including the exact
image, to make the required transport explicit.

### Relative projectives and injectives

Functorial finiteness gives T_1=Fac T and F_0=Sub U, with the indicated
Ext-progenerator and Ext-injective cogenerator. One way to see the
strong generation assertion is to work over A/ann(T_1), where T is a
classical tilting module. A right add T-approximation of an object of
T_1 is epic, and its kernel is in T_1 by the tilting Ext criterion.
The dual argument applies to U.

The exact sequence

    0 -> t_0(T) -> T -> P -> 0

has Hom_A(t_0(T),X)=0 and Ext^1_A(T,X)=0 for X in H. The long exact
sequence gives Ext^1_A(P,X)=0. Given

    0 -> K -> T_X -> X -> 0

with K in T_1 and T_X in add T, the map to X kills t_0(T_X). The
induced epimorphism f_0(T_X) -> X has kernel K/t_0(T_X). That kernel
is in T_1 by quotient closure and in F_0 by submodule closure. This
proves the assertion about P.

Dually, Ext^1_A(X,G)=0 for X in H. An admissible embedding X -> U_X
in F_0 factors through t_1(U_X). Its cokernel is a quotient of an
object of T_1 and a submodule of the original cokernel in F_0, so is
in H. This proves the assertion about G.

### Fullness and the exact image

The functor F is exact on H. Resolving X in H twice by add P supplies
a presentation P_1 -> P_0 -> X -> 0 which becomes a projective
presentation over Gamma. A map F(X) -> F(Y) lifts to F(P_0) and hence
to a map P_0 -> Y. It vanishes on the image of P_1 and therefore
factors through X. This proves fullness. Faithfulness follows from
the epimorphism P_0 -> X.

The image C is extension-closed. Indeed, choose an admissible projective
presentation 0 -> K -> P_0 -> Y -> 0 in H. An extension of F(Y) by
F(X) is represented by a map F(K) -> F(X). Fullness gives a map K -> X,
and its pushout in mod A gives an extension with all terms in H. Applying
F recovers the prescribed extension. This also proves that the equivalence
reflects the inherited short exact sequences.

Submodule closure needs the nesting T_0 subset T_1. Let L be a
Gamma-submodule of F(X), and choose a surjection from a finite free
Gamma-module onto L. The composite into F(X) is F(u) for a map
u:P^a -> X. Set

    K=ker_A u,       K_1=t_1(K),       Q=P^a/K_1.

The object K_1 is in H. Also Q is in T_1 and fits into

    0 -> K/K_1 -> Q -> im_A u -> 0.

Here K/K_1 belongs to F_1 subset F_0, and im_A u belongs to H because
H is image-closed. Hence Q belongs to H. Applying F to
0 -> K_1 -> P^a -> Q -> 0 gives a surjection F(P^a) -> F(Q).
Moreover Hom_A(P,K/K_1)=0, since P is in T_1. Thus the induced map
F(Q) -> F(X) is monic, with image exactly L. It follows that L is
in C.

Notice that Q need not equal im_A u. The map Q -> im_A u can have a
nonzero kernel in F_1. This is how the construction accommodates the
D4 map whose ambient kernel lies outside H.

Since F(P)=Gamma, C contains all projectives. The relative injective
embeddings into sums of G show C subset Sub N; the reverse inclusion
follows from submodule closure. Thus C=Sub N.

### Why N is cotilting

The exact equivalence identifies add N with the Ext-injective objects
of C, and C has enough of them. For any Gamma-module M, its first
syzygy belongs to C because it is a submodule of a projective. Therefore

    Ext^2_Gamma(M,N)=Ext^1_Gamma(Omega M,N)=0.

Thus id_Gamma N<=1, and Ext^1_Gamma(N,N)=0.

For completeness, the remaining cotilting axiom follows by a pushout.
Take 0 -> K -> Q -> D Gamma -> 0 with Q projective. Since K is in C,
there is an exact sequence 0 -> K -> N_1 -> C_1 -> 0 with N_1 in
add N and C_1 in C. Its pushout gives

    0 -> N_1 -> Z -> D Gamma -> 0,
    0 -> Q -> Z -> C_1 -> 0.

The second sequence puts Z in C. The first shows Ext^1_Gamma(C,Z)=0
for every C in C, so Z belongs to add N. This is the required
cotilting resolution of D Gamma. Since Gamma belongs to Sub N, N is
faithful as well.

### Size of Gamma and the inverse functor

Because t_0(T) belongs to T_1, Ext^1_A(T,t_0(T))=0. Every map T -> P
therefore lifts to an endomorphism of T. An endomorphism of P, composed
with T -> P, gives such a map, proving surjectivity of

    End_A(T) -> End_A(P).

The kernel consists exactly of the maps with image in t_0(T). Since
T is basic and has at most n summands, the quotient is basic with at
most n simple classes. Nonzero images of its primitive idempotents
remain primitive and inequivalent; thus P=f_0(T) is basic. The dual
surjection End_A(U) -> End_A(G) gives the same assertion for G.
Classical cotilting modules have one indecomposable summand per simple
class, so |G|=|N|=r=|P|.

The projective presentation used for fullness also proves that evaluation
P tensor_Gamma F(X) -> X is an isomorphism. If
0 -> X' -> P_X -> X -> 0 is an admissible projective presentation in H,
applying F and then tensoring with P shows

    Tor_1^Gamma(P,F(X))=0:

its injection into P tensor F(X') identifies with a subspace of the
kernel of X' -> P_X, which is zero. Every first Gamma-syzygy is in C,
so dimension shifting gives Tor_2^Gamma(P,M)=0 for every finite M.
Over a finite-dimensional algebra this proves pd(P_Gamma)<=1.

## 2. Application to a minimal counterexample

Under Claim 152, take T_0=T(DA) and T_1={}^perp A. Then H contains
all but finitely many bricks. In particular, it contains a faithful
brick B. Since B is a quotient of a sum of P and a submodule of a
sum of G, both P and G are faithful A-modules. The algebra Gamma is
brick-infinite, because its subcategory C already has infinitely many
bricks.

For a minimal counterexample to finite-size uniqueness over C, Claim 58
provides the hypotheses of Claim 152. The construction therefore gives
a brick-infinite cotilting class C over an algebra with r<=n simples.
Every semibrick in C has at most n-1 members: otherwise the equivalence
would give a nonstandard n-element semibrick in H. The ordinary
n-element semibrick is not contained in H, since a simple submodule
of A does not belong to {}^perp A.

The class C is also brick-discrete. For a Gamma-module M in C,

    dim_k(P tensor_Gamma M) <= (dim_k P)(dim_k M).

The fully faithful inverse sends its bricks to A-bricks of this bounded
dimension, and U(A) makes their number finite. This proves discreteness
inside C; it makes no assertion about bricks outside C.

There is a small immediate restriction: r cannot be one. A torsion-free
class containing the regular module of a local finite-dimensional
algebra contains its unique simple module, by taking a simple submodule
of the regular module. Extension closure then makes it the entire
module category. That category has just one brick class: a nonsimple
module has a nonzero noninvertible endomorphism obtained by composing
a simple quotient with a simple submodule. Thus a brick-infinite C
requires 2<=r<=n.

## 3. The D4 example retains all four simples in the model

The existing D4 example shows both remaining transport difficulties.
Use right modules over

    1 -> 0 <- 2,       3 -> 0,

and retain X of dimension (1,1,1,2) from Claim 152. For each pair
{i,j} of source vertices, let Y_ij have dimension one at i,j,0 and
zero at the remaining source, with both nonzero arrows the identity.

The twelve positive roots of D4 give the indecomposables: four simples,
three source projectives, the three Y_ij, the sink injective of dimension
(1,1,1,1), and X. The projectives and injectives lie outside H, while
the previous Hom calculations put X and all three Y_ij in H. Hence

    H=add(X direct-sum Y_12 direct-sum Y_13 direct-sum Y_23).

All four endomorphism rings are k. Between distinct summands the only
nonzero Hom spaces are Hom(X,Y_ij), each of dimension one. The hereditary
Euler formula then gives Ext^1=0 between every pair of these four
objects. Consequently their direct sum is both P and G, and the exact
structure on H is split.

Its endomorphism algebra, and its opposite, are seven-dimensional
hereditary D4 algebras: the three nonidentity maps have no nonzero
composites. Thus Gamma still has four simples, and C=proj Gamma is a
proper subcategory of mod Gamma. Its largest semibrick has three members,
namely the images of Y_12,Y_13,Y_23.

The original A is brick-finite and satisfies U. This example therefore
shows that U, faithfulness of P and G, and the cotilting description do
not by themselves force r<n or C=mod Gamma. It does not address the
additional infinitude assumption of a hypothetical counterexample.
The argument is field-uniform. No new module computation is used.

## 4. What remains to prove

The reduction preserves exactly the Hom data needed for the conjecture.
It avoids the extra endomorphisms introduced by representing an object
only as the image of a matrix P^a -> G^b. However, it does not transfer
U(A) to Gamma: a semibrick of Gamma-modules may have members outside C.
Nor is a decrease in the number of simple classes established.

The unresolved configuration is therefore an infinite, brick-discrete
cotilting class C with the inherited bound of n-1 on its semibricks,
arising from the specified finite outer torsion intervals. A theorem
excluding that configuration would complete this route. No such theorem
is proved here. The broader quadratic endomorphism lower bound considered
in scratch is also not established and is not an input to this note.

## 5. Literature inputs and scope

- Adachi--Iyama--Reiten, *Tau-tilting theory*,
  [arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4), local
  `source/TAUTILTING5.tex`, lines 355--414. The displayed proposition
  `basics` identifies the finite Ext-generators of functorially finite
  torsion pairs with classical tilting and cotilting modules over the
  appropriate annihilator quotients. Lines 363--374 give the classical
  definition and summand count.
- Kalck, *A remark on Leclerc's Frobenius categories*,
  [arXiv:1709.04785v1](https://arxiv.org/abs/1709.04785v1), local
  `source/eca-template.tex`, lines 188--206, especially proposition
  `P:Iyama`, part (c). This gives the relative projectives and injectives
  of an intersection of a torsion and a torsion-free class. Its later
  Gorenstein-projective equivalence needs an additional Frobenius
  hypothesis, which is not assumed here.
- Enomoto--Sakai, *Image-extension-closed subcategories of module categories
  of hereditary algebras*,
  [arXiv:2208.13937v1](https://arxiv.org/abs/2208.13937v1), local
  `source/arxiv-source.tex`, lines 439--558, distinguishes finite covers,
  enough Ext-projectives and finite Ext-progenerators. Its argument at
  lines 523--538 explicitly uses Kalck for a functorially finite outer
  torsion class. The hereditary classification by twin rigid modules is
  not used for the general theorem here.

The new application retains the proved/agent provenance of Claims 58 and
152. This note is a constructing-agent proof, not an independent audit
of those inputs or of the cited literature.

## Canonical implications

Strengthen Claim 152 with the faithful relative generators and the exact
cotilting model, preserving the finite-boundary conclusions already there.
Update the active route to distinguish this proved Hom-preserving model
from the still-unproved reduction to a smaller algebra satisfying U.
The unrestricted finite-size uniqueness goal remains unresolved.

No data file was produced by this deduction. The D4 modules and their
earlier fixed checks remain in `data/brick-semibrick-bicompact/torsion-boundary-core.json`.
