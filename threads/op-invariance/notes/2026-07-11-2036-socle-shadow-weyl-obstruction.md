Date: 2026-07-11 20:36 JST
Agent: codex
Type: counterexample

# The socle-shadow functor and the obstruction to a Weyl model from `H_soc`

## 0. Outcome

Let `A` be a basic finite-dimensional algebra, put `J=rad A`, `S=A/J`, and

```text
Omega={z in J:Jz=0=zJ},
H=H_soc(A)=[S Omega; 0 S].
```

There is a canonical quotient-oriented functor

```text
Sh_A: mod A -> mod H,
Sh_A(X)=(X/XJ, X Omega, multiplication).                 (0.1)
```

It is the strongest functorial root shadow supplied by `H_soc` alone:

1. `Sh_A` is additive and preserves epimorphisms.
2. Its essential image on objects is exactly the epimorphism locus

   ```text
   Epi(H)={(V,W,phi):phi:V tensor_S Omega ->> W}.        (0.2)
   ```

3. For every minimal edge ideal `U subset Omega`,

   ```text
   XU != 0  iff  Sh_A(X)U != 0.                         (0.3)
   ```

4. Consequently every quotient-closed state has a canonical hereditary
   shadow

   ```text
   Theta_Q(C)=ind Fac_H(add{Sh_A(X):X in C}) in L_Q(H), (0.4)
   ```

   and (0.4) preserves all labelled edge-hit bits simultaneously.  Applying
   (0.4) over `A^op` and dualizing gives the corresponding map on
   submodule-closed states.

Because `H` is hereditary Dynkin for representation-finite `A`, decomposing
`Sh_A(X)` gives a canonical multiset of positive roots, and ORT turns (0.4)
into a Weyl-group coordinate after choosing its Coxeter word.

This positive statement is also the precise obstruction.  The functor forgets
all multiplication between the top and the final two-sided socle.  It is not
injective on indecomposables or boundary states, and it does not preserve the
rank `|C|`.  There are two sharp same-`H_soc` pairs.

### Same `H_soc`, different exact hit tensors

The split lollipops

```text
A_2=k(1-a->2,x:2->2)/(a x,x^2),
A_3=k(1-a->2,x:2->2)/(a x,x^3)                        (0.5)
```

have isomorphic separated-socle algebras

```text
H_soc(A_2) isomorphic to H_soc(A_3)
  = k(1+ -> 2- <- 2+) disjoint-union k(1-),            (0.6)
```

of type `A3 disjoint-union A1`.  Nevertheless their exact profiles are

```text
[1,2,3,3,2,1],
[1,2,3,4,4,3,2,1],                                   (0.7)
```

and even the four rank polynomials marked by whether `ka` and the deep-loop
ideal are hit differ.  On `A_2`, `Theta_Q` is bijective onto the 12-state
epimorphism slice.  On `A_3` it is still onto the same 12 states, but has seven
singleton fibers, four double fibers, and one fiber of size five.  In
particular, the quotient-closed states

```text
{S_2},       {S_2,U_2}                                (0.8)
```

have ranks one and two and the same shadow `{S_{2+}}`.

### Same `H_soc`, different lift multiplicity of one root

The crossing algebra and the hidden-layer `D5` quotient from
`2026-07-11-1936-two-forest-rejection-obstruction.md` both have

```text
H_soc isomorphic to 2 A2 disjoint-union 6 A1.          (0.9)
```

Each crossing edge has a unique active lift, a projective-injective module.
For the `D5` edge `i+--j-`, the unique mixed `A2` root has at least the two
distinct lifts

```text
P_i, I_j,       dim P_i=4, dim I_j=3.                 (0.10)
```

They have the same socle shadow.  The difference is the one-sided leakage

```text
soc(P_i)=k(ua) direct-sum k(uc),   e_i Omega=k(ua),   (0.11)
```

which `H_soc` cannot record.

Thus a Coxeter/Weyl construction based only on `H_soc(A)` cannot determine
the source boundary tensor, even before attempting OP.  Bruhat intervals do
appear in the hereditary target, but their pullbacks carry Loewy-dependent
fibers and weights.  No all-hit identity is asserted.

Paired artifacts:

```text
experiments/op-invariance/socle_shadow_weyl_obstruction.py
data/op-invariance/socle_shadow_weyl_obstruction.json
results/op-invariance/socle_shadow_weyl_obstruction.md
```

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/socle_shadow_weyl_obstruction.py
```

## 1. The socle-shadow theorem

### Theorem 1.1

For every finite-dimensional algebra `A`, (0.1) defines an additive functor
whose object image is (0.2).  It preserves epimorphisms and every nonzero-action
predicate (0.3).

### Proof

For a right `A`-module `X`, multiplication induces

```text
mu_X:(X/XJ) tensor_S Omega -> X Omega,
(x+XJ) tensor omega |-> x omega.                      (1.1)
```

This is well-defined because `J Omega=0`, and it is epic by the definition of
`X Omega`.  Moreover `X Omega` is a right `S`-module because `Omega J=0`.
Thus (1.1) is a right `H`-module in the triple description.

An `A`-map `f:X->Y` induces the top map `bar f:X/XJ->Y/YJ` and restricts to

```text
f_Omega:X Omega -> Y Omega.
```

The two maps commute with (1.1), so they define `Sh_A(f)`.  This construction
respects identities, composition, and direct sums.

If `f` is epic, then `bar f` is epic and

```text
f(X Omega)=f(X) Omega=Y Omega.                         (1.2)
```

Epimorphisms of triangular-algebra representations are componentwise, hence
`Sh_A(f)` is epic.

Every shadow lies in (0.2).  Conversely, take an epimorphic triple

```text
Z=(V,W,phi),       phi:V tensor_S Omega ->> W.
```

Let `P(V)` be its `A`-projective cover.  Multiplication gives the standard
identification

```text
(P(V)/P(V)J) tensor_S Omega isomorphic to P(V) Omega. (1.3)
```

Under (1.3), put `L=ker phi subset P(V)Omega` and `Q_Z=P(V)/L`.  Since
`L subset P(V)J`, the top of `Q_Z` is `V`, while

```text
Q_Z Omega=P(V)Omega/L=W.                              (1.4)
```

The structure map in (1.4) is `phi`, so `Sh_A(Q_Z) isomorphic to Z`.  This
proves the object-image statement.  Notice that the pure minus simples are
exactly the hereditary objects excluded by epimorphicity.

Finally, for `U subset Omega`, the action of `U` in (1.1) is literally the
original multiplication map `X tensor U -> XU`.  This proves (0.3).  QED.

### Corollary 1.2 (closed-state shadow)

The map (0.4) is well-defined, monotone, and preserves every edge-hit bit.

### Proof

The factor closure in (0.4) is an element of `L_Q(H)` by definition.  The
epimorphism locus (0.2) is factor-closed: a componentwise quotient of an epic
structure map is again epic.  Thus no pure minus simple is accidentally
created.

If every generator `Sh_A(X)` is annihilated by an edge ideal `U`, then every
finite sum and every quotient of those generators is annihilated by `U`.
Conversely, if one `X in C` is `U`-active, then `Sh_A(X)` itself lies in the
factor closure and remains active by (0.3).  Therefore

```text
C hits U  iff  Theta_Q(C) hits U.                     (1.5)
```

This holds simultaneously for all edges.  Monotonicity is immediate from the
definition.  QED.

For a submodule-closed `D subset mod A`, apply Corollary 1.2 to the
quotient-closed category `D(D) subset mod A^op` and dualize back.  Since
`H_soc(A^op)^op isomorphic to H_soc(A)`, this gives a labelled-hit-preserving
map `Theta_S(D) in L_S(H)`.

### Root and Weyl forms

Assume now that `A` is representation-finite.  The separated-socle Dynkin
theorem makes `H` hereditary representation-finite.  Write the Krull--Schmidt
decomposition

```text
Sh_A(X)=direct-sum_alpha Z_alpha.                     (1.6)
```

The dimension vectors of the `Z_alpha` are positive roots of the valued
Dynkin forest.  Equation (0.3) says that `X` hits an edge precisely when at
least one root summand in (1.6) crosses it.  This is the canonical module-to-
roots map supplied by `H_soc`.

After an orientation-compatible Coxeter word is fixed, ORT labels
`Theta_Q(C)` by a unique element of `W(H)`.  This is the strongest natural
state-to-Weyl map obtained from (0.1).  Neither (1.6) nor the Weyl label is
injective or rank-preserving in general, as Section 2 shows.

## 2. The same-`H_soc` lollipops

For every `m>=2`, let

```text
A_m=k(1-a->2,x:2->2)/(a x,x^m).                      (2.1)
```

It is a representation-finite string algebra.  Its indecomposables are

```text
U_r       (1<=r<=m),
V_r       (0<=r<=m),                                 (2.2)
```

where `U_r` is the length-`r` uniserial loop module, `V_0=S_1`, and for
`r>=1` the module `V_r` has a one-dimensional space at vertex `1`, loop part
`U_r` at vertex `2`, and `a` maps onto the loop socle.  These are precisely the
strings `x^(r-1)` and `a x^{-(r-1)}` (up to inversion); there is no band.

Direct path multiplication gives

```text
Omega_m=k a direct-sum k x^(m-1).                    (2.3)
```

As an `S`--`S` bimodule, (2.3) is independent of `m`.  Hence all algebras
(2.1), not just the two in (0.5), have the same `H_soc` in (0.6).

Let `E_a,E_x,E_ax` denote the three mixed positive roots of its `A3`
component.  The object shadows are

| source module | range | socle shadow |
|---|---:|---|
| `V_0=S_1` | | `S_{1+}` |
| `U_r` | `1<=r<m` | `S_{2+}` |
| `U_m` | | `E_x` |
| `V_1` | | `E_a` |
| `V_r` | `2<=r<m` | `E_a direct-sum S_{2+}` |
| `V_m` | | `E_ax` |

Indeed, `x^(m-1)` acts nontrivially only on `U_m` and `V_m`.  For `r>=2`,
`top(V_r)=S_1 direct-sum S_2`; the `S_2` top summand is isolated in the
shadow until `r=m`, when it also maps to the common socle and joins `E_a`
into `E_ax`.

For `m=2` the table has no repetitions.  Its five source indecomposables map
to the five target indecomposables

```text
E_a,E_x,S_{1+},S_{2+},E_ax.                          (2.4)
```

Their exact Fac rules are

```text
E_a -> S_{1+},       E_x -> S_{2+},
E_ax -> S_{1+},S_{2+},
{E_a,E_x} -> E_ax.                                  (2.5)
```

The last rule is genuine generation by a direct sum.  Formula (2.5) gives 12
closed states, and `Theta_Q` is a bijection from `L_Q(A_2)` to this
epimorphism slice.

For `m=3`, the seven modules in the earlier lollipop numbering have shadows

```text
P_1 -> E_a,          P_2 -> E_x,       S_1 -> S_{1+},
I_2 -> E_ax,         S_2 -> S_{2+},    U_2 -> S_{2+},
V_2 -> E_a direct-sum S_{2+}.                         (2.6)
```

Enumerating the exact Horn rules from
`data/op-invariance/leaf_boundary_rotation_probe.json` shows that `Theta_Q`
is onto the same 12 states, with fiber-size distribution

```text
7*(size 1), 4*(size 2), 1*(size 5).                  (2.7)
```

The rank-loss witness (0.8) is visible without enumeration: `U_2` has the
unique proper factor `S_2`, so both classes in (0.8) are quotient-closed, and
both modules have shadow `S_{2+}`.

### Exact labelled hit tensors

Write a two-bit label with the first bit recording `ka` and the second
recording `kx^(m-1)`.  The common Q/S tensor for `m=2` is

| bits | coefficient list |
|---|---|
| `00` | `[1,2,1]` |
| `10` | `[0,0,1,1]` |
| `01` | `[0,0,1,1]` |
| `11` | `[0,0,0,1,2,1]` |

For `m=3` it is

| bits | coefficient list |
|---|---|
| `00` | `[1,2,2,1]` |
| `10` | `[0,0,1,2,2,1]` |
| `01` | `[0,0,0,1,1]` |
| `11` | `[0,0,0,0,1,2,2,1]` |

Thus identical `H_soc` data does not determine even the source rank polynomial
in any one hit cell.  The within-algebra Q/S equalities displayed here are
certified controls, not a proposed all-hit theorem.

## 3. What becomes a Bruhat interval

Use diagram nodes `0--1--2` for the `A3` component of (0.6), oriented

```text
0 -> 1 <- 2.
```

In the right-module ORT convention take

```text
c=s_1 s_0 s_2.                                       (3.1)
```

The `c`-sorting slots for `w_0` are

```text
S_{2-}, E_a, E_x | E_ax, S_{2+}, S_{1+}.             (3.2)
```

The `a`-active slots are positions `{1,3}` and their ordered letters form

```text
u_a=s_0 s_1.                                         (3.3)
```

The deep-loop-active slots are `{2,3}`, giving

```text
u_x=s_2 s_1.                                         (3.4)

