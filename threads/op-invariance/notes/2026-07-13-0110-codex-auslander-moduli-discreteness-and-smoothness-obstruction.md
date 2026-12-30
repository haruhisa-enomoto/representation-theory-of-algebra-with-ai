Date: 2026-07-13 01:10 JST
Agent: codex
Type: proof

# Auslander coordinate moduli are discrete, and smoothness/perfectness do not detect the two OP loci

## Outcome

Let `A` be representation-finite over an algebraically closed field, let

```text
G = direct sum_(X in ind A) X,
Gamma = End_A(G)^op,
I_C = Gamma e_C Gamma,
B_C = Gamma/I_C.
```

This note tests whether the two OP families can be realized as fixed-point,
smooth, perfect, or virtual smooth loci in a common natural moduli space of
Auslander-algebra quotients.

There is a canonical geometric packaging, but it is zero-dimensional in the
strongest possible sense.  The Boolean scheme of coordinate idempotents is a
disjoint union of `2^n` reduced points.  In every flat family of `Gamma`
quotients, the ranks at the primitive idempotents are locally constant, and
those ranks recover `C`.  Hence two distinct coordinate quotients cannot be
joined in a connected flat family.  The same obstruction persists for
perfect derived families by constancy of their vertexwise `K_0` classes.

More sharply, the standard smooth-locus interpretation is false uniformly.
For every nonprojective indecomposable `X`, put

```text
C_X = ind A - {X}.
```

Then `B_(C_X)` is the simple Auslander module at `X`, and it is a unique
smooth isolated point of the natural left Quot scheme (and of the
dimension-vector-`e_X` representation scheme), while `C_X` is not
quotient-closed.  Dually, every noninjective `X` gives a unique smooth point
which is not in the S locus.  Thus neither ordinary smoothness nor rigidity
detects one-sided projectivity.  On hereditary `A2` the offending simple is
even exceptional (`Ext^1` and `Ext^2` against itself vanish), so the usual
derived representation-moduli smoothness does not repair the failure.

Ordinary perfectness is still coarser: `gl.dim Gamma <= 2`, so every
coordinate quotient is perfect on both sides.  The amplitude-one refinement
is exactly the original left/right `Ext^2(-,Gamma)` test.

One can express `R_Q` and `R_S` as virtual Euler characteristics of exterior
algebras of the two `Ext^2` defect bundles on the Boolean scheme.  However,
`K_0` of that scheme is the direct sum of one copy of `Z` for every subset.
Equality before forgetting coordinates would be the false pointwise
refinement; equality after pushing forward only by `|C|` is precisely OP.
There are no moving orbits or localization edges inside coordinate quotient
moduli which could force the required cancellation.

This is a precise obstruction to the natural ideal-scheme,
quiver-Grassmannian, smooth-locus, perfect-locus, and virtual-localization
versions of the Auslander route.  It does not rule out a geometry whose
moving objects are deliberately noncoordinate; such a route must provide a
new aggregate cancellation when those moving objects return to the Boolean
fixed points.

## 1. The Boolean coordinate scheme and flat-support rigidity

Choose primitive idempotents `(e_X)_(X in ind A)` of `Gamma`.  Put

```text
R_bool = k[z_X : X in ind A]/(z_X^2-z_X),
Z_bool = Spec R_bool.
```

This is finite etale over `k` and canonically has one reduced point for every
subset `C`.  In `Gamma tensor R_bool`, the element

```text
epsilon = sum_X z_X e_X
```

is idempotent.  Its universal coordinate ideal and quotient are

```text
I_bool = (Gamma tensor R_bool) epsilon (Gamma tensor R_bool),
B_bool = (Gamma tensor R_bool)/I_bool.
```

The fiber at `C` is exactly `(I_C,B_C)`.  Thus there really is a canonical
coordinate moduli object, not merely a set.  But it has no geometry joining
different states.

