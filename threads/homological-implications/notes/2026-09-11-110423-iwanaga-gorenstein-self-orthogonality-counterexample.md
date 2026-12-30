# A simple self-orthogonal module of infinite projective dimension over a 2-Iwanaga–Gorenstein algebra

Date: 2026-09-11T11:04:23+09:00
Agent: /root
Status: proved/agent. The complete counterexample has passed an independent
proof audit by /root/last_layer_audit; the owner has not checked the proof.
The additional consequences in section 5 were checked by the constructing
agent. Rational QPA checks have the finite scope in the linked record.

## 1. Statement and exact conjecture

Let k contain an element q of infinite multiplicative order and let t≠0.
Define

    S=k<x,y>/(x²,y²,xy+qyx), z=yx,
    C=C(t): xe=tf, ye=f, xf=yf=0 on the basis e,f,
    G=S⊕C, B=End_S(G).

Here S and C are LEFT S-modules and endomorphisms multiply by ordinary
composition. Write F=Hom_S(G,−), which takes values in RIGHT B-modules,
and put P=F(S), Q=F(C), L=top Q. Then B is split basic and connected,
has dimension ten and two simple modules, and satisfies

    id(_B B)=id(B_B)=2,
    dim_k L=1,
    Ext_B^i(L,L)=0 for every i>0,
    pd_B L=∞.

This refutes Enomoto's Conjecture 4.8: every self-orthogonal module over
an Iwanaga–Gorenstein Artin algebra has finite projective dimension.
The exact source is Haruhisa Enomoto, *Maximal self-orthogonal modules
and a new generalization of tilting modules*, arXiv:2301.13498v2,
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
lines 912–915. The numbering is independently identified in Marczinzik,
arXiv:2303.10433v1, `source/arxiv-source.tex`, lines 167–173.
The representation-finiteness assumption of Enomoto's preceding corollary
is absent from this conjecture. Both papers use finitely generated right
modules. The preceding Question 4.7 is a different, already answered problem.

One may take q=2 and t=1 over Q, C, or any characteristic-zero field.
Algebraic closure and complex geometry play no role. Infinite order is used
throughout the resolution, so specialization to a finite field is not covered.

This is the same B and L as in the
[earlier full-rank construction](2026-09-11-101710-quantum-full-rank-self-orthogonal-counterexamples.md).
The new ingredient is the finite injective dimension of B. The quantum
algebra and parameter modules have classical antecedents documented in the
[literature comparison](2026-09-11-092657-rank-subcategory-literature-and-pathologies.md).
No novelty of those ingredients is asserted.

## 2. Elementary structure and the entire resolution of L

The basis of S is 1,x,y,z. The coefficient of z is a Frobenius functional,
so S is local and selfinjective. For u≠0 define S-linear maps

    π_u:S→C(u),       1↦e,
    j_u:C(u)→S,      e↦x−(u/q)y, f↦z,
    k_u:C(u)→S,      e↦z, f↦0.

Then ker π_u=j_(qu)(C(qu)) and Hom_S(C(u),S)=k j_u⊕k k_u.
If v≠t, Hom_S(C(t),C(v)) consists of the scalar multiples of the socle
map σ_(t,v), sending e to f and f to zero. An S-linear map nonzero on
the top forces v=t. Also End_S(C)=k id⊕k σ_(t,t) and

    π_v j_t=(v−t/q)σ_(t,v).

The Hom-space dimensions give dim B=4+2+2+2=10, dim P=6, dim Q=4.
Since S and C are indecomposable and nonisomorphic with residue
endomorphism fields k, B is split basic with two simples. Nonzero maps
between the summands make B connected, and dim L=1. The dual-Hom
identification gives

    D Hom_S(S,G) ≅ Hom_S(G,D(S_S)) ≅ P,

so P is also injective. Its simple top differs from L, hence Hom_B(P,L)=0.

The image of F(π_t):P→Q is rad Q. On the S component it is surjective;
on the C component its image is rad End_S(C), since t(1−q^(-1))≠0.
It gives a projective cover P→rad Q. Thus Ω_B²L=F(C(qt)).

For a≥1, q^a t≠t and q^a t−t/q≠0. The composition formula shows
that every map C(t)→C(q^a t) factors through π_(q^a t). Maps from S
also factor through this projective cover. Hence π_(q^a t) is a right
add(G)-approximation. Applying F gives an epimorphism from the
indecomposable projective P, hence a projective cover. Left exactness
identifies its kernel as F(C(q^(a+1)t)). Induction gives

    Ω_B^n L=F(C(q^(n−1)t)) for n≥2.                 (1)