Both words are reduced of length two.  If an ORT state does not hit the
corresponding edge, its missing sorting word contains both active slots, so
the subword criterion gives `u_e <=_Bruhat w`.

This containment is equality.  Removing either edge from `H` leaves type

```text
A2 disjoint-union A1 disjoint-union A1,
```

so there are `6*2*2=24` no-hit quotient-closed states.  The exact Bruhat
recurrence gives 24 elements above either threshold, with relative profile

```text
[1,4,7,7,4,1].                                      (3.5)
```

Hence

```text
no-hit_a(H)=[u_a,w_0]_Bruhat,
no-hit_x(H)=[u_x,w_0]_Bruhat,                         (3.6)
```

including the independent `W(A1)` factor.

This is the precise positive answer to the interval question in the first
nonhereditary control: the loci are intervals **after passing to the
hereditary target**.  Each interval meets the 12-state epimorphism slice in
six states.  But its source pullback counts are

| edge | `A_2` | `A_3` |
|---|---:|---:|
| no `a` | 6 | 8 |
| no deep loop | 6 | 12 |

and the fibers have different source ranks.  Weyl inversion preserves the
target Coxeter length and target hit intervals; it has no access to the lost
source exponent of `q`.

The outward hereditary `D4` theorem in
`2026-07-11-2005-d4-ort-inversion-boundary.md` avoids this obstruction because
ORT parametrizes the original hereditary closure systems directly.  Its
`w -> w^(-1)` map is rank-exact on the original 12 indecomposables.  It is not
a theorem that arbitrary `A` is reconstructed from the Weyl group of
`H_soc(A)`.  The `m=3` lollipop is the smallest exact separation between those
two statements.

