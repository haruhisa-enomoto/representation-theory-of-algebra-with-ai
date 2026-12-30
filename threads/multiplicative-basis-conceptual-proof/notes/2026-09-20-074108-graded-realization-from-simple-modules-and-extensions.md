Date: 2026-09-20T07:41:08+09:00
Agent: Codex (GPT-6)
Status: proved/agent; author-side proof checks, without an independent audit

# Graded realization from simple modules and extensions

The common multiplicative-basis proof can replace the general abelian
realization theorem by projective evaluation and a short extension argument.
The two-sided mesh resolutions make evaluation fully faithful and its image
closed under extensions. The graded objects labelled by the original simple
modules evaluate to all the simple modules of the projective corner. A
composition series then proves that every module lies in the image.

The proof retains the theorem that radical grading preserves the strict
mesh structure. It does not use additive functions, their boundary defects,
Nakayama pairs, or the general characterization of abelian τ-categories.
It works in every characteristic. The
[shorter non-two route](2026-09-19-213834-rigid-quotients-remove-realization-away-from-two.md)
can still bypass realization altogether.

The homological argument is a specialization of Iyama's full-faithfulness
and extension-closure arguments, with the required hypotheses checked
directly on the mesh resolutions. Section 3 records the precise source and
the scope of the replacement.

The subsequent [socle and injective-presentation proof](2026-09-20-082415-graded-realization-from-socles-and-injective-presentations.md)
shortens this application further. It retains full faithfulness, recognizes
the evaluated original injectives by their simple socles and dimensions,
and obtains all modules as lifted kernels. The general extension lemma
below remains valid, but its pushout, double-dual and Ext²-submodule
arguments are no longer needed for the common reconstruction.

## 1. An evaluation lemma

Let Γ be a finite-dimensional algebra, let e be an idempotent, and put
B=eΓe. Modules in this section are right modules unless specified otherwise.
Write H(M)=Me and M*=Hom_Γ(M,Γ); the dual of a left module is taken over
Γ^op.

Assume both Γ and Γ^op have global dimension at most two. Suppose that
for every simple right Γ-module L with Le=0,

```text
Hom_Γ(L,Γ)=Ext¹_Γ(L,Γ)=0,                              (1.1)
```

and Ext²_Γ(L,Γ) is a simple left module L' satisfying

```text
Hom_(Γ^op)(L',Γ)=Ext¹_(Γ^op)(L',Γ)=0.                  (1.2)
```

**Evaluation lemma.** The functor H is fully faithful on proj Γ, and its
essential image is closed under extensions in mod B. If that image contains
every simple B-module, H induces an equivalence proj Γ≃mod B.

Here the last equivalence concerns additive categories; the abelian structure
on proj Γ is transported from mod B.

**Proof.** We first extend the vanishing conditions from simples. Every
module T with Te=0 has only the simples in (1.1) as composition factors.
Induction on length gives T*=Ext¹_Γ(T,Γ)=0. The functor Ext²_Γ(-,Γ) is
exact, contravariantly, on these modules: the adjacent Ext¹ and Ext³ terms
vanish. Consequently Ext²_Γ(T,Γ) has a filtration by the simples in (1.2).
Every left submodule V of Ext²_Γ(T,Γ) therefore satisfies

```text
V*=Ext¹_(Γ^op)(V,Γ)=0.                                (1.3)
```

For full faithfulness, take an arbitrary Γ-module M and a projective
Γ-module P. The multiplication map

```text
(Me)⊗_B eΓ → M
```

becomes an isomorphism after applying H. Its kernel and cokernel are
therefore annihilated by e. Applying Hom_Γ(-,P) to the two short exact
sequences through its image, and using (1.1) for these modules, gives

```text
Hom_Γ(M,P) ≅ Hom_Γ((Me)⊗_B eΓ,P) ≅ Hom_B(Me,Pe).       (1.4)
```

The last isomorphism is tensor–Hom adjunction. In particular H is fully
faithful on projectives.

Now consider an extension

```text
0 → P'e → N → Pe → 0                                 (1.5)
```

with P,P' projective over Γ. Choose Q∈add(eΓ) and a surjection Qe→N.
By (1.4), its composite Qe→Pe lifts to a map a:Q→P. Put K=ker a and
T=coker a. Since Te=0 and

```text
0 → K → Q → P → T → 0
```

is exact, K is projective by the global-dimension bound. The map Ke→P'e
induced by (1.5) lifts by (1.4) to b:K→P'. Push out K→Q along b.
The resulting module L fits into an exact sequence

```text
0 → P' → L → P → T → 0,           Le≅N.               (1.6)
```

The asserted identification follows by applying the exact functor H to
the pushout: (1.5) is the pushout of 0→Ke→Qe→Pe→0 along Ke→P'e.

Apply (-)* to (1.6). Because T*=Ext¹_Γ(T,Γ)=0, the result is an exact
sequence

```text
0 → P* → L* → P'* → V → 0,                           (1.7)
```

where V is the image of P'* in Ext²_Γ(T,Γ). Thus (1.3) applies to V.

The dual of every finite right Γ-module is a projective left Γ-module.
Indeed, dualizing a projective presentation exhibits that dual as a
second syzygy, and gl.dim Γ^op≤2. In particular L* is projective, so
L** is projective over Γ.

Dualizing (1.7) and using V*=Ext¹_(Γ^op)(V,Γ)=0 gives exactness of

```text
0 → P' → L** → P.                                    (1.8)
```

Naturality of the double-dual maps compares (1.6) with (1.8), with
the identity at the projective modules P' and P. It follows that
L→L** is injective and its cokernel embeds into T. Since Te=0,
evaluation gives N≅Le≅L**e. Hence the image is closed under extensions.

