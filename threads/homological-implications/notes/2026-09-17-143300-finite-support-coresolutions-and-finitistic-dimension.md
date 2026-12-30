# Finite-support coresolutions and finitistic dimension

Date: 2026-09-17T14:33:00+09:00
Agent: /root
Status: proved/agent; checked by the constructing agent, without independent audit
Scope: finite right modules over Artin algebras over each fixed commutative artinian base R; in particular finite-dimensional algebras over each fixed field

## 1. The new implication and its restriction

Universal FDC implies the following restricted version of the
finite-cogenerator assertion considered in the
[preceding BC transfer](2026-09-17-141951-boundedness-controls-relative-injectives-without-a-cogenerator.md):

Let E be an extension- and summand-closed finite-module subcategory
with an Ext-progenerator P and enough Ext-injectives. Suppose one
E-injective coresolution of P has terms of finite projective dimension
in E. Then E has a finite Ext-injective cogenerator I with |I|=|P|.
Moreover Hom(P,I) is a classical tilting module over End(P).

The projective dimension here is intrinsic to E. Equivalently it is
the ordinary projective dimension of Hom(P,I^j) over End(P), for the
terms I^j of the chosen coresolution. It is not ambient pd_A(I^j).
It suffices that every relative injective has finite intrinsic pd,
but that stronger hypothesis is unnecessary. No uniform pd bound is
assumed, and no functorial finiteness is required.

In fact, arbitrarily long finite initial coresolutions with such terms
suffice; they need not extend to one common infinite coresolution.
If d=findim(mod-End(P)), the proof only uses the first d+1 injective
terms of one coresolution.

This adds an FDC implication to a specified restriction of the
finite-cogenerator question. It does not prove FDC=>unrestricted PIC,
FDC=>unrestricted BC, or PIC=>finite-cogenerator existence.

Two ingredients separate the issues:

1. A local finite finitistic dimension produces a finite tilting module
   inside the injective family from the given finite-pd coresolution.
2. Universal ARC, a consequence of universal FDC, prevents the family
   from containing any further objects. More generally, ARC suffices
   to turn any finite-support coresolution into a finite cogenerator,
   without a pd hypothesis; rank equality in that generality still
   requires PIC.

## 2. Wakamatsu subcategories and support

