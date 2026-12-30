# Self-orthogonality and degeneration: the direction matters

Date: 2026-09-08T20:41:23+09:00
Agent: /root and /root/phantom_presilting; independently cross-checked
Status: proved/agent

The diamond obstruction and the lifting and type-count arguments were
independently cross-checked. These statements do not resolve Boundedness.

## 1. A generic self-orthogonal module with no self-orthogonal specialization

Work over C. Products of arrows are written in traversal order, and modules
are right modules, represented by maps in the directions of the arrows. Put

```text
       a       b
    0 ---> 1 ---> 3
     \           ^
    c \         / d
       v       /
          2

A_R = RQ/(ab-t cd),       R=C[t].
```

The elements e0,e1,e2,e3,a,b,c,d,cd form an R-basis. In particular this is a
finite free algebra family of rank 9. Each fiber has four simple modules and
the same row Cartan matrix, with rows the dimension vectors of Pi=eiA:

```text
1 1 1 1
0 1 0 1
0 0 1 1
0 0 0 1.
```

All vertex idempotents remain primitive: each corner eiAei is the field.
The special algebra A0 is monomial. Every fiber has global dimension exactly
two. Indeed S1 and S2 have their one-arrow projective resolutions, S3 is
projective, and S0 has the exact minimal resolution

```text
0 -> P3 --(b,-t d)--> P1 + P2 --(a,c)--> P0 -> S0 -> 0.       (1)
```

Exactness follows directly from the displayed path basis: the two-dimensional
space spanned by ab and cd has the single relation ab=t cd, and b is nonzero
in every fiber. The leftmost map is injective and has image in the radical,
so pd S0=2 in every fiber.

For t nonzero set U=S0 direct-sum P2. It has dimension vector (1,0,1,1),
projective dimension two, and two nonisomorphic indecomposable summands.
Its representation has c=0,d=1; the other arrow maps are zero. It is
self-orthogonal:

- Positive Ext with first argument P2 vanishes by projectivity.
- Applying Hom(-,S0) to (1) leaves only Hom(P0,S0) in degree zero.
- Applying Hom(-,P2) to (1) gives the positive-degree complex
  C --(-t)--> C, in degrees one and two; it is exact when t is nonzero.

This representation itself gives a finite free R-model of U. Nevertheless,
no choice of a flat model of this dimension vector can have a self-orthogonal
special fiber. More strongly, every A0-module N with dimension vector
(1,0,1,1) satisfies

```text
Ext^2_A0(N,N) = Hom_C(N0,N3) = C.                            (2)
```

Here is a direct justification, avoiding an assumption about a chosen lattice.
For a representation N of A0, the usual arrow presentation has terms

```text
D0 = sum_i Ni tensor Pi,
D1 = (N0 tensor P1)_a + (N1 tensor P3)_b
     + (N0 tensor P2)_c + (N2 tensor P3)_d,
D2 = N0 tensor P3.
```

The differential from an arrow summand, v tensor p, is
v tensor (arrow p) minus (N_arrow v) tensor p in the corresponding two
vertex summands. The map D2 -> D1 for the relation ab sends v tensor q to
v tensor bq in the a-summand plus (Na v) tensor q in the b-summand.
This map is injective, since its a-component includes the nonzero path b.
The arrow presentation surjects onto ker(D0 -> N): reduce a path tensor one
arrow at a time. The path dimensions give
dim D0-dim D1+dim D2=dim N, proving exactness also at D1.
Thus D2 -> D1 -> D0 is a projective resolution of N.

After applying Hom(-,N), its degree-two differential is

```text
(xi_a,xi_b,xi_c,xi_d) |-> Nb xi_a + xi_b Na

from the direct sum of arrow Hom spaces to Hom(N0,N3).
```

For the specified dimension vector N1=0, both a- and b-arrow Hom spaces are
zero. The differential is zero, proving (2), regardless of c and d.

The conclusion also holds after finite ramified base change: flat vertex
spaces over a DVR retain their ranks, and (2) applies to every resulting
special fiber. Thus even finite global dimension, constant primitive Cartan,
and a monomial special fiber do not transport generic self-orthogonality to
the special fiber. Rigid-orbit arguments cannot fix this failure by selecting
a better lattice.

## 2. The valid direction: lifting a self-orthogonal special fiber

Let R=C[[t]], K=C((t)), and let A_R be a finite free unital R-algebra. Put
A0=A_R/tA_R. All modules in this section are finite, and a lift is required
to be free over R.

### Formal lifting statement

1. If Ext^2_A0(M0,M0)=0, then M0 has an R-free lift M_R over A_R.
2. If also Ext^1_A0(M0,M0)=0, this lift is unique up to an isomorphism
   reducing to the identity on M0, after fixing the identification of its
   special fiber with M0.
3. If M0 is self-orthogonal, any such lift satisfies
   Ext^i_AR(M_R,M_R)=0 for every i>0, and its generic fiber M_K is
   self-orthogonal over A_K. Moreover
   End_AR(M_R)/t End_AR(M_R) = End_A0(M0).
4. If pd_A0 M0 is finite, then
   pd_AR M_R <= pd_A0 M0, and consequently the same bound holds generically.
   Likewise id_AK M_K <= id_A0 M0 when the latter is finite.

