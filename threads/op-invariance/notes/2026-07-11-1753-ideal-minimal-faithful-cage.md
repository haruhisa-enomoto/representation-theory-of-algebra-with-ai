Date: 2026-07-11 17:53 JST
Agent: codex
Type: proof

# Ideal-minimal OP failure: the faithful socle-bridge cage

## Outcome

Fix an algebraically closed field `k`, and suppose that OP fails for some
split basic representation-finite `k`-algebra.  Choose a counterexample `A`
of minimum `k`-dimension.  This is a well-founded minimality for quotient
induction: every proper quotient has strictly smaller dimension and remains
split basic and representation-finite.

The resulting reduction is stronger than simply saying "look at faithful
classes."

1. `A` is connected, nonsemisimple, and non-self-injective.  Every proper
   quotient satisfies OP, every nonfaithful annihilator cell already matches,
   and the entire discrepancy lies in the faithful cell.
2. If `J=rad A` and

   ```text
   Sigma(A)={a in A : Ja=aJ=0},
   ```

   then every minimal nonzero two-sided ideal is a one-dimensional square-zero
   component `e_i Sigma(A) e_j`.  More importantly, finite representation type
   forces

   ```text
   dim_k e_i Sigma(A) e_j <= 1                         (0.1)
   ```

   for every pair `(i,j)`.  The proof is a genuine representation-finiteness
   contradiction: two independent socle elements give a projective line of
   pairwise nonisomorphic quotients of `e_i A`.
3. A minimal ideal `I=k omega=e_i I e_j` is seen on a right module `X` by the
   canonical socle bridge

   ```text
   beta_I(X): top_i X -> soc_j X,  x bar |-> x omega.  (0.2)
   ```

   A class is faithful exactly when it collectively sees every one of these
   finitely many bridges.  This gives exact inclusion-exclusion over sums of
   minimal ideals, but using OP for the nonempty quotients reduces it back to
   the faithful identity.  It is therefore an exact localization, not an
   induction proof.
4. At a source, writing `A=B[M]`, the two-sided socle is

   ```text
   Sigma(A) = [ 0  soc_B M                       ] .   (0.3)
              [ 0  Sigma(B) intersect ann_r(M)  ]
   ```

   Thus `soc_B M` is squarefree.  Every simple `L` in `soc_B M` gives a
   minimal ideal `I_L` and a proper quotient

   ```text
   A/I_L = B[M/L],                                    (0.4)
   ```

   which must satisfy OP.  Combined with the source-boundary theorem, a
   source of `A` has both squarefree top of length at most three and squarefree
   socle, is attached to a nonsemisimple `B`, and is not an easy split-simple
   peel.  There is a dual statement at a sink.
5. Exact checks on A2, the outward A3 fork, D4, the lollipop, crossing, and
   bowtie controls support the bridge formulas but rule out scalar
   minimal-ideal peeling.  For a single one-dimensional minimal ideal, the
   full/quotient closed-set ratios are `5/3`, `21/16`, and `21/16` in the last
   three controls.  Hence even a case-dependent factor
   `R_A(q)=f(q)R_{A/I}(q)` with `f in Z[q]` need not exist.

No proof of OP is claimed.  The surviving hypothetical counterexample is an
ideal-minimal faithful core with multiplicity-free two-sided socle, and every
extremal vertex is simultaneously source/sink-hard and socle-bridge-hard.

## 1. Dimension-minimal quotient reduction

Choose `A` of minimum `dim_k A` among split basic representation-finite OP
counterexamples over `k`.  If `0 != K ideal A`, then `A/K` is split basic,
representation-finite, and has smaller dimension.  Therefore

```text
R_Q(A/K;q)=R_S(A/K;q) for every 0 != K ideal A.        (1.1)
```

The localization theorem says that the annihilator-`K` cell in `A` is the
faithful cell of `A/K`.  All quotients of `A/K` are again proper quotients of
`A`; hence localization applied inside `A/K` shows that its faithful Q and S
cells agree.  Consequently all nonzero-annihilator cells of `A` agree, and

