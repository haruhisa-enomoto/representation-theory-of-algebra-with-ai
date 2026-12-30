Date: 2026-07-12 12:35 JST
Agent: codex
Type: proof

# Canonical pointwise matrices, Möbius shadows, and the Hall/PBW obstruction

## Outcome

There is a completely canonical matrix encoding of quotient and submodule
closure for incidence modules.  It retains generation by arbitrary direct
sums.  For a set `C` of indecomposables and an indecomposable `W`, its two
matrices at a poset point `x` are the universal evaluation and coevaluation

```text
direct sum_(U in C) Hom(U,W) tensor U_x  --> W_x,
W_x --> direct sum_(U in C) Hom(W,U)^* tensor U_x.       (0.1)
```

Surjectivity of every first map is exactly `W in Fac(add C)`; injectivity of
every second map is exactly `W in Sub(add C)`.  Top exterior powers therefore
give a canonical Plücker/nonzero-minor fixed-point formula for both profiles.

The transpose is on the wrong side.  Dualizing the first map gives the second
map for `DW` and `DC` over `I(P^op)`.  Thus it proves only the tautological

```text
Q(P) <--> S(P^op),                                      (0.2)
```

not the required comparison `Q(P) <--> Q(P^op)` (equivalently `Q(P) <--> S(P)`).
Already the hereditary `A3` incidence algebra has different Q/S singleton-
closure multisets, so no relabeling turns these canonical matrices into the
missing transpose.

Incidence-specific Möbius inversion does not repair this.  It transposes the
**Euler classes** of projective resolutions and injective coresolutions, not
the actual top and socle maps controlling (0.1).  In the commutative diamond,
the indecomposable upper-fork module has projective resolution

```text
0 --> P_3 --> P_1 + P_2 --> U --> 0.                    (0.3)
```

Its top vector is `e_1+e_2`, whereas its Möbius/projective Euler vector is
`e_1+e_2-e_3`.  The negative syzygy is precisely the overlap of the two
incoming images.  Hence the zeta/Möbius transpose cannot be promoted to a
positive port or maximal-minor correspondence by incidence exactness alone.

The fixed first-contact battery sharpens the obstruction.  Every non-self-
dual member has equal graded profiles but unequal Q/S singleton-closure
multisets.  For the first genuine five-element case, the FAC top-block sizes
are `11,5,1,1` and the SUB socle-block sizes are `17,1`; the minimal rooted
Horn hypergraphs are not isomorphic.  If `F11,F5,G17` are the nontrivial
component profiles, however,

```text
G17(q) = (1+q) F11(q) F5(q).                            (0.4)
```

Thus the observed cyclotomic factors are not canonical component factors:
two FAC blocks and one Boolean factor migrate into one connected SUB block.

Finally, the precise generic-Hall/Tits possibility was audited.  Ringel's
Hall-polynomial theorem supplies the full module basis for a representation-
directed algebra, but the Tits-form theorem identifies only the degenerate
`T=1` **Lie algebra** on indecomposable root vectors (and hence its universal
enveloping algebra).  It neither identifies the generic Hall structure
constants nor preserves the module-indexed PBW basis.  In hereditary `A2`,
word reversal fixing the two simple root generators sends

```text
u_(S_1+S_2)  |-->  u_(S_1+S_2)+u_X,                    (0.5)
```

where `X` is the nonsplit arrow module.  Therefore even the smallest
quadratic-form anti-automorphism mixes a quotient-closed coordinate span with
an omitted indecomposable.  It does not control `Fac(add)`.

No OP or weak-OP counterexample is found.  The surviving determinant/Hall
possibility would have to cancel **between different coordinate states**; it
cannot be a pointwise transpose, a Möbius top/socle identification, or a
module-basis-preserving consequence of the published Tits/Hall theorem.

## 1. Universal evaluation and coevaluation

Write `A=I_k(P)` and use the incidence-basis right-module convention.  Thus a
module has vector spaces `M_x` and compatible maps along comparable elements.
If the opposite diagram convention is used, replace `P` by `P^op`; every
formula below is unchanged after that harmless switch.

Let `E=ind A`, let `C subset E`, and let `W in E`.  At `x in P`, define

```text
ev^x_(C,W): direct sum_(U in C) Hom_A(U,W) tensor U_x --> W_x,
             f tensor u |--> f_x(u),                    (1.1)

coev^x_(W,C): W_x --> direct sum_(U in C) Hom_A(W,U)^* tensor U_x.
                                                               (1.2)
```

