# Six crossed cores for the two-vertex base

Date: 2026-10-13T18:53:54+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked

## Scope and notation

Fix, over any field k,

    S=k(0 --a--> 1 --b--> 0)/(ba),
    B=S/(ab)=k(0 ⇄ 1)/(ab,ba).

Consider all finite crossed bimodule maps h:M→S with image k·ab and
with e_1 soc(_B ker h)=0. Write K=ker h. This is the branch in which
the left negative socle omits vertex 1; it does not classify the other
missing vertex or arbitrary crossed bases. S has global dimension two,
so the contexts [[S,S],[M,S]] preserve both dg dual-perfection tests.

The result below describes the **actual crossed data**, not only their
cohomology. It removes continuous coupling parameters in this branch,
without bounding multiplicities or resolving its homological finiteness.
Modules over B in the following table are right modules. Write L_i for
the simple at vertex i and P_i=e_iB, whose radical is L_(1-i).

## 1. The negative bimodule is a monomorphism

The socle hypothesis says that a:e_1K→e_0K is injective: an element at
left vertex 1 is in the left socle precisely when a kills it. Left b
is then zero, since a(bk)=0. Consequently specifying K is equivalent
to specifying a monomorphism of right B-modules

    V ↪ U,       e_0K=U, e_1K=V,

where left a is the inclusion and left b is zero.

Every such monomorphism is a direct sum of the following ten types,
indexed by i∈{0,1}:

| Name | Monomorphism V↪U | dim K |
|---|---|---:|
| A_i | 0↪L_i | 1 |
| B_i | 0↪P_i | 2 |
| C_i | L_i↪L_i | 2 |
| D_i | rad P_i↪P_i | 3 |
| E_i | P_i↪P_i | 4 |

Here is a direct decomposition argument. The right B-module category is
the category of Z/2-graded vector spaces with a degree-one square-zero
operator. Splitting its image, kernel, and a complement to the kernel
shows that its indecomposables are precisely L_0,L_1,P_0,P_1.
Every projective summand of V is also injective, so its embedding splits
simultaneously from U, giving the E_i types. The remaining V is
semisimple and is embedded in soc U. Decompose U into projectives and
simples. At each socle vertex, automorphisms of the projective and simple
multiplicity spaces, together with maps from simple summands into
projective socles, put the subspace V into coordinate form relative to
soc(radical-projective part)⊂soc U. These coordinates give C_i and D_i;
the unused summands give A_i and B_i. This proves the table over every
field. Each displayed monomorphism has endomorphism ring k, so it is
indecomposable.

## 2. The entire nonzero pairing is one extension coordinate

Choose x∈e_0Me_0 with h(x)=ab. Then M=kx⊕K as a vector space. Put

    u=x a ∈Ue_1,       v=b x ∈Ve_0.

The crossed identity for x,x is exactly

    a v=u b.

After identifying V with its image in U, it says that ub belongs to V.
It determines v uniquely. The other bimodule identities follow:
v a=0 because a(va)=(ub)a=0 and left a is injective; left b kills U;
and the two actions of ab on x agree. Conversely, any u with ub∈V
gives genuine crossed data in this way. All products involving h and
K vanish because K is a B-bimodule.

Changing the lift x to x+t, t∈Ue_0, changes u by ta and does not
change v. Thus, for a fixed monomorphism, the extension coordinate is

    F(V↪U) = {u∈Ue_1 : ub∈V} / (Ue_0)a.                 (1)

Automorphisms of the monomorphism act on this vector space. Conversely,
that action and changes of lift account for all isomorphisms of crossed
data over the fixed S. This is an actual classification of h:M→S:
no differential or bimodule action is discarded.

For the ten types in the table, F is zero except on

    A_1, C_1, D_1, E_1,

where it is one-dimensional. For A_1,C_1 the generator is the basis of
U=L_1. For D_1,E_1 it is the top generator of U=P_1.

## 3. Six active cores

Between those four nonzero F-spaces, the nonidentity maps induced by
morphisms of monomorphisms have precisely the directed pattern

                  A_1
                 ↗   ↘
               D_1     C_1
                 ↘   ↗
                  E_1

together with the composite D_1→C_1. Each displayed map is nonzero on F:
D_1→A_1 and E_1→C_1 use P_1→L_1; D_1→E_1 uses the identity on P_1;
A_1→C_1 uses the identity on L_1. Maps in the reverse or incomparable
directions induce zero on F. These assertions follow directly from the
four right-module maps and the condition that V maps into V'.

