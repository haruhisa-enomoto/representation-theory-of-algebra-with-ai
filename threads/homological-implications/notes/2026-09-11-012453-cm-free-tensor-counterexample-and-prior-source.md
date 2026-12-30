# A CM-free tensor counterexample already present in Kvamme's work

Date: 2026-09-11T01:24:53+09:00
Agent: /root, with /root/fresh_pool_selection
Status: refuted; exact prior witness in literature, independently proved/agent

## Statement and consequence

Hu--Luo--Xiong--Zhou conjectured that the tensor product of two finite-dimensional
k-algebras is CM-free if and only if both factors are CM-free. Here CM-free means
that every finitely generated Gorenstein-projective module is projective.
The formally labelled conjecture is in *Gorenstein projective bimodules via
monomorphism categories and filtration categories*, J. Pure Appl. Algebra 223
(2019), 1014--1039, DOI 10.1016/j.jpaa.2018.05.012,
[arXiv:1702.08669v3](https://arxiv.org/abs/1702.08669v3), local
`references/items/arxiv/1702.08669v3/source/arxiv-source.tex`, lines 898--902.
Lines 165--168 fix an arbitrary field and finite left modules. The paper is
an existing source branch of HI's Ringel survey, arXiv:2505.12637v1, whose
reference [HLXZ] occurs at source line 2383.

The conjecture is false over every field, including C: two split
four-dimensional factors have a sixteen-dimensional tensor product with a
three-dimensional indecomposable nonprojective Gorenstein-projective module.
The same algebra and module already occur in Kvamme's paper. This is a
selection correction, not a new resolution of the renewed campaign goal.
The elementary complete resolution below was obtained independently before
that source was read. It is retained with its provenance.

## 2. The two four-dimensional factors

Let A have k-basis e,f,a,b, with orthogonal idempotents e,f and identity e+f. The nonzero products involving radical generators and idempotents are

    ea=ae=a,   eb=bf=b,

and J=ka+kb satisfies J^2=0. Thus A is the radical-square-zero algebra on a loop a at e and one arrow b from e to f, using left-to-right concatenation. The explicit multiplication, rather than an implicit quiver convention, fixes all sides below.

The indecomposable LEFT projectives are

    P=Ae=span(e,a),   U=Af=span(f,b),

and the indecomposable RIGHT projectives are

    Q=eA=span(e,a,b),   V=fA=kf.

Write S_e,S_f for the corresponding simple modules on the indicated side.

## 3. Direct proof that A and A^op are CM-free

For LEFT modules, rad P=ka≅S_e and rad U=kb≅S_e. The minimal projective resolution of S_e is

    ... -> P --u-> P --u-> P -> S_e -> 0,

where u is right multiplication by a: u(e)=a and u(a)=0. Applying Hom_A(-,A) gives Q in every positive degree, with differential v given by left multiplication by a:

    v(e)=a,   v(a)=v(b)=0.

Consequently

    Ext_A^j(S_e,A) ≅ (ka+kb)/ka ≅ k
    for every j≥1.

Thus S_e is not Gorenstein-projective. Also Ω S_f=S_e, so S_f is not Gorenstein-projective. If M is any finite left Gorenstein-projective A-module, Ω M is semisimple because J^2=0. It is again Gorenstein-projective, and direct summands of Gorenstein-projectives are Gorenstein-projective. Since neither simple is Gorenstein-projective, Ω M=0 and M is projective. Therefore A is CM-free.

For RIGHT modules, S_f=V is projective and

    Ω S_e=ka+kb≅S_e+S_f.

To see S_e is not Gorenstein-projective, apply Hom_right-A(-,A) to its projective-cover sequence. One has

    dim Hom_right-A(S_e,A)=1,
    dim Hom_right-A(S_f,A)=2,
    Hom_right-A(Q,A)≅Ae=span(e,a).

Under restriction, the element e maps the two generators a,b of rad Q to a,b, while the element a maps both to zero. The restriction map has rank one, so

    dim Ext_right-A^1(S_e,A)=3−1=2.

Thus S_e is not Gorenstein-projective. For any finite right Gorenstein-projective M, its semisimple first syzygy can therefore contain only S_f, hence is projective. This makes M finite-projective-dimensional and Gorenstein-projective, therefore projective. Equivalently, since the kernel Ω M is projective, Ext^1(M,Ω M)=0 and its projective-cover sequence splits. Thus A^op is CM-free as well.

## Exact data

Over ANY field k, let A have basis e,f,a,b, identity e+f, orthogonal idempotents e,f, and

    ea=ae=a,   eb=bf=b,   J=ka+kb,   J^2=0.

All remaining incompatible idempotent products are zero. Thus A is the split four-dimensional algebra of a loop at e and an arrow e→f, with radical square zero. Both factors are CM-free by the elementary proof above.

Set

    Λ=A tensor A^op,       dim Λ=16,
    P=Ae=span(e,a),        Q=eA=span(e,a,b),
    R=P tensor Q=Λ(e tensor e^op),   dim R=6.

Q is regarded as a LEFT A^op-module. On P define the LEFT A-linear map u by right multiplication by a, so u(e)=a,u(a)=0. Its algebra dual on Q is the RIGHT A-linear map Y given by left multiplication by a:

    Y(e)=a,   Y(a)=Y(b)=0.

Let x=u tensor 1 and y=1 tensor Y on R, and d_+=x+y, d_-=x−y. Then x,y are commuting Λ-linear square-zero maps, so d_+d_-=d_-d_+=0 over every field.

## Exactness of the rank-one periodic complex

Identify R with Q+Q by the basis (e,a) of P. Then

    x(v,w)=(0,v),      y(v,w)=(Yv,Yw),
    d_+(v,w)=(Yv,v+Yw),
    d_-(v,w)=(-Yv,v−Yw).

Because Y^2=0, direct calculation gives

    ker d_+={(-Yw,w):w∈Q}=im d_-,
    ker d_-={(Yw,w):w∈Q}=im d_+.

For example d_-(v,w)=(-Yz,z) where z=v−Yw, and every z occurs by choosing w=0. The other equality is identical with signs reversed. Thus

    ... -> R --d_+-> R --d_--> R --d_+-> R --d_--> ...       (1)

is an exact two-periodic complex of finite projective LEFT Λ-modules. Both differentials have rank three. In characteristic two the two differentials coincide, and this is one-periodic.

## Exact algebra-dual complex

Finite-projective duality gives

    R^*=Hom_Λ(R,Λ)≅Q tensor P

as a RIGHT Λ-module. Under natural double-dual identifications, x^*=Y tensor 1 and y^*=1 tensor u. The second factor u is now the exact rank-one square-zero map. Using its basis (e,a), identify Q tensor P with Q+Q. Then

    x^*(v,w)=(Yv,Yw),      y^*(v,w)=(0,v),
    d_+^*(v,w)=(Yv,Yw+v),
    d_-^*(v,w)=(Yv,Yw−v).

Consequently

    ker d_+^*={(-Yw,w):w∈Q}=im d_-^*,
    ker d_-^*={(Yw,w):w∈Q}=im d_+^*.

For the first image equality, set z=Yw−v in d_-^*(v,w), giving (−Yz,z); the second uses z=Yw+v. These are actual algebra-dual Hom complexes, not vector-space duals. Hence (1) is totally acyclic.

## Nonprojective finite witness

Put M=coker d_+. Then dim M=3, and exactness identifies M with im d_-; it is therefore a Gorenstein-projective LEFT Λ-module. Its minimal projective resolution alternates the rank-one terms R and the displayed maps, so Ω^2 M≅M. Every map d_± has image in (rad Λ)R, since u(P)⊂JP and Y(Q)⊂QJ.

If M were projective, the sequence 0→im d_+→R→M→0 would split. Its nonzero kernel im d_+ would be a direct summand of R contained in (rad Λ)R, contradicting Nakayama's lemma. Thus M is nonprojective.

The top of R is the simple at (e,e), and im d_+ lies in rad R.
Thus M has the same simple top. A nontrivial decomposition of M would
decompose its top, so M is indecomposable.

In particular, for k=C, two split four-dimensional CM-free algebras A and A^op have a sixteen-dimensional tensor product with a three-dimensional nonprojective Gorenstein-projective module. This refutes Hu--Luo--Xiong--Zhou's formally labelled conjecture at arXiv:1702.08669v3, source lines898--902. The construction also works in characteristic two and uses no field specialization that trivializes the conjecture.

## Prior construction and date

Sondre Kvamme, *Gorenstein projective objects in functor categories*, Nagoya Mathematical Journal 240 (December 2020), 1--41, DOI 10.1017/nmj.2018.44. The publisher records online publication on 26 December 2018. The last arXiv version, 1801.05493v2, dated 16 January 2019, identifies itself as the final accepted version. The first arXiv version is dated 16 January 2018; its example was not compared here, so this note does not assign the witness to that earlier version.

The exact source is `references/items/arxiv/1801.05493v2/source/Gorenstein_projective_objects_in_functor_categories.tex`, Example with label `Example:11`, lines 1155--1236. The publisher HTML displays the same construction in its Example 49, including its final paragraph. Use the controlled TeX locator for mathematical citations.

Primary links:

- https://arxiv.org/abs/1801.05493v2
- https://www.cambridge.org/core/journals/nagoya-mathematical-journal/article/gorenstein-projective-objects-in-functor-categories/EAB2AB8AEFDD12D92E24C637725B459E

Lines 1155--1167 define the four-dimensional algebra Λ1 by the quiver 1→2 with arrow α and loop β at 2, and relations β²=βα=0. The source explicitly states that Λ1 is CM-free. Lines 1235--1236 set Λ2=Λ1^op and give the tensor-product module

    M1=0, M2=Q2=Λ2 e2, loop map s:Q2→Q2 nonzero and square zero.

It is explicitly shown to be Gorenstein-projective. Its failure to lie in the indicated relative subcategory proves nonprojectivity, since that subcategory contains all projectives (see lines 1146--1153 and the preceding discussion). Here Q2 has dimension three. No characteristic restriction is imposed.

The source does not explicitly announce that this example refutes the HLXZ conjecture, nor does this paragraph explicitly restate the opposite factor's CM-freeness. The latter elementary fact is verified independently above. The exact prior algebra and module therefore already furnish the conjecture's counterexample, regardless of whether the connection was highlighted in print.

## Exact identification with the independently produced witness

Use the explicit multiplication of the proof above:

    A=span(e,f,a,b), ea=ae=a, eb=bf=b, J=(a,b), J²=0.

Then Kvamme's e2,e1,β,α are our e,f,a,b. Both sources use left modules; the apparent arrow reversal is solely the distinction between left-to-right concatenation in our verbal description and the source's composition convention. The multiplication table fixes the identification.

Put P=Ae, Q=eA and R=P⊗Q. Then Λ2 e2=Q as a left A^op-module. With u:P→P right multiplication by a and Y:Q→Q left multiplication by a, set x=u⊗1 and y=1⊗Y. Our three-dimensional cokernel of x−y has the relation

    a⊗q=e⊗Yq.

The quotient is Q, with the left loop acting as +Y and with its natural right A-action. This is precisely Kvamme's module with s=Y. Our displayed cokernel of x+y has the opposite loop sign and is obtained by the first-factor automorphism a↦−a, with b,e,f fixed. In characteristic two the two versions coincide. Thus the witness agrees exactly up to this explicit algebra automorphism; it is not merely a related construction.


## Source and independent proof audits

The source's line 1167 has inconsistent injective indices. We do not use
that paragraph's module list as a proof of CM-freeness. The explicit Ext
calculations above establish both factors' CM-freeness; the displayed
complete resolution also verifies the tensor module directly.

/root/fresh_pool_selection found the four-dimensional factors and the
finite periodic tensor-dual construction. /root supplied the alternating
rank-one refinement. /root/last_layer_audit and
/root/dell_generator_cogenerator independently checked the exact conjecture,
both factor proofs, original and algebra-dual exactness, nonprojectivity,
and every-field scope. Root read the full proofs and both audit returns.
None of these statuses is owner-checked.

The forward-citation check on arXiv:1702.08669v3 retrieved all seventeen
OpenAlex-listed citing works and found Kvamme's exact construction.
Semantic Scholar returned HTTP 429, so combined coverage was partial.
There is no claim of an exhaustive novelty survey. The exact known witness
is sufficient to exclude this target from future resolution selection.

## Computation

Rust QPA 0.1.0 through Python checks the two consecutive maps, both zero
composites, both image--kernel equalities, and their actual algebra duals over
Q and F_2. The cokernel has dimension three, simple top, and is not projective.
The factor-simple Ext dimensions are also checked. This supports the symbolic
all-degree proof; the two coefficient checks alone do not assert every-field
scope. See the [computation record](../../../results/homological-implications/cm-free-tensor-witness.md).

## Canonical implications

Exclude the Hu--Luo--Xiong--Zhou CM-free tensor conjecture as already refuted.
The prior tensor product is split, so this correction holds at the intended
complex-field scope and uses no inseparable-field shortcut. Record the
independent complete resolution separately from the literature provenance.
No new goal resolution, classical-conjecture resolution, or publication
novelty is asserted.