The second map is the basis-free universal map whose component at
`lambda in Hom(W,U)^*` is evaluation against the corresponding linear
combination of morphisms.  Equivalently, its kernel is

```text
intersection_(U in C, f:W-->U) ker(f_x).                (1.3)
```

### Proposition 1 (exact pointwise fixed-point encoding)

For every `C subset E` and `W in E`, one has

```text
W in Fac(add C)
 iff ev^x_(C,W) is onto for every x in P,                (1.4)

W in Sub(add C)
 iff coev^x_(W,C) is one-to-one for every x in P.        (1.5)
```

Consequently, if

```text
F_Q(C)={W : (1.4) holds},
F_S(C)={W : (1.5) holds},                               (1.6)
```

then `F_Q,F_S` are the quotient and submodule closure operators, and

```text
R_Q(A;q)=sum_(C subset E) q^|C| 1[F_Q(C)=C],
R_S(A;q)=sum_(C subset E) q^|C| 1[F_S(C)=C].             (1.7)
```

#### Proof

The image of (1.1) is the `x`-component of the trace

```text
Tr_C(W)=sum_(U in C, f:U-->W) im(f).                    (1.8)
```

All morphisms occur, so this is the image of the evaluation map from a finite
direct sum of objects of `C`; repeated copies are not suppressed by recording
only the isomorphism class `U`.  A morphism of finite diagrams is epic exactly
when it is epic pointwise.  Hence (1.4).

The kernel in (1.3) is the `x`-component of the joint kernel of all maps from
`W` to objects of `C`.  The universal map into the corresponding finite direct
sum is monic exactly when this joint kernel is zero at every point.  This is
(1.5).  The families in (1.6) are exactly `ind Fac(add C)` and
`ind Sub(add C)`, proving the closure and fixed-point assertions.  QED.

Put `d_x=dim W_x`.  Equations (1.4)--(1.5) can equivalently be tested by

```text
wedge^d_x(ev^x_(C,W)) != 0,
wedge^d_x(coev^x_(W,C)) != 0.                            (1.9)
```

This is a canonical maximal-minor encoding: it is a Plücker vector, so it does
not choose a minor or allow cancellation between different minors.

## 2. What matrix transpose actually proves

Let `D=Hom_k(-,k)`.  There are canonical identifications

```text
Hom_A(U,W) = Hom_(A^op)(DW,DU)                           (2.1)
```

and, pointwise,

```text
D(ev^x_(C,W)) = coev^x_(DW,DC) over A^op.               (2.2)
```

In particular, matrix transpose preserves every rank and every Plücker
nonvanishing predicate in (1.9), but its closure consequence is

```text
D F_Q^P(C)=F_S^(P^op)(DC).                              (2.3)
```

This is simply duality applied to a quotient.  The desired Incidence OP would
compare `F_Q^P` with `F_Q^(P^op)`, or `F_Q^P` with `F_S^P`.  Neither map occurs
on the right of (2.3).

There is also a general algebraic warning against turning (1.9) into an
unweighted determinant value.

### Lemma 2 (no polynomial full-rank indicator)

Over an infinite algebraically closed field there is no polynomial in the
entries of an `m by n` matrix, `m<=n`, which equals `1` on every full-row-rank
matrix and `0` on every deficient matrix.

#### Proof

The full-row-rank locus is a nonempty Zariski-open dense subset of the affine
matrix space.  If `p=1` there, then `p-1` vanishes on a dense subset and hence
is the zero polynomial.  But then `p(0)=1`, not zero.  QED.

Thus no uniform polynomial sum of minors can count every surjective matrix
with weight one and every nonsurjective matrix with weight zero.  A genuine
Cauchy--Binet proof remains logically possible only through aggregate signed
cancellation, a nonzero-support construction such as (1.9), or additional
state-dependent normalization.  Incidence algebras do not evade this lemma.

## 3. Why the incidence bar complex does not transpose Hom to Hom

There is a canonical incidence cochain complex.  Its first two terms are

```text
C^0_P(U,W)=direct sum_x Hom_k(U_x,W_x),
C^1_P(U,W)=direct sum_(x<y) Hom_k(U_x,W_y),              (3.1)

(delta f)_(x<y)=W_(x,y) f_x - f_y U_(x,y).              (3.2)
```

Using all strict chains gives the usual higher incidence/bar terms.  In
particular,

```text
Hom_A(U,W)=ker(delta:C^0-->C^1).                         (3.3)
```

The transpose `delta^*` goes from `(C^1)^*` to `(C^0)^*`; it presents
`D Hom_A(U,W)` as a **cokernel**.  It is not the naturality equalizer for
`Hom_A(W,U)`.  In the full derived complex, this is the familiar Serre/Nakayama
transpose