### Proposition 1.1 (flat-support rigidity)

Let `T` be connected and let `B` be a `T`-flat family of finite-dimensional
right `Gamma`-modules.  If two fibers of `B` are coordinate quotients
`B_C` and `B_D`, then `C=D`.  The same holds for left modules and for flat
families of quotient algebras or two-sided ideals.

#### Proof

For each primitive idempotent `e_X`, the summand `B e_X` is the image of an
idempotent `O_T`-linear endomorphism of `B`.  It is therefore a finitely
presented flat direct summand, hence locally free, and its rank is locally
constant.  Since `T` is connected, this rank is constant.

For a coordinate quotient,

```text
B_C e_X = 0  if and only if  X is in C.                (1.1)
```

The reverse implication in (1.1) is clear.  For the forward implication,
if `X` is not in `C` but `e_X` belonged to `Gamma e_C Gamma`, the identity
of the indecomposable projective at `X` would factor through a sum of the
other indecomposable projectives.  It would then be a summand of that sum,
contrary to Krull--Schmidt.  The zero-rank set of the fiber therefore
recovers `C`.  Constancy of all ranks gives `C=D`.  The left-handed and
bimodule forms are identical.  QED.

The derived version is just as rigid.  In a connected perfect family, the
Euler rank of each vertex summand `P e_X` is locally constant.  At a
coordinate quotient concentrated in degree zero these Euler ranks are the
ordinary dimension vector, whose zero set is `C` by (1.1).  Consequently two
different coordinate quotients cannot be endpoints of a connected perfect
family either.

There is an equivalent idempotent formulation.  Reduction modulo
`rad Gamma` sends a family of idempotents to an idempotent in
`k^(ind A) tensor O_T`.  Its coordinate functions are idempotents in
`O_T`, hence define open-and-closed subsets of `T`; on connected `T` the
semisimple support is constant.

### Corollary 1.2 (no internal localization graph)

No one-dimensional torus orbit in a flat Quot, ideal, or quotient-algebra
moduli space can have two different coordinate quotients in its closure.
In particular, the Boolean points may be embedded artificially as the torus
fixed points of a connected variety such as `(P^1)^n`, but the universal
coordinate idempotent/quotient cannot extend along the connecting orbits.
Any such extension necessarily leaves coordinate quotient moduli.

This does not prohibit a useful noncoordinate compactification.  It shows
that its moving part, and the cancellation it creates, would be genuinely
new data rather than a formal consequence of the coordinate ideal scheme.

## 2. Smooth isolated points which fail one-sided projectivity

The following gives a uniform obstruction, not just an accidental small
example.

### Lemma 2.1 (the Auslander quiver has no loops)

There is no irreducible endomorphism of an indecomposable finite-length
`A`-module `X`.

#### Proof

Let `f:X -> X` be a nonzero nonisomorphism.  It factors as

```text
X ->> im(f) -> X.
```

The image has strictly smaller length than `X`.  Neither arrow splits: a
split epimorphism or split monomorphism would make the nonzero proper image a
direct summand of the indecomposable `X`.  Thus `f` has a factorization in
which neither factor splits, so it is not irreducible.  QED.

Hence the Gabriel quiver of `Gamma`, whose arrows are irreducible maps in
`add G` up to the harmless opposite convention, has no loop.

### Proposition 2.2 (smoothness does not detect Q or S)

For `X in ind A`, set `C_X=ind A-{X}`.

1. `C_X` is quotient-closed if and only if `X` is projective.
2. `C_X` is submodule-closed if and only if `X` is injective.
3. `B_(C_X)` is the simple `Gamma`-module at the vertex `X` (on either
   handed side).
4. This simple is the unique reduced smooth point of the representation
   scheme of dimension vector `e_X`.  It is also the unique reduced smooth
   point of the corresponding left and right Quot schemes of the regular
   module, equivalently of the kernel quiver-Grassmannians.