## 4. Crossing, bowtie, and hidden leakage

### Crossing versus `D5`: identical full `H_soc`

For the crossing algebra

```text
1-a->0-c->3,       2-b->0-d->4,       ad=bc=0,
```

one has

```text
Omega=k(ac) direct-sum k(bd).                        (4.1)
```

Thus the two separated edges are `1+--3-` and `2+--4-`, with the six other
separated vertices isolated.  Its `H_soc` is `2A2 disjoint-union 6A1`.

For the hidden-layer quotient

```text
h-b->i-u->v-a->j,       v-c->k,       bua=0,
```

the path calculation gives

```text
Omega=k(ua) direct-sum k(buc),                        (4.2)
```

and separated edges `i+--j-`, `h+--k-`, again with six isolated vertices.
The relabelling

```text
(i,j,h,k,v) -> (1,3,2,4,0)                           (4.3)
```

is an isomorphism of the full split separated-socle algebras, not merely of
one local component.

For crossing, the exact bridge certificate finds singleton active loci:

```text
k(ac): {P_1=I_3},       k(bd): {P_2=I_4}.             (4.4)
```

For `U=k(ua)` in the `D5` algebra,

```text
P_i=<e_i,u,ua,uc>,      soc(P_i)=k(ua) direct-sum k(uc),
Ae_j=<e_j,a,ua>,        soc(_A Ae_j)=k(ua).           (4.5)
```

Both `P_i` and `I_j=D(Ae_j)` are `U`-active.  Their tops are `S_i`, their
`U`-images are `S_j`, and the other edge of (4.2) acts by zero.  Therefore

```text
Sh(P_i)=E_(i,j)=Sh(I_j).                              (4.6)
```

Yet (4.5) gives dimensions four and three, so the two lifts are not
isomorphic.  The unique mixed root of the selected `A2` component has one
active lift in (4.4) and at least two in (4.6), despite identical full
`H_soc`.  This is stronger than a profile mismatch: `H_soc` cannot even decide
whether its edge root is an exposed projective-injective or a multiple-lift
hidden-leakage root.