```text
R_Q(A;q)-R_S(A;q)=F_Q(A;q)-F_S(A;q) != 0.              (1.2)
```

Here `F_Q,F_S` denote the faithful strata.  In particular, the Q classes in
the discrepancy all contain every indecomposable injective, and the S classes
all contain every indecomposable projective.

The algebra `A` is connected.  Indeed, both profiles multiply under direct
products.  If `A=A_1 x ... x A_t` with `t>1`, then every factor is a smaller
proper quotient and satisfies OP, forcing OP for their product.

It is nonsemisimple, since semisimple algebras have the Boolean profile
`(1+q)^r` on both sides.  It is also not self-injective: for a self-injective
algebra the two faithful cells are both the singleton full category, of weight
`q^n`, while all proper-quotient cells match by (1.1).  That would contradict
(1.2).

These conclusions use dimension-minimality, not a non-well-founded condition
such as being minimal among ideals inside one fixed algebra.

## 2. Minimal ideals and a finite-type socle contradiction

The next lemma is initially field-independent.

### Lemma 2.1 (shape of a minimal ideal)

Let `A` be connected, nonsemisimple, split basic and finite-dimensional, and
let `I` be a minimal nonzero two-sided ideal.  Then there are unique primitive
idempotents `e_i,e_j` such that

```text
I=e_i I e_j,   dim_k I=1,   JI=IJ=0,   I subset J,
I^2=0.                                                (2.1)
```

### Proof

The product `JI` is a two-sided ideal contained in `I`, so it is zero or `I`.
If it were `I`, then `J^m I=I` for every `m`, contradicting nilpotence of `J`.
Thus `JI=0`; symmetrically `IJ=0`.

The `A`-bimodule structure of `I` therefore factors through

```text
(A/J) tensor_k (A/J)^op = k^r tensor_k k^r.
```

Minimality makes `I` simple over this split semisimple algebra.  Its simple
bimodules are the one-dimensional `(i,j)` coordinate bimodules, proving the
first three assertions.

If `I` were not contained in `J`, then `I intersect J=0`, while the image of
`I` in `A/J` would be a one-dimensional ideal.  Necessarily `i=j`, and a
nonzero generator of `I` can be rescaled to an idempotent `f`.  Since `J`
annihilates `I` on both sides and `A/J` is commutative, `f` is central.  This
splits off a block, contrary to connectedness, unless `A=k`; the latter is
excluded by nonsemisimplicity.  Hence `I subset J`, and then
`I^2 subset JI=0`.  This proves (2.1).  ∎

For an arbitrary split field, a fixed component `e_i Sigma(A)e_j` can still
contain many different one-dimensional minimal ideals.  Finite representation
type over an infinite field rules this out.

### Lemma 2.2 (multiplicity-free two-sided socle)

Let `k` be infinite and let `A` satisfy the hypotheses of Lemma 2.1.  If `A`
is representation-finite, then

```text
dim_k e_i Sigma(A)e_j <= 1 for all i,j.                (2.2)
```

Thus over an algebraically closed field the nonzero spaces
`e_i Sigma(A)e_j` are exactly the finitely many minimal two-sided ideals.

### Proof

Suppose `W=e_i Sigma(A)e_j` has dimension at least two.  Every line
`L subset W` is a two-sided ideal: the radical acts by zero, while the two
semisimple coordinate factors act by scalars.  By Lemma 2.1, `W subset J`, so
for the indecomposable projective `P_i=e_i A` the quotient `P_i/L` still has
simple top `S_i` and is indecomposable.

If `P_i/L` and `P_i/L'` are isomorphic, the isomorphism lifts through their
projective covers to an automorphism `g` of `P_i` carrying `L` to `L'`.
Every endomorphism of `P_i` is left multiplication by an element of
`e_i A e_i`.  On `W` this element acts as its scalar residue modulo `J`, since
`JW=0`.  Hence `g` fixes every line in `W`, so `L=L'`.

