# Higher symmetric equivalence classes without least algebra representatives

Date: 2026-09-14T13:39:44+09:00
Agent: /root
Status: proved/agent; a separate QPA certificate verifies specified finite instances

## Result and scope

For s≥1 let

    R_s(A)={X∈ref A : Ext_A^i(X,A)=Ext_{Aᵒᵖ}^i(X*,A)=0
                            for 1≤i≤s−1}.

Thus R_1=ref, R_s=Ψ_{s−1,s−1}=G_{s−1,s+1}, and R_3 consists
of modules whose module and algebra dual are both 4-torsionfree. The owner
authorizes studying these higher assignments and their minimum representatives.
The equivalence relation concerns unpointed k-linear additive categories.

**Main conclusion.** For every s≥2 there is a nonabelian R_s-equivalence
class with exactly three Morita classes: two non-Morita-equivalent smallest
representatives and one common maximum. Their numbers of simples are
3s+3, 3s+3, and 3s+4. In particular a general least-representative theorem
fails at every symmetric level beyond ordinary reflexivity.

A larger family below identifies all representatives with the vertex covers
of a finite path. It supplies arbitrarily many non-Morita-equivalent
representatives attaining the smallest number of simples. The completed
categories have only the split exact structure, so adding an exact structure
does not eliminate the ambiguity in these examples.

All proofs are over an arbitrary field k. Algebras and modules are finite
dimensional, modules are right modules unless indicated, and End multiplies
by ordinary composition. The auxiliary algebra R used to construct witnesses
does not change the definition of the algebra-only operation A↦R_s(A).
This result does not settle the one-sided TF₃ minimum problem.

## Generator-cogenerators and the ambient reflexive category

We use the following familiar fact, and record an elementary justification
so that its role in the unpointed argument is explicit. If M is a finite
generator-cogenerator over R and B=End_R(M), then

    H=Hom_R(M,−):mod R ≃ ref B,                             (1)
    (HX)*≅Hom_R(X,M).                                      (2)

Both H and the contravariant functor K=Hom_R(−,M) are fully faithful:
for H this follows by restriction to the summand R of a finite sum of M;
for K apply the same argument to DM over Rᵒᵖ. Full faithfulness identifies
the algebra dual of HX with KX, and its second dual with HX, compatibly
with evaluation. Hence H takes values in ref B. Given Y∈ref B, dualize
a finite projective presentation of Y*. It expresses Y as the kernel of
a map between H-images of summands of finite sums of M. Full faithfulness
lifts that map to mod R, where it has a kernel X; left exactness gives
Y≅HX. This proves (1).

Conversely, every equivalence ref B≃mod R presents B as End_R(M) for
a generator-cogenerator M: take M to be the image of B. The inclusion of
ref B in mod B and its algebra duality imply that both Hom_R(M,−) and
Hom_R(−,M) are fully faithful on mod R. Faithfulness of the former makes
the trace of M in R equal to R. Otherwise the nonzero quotient of R by
that trace is a morphism annihilated by Hom_R(M,−). A finite surjection
M^a→R splits, proving R∈add M. Dually, faithfulness of Hom_R(−,M)
embeds DR into a finite sum of M; this splits by injectivity, so DR∈add M.
Full faithfulness identifies B with End_R(M).

This is the reflexive interpretation of Morita–Tachikawa given by Hanihara,
*Reflexive modules and Auslander-type conditions*, arXiv:2412.19625v1,
local source `references/items/arxiv/2412.19625v1/source/reflexive.tex`,
lines 702–728. The proof here avoids imposing any hypothesis on the higher
subcategory beyond the ones actually used below.

## A distance formula for all higher conditions

Fix r≥2 and put

    R=k(1→2→⋯→r)/J².

Let S_j be the right simples and Q_j=[S_j/S_{j+1}], 1≤j<r.
The indecomposables in mod R are the r simples and the r−1 modules Q_j.
Each Q_j is projective-injective; the remaining projective is S_r and
the remaining injective is S_1. These assertions follow directly from
the length-two paths and their zero composites.

