# Durable claims: counterexample to the boundedness conjecture

This catalog records the strongest current statements, grouped by subject.
The [ledger](LEDGER.md) gives owner direction and the current map. Proofs,
witnesses, census counts and source checks are in the linked evidence.
Claim numbers are reading-order coordinates; the curation note linked from
the ledger maps the former numbers.

## Conventions

Modules are finitely generated right modules unless stated otherwise.
A module `U` is self-orthogonal when `Ext^i(U,U)=0` for all `i>0`; `|U|` is
the number of isomorphism classes of indecomposable summands and `n(A)=|A|`
the number of simple modules. A presilting object `P` of `K^b(proj A)` has
`Hom(P,P[i])=0` for `i>0`; it is oversized when `|P|>n(A)`, partial silting
when it is a summand of a silting object, and non-completable otherwise.
`A>=X>=A[2]` means that `X` is a complex of projectives in degrees `-2,-1,0`.
In finite `GF(2)` searches every positive Ext degree is certified by finite
indecomposable-syzygy closure or by finite global dimension. Statuses keep
their recorded evidence level; `proved/agent` is not owner-checked.

## Presilting reduction of finite-pd Boundedness

### 1. Finite-pd Boundedness is equivalent to oversized presilting

Status: proved/agent

Statement: Over finite-dimensional basic algebras over an algebraically
closed field, a finite-projective-dimension counterexample to the Boundedness
Conjecture exists if and only if there are a finite-dimensional basic algebra
`A` and a basic presilting complex `P in K^b(proj-A)` with `|P|>n(A)`.
More precisely, if `P` has `m` summands and is written on its smallest common
support interval `[0,N]`, the Chang--Tang construction, applied through
opposites, produces a faithful basic right module `U` over a basic algebra
`C` with `pd_C(U)<=N`, `Ext_C^{>0}(U,U)=0`, `n(C)=(N+1)n(A)` and
`|U|=Nn(A)+m`, so `|U|-n(C)=m-n(A)`. Conversely, the direct sum of the
minimal projective resolutions of the indecomposable summands of any basic
finite-pd self-orthogonal module is a basic presilting complex with the same
number of summands.

Evidence:

- [`2026-08-24-124452-oversized-presilting-transfer.md`](notes/2026-08-24-124452-oversized-presilting-transfer.md)
- Chang--Tang, arXiv:2608.20722v1, TeX lines 369--685

Dependencies: none

### 2. Spaced shifts turn a finite-pd nonnegative semiorthogonal sequence into a presilting object

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and let
`M_1,...,M_m` be self-orthogonal right modules of finite projective dimension
with `Hom(M_i,M_j)=0` and `Ext^{>0}(M_i,M_j)=0` for all `i<j`. For
`g>=max_i pd(M_i)`, the object `direct-sum_i M_i[-gi]` is presilting in
`K^b(proj-A)` with `sum_i |M_i|` indecomposable summands. If this number
exceeds `n(A)` and the field is algebraically closed, claim 1 yields a
finite-projective-dimension Boundedness counterexample. More generally, for
modules `M,N` of finite projective dimension and `t>=1`, `M direct-sum N[-t]`
is presilting exactly when `M` and `N` are self-orthogonal,
`Hom(M,N)=0=Ext^{>0}(M,N)`, and `Ext^{>t}(N,M)=0`.

Evidence:

- [`2026-09-02-071512-spaced-shift-presilting-criterion.md`](notes/2026-09-02-071512-spaced-shift-presilting-criterion.md)

Dependencies: `boundedness-counterexample:1`

### 3. Oversized presilting objects have no silting sub-sum and a non-admissible thick closure

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field `k`, let
`n=n(A)`, and let `P` be a basic presilting object of `K^b(proj-A)` with
`|P|>n`. Then:

- no direct summand of `P` is silting; in particular no `n` summands of `P`
  are two-term complexes up to a common shift, and for `n=2` with `P`
  supported in `[0,2]` some summand has support exactly `[0,2]`;
- `thick(P)` is not right admissible in `K^b(proj-A)`, and the dg
  endomorphism algebra of `P` is not smooth;
- if `Hom(P,P[i])=0` for all `i!=0` and `k` is perfect, then `End(P)` has
  infinite global dimension.

Evidence:

- [`2026-09-02-070642-oversized-presilting-admissibility-gate.md`](notes/2026-09-02-070642-oversized-presilting-admissibility-gate.md)
- Aihara--Iyama, arXiv:1009.3370v2, TeX lines 472, 482--483, 680--688,
  803--813; Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines
  1746--1753; Orlov, arXiv:1402.7364v5, TeX lines 1614--1628 and
  1721--1722; Elagin--Lunts--Schnürer, arXiv:1810.07626v2, TeX lines
  281--285

Dependencies: none

### 4. A presilting object in the full-rank orthogonal creates positive defect

Status: proved/agent

Statement: Let `E` be a basic full-rank presilting object in a Hom-finite
triangulated category of bounded complexes, and let `X` be a nonzero basic
presilting object in its total right orthogonal. Then `E+X[t]` is presilting
for every sufficiently negative integer `t` and has strictly more summands
than `E`. Consequently, a nonzero presilting object in the phantom
orthogonal of the full-rank non-generating Krah/Chang--Tang input yields,
via claim 1, a faithful finite-pd Boundedness counterexample.

Evidence:

- [`2026-08-24-124452-oversized-presilting-transfer.md`](notes/2026-08-24-124452-oversized-presilting-transfer.md)
- Chang--Tang, arXiv:2608.20722v1

Dependencies: `boundedness-counterexample:1`

### 5. Phantom presilting objects necessarily have negative self-Hom

Status: proved/agent

Statement: Let `C` be a proper triangulated category whose Euler form factors
through `K_0(C)`. If `X` is a nonzero presilting object with `[X]=0`, then
`Hom_C(X,X[i])` is nonzero for some `i<0`. In particular, every nonzero
presilting object in a phantom category has a negative self-Hom.

Evidence:

- [`2026-08-24-203840-derived-amplifier-checkpoint.md`](notes/2026-08-24-203840-derived-amplifier-checkpoint.md)

Dependencies: none

### 6. Oversized presilting objects have no almost-complete silting summand; rank two reduces to non-completable objects

Status: proved/agent

Statement: Let `T` be a Hom-finite Krull--Schmidt triangulated category
over a field with a silting object, for instance `K^b(proj-A)`.

- (a) If `P` is a basic presilting object and `P'` a direct summand of `P`
  such that `P' direct-sum W` is silting for some indecomposable `W`, then
  `P' direct-sum Y` is silting for every indecomposable summand `Y` of `P`
  outside `add P'`, and hence `P=P' direct-sum Y`.
- (b) If `|P|>n(A)`, no summand of `P` with `n(A)-1` indecomposable summands
  is partial silting; for `n(A)=2` every summand of `P` is non-completable.
- (c) If `n(A)=2` and every presilting indecomposable of `K^b(proj-A)` is
  partial silting, then every basic presilting object has at most two
  summands and the Boundedness Conjecture holds for all `A`-modules of finite
  projective dimension; this applies to silting-discrete algebras of rank two.
- (d) A rigid indecomposable with zero or non-primitive Grothendieck class is
  non-completable, and two compatible objects with dependent classes are both
  non-completable.

Evidence:

- [`2026-09-02-093327-rank-two-reduction-to-noncompletable-objects.md`](notes/2026-09-02-093327-rank-two-reduction-to-noncompletable-objects.md)
- Iyama--Yang, arXiv:1408.2678v3, TeX lines 1037--1066, 1152--1160,
  1259, 1299--1301, 1402--1410; Aihara--Mizuno, arXiv:1509.07387v3, TeX
  lines 298--303, 338--344, 592--594, 634--635; Aihara--Iyama,
  arXiv:1009.3370v2, Theorem `indecomposable case` and TeX lines 803--813

Dependencies: `boundedness-counterexample:1`, `boundedness-counterexample:3`

### 7. Three-term presilting objects complete when the two-term silting objects above them have a minimal element

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and let
`X` be a presilting object of `K^b(proj-A)` with `A>=X>=A[2]`. For a
two-term silting object `U` with support `tau`-tilting module `M_U=H^0(U)`,
`U>=X` holds if and only if `H^0(X)` lies in `Fac M_U`. If the set of
two-term silting objects `U` with `H^0(X)` in `Fac M_U` has a minimal
element, then `X` is partial silting. Consequently, over a `tau`-tilting
finite algebra every such `X` is partial silting; and if `X` is
non-completable then `H^0(X)` is nonzero and lies in the intersection of the
torsion classes of an infinite strictly descending chain of two-term silting
objects starting at `A`, so `A` is `tau`-tilting infinite. In rank two,
every three-term summand of an oversized presilting object has this
property.

Evidence:

- [`2026-09-02-100046-three-term-completion-via-two-term-minimality.md`](notes/2026-09-02-100046-three-term-completion-via-two-term-minimality.md)
- Aihara--Mizuno, arXiv:1509.07387v3, TeX lines 424, 441--445, 601--616;
  Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 668--676, 884--892,
  1737--1753

Dependencies: `boundedness-counterexample:6`

### 8. Non-completable three-term presilting objects in rank two have isotypic end terms

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field with two
simple modules, and let `X=(P^{-2}->P^{-1}->P^0)` be a non-completable
three-term presilting indecomposable object of `K^b(proj-A)`, written as a
minimal complex with `A>=X>=A[2]`. Then `P^0` is a direct sum of copies of
one indecomposable projective `P_a`, `P^{-2}` is a direct sum of copies of
one indecomposable projective `P_b`, and `H^0(X)` lies in `{}^{perp}S_{1-a}`.
Consequently every three-term summand of an oversized presilting object over
`A` has isotypic first and last terms, and every summand of such an object is
a minimal complex of length at least three.

Evidence:

- [`2026-09-02-100932-isotypic-ends-of-noncompletable-three-term-objects.md`](notes/2026-09-02-100932-isotypic-ends-of-noncompletable-three-term-objects.md)
- Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 1746--1753

Dependencies: `boundedness-counterexample:6`, `boundedness-counterexample:7`

### 9. A finite completability certificate for three-term presilting objects in rank two

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field with two
simple modules, `X` presilting with `A>=X>=A[2]`, `N=H^0(X)`, and suppose
`Hom(N,S_j)=0` for exactly one `j` (otherwise `X` is partial silting). Let
`A=U_0>U_1>...` be the descending chain of two-term silting objects with
`U_1` the left mutation of `A` at `P_j` and `U_{i+1}` the unique lower
mutation of `U_i`. If `N` is not in `Fac H^0(U_i)` for some `i>=1`, then
`U_{i-1}` is minimal among the two-term silting objects `U` with `N` in
`Fac H^0(U)`, and `X` is partial silting. Likewise `X` is partial silting
if `N` lies in the torsion class of a two-term silting object `V` other
than `A` and `A[1]` but not in that of its lower mutation, in particular if
all composition factors of `N` are isomorphic to one simple. Hence a
non-completable such `X` has `N` in `Fac H^0(U_i)` for every `i`, and
partial-siltingness is decidable by a finite mutation chain whenever it
holds.

Evidence:

- [`2026-09-02-110406-finite-completability-certificate-rank-two.md`](notes/2026-09-02-110406-finite-completability-certificate-rank-two.md)
- Demonet--Iyama--Jasso, arXiv:1503.00285v6, content.tex lines 393--399
  and 506--520; Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines
  1013--1017 and 1746--1753

Dependencies: `boundedness-counterexample:7`

### 10. Top cohomology and end terms of rigid three-term complexes

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and
`X=(P^{-2}->P^{-1}->P^0)` a complex of finitely generated projective right
modules in degrees `-2,-1,0`, with `N=H^0(X)`.

- (a) If `Hom(X,X[1])=0`, then `Ext_A^1(N,N)=0`; if moreover `X` is
  minimal, every `f:P^{-1}->N` with `f d^{-2}=0` has image in `rad N`.
- (b) If `Hom(X,X[1])=0=Hom(X,X[2])`, every homomorphism `P^{-2}->N`
  factors through `d^{-2}`. If `X` is minimal and `Hom(X,X[2])=0`, every
  homomorphism `P^{-2}->N` has image in `rad N`, so no indecomposable
  summand of `P^{-2}` has its simple top among those of `top N`.
- (c) Over an algebra with two simple modules, a rigid minimal three-term
  complex with last term in `add P_a` has first term in `add P_{1-a}`; and
  every three-term summand of an oversized presilting object has rigid top
  cohomology with a single simple in its top, lying in a limit torsion
  class, and dually for its bottom term.

Evidence:

- [`2026-09-02-120405-top-cohomology-of-rigid-three-term-complexes-is-rigid.md`](notes/2026-09-02-120405-top-cohomology-of-rigid-three-term-complexes-is-rigid.md)
- [`2026-09-02-133706-first-and-last-terms-have-different-types.md`](notes/2026-09-02-133706-first-and-last-terms-have-different-types.md)

Dependencies: `boundedness-counterexample:6`, `boundedness-counterexample:8`,
`boundedness-counterexample:9`

### 11. Tau-rigid top cohomology forces completion; the rank-two three-term completion problem

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field and `X` a
presilting object of `K^b(proj-A)` with `A>=X>=A[2]`. If `H^0(X)` is
`tau`-rigid, then `X` is partial silting; hence a non-completable such `X`
has top cohomology that is rigid but not `tau`-rigid, and over algebras
whose rigid modules are all `tau`-rigid, in particular hereditary ones,
every three-term presilting object is partial silting. In rank two, if the
descending two-term chain of claim 9 has cones converging to a ray
`R_{>0} rho`, the top cohomology of a non-completable three-term object has
all its quotients of nonnegative `rho`-weight. Liu--Zhou's non-completable
presilting object lives over an algebra with three simples, so whether every
three-term presilting object over an algebra with two simples is partial
silting is open; a positive answer gives finite-pd Boundedness in the
three-term window over every rank-two algebra.

Evidence:

- [`2026-09-02-125509-tau-rigid-top-cohomology-forces-completion.md`](notes/2026-09-02-125509-tau-rigid-top-cohomology-forces-completion.md)
- Adachi--Iyama--Reiten, arXiv:1210.1036v3, TeX lines 450--456 and
  733--737; Asai, arXiv:1905.02180v2, TeX lines 668--690 and 2011--2025;
  Liu--Zhou, arXiv:2302.12502, TeX lines 289--297

Dependencies: `boundedness-counterexample:7`, `boundedness-counterexample:10`

### 12. Middle cohomology and the sides of the two-term silting poset for rigid three-term complexes

Status: proved/agent

Statement: Let `X=(P^{-2}->P^{-1}->P^0)` be a minimal complex of projectives
with `N=H^0(X)`, `L=H^{-1}(X)`. If `Ext^1(N,N)=0` and `Hom(X,N[2])=0`
there is an exact sequence `0->Hom(X,N[1])->Hom_A(L,N)->Ext^2_A(N,N)->0`;
so a rigid `X` has `Hom_A(L,N)` isomorphic to `Ext^2_A(N,N)`, and dually
over `A^op`. For `n(A)=2`, `2-silt A` is `{A,A[1]}` together with two
mutually incomparable sides `Side_c={U: 0 != T_U contained in {}^perp S_c}`,
each with a greatest and a least element. If `top N` is a nonzero multiple
of `S_a` and `b` is the other vertex, then `Up(X)={U: U>=X}` is `{A}` plus
an upset of `Side_b` containing its greatest element, `Down(X)={U: X>=U[1]}`
is `{A[1]}` plus a downset of `Side_b` containing its least element, and
`X` is partial silting whenever the two sets meet; a non-completable
presilting `X` has these sets disjoint without extremal elements, so
`Hom(X,U[2]) != 0` for all `U` in `Up(X) minus {A}`.

Evidence:

- [`2026-09-02-140106-two-sided-structure-of-rigid-three-term-complexes.md`](notes/2026-09-02-140106-two-sided-structure-of-rigid-three-term-complexes.md)
- Aihara--Mizuno, arXiv:1509.07387v3; Liu--Zhou's non-completable object is
  a module stalk (arXiv:2302.12502, Remark `rmk:app`, TeX lines 818--823)

Dependencies: `boundedness-counterexample:7`, `boundedness-counterexample:8`,
`boundedness-counterexample:10`

### 13. The syzygy criterion for self-orthogonal modules of projective dimension two

Status: proved/agent

Statement: Let `N` be a module over a finite-dimensional algebra with
`pd N=2` and `Ext^1(N,N)=0=Ext^2(N,N)`. For `U` in `2-silt A`, `U>=N`
if and only if `N` lies in `T_U`, and `N>=U[1]` if and only if
`tau(Omega N)` lies in `F_U`. Hence `N` is partial silting whenever a
functorially finite torsion class lies between `T(N)` and
`{}^perp tau(Omega N)`, in particular whenever `Omega N` is `tau`-rigid,
equivalently `Ext^2(N,P(N))=0`. A three-term complex `X` with
`H^{-2}(X)=0` is the cocone of a class `theta` in `Ext^2(H^0X,H^{-1}X)`,
and its rigidity and its two-term-ness with respect to any two-term silting
object are expressed by Yoneda products with `theta`.

