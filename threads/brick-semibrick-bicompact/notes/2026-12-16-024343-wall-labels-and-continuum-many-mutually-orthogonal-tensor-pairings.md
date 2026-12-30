# Wall labels and continuum many mutually orthogonal tensor pairings

Date: 2026-12-16T02:43:43+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model and the simple algebra F](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k. Let U_i be a sequence of negative
wall labels as in [Claim 90](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md),
in order of strictly increasing length. Fix also any sequence of
positive labels V_j in the prescribed class K of unbounded lengths.
Use left modules and k-duality D.

**Theorem.** There are flat simple left and right F-modules G_s,H_s
indexed by infinite binary sequences s, with

    H_s ⊗_B G_t  ≅  H_s ⊗_F G_t  ≅  k  for s=t,    0  for s≠t.

On restriction G_s and H_s are unions along embeddings of subsequences
of the U_i and D V_j, respectively. For each s the right module H_s
has a nonzero generator h_s such that for all but finitely many of the
indices i chosen for any one t≠s,

    h_s ⊗ U_i = 0     in H_s ⊗_B U_i.                              (1)

Consequently the vanishing against H_s holds for **every** left
F-module obtained on restriction as a union along embeddings from
an infinite subsequence of those same indices for t. The maps in
the union need not be the ones used for G_t. For this last assertion
one only needs (1) on a cofinal subsequence of the terms of the union.

The tensor equalities imply pairwise nonisomorphism on each side,
also as B-modules by ring epimorphy. In contrast, all the simple
modules in question have infinite dimension by Claim 95.

## A left ideal for one wall

For U=U_i put L_U=F⊗_B U and

    K_U = { x∈F : x⊗u=0 in L_U for every u∈U }.

For |U|=d>1 the left ideal K_U is nonzero and finitely generated,
and F/K_U≅L_U^d as left F-modules. Indeed use the B-map
B→U^d evaluating on a basis of U. Its cokernel belongs to t.
To see this let c be the lower class of the cover labelled U.
The cokernel belongs to the upper class and has no map to U
since U is a brick. After removing its c-radical the remaining
quotient belongs to Filt U, the intersection of the upper class
with c^⊥. Hence the cokernel belongs to c⊂t. Tensoring with F kills
the cokernel by the right perpendicular test. This proves the
asserted quotient formula, and finite generation follows from
finite presentation of L_U. If K_U were zero then L_U would be
projective and the class of F divisible by d in projective K₀.
It is primitive since extension gives the isomorphism from
projective K₀ of the basic B.

For every nonzero idempotent e∈F and every sufficiently late U
there is a nonzero idempotent p≤e in K_U. Here p≤e means ep=pe=p.
Take a fixed finite stage A containing e and finitely many
multipliers witnessing 1∈FeF. Then U lifts to A for every large
i, and K_U is stable on the right by A. Indeed F⊗_B A=F by
A/B∈t, so F⊗_B U=F⊗_A U. Hence K_U e≠0 by fullness in A.
Take 0≠z∈K_U e. The left ideal Fz contains a nonzero idempotent q
by simplicity and polynomial Fitting decomposition as in
[Claim 87](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md).
Then qe=q and p=eq works, since qp=q. Every subsequent nonzero
idempotent below p still belongs to K_U.

There is a related right ideal. Let I be the sum of the images
in F of all B-maps from all these U_i. For a single U the
corresponding sum is the right annihilator of K_U. Indeed dualize
F→L_U^d over F and use the adjunction for L_U. For the whole
sequence I is a proper essential right ideal. Right stability
follows by postcomposition. If 1 were in the sum for a finite
list, that list would have full trace in F. Its trace is a direct
sum of copies of the listed modules by the
[joint evaluation](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md#maps-between-different-hearts).
This works for the infinite target as well. Choose vector space
bases of maps modulo factorizations through the later terms of
the finite list. Every finite linear dependence in the evaluation
would occur in a finite B-submodule of F in f containing the
relevant images, where the chosen maps are still independent
modulo the indicated factorizations. Such a direct sum cannot
equal F because Hom_B(F,U_i)=0. For essentiality, any nonzero
x∈F acts nontrivially on every sufficiently late U_i over a
stage containing x. An embedding U_i→F is linear over that stage
by the target test. Thus xF meets I nontrivially.

## The tree

Recall three choices in the
[construction of a pair](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md#constructing-the-pair).
Within any nonzero idempotent e one may shrink to a nonzero p≤e
with p x p scalar on p for every x in a prescribed finite list.
One may also shrink to a nonzero p≤e with Fp containing an
embedded copy of a prescribed sufficiently late U_i that contains
p and T p, for a given finite set T⊂F. There is a right version
with D V_j, pF and p T. The second choice uses a stage containing
T and e, a vector fixed by e in the faithful stage module, and
an embedding into F. Multiplication on the right turns the marked
vector into a nonzero subidempotent, without losing injectivity by
relative simplicity. All three choices were established under the
hypotheses of Claim 95.

Exhaust F by increasing finite-dimensional spaces. Start at 1.
At level n make two copies of the idempotent of each node at
level n−1, and perform the following choices at the finitely many
nodes of level n, in any order.

* First shrink each to compress a basis of the nth space to scalars.
* At the current node choose a fresh index i large enough for the
  left choice there and the K_U choice at **every other node**
  of this level with their current idempotents. Take the left choice
  at this node and shrink all the other idempotents into K_U for
  this very U=U_i. Make the right choice at the current node with
  a sufficiently late V_j.
* In the two embedding choices include in T bases of the nth
  space and of all earlier chosen copies on the preceding path on
  the relevant side. Use increasing indices and lengths on each
  path. Subsequent shrinkings preserve the annihilation tests
  already imposed, and the selected copies go forward by the
  corresponding multiplications.

Along each infinite path s use all successive idempotents e_r
in these choices. Form G_s as the colimit of F e_r by right
multiplication by e_{r+1}, and H_s as the colimit of e_r F by
left multiplication by e_{r+1}. The marked vectors e_r survive
and give generators g_s,h_s. Both modules are flat. The chosen
copies embed because they retain the marked vector and a proper
quotient would be in the opposite torsion class. The choices
of T give nesting and exhaustion. They imply simplicity as in
Claim 87, since any quotient by a nonzero F-submodule would be
a union of torsion modules in the torsion-free class. The diagonal
tensor is the colimit of e_r F e_r by compression. It has dimension
one since every element becomes scalar on a later idempotent
and the marked tensors survive.

If the paths s,t have separated, at every subsequent level an
idempotent e_r of s belongs to K_U for the U selected at t.
Applying the right module map F→H_s given by left multiplication
by h_s to the equations e_r⊗u=0 proves (1), since h_s e_r=h_s.
This kills h_s tensored with the whole indicated union. Since the
union has a left F-action, use H_s⊗_B G=H_s⊗_F G and cyclicity
of H_s to obtain the full vanishing.

## Canonical implications

The paired flat simples of Claim 87 admit simultaneous diagonal
pairings and off-diagonal vanishing, without assuming escape of the
original interval simples. This is a statement about infinite modules
and does not produce a finite semibrick.