```text
D RHom_A(U,W) = RHom_A(W, S U),                         (3.4)
```

where `S=- tensor_A^L DA`.  For a projective `P_x`, `S(P_x)=I_x`, but for a
general module `S(U)` is generally a complex.  This recovers projective versus
injective Euler data, not the two module-heart closure operators.

## 4. Möbius inversion is only an Euler shadow

Order the vertices of `P` linearly and let

```text
zeta_(x,y)=1[x<=y],       mu=zeta^(-1).                  (4.1)
```

For right incidence modules in the convention above, the dimension vectors of
the indecomposable projectives are the rows of `zeta`.  If `d(M)` is a row
dimension vector, then the projective Euler vector is

```text
g_P(M)=d(M) mu,                                          (4.2)
```

meaning `[M]=sum_x g_x[P_x]` in `K_0`.  Dually the injective Euler vector is

```text
h_P(M)=d(M) mu^t.                                       (4.3)
```

Since `zeta_(P^op)=zeta_P^t`, one gets the exact Möbius transpose

```text
g_(P^op)(DM)=h_P(M).                                    (4.4)
```

Equation (4.4) is correct but too weak: `g` and `h` are alternating Betti
vectors, not multiplicities in the projective cover and injective hull.

### Diamond certificate

Let `P` be the diamond

```text
        3
       / \
      1   2
       \ /
        0.
```

Let `U_0=0`, `U_1=U_2=U_3=k`, with both maps `1-->3` and `2-->3` equal to the
identity.  The lower commutative square is vacuous at `U_0`.  Every
endomorphism of `U` is one scalar, so `U` is indecomposable.  Its projective
cover and kernel give (0.3): the map at vertex `3` is `k^2-->k`, and its
one-dimensional kernel is `P_3`.  Hence

```text
top(U)=S_1+S_2,
g_P(U)=e_1+e_2-e_3.                                    (4.5)
```

The negative term is not a convention artifact; it records the intersection
of the two branches at the top vertex.  Generation in Proposition 1 is
controlled by the positive top space, whereas Möbius inversion retains the
syzygy correction.  Thus a zeta-determinant transpose cannot simply replace
the evaluation matrices by their Euler characteristics.

## 5. Coordinate transpose fails at the first incidence contact

For the hereditary incidence algebra of `1-->2<--3`, write

```text
a=S1, b=S2, c=S3, x=M12, y=M23, t=M123.
```

Its exact closure rules are

```text
Q: x-->a, y-->c, t-->a,c, {x,y}-->t;  b isolated,
S: t-->x,y, x-->b, y-->b;                a,c isolated. (5.1)
```

Therefore the singleton-closure size multisets are

```text
Q: [1,1,1,2,2,3],
S: [1,1,1,2,2,4].                                     (5.2)
```

Any fixed relabeling which conjugated `F_Q` to `F_S`, in particular any
groupwise matrix transpose indexed by the indecomposable objects, would
preserve (5.2).  It does not.  This is a field-independent hand certificate.

The fixed computational battery checks the same obstruction on the campaign's
genuine commutative specimens.  The artifacts are

```text
experiments/incidence-op/canonical_matrix_transpose_battery.py
data/incidence-op/canonical_matrix_transpose_battery.json
results/incidence-op/canonical_matrix_transpose_battery.md
```

with exact command

```bash
bash tools/uv-run python experiments/incidence-op/canonical_matrix_transpose_battery.py
```

The field is `GF(2)`; FAC uses arbitrary direct-sum generation and SUB uses the
joint-kernel test.  This reruns only the five fixed first-contact specimens,
not a new census.

| case | indec. | states | Q/S singleton multisets equal? | S/Q(Pop) singleton multisets equal? |
|---|---:|---:|---|---|
| hereditary A3 source | 6 | 24 | no | yes |
| diamond | 11 | 168 | yes | yes |
| `poset_n5_01_02_03_04_13_23` | 18 | 1,536 | no | yes |
| `poset_n5_01_02_03_04_13_14_23` | 19 | 1,800 | no | yes |
| `poset_n6_01_02_03_04_05_14_15_24_34` | 38 | 172,800 | no | yes |

Every graded profile agrees.  The last column verifies exactly the transpose
which duality really supplies.  The penultimate column refutes the desired
coordinate transpose on every non-self-dual member.

## 6. Top/socle blocks and the first five-element factor migration

