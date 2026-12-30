# Return-free standard components and the relative graded Cartan theorem

Date: 2026-08-18T23:42:01+09:00
Agent: codex

## Outcome

Let a finite-global-dimension algebra be assembled from finitely many full
standard Auslander--Reiten components.  This note proves two new cap-free
determinant-one mechanisms.

1. A binary cut across which no two-crossing composition returns is a
   square-zero extension.  Its Cartan determinant is the product of the two
   determinants on the two sides.  Hence every recursive return-free
   decomposition into standard mesh corners has determinant one.
2. More generally, a positive grading relative to a possibly nonsemisimple
   degree-zero algebra preserves the Cartan determinant.  For exactly three
   standard components, the cross-component ideal has cube zero; a splitting
   of its two-step bimodule filtration supplies such a grading.

Consequently, a determinant-negative block on exactly three full standard
components would have to satisfy both of the following conditions:

- for each choice of a middle component, at least one of the two ordered
  transit products between the other two components is nonzero;
- the `R`-bimodule extension

  ```text
  0 -> I^2 -> I -> I/I^2 -> 0
  ```

  is nonsplit.

It would also have finite global dimension while its `I`-adic associated
graded algebra has infinite global dimension.  This converts the vague
``infinite-radical obstruction'' into a specific multiplication-sensitive
bimodule extension class.  It does not prove that this class vanishes.

## Return-free cuts

Let `B` be a finite-dimensional split-basic algebra of finite global
dimension and let

```text
1=e_X+e_Y,                 e_X e_Y=0=e_Y e_X
```

be a nontrivial idempotent partition.  Call the cut **return-free** when

```text
(e_X B e_Y)(e_Y B e_X)=0,
(e_Y B e_X)(e_X B e_Y)=0.                         (1)
```

Put

```text
D=e_X B e_X x e_Y B e_Y,
K=e_X B e_Y direct-sum e_Y B e_X.
```

Then `D` is a subalgebra, `K` is a `D`-bimodule, and (1) says precisely that
`K^2=0`.  Thus

```text
B=D semidirect_0 K.                                (2)
```

Minamoto--Yamaura's finite-global-dimension criterion for square-zero
trivial extensions, applied in the direction starting from `B`, gives

```text
gldim D<infinity
```

and derived tensor nilpotence of `K` over `D`.  Claim 54 therefore gives

```text
det C(B)=det C(D)
        =det C(e_X B e_X) det C(e_Y B e_Y).         (3)
```

In particular, both child corners have finite global dimension.  Iterating
(3) proves:

> If the primitive vertices of `B` admit a binary decomposition tree in
> which every internal cut is return-free in the corresponding corner, then
> the determinant of `B` is the product of the determinants at the leaves.

This theorem is purely algebraic and does not assume Auslander--Reiten
standardness.

## Application to full standard AR components

Let `H` be an ambient finite-dimensional algebra over an algebraically
closed field and let `N` be a finite basic sum of indecomposable `H`-modules
drawn from finitely many full
standard Auslander--Reiten components.  Put `B=End_H(N)^op` and assume that
`B` has finite global dimension.  (In the Cartan application, `N` is the sum
of the projectives in one convex strongly connected block.)  For the set `U`
of represented components write

```text
R=product_(u in U) e_u B e_u,
I=direct-sum_(u!=v) e_u B e_v,
B=R direct-sum I.                                  (4)
```

A morphism between different AR components belongs to
`rad^infinity(mod H)`.  Full mesh standardness says that the infinite radical
vanishes between objects in any one of the selected components.  Therefore
every product which leaves one selected component and later returns to it is
zero.

Each leaf in a return-free decomposition tree is a finite full corner of a
mesh category.  Ambient mesh-path length gives it a positive grading with
semisimple degree zero.  If it has finite global dimension, the
Wilson--Saorin graded theorem gives Cartan determinant one.  The recursive
theorem therefore yields

```text
det C(B)=1                                           (5)
```

whenever the component set admits a return-free decomposition tree.  A
negative standard-component block must contain a minimal cut-indecomposable
subset of at least three components.

This retains all ambient paths through omitted vertices: the relevant corner
is the full mesh subcategory, not the mesh category of an induced subquiver.

## The relative graded Cartan theorem

The following lemma is useful independently of AR theory.

### Theorem

Let

```text
A=direct-sum_(d>=0) A_d
```

be a finite-dimensional positively graded split-basic algebra with `A_0=R`,
and suppose `gldim A<infinity`.  The primitive idempotents are taken in degree
zero.  Then

