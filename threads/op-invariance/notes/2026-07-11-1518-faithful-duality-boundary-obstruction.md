Date: 2026-07-11 15:18 JST
Agent: codex
Type: proof

# Faithful duality wave: boundary deletion normal form and the exact obstruction to a direct Ringel lift

## Scope and audit stance

This is the FAITHFUL-DUALITY route of the approved full OP campaign.  I used
right modules throughout.  I independently rederived every module-theoretic
identity used below.  The only imported inputs are:

- Ringel's actual theorem: the duality
  `eta: L(A)/P(A) -> L(A^op)/P(A^op)`, its strongly exact-complex
  construction, and the resulting equality of the numbers of torsionless and
  cotorsionless indecomposables.  Exact local source: C. M. Ringel,
  *The torsionless modules of an artin algebra*,
  `references/items/papers/ringel-torsionless-modules/source/torsionless.txt`,
  lines 14--26, 47--55, 70--91, 203--258.
- The standard stable--costable AR equivalence.  Exact local source: O. Iyama,
  *Rejective subcategories of artin algebras and orders*,
  `references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`,
  lines 1374--1383.  The factor/submodule-closed versus right/left rejective
  statement is at lines 519--538.

The existing `proved/agent` hypergraph lemmas were used only as diagnostics;
the proofs here do not depend on them.  In particular, the trace and
joint-kernel criteria are reproved below in their all-subsets form.

## 1. Full faithful strata as two marked deletion polynomials in one algebra

Let `G = direct sum(ind A)`, `Gamma = End_A(G)^op`.  Write `e_x` for the
primitive idempotent belonging to `x`, and let `i,p` be the sums belonging to
the injectives and projectives of `A`.  Put

```text
B = Gamma/Gamma i Gamma.
```

Thus `e_x B e_y` is `Hom_A(x,y)` modulo maps factoring through injectives.
Let `p` also denote its image in `B`.  Define

```text
X_p = { y : p B e_y != 0 }.
```

This is exactly `X_Q = ind A - K_Q`.  More generally, for `U subset X_p`,
put `e_U = sum_(u in U)e_u` and `J_U = B e_U B`.  Then

```text
y in Fac(I + add U)    <=>    p B e_y = p B e_U B e_y
                           <=> p(B/J_U)e_y = 0.       (1)
```

Here `I` is an additive injective generator.  Proof: the right-hand subspace
is spanned by maps `A -> u -> y`, modulo maps through injectives.  If it is all
of `pBe_y`, every map from the projective generator `A` to `y` factors through
`I + add U`; their images generate `y`.  Conversely, an epimorphism from a
finite sum of objects in `I + add U` onto `y` lifts every map `A -> y`, since
`A` is projective.  This proves (1), including generation by direct sums.

Since every object of `K_Q = Fac(I)` contributes no trace beyond `I`, (1)
gives the all-coefficients formula

```text
q^(-m) F_Q(A;q)
 = sum q^|U|,
```

where the sum is over precisely those `U subset X_p` satisfying

```text
p(B/J_U)e_y != 0 for every y in X_p - U.             (Q-del)
```

Now put `B_S = Gamma/Gamma p Gamma`.  For `V subset X_S`, the dual argument
gives

```text
y in Sub(P + add V)    <=>
e_y B_S i = e_y B_S e_V B_S i.                       (2)
```

Indeed, equality says that every map from `y` into the injective cogenerator
factors, modulo a map through projectives, through `V`; hence the joint kernel
of maps from `y` to `P + add V` is zero.  Conversely, after embedding `y` in a
finite sum of `P + add V`, injectivity extends every map `y -> I`, proving the
equality.  This is the canonical joint-kernel test, not a single-module test.

The AR equivalence

```text
tau: mod A/[proj] -> mod A/[inj]
```

identifies `B_S` with `B`.  All S-outsiders are nonprojective, so `tau` is
defined on them.  Let

