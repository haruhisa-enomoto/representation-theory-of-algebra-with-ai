Date: 2026-07-16T14:00:03+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: one-point-extension, valid-mesh-reciprocity, hammocks

# Full-hammock deletion gives a positive LDU decomposition; only the crossed wall is chiral

## Outcome

Let `A` be basic representation-directed over an algebraically closed field,
let `S=S_i` be a simple injective, let `B=A/Ae_iA`, and partition

```text
ind A = O disjoint_union R,
O=ind B,
R={X:[X:S_i]>0}.
```

Block the Hom matrix and its inverse AR mesh matrix as

```text
H = [ A0  B0 ],       K=H^(-1),
    [ C0  F0 ]
```

with `O` first and `R` second.  Put

```text
U=A0^(-1)B0,
V=C0 A0^(-1),
G=F0-C0 A0^(-1)B0.                                  (0.1)
```

Then all three matrices `U,V,G` are nonnegative integral matrices and

```text
H = [ I 0 ] [ A0 0 ] [ I U ].                         (0.2)
    [ V I ] [ 0  G ] [ 0 I ]
```

This is not merely the general Hom--Schur factorization specialized to a
closed set.  Here the two off-diagonal factors have simultaneous canonical
meanings.  For `Y in R`, the `Y`-column of `U` is the multiplicity vector of
the largest `B`-submodule `t(Y)`, while the `Y`-row of `V` is the multiplicity
vector of the largest `B`-quotient `q(Y)`.  Moreover `G` is the Hom matrix of

```text
mod A/[mod B] = Hom_A(P_i,mod A),                       (0.3)
```

hence, by Ringel--Vossieck, of the finite poset-space hammock on `R`.
Equivalently,

```text
G^(-1)=K_(R,R).                                        (0.4)
```

Thus simple-source deletion splits the Hom data into the smaller algebra,
the complete finite hammock, and two honest approximation interfaces.  The
interfaces are not literal transposes: this already fails on hereditary
`A_3`, and on every relevant fixed real control checked in scratch.  The AR
mesh formula nevertheless shows exactly where the discrepancy lives.  For
every ambient nonprojective `X`,

```text
K e_X = K^T e_(tau X).                                 (0.5)
```

If `X,tau X in R`, restriction of (0.5) to `O` pairs the corresponding
column of `K_(O,R)` with the `tau X` row of `K_(R,O)`.  The only unpaired
terms occur at the projective/injective hammock endpoints or when `tau`
crosses between `R` and `O`; in the latter case the partner is an old-wall
row or column of `K_(O,O)`.  This is the precise, indecomposable-number-free
form of the framed transport problem.  No whole-hammock permutation or
unmarked transpose can prove the transfer identity.

## 1. The two canonical old shadows

The full subcategory `mod B` is Serre in `mod A`.  For a right `A`-module
`Y`, let

```text
t(Y) = largest submodule annihilated by Ae_iA,
q(Y) = largest quotient annihilated by Ae_iA.          (1.1)
```

These exist by taking respectively the sum of all `B`-submodules and the
quotient by the intersection of kernels of all maps to `B`-modules.  They
give the right and left adjoints of the inclusion `mod B -> mod A`:

```text
Hom_B(X,t(Y)) = Hom_A(X,Y),
Hom_B(q(Y),X) = Hom_A(Y,X)                              (1.2)
```

for every `X in mod B`.

Write

```text
t(Y)=direct_sum_(X in O) X^(u_XY),
q(Y)=direct_sum_(X in O) X^(v_YX).
```

Taking Hom dimensions in (1.2) gives

```text
B0=A0 U,              C0=V A0.                         (1.3)
```

The Hom matrix `A0` is unimodular because `B` is again
representation-directed.  Hence (1.3) proves that the matrices in (0.1)
are exactly these nonnegative integral multiplicity matrices.

In the one-point-extension triple model `A=B[M]`, these are the two shadows
already appearing in the source-boundary recurrence:

```text
Y=(W,X,phi),       t(Y)=(0,X,0),
q(Y)=(0,coker phi,0).                                  (1.4)
```

Thus the earlier `ssh=X` versus `qsh=coker(phi)` asymmetry is precisely the
lower versus upper factor of (0.2), not an unrelated fiber artifact.

## 2. The Schur block is exactly the hammock factor category

For `X,Y in R`, every map `X -> Y` factoring through `mod B` factors uniquely
as

```text
X -> q(X) -> t(Y) -> Y.                                (2.1)
```

Indeed the first map of any such factorization descends through the universal
`B`-quotient `q(X)`, and the second has image in the universal `B`-submodule
`t(Y)`.  Conversely (2.1) is a factorization through `B`.  Since
`X -> q(X)` is epic and `t(Y) -> Y` is monic, the map

```text
Hom_B(q(X),t(Y)) -> Hom_A(X,Y)                          (2.2)
```

is injective.  Consequently the dimension matrix of the ideal of maps
factoring through `mod B` is

```text
V A0 U,
```

and the Hom matrix of the additive quotient is

```text
F0-V A0 U=G.                                           (2.3)
```

