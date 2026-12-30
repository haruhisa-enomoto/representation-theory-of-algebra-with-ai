# Triangular matrices over prime-power rings have representation dimension three

Date: 2026-09-12T09:44:36+09:00
Agent: /root

Status: proved/agent; not owner-checked.

The answer obtained for AUS-012 is

  repdim T₂(Z/pⁿZ)=3 for every prime p and every n≥4.

The new argument proves the upper bound three over D/(πⁿ) for every
discrete valuation ring D, with uniformizer π, and every n≥2.
The lower bound in the stated prime-power range is already in
Auslander’s source. All modules are finitely generated. We use the
morphism category of modules over a commutative ring to model
left modules over its lower triangular matrix ring. Endomorphism
rings can be replaced by their opposites without changing finite
global dimension.

## The finite generator

Set U_a(D)=D[t]/(t^a), U_0=0, and write [a,b,c] for
the morphism U_a→U_b, 1↦t^c. When a or b is zero, write c=0.
Write H_n(D;t) for the following list of distinct summands:

- [l,0,0], [0,l,0] for 1≤l≤n;
- [n,n,0], [1,1,0], [n,n−1,0];
- [i+j+1,i+2,1] for i,j≥0, i+j≤n−2;
- [i+2,i+j+1,j] for i≥0,j>0,i+j≤n−2.

Duplicate triples are removed. These are nonzero monomial maps between
cyclic modules, or stalks. They are pairwise nonisomorphic indecomposables
over every field, as proved below. For R=D/(πⁿ), write H_n(R;π)
for the same list with U_a=R/(π^a) and maps given by powers of π.
The notation H_n without parameters in the next section means H_n(k;t).
The stalks [n,0,0], [0,n,0] and identity [n,n,0] make this module
a generator-cogenerator for T₂(k[t]/t^n).

We use the following form of Auslander's approximation criterion.
For a generator-cogenerator M over an Artin algebra Λ, the inequality
gl.dim End_Λ(M)≤3 is equivalent to the existence, for each X, of
a short exact sequence 0→M_1→M_0→X→0 with both M_i in add M,
remaining exact under Hom_Λ(M,−). For the forward implication,
an injective copresentation of X makes Hom(M,X) a second syzygy
over End(M), hence of projective dimension at most one. Applying
Hom(M,−) to a right add M approximation then gives a projective
kernel, and the full faithful Hom functor identifies its source
as an object of add M. Conversely every module over End(M) has
a projective presentation induced by a map between objects of
add M; its second syzygy is Hom(M,K) for the kernel K of that
map and therefore has projective dimension at most one.

## From the Holm–Hu generator to the morphism category

Holm–Hu (math/0505477v1) construct M_{n−2} over
A=k[x,t]/(x²,t^n,xt^{n−1}) with gl.dim End_A(M)≤3.
In their notation the modules, with D A_i^j denoting the field dual,
have x-gradings with degree-zero and degree-one parts given by

  A_i^j=[i+2,i+j+1,j], D A_i^j=[i+j+1,i+2,1],
  U_i=U_{i+1} with x=0, X=[1,1,0].

Let S=k[x,t]/(x²,t^n). Its socle is k xt^{n−1}.
The coefficient of xt^{n−1} gives a symmetrizing form, so S is
self-injective and its simple socle is essential.
Every finite S-module is a sum of copies of S and an A-module:
if the socle acts nontrivially, a map S→X nonzero on its essential
socle is injective and splits since S is injective. Repeat.
Consequently G=S⊕M satisfies gl.dim End_S G≤3. Indeed an
add M approximation resolution of an A-module of length one is
also Hom_S(G,−)-exact, since Hom_S(S,−) is exact.

Let gr S denote finite Z-graded S-modules with deg x=1, deg t=0.
The full subcategory W supported in degrees 0,1 is mod T₂(k[t]/t^n).
Its inclusion i has left adjoint

  L(N)=(N_0/xN_{−1} → N_1).

The induced arrow is well-defined because x²=0. A graded map
N→iX kills xN_{−1} in degree zero, which proves the adjunction.