Consequently a nonprojective `X` gives a smooth coordinate point outside Q,
and a noninjective `X` gives a smooth coordinate point outside S.

#### Proof

If `X` is projective and is a quotient of an object of `add C_X`, the
epimorphism splits.  Krull--Schmidt would then make `X` a summand of an
object having no `X` summand, a contradiction.  Thus `C_X` is
quotient-closed.  If `X` is nonprojective, its projective cover is a sum of
indecomposable projectives, none isomorphic to `X`, and hence belongs to
`add C_X`; it surjects onto `X`.  Thus `C_X` is not quotient-closed.  This
proves (1), and (2) is dual.

Only `e_X` survives in `B_(C_X)`.  Every radical endomorphism of `X` factors
through its proper image, which decomposes into indecomposables different
from `X`, so it belongs to the ideal generated by `e_(C_X)`.  Therefore

```text
B_(C_X) = End_A(X)/rad End_A(X) = k,                  (2.1)
```

at the single vertex `X`; this is the corresponding simple module.

Because the Gabriel quiver has no loop at `X`, a representation with vector
space `k` at `X` and zero at every other vertex has no arrow parameters.
The representation scheme of dimension vector `e_X` is therefore
`Spec k`.

For completeness, the Quot tangent calculation gives the same
scheme-theoretic conclusion.  The kernel of the regular-module quotient to
the simple `S_X` is

```text
(sum_(Y != X) P_Y) direct-sum rad(P_X).
```

There are no maps `P_Y -> S_X` for `Y != X`, and
`Hom(rad(P_X),S_X)=0` because the multiplicity of `S_X` in
`top rad(P_X)` is the number of loops at `X`.  The standard Quot tangent
space `Hom(kernel,S_X)` is zero.  The quotient has a unique set-theoretic
point, and a finite-type local scheme with zero Zariski tangent space is the
reduced point.  The left-handed argument is identical.  QED.

The conceptual mismatch is now visible.  Smoothness of a module or Quot
point tests self-deformations, such as `Ext^1(B_C,B_C)` and the obstruction
groups with coefficient `B_C`.  Projectivity of `I_C` asks for vanishing
against every coefficient module; for an Auslander algebra it is detected
by the very different group `Ext^2(B_C,Gamma)` on the relevant side.

### The hereditary A2 derived-smooth counterexample

Use the notation of
`2026-07-11-1533-grade-defect-a2-obstruction.md`:

```text
Gamma = k(1 -> 3 -> 2)/(the length-two path),
0 -> P_2 -> P_3 -> P_1 -> T_1 -> 0.
```

The coordinate state `C={M_2,M_3}` has `B_C=T_1` and is not
quotient-closed.  Applying `Hom(-,T_1)` to the displayed resolution gives

```text
Ext^1_Gamma(T_1,T_1)=0,
Ext^2_Gamma(T_1,T_1)=0,                               (2.2)
```

because `Hom(P_2,T_1)=Hom(P_3,T_1)=0`.  Nevertheless

```text
Ext^2_Gamma(T_1,Gamma)=L_2 != 0.                      (2.3)
```

Thus `T_1` is exceptional and is smooth even in the usual derived
representation-moduli sense, while the Q projectivity test fails.  Derived
smoothness is not the missing refinement of Proposition 2.2.

## 3. Perfectness and the exact virtual-Euler packaging

Since `Gamma` is an Auslander algebra,

```text
gl.dim Gamma <= 2
```

on both sides.  Every finite-dimensional `Gamma`-module, in particular every
`B_C`, is therefore perfect.  The ordinary perfect locus contains all
`2^n` coordinate points.

The nontrivial refinement is projective amplitude at most one.  With the
handedness written explicitly, put

```text
D_Q(C) = Ext^2 in Gamma-mod of (_Gamma B_C, _Gamma Gamma),
D_S(C) = Ext^2 in mod-Gamma of ((B_C)_Gamma, Gamma_Gamma).
```

