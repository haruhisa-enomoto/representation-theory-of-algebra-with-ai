# Dual regular modules in the new finitistic-dimension constructions

Date: 2026-10-07T09:45:56+09:00
Agent: /root

The campaign seeks an ordinary finite-dimensional algebra with exactly one
finite regular injective dimension. The two calculations below distinguish
the actual regular-module condition from unbounded finite projective
dimensions of a family of other modules.

## The Cummings enlargement has both regular dimensions infinite

Let C be a nonzero basic finite-dimensional algebra over an algebraically
closed field k, let U be the sum of its simple right modules, and put

```text
E = product_i k[epsilon_i]/(epsilon_i^2),
T = [[C,0],[U,E]].
```

The left E-action on U is through E/rad E, matching each simple with its
factor. This is Cummings, arXiv:2211.04394v1, Construction 2.1, local source
`references/items/arxiv/2211.04394v1/source/content_files/construction.tex`,
the first construction environment. Proposition 3.3 in `fin_dim.tex`
states that the little and big finitistic dimensions of LEFT T-modules
are zero (the source uses right modules over T^op).

Nevertheless, both id(_T T) and id(T_T) are infinite, for every C in this
construction, not only when C has infinite finitistic dimension.

For the first side, write e=diag(1,0) and f=diag(0,1). The left projective
Te has components (C,U), and Tf=(0,E). Inflation j(V)=(0,V) from left
E-modules is exact and sends E-projectives to T-projectives. For every
left E-module V and every left T-module N, the column description gives

```text
Hom_T(j(V),N) = Hom_E(V,fN).
```

Apply j to a projective resolution of the simple E-module L_i. Each factor
k[epsilon_i]/epsilon_i^2 has the resolution with every differential
multiplication by epsilon_i. Applying Hom_E(-,U) gives zero differentials,
and its i-th component is nonzero. Therefore

```text
Ext_T^n(j(L_i),Te) = Ext_E^n(L_i,U) != 0  for every n>=0.
```

Since Te is a summand of the left regular module, id(_T T)=infinity.

For the other side, if id(T_T) were finite, the left module DT would have
finite projective dimension. The left finitistic dimension zero would
force DT to be projective. Duality makes T_T injective, and one-sided
self-injectivity of a finite-dimensional algebra implies self-injectivity
on both sides, contrary to the preceding calculation. Thus id(T_T) is
also infinite.

This proof is proved/agent; the construction and zero-finitistic-dimension
input are proved/literature. The OpenAI asymmetric algebra is T^op, so it
has the same pair (infinity,infinity). Its asymmetric finitistic dimensions
do not supply a Gorenstein-symmetry counterexample. Changing C alone cannot
repair this construction: the fixed dual-number attachments cause the
obstruction.

## An exact test for the raw square-zero algebra

Let B be finite-dimensional of finite global dimension on both sides,
let X be a finite B-bimodule, and put R=B semidirect X with X^2=0.
Write D=Hom_k(-,k), and retain the ordinary B-actions on DB and DX.
The two evaluation morphisms are

```text
ev_r: DX tensor_B^L X -> DB,    ev_r(phi tensor x)(b)=phi(xb),
ev_l: X tensor_B^L DX -> DB,    ev_l(x tensor phi)(b)=phi(bx).
```

Each is the canonical map from derived to ordinary tensor followed by the
displayed evaluation. Their cones K_r and K_l are bounded complexes with
finite-dimensional cohomology. For powers below, X^a always means the
derived tensor power; X^0=B.

The precise equivalences are

```text
id(_R R)<infinity  <=>  K_r tensor_B^L X^a = 0 for some a>=0,
id(R_R)<infinity   <=>  X^a tensor_B^L K_l = 0 for some a>=0.
```

Vanishing at one index implies vanishing at all larger indices on the
same line. Thus a counterexample in this class amounts exactly to
termination of one of these two distinguished cone orbits and
nontermination of the other.

### Source and derivation

Minamoto--Yamaura, *Homological dimension formulas for trivial extension
algebras*, arXiv:1710.01469v1, gives the projective-dimension formula in
`references/items/arxiv/1710.01469v1/source/arxiv-source.tex:2390-2461`,
label `projective dimension formula`. The source uses right modules.
For a graded R-module N supported in internal degrees 0 and 1, put
Xi_N: N_0 tensor_B^L X -> N_1. Its projective dimension is finite iff
N_0 and each cone(Xi_N tensor_B^L X^a) are perfect over B and these cones
vanish for all sufficiently large a. Its graded and ungraded projective
dimensions agree, as in the source's graded dimension comparison.

Shift the internal grading of the dual of R, so that N_0=DX and N_1=DB.
This is an internal shift, not a cohomological shift. For a right module,
(phi x)(b)=phi(xb), so Xi_N is ev_r. The finite global dimension of B
makes all the individual perfectness conditions automatic. Derived tensor
is exact on triangles, giving the first equivalence because
pd((DR)_R)=id(_R R). Apply the same argument to R^op for the second.
This is a proved/agent specialization of the stated literature formula.

The criterion includes the nontrivial ideal action on DR. In general
DR is not a module inflated from B: multiplication by x sends DX to DB
by evaluation. The inflated-module bar formula from the OpenAI proof
therefore cannot simply be used with N=DR and zero ideal action.

For the check B=k and dim X=r, r>=1, the ordinary evaluation
DX tensor X -> k is onto and has kernel dimension r^2-1. Both cone
orbits vanish for r=1 and neither does for r>1. For X=0, the first
positive tensor power vanishes. These agree with the dual numbers,
radical-square-zero local algebras with at least two loops, and k.

## Application and next discriminator

The OpenAI construction has R=B semidirect X with B of finite global
dimension, so the criterion applies. Its modules of unbounded finite left
projective dimension prove id(_R R)=infinity, by the same-side inequality
findim_L(R)<=id(_R R). Equivalently, K_r tensor_B^L X^a never vanishes.
What remains to determine is whether X^a tensor_B^L K_l ever vanishes.
The paper's selection modules are not identified with K_l.

The simulator has B=B_0 times B_1, B_1=B_0 tensor C for a directed
radical-square-zero line C, and off-diagonal bimodules
O=(B_1,B_0) and T=(B_0,B_1), with X=O direct_sum T. The next calculation
should decompose K_l by these two factors and compute the action of the
two-step tensor functor on its components. The separate Cummings wrapper
is excluded by the first result. The symmetric-endomorphism construction
also has both regular dimensions infinite, as already proved in the
OpenAI consequence audit.

## Literature status check

The public arXiv page of Li's arXiv:2607.28011v2 still records withdrawal
for a proof error, checked 2026-10-07. A targeted public search did not
identify a replacement general resolution. The source used here is the
local v1 of Minamoto--Yamaura, whose public version history contains v1.
The forward-citation helper was run on arxiv:1710.01469v1: Semantic Scholar
returned 17 citing records and OpenAlex 11, deduplicated to 18; both
providers completed pagination. This is an ingredient-source check, not
an assertion of complete coverage of the conjecture's literature.

## Canonical implications

The campaign's claim catalog records the Cummings exclusion and the exact
two-cone criterion. The initial route now concerns the evaluation cone of
the raw square-zero algebra, not merely the asymmetry of its finitistic
dimensions. Neither result refutes Gorenstein symmetry.