Evidence:

- [`2026-09-02-141035-syzygy-criterion-for-module-stalks.md`](notes/2026-09-02-141035-syzygy-criterion-for-module-stalks.md)
- Adachi--Iyama--Reiten, arXiv:1210.1036v3; Aihara--Mizuno,
  arXiv:1509.07387v3

Dependencies: `boundedness-counterexample:7`, `boundedness-counterexample:12`

## Classes satisfying Boundedness and descent

### 14. Boundedness in rank at most two and global dimension at most two

Status: proved/agent

Statement: Let `A` be an Artin algebra with at most two simple modules
up to isomorphism and `gl.dim A<=2`. For all finitely generated right
modules `M,N`, `Ext_A^2(M,N)=0` if and only if `pd_A M<=1` or
`id_A N<=1`. Every self-orthogonal module is a summand of a tilting
object of `K^b(proj A)` and has at most `|A|` nonisomorphic
indecomposable summands. The same assertions hold for left modules.

Evidence:

- [`2026-09-05-121527-boundedness-in-rank-two-global-dimension-two.md`](notes/2026-09-05-121527-boundedness-in-rank-two-global-dimension-two.md)
- [Finite QPA verification](../../results/boundedness-counterexample/rank2-global-dimension-two.md)
- Tsukamoto, arXiv:1705.03279v3; Aihara--Iyama, arXiv:1009.3370v2

Dependencies: none

### 15. Boundedness and terminal syzygies for two-simple monomial algebras of finite global dimension

Status: proved/agent

Statement: Over every field, let `A=kQ/I` be a finite-dimensional monomial
algebra with at most two vertices and finite global dimension. Every finite
self-orthogonal right `U` has `pd U<=1` or `id U<=1`, has a classical
tilting or cotilting completion, and has at most `|Q_0|` indecomposable
types; the dual assertions hold on the left. Every such two-vertex algebra is
an alternating block algebra: after a possible vertex swap, block `i`
contains `b_i>=1` arrows `0->1` for odd `i` and `1->0` for even `i`;
precisely the products from a later block to an earlier opposite block are
zero, in traversal order. There are no loops or higher minimal relations,
and the global dimension is the number of blocks (including 0 and 1). If the
first block has `r` arrows `a_1,...,a_r`, `P_i=e_iA` and
`K=P_0/(direct-sum_i a_iP_1)`, then for every finite `N` with `pd N=d>=2`,
`Omega^(d-1)N` is isomorphic to `K^u direct-sum P_1^v` for some `u>0,v>=0`,
and `Ext^d(N,Y)` is isomorphic to `coker(Y_0->Y_1^r)^u`, with components
`a_i`. For self-orthogonal `N` of `pd>=2` this aggregate map is onto with
kernel `(rad N)_0`; the final-block dual map is injective with image
`(soc N)` at its target if `id N>=2`. In the unit-multiplicity
specialization `F_n`, `n>=3`, every module of projective dimension exactly
two has nonzero second self-Ext.

Evidence:

- [Exhaustive monomial classification and aggregate terminal syzygy](notes/2026-09-08-200725-two-simple-monomial-finite-global-dimension-classification.md)
- [Weighted deformation and Euler proof of the whole-class bound](notes/2026-09-08-200725-boundedness-for-two-simple-monomial-finite-global-dimension.md)
- [Ordinary Fibonacci projective-dimension-two obstruction](notes/2026-09-05-122957-fibonacci-algebras-have-no-self-orthogonal-pd2-modules.md)
- Liu--Yang, arXiv:1310.3480v1, TeX523--541 and 581--607, for the named
  family, with reversed block labels as specified in the classification note

Dependencies: none

### 16. Terminal syzygies and Boundedness for a nonmonomial algebra of global dimension five

Status: proved/agent

Statement: Over any field `k`, let `A=kQ/(cb,ad,ba,d(a+c),bcd)`, where
`a,c:0->1` and `b,d:1->0`, in traversal order. It has dimension twelve
and global dimension five, and admits no monomial presentation. Put
`v=a+c` and `K=P_0/vP_1`. Every finite right module `N` with `pd N=q>=2`
satisfies `Omega^(q-1)N=K^u direct-sum P_1^w` for some `u>0,w>=0`, and
for every finite `Y`, `Ext_A^q(N,Y)=coker(v:Y_0->Y_1)^u`. Every
self-orthogonal right module `U` has `pd U<=1` or `id U<=1`, admits
classical tilting or cotilting completion, and has at most two
nonisomorphic indecomposable summands.

Evidence:

- [Path basis, mixed projective kernel and dual terminal gates](notes/2026-09-08-204123-nonmonomial-global-dimension-five-terminal-gate.md)

Dependencies: `boundedness-counterexample:15` (only to exclude a monomial
presentation)

### 17. Second self-Ext is nonzero in projective dimension two over the specified square-zero Kronecker extensions

Status: proved/agent

Statement: Let `B=k(0 => 1)` have `m>=2` parallel arrows over any field,
including two arrows `a,b` in an arrow basis. Let `I` be a
finite-dimensional `B`-bimodule such that left multiplication by
`b:e_1 I e_j -> e_0 I e_j` and right multiplication by
`a:e_i I e_0 -> e_i I e_1` are isomorphisms for every `i,j`. For
`A=B semidirect I`, every finite-dimensional module of projective dimension
exactly two has nonzero second self-Ext, on either side. Every
self-orthogonal module of projective dimension at most two therefore has
projective dimension at most one and a classical tilting completion, and has
at most two nonisomorphic indecomposable summands. These assertions include
all sixteen `GF(2)` hosts of claim 73.

Evidence:

- [`2026-09-05-130246-second-ext-for-equal-corner-square-zero-extensions.md`](notes/2026-09-05-130246-second-ext-for-equal-corner-square-zero-extensions.md)
- [Finite second-Ext verification](../../results/boundedness-counterexample/equal-corner-square-zero-pd2.md)
- [Identification of the sixteen hosts, Section 4](notes/2026-09-05-114637-pd2-completion-for-kronecker-square-zero-extensions.md)

Dependencies: none

### 18. The canonical even-Fibonacci section has a derived retraction

Status: proved/agent

Statement: Over any field, for `A=F_(2p+2)`, `B=F_(2p)`, `p>=1`, there are
an exact `G:mod B->mod A` and a triangle functor `K:D^b(A)->D^b(B)` with
`KG` naturally isomorphic to `Id`. For `V=(Y,Z;A_i,B_i)`, `GV` has vertex
spaces `(Y direct-sum Z direct-sum Y,Y)`, extreme arrows the last projection
and first inclusion, and middle arrows `(0,A_i,0)` and `(0,B_i,0)`. For all
finite `V,W`, the induced `Ext_B^n(V,W)->Ext_A^n(GV,GW)` is split injective
for every `n>=0`, and `|GV|=|V|`. Every `U` with the first arrow onto, last
arrow injective, `ker r_1=(rad U)_0`, `im r_(2p+2)=(soc U)_0` and `2z=py` is
isomorphic to `G(V)`, where `y=dim U_1` and `z=dim U_0-2y`. The general inner
Ext-one map need not be surjective, even under all four gates; its exhibited
counterexample is nonrigid.

Evidence:

- [Three-term derived functor, nilpotent endomorphism kernel and exact boundary](notes/2026-09-08-193735-even-fibonacci-middle-strip-and-derived-retraction.md)

Dependencies: `boundedness-counterexample:15`

### 19. Framing bounds over self-injective algebras

Status: proved/agent

Statement: Let `A` be a finite-dimensional self-injective `C`-algebra, `R`
any finite right module, and `B=A[R]` the split one-point extension with a
new source. Write `X=(V,N,f)`, `N=Q direct-sum N0`, with `Q` projective and
`N0` without projective summands. If `tau Omega^(m-1)N0` is stably
isomorphic to `N0` for some `m>=1` and `Ext_B^j(X,X)=0` for `j` in
`{1,m,m+1}`, then `|X|<=|A|+1`. Consequently Boundedness holds for every
one-point extension of a symmetric periodic `C`-algebra, and for `A[R]` when
`A=C<x,y>/(x^2,y^2,xy+qyx)`, `q!=0`, and `R` is any finite sum of regular
indecomposable modules. Separately, over any field, if `A` is local
self-injective, `R` is a nonzero sum of individually `tau`-fixed
nonprojective indecomposables, `N` has no projective summands and `tau N` is
isomorphic to `N`, then `Ext_B^1(X,X)=Ext_B^2(X,X)=0` forces `X=P^d` or
`S^d`, where `d=dim V` and `P,S` are the new projective and simple.

Evidence:

- [Stable-duality framing theorem and class applications](notes/2026-09-08-185819-open-orbit-framing-bound-and-regular-extensions.md)
- [Strictness of the intermediate summand-count inequality](notes/2026-09-08-185819-rigid-gluing-can-merge-indecomposable-types.md)

Dependencies: none in this catalog (the open-commutator-orbit lemma is in
the first evidence note)

### 20. The quadratic diamond over GF(4) is gentle and satisfies Boundedness

Status: proved/agent

Statement: Let `A_4` be the `GF(4)` algebra on `a,b:v0->v1`, `c,d:v1->v2`
with relations `r1=ad-bc` and `r2=bd+bc+ac`. If `z^2+z+1=0`, the invertible
arrow changes `alpha=a+z^2 b`, `beta=a+z b`, `gamma=c+z d`,
`delta=c+z^2 d` satisfy `alpha gamma=r2+z r1` and `beta delta=r2+z^2 r1`, so
`A_4` has the monomial presentation with relations `alpha gamma` and
`beta delta` and is gentle. Its simple projective dimensions are `2,1,0`, and
every self-orthogonal right `A_4`-module has at most three indecomposable
summands; thus `BC_R(A_4)` holds for all modules.

Evidence:

- [`2026-07-22-181918-gf4-structured-frontier.md`](notes/2026-07-22-181918-gf4-structured-frontier.md)
- [`diamond-gf4-split-tensor.md`](../../results/boundedness-counterexample/diamond-gf4-split-tensor.md)
- Amiot--Plamondon--Schroll, arXiv:1904.02555v3, TeX lines 596--606 and
  1138--1268; Liu--Zhou, arXiv:2302.12502v2, TeX lines 295--297

Dependencies: none

### 21. Projective framing bounds lifts of finite-pd Hom-orthogonal modules

Status: proved/agent

Statement: Over any field `k`, let `B=[[C,L],[0,H]]` for finite-dimensional
algebras `C,H` and a finite `C`–`H`-bimodule `L`. Let
`X_i=(V_i,M_i,f_i:V_i tensor_C L->M_i)`, `1<=i<=m`, be right `B`-modules,
with `V_i` projective over `C`, nonzero `M_i` of finite pd over `H`, and
`Hom_H(M_i,M_j)=0` for `i!=j`. If `Ext_B^r(X_i,X_j)=0` for every `i,j` and
`r>0`, then `m<=|C|+|H|`; in particular, indecomposable `X_i` satisfy
Boundedness. If `H` additionally has finite global dimension, `m>=2`,
`End_H(M_i)=k`, and all `[M_i]` coincide in `K_0(mod H)`, then `m<=|C|`.
No projective-dimension condition on `L` or `X_i`, and no cross-Hom
vanishing between the `X_i`, is assumed.

Evidence:

- [Projective-framing rank obstruction](notes/2026-09-13-142059-projective-framing-rank-obstruction.md)

Dependencies: none

### 22. Regular Kronecker framing preserves the finite-pd rank bound

Status: proved/agent

Statement: Over any field `k`, let `C` be the two-arrow Kronecker algebra,
`H` any finite-dimensional `k`-algebra, `L` any finite `C`–`H`-bimodule, and
`Gamma=[[C,L],[0,H]]`. Let `U_i=(V_i,M_i,f_i)` be finite-pd right
`Gamma`-modules whose direct sum is self-orthogonal, with nonzero `M_i`
satisfying `Hom_H(M_i,M_j)=0` for `i!=j`. If every `V_i` is an
indecomposable split regular module `R_(lambda_i,l_i)`, with
`lambda_i in P^1(k)` and `l_i>=1`, then `m<=n(Gamma)`. No projectivity of
`V_i` or `L` is assumed, and the regular lengths are unrestricted.

Evidence:

- [Hom kernels and positive minimum-matrix determinant](notes/2026-09-13-180530-regular-kronecker-framing-cannot-exceed-rank.md)

Dependencies: none

### 23. Natural first-Ext gates and low-rank hereditary framing exclusion

Status: proved/agent

Statement: For arbitrary finite-dimensional `C,H`, a finite `C`–`H`-bimodule
`L` and right modules `U_i=(V_i,M_i,f_i)` over `Gamma=[[C,L],[0,H]]`, let
`Q_j` be the image of the adjoint `V_j->Hom_H(L,M_j)`. Then
`dim Ext^1_Gamma(U_i,U_j)>=dim Ext^1_C(V_i,V_j)-dim Ext^1_C(V_i,Q_j)`.
In particular, mutual `Ext^1`-vanishing requires injectivity of the
quotient-induced maps `Ext^1_C(V_i,V_j)->Ext^1_C(V_i,Q_j)`. If `C` is
hereditary, `gldim H<=2`, the `M_i` are individually self-orthogonal and the
`U_i` are mutually self-orthogonal, equality of all `[V_i]` in `K_0(C)`
implies `dim Ext^2_H(M_i,M_j)<=dim Ext^1_H(M_i,M_j)`. Under the same
heredity, global-dimension and self-orthogonality hypotheses, if the `M_i`
are nonzero, pairwise Hom-orthogonal and have equal classes, then
`m<=n(C)` whenever `n(C)<=2`, with no equal-class assumption on the `V_i`;
equal classes of the `V_i` force `m<=1` for any `n(C)`.

Evidence:

- [Extension lifting, naturality and the exposed-vertex argument](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)

Dependencies: none

### 24. Irreducible families and projective returns control finite Euler pairings

Status: proved/agent

Statement: Let `A` be finite-dimensional over a field `k`, with finite right
modules. Define `chi_A(K,Y)=sum_(n>=0)(-1)^n dim Ext_A^n(K,Y)` when
`Ext_A^n(K,Y)=0` for `n` sufficiently large.

- (a) On every irreducible family of pairs of bounded complexes with common
  degree bounds, fixed term dimensions, and regular action and differential
  matrices, the derived Euler characteristic (summed over all integer
  degrees with signs) is constant wherever derived Hom is bounded, and an
  Ext-finite special fibre gives the same upper vanishing bound at the
  generic fibre. This holds over every field, also for vector-bundle
  families, and includes ordinary module families.
- (b) Assume `k` algebraically closed. Then `chi_A(K_g,Y)=chi_A(K_h,Y)` for
  `g,h in Aut(A)^0` whenever both are defined. If `Omega_A^d K` is stably
  `K_phi`, `d>0` is odd, and the image of `phi` in `pi_0 Aut(A)` has odd
  order, there is a rational virtual projective class
  `alpha_K in K_0(proj A) tensor Q` with `chi_A(K,Y)=dim Hom_A(alpha_K,Y)`
  for every such `Y`. If `A=tensor_(i=1)^r A_i` and each factor has an exact
  sequence `0->(M_i)_(phi_i)->P_i->M_i->0` with `P_i` projective and
  `phi_i in Aut(A_i)^0`, then
  `chi_A(tensor M_i,Y)=2^(-r) dim Hom_A(tensor P_i,Y)` for every Ext-finite
  pair `(tensor M_i,Y)`, with arbitrary `Y`.
- (c) For finite lists `K_i,Y_j` with all pairs Ext-finite, where each `K_i`
  is a finite direct sum of finite-pd modules, the odd-return modules of (b),
  and the tensor modules of (b), every row of `[chi_A(K_i,Y_j)]` lies in the
  `Q`-span of the `|A|` projective-Hom rows; so this matrix has rank at most
  `|A|`, and it is the Hom-dimension matrix when all positive Ext groups
  vanish. No self-injectivity or finite pd of the return modules is assumed.

Evidence:

- [General irreducible-family constancy](notes/2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md), section 1
- [Bounded complex families and fixed-module maps](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md), section 4.2
- [Connected Euler constancy, projective corrections and generic tensor proof](notes/2026-09-09-040945-connected-euler-pairings-and-triangular-homological-repairs.md)
- [Jørgensen–Şega source families and the exponential special fibre](notes/2026-09-09-045218-jorgensen-sega-euler-pairings-and-the-exponential-special-fibre.md)

Dependencies: none

### 25. Controlled Tor pairings bound triangularly induced self-orthogonal semibricks

Status: proved/agent