```text
det C(A)=det C(R).                                  (6)
```

In particular, if `det C(R)=1`, then `det C(A)=1`.

### Proof

The positive-degree ideal is nilpotent, so `A` and `R` have the same simple
modules.  Moreover `A=R direct-sum A_(>0)` is a split nilpotent extension,
so Claim 54 gives `gldim R<infinity`; in particular `C(R)` is unimodular.
Using the standing left-module convention, define the graded Cartan matrix

```text
C_A(t)_(ij)=sum_d [A_d e_j:S_i]_R t^d.
```

Thus

```text
C_A(0)=C(R),                 C_A(1)=C(A).            (7)
```

Every graded simple has a finite graded-projective resolution.  Indeed,
forget the grading and take graded projective covers.  After at most
`gldim A` steps the graded syzygy is projective as an ungraded module.  Such
a graded module is graded-projective: split a graded epimorphism onto it as
an ungraded map and retain the homogeneous degree-zero component of the
splitting.  Homogeneous components of an `A`-linear map remain `A`-linear,
so this degree-zero component is a graded splitting.

The graded Euler characteristics of these resolutions give a matrix
`E(t)` over `Z[t,t^(-1)]` such that

```text
C_A(t) E(t)=I.                                      (8)
```

Hence `det C_A(t)` is a unit of the Laurent polynomial ring, so it is
`+-t^m`.  On the other hand it is an ordinary polynomial whose constant
coefficient is the nonzero integer `det C(R)=+-1`.  This forces `m=0`;
comparison at `t=0` gives

```text
det C_A(t)=det C(R).
```

Evaluation at `t=1` proves (6).

This is stronger than asking the `K_0(per R)` action of the positive ideal
to be nilpotent.  For example, the Auslander algebra

```text
k(1 --a--> 2 --b--> 1)/(ab)
```

has global dimension two and positive path-length grading, while the
underlying radical-bimodule operator is `[[0,1],[1,1]]` and is not nilpotent.
The determinant is nevertheless fixed by the polynomial grading.

## The exact three-component boundary

Assume (4) consists of exactly three full standard components.  Then

```text
I^3=0.                                               (9)
```

A product of three cross maps visits four component labels.  Adjacent labels
are distinct, so among three possible labels some nonadjacent label repeats.
The intervening subproduct leaves and returns to that component and is zero
by standardness.

Let the three components be `{i,j,k}`.  For the cut
`{j}|{i,k}`, the two-crossing product returning to `j` is automatically
zero.  The product returning to the pair is zero precisely when both ordered
transits

```text
e_i I e_j I e_k,             e_k I e_j I e_i        (10)
```

vanish.  Hence there is no return-free cut exactly when, for every middle
component `j`, at least one of the two products in (10) is nonzero.  The
choices for the three middle components need not align into one oriented
three-cycle.  They do force a two-cycle in the component Hom graph.  Indeed,
if no pair of components had arrows in both directions, that graph would be
a tournament.  A transitive three-vertex tournament has a source and a sink,
neither of which can be the middle of a transit; in a cyclic tournament, any
nonzero two-step composite gives the reverse of its third edge.  Both cases
contradict the ordered-transit condition.

Suppose now that the exact sequence of `R`-bimodules

```text
0 -> I^2 -> I -> I/I^2 -> 0                         (11)
```

splits.  Choose a bimodule complement `V`, so `I=V direct-sum I^2`.  Then

```text
B_0=R,                 B_1=V,                 B_2=I^2
```

is an algebra grading: `V^2` lies in `I^2`, and every product involving
three elements of `I` vanishes by (9).  Global-dimension descent through the
split nilpotent ideal makes `R` finite-global-dimensional, while its standard
mesh factors have determinant one.  The relative graded theorem now gives
`det C(B)=1`.

Thus the remaining three-component obstruction contains a nonzero class in

```text
Ext^1_(R^e)(I/I^2,I^2).                              (12)
```

Moreover `gr_I(B)` has the same Cartan matrix as `B`.  If
`gldim gr_I(B)<infinity`, the relative graded theorem would again give
determinant one.  A negative residual therefore requires a filtered algebra
of finite global dimension whose homogeneous special fiber is singular.

## Relation to determined morphisms

Auslander's theorem still determines every individual cross-component map by
a finite object.  Claim 55 shows that the whole nonzero infinite-radical
slice cannot be finitely determined.  The present result identifies the next
piece of information which individual determiners do not control: the
extension (12) records how the cross maps and their two-step composites fit
together as diagonal-corner bimodules.  A proof along this route must either
split that extension, find a return-free coarsening, or show that its returned
derived defect has positive determinant.

