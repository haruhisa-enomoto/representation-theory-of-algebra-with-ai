Date: 2026-07-12 00:10 JST
Agent: codex
Type: proof

# Boundary colons are reversed top-Tor tests, but colon alternation and transpose-minor laws fail

## Outcome

Work with right `A`-modules and the corrected campaign convention

```text
Gamma = End_A(G)^op.
```

Let `e` be the sum of the coordinates belonging to projective `A`-modules
and `f` the sum belonging to injective `A`-modules.  Put

```text
J_e=Gamma e Gamma,       J_f=Gamma f Gamma,
I_C=Gamma e_C Gamma,     B_C=Gamma/I_C.
```

There are exact, context-dependent ideal tests for the two closure systems:

```text
L_e(I)={x in Gamma : J_e x subset I},
R_f(I)={x in Gamma : x J_f subset I}.                    (0.1)
```

Over the algebraically closed scope of the checked Li--Zhang socle theorem,

```text
C in L_Q(A)  <=> L_e(I_C)=I_C,
C in L_S(A)  <=> R_f(I_C)=I_C.                           (0.2)
```

The primitive-idempotent supports of the two colons are, over any field,
exactly the native closures:

```text
supp_idem L_e(I_C)=cl_Q(C),
supp_idem R_f(I_C)=cl_S(C).                              (0.3)
```

The defect quotients in (0.2) have a homological description.  The two
boundary quotients are pure grade-two modules, and projective duality turns
their Hom defects into top Tor:

```text
L_e(I_C)/I_C  = Hom_(Gamma^op)(Gamma/J_e, B_C)
               = Tor_2^Gamma(E_Q,B_C),

R_f(I_C)/I_C  = Hom_Gamma(Gamma/J_f,B_C)
               = Tor_2^Gamma(B_C,E_S),                  (0.4)
```

where

```text
E_Q=Ext^2_(Gamma^op)(Gamma/J_e,Gamma),
E_S=Ext^2_Gamma(Gamma/J_f,Gamma)
```

with the evident left/right structures.  Thus dominant dimension supplies
the grade-two boundary and the AR pairing of its simple labels, but the two
tests place the coordinate quotient on opposite sides of a noncommutative
Tor product.

This does **not** yield an aggregate equality.  Three exact obstructions are
now available.

1. The colon operations satisfy an absorption law.  If `L_e(I)=I`, then

   ```text
   R_f L_e R_f(I)=R_f(I).                                (0.5)
   ```

   Hence alternating the two context-dependent colons cannot refine the
   first cross-colon of a Q-state.  Worse, every Q-state containing all
   injectives has `R_f(I_C)=Gamma`; the proper faithful core and the full
   state already collide in A2, A3, and D4.
2. A targeted exact `GF(2)` mesh calculation gives the same **zero** counts
   on A2/A3/D4, as known, but unequal full Tor/annihilator-nullity
   distributions already on the A3 fork and very strongly on D4.  Thus A2
   is a false positive for a transpose-nullity theorem.  Grade-two duality
   does not furnish a Cauchy--Binet, ordinary matroid-dual, or equal-nullity
   distribution from which the common zero count follows.
3. In the non-Auslander radical-square-zero fork, the grade-two boundary is
   rectangular: one forbidden right simple versus two forbidden left
   simples.  Its annihilator distributions have zero counts `12` and `10`.
   This is the precise sense in which dominant dimension is load-bearing:
   it is needed even to square and pair the boundary labels.  The Auslander
   controls show that squaring them is still not enough.

No proof or counterexample to OP or weak OP is claimed.  The remaining
assertion that the two zero loci in (0.4) have equal cardinality is exactly
weak OP, so the Tor formulation is an interface, not a reduction.

## 1. The boundary-colon dictionary

For two two-sided ideals `I,J` of a ring, write

```text
(I :_l J)={x:Jx subset I},       (I :_r J)={x:xJ subset I}.
```