For completeness, the components of the Horn system have an intrinsic module
meaning.  Relate two indecomposables on the Q side when their tops share a
simple, and take transitive closure.  Every map contributing to a minimal top-
spanning premise respects simple top labels, so every Q hyperedge lies inside
one such block.  Conversely, if `S_x` occurs in `top W`, then `P_x` contributes
that top coordinate in the projective-cover evaluation.  The set of `P_x` over
the distinct top labels of `W` is a minimal isoclass premise (multiplicity is
provided by `add`), connecting `W` to those labels.  Hence the connected
components of the nontrivial minimal Q Horn hypergraph are exactly the top
blocks.  The dual argument with injectives gives the S socle blocks.

For `poset_n5_01_02_03_04_13_23`, delete the dumped identity implication at
each target.  The paired certificate gives:

| side | block size | block profile | states |
|---|---:|---|---:|
| FAC | 11 | `F11=[1,1,3,3,4,5,4,4,3,2,1,1]` | 32 |
| FAC | 5 | `F5=[1,2,3,3,2,1]` | 12 |
| FAC | 1 | `[1,1]` | 2 |
| FAC | 1 | `[1,1]` | 2 |
| SUB | 17 | `G17=[1,4,11,23,39,58,76,90,97,95,85,69,51,34,20,10,4,1]` | 768 |
| SUB | 1 | `[1,1]` | 2 |

Component sizes alone prove that the two rooted Horn hypergraphs are not
isomorphic.  Direct polynomial convolution proves (0.4).  More explicitly,
put

```text
H6=q^6+q^5+q^4+q^3+2q^2+q+1.
```

Then

```text
F11=(q+1)(q^2+1)(q^2-q+1) H6,
F5 =(q+1)(q^2+1)(q^2+q+1),
G17=(q+1)^3(q^2+1)^2(q^2-q+1)(q^2+q+1) H6.             (6.1)
```

Thus `G17=(q+1)F11 F5`, and

```text
R_Q=F11 F5 (q+1)^2 = G17 (q+1)=R_S.                    (6.2)
```

The cyclotomic factors `Phi_2,Phi_3,Phi_4,Phi_6` do not stay attached to
top/socle components.  Equality comes from a genuinely nonlocal factor
migration.

## 7. Exact generic-Hall/Tits audit

Assume the finite-type structural flank supplies representation-directedness;
then Ringel's theorem applies.  The following distinction is load-bearing.

### 7.1 What the published theorems say

Kasjan--Kosakowska, *On Lie algebras associated with representation directed
algebras*, J. Pure Appl. Algebra 214 (2010), 678--688, records:

1. Hall polynomials `phi^b_(c,a)(T)` exist for every triple of multiplicity
   functions on the directed AR quiver;
2. the degenerate Hall algebra `H(Gamma)_1` is free on the **full module
   basis** `u_a`, with multiplication by `phi(1)`;
3. its indecomposable span `K(B)` is only a Lie subalgebra;
4. over `C`, `H(B)_1` is the universal enveloping algebra of `K(B)`.

Exact local source:
`references/items/arxiv/0902.3348/source/main.tex`, lines 648--698 and
1167--1179.  The paper's main comparison is a Lie-algebra isomorphism on the
indecomposable basis, with a dimension-parity sign; see lines 221--303 and
1133--1165.  It is not an isomorphism of generic Hall algebras preserving all
`u_a`.

Kosakowska, *Lie algebras associated with quadratic forms and their
applications to Ringel--Hall algebras*, arXiv:1306.6270, proves that for a
representation-directed complex algebra the Tits form gives

```text
L(q_A,r) = K(A)                                          (7.1)
```

as Lie algebras, sending the simple generators to the simple-module root
vectors.  It uses the dimension-vector bijection from indecomposables to
positive roots and the fact that each relevant root space has dimension at
most one.  Exact local source:
`references/items/arxiv/1306.6270/source/main.tex`, lines 740--767,
769--814, and 1672--1686.  The generic Hall algebra is mentioned at lines
760--767, but (7.1) is a statement about `K(A)` and its `T=1` enveloping
algebra, not a module-basis theorem for the polynomials `phi(T)`.

Since `q_A=q_(A^op)`, (7.1) gives an orientation-independent identification
of the one-dimensional root spaces.  It does not determine the separate Hall
coefficients

```text
phi^Z_(Y,X)(1),  phi^Z_(X,Y)(1),                         (7.2)
```

only the antisymmetrized Lie bracket, and it says still less about their full
polynomials in `T`.

### 7.2 The A2 module-basis certificate

Let `A` be hereditary `A2`.  Label the simples `a,b` so that the nonsplit
arrow module fits into