## Literature boundary at the three-component residual

The ordered-transit condition forces a directed two-cycle in the ambient
component quiver.  Equivalently, two selected components admit external short
paths.  This is not excluded by standardness: standardness removes an
infinite-radical loop at a component, not a two-cycle between distinct
components.  See Jaworska--Malicki--Skowronski, *Auslander--Reiten Components
Determined by Their Composition Factors*, arXiv:1112.0458v1, source lines
110--124, for this component-quiver dictionary.

Several classification theorems would exclude the residual after adding
stronger ambient hypotheses.  For example, over an algebraically closed
field a generalized-standard component of a quasi-tilted algebra has no
external short path; see Jaworska--Malicki--Skowronski, *On
Auslander--Reiten Components of Algebras Without External Short Paths*,
arXiv:1112.0852v1, Theorem 1.6, source lines 247--256.  For a
generalized-standard semiregular algebra, Skowronski--Wisniewski prove
acyclicity of the component quiver under the additional hypothesis that the
AR quiver has an acyclic component; their theorem explicitly leaves a
separate all-semiregular-tube alternative.  Analogous conclusions hold in
suitable tame separating-family and strongly simply connected regimes.  None
of quasi-tiltedness, the required acyclic component, a separating family, or
strong simple connectedness follows from finite global dimension of the
selected endomorphism algebra.  The component-structure literature therefore
sharpens the location of the residual but does not close it.

The filtered Cartan theorem of Fuller--Zimmermann-Huisgen is closer to the
remaining algebra.  The raw `I`-adic filtration does not satisfy their axiom
`F3`, because its degree-zero quotient is the generally nonsemisimple algebra
`R`.  Refining it by the positive mesh filtrations on `R` repairs this formal
problem, but their decisive condition `R3` remains open: every indecomposable
summand of each syzygy kernel must inherit the source filtration as one
uniform shift of its intrinsic filtration.  Their proof for `J^3=0` uses the
global radical cube to force this alignment; `I^3=0` controls only cross
layers and gives no corresponding control of the diagonal mesh layers.
Thus a relative `R3` theorem would settle this residual, but it is new
mathematics rather than an available consequence of the cited filtered
Cartan theorem.  See Fuller--Zimmermann-Huisgen, *On the generalized Nakayama
conjecture and the Cartan determinant problem*, Trans. AMS 294 (1986),
pp. 680--685 and 689--690.

## Evidence and scope

The return-free and relative-graded arguments are `proved/agent`.  They were
derived independently and cross-audited in scratch reports

- `.research-scratch/cartan-determinant-proof/relative-bar-sign/REPORT.md`;
- `.research-scratch/cartan-determinant-proof/relative-graded-zero-three/REPORT.md`;
- `.research-scratch/cartan-determinant-proof/2026-08-18-232101-standard-component-tensor/REPORT.md`.

The following literature inputs were matched to their exact hypotheses:

- Minamoto--Yamaura, *Homological dimension formulas for trivial extension
  algebras*, arXiv:1710.01469v1, source lines 2604--2636;
- Saorin, *Monoid gradings on algebras and the Cartan determinant
  conjecture*, Corollary 1.9, local derivative lines 253--257;
- Jaworska--Malicki--Skowronski, *Auslander--Reiten Components Determined by
  Their Composition Factors*, arXiv:1112.0458v1, source lines 110--124;
- Jaworska--Malicki--Skowronski, *On Auslander--Reiten Components of
  Algebras Without External Short Paths*, arXiv:1112.0852v1, Theorem 1.6,
  source lines 247--256;
- Fuller--Zimmermann-Huisgen, *On the generalized Nakayama conjecture and
  the Cartan determinant problem*, Trans. AMS 294 (1986), pp. 680--685 and
  689--690;
- Green--Marcos, *Convex subquivers and the finitistic dimension*,
  arXiv:1703.04562v1, source lines 343--353 and 405--440;
- Cibils--Lanzilotta--Marcos--Solotar, *Split bounded extension algebras and
  Han's conjecture*, arXiv:1908.11130v3, source lines 214--233, 331--336,
  and 639--647, for the general relative-bar boundary;
- Beligiannis, *On the relative homology of cleft extensions of rings and
  abelian categories*, Proposition 8.13, local derivative pages 61--62, for
  the narrower truncated-tensor comparison class.

No finite-global-dimension example satisfying both residual conditions in
the three-component theorem is known from this investigation.  The theorem
does not assert that finite global dimension forces (11) to split.