The projective space of lines in `W` is infinite.  We have therefore produced
infinitely many pairwise nonisomorphic indecomposable modules `P_i/L`, a
contradiction.  ∎

This projective-line argument is the genuine representation-finite
contradiction in the ideal-minimal route.  It is also the point at which the
algebraic-closure/infinite-field hypothesis is load-bearing.  Over a finite
split field, the bridge formulation below remains valid with an injectivity
condition on each possibly higher-dimensional socle component, but (2.2) does
not follow from this argument.

## 3. Socle bridges and exact minimal-ideal localization

First retain a split basic representation-finite algebra (so every class of
indecomposable representatives below is finite) and put

```text
Sigma_ij=e_i Sigma(A)e_j.
```

For a right module `X`, multiplication by `omega in Sigma_ij` kills `XJ` and
has image annihilated by `J`.  It therefore induces

```text
beta_omega(X):
top_i X = Xe_i/(XJ)e_i  ->  soc_j X={x in Xe_j:xJ=0},
x bar |-> x omega.                                    (3.1)
```

For a class `C`, collect these maps into

```text
rho_C,ij : Sigma_ij ->
            direct-sum_(X in C) Hom_k(top_i X,soc_j X). (3.2)
```

Every nonzero two-sided ideal contains a minimal ideal.  It follows that

```text
ann C=0  <=>  rho_C,ij is injective for every i,j.     (3.3)
```

Indeed, the kernel of all module actions on `Sigma_ij` is exactly
`ann(C) intersect Sigma_ij`; a nonzero annihilator contains a minimal ideal
inside one such intersection.  Under Lemma 2.2 every nonzero `Sigma_ij` is
one-dimensional.  If its generator is `omega_t` and
`I_t=k omega_t`, (3.3) becomes the concrete hit condition

```text
C faithful <=> for every t there is X in C with
                 beta_(I_t)(X) != 0.                  (3.4)
```

Now list the minimal ideals as `I_1,...,I_r` and, for
`S subset {1,...,r}`, put `I_S=sum_(t in S) I_t`.  Weighted
inclusion-exclusion on the events `I_t subset ann C` gives the exact formulas

```text
F_Q(A;q)=sum_S (-1)^|S| R_Q(A/I_S;q),
F_S(A;q)=sum_S (-1)^|S| R_S(A/I_S;q).                 (3.5)
```

For the dimension-minimal `A`, every nonempty `I_S` is a proper nonzero ideal,
so its two profiles match.  Subtracting the two equations in (3.5) leaves
exactly (1.2).  Thus (3.5) is useful for calculations and for locating the
obstruction, but it does not prove that the empty-set terms match.  Treating it
as an induction would be the theorem-strength-lemma circularity forbidden by
the campaign checklist.

There is also an exact one-ideal boundary statement.  Define

```text
H_Q^I(A;q)=sum q^|C| over C in L_Q(A) with I not subset ann C,
H_S^I(A;q)=sum q^|C| over C in L_S(A) with I not subset ann C.
```

The complementary classes inflate uniquely from `A/I`, hence

```text
R_Q(A)=R_Q(A/I)+H_Q^I(A),
R_S(A)=R_S(A/I)+H_S^I(A).                             (3.6)
```

For every minimal ideal of a dimension-minimal counterexample,

```text
R_Q(A)-R_S(A)=H_Q^I(A)-H_S^I(A).                      (3.7)
```

Together, (1.2), (3.4), and (3.7) say that the same nonzero discrepancy is
simultaneously supported on every minimal-ideal boundary and, after the other
annihilator cells cancel, on their faithful intersection.

## 4. Source/sink refinement

Suppose the ordinary quiver of the dimension-minimal `A` has a source `*`.
Write it in the right-module convention as

```text
A=B[M]=[ k  M ].                                      (4.1)
       [ 0  B ]
```

Connectedness makes `M != 0`, and

```text
rad A=[ 0      M   ].                                 (4.2)
      [ 0   rad B ]
```

