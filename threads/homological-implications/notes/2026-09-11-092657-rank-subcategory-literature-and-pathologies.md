# Literature and embedding pathologies for quantum-exterior thick subcategories

Date: 2026-09-11T09:26:57+09:00
Agent: /root

Status: the consequences proved below are proved/agent, not independently
reviewed or owner-checked. Literature statements have the scope specified below.

## Setting and prerequisites

Use LEFT modules. Let S=k<x,y>/(x^2,y^2,xy+qyx), with q of infinite
multiplicative order. Write z=yx and C(t) for the two-dimensional module
xe=tf, ye=f, xf=yf=0. Choose nonzero t_1,...,t_r in distinct q^Z-orbits,
r>=1. Let Q:Db(S-mod)->stable(S-mod), W=thick(C(t_1),...,C(t_r)),
and T=Q^(-1)(W). All thick subcategories are closed under summands.

The [construction and its independent audits](2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md)
prove W is an orthogonal product of r copies of the full subcategory B of
Db(k[w]-mod) whose cohomology has finite length and is supported at w=0.
They prove K0(T) has basis [S],[C(t_1)],...,[C(t_r)].
The algebra and modules work over Q with q=2; algebraic closedness and
complex geometry play no role.

## Literature checked on this date

1. Osamu Iyama and Dong Yang, *Silting reduction and Calabi--Yau reduction
   of triangulated categories*, Trans. Amer. Math. Soc. 370 (2018),
   7861--7898, DOI 10.1090/tran/7213, arXiv:1408.2678v5.
   Exact target: Conjecture 6.2, source `arxiv-source.tex`, lines 2024--2028.
   It has no admissibility hypothesis. The prior
   [source and citation audit](2026-09-11-085419-iyama-yang-rank-bound-already-follows-from-xi-zhang.md)
   records the general refutation deduced from Xi--Zhang's example,
   rather than an explicit rank-refutation theorem stated by Xi--Zhang.
2. Karin Erdmann, *Ext-finite modules for weakly symmetric algebras with
   radical cube zero*, J. Austral. Math. Soc. 102 (2017), 108--121,
   DOI 10.1017/S1446788716000331, arXiv:1511.01418v1.
   Section 4.1, source `arxiv-source.tex`, lines 759--820, gives exactly
   this algebra and these two-dimensional modules, with parameter
   lambda=1/t in our convention. Erdmann attributes the modules to
   Schulz, Section 4. Thus neither the algebra nor these modules is new.
   A separate one-page addendum exists, DOI 10.1017/S1446788716000793,
   journal page 161; the publisher identifies its type as Addendum.
   Its body has not been checked here. No classification theorem from
   Erdmann is needed for the independent proof above.
3. Kaito Kimura, *Thick subcategories over weakly symmetric algebras with
   radical cube zero*, arXiv:2609.05781v1, submitted September 5, 2026.
   Source `dominant_Gorenstein.tex`, main introduction theorem lines
   145--174, main classification lines 1187--1287, hereditary interpretation
   lines 1290--1312. This classifies thick module/stable subcategories
   for split weakly symmetric radical-cube-zero algebras. Our S is local,
   split and weakly symmetric, with Ext matrix [2], so the spectral-radius-2
   case applies. Its classification by syzygy-stable Serre subcategories
   in a regular hereditary model directly overlaps the orbit structure
   used here. It does not state the Iyama--Yang rank refutation or the
   derived Grothendieck-rank calculation in the checked source.

Sources are stored in `references/items/arxiv/<id>/source/`. Official links:
https://arxiv.org/abs/1408.2678v5,
https://arxiv.org/abs/1511.01418v1,
https://arxiv.org/abs/2609.05781v1,
https://arxiv.org/abs/2608.29044v1.
Addendum identification: https://doi.org/10.1017/S1446788716000793.

The new Erdmann forward-citation query was:

    uv run python tools/reference_citations.py arxiv:1511.01418v1 --json

Its output is `data/homological-implications/erdmann-ext-finite-forward-citations.json`:
Semantic Scholar returned 4/4 and OpenAlex 3/3, with five merged titles.
This found Kimura and the addendum. The prior Iyama--Yang audit had an
unresolved Semantic Scholar rate limit, so the literature coverage is
not exhaustive. Targeted public searches also found no explicit earlier
rank application of this quantum-exterior construction. This is a search
result, not a certification of publication novelty. Kimura's classification
must be compared explicitly in any future publication; the claim here is
an explicit derived-category application of classical modules.