```text
t = sum e_(tau I),
```

over the nonprojective injectives `I`, and set

```text
X_t = { z : e_z B t != 0 } = tau(X_S).
```

Transporting (2) gives

```text
q^(-m) F_S(A;q)
 = sum q^|V|,
```

over the `V subset X_t` satisfying

```text
e_z(B/J_V)t != 0 for every z in X_t - V.              (S-del)
```

Ringel's theorem supplies `|X_p|=|X_t|` (equivalently the common core size
`m`).  The full faithful identity asks for equality of the two fixed-point
polynomials (Q-del) and (S-del), not merely equality of their ground-set
sizes.  This is the precise full-resolution boundary-algebra normal form.

### A genuine sufficient criterion

If `B` has an anti-automorphism (more generally a coordinate-preserving
anti-equivalence) `sigma` which permutes primitive idempotents and satisfies
`sigma(p)=t`, then `sigma` sends (Q-del) term by term to (S-del).  Hence the
full faithful identity holds for `A`.  This criterion is substantially
stronger than what Ringel supplies and is not a general mechanism: on
hereditary `D4`, the certified singleton-closure signatures are
`{1 x 7, 5}` on the row side and `{1 x 7, 4}` on the column side.  A
coordinate anti-equivalence would preserve these signatures.  Thus it fails
already in the hereditary control even though the two full profiles agree.
The certificate is
`data/faithful-coefficient/faithful_defect_hypergraph.json` (case
`D4_hereditary`); no new computation is asserted here.

## 2. Trace-rigidity: plain Hom duality cannot mutate a coordinate ideal

The obstruction can be stated without representation theory.

**Lemma (dual trace rigidity).**  Let `R` be an artin algebra and `I` an
idempotent two-sided ideal which is finitely generated projective as a right
`R`-module.  Put

```text
I^vee = Hom_R(I_R,R_R),
```

a projective left module.  Then its trace in the left regular module is the
*same two-sided ideal*:

```text
Tr_(I^vee)({}_R R) = I.                               (3)
```

**Proof.**  Since `I_R` is finitely generated projective, evaluation is an
isomorphism `I -> Hom_R({}_R I^vee,{}_R R)`.  Hence every map
`I^vee -> R` is evaluation `delta_x(f)=f(x)` at an `x in I`.  Write
`x=sum a_j b_j` with `a_j,b_j in I`, using `I=I^2`.  Right-linearity gives
`f(x)=sum f(a_j)b_j in I`; hence the trace is contained in `I`.  Conversely,
if `ι:I -> R` is the inclusion, then `delta_x(ι)=x`, so every `x in I` lies in
the trace.  This proves (3).  ∎

**Corollary (no coordinate mutation by plain duality).**  If an idempotent
ideal `J` is isomorphic to `I^vee` as a left module, then `J=I` as a
two-sided ideal: an idempotent ideal is its own trace, and trace is invariant
under module isomorphism.  In particular, if `I` is not left-projective,
`I^vee` is not isomorphic to *any* left-projective coordinate ideal.

Apply this to the Auslander-algebra ideal

```text
I_C = Gamma e_C Gamma.
```

The rejective correspondence says that `C` is quotient-closed exactly when
`I_C` is right-projective, and submodule-closed exactly when `I_C` is
left-projective.  This correspondence can also be checked directly: under
`add G = proj Gamma`, the trace of `add C` in the projective generator is
`Gamma e_C Gamma`; the trace inclusion is a monic right approximation exactly
when that ideal is projective, and dually.

Consequently, `Hom_Gamma(I_C,Gamma)` is certainly left-projective as a
*module*, but its trace is still `I_C`.  It cannot be a different coordinate
ideal, and it can be a coordinate left-projective ideal only at the same
coordinate, necessarily in the bi-closed situation.  This is an exact
algebraic reason that the naive Hom-dual lift cannot send general members of
`L_Q` to members of `L_S`.