Take `z=[lambda,m;0,b]`.  Multiplying it on both sides by all elements of
(4.2) first forces `lambda=0`, then `m rad B=0`,
`(rad B)b=b(rad B)=0`, and `Mb=0`.  This proves the socle decomposition (0.3),
where

```text
ann_r(M)={b in B:Mb=0}.                               (4.3)
```

Consequently the source-supported minimal ideals are precisely

```text
I_L=[ 0 L ],   L a simple submodule of soc_B M,        (4.4)
    [ 0 0 ]
```

and the old supported ones are the minimal ideals `K` of `B` satisfying
`MK=0`.  Lemma 2.2 says in particular that `soc_B M` is squarefree.  The
corresponding quotients are

```text
A/I_L = B[M/L],
A/I_K = (B/K)[M]  when MK=0.                          (4.5)
```

Here `M` in the second line is naturally a `B/K`-module.  Every algebra in
(4.5) is a proper quotient of `A`, so it satisfies OP.

For an `A`-module in triple form

```text
Z=(V,X,phi),   phi:V tensor_k M -> X,
```

the source bridge is completely explicit:

```text
Z I_L = phi(V tensor L).                              (4.6)
```

Old modules `(0,X,0)` and the source simple `s=(k,0,0)` kill every `I_L`.
Thus every faithful closed class must, for each simple
`L subset soc_B M`, contain a genuinely mixed object on which (4.6) is
nonzero.  On the S side the forced projective `P_*=(k,M,id)` sees all these
channels; on the Q side the forced injective cogenerator sees them
collectively.  Formula (4.6) is a concrete description of the faithful
constraint, not by itself a matching of the two boundary fibers.

The quotient `B` obtained by deleting `*` is also a proper quotient and hence
satisfies OP.  We may therefore combine the preceding facts with the exact
source-boundary theorem from
`2026-07-11-1726-source-sink-peeling-cage.md`.  Any source of `A` must satisfy
all of the following:

1. `B` is nonsemisimple and OP-positive, while the mixed source-boundary
   identity `qF_Q(A,B;q)=(1+q)F_S(A,B;q)` fails.
2. `M` is not split simple injective, and the mixed subspace category does not
   collapse to `{S_*,P_*}`.
3. `top_B M` is squarefree of length `1`, `2`, or `3`.
4. `soc_B M` is squarefree, by the new socle argument above.
5. For every `B`-brick `X`, `dim Hom_B(M,X)<=1`, and no four pairwise
   Hom-orthogonal bricks receive nonzero maps from `M`.
6. Every simple-socle truncation `B[M/L]` satisfies OP, as do the quotients by
   all old minimal ideals killed by `M`.

At a sink the dual statement holds.  If the right coextension module is `N`,
then it has squarefree socle of length at most three from the earlier cage and
squarefree top from the new two-sided-socle argument.  A simple top channel
`N ->> S` gives `N'=ker(N ->> S)`, and the quotient algebra is the coextension
by `N'`; every such quotient satisfies OP.  Hence an acyclic dimension-minimal
counterexample, if one exists, is hard at both extremal ends in both senses.

## 5. Mandatory control battery

### 5.1 A2, outward A3, and center-source D4

Put `[m]=1+q+...+q^(m-1)`.  In a hereditary source star, the arrows themselves
are all the minimal ideals.  Killing a subset disconnects the corresponding
leaves, so (3.5) and the hereditary Poincare profiles give:

```text
A2:
F = [2][3]-[2]^2
  = q^2(q+1).

outward A3 fork:
F = [2][3][4]-2[2]^2[3]+[2]^3
  = q^3(q+1)^3.

center-source D4:
F = [2][4]^2[6]-3[2]^2[3][4]+3[2]^3[3]-[2]^4
  = q^4(q+1)^3(q^5+q^4+3q^3+3q^2+4q+1).             (5.1)
```

These are the common faithful Q/S profiles.  The three stars realize source
top lengths `1,2,3`, exactly the finite boundary range.  They also show that
minimal-ideal inclusion-exclusion is nontrivial even in the hereditary
controls; it is compatible with OP but not a termwise bijection claim.