Statement: Let `k` be algebraically closed, `H,A` finite-dimensional, `L` a
finite `H`–`A`-bimodule, `Gamma=[[H,L],[0,A]]` and `e=1_H`. Let
`V_1,...,V_m` be pairwise Hom-orthogonal right `H`-bricks, each with
`pd_H V_i<=d` for a fixed `d>=1`. Put `X_i=V_i tensor_H eGamma`,
`Y_i=V_i tensor_H L` and `T_(i,s)=Tor_s^H(V_i,L)`. Suppose `direct-sum X_i`
is self-orthogonal. Then `m<=|H|+|A|=|Gamma|` if either all `T_(i,s)=0` for
`1<=s<d` and each `T_(i,d)` is in the finite-direct-sum class of claim 24(c),
or every `T_(i,s)`, `1<=s<=d`, is in that class and every pair
`(T_(i,s),Y_j)` is independently known to be Ext-finite. The `X_i` remain
pairwise Hom-orthogonal bricks; `H` need not have finite global dimension and
no projectivity or injectivity of `L` is assumed. In the
single-terminal-Tor case with the NRS head of claim 45 and `m>=2`, the
stronger bound `m<=|A|` holds. When this NRS old corner `A` is local,
self-orthogonality already forces every `Tor_1^H(V_i,L)` to vanish, so
membership of every `Tor_2^H(V_i,L)` in the stated class alone excludes every
`m>=2`.

Evidence:

- [Derived induction, Tor truncation and the common Euler row span](notes/2026-09-09-040945-connected-euler-pairings-and-triangular-homological-repairs.md)
- [Automatic first-Tor vanishing over a local old corner](notes/2026-09-09-042817-all-quantum-exterior-euler-pairings-and-triangular-induction.md)

Dependencies: `boundedness-counterexample:24`

### 26. Short-local Euler pairings bound arbitrary triangular semibricks

Status: proved/agent

Statement: Let `A` be a finite-dimensional split local algebra over any
field `k`, `J=rad A`, `J^3=0`, and `a=dim_k A`. Every pair of finite right
modules `K,Y` with `Ext_A^n(K,Y)=0` eventually satisfies
`chi_A(K,Y)=dim K·dim Y/a`; for every `Z in D^b(mod A)` with `RHom_A(Z,Y)`
bounded, `chi_A(Z,Y)=(sum_s(-1)^s dim H^s(Z))·dim Y/a` (derived Euler
characteristics summed over all integer degrees). Let `H` be any
finite-dimensional `k`-algebra, `L` any finite `H`–`A`-bimodule,
`Gamma=[[H,L],[0,A]]` and `e=1_H`. Every self-orthogonal semibrick
`X_1,...,X_m` of right `Gamma`-modules whose restrictions `V_i=X_i e` have
finite `pd_H` satisfies `m<=|H|+1=|Gamma|`. No induction, brick,
Hom-orthogonality or Tor hypothesis is imposed on the `V_i`, `L` is
arbitrary, and brick endomorphism rings may be nonsplit. If the `V_i` are the
NRS colour heads of claim 45, then `m<=2`; if also `X_i=V_i tensor_H eGamma`,
no such system with `m>=2` exists. Boundedness for arbitrary self-orthogonal
`Gamma`-modules is not asserted.

Evidence:

- [Short-local recurrence, bounded complexes and arbitrary semibricks](notes/2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md)
- [Independent quantum-exterior special-case proof](notes/2026-09-09-042817-all-quantum-exterior-euler-pairings-and-triangular-induction.md)

Dependencies: `boundedness-counterexample:24`

### 27. Finite-pd self-orthogonal modules descend across local coefficient extensions

Status: proved/agent

Statement: Let `A` be a finite-dimensional `k`-algebra and `R` any
finite-dimensional local `k`-algebra with residue `k`-algebra `k`. Extension
`S|->S tensor_k R` and reduction `X|->X/X rad R` induce inverse bijections on
isomorphism classes of finite-pd self-orthogonal modules over `A` and
`A tensor_k R`. They preserve projective dimension and the number of
nonisomorphic indecomposable summands, so finite-pd Boundedness holds for one
algebra exactly when it holds for the other. Neither commutativity nor a
Frobenius assumption on `R` is required.

Evidence:

- [Ext comparison, radical layers and the constant-lift proof](notes/2026-09-09-012429-noncommutative-local-coefficients-and-self-orthogonality.md)
- [Earlier commutative Hom-complex proof](notes/2026-09-09-005844-self-orthogonal-modules-over-local-commutative-thickenings.md)

Dependencies: none

### 28. Every rigid module over a dual-number extension is induced

Status: proved/agent

Statement: Let `A` be any finite-dimensional algebra over any field `k`,
`R=k[t]/(t^2)` and `B=A tensor_k R`. Extension `S|->S tensor R` and
reduction `X|->X/Xt` induce inverse bijections on isomorphism classes of
finite rigid modules, and of finite self-orthogonal modules, over `A` and
`B`. They preserve projective dimension, including infinity, and basic
summand count. For arbitrary finite `A`-modules `S,T` and every `n>=0`,
`Ext_B^n(S tensor R,T tensor R)≅Ext_A^n(S,T) tensor R`. In particular
`BC(A)<=>BC(B)` and `ARC(A)<=>ARC(B)`, for right modules; if `A` is
self-injective, so is `B` and the latter equivalence specializes to
Tachikawa II. No finite-pd or initial `R`-freeness hypothesis is imposed.

Evidence:

- [Connected scaling, the relative extension and its splitting](notes/2026-09-09-012429-rigid-modules-over-dual-number-extensions.md)

Dependencies: none

### 29. Flat Artinian deformations preserve the specified Boundedness bounds

Status: proved/agent

Statement: Let `R` be a finite-dimensional commutative local `k`-algebra
with radical `J` and residue `k`, let `B` be a finite free central
`R`-algebra, and put `A=B/BJ`. Every finite-pd self-orthogonal right
`B`-module `X` reduces to a self-orthogonal `A`-module `S=X/XJ`, with
`pd_A S=pd_B X` and `|S|=|X|`. Every finite-pd self-orthogonal
A-module lifts uniquely up to isomorphism, giving a bijection on all
compatible families and equivalence of finite-pd Boundedness. If `J^2=0` and `dim_k J>=2`, the same self-orthogonality and
summand-count conclusion holds for every `R`-free self-orthogonal `X`,
without finite pd. For any `R`-free `X`, `pd_B X=pd_A(X/XJ)`, allowing
infinity. No splitting `A->B` is assumed.

Evidence:

- [Unique lifts and compatible families](notes/2026-12-04-135750-unique-lifting-of-finite-pd-self-orthogonal-modules-over-central-deformations.md)
- [Resolution reduction, highest Ext and the square-zero recurrence](notes/2026-09-09-012429-self-orthogonality-under-flat-artinian-deformations.md)

Dependencies: none

## Obstructions to general proof routes

### 30. A maximal self-orthogonal simple with infinite projective and injective dimension

Status: proved/agent

Statement: Over any field `k`, let `A=kQ/(ax,x^2,yx,y^2,yc,ca)`, with arrows
`a:0->1`, `c:1->0` and `x,y:1->1`, in traversal order; `A` has dimension
ten. Its simple right module `S` at vertex zero is self-orthogonal and has
infinite projective and injective dimension. Every rigid finite right module
`N` with `Ext_A^i(S,N)=Ext_A^i(N,S)=0` for every `i>0` belongs to `add(S)`;
so `S` is maximal with respect to adjoining self-orthogonal summands, with
one indecomposable type over a two-simple algebra. Its subcategory
`thick(S)` is equivalent to `D^b(mod k)` but is neither left nor right
admissible in `D^b(mod A)`. The positive-Ext perpendicular `S^perp` has no
finite Ext-progenerator, and `^perp S` has no finite Ext-injective
cogenerator.

Evidence:

- [Periodic resolutions, perpendicular normal form and maximality proof](notes/2026-09-08-204123-ten-dimensional-maximal-self-orthogonal-simple.md)
- [Adjoint and perpendicular-generator obstructions](notes/2026-09-08-205302-maximality-does-not-supply-adjoints-or-perpendicular-generators.md)

Dependencies: none

### 31. Self-orthogonality lifts formally but need not specialize under flat degeneration

Status: proved/agent

Statement: For a finite free `C[[t]]`-algebra `A_R`, every finite
`A_0`-module `M_0` with `Ext^2(M_0,M_0)=0` has a free lift `M_R`, unique up to
an isomorphism inducing the identity on `M_0` if `Ext^1(M_0,M_0)=0`.
Self-orthogonality of `M_0` implies self-orthogonality of `M_R` and of its
generic fiber, `End(M_R)/t End(M_R)=End(M_0)`, `pd_(A_R) M_R<=pd_(A_0) M_0`
when finite, and `id_(A_K) M_K<=id_(A_0) M_0` when finite. Conversely, for
the diamond `0--a->1--b->3`, `0--c->2--d->3` and `A=C[t]Q/(ab-tcd)`, all
fibers have global dimension two and the same primitive Cartan matrix, and
`A_0` is monomial. The generic module `S_0 direct-sum P_2` is
self-orthogonal of dimension vector `(1,0,1,1)`, but every special-fiber
module of that vector has second self-Ext isomorphic to `C`; no finite
ramified base change repairs this failure.

Evidence:

- [Unavoidable diamond obstruction and formal lifting proof](notes/2026-09-08-204123-self-orthogonality-and-deformation-transport.md)

Dependencies: none

### 32. Arbitrary syzygies occur inside faithful full-rank cotilting modules

Status: proved/agent

Statement: Let `A` be a split basic finite-dimensional `C`-algebra of finite
global dimension and `R` a nonzero finite right `A`-module. Put
`B=[[C,R],[0,A]]` and `U=D(_B B)`, with old `A`-modules embedded at zero
new-vertex component. Then `U` is faithful, basic, tilting and cotilting,
with `|U|=n(B)=n(A)+1`, and `R` is a direct summand of `Omega_B U`. For every
`m>=1`, `Ext_A^m(R,R)` occurs as a direct summand of both
`Ext_B^m(Omega U,Omega U)` and `Ext_B^(m+1)(U,P(U))`, where `P(U)` is the
minimal projective cover. In particular such a `U` can have `pd U=2`,
nonrigid `Omega U` and nonzero `Ext_B^2(U,P(U))`.

Evidence:

- [One-point extension construction and explicit dimension-seven example](notes/2026-09-08-205302-arbitrary-syzygies-in-faithful-cotilting-modules.md)

Dependencies: none

### 33. Almost split extensions survive generator Hom functors

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field, `V` a
finite right generator, `B=End_A(V)` with ordinary composition, and
`F=Hom_A(V,-)` with right `B`-action by precomposition. If `M` is an
indecomposable nonprojective right module outside `add(V)`, then
`Ext_B^1(F(M),F(tau M))!=0`. If `tau M` is isomorphic to `M`, then `F(M)` is
rigid if and only if it is projective, if and only if `M` belongs to
`add(V)`. For `R=k<x,y>/(x^2,y^2,yx+qxy)`, `q!=0`, every regular
indecomposable module is `tau`-fixed, including arbitrary lengths,
closed-point blocks over nonsplitting fields, and the blocks at infinity; the
conclusion applies to every finite generator `V` over `R`.

Evidence:

- [Almost split sequence proof](notes/2026-09-08-173026-almost-split-extensions-survive-generator-hom.md)
- [Transpose calculation for all regular blocks](notes/2026-09-08-185819-open-orbit-framing-bound-and-regular-extensions.md)

Dependencies: none

### 34. A self-orthogonal module with a stable twisted return is projective

Status: proved/agent

Statement: Let `B` be a finite-dimensional algebra over any field, `phi` a
`k`-algebra automorphism and `M` a finite self-orthogonal right `B`-module.
If `Omega_B^d M` is isomorphic to `M_phi` in the stable category for some
`d>0`, then `M` is projective. Over an algebraically closed field, rigidity
alone implies stable periodicity under the same return hypothesis. This does
not require `B` to be self-injective and does not apply to a recurrence
confined to an auxiliary syzygy of `M`.

Evidence:

- [Connected automorphism orbits, stable identity and scalar extension](notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md)

Dependencies: none

### 35. First-Ext obstruction for quotients of a new-source projective

Status: proved/agent

Statement: Let `B` be a split one-point extension of a finite-dimensional
algebra `A`, let `P` be the new-source indecomposable projective, and write
`rad P=R` as a right `A`-module on the old vertices. For every
`A`-submodule `L` of `R` there is a natural isomorphism
`Ext_B^1(P/L,P/L)=Hom_A(L,R/L)`. In particular, if
`R=direct-sum_{i=1}^r M_i` and every ordered cross-Hom `Hom_A(M_i,M_j)`,
`i!=j`, is nonzero, then no quotient by a nonempty proper direct sum of the
`M_i` is rigid; if all cross-Hom spaces are one-dimensional, its first
self-Ext dimension is `|S|(r-|S|)` for the subset `S` defining the kernel.
If `A` is local, `Hom_A(L,R/L)` is nonzero for every nonzero proper
submodule `L<R`, so no proper nontrivial quotient `P/L` is rigid. For the
two-dimensional Schulz quantum-exterior modules with distinct rational
parameters every ordered cross-Hom is one-dimensional.

Evidence:

- [`2026-07-22-153607-one-point-quotient-ext1-obstruction.md`](notes/2026-07-22-153607-one-point-quotient-ext1-obstruction.md)

Dependencies: none

## Tensor amplification and graded ordering

### 36. Exact tensor-word criterion and tensor amplification

Status: proved/agent

Statement: Let `A` be a finite-dimensional `k`-algebra and let
`M_1,...,M_m` be elementary indecomposable self-orthogonal modules. Call an
ordered pair `(r,s)` positive when `Ext_A^d(M_r,M_s)=0` for every `d>0`, and
strong when it is positive and `Hom_A(M_r,M_s)=0`. For tensor words
`M_u,M_v` of a common length `t`,
`Ext_{A^(tensor t)}^{>0}(M_u,M_v)=0` if and only if some coordinate
`(u_j,v_j)` is strong or every coordinate is positive. Every tensor word is
indecomposable, and a set of words satisfying this criterion in both
directions is a basic self-orthogonal family whenever each distinct pair has
a strong coordinate in at least one direction. Consequently:

- (a) If `A` is split of rank `n`, every `End_A(M_r)/rad End_A(M_r)=k`, and
  `Ext_A^d(M_r,M_s)=0` for every `d>=0` whenever `r<s`, then for every weak
  composition `c` of `t` the distinct tensor words with `c_r` copies of
  `M_r` form a basic self-orthogonal module over `A^(tensor t)` with
  `t!/(c_1!...c_m!)` summands; if `m>n`, this exceeds `n^t` for some `t` and
  `c`, so Boundedness fails.
- (b) If `A` is split of rank two with elementary indecomposable
  self-orthogonal `X,Y,Z` such that
  `Ext^{>0}(X,Y)=Ext^{>0}(Y,X)=Ext^{>0}(X,Z)=Ext^{>0}(Z,X)=Ext^{>0}(Y,Z)=0`
  and `Hom(X,Y)=Hom(X,Z)=Hom(Y,Z)=0`, then `X tensor X`, `X tensor Z`,
  `Y tensor Z`, `Z tensor X`, `Z tensor Y` are pairwise non-isomorphic
  indecomposable summands of a self-orthogonal module over the rank-four
  algebra `A tensor A`, a Boundedness counterexample.

Evidence:

- [`2026-07-22-072928-tensor-amplification-reduction.md`](notes/2026-07-22-072928-tensor-amplification-reduction.md)
- [`2026-07-22-091650-tensor-word-capacity-criterion.md`](notes/2026-07-22-091650-tensor-word-capacity-criterion.md)

Dependencies: none

### 37. Graded ordering bounds all tensor powers and shifts of a negative-Euler pool

Status: proved/agent

Statement: Let `E_i` be a finite exceptional family over a split
finite-global-dimension algebra `A`, and let `d(i,j)` be the largest nonzero
graded Hom degree when total Hom is nonzero. If rational `phi_i` satisfy
`d(i,j)>phi_j-phi_i` for every such off-diagonal pair, every basic presilting
family of shifted length-`t` tensor words has at most `|A|^t` members. The
bound transfers to a presilting family `F_i` with `End(F_i)=k` over a
same-rank split algebra when its graded Hom support contains that of `E_i`.
In particular, over any field let `A_r` have arrows `f:0->1`, `h:2->3`,
`g:0->3` and `t_1,...,t_r:1->2`, with `f t_i=t_i h=0`. For every `r>=0` and
`t>=1`, shifted tensor words in the ten projective complexes specified in the
evidence note have presilting basic count at most `4^t`. The pool's complex
`P_1 direct-sum P_3->P_0 direct-sum P_2` with matrix `[[f,0],[g,h]]` is
indecomposable presilting with self-Hom `k` in degree zero, `k^r` in degree
`-1` and zero elsewhere; its Euler self-pairing is `1-r`.

Evidence:

- [Graded ordering, specialization and all-power bound](notes/2026-09-13-151449-graded-tensor-word-ordering.md)
- [Exact GF(2) graded profile certificate](../../results/boundedness-counterexample/graded-square-zero-pool.md)

Dependencies: none

### 38. Graded Euler ordering bounds tensor powers with middle-arrow differentials

Status: proved/agent