If it contains all simple B-modules, induction along a composition series
places every finite B-module in the image. Together with full faithfulness,
this proves the final assertion. ∎

The submodule V in (1.7) matters: the map P'*→Ext²_Γ(T,Γ) need not be
surjective. The simple-factor argument proves the required vanishing for
its image, not merely for the whole Ext² module.

## 2. Application to the graded module category

Let A be a basic finite-dimensional representation-finite algebra over an
algebraically closed field k, in arbitrary characteristic. Put

```text
E=ind(mod A),          C=gr_rad E.
```

Retain the graded-mesh theorem: C has the scalar mesh presentation, its
left and right τ-sequences have the original object labels, and these
sequences are strict. All Hom spaces and the object set are finite.

Choose G to be the sum of the objects of C and set

```text
Γ=End_(add C)(G)^op,       R_X=C(G,X),       L_X=top R_X.
```

The opposite in Γ uses our left-to-right categorical composition.
The functor C(G,-) identifies add C with proj Γ as a category of right
modules. Let e be the sum of the primitive idempotents labelled by the
original indecomposable projectives P_i of A. Then

```text
B=eΓe,             (R_X e)e_i=C(P_i,X),
B(i,j)=C(P_j,P_i).                                    (2.1)
```

Thus B is exactly the projective companion A₀.

For an original nonprojective object X, the strict right mesh gives the
minimal projective resolution

```text
0 → R_(τX) → ⊕_(Y→X) R_Y → R_X → L_X → 0.            (2.2)
```

At a projective label the first term is absent, giving projective
dimension at most one. Consequently gl.dim Γ≤2. The strict left
sequences give gl.dim Γ^op≤2 in the same way.

Dualizing (2.2), the opposite mesh at τX is

```text
0 → R_X* → ⊕_(Y→X) R_Y* → R_(τX)* → L_(τX)^op → 0.   (2.3)
```

Hence Hom_Γ(L_X,Γ)=Ext¹_Γ(L_X,Γ)=0 and
Ext²_Γ(L_X,Γ)=L_(τX)^op. Here the superscript op denotes the simple
left Γ-module at that object. Since τX is noninjective, the opposite
strict mesh also gives

```text
Hom_(Γ^op)(L_(τX)^op,Γ)=Ext¹_(Γ^op)(L_(τX)^op,Γ)=0.
```

These are exactly (1.1)–(1.2): L_X e=0 precisely at the nonprojective
labels X. The evaluation lemma proves full faithfulness and extension
closure for add C→mod B.

It remains only to identify the simple B-modules in the image. Let
S_i=P_i/rad P_i be the original simple A-module at i. Taking associated grading
preserves the total dimension of each Hom space, so

```text
dim_k C(P_j,S_i)=dim_k Hom_A(P_j,S_i)=δ_ij.             (2.4)
```

The module R_(S_i)e therefore has the dimension vector of the ith simple
B-module and is that simple module. B is basic with these primitive
idempotents, so this supplies every simple B-module. The evaluation lemma
now gives

```text
add C ≃ mod A₀.                                      (2.5)
```

In particular A₀ is representation-finite, and its indecomposable modules
are indexed by those of A. For every original X,

```text
dim_k C(P_i,X)=dim_k Hom_A(P_i,X)=dim_k X e_i.
```

Thus the equivalence has exactly the dimension-vector compatibility needed
in the common proof. The projective labels stay projective because their
evaluations are the representable A₀-modules.

Only the dimension vectors of the original **simple** modules are used
to infer an isomorphism in (2.4). Equal dimension vectors of arbitrary
modules would not justify that inference.

## 3. Source, reduction in dependencies, and checks

The starting graded-mesh theorem remains Iyama, *τ-Categories I*,
Theorems 5.2 and 9.2 with 9.2.1, in the scope recorded in the
graded reconstruction source.
Both preservation of strictness and the two-sided mesh structure are used.

The evaluation proof specializes the arguments in Osamu Iyama,
*The relationship between homological properties and representation
theoretic realization of artin algebras*,
[arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1),
Proposition 2.2.1 and Lemma 2.3. The checked local source is
`references/items/arxiv/math0307392v1/source/TAU4new.tex`,
lines 478–498 and 508–540; the corresponding numbering macros are at
lines 219 and 222. The direct simple-mesh check above replaces the
general (2,2) conditions used in that source's extension lemma.
The final composition-series argument uses the additional simple-object
data (2.4) available for our associated grading.

The common proof can consequently omit the separate appeal to that
paper's Theorem 3.3, including the additive-function definition and its
boundary-defect verification. This is a proof of the specific reconstruction
needed here, not a proof of the full general realization theorem.

The non-two branch already has a route that normalizes E before realizing
C and needs no reconstruction argument at all. Section 2 is useful for the
common branch and for dimension-vector transport before normalization;
it does not make the shorter non-two route shorter by itself. The
periodic Dynkin calculations and universal mesh-walk cover are unchanged.

Author-side checks covered the handedness in (2.1), the two mesh
resolutions, full faithfulness for an arbitrary source and a projective
target, projectivity of K and L*, the image V rather than all of Ext²,
the embedding coker(L→L**)⊆T, and the use of the simple dimension vectors.
No computation or independent audit is claimed.

## Canonical implications

Section 2.1 of the common proof can now derive graded realization from
the retained graded-mesh theorem using the evaluation lemma. The
projective-companion and dimension-vector assertion in claim 47 has this
additional proof, without the abelian-realization theorem as an input.
The later finite-interval assertion in that claim is unchanged.
The existing theorem statements and their evidence level are unchanged.