### 5.2 Lollipop, crossing, and bowtie

The new paired artifacts

```text
experiments/op-invariance/minimal_ideal_peel_probe.py
data/op-invariance/minimal_ideal_peel_probe.json
results/op-invariance/minimal_ideal_peel_probe.md
```

perform exact QPA/Horn-profile calculations over `GF(2)`, with right modules,
left-to-right path words, all Hom-image spans for Fac, and the independent
joint-kernel criterion for Sub.  The fixed command is

```text
bash tools/uv-run python experiments/op-invariance/minimal_ideal_peel_probe.py
```

The two displayed minimal ideals in each algebra and the exact outputs are:

| algebra | minimal ideals | full / one-ideal totals | faithful profile |
|---|---|---:|---|
| lollipop | `k*x^2`, `k*a` | `20 / 12` | `q^4(q+1)(q^2+q+1)` |
| crossing | `k*(a c)`, `k*(b d)` | `504 / 384` | `q^7(q+1)^2(q^2+1)(q^2+q+1)` |
| bowtie | `k*(a1 a3)`, `k*(a2 a4)` | `126 / 96` | `q^7(q^2+1)(q^2+q+1)` |

The script computes all four Boolean-family members `A/I_S` (including
`S=empty`).  Q and S profiles agree in every case, and inclusion-exclusion
gives faithful totals `6`, `24`, and `6`, respectively.

On the other hand, the ratios of total closed sets after peeling the first
ideal are

```text
20/12=5/3,   504/384=21/16,   126/96=21/16.           (5.2)
```

If even a case-specific identity `R_A(q)=f(q)R_(A/I)(q)` held with
`f in Z[q]`, evaluation at `q=1` would make the corresponding ratio an
integer.  Thus (5.2) is a finite obstruction to scalar minimal-ideal peeling,
already among OP-positive algebras.  What survives is the nonuniform boundary
decomposition (3.6) and the multi-ideal inclusion-exclusion (3.5).

## 6. Route verdict

Dimension is a valid quotient-minimal measure and produces a sharp conditional
theorem: a smallest counterexample is connected, non-self-injective, faithful,
and invisible in every proper quotient.  Its two-sided socle is
multiplicity-free, so its obstruction must simultaneously use every
one-dimensional top-to-socle bridge.  At a source or sink this combines with
the earlier subspace-category cage and forces both extremal layers to be
squarefree, with the exposed top/socle truncations already OP-positive.

The new projective-line proof eliminates the only apparent continuous freedom
inside a socle bimodule.  It does not eliminate the finite combinatorial
freedom of how different bridges are covered by closed sets.  Exact
inclusion-exclusion over proper quotients cancels all nonempty terms and leaves
the original faithful discrepancy, while the lollipop/crossing/bowtie battery
shows that no scalar factor repairs this.  A continuation needs a genuinely
nonuniform comparison of the bridge-cover boundary fibers; asserting their
equality without such a mechanism would simply restate OP.

## Proposed ledger changes

1. Record the dimension-minimal counterexample reduction as `proved/agent`:
   every proper quotient is OP, the discrepancy is faithful, and the algebra
   is connected, nonsemisimple, and non-self-injective.
2. Record Lemmas 2.1--2.2 and the bridge criterion (3.1)--(3.4) as
   `proved/agent`, with the infinite/algebraically-closed field scope on
   multiplicity-freeness explicit.
3. Record the source refinement (0.3)--(0.4): `soc_B M` is squarefree, its
   simple channels are minimal ideals, and every `B[M/L]` is OP in a
   dimension-minimal counterexample; record the dual sink statement.
4. Record (3.5)--(3.7) as exact minimal-ideal localization, with an explicit
   equivalent-strength/circularity warning.
5. Record the lollipop/crossing/bowtie run as `verified-computationally` in the
   exact `GF(2)` scope and the nonintegral ratios as a refutation of scalar
   minimal-ideal peeling.