For existence, lift the module action successively through R/(t^n).
At a step R/(t^(n+1)) -> R/(t^n), arbitrary lifts of the action matrices
have a multiplicativity defect. Associativity of A_R makes this defect a
normalized degree-two cocycle for A0 with coefficients End_C(M0). The
cohomology of this action complex is Ext^*_A0(M0,M0), as follows from the
bar resolution. Changing the action lifts by a degree-one cochain changes
the defect by its coboundary. Vanishing Ext^2 therefore permits each step.
The compatible action matrices converge over C[[t]]. If fixed orthogonal
vertex idempotents are present, the normalized relative complex over their
semisimple span preserves the chosen vertex ranks.

For uniqueness, the difference between two action lifts at the first
unmatched order is a degree-one cocycle. Vanishing Ext^1 makes it a
coboundary, which is removed by a change of basis 1+t^n h. Successive
changes converge t-adically to the required isomorphism.

For the stronger self-orthogonality assertion, use the relative bar
resolution of the R-free M_R as an A_R-module. Its terms are finite free
A_R-modules. The resulting endomorphism cochain complex C_R has finite
free R-modules in each degree, and C_R/tC_R computes Ext_A0(M0,M0).
Each H^i(C_R) is a finite R-module. The long exact sequence for
0 -> C_R --t--> C_R -> C_R/tC_R -> 0 shows that

```text
H^i(C_R)/t H^i(C_R) -> H^i(C_R/tC_R)
```

is injective. The target is zero in every positive degree, so Nakayama
gives H^i(C_R)=0. In degree zero the same sequence, using H^1=0,
gives the asserted endomorphism base change. Localization of this finite
termwise free complex computes the generic Ext groups and is exact.

For projective dimension, lift a finite projective resolution one step
at a time. Projectives over A0 lift by idempotent lifting over the complete
algebra A_R. A projective cover modulo t lifts to a surjection P_R -> M_R;
its kernel is R-free, because the sequence splits over R. A finite R-free
A_R-module whose reduction is projective is projective: lift that
projective, lift its identification modulo t, and apply Nakayama to the
cokernel and then to the R-free kernel. Apply this at the final syzygy.
For the injective-dimension statement apply the projective assertion to
the left module Hom_R(M_R,R), and then use field duality on the two fibers.
No assertion that M_R has the same injective dimension as an A_R-module
is needed or made.

The first-order obstruction framework matches Wendy Lowen, *Hochschild
cohomology, the characteristic morphism and derived deformations*,
arXiv:0707.2602v1, local TeX
references/items/arxiv/0707.2602v1/source/Charfinarch.tex, lines 318--320.
That source states the derived first-order obstruction; the module-specific
all-order proof and the bar/Nakayama argument above supply the exact claims
used here. This is not recorded as a literature proof of the entire statement.

### Consequence for the completed monomial class

If A0 is a two-simple monomial algebra of finite global dimension and M0
is self-orthogonal, [claim 64](../CLAIMS.md#64-boundedness-and-terminal-syzygies-for-two-simple-monomial-algebras-of-finite-global-dimension) gives pd M0<=1 or id M0<=1 for
the whole module. Hence its formal lift M_K has pd<=1 or id<=1.
Classical tilting/cotilting completion therefore bounds the number of its
indecomposable types by n(A_K), without requiring a count-preservation
statement. Section 1 shows why one cannot assume an arbitrary generic
self-orthogonal module lies on such a formal branch.

## 3. A separate warning about indecomposable counts

This example is not needed for the unavoidable obstruction and does not
have constant primitive Cartan. It isolates what flat endomorphism algebras
do not prove.

Let a:0->1 and b:1->0 and set B_R=RQ/(ba-t e1). It is free of rank five
with basis e0,e1,a,b,c=ab; c^2=t c. The rewriting rule ba -> t e1 has
no overlap, proving this basis assertion directly. At t=0 this is the
two-simple monomial algebra with relation ba=0, of global dimension two:
rad P0 is isomorphic to P1 via a, while rad P1 is S0.

For t nonzero f=t^(-1)ab and g=e0-f are orthogonal idempotents; g is
central, and f,e1,a,b generate a matrix algebra of size two. Consequently
B_t is isomorphic to C direct-product Mat_2(C), hence has global dimension
zero and two simple types.

The module e0B_R is projective in every fiber, so self-orthogonality persists.
Its special fiber is indecomposable, with local endomorphism algebra
C[c]/(c^2). Its generic fiber is gB_t direct-sum fB_t, two nonisomorphic
indecomposable projectives belonging to different central blocks. Thus a
formal lift of a self-orthogonal special module can have strictly more
indecomposable types, even with finite global dimension in both fibers.
Here e0 stops being primitive generically; the primitive Cartan matrices
therefore differ. No general count-transport theorem with constant primitive
Cartan has been established in this note.

## Canonical implications

Self-orthogonality is stable from a self-orthogonal special fiber toward its
formal generic lift. The reverse direction fails unavoidably in §1, even
for a flat family of global-dimension-two algebras with constant primitive
Cartan. Endomorphism base change alone is not an indecomposable-count
argument. Therefore a reduction of general Boundedness to claim 64 by
monomial degeneration needs a new mechanism selecting a self-orthogonal
special fiber; flatness, Ext^2 lifting, and rigidity do not provide one.