For X∈W take a graded right approximation G_0→iX by finite sums
of shifts of G, using all homogeneous components of maps G→iX.
It is epic and is a right add G approximation after forgetting
the grading. Its kernel K is in add G by gl.dim End_S G≤3.
It is also a graded summand of finitely many shifts of G: decompose
an ungraded splitting K→G^m→K into homogeneous components and
take the degree-zero part of the identity. Pair components of
degrees d and −d to give a graded splitting through a finite sum
of shifts.

L preserves this short exact sequence: in degree −1, K→G_0 is
an isomorphism, so the submodules xK_{−1} and x(G_0)_{−1}
coincide under K_0⊆(G_0)_0. Thus

  0→LK→LG_0→X→0

is exact. Adjunction makes its last map an approximation by the
images of shifts of G. These images have additive closure add H_n:
for a two-term summand f:U_a→U_b, the three possible images are
f itself, (coker f→0), and (0→U_a). Cokernels are cyclic, and
the U_i already provide every stalk. Hence gl.dim End H_n≤3.

## Hom base change

Let D be a DVR with uniformizer π and residue field k.
Use the same triples over D[t], and put E=End(H_n(D;t)). Each U_a
is finite free over D and killed by t^n. For two triples f:U_a→U_b
and g:U_c→U_d, their Hom space is the kernel of

  δ: Hom(U_a,U_c)⊕Hom(U_b,U_d)→Hom(U_a,U_d),
     (v,w)↦gv−wf.

Every Hom of cyclic modules is a cyclic truncated D[t]-module.
The two images of δ are powers-of-t submodules of its single
cyclic target. Hence coker δ is D-free and t-nilpotent.
The same holds for the image and kernel. This proves Hom
commutes with reduction by π and by z=t−π: π is regular on
these D-free modules, and z is regular since t is nilpotent and
π is regular. The component Hom spaces specialize to the correct
cyclic Hom spaces by Hom(U_a,U_c)=t^{max(c−a,0)}U_c.
These identifications respect composition. Therefore

  E/πE ≅ End H_n(k;t),
  E/zE ≅ End H_n(D/(π^n);π).

## Split simple lattices

Let F=Frac D. Over F an endomorphism of [a,b,c] is a pair (u,v)
of truncated polynomials satisfying t^c(u−v)=0 in U_b.
Since c<b for a nonzero arrow, their constant terms agree. Such
an endomorphism is invertible exactly when this common constant
is nonzero; pairs with zero constants form a nilpotent ideal.
Thus each nonzero-arrow triple is indecomposable with residue F.
Stalks have the same residue F. The triples are pairwise nonisomorphic
(source length, target length and image length determine them).
The semisimple quotient of E⊗F is therefore F^m, obtained from
the diagonal constant terms. Its restriction to E has image D^m.
Let N be its kernel. Since E is D-free and N⊗F is a nilpotent
radical, N itself is nilpotent. Also t∈N. Thus E/N=D^m,
and the m rank-one modules L_i=D obtained from these quotient
coordinates specialize to all simples of E/πE and of E/zE.
For the latter, π=t∈image N, so its semisimple quotient is k^m.

## Projective dimensions under specialization

Since gl.dim E/πE≤3, pd_E L_i≤3. Here is the lifting argument.
Take three steps of a finite free E-resolution of L_i. All its
syzygies are D-free; reduction modulo π is exact. The third
syzygy modulo π is projective over E/πE. The coordinate idempotents
e_i of E lift all the indecomposable projectives of E/πE, so lift
that projective to a direct sum P of modules Ee_i.
Lift the isomorphism P/πP→K/πK to a map P→K. It is onto by
Nakayama; D-flatness of K shows its kernel reduces to zero, so
the kernel is zero by Nakayama. Thus K is projective.

Finally z=t−π is regular on E, every finite projective E-module,
every D-free syzygy, and L_i. Reducing these length-three
projective resolutions modulo z remains exact. It follows that
every simple E/zE-module has projective dimension at most three.
Thus gl.dim End H_n(D/(π^n);π)≤3.