These are again two-sided ideals.  Formula (0.1) is

```text
L_e(I)=(I :_l J_e),              R_f(I)=(I :_r J_f).
```

### Proposition 1.1 (idempotent support is native closure)

For every coordinate subset `C`, (0.3) holds.

### Proof on the Q side

The corner convention is

```text
e_X Gamma e_Y = Hom_A(X,Y).                              (1.1)
```

For an indecomposable `Y`,

```text
e_Y in L_e(I_C)  <=>  J_e e_Y subset I_C.               (1.2)
```

The left side of the inclusion contains, in particular, every map

```text
P -> Y
```

from an indecomposable projective, while the corresponding block of `I_C`
is the subspace of maps which factor through `add C`.  If every map from the
projective generator `A` to `Y` factors through `add C`, the evaluation map
from copies of `A` onto `Y` factors through copies of `C`, so
`Y in Fac(add C)`.  Conversely, an epimorphism from copies of `C` to `Y`
allows every map from a projective to lift through it.  Composing on the
left shows that all of `J_e e_Y` lies in `I_C`.  This proves

```text
e_Y in L_e(I_C) <=> Y in Fac(add C).
```

It uses the full evaluation from arbitrary finite direct sums, not a
single-source quotient test.

### Dual proof

Similarly,

```text
e_Y in R_f(I_C)  <=>  e_Y J_f subset I_C               (1.3)
```

means that every map from `Y` to the injective cogenerator factors through
`add C`.  The joint evaluation into copies of the injective cogenerator is
monic, so this is equivalent to an embedding of `Y` into copies of `C`.
Injectivity gives the converse factorization.  Hence (1.3) is equivalent to
`Y in Sub(add C)`, proving (0.3).

### Proposition 1.2 (fixed colons are the two closure systems)

Assume the algebraically closed field scope of the coordinate-socle
criterion in
`2026-07-11-2328-auslander-socle-criterion-literature-audit.md`.  Then
(0.2) holds.

### Proof

A left-module map

```text
Gamma/J_e -> B_C
```

is determined by the image `b` of `1`, and it is well-defined exactly when
`J_e b=0` in `B_C`.  Therefore

```text
Hom_(Gamma^op)(Gamma/J_e,B_C)=L_e(I_C)/I_C.             (1.4)
```

The left socle of `B_C` is supported on the projective-`A` vertices exactly
when (1.4) vanishes.  Li--Zhang's criterion, with the corrected handedness,
says that this is equivalent to `_Gamma I_C` being projective, hence to
`C in L_Q(A)`.  The right-module calculation gives

```text
Hom_Gamma(Gamma/J_f,B_C)=R_f(I_C)/I_C,                 (1.5)
```

and the right socle criterion gives the S statement.  QED.

The full-colon assertion in (0.2) is stronger than merely saying that no new
primitive idempotent occurs.  A nonzero radical ideal need not contain an
idempotent; the Auslander socle theorem is what rules out that hidden
remainder on a closed coordinate state.

## 2. Grade two converts the two Hom defects into reversed Tor

The following elementary lemma isolates the exact homological content.

### Lemma 2.1 (top-Tor evaluation)

Let `R` be an artin algebra of global dimension at most two.  Let `U_R` be a
finite module such that

```text
Hom_R(U,R)=0=Ext^1_R(U,R),
```

and put `E=Ext^2_R(U,R)`, a left `R`-module.  For every `R`-bimodule `B`,
viewed as a right module in the first variable, there is a natural
isomorphism

```text
Hom_R(U,B) = Tor_2^R(B,E).                              (2.1)
```

### Proof

Choose a finite projective resolution

```text
0 -> P_2 -> P_1 -> P_0 -> U -> 0.
```

Dualizing with `(-)^*=Hom_R(-,R)` and using the two displayed vanishings
gives a projective resolution of the left module `E`:

```text
0 -> P_0^* -> P_1^* -> P_2^* -> E -> 0.                (2.2)
```