For T⊆{1,...,r} with 1,r∈T, set

    M_T=(⨁_{j=1}^{r−1}Q_j) ⊕ (⨁_{t∈T}S_t),
    B_T=End_R(M_T),    H_T=Hom_R(M_T,−).

These M_T are exactly the basic generator-cogenerators of mod R. The
modules H_T(Q_j) and H_T(S_t), t∈T, are the indecomposable projectives
over B_T.

**Proposition 1.** If j∉T, let

    a=max{t∈T:t<j},    b=min{t∈T:t>j}.

For every d≥1,

    dim_k Ext^d_{B_T}(H_T(S_j),B_T) = 1 if d=b−j, else 0,
    dim_k Ext^d_{B_Tᵒᵖ}((H_T(S_j))*,B_T) = 1 if d=j−a, else 0.  (3)

In particular

    H_T^{-1}(R_s(B_T))
      =add({Q_1,...,Q_{r−1}} ∪ {S_j : j∈T or dist(j,T)≥s}),     (4)

where dist is ordinary distance between integer labels. The analogous
Ψ_{p,q} test for j∉T is b−j>p and j−a>q.

**Right-side proof.** For j≤l<b, the sequence

    0→S_{l+1}→Q_l→S_l→0

remains exact under H_T. Indeed l∉T, so all maps from simple summands
of M_T into S_l vanish, and maps from its projective summands lift.
Splicing gives a projective resolution of H_T(S_j) ending in the
projective H_T(S_b), of length b−j.

Dimension shifting and full faithfulness identify the degree d group,
for 1≤d≤b−j, with

    Hom_R(S_{j+d},M_T) /
      image[Hom_R(Q_{j+d−1},M_T)→Hom_R(S_{j+d},M_T)].        (5)

When j+d<b, the only maps from S_{j+d} into M_T land in the socle
of Q_{j+d−1}; they extend across that Q module. At j+d=b there is
in addition the identity into the summand S_b. It does not extend across
Q_{b−1}, and contributes precisely one dimension. Higher groups vanish
because the resolution has terminated. This proves the first formula.

**Left-side proof.** Put K_T=Hom_R(−,M_T). For a<l≤j the sequence
0→S_l→Q_{l−1}→S_{l−1}→0 gives

    0→K_T(S_{l−1})→K_T(Q_{l−1})→K_T(S_l)→0.

Surjectivity holds because l∉T and every map S_l→M_T extends across
Q_{l−1}. Splicing gives a left B_T-projective resolution of K_T(S_j)
of length j−a, ending in K_T(S_a). Applying the left algebra dual
uses full faithfulness of K_T and gives the counterpart of (5):

    Hom_R(M_T,S_{j−d}) /
      image[Hom_R(M_T,Q_{j−d})→Hom_R(M_T,S_{j−d})].         (6)

Before reaching a, all maps factor through the projective cover, since
S_{j−d} is not a summand of M_T. At a, its identity contributes one
dimension. This proves the second formula and (4). ∎

## Why this classifies abstract representatives

Every k-linear additive autoequivalence of mod R fixes each indecomposable
isomorphism class. It is an equivalence of abelian categories, hence exact,
and induces a Morita autoequivalence. Since R is basic it comes from an
algebra automorphism up to natural isomorphism. Its directed line has no
nontrivial vertex permutation; thus every S_j and Q_j is fixed.

It follows that B_T and B_U are Morita equivalent exactly when T=U.
Indeed a Morita equivalence induces an equivalence of reflexive categories
carrying the basic regular modules to one another. Transporting by (1)
gives an autoequivalence of mod R carrying M_T to M_U, so T=U.

More generally, suppose E is a full subcategory of mod R occurring as
H_T^{-1}(R_s(B_T)). If R_s(B)≃E for an arbitrary algebra B, compose
with H_T and use the
[extension-to-ref theorem](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref).
This gives ref B≃ref B_T≃mod R, agreeing with the specified equivalence
on R_s(B). The preceding generator-cogenerator argument writes the basic
algebra of B as B_U, with M_U lying in E. Under the corresponding Hom
functor, R_s(B_U) has inverse image exactly E. Thus all representatives
are accounted for by the M_U contained in E; this is not just a test
of some embedded corners.