Ringel--Vossieck, Lemmas 1--2 and the theorem in their directed-algebra
section, identify this additive quotient with the mesh category of the full
simple hammock and then with the category of spaces over its finite poset.
The permanent source is
`references/derived/hammock-axioms/text/ringel-vossieck-hammocks.txt`,
lines 1115--1225.  This proves the categorical assertion in (0.3).

Block Gaussian inversion of (0.2) now gives

```text
K_(O,O)=A0^(-1)+U G^(-1)V,
K_(O,R)=-U G^(-1),
K_(R,O)=-G^(-1)V,
K_(R,R)=G^(-1),                                        (2.4)
```

which proves (0.4) and the useful recovery formulas

```text
U=-K_(O,R) K_(R,R)^(-1),
V=-K_(R,R)^(-1) K_(R,O).                               (2.5)
```

Hence the full outside interface is recoverable from the internal hammock
Green operator and the two cut-incidence blocks of the AR mesh.

## 3. Translation pairs the interior cut incidence

For a nonprojective indecomposable `X`, the `X`-column of `K` is

```text
[tau X]-[theta X]+[X].                                 (3.1)
```

The translation-quiver incidence rule equates the multiplicity of `Y` in
`theta X` with that of `tau X` in `theta^- Y`.  Including the two unit terms
in (3.1) gives the vector identity (0.5).

Suppose first that `X,tau X in R`.  Taking the `O`-coordinates of (0.5)
gives

```text
K_(O,R)(-,X)=K_(R,O)(tau X,-)^T.                       (3.2)
```

Thus every internal translation step pairs the two mesh interfaces exactly.
If `X in R` but `tau X in O`, the same restriction instead gives

```text
K_(O,R)(-,X)=K_(O,O)(tau X,-)^T.                       (3.3)
```

This is an old-wall contribution, not a failure of mesh reciprocity.  Dually,
a row of `K_(R,O)` whose inverse translate leaves `R` is paired with an old
column.  The projective source has the boundary column `[P_i]-[rad P_i]`, and
the injective sink has no inverse-translation partner.  These, together with
(3.3) and its dual, exhaust the chiral terms.

Equations (2.5), (3.2), and (3.3) refine the active ``carry the old wall''
instruction: the full hammock Green block is already transpose-controlled;
one must transport precisely the crossing-translation rows and the two end
walls.  This agrees with the earlier Iyama essential-ladder formulation and
does not revive the refuted whole-profile Nakayama reflection.

## 4. Width is uniformly bounded, although hammock length is not

Ringel--Vossieck's finite-poset theorem also supplies an important uniform
constraint.  Every indecomposable space over a representation-finite poset
has total-space dimension at most six.  Here that total-space dimension is

```text
dim Hom(P_i,X)=[X:S_i].                                 (4.1)
```

Therefore every vertex of the full deleted hammock has mark at most six,
independently of the number of indecomposables of `A` or of the length of an
AR ladder.  This does not make the transfer finite by itself, but it shows
that an eventual characteristic/chain transport may have uniformly bounded
local exterior degree while remaining completely unbounded in ladder length.
That is compatible with the owner's requested number-free strategy.

## 5. Exact remaining gap

The positive LDU theorem does not prove OP.  Under transposition the two
interfaces `U,V` exchange, but they are not objectwise transposes.  The
source-boundary identity must therefore be obtained by an aggregate transport
of the crossed-wall terms in (3.3), retaining the actual maps

```text
t(Y) -> Y -> q(Y)                                      (5.1)
```

or their Iyama radical-layer representatives.  Forgetting (5.1) and keeping
only its support or ordinary closure target was already refuted on inward
`A_3`.

The next exact discriminator is to express Scheuer's restriction
unit/counit on the poset-space category as the two maps in (5.1), then test
whether the finite mesh ladder turns the crossed-wall part of (3.3) into the
dual crossed-wall part with the required one-coordinate weight shift.  This
is a map-level question of uniformly bounded local rank, not a classification
by `|ind A|`.

Correctness status:

- the adjoint-shadow, factor-category, LDU, inverse-block, and translation-
  incidence statements are `proved/agent`;
- the Ringel--Vossieck factor/poset equivalence and dimension-six bound are
  `proved/literature` in the stated representation-directed scope;
- the literal interface-transpose failures are exploratory fixed-control
  checks only and are not promoted to a computational claim here;
- the crossed-wall aggregate transport and OP remain open.

## Proposed ledger changes

1. Refine the source-deletion route by recording the simultaneous positive
   LDU decomposition into `H_B`, the full hammock Hom matrix, and the largest
   old-submodule/old-quotient interfaces.
2. Record that the internal cut incidences pair under `K e_X=K^T e_(tau X)`;
   the exact unmatched datum is translations crossing the cut and the two
   end walls.
3. Add the Ringel--Vossieck uniform mark bound `[X:S_i]<=6` as the reason the
   framed transport has bounded local width without bounding its length.
4. Keep the map-level crossed-wall transport open; do not replace it by
   literal `U=V^T`, ordinary closure fibers, or a hammock-object permutation.