## Noninjective K0 and no adjoints

The inclusion T->Db(S-mod) induces

    Z^(r+1) -> Z, (a,b_1,...,b_r) |-> 4a+2 sum_i b_i.

Consequently its kernel has rank r and its image is 2Z. For example,
[S]-2[C(t_1)] is nonzero in K0(T) but zero in the ambient Grothendieck
group. This follows directly from the basis above and composition lengths.

Neither a left nor a right adjoint to this inclusion exists: an adjoint
to the exact full triangulated inclusion is exact, and full faithfulness
would make its induced K0 map a left inverse. This contradicts the kernel.
Thus T is neither left nor right admissible.

## A perfect complex whose cohomology leaves T

Consider P=(S --right multiplication by x--> S), in degrees -1 and 0.
Since x^2=0, both its kernel and image are Sx=span{x,z}, and its cokernel
is S/Sx. Both cohomology modules are isomorphic to C(0), where x acts
by zero and y is one Jordan block of size two.

The module C(0) is nonprojective and Omega C(0)=C(0). It is stably
orthogonal on the right to every nonzero-parameter C(u). Indeed any map
C(u)->C(0) is a socle map. It factors through S: embed C(u) into S by
sending e to x-(u/q)y and f to z, and send 1 in S to a suitable scalar
multiple of the top generator of C(0). Since u/q is nonzero, the resulting
composition realizes every socle map. The same holds for every shift
of each selected generator, since its parameter stays nonzero.
Thus C(0) cannot belong to W, as its stable identity would vanish.
It follows that P belongs to per(S), hence to T, while neither cohomology
module belongs to T. Standard truncations do not preserve T.

Let F=T intersect S-mod. It is extension-closed, resolving and coresolving:
short exact sequences give stable triangles, and it contains all
projective-injectives. But it is not wide, by the cokernel of S --x--> S.
Nor is it a torsion class or torsion-free class: it contains S but not
its simple quotient or simple socle. The simple is excluded because
its presence in T would generate all of Db(S-mod), whereas T is proper.
These conclusions concern the standard heart and standard truncations;
they do not rule out arbitrary other t-structures on T.

## Classical generation versus strong generation

T has the classical generator G=S direct_sum C(t_1) direct_sum ...
direct_sum C(t_r). Here classical generation allows finitely many cones
for each object, without a common bound over all objects.

To prove this without an idempotent-completion ambiguity, let U=thick(G).
The hereditary ring k[w] splits every bounded complex into its cohomology
shifts. A finite-length w-primary module is a direct sum of k[w]/(w^n),
and each cyclic module is a finite iterated extension of k[w]/(w).
Thus W=tria(C(t_1),...,C(t_r)), even without adding summands.
Since U contains per(S), roofs between objects of U in the quotient
have their intermediate objects in U. Its quotient image is therefore
full and triangulated and contains all of W. For X in T choose Y in U
with QX isomorphic to QY. The functor Db(S-mod)->Db(S-mod)/U factors
through Q and kills Y, hence kills X. Since U is thick, X belongs to U.

Nevertheless W has no strong generator. For any candidate H, choose N
so that w^N kills all cohomology modules in all its components. Sums,
shifts and summands preserve this bound. In a triangle with cohomology
annihilated by w^a and w^b at the ends, the middle cohomology is killed
by w^(a+b), by the cohomology exact sequence. A bounded number of cones
therefore gives a uniform annihilation exponent. But k[w]/(w^L) belongs
to B for every L, contradicting any such uniform bound. The essentially
surjective quotient T->W would carry a strong generator to a strong
generator. Therefore T has no strong generator, and its Rouquier
dimension is infinite.

In contrast Db(S-mod) has Rouquier dimension at most two. For a bounded
complex X the radical filtration 0 subset J^2 X subset JX subset X
has three quotient complexes of semisimple modules. Each quotient splits
as a finite direct sum of shifts of the simple module. The two resulting
triangles put every X in the third generation layer of the simple.
Thus a thick subcategory of infinite Rouquier dimension occurs inside
an ambient derived category of Rouquier dimension at most two.

## Canonical implications

Extend claim 151 by the K0 kernel, nonadmissibility, standard truncation
failure, and classical/strong-generation distinction. The new consequences
have root-agent proofs only. Preserve the earlier independent audits for
the prerequisite construction, without attributing these extensions to them.
The owner-requested investigation retains this example as an interesting
construction. No new conjecture resolution is counted, and publication
novelty is not certified.