For a finite projective `P_i`, evaluation gives

```text
Hom_R(P_i,B)=B tensor_R P_i^*.
```

The kernel at the left end of the complex obtained from (2.2) by tensoring
with `B` is simultaneously `Hom_R(U,B)` and `Tor_2^R(B,E)`.  QED.

Apply the lemma to

```text
U_S=(Gamma/J_f)_Gamma.
```

Its simple factors are indexed by the noninjective indecomposable
`A`-modules.  For an Auslander algebra these are exactly the right grade-two
simple labels.  The strong-grade condition and a composition series give
the two vanishings in Lemma 2.1, so (1.5) becomes the second line of (0.4).

Apply the opposite-ring version to the left module

```text
U_Q={}_Gamma(Gamma/J_e).
```

Its factors are the nonprojective labels, and one obtains the first line of
(0.4).  Iyama's `Ext^2` duality pairs the grade-two simple labels through AR
translation.  It does not commute the two tensor factors in (0.4).  Ordinary
Tor over a noncommutative algebra has no cyclic symmetry which would turn

```text
Tor_2(E_Q,B_C)       into       Tor_2(B_C,E_S).         (2.3)
```

The quotient-mesh theorem in
`2026-07-11-2339-quotient-auslander-mesh-socles.md` gives the object-level
reason: grade duality pairs the possible labels but does not preserve the
coordinate factorization ideal `[C]` which determines their occurrence.

## 3. A general colon-absorption theorem

The nonlinear colon operations themselves have an exact no-go.

### Theorem 3.1 (cross-colon absorption)

Let `J,K` be idempotent two-sided ideals of an arbitrary ring and define

```text
L(I)=(I :_l J),       R(I)=(I :_r K).
```

Then `L` and `R` are extensive, monotone, idempotent maps on the ideal
lattice.  Moreover,

```text
L(I)=I  =>  R L R(I)=R(I),
R(I)=I  =>  L R L(I)=L(I).                              (3.1)
```

### Proof

Idempotence follows from `J^2=J` and `K^2=K`.  For example,

```text
x in L(L(I))
 <=> Jx subset L(I)
 <=> J(Jx)=Jx subset I
 <=> x in L(I).
```

Assume `L(I)=I`.  If `x in RLR(I)`, then

```text
xK subset L(R(I)).                                      (3.2)
```

Thus, for every `y in xK`,

```text
Jy subset R(I),       hence       JyK subset I.
```

Since `K^2=K`, this says `JxK subset I`.  Every `y in xK` therefore lies in
`L(I)=I`; hence `xK subset I` and `x in R(I)`.  The reverse inclusion follows
from extensivity:

```text
xK subset I subset L(R(I)).
```

This proves `RLR(I)=R(I)`.  The other implication is opposite.  QED.

Take `J=J_e`, `K=J_f`.  A Q-state is `L`-fixed by (0.2), so every alternating
colon word which starts from its coordinate ideal and ends on the S/right
side stabilizes after the first `R_f`.  Retaining the full noncoordinate
colon, rather than only its primitive-idempotent support, does not repair
this specific route.

There is an even cheaper collision.  If `J_f subset I`, then

```text
R_f(I)=Gamma,                                           (3.3)
```

because `xJ_f subset J_f subset I` for every `x`.  Let

```text
C_0=Fac(add(inj A))
```

be the minimal faithful Q-core.  It is Q-closed and contains every
injective, so `J_f subset I_(C_0)`.  Whenever `C_0` is proper, (3.3) makes
the proper state `C_0` and the full state collide **as full ideals**, not
merely after coordinate support.

- In hereditary A2, with `a=S_1`, `b=S_2`, and `x` the arrow module,
  `C_0={a,x}` is proper.  Both it and `{a,b,x}` have cross-colon `Gamma`.