```text
0 --> b --> x --> a --> 0.                              (7.3)
```

Direct submodule counting in the degenerate Hall algebra gives

```text
u_a u_b = u_(a+b)+u_x,
u_b u_a = u_(a+b).                                      (7.4)
```

Thus `u_x=[u_a,u_b]`.  The canonical word-reversal anti-automorphism of the
enveloping algebra fixes `u_a,u_b` and sends

```text
u_x |--> -u_x,
u_(a+b)=u_bu_a |--> u_au_b=u_(a+b)+u_x.                 (7.5)
```

Equivalently, compare `A` with `A^op` through the Tits-form isomorphism fixing
the two simple generators.  The zero-extension order reverses, and the image
of the split module basis vector is again a sum of the split and nonsplit
basis vectors on the other side.

This also resolves the possible ambiguity in the phrase “PBW preserving.”
Word reversal sends the PBW basis for one directed root order to the PBW basis
for the reverse order.  Re-expanding in the original module-indexed/directed
PBW basis produces the commutator term `u_x` in (7.5).  It is not a permutation
of the module basis.

The distinction is visible directly to quotient closure.  The set
`C={a,b}` is quotient closed because `add C` is semisimple.  Its coordinate
Hall span contains `u_(a+b)` but not `u_x`.  Equation (7.5) sends that degree-
`(1,1)` coordinate line to a noncoordinate line involving the omitted
indecomposable.  Hence the Tits/Hall anti-automorphism does not send the
coordinate coideal of `C` to the coordinate coideal of another subset and
does not preserve the OP grade `|C|`.

There *is* a module-basis-preserving anti-isomorphism

```text
H(A) --> H(A^op),       u_M |--> u_(DM),                (7.6)
```

coming from exact vector-space duality.  But (7.6) turns quotients into
submodules and yields only the tautological duality (0.2).  The two available
structures therefore split exactly as follows:

```text
Tits/root identification: compares A and A^op, but mixes module coordinates;
D-duality:                 preserves module coordinates, but gives the
                           already-known Q/S opposite-side statement.       (7.7)
```

No theorem in the checked generic-Hall/Tits package supplies both properties.

## 8. Route verdict

The global matrix route now has a precise positive core and a precise wall.

1. Proposition 1 is an exact, basis-free, direct-sum-safe matrix encoding.
2. Matrix transpose proves only duality with `S(P^op)`.
3. The incidence bar complex and Möbius matrix transpose projective/injective
   Euler data; the diamond syzygy shows why that data is not top/socle data.
4. Literal coordinate transpose is refuted by hereditary `A3` and every
   non-self-dual member of the fixed incidence battery.
5. Top/socle component factors migrate across a connected 17-vertex block in
   the first five-element specimen; they are not local canonical factors.
6. The published Tits/Hall theorem is a root-Lie/`T=1` theorem.  Its induced
   word reversal mixes the module basis already in `A2`, so it cannot control
   `Fac(add)` coordinate spans.

A surviving proof must construct an aggregate identity that deliberately mixes
coordinate states and then proves that the total coefficient of each OP rank is
preserved.  Merely naming Cauchy--Binet, Möbius inversion, PBW, or the Tits-form
Lie isomorphism does not supply that cancellation.

No counterexample, graded class theorem, or weak class theorem is claimed.

## Proposed ledger changes

- Add Proposition 1 as `proved/agent`: universal pointwise evaluation and
  coevaluation give exact Plücker fixed-point formulas for `L_Q` and `L_S`,
  retaining arbitrary direct-sum generation and joint kernels.
- Add a route obstruction: their literal transpose gives only
  `Q(P)<->S(P^op)`.  Coordinate conjugacy is refuted field-independently by
  the hereditary `A3` singleton multisets (5.2), and over `GF(2)` by every
  non-self-dual member of the fixed incidence first-contact battery.
- Add the diamond Möbius obstruction (4.5): `d mu` is the projective Euler
  vector, not the top vector; a negative syzygy appears at the first
  commutative square.
- Record the first five-element block diagnostic in its exact `GF(2)` scope:
  FAC block sizes `11,5,1,1`, SUB block sizes `17,1`, nonisomorphic minimal
  Horn hypergraphs, and the exact migration `G17=(1+q)F11F5`.
- Add the exact Hall/Tits verdict: the checked representation-directed
  theorem identifies the indecomposable root Lie algebra and its degenerate
  enveloping algebra, not the generic module basis; the `A2` identity (7.5)
  refutes a module-coordinate/PBW-preserving word reversal.  D-duality is
  module-basis preserving but supplies only the tautological opposite-side
  comparison.