The other `D5` edge `h+--k-` is exposed and has `P_h=I_k`; it correctly behaves
like the crossing controls.  Thus the obstruction is localized exactly at
the leakage quotient `soc(P_i)/e_iOmega=k(uc)`.

### Bowtie

For the bowtie, the minimal cycle paths `a1a3` and `a2a4` give

```text
H_soc=2A2 disjoint-union 2A1.                        (4.7)
```

The bridge certificate again finds singleton active loci `P_1=I_1` and
`P_2=I_2`.  Bowtie is therefore a cyclic exposed control: the local `A2`
Bruhat condition is valid, and the ideal-fixing anti-involution pairs its
lifted boundary.  Its success comes from exposure and symmetry, neither of
which follows from the separated graph.

## 5. Sharp verdict and adversarial audit

The separated-socle Dynkin theorem remains highly useful: it supplies a
finite root alphabet, and Theorem 1.1 records every minimal-ideal hit event in
that alphabet.  What it does not supply is the fiber weight needed for
`q^{|C|}`.  Any viable extension of the hereditary inversion mechanism must
therefore retain at least one of:

1. intermediate Loewy multiplication;
2. the one-sided leakage modules;
3. an exact weighted description of every fiber of `Theta_Q` and `Theta_S`.

The following points delimit the result.

1. **Not an OP proof or counterexample.**  Both lollipops satisfy OP, and no
   all-hit equality is inferred.  The counterexamples are to determination by
   `H_soc` and to rank-preserving pullback of its Weyl action.
2. **Not the already-refuted principal-interval model.**  Equations (3.6)
   concern individual no-hit loci in the hereditary target, not the claim
   that the whole source profile is one principal Coxeter interval.
3. **Direct sums are present.**  Rule `{E_a,E_x}->E_ax` and its source version
   are load-bearing in every 12-state calculation.
4. **Field scope.**  The lollipop classification, Horn rules, and path shadows
   are field-independent.  The crossing/bowtie singleton active loci are read
   from the existing exact `GF(2)` bridge certificate; their path-exposure
   proofs are field-independent.  No valued-species generalization of the
   explicit interval calculation is claimed here.
5. **No hidden equivalent-strength lemma.**  Computing all source fiber
   weights in general would contain the missing OP problem.  The note records
   that residue as an obstruction, not as a nearly finished reduction.

## Proposed ledger changes

1. Record Theorem 1.1 and Corollary 1.2 as `proved/agent`: the canonical
   socle-shadow functor has the epimorphism locus as object image, preserves
   epimorphisms, and induces simultaneous edge-hit-preserving maps from source
   closure states to hereditary closure states.
2. Add a Dead-end entry: `H_soc(A)` and its Weyl group do not determine the OP
   boundary tensor or its `q`-grading.  The `x^2/x^3` lollipops have identical
   `H_soc=A3 disjoint-union A1` but different exact two-edge hit tensors; the
   shadow state map changes from bijective to fibers of sizes up to five.
3. Record the sharper same-`H_soc` crossing/hidden-`D5` pair: both have
   `H_soc=2A2 disjoint-union 6A1`, but a mixed edge root has one active lift in
   crossing and at least two distinct lifts in `D5` because of one-sided
   leakage.
4. Record only with its stated scope that the two lollipop target no-hit loci
   are upper Bruhat intervals with thresholds `s_0s_1` and `s_2s_1`.  Do not
   extrapolate this calculation to arbitrary Dynkin edges without proof.

## Terminology correction

The two occurrences above of “the strongest functorial/natural root shadow”
are superseded by the following precise wording:

> The construction is a canonical top-to-two-sided-socle shadow and gives a
> canonical state-to-Weyl map after an ORT word is chosen.

No universal factorization or maximality property among all functors out of
`mod A` is claimed.  The sharp information bound proved here is instead the
explicit one: even this full top/`Omega`-action shadow, and indeed the entire
isomorphism type of `H_soc`, cannot recover the source boundary tensor in the
same-`H_soc` examples.

## Proposed ledger changes

The four proposed changes above are unchanged, with “canonical” replacing
the superseded “strongest” terminology and with no universal factorization
claim.