- In the hereditary A3 fork, the core `{S_1,S_3,M[1,3]}` is proper.
- In the D4 source star, the certified faithful Q-core has size `4` inside
  `12` indecomposables.

Thus A2 already kills the proposed map, while A3 and D4 show that the
collision is the generic faithful-boundary behavior rather than an A2
accident.  The idempotent support of the first cross-colon is simply
`cl_S(C)` by (0.3), agreeing with the independent native-shadow collapse in
`2026-07-11-2247-auslander-handedness-and-gc-cone-obstruction.md`.

For comparison, ordinary annihilator supports add nothing new.  From (1.1),

```text
supp_idem rAnn(I_C)={Y:Hom_A(Y,C)=0}={}^{perp}C,
supp_idem lAnn(I_C)={Y:Hom_A(C,Y)=0}=C^{perp}.          (3.4)
```

These are exactly the Hom-orthogonal shadows already tested in the corrected
transpose package; their native coordinate projections collapse on the
mandatory battery.

## 4. The nullity-distribution obstruction

The fixed verifier

```text
experiments/op-invariance/auslander_boundary_colon_probe.py
```

constructs the hereditary Auslander mesh algebra from QPA's AR data over
`GF(2)`, independently checks its dimension against the total Hom dimension,
and computes, for all coordinate subsets,

```text
d_Q(C)=dim L_e(I_C)/I_C,
d_S(C)=dim R_f(I_C)/I_C.                                (4.1)
```

The paired certificate and report are

```text
data/op-invariance/auslander_boundary_colon_probe.json
results/op-invariance/auslander_boundary_colon_probe.md.
```

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/auslander_boundary_colon_probe.py
```

The zero counts and full distributions are:

| case | `#{d_Q=0}` | `#{d_S=0}` | Q distribution | S distribution |
|---|---:|---:|---|---|
| A2 | 6 | 6 | `{0:6,1:2}` | `{0:6,1:2}` |
| A3 fork | 24 | 24 | `{0:24,1:18,2:16,3:4,5:2}` | `{0:24,1:16,2:12,3:8,5:4}` |
| D4 source | 192 | 192 | see certificate | see certificate |

For D4, even the first positive nullity differs (`360` versus `392`), and
the complete distributions in the certificate differ at most positive
nullities.  The independently checked mesh-algebra dimensions are `5,15,56`.

The matching zero counts in this table are known OP controls.  They are not
an inferred theorem and are not extrapolated.  What the table refutes is the
stronger automatic mechanism:

```text
multiset_C d_Q(C) = multiset_C d_S(C).                  (4.2)
```

In particular, the two defect complexes are not obtained from one another
by transposing the same coordinate-restricted linear map, and their
nullity-generating polynomials are not equal.  A2 is a false positive for
both assertions.

A direct complementary-minor interpretation also fails at first contact.
In A2 the Q-state `{b}` is safe, while its coordinate complement `{a,x}` is
not S-safe.  The A3 mesh note already proves that no coordinate permutation,
with or without complementation, identifies the two closure systems.  Thus
ordinary matroid duality on the coordinate ground set is not the missing
aggregate theorem.

This does not rule out a subtler signed conservation law which mixes
different coordinate subsets and sees only nullity zero.  But such a law
cannot follow from equality of the ordinary nullity distributions, because
those distributions are explicitly unequal.

## 5. Why dominant dimension is load-bearing, but insufficient

Return to the non-Auslander witness

```text
Delta=k(0->1->2, 1->3)/(all length-two paths).
```

Its global dimension is two and its dominant dimension is zero.  A path-basis
calculation gives the right simple projective dimensions

```text
pd S_0=2,       pd S_1=1,       pd S_2=pd S_3=0,
```

whereas on the left the grade-two labels are `S_2,S_3`; the left low-pd
labels are `S_0,S_1`.  Thus there is one forbidden right label and two
forbidden left labels.