The coordinate projectivity criterion and the minimal-resolution lemma give

```text
C in L_Q(A)  iff D_Q(C)=0,
C in L_S(A)  iff D_S(C)=0.                            (3.1)
```

Thus amplitude-one perfectness is not an independently self-dual perfect
locus; it is exactly the original pair of one-sided predicates.

There is nevertheless a clean virtual formula.  On the finite etale Boolean
scheme, let `D_Q,D_S` denote the vector bundles whose fibers are the defect
spaces above.  (Ranks may differ on different open-and-closed points.)  For
a finite-dimensional vector space `V`,

```text
virtual-dim lambda_(-1)(V^*)
 = sum_j (-1)^j dim exterior^j(V^*)
 = (1-1)^(dim V),                                     (3.2)
```

which is one for `V=0` and zero otherwise.  Consequently

```text
R_Q(A;q) = sum_C q^|C| vdim lambda_(-1)(D_Q(C)^*),
R_S(A;q) = sum_C q^|C| vdim lambda_(-1)(D_S(C)^*).    (3.3)
```

This is the natural derived/Koszul virtual-localization version of the
signed `Ext^2` expansion.  It is exact, but it explains why the standard
geometry does not prove OP:

```text
K_0(Z_bool) = direct-sum_(C subset ind A) Z.           (3.4)
```

An equality of the two virtual classes in (3.4) would assert the false
pointwise statement `C in L_Q iff C in L_S`.  Pushing (3.4) forward while
remembering only `|C|` turns equality into exactly the coefficient-by-
coefficient OP assertion.  Since Proposition 1.1 supplies no connected
families or moving localization weights between different points, the
pushforward equality is not forced by this moduli space.

The full derived duality does carry the amplitude-one complex to a two-term
perfect complex on the opposite side, but it need not carry it back to a
coordinate quotient.  The hereditary `A2` noncoordinate transpose and
Serre calculations in
`2026-07-11-2203-transpose-coordinate-shadow-obstruction.md` and
`2026-07-11-1515-coordinate-serre-obstruction.md` are the minimal exact
controls.  Thus enlarging to all perfect complexes restores duality only by
leaving the Boolean coordinate locus.

## 4. Mandatory A2/A3/D4/lollipop controls

The smooth-point theorem and the failure of a pointwise virtual-class
identity can be checked without a new enumeration.  For A3, D4, and the
lollipop, the projective/injective markers are the exact stored mesh data in

```text
data/op-invariance/ladder_law_full_verification_v1.json
```

under `mesh_data.A3_fork`, `mesh_data.D4_star`, and
`mesh_data.lollipop_dual`.  Indices in the table are their zero-based knitting
indices.  The lollipop entry is the opposite orientation of the same `x^3`
lollipop control; Propositions 1.1 and 2.2 are handedness-symmetric.

| control | `n` | nonprojective `X` | smooth isolated `B_(C_X)` but Q? | projective noninjective `Y` | `C_Y`: Q/S |
|---|---:|---|---|---|---|
| hereditary A2 | 3 | `M_1=S_1` | no | `M_2=S_2` | yes/no |
| hereditary A3 fork | 6 | mesh `3` | no | mesh `0` | yes/no |
| hereditary D4 source star | 12 | mesh `4` | no | mesh `0` | yes/no |
| `x^3` lollipop | 7 | mesh `2` | no | mesh `0` | yes/no |

For A2, the first row is (2.2)--(2.3); for the second entry,
`C_Y={M_1,M_3}` is quotient-closed but not submodule-closed because `M_3`
has submodule `M_2`.  In the three mesh rows the stored markers say exactly

```text
proj(X)=false,
proj(Y)=true, inj(Y)=false.
```

Proposition 2.2 then gives every verdict in the last two columns.  In
particular the two virtual defect classes in (3.3) already differ at the same
Boolean point `C_Y` on every required control.  The common rank polynomial
can only arise after aggregate cancellation across disconnected points.