The same argument shows that every autoequivalence of E fixes its object
classes: extend it to ref B_T and then to mod R. Consequently compatible
corner comparisons among the B_U correspond to literal inclusions of U.

## Representatives indexed by vertex covers

Fix s≥2, N≥3, and put r=Ns+1. Let

    V={1,1+s,1+2s,...,1+Ns},
    E=add({Q_1,...,Q_{r−1}} ∪ {S_v:v∈V}).

For C⊆{1,...,N−1} define

    T_C={1,r} ∪ {1+is:i∈C},    B_C=B_{T_C}.

**Theorem 2.** The Morita classes of finite-dimensional algebras B with
R_s(B)≃E are exactly the B_C for which C is a vertex cover of the path
on vertices 1,...,N−1. Explicitly,

    i∈C or i+1∈C    for every 1≤i≤N−2.                    (7)

Different covers give non-Morita-equivalent algebras. Compatible passing
corners are ordered by inclusion of covers. B_C has r+1+|C| simples;
the maximum, corresponding to the full cover, has r+N simples.

**Proof.** For the full cover, M_{T_C} is an additive generator of E,
and (4) gives R_s(B_C)=proj B_C≃E: consecutive selected labels are
distance s apart, so no unselected label has distance at least s from
both neighbors. Thus E occurs as a completed category.

For any representative B, the unpointed reduction above forces its
generator-cogenerator to have only the Q_j and the simple summands in V,
and to contain S_1,S_r. Hence it is some M_{T_C}.

Suppose two consecutive selected labels are a and b, with b−a=ts.
Formula (4) admits the unselected labels in [a+s,b−s]. If t=1 this
interval is empty; if t=2 it is the singleton middle grid point. If
t≥3, it contains non-grid labels, since s≥2. Thus (4) equals E exactly
when the gaps between consecutive selected grid indices are at most two.
Equivalently there cannot be two consecutive unselected internal grid
indices, which is precisely (7).

Distinctness and the assertion about corners follow from the preceding
rigidity of object classes. The count of simples is the number of basic
summands in M_{T_C}: r−1 projective-injectives, two endpoint simples,
and |C| selected internal simples. ∎

This gives actual alternative choices: at least one of each adjacent
pair must be selected, but neither member is individually forced.
Intersections of passing choices can fail. No change of the unpointed
equivalence can identify the different choices in this family.

## Failure of a least representative at every symmetric level

Take N=3, so r=3s+1. The path in Theorem 2 has two vertices, and its
covers are {1}, {2}, and {1,2}. Thus the entire equivalence class is

    B_- = End_R(R ⊕ S_1 ⊕ S_{s+1}),
    B_+ = End_R(R ⊕ S_1 ⊕ S_{2s+1}),
    B_max = End_R(R ⊕ S_1 ⊕ S_{s+1} ⊕ S_{2s+1}).          (8)

Here R already contains S_r and all Q_j. Their common R_s category is

    E=add(R ⊕ S_1 ⊕ S_{s+1} ⊕ S_{2s+1}).                 (9)

B_- and B_+ each have r+2=3s+3 simples and are not Morita equivalent;
B_max has 3s+4. The classification rules out every smaller representative,
not only deletion of the displayed summands. Thus there are two distinct
smallest Morita classes and no least algebra representative.

Deleting both interior summands gives End_R(R⊕S_1). Its inverse-image
completion contains all S_j with s+1≤j≤2s+1, as well as the endpoints
and the Q_j. The s−1 non-grid simples in this interval are additional
objects. This identifies the failure in the proposed intersection reduction.

For s=3, (8) uses R=k(1→⋯→10)/J² and the internal simples S_4,S_7.
Its representatives have twelve, twelve, and thirteen simples. For s=2,
use R=k(1→⋯→7)/J² and S_3,S_5, obtaining nine, nine, and ten simples.
These are different equivalence classes from the earlier gap examples:
here ref B is the whole mod R, whereas R_s(B) is a proper subcategory.