Within a multiplicity space, GL acts transitively on nonzero vectors.
For each displayed arrow, adding a morphism between different direct
summands is an invertible elementary operation and clears the target
coordinate whenever the source coordinate is nonzero. Consequently
every extension coordinate is reduced to one of six possibilities:

    0,   A_1,   C_1,   D_1,   E_1,   A_1⊕E_1,            (2)

with nonzero coordinates normalized to 1 on the indicated summands.
If the D_1 coordinate is nonzero, it clears all other coordinates. If
it is zero, the A_1 and E_1 coordinates are independent and clear C_1.
If all three are zero, only C_1 remains. This also covers arbitrary
multiplicities, leaving at most one active copy of each indicated type.

Therefore every crossed datum in the stated branch has the form

    M = M_core ⊕ K_zero,       h = h_core ⊕ 0,

where M_core is one of (2) with its single additional lift x, and K_zero
is an arbitrary direct sum of the ten table types. The equality is a
direct sum of S-bimodules, not a claim that the dg algebra is a product.
Zero-pairing summands still alter the dual regular module and cannot be
ignored in a perfection test.

For explicit reconstruction of a core, use the table for its K, take
u to be the chosen generator (the sum of both generators for A_1⊕E_1),
and impose

    h(x)=ab,    x a=u,    b x=a^(-1)(ub).

All remaining actions are those of K or consequences of the S-bimodule
identities. Core dimensions dim M are respectively 1,2,3,4,5,6.
Ordinary context dimensions are 16,17,18,19,20,21 before adding K_zero.
No scalar parameter remains, but the multiplicities of K_zero are
unbounded. This is not a finite search or a GSC resolution.

## 4. Relation to the hidden-socle obstruction

In the coordinates above, the new
[mutation criterion](2026-10-13-185137-mutation-exposes-a-sincere-negative-socle.md)
applies whenever

    0 < dim Ve_0 < dim Ue_0.

For example, core D_1 together with r copies of A_0 and s copies of
A_1, r,s≥1, is exactly the coupled family of ordinary dimension
19+r+s excluded there. Its generator x acts nontrivially on both
sides. This illustrates why checking only the original negative socle
misses an obstruction visible after changing the perfect generator.

## 5. Exploratory calculations, not canonical finite strata

Exact scratch probes used the translated QPA engine. Preflight reported
qpa-rust 0.2.1, although docs/COMPUTATIONS.md still displayed the 0.2.0
pin. All probes described here used GF(2), right path multiplication,
and injective projective-dimension tests on the algebra and its opposite.
They are not evidence for the classification or infinity proofs above.

The six-core probe tested no added table summand and one added summand
of each of the ten types: 66 specified presentations, with bound 8.
It found finite dual resolutions on both sides for five inputs and no
input with just one detected finite side. Nontermination within that
bound is not infinity. Arbitrary multiplicities were not tested or
classified. The script and JSON lines are disposable at

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-13-coupled-normal-forms/

A separate coupled construction used S_n=kC_n/(c_0,paths of length n+1)
and M=DI for a monomial ideal I containing all c_i, i≠0. The pairing is

    h(f)=Σ_(i≠0) f(c_i)c_i.

This is bimodule-linear and crossed: the c_i are diagonal two-sided
socle elements, and both f h(g) and h(f)g evaluate on t∈I as
Σ_i f(c_i)g(c_i) times the coefficient of e_i in t. QPA's trivial-extension
presentation supplied the actual dual-bimodule relations before translating
them to the ordinary context. The host only enumerated path ideals and
encoded their annihilator relations; QPA performed quotient and resolution
operations. The degree-one dual words l(c_i)^*r evaluate on a path p as
the coefficient of c_i in rpl, fixing the translation convention.

For n=2,3,4 the exploratory batches had 7,28,117 presentations, respectively,
again with bound 8. None exhibited just one detected finite side. The
partial-dual scripts and output remain at

    .research-scratch/gorenstein-symmetry-counterexample/
      2026-10-13-partial-dual-socle/

No finite batch is promoted as an exhaustive homological classification;
no `None` projective-dimension answer is an infinity certificate. No data/
files were produced. The separate partial-dual family remains unclassified
beyond results proved elsewhere, and is not identified with the six-core
normal form for larger n.

## Canonical implications

Record the six-core normal form as claim91. It is a reusable algebraic
construction/classification, not a numerical census and not a claim that
all its ordinary contexts satisfy GSC. The missing construction remains
an actual right-perfect nongenerating dual. In this two-vertex branch it
must be sought among the normal forms while escaping the original and
mutated socle constraints. Larger crossed bases and the independent
localized-counit route are still available. The campaign remains active.