Let the fixed right boundary ideal be generated by vertices `{1,2,3}` and
the fixed left boundary by `{0,1}`.  For `B_C=Delta/Delta e_C Delta`, direct
multiplication in the seven-element path basis gives

```text
right-annihilator distribution: {0:12,1:4},
left-annihilator distribution:  {0:10,1:4,2:2}.         (5.1)
```

Indeed, on the right the sole obstruction is

```text
1 in C and 0 notin C,
```

which exposes the class of `e_0`.  On the left, every omitted sink among
`2,3` contributes one annihilator direction when `1 in C`; one omitted sink
gives dimension one and two omitted sinks give dimension two.  These are
exactly the projective-coordinate rules

```text
right: 1 in C => 0 in C,
left:  1 in C => {2,3} subset C,                        (5.2)
```

and hence the unequal zero counts `12` and `10`.

For a genuine Auslander algebra, the grade-two simple duality pairs the
nonprojective and noninjective boundaries, so this `1 versus 2` rectangle
cannot occur.  That is the precise contribution of dominant dimension to
the present route.  The A3 and D4 distributions in Section 4 show the limit:
after the boundary has become square and its labels have been paired, the
coordinate quotient still enters the two top-Tor tests in opposite orders,
and the positive nullities do not match.

The unique fixed-base Auslander completion of `Delta` adds the missing
coordinates and compensates its defect, as proved in
`2026-07-11-2324-fixed-base-auslander-completion-compensation.md`.  Nothing
in (5.1) upgrades that local compensation to a general zero-nullity theorem.

## 6. Route verdict and adversarial audit

The route yields three substantive exact statements:

1. native Q/S closure is the primitive-idempotent support of two boundary
   colons, and closure is equivalent to fixedness of the full colon;
2. the colon defects are reversed-order top-Tor groups (0.4);
3. context-dependent colon alternation satisfies the absorption theorem
   (3.1), while ordinary annihilator supports reduce to the already-dead
   Hom orthogonals.

It does not prove weak OP.  The statement

```text
#{C:Tor_2(E_Q,B_C)=0}=#{C:Tor_2(B_C,E_S)=0}            (6.1)
```

is exactly `#L_Q(A)=#L_S(A)` by (0.2)--(0.4).  Calling (6.1) a remaining
Tor lemma would therefore be target-equivalent unless it receives an
independent proof.

The mandatory controls separate the layers cleanly.

- A2 kills cross-colon injection and complement/minor duality, but falsely
  suggests equal full nullity distributions.
- A3 kills the nullity-distribution theorem by the first branching mesh.
- D4 gives the large mandatory stress test and the faithful-core collision.
- The defective non-Auslander fork shows exactly what is lost without
  dominant dimension: even the grade-two boundary label sets have unequal
  sizes, and the zero counts differ.

All native closure uses arbitrary direct sums through the evaluation and
joint-evaluation arguments.  The coordinate-ideal sides follow the corrected
`Gamma=End(G)^op` convention.  The recorded computation is limited to the
three stated `GF(2)` hereditary controls and is paired with exact artifacts.
No field-independent conclusion is inferred from it.

## Proposed ledger changes

- Add as `proved/agent` structural lemmas: the boundary-colon dictionary
  (0.2)--(0.3), the top-Tor evaluation (0.4), and the cross-colon absorption
  theorem (3.1).
- Record as a blocked standard homological route: A3 and D4 have unequal
  full Q/S boundary-annihilator nullity distributions despite matching zero
  counts; thus simple grade duality does not lift to an ordinary transpose,
  Cauchy--Binet, or nullity-distribution theorem.  State the exact `GF(2)`
  scope and cite the paired probe artifacts.
- Record the faithful-core collision for the full context-dependent
  cross-colon map and the reduction of ordinary annihilator supports to Hom
  orthogonals.
- Keep weak OP open.  The zero-nullity equality (6.1) is target-equivalent;
  a surviving route needs an independently constructed zero-only
  conservation law mixing coordinate subsets.