We first work over an Artin algebra B. Let W be a full additive,
summand-closed self-orthogonal subcategory of mod-B. Self-orthogonality
means Ext_B^i(W,W')=0 for all W,W' in W and i>0. Assume there is a
proper W-coresolution of B, written as short exact sequences

    0 -> K_j -> W^j -> K_(j+1) -> 0,   j>=0, K_0=B,       (1)

where W^j belongs to W and Ext_B^{>0}(K_j,W)=0 for every j.
These are the properties of a Wakamatsu tilting subcategory needed
here. No finite additive generator for W is assumed.

The support of (1) is the set of indecomposable summand types appearing
in all its terms W^j. Finite support means containment of all W^j in
add(W_0) for one finite W_0 in W. It does not mean that (1) terminates.

**Finite-support criterion.** If MSOC_R(B) holds, then W has a finite
additive generator if and only if some proper W-coresolution of B has
finite support. In the forward direction every such coresolution has
finite support. Thus this criterion holds under universal ARC by claim
177. Alternatively, fixed PIC_R(B) implies the same criterion and
also gives that the generator has |B| summand types.

Indeed, a finite support sum W_0 is a Wakamatsu tilting B-module by
(1). For every Y in W, the module W_0 direct_sum Y is self-orthogonal.
MSOC_R(B) forces Y in add(W_0). For the alternative PIC proof, the
same module is itself Wakamatsu tilting: (1) is a proper coresolution
also with respect to Y, since all K_j are perpendicular to all W.
PIC applied to W_0 and W_0 direct_sum Y gives equal rank |B|, hence
Y in add(W_0). The converse is immediate.

This identifies the PIC-only gap as existence of finite support.
PIC's ordinary statement does not supply that existence.

## 3. The local finitistic-dimension theorem

**Theorem.** Suppose findim(mod-B)=d is finite and the first d+1 terms
W^0,...,W^d in one coresolution (1) have finite pd_B. Then there is a classical tilting
module T in W with pd_B T<=d and

    {Y in W : pd_B Y is finite} = add(T).                 (2)

There is therefore a terminating proper W-coresolution of B. If all
terms of the original coresolution have finite pd, that coresolution
also has finite support. If every member
of W has finite pd, then W=add(T) without assuming ARC or PIC.
If instead MSOC_R(B) holds, W=add(T) without any pd assumption on
the other members of W.

To prove this, K_0,...,K_(d+1) have finite pd by induction in (1).
Finitistic dimension bounds each of them by d. The first d sequences, followed
by dimension shifting in the second variable, give

    Ext_B^1(K_(d+1),K_d)
       = Ext_B^(d+1)(K_(d+1),B) = 0.                    (3)

The shifting uses Ext_B^{>0}(K_(d+1),W^j)=0, which is part of
properness. At d=0 no shifting is needed; the last group already
vanishes because K_1 is projective. Thus the sequence at j=d splits,
and K_d is a summand of W^d. Consequently

    T=W^0 direct_sum ... direct_sum W^(d-1)
      direct_sum K_d                                    (4)

belongs to W, has finite pd at most d, and is self-orthogonal.
For d=0 set T=K_0=B. Truncating (1) at K_d gives a finite
add(T)-coresolution of B, still proper with respect to all W because
its successive cokernels are the original K_j. Hence T is classically tilting.

Every finite-pd Y in W is compatible with T: both mixed positive
Ext families vanish. A finite-pd module compatible with a classical
tilting module belongs to its additive closure, by the lemma below.
This proves (2). The final MSOC assertion follows since T is itself
Wakamatsu tilting. Notice the quantifiers: local FDC(B) alone gives
(2); eliminating possible infinite-pd members uses the additional
MSOC hypothesis, or the hypothesis that all members have finite pd.

For W=add(U), where U is a finite-pd Wakamatsu module, (2) gives
add(U)=add(T), recovering the classical fixed FDC=>WTC implication.
The new formulation permits W to have infinitely many types and only
requires finite pd for the indicated finite initial segment.

## 4. Finite-pd compatibility with a tilting module

Let T be classical tilting and let Y have finite pd, with
Ext_B^{>0}(T,Y)=Ext_B^{>0}(Y,T)=0. Put Delta=End_B(T).
Under the classical tilting equivalence, RHom_B(T,Y) is the ordinary
module N=Hom_B(T,Y). It is perfect over Delta because Y is perfect
over B, and

    Ext_Delta^i(N,Delta)=Ext_B^i(Y,T)=0,   i>0.

A finite module of positive finite projective dimension p over an
Artin algebra has nonzero Ext^p into the regular module. For example,
if this top Ext vanished, the last map in a minimal finite projective
resolution would split: surjectivity of Hom(P_(p-1),Delta)->Hom(P_p,Delta)
also gives a retraction after taking a finite sum containing P_p.
This contradicts minimality. Thus N is projective. The inverse tilting
equivalence gives Y in add(T).

This lemma requires finite pd of Y. Dropping that hypothesis would
assert a maximal-self-orthogonality statement of ARC strength; it is
not used without the hypothesis in Section 3.

## 5. An explicit obstruction when support is infinite

There is a useful contrapositive that does not assume FDC or ARC.
Suppose all W^j in (1) have finite pd and its support is infinite.
Then all K_n are finite modules of finite pd and

    pd_B K_n >= n,   for every n>=1.                     (5)

For otherwise pd K_n<=n-1 for some n. The same calculation as (3),
now with d=n-1, splits the sequence
0->K_(n-1)->W^(n-1)->K_n->0. The module

    T=W^0 direct_sum ... direct_sum W^(n-2)
      direct_sum K_(n-1)

is then a classical tilting module in W. Every W^j has finite pd and
is compatible with T, so Section 4 puts all W^j in add(T). This
contradicts infinite support. Zero cokernels are also excluded by
the same argument. Thus (5) holds and explicitly witnesses
findim(mod-B)=infinity.

Under universal ARC, an infinite W forces every proper regular
coresolution to have infinite support by Section 2. If even one of
these coresolutions has finite-pd terms, (5) therefore gives a
sequence of finite modules witnessing failure of FDC at B.
This is a conditional construction, not a constructed counterexample.

## 6. Application to the finite-cogenerator question

Return to E and P from Section 1, and put B=End_A(P) and
F=Hom_A(P,-). The exact-category Morita embedding identifies E with
a resolving subcategory of mod-B and preserves intrinsic Ext. It also
gives

    pd_E X = pd_B F(X),                                  (6)

including infinity: a projective E-resolution becomes a B-projective
resolution, and a projective syzygy in the image reflects projectivity
back to E. Define W=F(I(E)), including additive closure. It is
self-orthogonal, and applying F to an E-injective coresolution of P
gives exactly (1), proper with respect to every member of W.

Under universal FDC, the algebra B has finite finitistic dimension.
The finite intrinsic pd of the chosen coresolution terms is (6), so
Section 3 produces a classical tilting T in W. Universal FDC implies
universal ARC, hence MSOC_R(B), by the existing implication map.
Therefore W=add(T). Full faithfulness lifts T to an Ext-injective I
in E, all relative injectives belong to add(I), and enough injectives
makes I a finite Ext-injective cogenerator. Finally

    |I|=|T|=|B|=|P|.

The same proof works if finite-pd injective initial coresolutions of
P exist to every finite length: choose one with d+1 injective terms,
where d=findim(mod-B), and extend it using enough injectives. Only
that initial segment enters the construction of T. No compatibility
between initial coresolutions chosen for different lengths is needed.

There are two useful sharper local statements. First, if every relative
injective has finite intrinsic pd, FDC_R(B) alone gives this conclusion
by (2). Second, for the weaker hypothesis on only one coresolution,
FDC_R(B) together with MSOC_R(B), or with PIC_R(B), suffices; the
finite-support criterion applies in the PIC case.

The unrestricted finite-cogenerator question remains open. One cannot
assume that a relative injective coresolution has finite-pd terms, or
that PIC supplies finite support. No arrow from C to unrestricted PIC
or from PIC to BC follows from this proof.

## 7. Literature comparison

The local catalog was checked before focused public discovery.
The ordinary FDC=>WTC theorem is Mantese--Reiten, *Wakamatsu tilting
modules*, Journal of Algebra 278 (2004), 532--552, Proposition 4.4(i).
Its exact Artin-algebra source check is retained in the
[initial implication note](2026-07-20-211534-initial-implication-map.md#2-fdc-implies-wtc).
The splitting calculation (3) generalizes that familiar mechanism;
it is not claimed as a new dimension-shifting method.

Haruhisa Enomoto, *Classifying exact categories via Wakamatsu tilting*,
[arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3), local
`references/items/arxiv/1610.07589v3/source/arxiv-source.tex`,
lines 287--318, 419--448 and 708--724, supplies the Morita embedding,
the resolving-image statement and the Wakamatsu subcategory of
relative injectives. These are the exact inputs to Section 6.

A related source was fetched and read: Jian Wang, Yunxia Li and
Jiangsheng Hu, *When the kernel of a complete hereditary cotorsion pair
is the additive closure of a tilting module*,
[arXiv:1812.03498v2](https://arxiv.org/abs/1812.03498v2), Journal of
Algebra 530 (2019), 94--113. Local
`references/items/arxiv/1812.03498v2/source/arxiv-source.tex`,
lines 188--197 discuss tilting kernels of complete hereditary cotorsion
pairs in all modules, using Add and arbitrary coproducts. Lines
779--802, theorem labelled `prop2017081202` and its proof, concern a
fixed Wakamatsu module omega and use the same final splitting pattern.
Those passages do not themselves state the present finite-module
family theorem with a single finite-pd regular coresolution.

The deductions here are recorded as proved/agent. They have no independent
audit or certified publication novelty, and do not settle a named
conjecture. No numerical experiment or data output is involved.

## Canonical implications

Extend claim 2 with the local Wakamatsu-subcategory theorem and the
restricted universal FDC consequence. Claim 19 links the finite-support
criterion and retains the distinction from the unrestricted BC/PIC
questions. Update the implication map, ledger and the conditional
coverage of ENO-004. No new claim entry, thread, campaign or manuscript
edit is needed.