The two smallest algebras also have explicit quadratic monomial presentations.
On the directed line with 3s+3 vertices, B_- kills all paths of length two
except the one starting at vertex s+1; B_+ kills all such paths except the
one starting at vertex 2s+1. To see this, order the summands of M_T as
S_1,Q_1,Q_2,...,Q_{r−1},S_r, inserting each selected interior S_j
between Q_{j−1} and Q_j. The ordinary-composition End quiver follows this
order. Its only surviving two-arrow compositions pass through an inserted
S_j; they represent Q_j→S_j→Q_{j−1}. Every other two-arrow composition
is zero. These are all the relations because all the Hom spaces and the
displayed nonzero compositions have dimension one. In particular the
two directed-line projective-length sequences differ, so B_- and B_+
are not isomorphic. They are opposite algebras to one another. For s=3
the exceptional paths start at 4 and 7 on the twelve-vertex line.

There can be arbitrarily many smallest Morita classes for a fixed s.
For N=2k+1 the internal path has 2k vertices and minimum cover size k,
by its k disjoint edges. For t=0,...,k the distinct sets

    {2,4,...,2t} ∪ {2t+1,2t+3,...,2k−1}

are all covers of size k. Their algebras attain the minimum number of
simples. Also inclusion-minimal representatives need not have the same
size: for N=4 the covers {2} and {1,3} are both inclusion-minimal.

## Nonabelianness and exact structures

The map Q_1→S_1 has ordinary kernel S_2, which is not in E. If a kernel
existed in E, applying Hom_R(R,−), with R∈E, would identify it with
S_2. Thus E lacks this kernel and is nonabelian.

In fact E has only the split exact structure. It contains both R and DR.
Any categorical kernel-cokernel pair in E is therefore an ordinary short
exact sequence in mod R: test the kernel against R and the cokernel
against DR. But Ext¹_R(E,E)=0. The Q_j are projective-injective, and
distinct simple labels in V are distance at least two apart, whereas
the only nonzero Ext¹ between simples follows an adjacent arrow.
Hence every such short exact sequence splits.

Since R_s(B) is extension-closed for s≥2, its inherited exact structure
transports to this split structure. All the equivalences above are also
exact for the inherited structures. In particular remembering that exact
structure does not restore a unique minimum in these examples.

## Verification and attribution

Propositions 1 and Theorem 2 are symbolic proofs, not extrapolations of a
finite search. The accompanying verifier checks the cases (s,N)=(2,3),
(3,3), and (3,4) over GF(5), all 16 candidate endomorphism algebras,
all indecomposable reflexives, both complete positive Ext profiles, and
the exact vertex-cover test. It also checks vanishing of all ambient
Ext¹ groups between completion objects in passing cases. For N=3,
different projective-length sequences along the directed Gabriel quivers
independently distinguish the two smallest basic algebras.

- Program: `experiments/reflexive-categories/verify_symmetric_minimum_counterexamples.py`.
- Certificate: `data/reflexive-categories/symmetric-minimum-counterexamples.json`.
- Manifest: `results/reflexive-categories/symmetric-minimum-counterexamples.md`.
- Engine: QPA Rust Python binding, qpa-rust 0.1.0, with the session's
  `qpa` preflight passed. The opposite of QPA's traversal-composition End
  output is used for our ordinary-composition End.

The generator-cogenerator reflexive equivalence is supported by the checked
[Hanihara source](https://arxiv.org/abs/2412.19625v1) and proved directly
above. R_s=G_{s−1,s+1} is the checked Araya–Takahashi terminology in the
[terminology note](2026-09-14-113318-literature-names-for-higher-completions.md).
No exact literature attribution or novelty claim for the vertex-cover
classification or nonexistence theorem is asserted.

## Canonical implications

The general least-algebra conjecture is refuted for every symmetric
completion R_s, s≥2, at proved/agent. There are classes with multiple
non-Morita-equivalent representatives attaining the least possible number
of simples, even though the category is finite, nonabelian, idempotently
complete, and has only the split exact structure. Idempotence, common
preserving enlargements, and maximum representatives remain valid.

The one-sided TF₃ minimum question remains open; R_3 is not TF₃.
The earlier unique-minimum gap examples remain valid in their own classes.
Further work should distinguish a canonical family of minimal representatives
from a least one, or isolate hypotheses forcing intersection closure.