There is an even sharper categorical formulation.  Every `I_C` in question
is projective, so it is zero in Ringel's quotient category
`L(Gamma)/P(Gamma)`.  Thus `eta` itself cannot distinguish any two closed
sets at the Auslander-algebra level.  The separate duality on projectives is
plain `Hom(-,Gamma)`, to which (3) applies.  To retain the coordinate one must
instead remember the embedded presentation

```text
0 -> I_C -> Gamma -> B_C -> 0.
```

Dualizing it introduces `Ext^1_Gamma(B_C,Gamma)`, exactly the defect studied
in `2026-07-10-ringel-lift.md`; its joint distribution is already refuted as
op-invariant.  Hence the defect cannot be retained as a grading either.

## 3. What survives, and the exact remaining gap

The useful output is the marked-boundary formulation (Q-del)/(S-del): it
locates all higher faithful coefficients inside one costable Auslander
algebra and shows precisely what Ringel proves there (equality of the two
support sizes).  The direct categorical upgrades are now exhausted:

1. `eta` forgets every coordinate ideal because those ideals are projective;
2. plain `Hom` duality cannot move a coordinate ideal by dual trace rigidity;
3. a coordinate anti-duality would solve the problem termwise, but is
   refuted already by hereditary `D4`;
4. retaining the presentation produces the non-invariant Ext defect.

Thus any continuation of this route needs a genuinely non-coordinate,
signed or mutation-compositional identity between the row-deletion and
column-deletion fixed-point polynomials.  Merely asserting equality of those
two polynomials is exactly the full faithful identity and therefore
target-strength, not a reduction.  I do not claim FL1 or OP here.

The literature search found the exact rejective and strongly-exact inputs
above, but no published left/right deletion-polynomial theorem for these
marked stable Auslander boundary algebras.

## Audit addendum: exact D4 witness conventions

The anti-duality obstruction uses exactly the `D4_hereditary` certificate over
`GF(2)`, with **right modules**, for the path algebra of

```text
0 -> 1,  0 -> 2,  0 -> 3
```

and no relations.  It has `n=12`, common faithful-core size `m=4`, and eight
outsiders on each side (core/outsider sizes `4/8`).  The certified JSON field
is exactly `cone_size_multiset`: the Q singleton-cone multiset is
`[1,1,1,1,1,1,1,5]`, while the native same-algebra S singleton-cone multiset
is `[1,1,1,1,1,1,1,4]`.  Exact local locators:

- conventions and command:
  `results/faithful-coefficient/faithful_defect_hypergraph.md`, lines 3--15;
- summary and the recorded cone mismatch:
  the same file, lines 19--43;
- quiver, scope, and Q multiset:
  `data/faithful-coefficient/faithful_defect_hypergraph.json`, lines 857--950;
- S scope and multiset: the same JSON, lines 1206--1265;
- explicit comparison flag: the same JSON, lines 2154--2162.

Thus the mismatch is a marked-coordinate obstruction in the precise campaign
conventions; no algebraic-closure or field-independence claim is being made
from this computation.

## Proposed ledger changes

- Add a `proved/agent` structural lemma (without promoting it as OP
  resolution): the all-coefficients faithful boundary-deletion formulas
  (Q-del)/(S-del), with both sides inside `B=Gamma/Gamma i Gamma` after AR
  transport.
- Add the dual trace-rigidity lemma and its corollary to the Ringel-route
  audit: `eta` kills the projective coordinate ideals, while plain Hom
  duality cannot mutate their trace to another coordinate ideal.
- Record as a blocked route, not progress toward completion: a
  coordinate-preserving row/column anti-duality is ruled out by the existing
  hereditary `D4` singleton-signature certificate; retaining the Hom defect
  is already refuted by `2026-07-10-ringel-lift.md`.
- The exact open gap remains a non-coordinate aggregate identity for the two
  deletion fixed-point polynomials; this is equivalent-strength unless an
  independent mechanism is supplied.