Statement: Let `A` be a nonnegatively graded finite-dimensional algebra with
`A_0=k^n`, and let `X_i` be bounded linear projective complexes that are
presilting after forgetting internal grading and have `End_K(X_i)=k`. Let
`L_ij^p` be the coefficient-degree-zero degree-`p` chain maps `X_i->X_j`. If
rational `phi_i` satisfy `p>phi_j-phi_i` whenever `L_ij^p!=0` and
`(i,j,p)!=(i,i,0)`, every basic presilting family of shifted length-`t`
tensor words in the `X_i` has at most `n^t` members, for every `t>=1`. No
finite-global-dimension or Koszul hypothesis on `A` is needed. Over every
field, the criterion applies to the ten complexes of claim 37 over `A_2`
enlarged by `P_2^m->P_1^(m+1)` and `P_2^(m+1)->P_1^m` for every `m>=1`, with
the two middle arrows on adjacent matrix diagonals; this infinite source
family has bound `4^t` in every tensor power with arbitrary relative shifts.

Evidence:

- [Polynomial Euler pairing, constant-term order and all-field certificate](notes/2026-09-13-160834-graded-euler-ordering-with-middle-arrow-complexes.md)
- [Exact scalar-chain-map and full-Hom data](../../results/boundedness-counterexample/middle-arrow-tensor-pool.md)

Dependencies: `boundedness-counterexample:37` (for the ten source complexes)

### 39. Short tree-hereditary tensor powers satisfy the bound with arbitrary shifts

Status: proved/agent, with finite ingredients verified-computationally over GF(2)

Statement: For the thirty-module `d5` pool specified in the evidence, over
`GF(2)`, every basic presilting family of shifted length-`t` external tensor
products has at most `6^t` members for `t=1,2,3`. All integer shifts are
allowed.

Evidence:

- [Short tensor bounds and cyclic families](notes/2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
- [Presentations, exact finite scopes and certificate manifest](../../results/boundedness-counterexample/hereditary-hom-cycles.md)

Dependencies: none

### 40. Cyclic self-orthogonal tensor families and independent classes

Status: proved/agent, with the general eight-cycle exclusion computer-assisted

Statement: Over any field, let `H` be the path algebra of `0->1->2->3` and
`0->3`. Let `A,B,C,D,E,F` be its thin modules with supported arrows one and
dimension vectors `(0,1,0,0)`, `(0,0,1,0)`, `(1,0,0,1)`, `(0,1,1,0)`,
`(1,0,1,1)`, `(1,1,0,1)`. The eight length-six words displayed in the
evidence give a self-orthogonal module `T` over `H^(tensor 6)` with eight
brick summands, `pd T<=6`, `End(T)` the radical-square-zero oriented
eight-cycle, and primitive independent summand classes. More generally, for
every `t>=1`, any eight distinct words in these six modules over
`H^(tensor t)` whose direct sum is self-orthogonal and whose nonzero Hom maps
contain a directed eight-cycle have linearly independent classes in
`K_0(H^(tensor t)) tensor Q`.

Evidence:

- [Construction and all-length eight-cycle independence](notes/2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
- [Fixed-candidate and rank-cut certificate manifest](../../results/boundedness-counterexample/hereditary-hom-cycles.md)

Dependencies: none

### 41. Internal Hom degree bounds tensor powers of graded finite-pd modules

Status: proved/agent

Statement: Let `A` be a finite-dimensional nonnegatively graded algebra with
`A_0=k^n`, and let `M_i` be graded modules with finite graded projective
resolutions, `End_A(M_i)=k` and `Ext_A^{>0}(M_i,M_i)=0`. For each `i!=j`
with nonzero Hom and zero positive Ext, let `delta_ij` be the least internal
degree of a nonzero Hom map. If rational `phi_i` satisfy
`delta_ij>phi_j-phi_i` for every such pair, any basic presilting family of
shifted length-`t` tensor words in the `M_i` has at most `n^t` members, for
every `t>=1`. Over every field this applies to the fourteen-module `a31`
pool: the projectives and injectives over `H=k(0->1->2->3,0->3)` together
with the six modules `A,...,F` of claim 40; its bound is `4^t` for every
tensor power and arbitrary relative shifts. The eight-cycle of claim 40 has
graded Euler determinant `1-z^12` for the path-length grading.

Evidence:

- [Criterion, all-field proof and graded determinant](notes/2026-09-13-173256-internal-hom-degree-bounds-all-hereditary-tensor-powers.md)
- [Exact internal-degree certificate manifest](../../results/boundedness-counterexample/hereditary-hom-cycles.md)

Dependencies: `boundedness-counterexample:40` (for the eight-cycle)

### 42. The explicit v2-transport pool has tensor capacity exactly 2^t

Status: proved/agent

Statement: Over `GF(2)`, take the rank-two algebra with arrows `a:v1->v1`,
`c:v1->v2`, `d:v2->v1` and relations `aa`, `dcdc`, and `dc-dac`. Let
`M1,M2` be the explicit right modules of dimension vectors `[2,0]` and
`[6,2]` recorded in the evidence; they are indecomposable nonprojective
noninjective modules and all their positive self- and cross-Ext groups
vanish. Adjoin the two indecomposable projectives and two indecomposable
injectives. For this six-letter self-orthogonal pool, the direct
compatibility number is two and the three-module pattern of claim 36(b) does
not occur. At every tensor word length `t>=1`, its exact positive/strong
compatibility graph has clique number `2^t`, equal to the rank of
`A^(tensor t)`, with upper bound from the two-coloring
`{P2,I2,M2} disjoint-union {P1,I1,M1}` and attained by the `2^t` words on
`{M1,M2}`. Other modules over the host are not classified.

Evidence:

- [`2026-07-22-160446-v2-transport-pair-tensor.md`](notes/2026-07-22-160446-v2-transport-pair-tensor.md)
- [`2026-08-25-074002-v2-all-tensor-powers.md`](notes/2026-08-25-074002-v2-all-tensor-powers.md)
- [`v2-transport-pair-tensor-gf2.md`](../../results/boundedness-counterexample/v2-transport-pair-tensor-gf2.md)

Dependencies: `boundedness-counterexample:36`

### 43. The non-gentle rank-three relation-plane pools have exact all-length tensor capacity

Status: verified-computationally

Statement: Over `GF(2)`, consider the rank-three quiver with `a,b:v0->v1`,
`c,d:v1->v2`, and a two-dimensional relation plane in `span{ac,ad,bc,bd}`.
The 35 planes form five `GL(2,2) x GL(2,2)` orbits of sizes `3,3,9,18,2`,
represented by the two rulings, tangent, split secant, and nonsplit secant.
For the non-gentle tangent representative `(ac,ad+bc)` and ruling-left
representative `(ac,ad)` (simple projective dimensions `(2,1,0)`), no basic
self-orthogonal right module with more than three summands has every summand
of total dimension at most seven; ruling-right follows by opposite duality.
For the complete elementary self-orthogonal pools found in this range, the
exact unrestricted tensor-word capacity is `3^t` for every word length
`t>=1`. This does not prove Boundedness for either algebra.

Evidence:

- [`2026-07-22-191454-rank3-relation-plane-boundary.md`](notes/2026-07-22-191454-rank3-relation-plane-boundary.md)
- [`rank3-relation-plane-gf2-d7.md`](../../results/boundedness-counterexample/rank3-relation-plane-gf2-d7.md)

Dependencies: `boundedness-counterexample:36`

## Triangular, localization and polarized constructions

### 44. Second Tor obstructs the nonsplit localization thickening

Status: proved/agent

Statement: For every field `k` and `m>=3` there is an explicit split basic
three-simple algebra `B_m`, of dimension `3+3m+m(m-1)(2m-1)^2`, and `m`
three-dimensional right modules `M_i` forming a semibrick, such that every
`Ext^1_(B_m)(M_i,M_j)` vanishes but, writing `r=m-1`,
`dim Ext^2_(B_m)(M_i,M_j)>=(r-1)(r^4-r^2-1)-delta_ij>0`. The construction is
a nonsplit square-zero extension of the three-vertex
Neeman–Ranicki–Schofield algebra for `k^m`; its first change-of-rings
transgression is an isomorphism on every ordered pair, so inflation kills all
old second-Ext classes, and the positive second-Ext groups over `B_m` arise
from the next Tor module. Hence no member of this family gives a Boundedness
counterexample via the displayed semibrick.

Evidence:

- [Explicit multiplication, both transgressions and all-field lower bound](notes/2026-09-08-235003-second-tor-obstructs-localization-thickening.md)
- Neeman–Ranicki–Schofield, arXiv:math/0205034v2, TeX874–1073

Dependencies: none

### 45. Terminal obstructions for NRS triangular repairs

Status: proved/agent

Statement: Let `H=H_m` have arrows `a_j:1->2`, `b_j:2->3` for
`j=1,...,m` and relations `a_jb_k=0` for `j!=k` (the NRS head), with thin
colour modules `V_i`. For a finite-dimensional algebra `A` and finite
`H`–`A`-bimodule `L`, put `Gamma=[[H,L],[0,A]]`, `e=e_1+e_2+e_3` and
`X_i=V_i tensor_H eGamma`.

- (a) Let `f_l:e_3L->(X_l)_A` be the terminal structure map. If
  `Tor_2^H(V_i,L)=0` and `f_l` factors through an injective right
  `A`-module, restriction gives a surjection
  `Ext^2_Gamma(X_i,X_l)->Ext^2_H(V_i,V_l)`, whose target has dimension
  `(m-1)(m-2)+1-delta_il`. Injectivity of either `e_3L` or `e_2L` suffices
  for the factorization hypothesis.
- (b) Let `m>=2`, `A` nonzero, `r_j in A` and `s_j in rad A`. Set `L_3=A`,
  `L_2=L_1=A^m`, with `b_k` acting by left `s_k` into coordinate `k` and
  `a_j` by left `r_j` from coordinate `j` into coordinate `j`, and put
  `N_l=A direct-sum direct-sum_(j!=l) A/r_jA`. Then every ordered pair
  satisfies `dim Ext^3_Gamma(X_i,X_l)>=(m-1)^2 dim top N_l>=(m-1)^2
  dim(A/rad A)>0`. No injectivity of `A` or vanishing of terminal Tor is
  assumed.

Evidence:

- [Head-map lifting through an injective module; second-syzygy decomposition](notes/2026-09-09-005844-injective-factorization-and-terminal-tor-obstructions.md)
- [Original terminal-injective special case](notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md)

Dependencies: none

### 46. Annihilated degree-two arrows force acyclic presilting support

Status: proved/agent

Statement: Let `E` be a finite-dimensional nonnegatively graded `k`-algebra
with zero differential, `E^0=k^m` and `E^1=0`. Write `J=E^(>0)`, and let
`B in E^2` be a `k^m`-bimodule with `BJ=JB=0` and `B∩J^2=0`. Form the quiver
with `dim_k(e_jBe_i)` arrows `i->j`. For every presilting object of
`perf(E)`, the vertices appearing in any finite minimal projective dg model
induce an acyclic subquiver; such models exist for all perfect retracts. If
additionally `e_iJe_i=0` for every `i` and `e_jBe_i!=0` for every `i!=j`,
every nonzero presilting object is `(e_iE)[s]^r` for one vertex `i`, integer
`s` and `r>=1`, and `perf(E)` has no silting object when `m>=2`. The
conclusions hold over every field.

Evidence:

- [Graded orbit dominance, cycle traces and the retract argument](notes/2026-09-09-025416-annihilated-arrows-and-the-full-asymmetric-triple.md)
- [Earlier complete-arrow proof](notes/2026-09-09-005844-quantum-pencil-dg-model-and-small-orbit-categories.md)

Dependencies: none

### 47. Quantum-pencil thick closures have no new presilting types

Status: proved/agent

Statement: Let `q in k^×` have infinite order, choose distinct
`c_1,...,c_m in k` and nonzero `mu_i`. There is an explicit split basic
three-simple algebra `Gamma` of dimension `8+8m` with four-dimensional right
modules `X_i` of dimension vector `(1,1,2)`, specified in the evidence.

- (a) If the `mu_i` lie in distinct `q^Z`-orbits, then `Hom(X_i,X_j)` is `k`
  for `i=j` and zero otherwise, `Ext^2(X_i,X_j)` is `k` for `i!=j` and zero
  otherwise, every other positive Ext vanishes, each `X_i` has infinite
  projective and injective dimension, and every nonzero presilting object of
  `thick(X_1,...,X_m)` in `D^b(mod Gamma)` is `X_i[s]^r` for some `i`,
  integer `s` and `r>=1`. Such parameters exist for every `m` over `C` with
  `q=2`.
- (b) For arbitrary nonzero `mu_i`, every nonzero presilting object of
  `thick(X_i,X_j)`, for any two colours, is copies of a shift of one of those
  modules; the same holds for `thick(X_i,X_j,X_l)` whenever the parameter set
  is `{mu,mu/q^2,mu/q^4}`, `{mu,mu/q,mu/q^3}`, or `{mu,mu/q^2,mu/q^3}`. No
  restriction on cone length, shifts, multiplicities or retracts is imposed.

Evidence:

- [Presentation, exact infinite resolution, Ext table and formality](notes/2026-09-09-002438-rigid-heads-twisted-tails-and-terminal-tor.md)
- [Strict dg model, all-gap pair formality and explicit ternary gauge](notes/2026-09-09-005844-quantum-pencil-dg-model-and-small-orbit-categories.md)
- [Full asymmetric-triple classification](notes/2026-09-09-025416-annihilated-arrows-and-the-full-asymmetric-triple.md)

Dependencies: `boundedness-counterexample:46`

### 48. Six maximal self-orthogonal bricks with no shifted-module partners

Status: proved/agent

Statement: Over any field `k`, let `H` have three arrows `a_0,a_1,a_2:0->1`,
three arrows `b_0,b_1,b_2:1->2`, and relations
`a_0b_2-a_1b_0=a_0b_2-a_1b_2=a_0b_1-a_2b_0=a_0b_1-a_2b_1=0`. Its six
indecomposable right modules `M_i` of dimension `(1,1,1)` are
self-orthogonal bricks. For an indecomposable module `N` and integer `r`,
`M_i direct-sum N[r]` is presilting exactly when `r=0` and `N≅M_i`. Every
self-orthogonal module of dimension `(t,t,t)`, `t>0`, with no endpoint-simple
direct summand is `M_i^t` for a unique `i`. Neither total one-sided
orthogonal to `M_i` in `D^b(mod H)` contains a nonzero pretilting object
(vanishing self-Hom in every nonzero degree), and neither contains a nonzero
presilting object represented, up to shift, by a two-term projective complex.
No maximal-presilting assertion for arbitrary complex partners is made.

Evidence:

- [Faithful middle evaluation, composition bound and Euler identity](notes/2026-09-13-144239-six-maximal-self-orthogonal-bricks.md)
- [Two-term exclusion with arbitrary projective multiplicities](notes/2026-09-13-151449-two-term-orthogonal-exclusion.md)

Dependencies: none

### 49. Symmetric local algebras have finite Euler matrices of unbounded rank

Status: proved/agent

Statement: Over every field `k` and integer `r>=1`, the symmetric split local
algebra `A_r=(k[x,y]/(xy,x^2-y^3))^(tensor r)` admits `2^r` finite sources
and `2^r` finite targets with all positive cross-Ext zero and Hom dimension
matrix of rank `2^r` over `Q`. For `m>=4` put `p=m-2`, `q=m-1`,
`B=k[x,y]/(xy,x^p-y^q)`, `A=B^(tensor m)`, `K_x=B/xB`, `K_y=B/yB` and
`Y=B/(x-y)B`. Let `C_j` have `K_x` in tensor factor `j` and `K_y` elsewhere,
and `U_l` have `B` in factor `l` and `Y` elsewhere (the polarized setup).
Then positive Ext vanishes in both directions between every `C_j` and `U_l`,
and `Homdim(C_j,U_l)=m-2+delta_jl`. For `T_i=direct-sum_(j!=i)C_j` this gives
`Homdim(T_i,U_l)=(m-1)(m-2)+1-delta_il`, exactly the NRS second-Ext matrix of
claim 45(a). These are Ext-free pair data; no connecting bimodule or
Boundedness witness is asserted.

Evidence:

- [Exact zero divisors, tensor polarization and common-map obstruction](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md)

Dependencies: `boundedness-counterexample:45`

### 50. Polarized realization requires residual tails and a different common middle

Status: proved/agent

Statement: Use `A,B,C_i,U_i` from claim 49 with `m>=5`, `p=m-2`, `q=m-1`,
and put `Z=B/(x+y^(q-1))B`; let `W_k` have `B` in factor `k` and `Z`
elsewhere. There are no fixed finite `A`-modules `R,M` and maps `R->M` with
respective kernels `C_i` and cokernels `U_i` for every `i`. For the NRS head
`H_m` of claim 45, suppose a finite `H_m`–`A`-bimodule `L` has
`Tor_1^H(V_i,L)=0`, `V_i tensor_H L≅U_i` and elementary omission kernels
`ker([B_l]_(l!=i):L_3^(m-1)->L_2)≅C_i`. Set `E_i=coker([B_l]_(l!=i))`,
`P=ker(direct-sum E_i->L_1)` and `Q=coker(direct-sum E_i->L_1)`, using the
maps induced by the arrows `a_i`. For each `k`, at least one of `P,Q` has
infinitely many nonzero `Ext_A^n(-,W_k)`. If every `E_i≅rad U_i`, then `L_3`
is neither projective nor isomorphic to `rad A direct-sum P_0` for any
projective `P_0`; this permits arbitrary maps and arbitrary cokernel of the
total map `[B_1,...,B_m]:L_3^m->L_2`. The quotient configuration with `P=0`,
`Q=k` and `E_i=rad U_i` does exist, but its connecting `B` maps and
transgression are not asserted to exist. All statements hold over every
field.

Evidence:

- [Common-map Euler obstruction](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md), section 4
- [Residual tails, fibre products and all radical-middle epimorphisms](notes/2026-09-09-055019-polarized-quotients-and-the-common-middle-obstruction.md)
- [Ext growth and coordinate intersections for arbitrary total cokernel](notes/2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md)

Dependencies: `boundedness-counterexample:24`, `boundedness-counterexample:45`,
`boundedness-counterexample:49`

### 51. Polarized colour maps require large stable Ext images

Status: proved/agent

Statement: Use the polarized `A,C_i,U_i` of claim 49 with `m>=5` over any
field. Put `E_i=rad U_i`, `u_i:E_i->U_i`, `D=2m-3`, `c_0=D·2^(m-1)`,
`b_n=binom(n+m-2,m-2)`, `a_n=binom(n+m-3,m-3)`. Suppose maps `B_i:M->L`
between finite `A`-modules have `ker B_-i≅C_i` and `coker B_-i≅E_i`, where
`B_-i` is the map from `M^(m-1)` with all columns except `i`. Write
`pi_i:L->E_i` for the quotient and `f_i=pi_i B_i`. For
`r_(i,n)=rank Ext_A^n(u_i f_i,U_i)`, every `i` and `n>=3` satisfy
`r_(i,n-1)+r_(i,n)>=(c_0-2)b_n-2^m a_n-2b_(n+1)>0`. Thus every `u_i f_i` is
nonzero modulo maps through projectives, and at most one `f_i` can be split
epic; these conclusions allow arbitrary total cokernel and impose no
transgression condition. If additionally the induced maps
`C_j->M->E_l->U_l` from the allowed omission coordinates span
`Hom_A(C_j,U_l)` for every `j,l`, then there is no decomposition
`M=N direct-sum (direct-sum_h E_h^(r_h))` with `underline Hom_A(C_j,N)=0` for
even one `j` (underline Hom: maps modulo those through projectives); in
particular no such middle has `N` in the stable thick subcategory generated
by `U_1,...,U_m`. Not all shifted-`E` middles or connecting bimodules are
excluded.

Evidence:

- [Colour-map Ext images, split maps and stable residues](notes/2026-09-09-073714-colour-map-ext-images-and-unshifted-middle-obstructions.md)
- [First shifted-E maps and the excluded coordinate-frame repair](notes/2026-09-09-073714-shifted-radical-middles-and-the-unrepairable-frame.md)

Dependencies: `boundedness-counterexample:49`, `boundedness-counterexample:50`

### 52. Every polarized syzygy map to a colour module lands in its radical

Status: proved/agent

Statement: Use the polarized `A,C_i,U_i` of claim 49 with `m>=5` over any
field, and put `E_i=rad U_i`, `R=Y^(tensor m)`, `b_n=binom(n+m-2,m-2)`,
`a_n=binom(n+m-3,m-3)` and `c_0=(2m-3)2^(m-1)`.

- (a) For every `h,l` and `n>=0`, the map `Ext_A^n(E_h,U_l)->Ext_A^n(E_h,k)`
  induced by the top quotient is zero, so every map `Omega^n E_h->U_l` from
  a minimal syzygy, including `n=0`, has image in `E_l`.
  `dim Ext_A^n(E_h,U_l)` is `(c_0-1)b_n` when `h=l` and `b_n+(2^m-1)a_n`
  when `h!=l`, including `n=0`.
- (b) `Ext_A^n(E_l,U_l)≅(U_l/soc U_l)^(b_n)` as `A`-modules. For `h!=l`
  there is an `A`-module splitting
  `Ext_A^n(E_h,U_l)≅(R/soc R)^(a_n) direct-sum k^(b_n)` whose first summand
  is the canonical image of `Ext_A^n(U_h,U_l)`; every sum of radical
  coefficients times natural cohomology operators kills the complementary
  semisimple summand and has exactly its image rank on the first summand.
  The splitting can be fixed in all degrees so that every homogeneous
  `f in Ext_A^d(E_h,E_h)`, `d>=0`, preserves both summands for every cross
  target `U_l`. Every such `f` completes to a morphism of
  `E_h->U_h->k->E_h[1]`; its cross action is the direct sum of the induced
  actions on the canonical image and on the kernel in `Ext_A^(n+1)(k,U_l)`,
  and ranks add exactly, also for tuples of classes of different degrees.
- (c) For the socle inclusion `s_i:k->E_i`, pullback to `Ext_A^n(k,U_l)` is
  zero when `l!=i` and is coefficient-top projection when `l=i`, for every
  `n>=0`. Every cross-colour source-lifting obstruction in
  `ker[Ext_A^(d+1)(k,U_i)->Ext_A^(d+1)(U_j,U_i)]`, `j!=i`, is realized by an
  actual class `s_i beta` with `beta in Ext_A^d(E_j,k)`, for every `d>=0`.
  Every `f in Ext_A^d(E_j,E_i)`, `j!=i`, decomposes as
  `f=t u_j+s_i gamma+delta_i beta` with `t in Ext_A^d(U_j,E_i)`,
  `gamma in Ext_A^d(E_j,k)`, `beta in Ext_A^(d-1)(E_j,k)` (omitted at
  `d=0`) and `delta_i:k->E_i[1]` the connecting map; at every `U_l` with
  `l!=i` the source and socle parts act as zero, so `f` acts through
  `delta_i^*` and kills the canonical image of `Ext_A^n(U_i,U_l)` for every
  `n>=0`.

No simultaneous omitted-map realization is asserted.

Evidence:

- [All-degree augmentation maps and exact dimensions](notes/2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md)
- [Cross Ext splitting as modules and exact operator ranks](notes/2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md)
- [Every own-colour extension preserves the fixed splitting](notes/2026-09-09-113436-every-own-colour-extension-preserves-the-cross-ext-splitting.md)
- [Socle actions and every cross-colour lifting obstruction](notes/2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md)

Dependencies: `boundedness-counterexample:49`

### 53. All positive odd-syzygy middles are excluded

Status: proved/agent

Statement: Use the polarized `A,C_i,U_i` of claim 49, with `m>=5` over any
field, and put `E_i=rad U_i`. There are no finite maps `B_i:M->L` with
`ker B_-i≅C_i` and `coker B_-i≅E_i`, where `B_-i` omits column `i`, if `M` is
a projective plus any finite direct sum of positive odd syzygies of the
`E_h` and `U_h`. Degrees, colours, multiplicities, all maps and kernel
embeddings are unrestricted; no epimorphy, total-cokernel or
transgression-frame hypothesis is required.

Evidence:

- [The universal odd-middle exclusion and odd-U stabilization](notes/2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
- [The tensor-probe criterion](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)

Dependencies: `boundedness-counterexample:52`, `boundedness-counterexample:55`

### 54. Natural even operators exclude common-arrow constructions

Status: proved/agent

Statement: Use the polarized `A,C_i,U_i` of claim 49, `m>=5` and
`E_i=rad U_i`. Let `chi_s,psi_s` be the degree-two operators for
`x_s^(m-2)-y_s^(m-1)` and `x_sy_s`. Suppose finite maps `B_i:M->L` have
`ker B_-i=C_i` and `coker B_-i=E_i`, where `B_-i` omits column `i`, and put
`f_i=pi_iB_i` for the quotient `pi_i:L->E_i`. Over every field, no such
diagram has `M=P direct-sum direct-sum_(i,a) Omega^(2s_(i,a))E_i`, with `P`
projective and finitely many `s_(i,a)>=0`, when each own-colour component of
`f_i` is `Theta_(i,a)(E_i)` for an `A`-coefficient homogeneous
degree-`s_(i,a)` polynomial in `chi_s,psi_s` (each operator of degree one)
and other-colour components are stably zero. Degrees, coefficients and
multiplicities are unrestricted; `s=0` includes coefficient multiplication.
The exclusion persists if other-colour components are replaced by
socle-factor maps through `k->E_i` and arbitrary extra sources with such
components are added, retaining own-colour polynomial outputs separately.
Stable means modulo projectives; no total-cokernel, epimorphy or
transgression-frame hypothesis is required.

Evidence:

- [All natural even-operator middles over every field](notes/2026-09-09-110957-all-natural-even-operator-middles-are-excluded.md)
- [Separate socle-factor components cannot repair natural systems](notes/2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md)
- Eisenbud (1980), Section 1, Proposition 1.3 and Corollaries 1.4–1.5, with
  checked source locators in the evidence

Dependencies: `boundedness-counterexample:49`, `boundedness-counterexample:50`,
`boundedness-counterexample:52`

### 55. Tensor probes constrain own-colour period maps

Status: proved/agent

Statement: In the polarized setup of claim 49 over any field, `m>=5`, set
`N=B/(x-y^2)`, `T_i=B_i tensor N_else`, and `E_i=rad U_i`. Let `M` be
projective plus any finite sum of `Omega^(d_a)E_(j_a)`, with arbitrary
`d_a>=0`. If a common-arrow diagram has omitted kernels `C_i` and cokernels
`E_i`, let `f_i:M->E_i` be its induced colour maps. It is impossible for even
one row `i` to have every own-colour component equal, modulo projectives, to
`phi+s_i gamma`, where `s_i:k->E_i` is the socle and `phi` has a compatible
`U_i`-end `xi` whose action on `Ext_A^n(U_i,T_i)` vanishes for all
sufficiently large `n`. All off-colour components, finite multiplicities and
degrees are unrestricted. In particular this excludes own ends in the ideal
generated by off-`i` coefficient radicals and the unit degree-one `Y`
extension classes, with arbitrary socle, boundary and off-colour
source-factor additions. No epimorphy, total-cokernel, or transgression-frame
hypothesis is required.

In characteristic two, `m>=6`, one own second-syzygy component with end
`(epsilon+b)L+v` is also excluded: `epsilon` is a nonzero off-`i`
coefficient linear form, `b in rad B_i` is arbitrary, `L` is a nonzero scalar
high-period linear form, and `v` is any scalar exterior two-form; compatible
lifts, finite socle and boundary additions, and all off-colour components are
arbitrary, but additional own canonical components are not included. In
characteristic two, `m>=6`, actual maps from two copies of `Omega^2 E_h` per
colour nevertheless satisfy every common-arrow adjacent-rank identity against
every `U_l` in all required degrees, so these original polarized rank tests
do not suffice for the prescribed diagram.

Evidence:

- [All distinguished-factor corrections to the free-coefficient family](notes/2026-09-09-135855-own-factor-period-corrections-are-excluded.md)
- [The tensor-probe theorem and exact polarized-target compatibility](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)
- [The full degree-two socle-action quotient](notes/2026-09-09-135431-degree-two-socle-actions-and-own-copy-saturation.md)

Dependencies: `boundedness-counterexample:49`, `boundedness-counterexample:50`,
`boundedness-counterexample:52`

### 56. Exact common-quotient images and colourwise odd-middle bounds

Status: proved/agent

Statement: In the polarized setup of claim 49 over any field, `m>=5`, put
`R=Y^(tensor m)`, `Q=R/(rad R)^2` and `E'_h=ker(U_h->Q)`. These kernels are
pairwise nonisomorphic indecomposables of dimension
`(2m-3)2^(m-1)-m-1`, and their fibre product realizes the quotient
configuration with residual `Q`. Set `r=m-1`, `D=2m-3`,
`V_s=(1-z)^(-s)`, `P_s=(1-z^2)^(-s)`, `b_n=[z^n]V_r`, `p_n=[z^n]P_r`.

- (a) For `W_i=B_i tensor Z_else`, `Z=B/(x+y^(m-2))`, `Hom(Q,W_i)` has
  dimension two, `dim Ext^n(Q,W_i)=m b_n-b_(n+1)>0` for `n>=1`, and
  `Ext^n(E'_h,W_i)≅Ext^(n+1)(Q,W_i)` for every `h` and `n>=1`.
- (b) For `T_i=B_i tensor N_else`, `N=B/(x-y^2)`, in all degrees `n>=0`,
  `g_n=dim Ext^n(Q,T_i)=m b_n-b_(n+1)+p_n+p_(n+1)`. The generating series of
  ranks of the actual maps `Ext^n(Q,T_i)->Ext^n(U_h,T_i)` are
  `A_i=(2+r z)P_r` and `A_h=(2+(r-1)z)P_(r-1)` for `h!=i`. With
  `a_h(n)=[z^n]A_h`,
  `dim Ext^n(E'_h,T_i)=dim Ext^n(U_h,T_i)-a_h(n)+g_(n+1)-a_h(n+1)`, where the
  `U_h` dimensions are `D b_n` for `h=i` and `6[z^n]V_(r-1)` otherwise.
- (c) If maps `B_i:M->L` have omitted kernels `C_i` and cokernels `E'_i`, and
  `M` is projective plus finitely many positive odd syzygies of `E'_h`,
  `U_h` and `Q`, let `r_j` count the displayed `E'_j` summands with
  multiplicity. Then `(m+1)r_j>=(2m-3)2^(m-2)-2m` for every `j`, with all
  maps and degrees unrestricted; at `m=5` this requires at least eight `E'_j`
  summands of each colour. Every middle built solely from positive odd `Q`
  and `U_h` syzygies and projectives is excluded.
- (d) For any finite middle `M`, no such diagram can have even one induced
  colour map `f_i:M->E'_i` factoring, modulo projectives, through `add(Q)`,
  with arbitrary finite multiplicities in that factorization.

No common-arrow realization is asserted.

Evidence:

- [Exact Ext dimensions and actual augmentation images](notes/2026-09-09-143742-exact-ext-images-for-the-radical-square-common-quotient.md)
- [Local parity and the colourwise arbitrary-map obstruction](notes/2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
- [Odd-Q stabilization and every map through add(Q)](notes/2026-09-09-144909-quotient-syzygies-and-maps-through-the-common-quotient.md)

Dependencies: `boundedness-counterexample:49`, `boundedness-counterexample:50`

### 57. Square-zero deformations classify quotient epimorphism kernels

Status: proved/agent

Statement: In the setup of claim 56 put `J=ker(A->Q)`, `I_i=ker(A->U_i)`,
`u_s=x_s-y_s`, `v_s=x_s^(p-1)+y_s^p`, `p=m-2`, and `sigma_i=x_i^p`. The
`U_i`-module `F_i=J/I_iJ` fits into `0->Q^(m-1)->F_i->E'_i->0` and has
dimension `(2m-3)2^(m-1)+m^2-m-2`. Every map `J->U_i` lands in `E'_i` and is
canonical multiplication by some `a in U_i` plus a map into
`W_i=ann_(U_i)(E'_i)`; the induced map `J->E'_i` is an epimorphism exactly
when `a` is a unit. Set `T=prod_(t!=i)y_t` and
`H_i=span_k{sigma_iT,v_iT,sigma_iT/y_t:t!=i}`. The epimorphism kernels are
precisely the ideals `K_i=(u_s-a_s:s!=i)` with arbitrary `a_s in H_i`; they
are indecomposable, have dimension `(2m-3)^m-(2m-3)2^(m-1)`, and satisfy
`Ext_A^n(A/K_i,C_h)=Ext_A^n(K_i,C_h)=0` for every `h` and `n>0`; some are
not isomorphic to `I_i`. More generally, for arbitrary `a_s in (v_i)A`, the
tensor product of the alternating complexes with coefficients `u_s-a_s` and
`v_s+a_s(x_s^(p-2)-y_s^(p-1))` is a free resolution of
`A/(u_s-a_s:s!=i)`, which has dimension `(2m-3)2^(m-1)`; for any target `C`
annihilated by every `a_s`, its Ext groups into `C` agree in every degree with
those of `U_i` into `C`.

Evidence:

- [The conormal module, full epimorphism classification and filtered resolution](notes/2026-09-09-144909-deformed-epimorphism-kernels-for-the-enlarged-quotient.md)

Dependencies: `boundedness-counterexample:49`, `boundedness-counterexample:56`

## Equivariant constructions

### 58. Rigid skew-group lifts require a finite geometric Nakayama orbit

Status: proved/agent

Statement: Let a finite group `G` act on a finite-dimensional Frobenius
`k`-algebra `A`, and let a finite right `A`-module `M` carry an honest
`G`-equivariant structure. Put `B=A skew G` and denote its lift by `N`. If
`N` is rigid, then after extension to an algebraic closure `M` is isomorphic
to a twist by some positive power of the Nakayama automorphism of `A`; this
holds in every characteristic, with no restriction on `|G|`. If `|G|` is
invertible in `k`, `Ext_B^n(N,N)≅Ext_A^n(M,M)^G` for all `n>=0`. More
generally, self-injective `A` gives self-injective `B`, and restriction
preserves projectivity; hence an invariant-free positive self-Ext
representation of a nonprojective `M` would give a self-orthogonal
nonprojective `B`-module.

Evidence:

- [Transfer, Nakayama restriction and geometric rigidity](notes/2026-09-09-032402-single-equivariant-lifts-and-the-nakayama-orbit-obstruction.md)

Dependencies: none

### 59. Modular obstructions for equivariant self-orthogonality

Status: proved/agent; the multiplicative spectral sequence and support criterion have exact literature matches

Statement: Let a finite group `G` act on a finite-dimensional `k`-algebra
`A`, put `B=A skew G`, and let `N` be a finite left `B`-module with
restriction `M` to `A`. Eventual vanishing of `Ext_B^i(N,N)` implies that
`N` restricted to `kG` is projective; in characteristic `p` its dimension is
then divisible by the order of a Sylow `p`-subgroup. Put `R=End_A(M)` with
its conjugation `G`-action; the degree-one restriction kernel is
`H^1(G,R)`. If `R` has a `G`-equivariant unital `k`-algebra augmentation
`R->k`, then `Hom(G,k_add)` injects into `Ext_B^1(N,N)`; in characteristic
`p` rigidity forces `p` not to divide `|G_ab|`. Retain this augmentation and
suppose that for some `d>=1` the only nonzero positive self-Ext over `A` is
`Ext_A^d(M,M)=k` with trivial `G`-action. Then `N` is not self-orthogonal.
If `|G|` is invertible in `k`, `Ext_B^d(N,N)=k`; if `char k=p` divides
`|G|`, a nonzero self-Ext occurs in some degree
`1<=i<=max(d+2, 2(p-1)|G|/p)`. No self-injectivity assumption is needed.

Evidence:

- [Scalar cocycles, single-degree obstruction, support restriction and exact A4 test](notes/2026-09-09-200507-modular-equivariant-obstructions-and-an-exact-a4-lift.md)

Dependencies: none

### 60. Positive self-Ext survives the stated finite symmetries

Status: proved/agent

Statement: Over any field `k`, let
`A_i=k<x_i,y_i,z_i>/(x_i^2,y_i^2,z_i^2,x_i y_i+q_i y_i x_i,y_i z_i+q_i z_i y_i,z_i x_i+q_i x_i z_i)`,
where `q_i` has infinite multiplicative order, and set
`M_i=A_i/(x_i+lambda_i y_i)A_i` with `lambda_i!=0`. For `r>=1` put
`A=tensor A_i` and `M=tensor M_i`. Then
`dim Ext_A^n(M,M)=binomial(r,n)3^(r-n)` for `0<=n<=r`, and these groups
vanish for `n>r`. Let a finite group `G` act on `A`, with `|G|` invertible in
`k`, and equip `M` with a coherent semilinear `G`-action. Its lift `N` to
`A skew G` satisfies
`dim Ext_(A skew G)^1(N,N)>=number of G-orbits on the factor triples>=1`;
the induced action on `J(A)/J(A)^2` necessarily permutes those triples, and
no grading or tensor-factor preservation is assumed. For `r=1` every coherent
finite-group lift has a nonzero positive self-Ext, even when `|G|` is not
invertible; when `|G|` is invertible, its first self-Ext is `k` and its
self-Ext vanishes in every degree `>=2`.

Evidence:

- [Full stabilizers and the canonical tensor Ext quotient](notes/2026-09-09-032402-liu-schulz-stabilizers-preserve-the-first-self-extension.md)
- [All-characteristic obstruction and characteristic-two axis recovery](notes/2026-09-09-192536-liu-schulz-equivariant-obstruction-in-every-characteristic.md)
- [The modular single-factor obstruction](notes/2026-09-09-200507-modular-equivariant-obstructions-and-an-exact-a4-lift.md), sections 1–8

Dependencies: `boundedness-counterexample:58`, `boundedness-counterexample:59`

## Geometric and phantom routes

### 61. Shifted line-bundle presilting admits an exceptional ordering

Status: proved/agent

Statement: Let `Z` be a connected integral projective variety over an
algebraically closed field, with `K_0(Z)` of finite rank. Every basic
presilting object whose indecomposable summands are shifts of line bundles can
be topologically reordered as an exceptional sequence. Consequently it has
at most `rank K_0(Z)` summands.

Evidence:

- [`2026-08-24-140854-mxy-wall-object-obstruction.md`](notes/2026-08-24-140854-mxy-wall-object-obstruction.md)

Dependencies: none

### 62. MXY wall bricks and positive square-zero cells

Status: proved/agent for (a) and the thick-closure consequence; verified-computationally for the existence and Ext profile in (b)

Statement:

- (a) Let `B` be a connected graded algebra over a field with zero
  differential, `B^0=k`, `B^1=0`, nonzero positive-degree radical, and
  `rad(B)^2=0`. Every nonzero object of `per(B)` has a positive
  self-extension.
- (b) On a nonempty Zariski-open locus of blow-ups of `P^2` at ten points in
  characteristic zero, for every `a>=0` the projection of `O(F_{a+2})`
  through the common block and terminal exceptional pair of the
  Mi--Xie--Yang collection `A_a` is a nonzero indecomposable class-zero
  object `X_a in A_a^perp` with `RHom(X_a,X_a)` equal to `k` in degree 0,
  `k^3` in degree 2 and `k^4` in degree 3. The open locus is certified by
  maximal ranks of exact fat-point interpolation matrices at one explicit
  `GF(1009)` configuration. By (a), `thick(X_a)` contains no nonzero
  presilting object.

Evidence:

- [`2026-08-24-140854-mxy-wall-object-obstruction.md`](notes/2026-08-24-140854-mxy-wall-object-obstruction.md)
- [`mxy-wall-object.json`](../../results/boundedness-counterexample/mxy-wall-object.json)
- Mi--Xie--Yang, arXiv:2608.11796v1, TeX lines 866--915, 1238--1306, and
  1400--1572

Dependencies: none

### 63. Highest Hom degree excludes presilting in semibrick-generated categories

Status: proved/agent

Statement: Let `C` be a `k`-linear Hom-finite Krull--Schmidt triangulated
category and `S_1,...,S_r` a finite family with negative pairwise Hom zero,
`Hom(S_i,S_j)=0` for `i!=j`, and division endomorphism rings. Suppose `D>0`,
all pairwise Hom above `D` vanish, and `Hom(S_i,S_j[D])!=0` for every `i,j`.
Then `thick(S_1,...,S_r)` contains no nonzero presilting object; more
precisely, in its bounded length heart with simples `S_i`, an object `Z` with
extreme nonzero cohomology degrees `a<=b` satisfies
`Hom(Z,Z[D+b-a])≅Hom(H^a Z,H^b Z[D])!=0`. In particular, the thick closure
of a coconnective (all negative self-Hom vanish) class-zero brick in a proper
category with an Euler form contains no nonzero presilting object. For
Mattoo's complex rational-surface phantom in arXiv:2510.26107v1, this
excludes the thick subcategory generated by all projected skyscrapers, and
separately each allowed fixed positive-`n` projected curve family; the
point-generated subcategory is proper and does not contain the phantom's
strong generator.

Evidence:

- [Highest-Hom proof and exact source matches](notes/2026-09-08-173026-highest-hom-obstructs-presilting.md)
- Koenig--Yang, arXiv:1203.5657v2, TeX1546--1563; Mattoo,
  arXiv:2510.26107v1, TeX364--420 and 795--842

Dependencies: none

### 64. Highest Hom and generator geometry exclude all summands of homogeneous cones

Status: proved/agent

Statement: Let `X,Y` lie in a triangulated category and `D>0`. Assume
`Hom(X,X[q])=Hom(Y,Y[q])=Hom(X,Y[q])=0` for `q>D` and `Hom(Y,X[D])!=0`. For
every `p>=1` and `f:X->Y[p]`, its cone `C` admits a surjection
`Hom(C,C[D+p-1])->Hom(Y,X[D])`; hence `C` is not presilting. In Mattoo's
phantom of claim 63, over `C` on the blowup of `P^2` at ten very general
points, let `i` be the inclusion and let `Q_j` be the twelve nonzero
projections `i^*O(E_1),...,i^*O(E_10),i^*O(H),i^*O(2H)`. For every integer
`p`, all `X,Y` in `add(Q_1,...,Q_10,Q_h,Q_t)`, and every `f:X->Y[p]`, no
nonzero direct summand of `cone(f)` is presilting. The sums `X,Y` are
unshifted; internally different shifts and further iterated cones are
outside the statement.

Evidence:

- [Cone lemma, projected Hom calculation and ordinary-cone proof](notes/2026-09-08-173916-projected-generator-one-cone-obstruction.md)
- Mattoo, arXiv:2510.26107v1; Petrakiev, arXiv:1211.6380v1, Main Theorem
  and `n=10` value, TeX70--78

Dependencies: `boundedness-counterexample:63`

### 65. Torsion, pencil, line-chain and exceptional-curve constructions in Mattoo's phantom

Status: proved/agent

Statement: In Mattoo's complex rational-surface phantom with the notation of
claim 64, let `pi:X->P^2` be the blowup, `i^*` the projection,
`Q_h=i^*O(H)` and `Q_t=i^*O(2H)`.

- (a) Projected coherent torsion sheaves are pairwise coconnective. Their
  closure under finite extensions, sums and summands, and every common shift
  of that closure, contains no nonzero presilting object; its thick closure
  is the whole phantom.
- (b) For two independent linear forms with base point `z`,
  `cone(Q_h^2->Q_t)` is `i^* L pi^* k(z)`. If `z=p_i` is a blown-up point,
  this splits as `i^*O_(E_i)(-1)[1] direct-sum i^*O_(E_i)`; these unshifted
  objects are coconnective bricks with third self-Hom dimensions 1482 and
  1368. No nonzero summand of any such pencil cone is presilting.
- (c) For any `i`, nonzero degree-zero maps `a:Q_i->Q_h` and `c:Q_h->Q_t`,
  and any `b in Hom(Q_h,Q_h[1])`, the cone of
  `f:Q_i direct-sum Q_h[-1]->Q_h direct-sum Q_t[-1]` with block matrix
  `[[a,b],[0,c]]` has no nonzero presilting direct summand, for all line
  directions, including lines through a second blown-up point.
- (d) Fix an exceptional curve `j:E->X` and put `Q=i^*O_E(-1)`,
  `T=i^*O_E`. No nonzero summand of an object in the image of
  `i^*j_*:D^b(coh E)->phantom`, or of any `cone(X->Y[p])` with `X,Y` in
  `add(Q,T)` and any integer `p`, is presilting. Set `R_0=T` and
  `R_(n+1)=cone(Q^{r_n}->R_n)`, evaluating a basis of `Hom(Q,R_n)`,
  `r_n=dim Hom(Q,R_n)`. These objects and `Q` remain pairwise coconnective,
  `r_1=303` and `r_n>=303·245^(n-1)` for `n>=1`; no finite iteration, even
  followed by independent shifts of the pair, gives a semibrick with `Q`. No
  assertion about all of `thick(Q,T)` is made.

Evidence:

- [Projection, pencil splitting and exact highest-Hom cancellation; line-sheaf endpoint calculation and mixed-cone proof](notes/2026-09-08-185819-projected-torsion-pencils-and-mixed-line-cones.md)
- [Curve image, exact evaluation and iterative growth proof](notes/2026-09-08-193735-exceptional-curve-pair-and-evaluation-mutation.md)
- Mattoo, arXiv:2510.26107v1, projection spectral sequence TeX251--298

Dependencies: `boundedness-counterexample:63`, `boundedness-counterexample:64`

### 66. Surface presilting is detected by cohomology and Postnikov composition

Status: proved/agent

Statement: Let `X` be a smooth projective surface and `P in D^b(coh X)`, with
`V_i=H^i(P)` and adjacent Postnikov classes `kappa_i in Ext^2(V_i,V_(i-1))`.
Put
`d_q:direct-sum_i Hom(V_i,V_(i+q))->direct-sum_i Ext^2(V_i,V_(i+q-1))`,
`(f_i)|->((-1)^q f_(i-1)[2]kappa_i-kappa_(i+q)f_i)_i`. Then `P` is presilting
exactly when `Ext^1(V_i,V_j)=0` for `j>=i`, every `d_q` for `q>=1` is an
isomorphism, and `d_0` is surjective. Every finite sequence of coherent `V_i`
and adjacent `kappa_i` reconstructs an object with these data. For any vector
bundle `E`, `RHom(E,P)=0` exactly when all `Ext^1(E,V_i)` vanish and all maps
`Hom(E,V_i)->Ext^2(E,V_(i-1))`, `f|->kappa_i f`, are isomorphisms. For fixed
sheaves these conditions define an open subset of the finite-dimensional
space of adjacent classes, after the required Ext vanishings and dimension
equalities hold.

Evidence:

- [Exact criterion, reconstruction and phantom application](notes/2026-09-08-234425-surface-cohomology-and-postnikov-criterion.md)
- Ishii–Okawa–Uehara, arXiv:2107.03051v1, TeX2352–2389

Dependencies: none (`boundedness-counterexample:4` only for the phantom
application in the evidence)

### 67. Two low-rank torsion-free cohomology sheaves exclude class-zero presilting

Status: proved/agent

Statement: On any smooth projective surface over an algebraically closed
field of characteristic zero, no nonzero presilting object with zero `K_0`
class has exactly two nonzero torsion-free cohomology sheaves of rank at
most two, in any two degrees. Over any field the same exclusion holds for two
vector bundles `A,B` admitting a common line bundle `N` with
`A^∨≅A tensor N` and `B^∨≅B tensor N`; in particular, equal-class rank-two
bundles always meet this common-self-duality hypothesis.

Evidence:

- [Determinant duality and an independent local-freeness proof](notes/2026-09-08-234425-two-low-rank-cohomology-sheaves-excluded.md)
- Coskun–Huizenga, arXiv:1907.06739v2, Proposition 6.4(1), TeX988–996

Dependencies: `boundedness-counterexample:66`

### 68. Three consecutive torsion-free cohomology sheaves of ranks (1,2,1) are excluded

Status: proved/agent

Statement: Let `X` be a smooth connected projective complex surface with
`H^1(O_X)=H^2(O_X)=0`. No nonzero presilting object in `D^b(coh X)` with zero
`K_0` class has exactly three consecutive nonzero torsion-free cohomology
sheaves of ranks `(1,2,1)`, in increasing cohomological degree. The middle
rank-two sheaf need not split or be semistable.

Evidence:

- [Postnikov constraints, rigidity and the Hodge-index contradiction](notes/2026-09-09-000224-three-cohomology-ranks-one-two-one-excluded.md)
- Mukai's inequality as stated by Coskun–Huizenga, arXiv:1907.06739v2,
  TeX990–997

Dependencies: `boundedness-counterexample:66`, `boundedness-counterexample:67`

## Finite search boundaries

### 69. Split local dimension five over GF(2)

Status: verified-computationally

Statement: Let `A` be a split local five-dimensional `GF(2)`-algebra with
radical `J`.

1. If `dim J/J^2=2`, no basic self-orthogonal right `A`-module with at least
   two indecomposable summands has every summand of total dimension at most
   five.
2. If `dim J/J^2=3`, no nonzero self-orthogonal indecomposable right
   `A`-module has total dimension at most four.

The case `J^3=0`, `dim J/J^2=2` is the 35 labeled algebras
`GF(2)<x,y>/(R, every word of length three)` with `R` a two-dimensional
subspace of `span{x^2,xy,yx,y^2}`. No case is unresolved.

Evidence:

- [`2026-07-21-142737-local-dimension-five-radical-cube-zero-exclusion.md`](notes/2026-07-21-142737-local-dimension-five-radical-cube-zero-exclusion.md)
- [`local-dimension5-radical-cube-zero.md`](../../results/boundedness-counterexample/local-dimension5-radical-cube-zero.md)
- [`2026-07-21-145224-local-dimension-five-embedding-frontier.md`](notes/2026-07-21-145224-local-dimension-five-embedding-frontier.md)
- [`local-dimension5-embedding-dimension-frontier.md`](../../results/boundedness-counterexample/local-dimension5-embedding-dimension-frontier.md)

Dependencies: none

### 70. Split local dimension six over GF(2): radical layers (1,2,3) and Loewy length at least four

Status: verified-computationally

Statement:

1. For every nonzero `r` in the `GF(2)`-span of `x^2,xy,yx,y^2`, the algebra
   `A_r=GF(2)<x,y>/(r, every word of length three)` has no nonzero
   self-orthogonal indecomposable right module of total dimension at most
   five. These 15 algebras are exactly the labeled split local
   six-dimensional radical-cube-zero algebras with radical layers `(1,2,3)`.
2. A normalized list of 332 presentations surjects onto all nonuniserial
   split local six-dimensional `GF(2)`-algebras of Loewy length at least four
   (radical layers `(1,2,2,1)`, `(1,3,1,1)`, `(1,2,1,1,1)`). None has a
   nonzero self-orthogonal indecomposable right module of total dimension at
   most four, and the 268 presentations of embedding dimension two have none
   through dimension five. For `P=A_A` and `I=D({}_A A)`, `P direct-sum I` is
   never a basic self-orthogonal pair in this list (104 have `P≅I`, 216 have
   `Ext^1_A(I,P)!=0`, 12 have `dim Ext^2_A(I,P)=4`).

No case is unresolved.

Evidence:

- [`2026-07-21-195858-local-dimension-six-relation-lines.md`](notes/2026-07-21-195858-local-dimension-six-relation-lines.md)
- [`local-dimension6-two-loop-relation-lines.md`](../../results/boundedness-counterexample/local-dimension6-two-loop-relation-lines.md)
- [`2026-07-22-005343-local-dimension-six-long-loewy-exclusion.md`](notes/2026-07-22-005343-local-dimension-six-long-loewy-exclusion.md)
- [`local-dimension6-long-loewy.md`](../../results/boundedness-counterexample/local-dimension6-long-loewy.md)

Dependencies: none

### 71. Small rank-two radical-cube-zero and radical-square-zero GF(2) families

Status: verified-computationally

Statement: Over `GF(2)`, for each row below and every listed presentation,
no basic self-orthogonal right module with at least three indecomposable
summands has every summand of total dimension at most the stated bound. No
case is unresolved.

| Quiver on vertices 1, 2 | Relation ideal | Presentations | Summand bound |
|---|---|---|---|
| loops `u,v`; `a:1->2`, `b:2->1` | all cubic paths and any uniform quadratic relation subspace other than the full quadratic path space | 624 | 4; 5 for the 214 whose quadratic quotient has dimension at most 3 |
| `a,b:1->2`, `c:2->1` | all cubic paths and any subset of `ac,bc,ca,cb` | 16 | 6 |
| `a,b,d:1->2`, `c:2->1` | all cubic paths, any `R1<=span{ac,bc,dc}` and `R2<=span{ca,cb,cd}` | all (20 orbits) | 4; 5 if `R1` or `R2` is the full span |
| `a,b:1->2`, `c,d:2->1` | all cubic paths and any subset of the eight quadratic paths | 256 | 4; 6 when only `bd,db` survive quadratically |
| `a:1->2`, loops `x,y` at 2 | all cubic paths and any subset of `ax,ay,xx,xy,yx,yy` | 64 | 4; 5 with no quadratic relation; 6 when only `ay` survives or all quadratic paths vanish |
| connected, an oriented cycle, `l1,l2` loops, `a12,a21` arrows, 2–4 arrows, non-Dynkin separated quiver | `J^2` | 38 | 4; 6 for `(l1,l2,a12,a21)=(0,2,1,0)` |

Evidence:

- [`2026-07-21-105622-rank2-radical-cube-zero-search.md`](notes/2026-07-21-105622-rank2-radical-cube-zero-search.md); [`rank2-rad3-search.md`](../../results/boundedness-counterexample/rank2-rad3-search.md)
- [`2026-07-21-152442-rank-two-kronecker-return-exclusion.md`](notes/2026-07-21-152442-rank-two-kronecker-return-exclusion.md); [`rank2-kronecker-return-rad3.md`](../../results/boundedness-counterexample/rank2-kronecker-return-rad3.md)
- [`2026-07-21-183212-three-arrow-kronecker-return-orbits.md`](notes/2026-07-21-183212-three-arrow-kronecker-return-orbits.md); [`rank2-three-arrow-kronecker-return.md`](../../results/boundedness-counterexample/rank2-three-arrow-kronecker-return.md)
- [`2026-07-21-233810-two-by-two-rank-two-radical-cube-zero-exclusion.md`](notes/2026-07-21-233810-two-by-two-rank-two-radical-cube-zero-exclusion.md); [`rank2-two-by-two-rad3.md`](../../results/boundedness-counterexample/rank2-two-by-two-rad3.md)
- [`2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md`](notes/2026-07-21-224122-structured-small-search-and-rank-compression-exclusions.md); [`one-point-two-loop-rad3.md`](../../results/boundedness-counterexample/one-point-two-loop-rad3.md); [`rank2-small-radical-square-zero.md`](../../results/boundedness-counterexample/rank2-small-radical-square-zero.md)

Dependencies: none

### 72. Projective–injective rectangle exclusions

Status: verified-computationally

Statement: Let `Q` be a connected quiver on `n` labeled vertices with at most
one arrow for each ordered vertex pair, including loops, and with non-Dynkin
separated quiver. Over `GF(2)`, no basic self-orthogonal right module whose
summands are indecomposable projective or indecomposable injective modules has
more than `n` summands in either scope:

- (a) `A=GF(2)Q/J^2` with `n=3` or `4` (all 187 rank-three and 51,714
  rank-four labeled presentations);
- (b) `n=3`, `Q` with at most eleven composable quadratic paths, and
  `A=GF(2)Q/I` with `I` generated by all cubic paths and any proper subset
  of the quadratic paths (all 56,085 labeled presentations on 75 quivers).

In (a) at rank four, 672 presentations, and in (b), 666 presentations, pass
the oversized `Ext^1` test but fail in a higher degree. No case is
unresolved.

Evidence:

- [`2026-07-21-120223-projective-injective-rectangle-exclusion.md`](notes/2026-07-21-120223-projective-injective-rectangle-exclusion.md)
- [`projective-injective-rectangles.md`](../../results/boundedness-counterexample/projective-injective-rectangles.md)
- [`2026-07-21-123749-rank-three-monomial-projective-injective-exclusion.md`](notes/2026-07-21-123749-rank-three-monomial-projective-injective-exclusion.md)
- [`projective-injective-rad3-monomial.md`](../../results/boundedness-counterexample/projective-injective-rad3-monomial.md)

Dependencies: none

### 73. The coupled two-by-two Loewy-four relation stratum over GF(2)

Status: verified-computationally

Statement: Over `GF(2)`, let `Q` have arrows `a,b:v0->v1` and `c,d:v1->v0`.
For subspaces `R0<=span{ac,ad,bc,bd}` and `R1<=span{ca,cb,da,db}` put
`A=GF(2)Q/(R0,R1, every path of length four)`, and use the coupled
`GL(2,2) x GL(2,2)` arrow action.

- (a) The 4,489 ordered subspace pairs form 238 orbits. 200 have nonunit
  Cartan determinant, hence infinite global dimension. Exactly 18 have
  certified finite global dimension: the 16 orbits with
  `dim R0=dim R1=2` and Cartan determinant one, of global dimension three
  with simple projective dimensions `(3,2)` or `(2,3)` (216 labeled
  presentations; the sixteen rank-two hosts), and the `(0,4)` and `(4,0)`
  orbits of global dimension two. In the other 20 determinant-`-1` orbits
  both simple resolutions remain nonterminating through degree eight.
- (b) In each of the sixteen hosts, all indecomposables through total
  dimension five together with all indecomposable projectives, injectives and
  nonzero first AR translates of the simples give exactly six
  self-orthogonal types and compatibility clique number two.
- (c) In each of the 42 orbits with `dim R0=dim R1=2` and nonunit Cartan
  determinant, all indecomposables through total dimension four together with
  the projectives and injectives contain only the two projectives and two
  injectives as self-orthogonal modules; the clique number is two.
- (d) In the slices `(dim R0,dim R1)=(1,3)`, `(2,4)` and `(3,3)`, all modules
  through total dimensions five, six and six respectively, with
  projective/injective completion, contain no compatible triple; `(3,1)` and
  `(4,2)` follow by vertex interchange.

No decision is unresolved.

Evidence:

- [`2026-07-22-210822-paired-relation-plane-boundary.md`](notes/2026-07-22-210822-paired-relation-plane-boundary.md)
- [`rank2-two-by-two-relation-plane-loewy4-gf2-d5.md`](../../results/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-gf2-d5.md)
- [`2026-07-22-211633-nonfinite-paired-plane-closure.md`](notes/2026-07-22-211633-nonfinite-paired-plane-closure.md)
- [`rank2-two-by-two-relation-plane-loewy4-nonfinite-gf2-d4.md`](../../results/boundedness-counterexample/rank2-two-by-two-relation-plane-loewy4-nonfinite-gf2-d4.md)
- [`2026-07-22-223000-all-relation-dimension-boundary.md`](notes/2026-07-22-223000-all-relation-dimension-boundary.md)
- [`rank2-two-by-two-all-relation-dimensions-loewy4-gf2.md`](../../results/boundedness-counterexample/rank2-two-by-two-all-relation-dimensions-loewy4-gf2.md)

Dependencies: none

### 74. Finite presilting searches over the sixteen rank-two hosts

Status: verified-computationally

Statement: Over `GF(2)`, for each of the sixteen hosts of claim 73, in
`K^b(proj A)`:

- (a) Among minimal complexes of indecomposable projectives supported in a
  window of length at most four with at most four indecomposable projective
  summands in total, the rigid indecomposables are, up to isomorphism,
  exactly the two projective stalks and four two-term complexes of shapes
  `P_0->P_1^2`, `P_1->P_0^2`, `P_0^2->P_1`, `P_1^2->P_0`; none has support of
  length three or four. With the minimal projective resolutions of the
  self-orthogonal modules of claim 73(b) and all offsets in `[0,2]`,
  respectively `[0,3]`, the exact compatibility graphs have clique number
  two.
- (b) One round of universal extensions over the pool of (a) in `[0,3]`
  (every ordered pair with `1<=dim Hom_K(X,Y[1])<=3` and between one and five
  pairs of dimension four) adds two or three rigid indecomposable complexes
  of support length three, with up to thirteen projective summands; each new
  object is compatible only with the object it was extended from, and the
  enlarged graphs have clique number two.
- (c) Among the 49 cheapest shapes of the recorded cost order (40 three-term
  shapes of total multiplicity 5 or 6 with non-primitive class and 9
  four-term shapes of total multiplicity 6 with class zero), no complex is
  rigid and indecomposable.
- (d) Among minimal three-term complexes with isotypic first and last terms
  and total multiplicity 5 or 6 in the first 42 or 43 shapes of the recorded
  cost order, none is rigid and indecomposable.

The exact shape lists per host are in the result manifests. Hence no basic
presilting object with three summands has all its summands in the scopes of
(a) and (b).

Evidence:

- [`presilting-window-rank2-gf2-w2-b4.md`](../../results/boundedness-counterexample/presilting-window-rank2-gf2-w2-b4.md)
- [`presilting-window-rank2-gf2-w3-b4-m5.md`](../../results/boundedness-counterexample/presilting-window-rank2-gf2-w3-b4-m5.md)
- [`presilting-window-rank2-gf2-ue-w3-c4.md`](../../results/boundedness-counterexample/presilting-window-rank2-gf2-ue-w3-c4.md)
- [`presilting-window-rank2-gf2-np-w3.md`](../../results/boundedness-counterexample/presilting-window-rank2-gf2-np-w3.md)
- [`presilting-window-rank2-gf2-iso-w3.md`](../../results/boundedness-counterexample/presilting-window-rank2-gf2-iso-w3.md)
- [`2026-09-02-070642-oversized-presilting-admissibility-gate.md`](notes/2026-09-02-070642-oversized-presilting-admissibility-gate.md)

Dependencies: `boundedness-counterexample:73`, `boundedness-counterexample:1`,
`boundedness-counterexample:3`

## Perfect conversion and the resumed finite-pd campaign

### 75. Triangular cone comparison for perfect objects

Status: proved/agent

Statement: Let B,C be finite-dimensional k-algebras, F a finite B–C-bimodule,
and Γ=[[B,F],[0,C]]. For bounded projective right complexes Y_i over B and
X_i over C, choose φ_i:X_i→Y_i⊗_B F and put
Z_i=Cone(JX_i→EY_i), where E(Y)=Y⊗_B eΓ and J(X)=X⊗_C fΓ.
Set D_ij^a=Hom(Y_i,Y_j[a])⊕Hom(X_i,X_j[a]),
K_ij^a=Hom(X_i,(Y_j⊗_B F)[a]), with derived Hom understood, and
δ_ij^a(g,h)=(g⊗F)φ_i−φ_j[a]h. Each Z_i is perfect and, for all integers a,
0→coker δ_ij^(a−1)→Hom(Z_i,Z_j[a])→ker δ_ij^a→0 is exact.
Their sum is presilting exactly when every δ_ij^0 is surjective and every
δ_ij^a with a>0 is an isomorphism. No one-sided projectivity of F is needed.

Evidence: [Perfect cone comparison and right-module conventions](notes/2026-10-07-165201-perfect-conversion-and-cyclic-eight-input.md).

Dependencies: none.

### 76. Cyclic finite-pd families with rank-one Hom and second-Ext matrices

Status: proved/agent for the constructions and deductions;
verified-computationally for the GF(17) grade-two table.

Statement: Let r≥1, m=2^r, and let k contain a primitive m-th root q.
There is an explicit split basic algebra B_r of dimension 4r²+4r+5 and
global dimension two, with three simples and m distinct right modules
V_i of dimension vector (m,m,m). Every ordered pair has Hom dimension 1,
Ext¹ dimension 0 and Ext² dimension 2m²−1. The V_i encode the projectives
P_i of R_m=k⟨a,b⟩/(a^m,b^m−1,ba−q ab). On proj-R_m,
Ext²_B_r(M(−),V_j) is represented by
W_j=P_j^(2m−1)⊕⊕_(i≠j)P_i^(2m). Each self-Ext² has a-degree-zero
dimension m−1, fixed by every a-scaling twist.

For m=8 over GF(17), q=2, and all its field extensions,
Hom_B(V_i,B)=Ext¹_B(V_i,B)=0. The Serre translates
T_i=(V_i⊗ᴸ_B DB)[−2] are modules of dimension vector (1688,344,56),
and every pair (V_j,T_i) has Hom/Ext¹/Ext² dimensions (127,0,1).

Evidence: [Power-of-two family and action calculation](notes/2026-10-07-175336-bounded-coefficients-and-larger-cyclic-inputs.md);
[original eight-colour construction](notes/2026-10-07-165201-perfect-conversion-and-cyclic-eight-input.md);
[all 64 pair checks and eight resolutions](../../results/boundedness-counterexample/cyclic-eight-quadratic-encoding.md);
[grade calculation and Serre deductions](notes/2026-10-07-175336-serre-input-and-projective-attachments.md);
[three projective-target checks](../../results/boundedness-counterexample/cyclic-eight-projective-targets.md).

Dependencies: none.

### 77. Ordinary realization of bounded coefficients with controlled simple count

Status: proved/agent

Statement: Let B,C be finite-dimensional k-algebras and P a finite
B–C-bimodule complex supported in [a,b], with l=b−a. For perfect right
complexes Y_i over B and X_i over C and maps φ_i:X_i→Y_i⊗ᴸ_B P,
there is an ordinary triangular algebra Γ with
n(Γ)=n(B)+(l+1)n(C) and perfect cones Z_i whose Hom comparison is
exactly claim 75 with coefficient P, including composition and the
two diagonal actions. Hence their sum is presilting exactly when all
δ_ij^0 are surjective and all δ_ij^t, t>0, are isomorphisms.
No termwise flatness of P is needed. For B=C=B_r of claim 76, the
host has 3(l+2) simples while the input has 2^r colours.

Evidence: [Construction by the exceptional simple of a radical-square-zero chain](notes/2026-10-07-175336-bounded-coefficients-and-larger-cyclic-inputs.md).

Dependencies: `boundedness-counterexample:75`.

### 78. Projective Postnikov attachments cannot repair the cyclic input

Status: proved/agent

Statement: Let pd_A M≤2, Ext¹_A(M,M)=0, and let Q be projective with
Hom_A(M,Q)=Ext¹_A(M,Q)=0. For κ:M→Q[2], define Z by
Q[1]→Z→M→κ Q[2]. Then Z is presilting if and only if
(a,b)↦κa−b[2]κ from End(M)⊕End(Q) to Ext²(M,Q) is surjective and
f↦f[2]κ from Hom(Q,M) to Ext²(M,M) is an isomorphism.
For any nonzero sum M=⊕_i V_i^(n_i) of the m=8 inputs in claim 76,
over GF(17), q=2, or an extension, no projective Q and no κ satisfy
both conditions, regardless of the multiplicities n_i.

Evidence: [Exact Hom sequences and the dimension obstruction](notes/2026-10-07-175336-serre-input-and-projective-attachments.md).

Dependencies: `boundedness-counterexample:76`.

### 79. Adjunction cancellation leaves exactly fifth Ext

Status: proved/agent

Statement: For the power-of-two inputs of claim 76 there is an ordinary
twelve-simple algebra with m distinct perfect bricks Z_i supported in
[−5,0], such that every ordered pair has Hom dimension 1 in degree zero,
dimension (2m²−1)² in degree five, and zero in all other degrees. Their
direct sum has endomorphism algebra R_m. In particular m=16 exceeds
the host's simple count but the complexes are not presilting.

For the m=8 input over GF(17), q=2, and every extension, there is an
explicit ordinary algebra Γ_0 with six simples, dimension 50218 and
global dimension five, and eight distinct 3072-dimensional brick modules
U_i of projective dimension five. Every ordered pair has Hom dimension 1,
Ext⁵ dimension 16129, and all other positive Ext groups zero. Thus
basic U=⊕U_i has |U|=8>n(Γ_0)=6 and finite projective dimension,
but fails self-orthogonality exactly in degree five.

Evidence: [Coefficient, adjunction-unit comparison maps and all-degree calculation](notes/2026-10-07-180818-adjunction-cones-and-the-fifth-degree-obstruction.md).

Dependencies: `boundedness-counterexample:75`, `boundedness-counterexample:76`,
`boundedness-counterexample:77`.

### 80. Split endomorphism actions obstruct equivariant repairs

Status: proved/agent

Statement: Let R,A be finite-dimensional k-algebras and X a derived
R–A-bimodule perfect on the right. Suppose R→End_D(A)(X) has an
R-bimodule retraction and X is presilting. If gldim A=d and X has
a left R-projective model in [u,v], then gldim R≤d+v−u.
If instead X has a projective R–A-bimodule model in [u,v], then
gldim R≤v−u without a global-dimension assumption on A.
Consequently the original cyclic input of claim 76 cannot be made
presilting by bounded equivariant cone constructions that retain
such bimodule perfection and a corner restriction splitting its R_m-action.

For any finite-pd self-orthogonal right A-module U, perfection of U
as a left End_A(U)-module implies |U|≤n(A). Thus every finite-pd
Boundedness counterexample must have infinite left projective dimension
over its endomorphism algebra.

Evidence: [Split adjunction unit, Ext injection and the left-dual argument](notes/2026-10-07-193738-endomorphism-action-obstruction-and-balanced-input.md).

Dependencies: none.

### 81. Balanced cyclic inputs with nonperfect left actions on every cyclic corner

Status: proved/agent; verified-computationally for the stated GF(17) scope.

Statement: For r≥2, m=2^r, over a field containing a primitive m-th
root q, there is an explicit three-simple algebra B of dimension
9r²+12r−3 and global dimension two, with m distinct brick modules
V_i of dimension vector (m+1,m+1,m+1). Every ordered pair has
Hom dimension 1, Ext¹ zero and Ext² dimension 13(m+1)²−1.
Their direct sum X has endomorphism algebra R_m from claim 76
and is three copies of R_m⊕R_m/rad R_m as a left R_m-module.
For every sum f of at least two primitive idempotents of R_m,
fX has infinite projective dimension as a left fR_m f-module.

For m=8 over GF(17), q=2, QPA verifies the eight pairs (V_0,V_j)
and the full projective resolution of V_0. The Hom/Ext¹/Ext²
dimensions are (1,0,1052); cyclic rotation gives the remaining pairs.
These modules are not self-orthogonal.

The diagonal automorphisms a↦lambda a, x↦mu x,
y↦lambda^(m−1)mu^(−1)y, with b,p fixed, preserve every V_i up to
isomorphism. The common fixed subspace of self-Ext² supplied by internal
degree (0,0) has dimension 4m+5. With a fixed and only x,y scaled, the
weight-zero self-Ext² space has dimension 7m²+6m+6. Consequently no two
of these diagonal twists satisfy the two-copy positive-degree comparison
isomorphism, even after a fiber repairs only its degree-zero profile.
This obstruction is symbolic at proved/agent level over the stated field
scope, not an extrapolation from the finite GF(17) check.

Evidence: [Corner extension, quadratic encoding and left-action proof](notes/2026-10-07-193738-endomorphism-action-obstruction-and-balanced-input.md);
[eight-pair computation and resolution](../../results/boundedness-counterexample/cyclic-eight-balanced-encoding.md);
[two-parameter Euler character, common fixed Ext and ordinary cone profiles](notes/2026-10-10-153815-balanced-input-torus-invariants-and-perfect-two-twist-cones.md).

Dependencies: none.

### 82. Finite-pd hulls of the self-orthogonal semibrick fail only, and always, in Ext²

Status: proved/agent

Statement: Let C be the characteristic-zero Iwanaga–Gorenstein algebra of
enomoto-questions:19 and 33, with bricks L_n. Its Cartan matrix has rank
one, so the Euler form on perf C has rank one and imposes no summand bound
on presilting objects. For finite-pd Y and all m, Ext^i(L_m,Y)=D Ext^{2-i}(Y,L_m)
for i=1,2, and Ext^{>=3}(L_m,Y)=0. Let 0->L_n->Y_n->G_n->0 be the finite-pd
hulls (G_n Gorenstein projective). Assume the Tate identification
Hom_sg(L_m,L_n[i])=delta_{mn}k for i in {0,1} and 0 otherwise. Then
Ext^1(Y_m,Y_n)=0, Ext^{>=3}(Y_m,Y_n)=0 and Ext^2(Y_m,Y_n)=D Hom(G_n,L_m),
with dim Hom(G_n,L_m)=(m+1)(p_n.v)-delta_{mn}, where p_n is the K_0(proj)
class of Y_n and v=(1,1,1,1,0). Hence p_n.v>=1 and no two hulls are
mutually Ext-orthogonal. More generally, finite-pd objects pair with every
L_m proportionally to m+1, so no finite-pd family attached to individual
L_n with a delta extension pattern can be self-orthogonal.

Evidence: [Hull reduction and Euler obstruction](notes/2026-10-12-203047-semibrick-hulls-and-the-single-ext2-obstruction.md).

Dependencies: enomoto-questions:19, enomoto-questions:33.

### 83. On the semibrick host, oversized presilting through Ce reduces to the seed

Status: proved/agent

Statement: Let C be the five-simple algebra of enomoto-questions:19 and B=C/CeC
its four-simple seed, of global dimension three. Then perf C has a presilting
object with Ce as a summand and more than five indecomposable summands if
and only if perf B has a presilting object with at least five
indecomposable summands. The proof combines Iyama–Yang silting reduction
at Ce, the identification of perfect objects over the derived quotient
C/^L CeC with lifts of perfect B-objects, and the fact that lift classes of
degree two cannot cancel positive self-extensions over a seed of global
dimension three.

Evidence: [Reduction to the seed](notes/2026-10-12-210428-reduction-of-the-semibrick-host-to-its-seed.md).

Dependencies: 82; enomoto-questions:19. Uses the presilting form of
Iyama–Yang silting reduction.

## Resolution of finite-pd Boundedness and positive boundaries

### 84. Finite-pd Boundedness fails over every field

Status: proved/agent

Statement: Over every field k there are a finite-dimensional k-algebra A of finite global dimension and a basic self-orthogonal finite right module M with |M|>n(A). More generally, for a positively graded algebra R with R₀=k^n, a finite family of graded indecomposables from more than n internal-shift orbits whose ungraded sum is self-orthogonal gives unbounded finite-pd excess as the length of the interval grows.

Evidence:

- [Finite intervals and the explicit rational counterexample](notes/2026-12-02-212456-finite-interval-counterexample.md)
- [Positive characteristics and specialization to finite fields](notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md)

Dependencies: The field-existence proof uses the graded triangular inputs identified in the second note.

### 85. Independence for self-orthogonal modules of projective dimension at most two

Status: proved/agent

Statement: For a finite-dimensional algebra over any field the classes of the distinct indecomposable summands of a self-orthogonal module of projective dimension at most two are rationally independent in K₀(per A). There are bounded complexes of finite modules giving diagonal Euler pairings with these classes. In particular |M|≤n(A).

Evidence: [Two tilts of the standard heart](notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md#modules-of-projective-dimension-at-most-two).

Dependencies: none

### 86. Bounds for two radical layers and radical-square-zero complexes

Status: proved/agent

Statement: For a split finite-dimensional algebra A every finite self-orthogonal module M with M(rad A)²=0 has |M|≤n(A), with arbitrary projective dimension. If (rad A)²=0, every presilting object of Kᵇ(proj A) has at most n(A) distinct indecomposable summands.

Evidence: [Hereditary quivers for the radical layers and the terms of a minimal complex](notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md#modules-annihilated-by-the-radical-squared).

Dependencies: none

### 87. Arbitrarily large summand-to-simple ratio

Status: proved/agent

Statement: For every field k and real c there exists a connected finite-dimensional k-algebra H of finite global dimension and a faithful self-orthogonal finite module T with |T|>c n(H).

Evidence: [No constant multiple of the number of simples bounds the number of summands](notes/2026-12-02-224542-replication-endomorphism-action-and-rigid-orbits.md#no-constant-multiple-of-the-number-of-simples-bounds-the-number-of-summands).

Dependencies: 84.

### 88. Excess at arbitrarily high dominant dimension

Status: proved/agent

Statement: Over every fixed field there is a finite bound d such that for arbitrary positive m,s there exists a finite-global-dimension algebra H of dominant dimension at least m with a faithful self-orthogonal module T containing all projective-injectives, pd T≤d and |T|−n(H)≥s. The module can be chosen faithfully balanced, as can a full-rank non-tilting sub-sum.

Evidence: [Faithful modules at arbitrarily high dominant dimension](notes/2026-12-02-224542-replication-endomorphism-action-and-rigid-orbits.md#faithful-modules-at-arbitrarily-high-dominant-dimension).

Dependencies: 84.

### 89. Endomorphism-side self-extensions and the derived quotient

Status: proved/agent

Statement: For a self-orthogonal finite right module M with |M|>n(A) over an algebra A of finite global dimension, the natural left End_A(M)-module M has nonzero self-Ext in infinitely many positive degrees. The quotient per A/thick(M) and its idempotent completion admit no bounded t-structure.

Evidence: [Infinite self-extensions over the endomorphism algebra](notes/2026-12-02-224542-replication-endomorphism-action-and-rigid-orbits.md#infinite-self-extensions-over-the-endomorphism-algebra).

Dependencies: 84 for existence.

### 91. Hereditary exact categories with infinite derived generation dimension

Status: proved/agent

Statement: Over every field there is a finite-length hereditary exact category with Jordan–Hölder, a finite projective generator and a finite injective cogenerator whose bounded derived category has infinite Rouquier dimension and embeds as a thick subcategory of the bounded module derived category of a finite-global-dimension algebra. The exact-to-ambient simple count ratio can be arbitrarily high.

Evidence: [Hereditary exact categories with infinite derived generation dimension](notes/2026-12-02-234030-exact-arrow-categories-and-periodic-filtrations.md).

Dependencies: 87, 89.

### 92. Unbounded ratios of exact composition lengths on a fixed Frobenius category

Status: proved/agent

Statement: Over every field a fixed extension-closed Frobenius category of modules over a 20-dimensional algebra has four indecomposable projective-injectives and, for each e≥1, an object with exact composition series of lengths 2 and 3e.

Evidence: [Unbounded ratios of exact composition lengths on a fixed Frobenius category](notes/2026-12-02-234030-exact-arrow-categories-and-periodic-filtrations.md).

Dependencies: none.

### 93. Perpendicular categories without enough relative projectives or injectives

Status: proved/agent

Statement: For a self-orthogonal module M of excess rank r>n over an algebra of finite global dimension, M^⊥ has no finite cover and lacks enough relative projectives; dually its left perpendicular has no finite cocover and lacks enough relative injectives. Both perpendicular categories have Grothendieck rank n, whereas the Auslander–Reiten M-resolution and M-coresolution categories have rank r and intersect in add M.

Evidence: [Perpendicular categories and the rank obstruction](notes/2026-12-03-090022-perpendicular-categories-of-an-oversized-module.md).

Dependencies: 84 for existence.

### 96. The graded Euler pairing and its vanishing consequences

Status: proved/agent

Statement: Let A=A₀⊕A₁⊕… be a finite-dimensional graded algebra with A₀≅kⁿ, graded Cartan matrix C(q). If graded modules X,Y have Ext^i_A(X,Y)=0 for all i>0, then Σ_m dim Hom_gr(X,Y⟨m⟩)q^m=H_X(q)ᵀC(q)⁻¹H_Y(1/q); in particular the right side is a Laurent polynomial. If Ext^i_A(W,W⊕A)=0 for all i>0 and P_• is the minimal graded resolution of W, then dim Hom_gr(W,W⟨m⟩)=Σ_e(−1)^e dim Hom_gr(W,P_e⟨m⟩) for every m; equivalently the alternating sum of dim Hom̲_gr(W,Ω^eW⟨m⟩) is zero. If A is graded symmetric of socle degree ℓ≥1 and W,Y are mutually Ext-orthogonal, then dim Hom(W,Y)_d=dim Hom(Y,W)_(ℓ−d); so a nonzero self-orthogonal graded module has an endomorphism of degree ℓ and width at least ℓ.

Evidence: [Elementary proof and symmetric case](notes/2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md), Sections 2, 4, 5; first proof for Gorenstein algebras through finite rank.

Dependencies: none

### 98. The Auslander–Reiten conjecture for graded modules generated in one degree

Status: proved/agent

Statement: Let A=A₀⊕A₁⊕… be a finite-dimensional graded algebra with A₀ separable semisimple, and let W be a graded module generated in one degree. If Ext^i_A(W,W⊕A)=0 for all i>0, then W is projective. Consequently, over an algebraically closed field ARC holds over such A for every module whose indecomposable summands have simple tops; over A=kQ/I with I homogeneous for path length, ARC holds for modules of Loewy length at most two over any field; over graded self-injective A the same holds for Tachikawa's second conjecture, also for socle in one degree. Any gradable ARC counterexample has generators in at least two degrees.

Evidence: [Theorem 3 and corollaries](notes/2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md), Section 3. Gradability of rigid modules is Amiot–Oppermann, arXiv:1010.1129v1, TeX lines 491–493 (algebraically closed field). No prior source for the theorem was found in a short search.

Dependencies: 96.

### 100. Boundedness for semibricks and local summands over graded algebras

Status: proved/agent

Statement: Let A=A₀⊕A₁⊕… be a finite-dimensional graded algebra with A₀≅kⁿ, and W₁,…,W_r graded modules with all higher Ext groups among them zero. The matrix of graded Hom series equals H(q)ᵀC(q)⁻¹H(1/q) and has rank at most n over ℚ(q); no finiteness of projective dimension is assumed. Hence r≤n if the W_a are pairwise Hom-orthogonal bricks, or pairwise nonisomorphic with simple tops, or pairwise nonisomorphic with simple socles. Over an algebraically closed field and an algebra with a positive grading and semisimple degree-zero part, rigid modules are gradable, so: self-orthogonal semibricks have at most n(A) members; basic self-orthogonal modules with local summands have at most n(A) summands; an oversized basic self-orthogonal module W has a summand with nonsimple top, one with nonsimple socle, and End_A(W) has singular Cartan matrix. The five-simple algebra of enomoto-questions:19 therefore has no such grading.

Evidence: [Graded Hom matrices](notes/2026-12-03-102923-graded-hom-matrices-semibricks-and-local-summands.md); Lemma 1 of the [Euler pairing note](notes/2026-12-03-102544-graded-euler-pairings-and-arc-in-one-degree.md). Gradability is Amiot–Oppermann, arXiv:1010.1129v1, TeX lines 491–493.

Dependencies: 96.

### 113. Prescribed excess with a faithful projective summand over the complex numbers

Status: proved/literature

Statement: For every d≥1 some finite-dimensional complex algebra A of finite global dimension has a basic self-orthogonal module with exactly n(A)+d indecomposable summands, including a faithful projective direct summand. There is also one finite-global-dimension complex algebra Γ whose perfect category contains an infinite family of pairwise nonisomorphic indecomposables with all positive shifted Hom groups between family members zero.

Evidence: [00528, graded symmetric construction and transfer](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00528-happels-finite-projective-dimension-summand-bound). The source uses left modules. Passing to opposite algebras gives the right-module version. The [fixed-algebra refinement](../self-orthogonal-pathologies/notes/2026-12-06-110426-prescribed-excess-on-one-algebra-and-the-happel-preprint.md) follows at agent-proof level from the thread’s infinite families and the same Chang–Tang transfer.

Dependencies: none within this catalog.

### 114. Unbounded excess on one quasi-hereditary cellular algebra over any field

Status: proved/agent

Statement: Over every field there is a connected split basic
quasi-hereditary cellular algebra A with a faithful projective P
and infinitely many pairwise nonisomorphic indecomposable
nonprojectives Mᵢ such that all positive Ext groups within this
family including P vanish. Each excess d≥1 occurs with the same
P on A and with finite projective dimension.

Evidence: [The doubled interval construction](notes/2027-01-01-080843-unbounded-excess-on-a-fixed-quasi-hereditary-cellular-algebra-over-every-field.md)
(Codex /root, no independent audit or owner check).

Dependencies: auslander-reiten-counterexample Claim 106,
the two readings calculation and the Chang–Tang comparison
as specified in the proof.