Every displayed syzygy has dimension three and is nonzero. None is
projective, since the indecomposable projectives have dimensions six and
four. Thus pd_B L=∞. The entire minimal projective resolution of L
has Q in degree zero and P in every positive degree. Applying Hom_B(−,L)
proves Ext_B^i(L,L)=0 for every i>0.

## 3. A length-two resolution of the remaining left injective

Set P_l=Hom_S(S,G) and Q_l=Hom_S(C,G), the indecomposable LEFT
B-projectives. Identify P_l with G by evaluation at 1. The left injective
at C is I_l=D Hom_S(G,C)=DQ. Let ℓ:C→k extract the coefficient of f.
Define

    φ:G→I_l,      φ(g)(a)=ℓ(a(g)) for a:G→C.

This is B-linear: φ(bg)(a)=φ(g)(ab), with composition on the right.
Write g=(s,c), s=s_0+s_x x+s_y y+s_z z. The maps S→C force
s_0=0 and t s_x+s_y=0 when φ(g)=0. The identity and socle map
in End_S(C) force c=0. Consequently φ is surjective and

    ker φ=span{x−ty,z}⊕0.

Put h=x−ty. Left multiplication by h on G is B-linear because every
element of B is S-linear. Its image is ker φ: hC=0 and hS=span{h,z}.
Its kernel consists of all g∈G with hg=0. Evaluation at e identifies this
kernel with Hom_S(C,G)=Q_l, since C≅S/S(x−ty). Equivalently this
injection is Hom_S(π_t,G). We obtain an exact sequence of left B-modules

    0→Q_l→P_l --h·→ P_l --φ→ I_l→0.               (2)

Both projective differentials are radical. The first corresponds to π_t
between distinct indecomposable summands of G; the second corresponds
to the noninvertible right multiplication r_h:S→S under
P_l=Hom_S(S,G). Thus (2) is minimal and pd(_B I_l)=2.

The other left injective is DP and is projective because P is right
injective. Therefore

    pd(_B D(B_B))=2, hence id(B_B)=2.              (3)

For an independent right-module calculation, the
[full audit](2026-09-11-110423-iwanaga-gorenstein-independent-audit.md)
constructs I_C=D Hom_S(C,G) and proves its minimal resolution

    0→Q --F(j_t)→ P --F(r_b)→ P→I_C→0,
    b=x−(t/q²)y.                                 (4)

This obtains id(_B B)=2 directly, without using (2).

## 4. An anti-duality verifies the other side

There is an involutive anti-automorphism τ of S with

    τ(x)=ty, τ(y)=t^(-1)x, τ(z)=z.

It preserves the relations. The resulting duality on left S-modules is
ΔM=DM, with (aψ)(m)=ψ(τ(a)m). In ΔC use e'=f*, f'=e*.
Then xe'=tf', ye'=f', so ΔC≅C. Also ΔS≅S, since S is local
Frobenius. Explicitly, if η extracts the coefficient of z, the map
s↦[m↦η(τ(s)m)] is an S-linear isomorphism S→ΔS. Thus ΔG≅G.
Applying Δ to endomorphisms gives B≅B^op, preserving the two primitive
summand labels. Combining this with (3) proves

    id(_B B)=id(B_B)=2.

Together with (1), this completes the refutation of Conjecture 4.8.

## 5. Further consequences and the classical conjectures

The regular Ext obstruction can be computed in all degrees. The degree-n
differential of the minimal resolution of L, for n≥2, is
F(r_(x−q^(n−2)t y)). Under Hom_B(P,Q)≅C(t), precomposition acts as
left multiplication by x−q^(n−2)t y. Its coefficient on e↦f is
t−q^(n−2)t. The first coefficient is zero and all subsequent ones are
nonzero. The initial map Hom_B(Q,Q)→Hom_B(P,Q) is surjective.
Since P is injective, it follows that

    Ext_B^i(L,B) ≅ k if i=2, and 0 if i>0, i≠2.   (5)

Thus L fails the regular-Ext hypothesis of Auslander–Reiten. Its
Gorenstein-projective dimension is exactly two: the upper bound follows
from B being 2-Iwanaga–Gorenstein and the lower bound from (5).

Let X=Ω²L=F(C(qt)). It is Gorenstein-projective and nonprojective.
Its degree-i projective differential is F(r_(x−q^i t y)) for i≥1.
Under Hom_B(P,X)≅C(qt), the first cochain differential is zero and all
later ones have the same one-dimensional image and kernel kf. Hence

    Ext_B^1(X,X)≅k, Ext_B^i(X,X)=0 for i≥2,
    Ext_B^i(X,B)=0 for i>0.                        (6)

Taking two syzygies destroys self-orthogonality; it does not give a
counterexample to the Gorenstein-projective conjecture. The distinct
parameters in (1), recovered by restriction to the S idempotent, show X
is not periodic. This places B outside Marczinzik's positive theorem for
periodic maximal Cohen–Macaulay modules.