The ring R=D/(πⁿ) is self-injective: its ideals are (π^a), and
any map (π^a)→R sends π^a to an element of (π^a), so it extends
to R. Baer's criterion applies. The indecomposable projectives
of its morphism category are (R→R) and (0→R), and the
indecomposable injectives are (R→0) and (R→R). All belong
to H_n(R;π), which is therefore a generator-cogenerator.

Taking D=Z_(p) yields repdim T₂(Z/p^n)≤3 for all n≥2.
For n≥4 Auslander's source already gives the lower bound 3.
Therefore repdim T₂(Z/pⁿZ)=3 for every prime p and n≥4.

## Literature and verification scope

The load-bearing literature input is Thorsten Holm and Wei Hu,
*On the representation dimension of rank 2 group algebras and related
algebras*, [arXiv:math/0505477v1](https://arxiv.org/abs/math/0505477v1),
published as *The representation dimension of k[x,y]/(x²,yⁿ)*,
Journal of Algebra 301 (2006), 791–802,
[DOI 10.1016/j.jalgebra.2005.11.037](https://doi.org/10.1016/j.jalgebra.2005.11.037).
The local source is
`references/items/arxiv/math-0505477v1/source/holm-hu-23-05.tex`.
Lines 328–349 define the socle quotient; lines 387–521 give the
module diagrams and M; lines 1243–1249 assert the endomorphism-ring
bound established in the proof. The module diagrams on PDF page 6
were checked visually using the repository rendering helper.
This literature theorem is over a field. The graded truncation and
DVR specialization arguments above are separate agent arguments.

The original question is Maurice Auslander, *Representation dimension
of Artin algebras* (1971), question (b), retyped PDF pages 69–70,
AUS-F093. The preserved derivative
`references/derived/text/benson-auslander-m-representation-dimension-of-artin-algebras-retyped.txt`,
lines 4142–4158, gives the alternatives three and four for every
prime p and n≥4. Page 70 was visually checked against the source.
This includes the lower bound used here; the new proof supplies
only the missing upper bound three.

The source title was queried with `tools/reference_citations.py`.
OpenAlex resolved the Auslander work as W3044174815, dated 1995 in
that provider, and returned all 274 records, merged to 266 works.
Semantic Scholar returned HTTP 429. Thus this was a partial provider
audit, with a bibliographic edition/date discrepancy, not an
exhaustive current-status certificate. Focused searches for the
prime-power and mixed-characteristic question found Ringel’s
[2008 problem list](https://www.math.uni-bielefeld.de/~sek/2008/problems.html)
and no exact later settlement. The Holm–Hu DOI query completed
OpenAlex pagination; its two records merged to Bergh–Oppermann’s
*Cohomology of twisted tensor products*. That paper’s graded
quantum-complete-intersection observation does not itself treat
mixed-characteristic triangular matrix rings. An earlier direct
arXiv-only OpenAlex query failed to identify a target; its output
is retained alongside the successful DOI query.

QPA checks are supplementary tests of the displayed generator over
F₂. They do not compute over Z/pⁿ and do not prove the unrestricted
statement. The equal-characteristic checks at exponents two and
three completed with endomorphism dimensions 56 and 169 and global
dimension three. The exponent-four check completed by QPA’s direct resolutions of
all eighteen simple End modules: the endomorphism dimension is 518,
and all simple projective dimensions are at most three, with five
equal to three. A slower endomorphism-presentation run was terminated
after this complete direct check. The
[computation record](../../../results/auslander-questions/triangular-dvr-generator.md)
gives commands, exact scope, output paths and engine provenance.

## Canonical implications

AUS-012 is resolved by an agent proof with answer three at its full
prime-power scope. The explicit finite generator gives the upper
bound over every quotient D/(πⁿ) of a discrete valuation ring,
for n≥2. Its proof depends on the checked Holm–Hu theorem over
fields, together with the separate graded and integral arguments
above. The conclusion is not merely a field-specialization result
or a finite computation.

This resolves the freely selected problem required by the current
Auslander pool goal. AUS-036 remains unresolved. No owner-check or
claim of exhaustive literature priority is asserted.