These checks are deliberately orthogonal to the earlier flag obstruction.
The flag data already rule out coordinate Ringel maps on A3, D4, and the
lollipop.  The present obstruction occurs even before one asks for a map: the
natural smooth and perfect loci themselves are the wrong loci, and the
coordinate moduli have no moving geometry.

## 5. Route verdict

The standard Auslander-derived possibilities separate cleanly.

1. **Ideal/Quot/quiver-Grassmannian moduli.**  Coordinate support is locally
   constant in every flat family, so distinct states occupy disconnected
   components.  Smoothness is too weak by Proposition 2.2.
2. **Representation or derived smooth loci.**  The A2 simple `T_1` is an
   exceptional smooth point but fails Q.
3. **Perfect loci.**  Every coordinate quotient is perfect because
   `gl.dim Gamma<=2`; amplitude at most one is just (3.1).
4. **Two-term duality.**  It is canonical only after leaving the coordinate
   locus, already on A2.
5. **Virtual localization.**  Formula (3.3) is exact, but on the discrete
   Boolean base its rank-pushforward equality is OP itself.

A viable geometric continuation must therefore use a noncoordinate moving
space whose boundary fixed points are the coordinate subsets and must prove a
genuine cancellation among those boundary points.  In particular it must
explain both (i) what replaces the absent flat paths between coordinate
quotients and (ii) why its rank pushforward is forced independently of OP.
The signed Eulerian/decorated-mesh activity program is of this different
kind; ordinary Auslander ideal geometry does not by itself add the missing
mechanism.

No proof or counterexample to OP or weak OP is claimed.

## Proposed ledger changes

- Add a `proved/agent` route obstruction: distinct coordinate Auslander
  quotients cannot occur in one connected flat family; the coordinate
  Boolean scheme is a disjoint union of reduced points, and perfect derived
  families retain the same vertexwise `K_0` obstruction.
- Add Proposition 2.2: for every nonprojective (respectively noninjective)
  indecomposable `X`, the corank-one coordinate quotient at `X` is a unique
  smooth isolated Quot/representation point while the Q (respectively S)
  predicate fails.
- Record the stronger A2 derived-smooth witness: the non-Q coordinate simple
  `T_1` has `Ext^1(T_1,T_1)=Ext^2(T_1,T_1)=0` but
  `Ext^2(T_1,Gamma)!=0`.
- Record (3.3) as the exact virtual-Euler packaging, with the warning that
  equality after rank pushforward is precisely OP and is not supplied by the
  disconnected moduli geometry.
- Keep OP and weak OP open.

## Tangent--obstruction addendum: the exact coefficient mismatch

The standard Quot deformation theory and the one-sided projectivity test can
be compared without any smoothness shorthand.

### Proposition 6.1 (Quot self-obstructions versus universal obstructions)

Let `R` be a finite-dimensional algebra, let `I` be a two-sided ideal, and
put `B=R/I`.  Regard

```text
q: R_R ->> B_R
```

as a point of the right-module Quot scheme.  Then

```text
T_q Quot = Hom_R(I,B) = Ext^1_R(B,B),                 (6.1)
Obs_q Quot lies in Ext^1_R(I,B) = Ext^2_R(B,B).       (6.2)
```

If `gl.dim R<=2`, then

```text
I_R is projective
  iff Ext^1_R(I,N)=0 for every N
  iff Ext^2_R(B,N)=0 for every N
  iff Ext^2_R(B,R)=0.                                 (6.3)
```

Thus the natural Quot scheme tests the coefficient module `B`, whereas
one-sided coordinate projectivity is the universal-coefficient obstruction
vanishing in (6.3).  The left-module formulas are identical.

#### Proof

The standard deformation complex of a module quotient has tangent
`Hom_R(I,B)` and primary obstruction space `Ext^1_R(I,B)`.  Apply
`Hom_R(-,B)` to