Write D_sg(B)=Db(mod-B)/Kb(proj-B). In this quotient L≅X[2]. The
stable category of Gorenstein-projectives identifies with D_sg(B), so

    Hom_D_sg(B)(L,L[1])≅k.

Thus the simple exceptional module L acquires a nonzero positive
self-map after passage to the singularity category.

By GARC(B)⇒IGSO(B), already recorded in claim 22, B also fails the
numerical generalized Auslander–Reiten conjecture: L satisfies
Ext_B^i(L,L⊕B)=0 for i>2 but pd_B L=∞. That universal conjecture
already has literature counterexamples (claim 17); this is not a second
new resolution. The ordinary finitistic dimension of B is two, from its
Gorenstein dimension, and Gorenstein symmetry holds for B. B is not
selfinjective, so this does not refute Tachikawa II.

The module P⊕L in claim 152 remains faithful, full-rank, self-orthogonal
and not Wakamatsu tilting. The new ambient Gorenstein property does not
make it a counterexample to the conjecture about Wakamatsu tilting modules
over Iwanaga–Gorenstein algebras. No remaining classical conjecture is
claimed resolved here.

## 6. Source and prior-resolution audit

An internal search of the relevant ledgers, claim catalogs and notes found
no prior refutation of Conjecture 4.8; claims 21–23 record its implications
and positive strata. It is formally labelled Conjecture in Enomoto's paper
and is eligible for the owner's freely pivoting goal.

The official arXiv records checked on September 11 still have
2301.13498v2 and 2303.10433v1 as the latest versions. Enomoto's
[current questions page](https://haruhisa-enomoto.github.io/questions/)
still lists the unrestricted question.

René Marczinzik, *On self-orthogonal modules in Iwanaga–Gorenstein rings*,
Annals of Representation Theory 1(1) (2024), 67–70,
[doi:10.5802/art.4](https://doi.org/10.5802/art.4), proves the assertion
when every indecomposable nonprojective maximal Cohen–Macaulay module
is periodic. The exact statement and proof are in arXiv:2303.10433v1,
`references/items/arxiv/2303.10433v1/source/arxiv-source.tex`,
lines 176–179 and 206–234. It covers CM-finite and representation-finite
cases, but not the aperiodic X above.

The forward-citation helper successfully paginated Semantic Scholar and
OpenAlex for Enomoto's paper, returning seven deduplicated works.
Marczinzik's paper initially encountered a Semantic Scholar HTTP 429;
a complete retry returned one citing work. The
[source and computational manifest](../../../results/homological-implications/quantum-ig-self-orthogonality.md)
preserves the commands and provider reports. The seven leads were checked
in their local arXiv sources; current versions were checked on arXiv:

- Liu–Feng–Gao, 2604.10118v1: projectively Wakamatsu tilting under
  one-point extensions, `source/4PWT-___2.tex`, lines 88–149.
- Chang–Tang, 2608.20722v1: full-rank conjecture counterexamples already
  used in claim 152; their displayed witnesses have finite projective
  dimension. No IGSO refutation was found.
- Sun–Zhao–Zheng, 2507.09286v1: stable-equivalence transport,
  introduction and theorem statements in `source/Stable_equialences.tex`.
- Divaani-Aazar–Fallah–Tousi, 2407.06353v3: Wakamatsu tilting and
  GARC implications, `source/On_the_Wakamatsu_tilting_conjecture.tex`,
  lines 274–280 and 337–380. The cited counterexample concerns GARC.
- Chang, 2412.13971v3: gentle algebras, `source/arxiv-source.tex`,
  lines 733–747, explicitly applies Marczinzik's positive theorem.
- Marczinzik, 2303.10433v1, as matched above.
- Chen–Hu, 2209.11627v1: resolving dualities,
  `source/arxiv-source.tex`, lines 161–245.

Targeted public searches with Enomoto, Conjecture 4.8, self-orthogonality,
Iwanaga–Gorenstein, counterexample, and quantum exterior found no prior
refutation. These searches and citation graphs do not certify publication
novelty or exhaustive coverage. No matching prior resolution was located.

## Canonical implications

Claim 153 records the counterexample at proved/agent and changes universal
IGSO to refuted. The implication arrows in claims 21–22 and 58 remain valid
conditionals; their weaker conclusions are not refuted merely because IGSO
fails. Claim 152 remains needed for its full-rank and extension assertions.

This independently audited refutation completes the renewed free goal
after FAC and Li Conjecture 3.16. It is the third resolution in the broadened
campaign; the earlier classical count stays one. The proof is not
owner-checked. No manuscript or new thread is created by this checkpoint.