```text
0 -> I -> R -> B -> 0.
```

Every map `R -> B` kills `I`: under `Hom_R(R,B)=B`, the map determined by
`b` sends `i` to `bi=0`.  Hence `Hom_R(B,B) -> Hom_R(R,B)` is an isomorphism.
Since `R_R` is projective, the long exact sequence gives precisely (6.1) and
(6.2).

The first equivalence in (6.3) is the usual lifting characterization of a
projective module.  Applying `Hom_R(-,N)` to the same coordinate sequence
gives `Ext^1_R(I,N)=Ext^2_R(B,N)`.  The final equivalence follows from the
minimal projective resolution argument for an algebra of global dimension at
most two: `Ext^2_R(B,R)=0` forces the second projective differential to split,
and minimality then forces the degree-two projective to vanish.  QED.

For the A2 point `B=T_1`, equations (2.2)--(2.3) now say exactly

```text
T_q Quot = 0,
Obs_q Quot = 0,
but Ext^1_Gamma(I,Gamma)=Ext^2_Gamma(T_1,Gamma)=L_2 != 0.
```

So the counterexample is smooth and unobstructed for the full standard Quot
deformation complex; its failure is not caused by a hidden nonreduced point.
The missing condition is universal lifting of the kernel, not deformation of
the quotient against itself.

## Proposed ledger changes (addendum)

- Include Proposition 6.1 with the smoothness obstruction: standard Quot
  tangent/obstruction groups are `Ext^1(B,B),Ext^2(B,B)`, while the Q/S tests
  are universal-coefficient vanishing, equivalently `Ext^2(B,Gamma)=0` on
  the relevant side.  The A2 point has both standard groups zero and the
  Auslander-coefficient obstruction nonzero.

## Projective-kernel moduli addendum: a positive interpretation and its fixed-locus failure

There is a precise positive moduli statement if one keeps the kernel rather
than asking smoothness to detect it.

### Proposition 7.1 (Q and S as coordinate points of projective-kernel loci)

Fix a left dimension vector `d`.  Let

```text
Gr_d(_Gamma Gamma)
```

be the quiver-Grassmannian of left submodules of the left regular module, and
let `Id_d(Gamma)` be its closed subscheme of submodules stable under right
multiplication by `Gamma`, i.e. two-sided ideals.  There is an open subscheme

```text
Id_d^(l-proj)(Gamma) = {I : _Gamma I is projective}.  (7.1)
```

As `d` varies, the Q states are exactly the coordinate points `I_C` in the
open loci (7.1).  Dually, the S states are exactly the coordinate points of
the right-projective open loci in the right regular quiver-Grassmannians.

Every Q coordinate point is smooth in the ambient left-module Quot scheme,
and every S coordinate point is smooth in the ambient right-module Quot
scheme.  The converses fail, already by the A2 point of Proposition 6.1.

#### Proof

Right stability of the universal left submodule is a system of closed linear
incidence conditions, so `Id_d(Gamma)` is closed.  In a flat family of
finite-dimensional modules, projectivity is open: it is equivalent to the
simultaneous vanishing of `Ext^1(I,S_j)` for the finitely many simple modules
`S_j`, and these are cohomologies of finite complexes of vector bundles with
upper-semicontinuous fiber dimensions.  This proves (7.1).

The rejective-coordinate criterion is exactly

```text
C in L_Q(A) iff _Gamma I_C is projective,
C in L_S(A) iff (I_C)_Gamma is projective,
```

which identifies the stated coordinate points.  If `I` is projective, the
ambient Quot obstruction group `Ext^1_Gamma(I,Gamma/I)` vanishes, so the Quot
point is smooth.  Proposition 6.1 gives a smooth non-Q point and proves
strictness.  QED.

Thus one-sided projectivity does have a natural moduli interpretation.  It is
an open **projective-kernel** locus, not the full smooth locus.

### Proposition 7.2 (the natural torus fixes every two-sided ideal)

Let the diagonal torus of units

```text
T = {sum_X t_X e_X : t_X in k^*}
```

act on the left regular quiver-Grassmannian by right multiplication.  Every
two-sided ideal is fixed by this action.  More generally, the full unit group
`Gamma^*` fixes every two-sided ideal as a point.

#### Proof

For a two-sided ideal `I` and a unit `u`, right stability gives `Iu subset I`.
Applying the same statement to `u^(-1)` gives equality `Iu=I`.  QED.

Consequently equivariant localization on the ideal scheme does not isolate
coordinate ideals: its entire ideal scheme is fixed.  This is stronger than
the possibility of a few accidental extra fixed points.

### Exact A2 fixed-locus check

For

```text
Gamma = k(1 -a-> 3 -b-> 2)/(ab),
```

the arrow spans

```text
k a,   k b,   k a direct-sum k b
```

are noncoordinate two-sided ideals.  They contain no primitive idempotent,
so none equals `Gamma e_C Gamma` except the impossible zero case.  Moreover,

```text
Gamma a = k a isomorphic to Gamma e_1,
b Gamma = k b isomorphic to e_2 Gamma.                (7.2)
```

Thus `ka` is a noncoordinate left-projective ideal and `kb` is a
noncoordinate right-projective ideal.  Both are fixed by Proposition 7.2.
Already on A2, localization on the projective-kernel locus would therefore
count extra fixed ideals on both handed sides.

This leaves an exact geometric dichotomy.

1. On the full ideal/quiver-Grassmannian, projective kernels form the correct
   open locus and there is nontrivial ambient geometry, but every ideal is a
   fixed point and noncoordinate projective ideals occur already on A2.
2. Restricting to idempotent-generated coordinate ideals removes the extra
   points, but Proposition 1.1 reduces the moduli to the disconnected Boolean
   scheme, where rank-pushforward equality is OP itself.

Any geometric OP proof must bridge these two spaces by a new cancellation or
compactification; neither standard fixed-point localization nor standard
smoothness supplies that bridge.

## Proposed ledger changes (projective-kernel addendum)

- Record Proposition 7.1 as the precise moduli interpretation: Q and S are
  the coordinate points of the left/right projective-kernel open loci in the
  corresponding ideal quiver-Grassmannians; projective points are smooth,
  but smoothness is not a converse.
- Record Proposition 7.2 and the A2 witness (7.2): the natural right-unit
  action fixes every two-sided ideal, and A2 already has noncoordinate
  left-/right-projective fixed ideals `ka` and `kb`.

## Bimodule deformation-space clarification

The two-sided ideal scheme itself is the submodule/Quot scheme for the
regular `Gamma`-bimodule, equivalently for the `Gamma^e`-module `Gamma`.
At `I subset Gamma`, with `B=Gamma/I`, its standard deformation spaces are

```text
T_I Id(Gamma) = Hom_(Gamma^e)(I,B),
Obs_I Id(Gamma) lies in Ext^1_(Gamma^e)(I,B).          (8.1)
```

These bimodule groups are again different from the one-sided universal
groups in (6.3).  In particular, smoothness of the two-sided ideal scheme is
not a reformulation of left or right projectivity.  Proposition 7.2 is
scheme-theoretic, not merely set-theoretic: for every family of two-sided
ideals `I_T` and every constant unit `u`, right stability gives
`I_T u=I_T`.  Hence the unit-group action is the identity on the ideal
functor, including all tangent and nilpotent directions; equivariant
localization supplies no moving weights even at the level of (8.1).

## Proposed ledger changes (bimodule clarification)

- If the ideal-scheme obstruction is recorded, include (8.1) and distinguish
  its `Gamma^e` tangent/obstruction theory from the one-sided
  universal-coefficient projectivity test (6.3).
