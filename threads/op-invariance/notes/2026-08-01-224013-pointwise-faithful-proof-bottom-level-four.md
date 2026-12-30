Date: 2026-08-01T22:40:13+09:00
Agent: Codex
Type: proof

# Bottom level four by pointwise faithful equality

## Scope and result

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field.  Modules are finite-dimensional right modules.
For `* ∈ {Q,S}`, let `𝓛_*^j(A)` be the set of quotient-closed, respectively
submodule-closed, additive subcategories of `mod A` containing exactly `j`
indecomposable isomorphism classes.

This note proves, with evidence status `proved/agent`,

```text
|𝓛_Q^4(A)| = |𝓛_S^4(A)|.                                  (0.1)
```

The proof first establishes the stronger pointwise assertion that every
representation-finite algebra `B` in the same field regime has equally many
faithful closed four-sets on the two sides.  Annihilator localization then
sums this equality separately over the factors `A/I`.  Thus neither the old
simultaneous coefficient induction nor a separate disconnected-algebra
coefficient case is needed.  The only induction below is the formal
quotient-stable descent in Lemma 3.1, already contained in the faithful-strata
equivalence of `op-invariance:8`.

Passing to a basic Morita equivalent algebra preserves indecomposable
isomorphism classes, quotient and submodule closure, and the level sizes.
Accordingly, the proof below assumes that its algebras are basic.

## 1. Annihilator cells

For a representation-finite algebra `B`, write

```text
c_*^j(B) = |𝓛_*^j(B)|,
f_*^j(B) = #{C ∈ 𝓛_*^j(B) : ann_B(C)=0}.
```

Here `ann_B(C)` is the common annihilator of the objects of `C`.

### Lemma 1.1 (annihilator localization)

For every `j≥0`,

```text
c_*^j(B) = ∑_{I ◁ B} f_*^j(B/I),                 *∈{Q,S}. (1.1)
```

### Proof

Given `C∈𝓛_*^j(B)`, put `I=ann_B(C)`.  Every object of `C` is naturally a
`B/I`-module, and the same collection is faithful over `B/I`.  Conversely,
inflation sends a faithful closed subcategory of `mod(B/I)` to a closed
subcategory of `mod B` with annihilator exactly `I`.  Inflation preserves
indecomposability, isomorphism classes, quotients, and submodules.  These two
operations are inverse and preserve `j`.  Partitioning by `I` proves (1.1).
Although `B` can have infinitely many ideals, only finitely many occur as
annihilators here because `B` is representation-finite and hence has only
finitely many subsets of `ind B`.  ∎

## 2. Minimal faithful cores

Let `inj B` and `proj B` denote additive generators of the injective and
projective modules.  Define

```text
K_Q(B) = ind Fac(inj B),       K_S(B) = ind Sub(proj B).  (2.1)
```

A faithful quotient-closed subcategory contains every indecomposable
injective and hence contains `K_Q(B)`.  Conversely, `K_Q(B)` is faithful and
quotient-closed.  Thus it is the unique minimal faithful Q-closed set.  Dually,
`K_S(B)` is the unique minimal faithful S-closed set.  These statements are
the faithful normal form in [`op-invariance:8`](../CLAIMS.md).

Ringel's torsionless--cotorsionless cardinality theorem gives

```text
d(B) := |K_Q(B)| = |K_S(B)|.                              (2.2)
```

Indeed, `K_S(B)` consists of the indecomposable torsionless modules and
`K_Q(B)` of the indecomposable cotorsionless modules, with the appropriate
opposite-algebra translation for right modules.  Representation-finiteness
implies the torsionless-finiteness required by Ringel's theorem.

It follows immediately that

```text
d(B)>j  ⇒  f_Q^j(B)=f_S^j(B)=0,
d(B)=j  ⇒  f_Q^j(B)=f_S^j(B)=1.                          (2.3)
```

In the second line, the unique faithful set is the corresponding core.

## 3. Passing a known total profile to the faithful cell

The following elementary observation makes the later use of the Nakayama and
Dynkin-quotient theorems noncircular.

### Lemma 3.1 (quotient-stable faithful descent)

Let `𝒞` be a class of representation-finite algebras closed under factors.
Suppose

```text
R_Q(C;q)=R_S(C;q)
```

for every `C∈𝒞`.  Then the faithful polynomials also agree for every `C∈𝒞`.

### Proof

Induct on `dim_k C`.  Isolating the zero ideal in (1.1) gives

```text
F_*(C;q)=R_*(C;q)−∑_{0≠I◁C}F_*(C/I;q).                  (3.1)
```

Every nonzero-ideal factor has smaller dimension and belongs to `𝒞`.
The first terms on the two sides agree by hypothesis and all proper-factor
terms agree by induction.  Hence `F_Q(C;q)=F_S(C;q)`.  ∎

This applies to two classes used below.

1. Quotients of a Nakayama algebra are Nakayama, since every surviving
   indecomposable projective is a quotient of a uniserial projective.  The
   total profile equality is [`op-invariance:1`](../CLAIMS.md).
2. Every factor of a quotient of a Dynkin path algebra is again a quotient of
   that Dynkin path algebra.  The total profile equality is
   [`op-invariance:6`](../CLAIMS.md).

Consequently, both classes have equal faithful profiles in every degree.

## 4. The global small-core classification

The next formulation absorbs disconnected algebras into the classification
instead of treating them as a separate coefficient case.

### Proposition 4.1

Let `B` be a nonzero basic representation-finite algebra over an algebraically
closed field.  If `d(B)≤3`, then at least one of the following alternatives
applies:

1. `B` is a Nakayama algebra;
2. `B` is a connected hereditary algebra of Dynkin type `A₃`;
3. up to passage to the opposite algebra, `B` is one of

   ```text
   L₀ = kQ/(x²,xa),       L₁ = kQ/(x²),
   Q:  x:1→1,  a:1→2.                                    (4.1)
   ```

### Proof

First suppose that `B` is connected, and let `v` be the number of simple
modules.  Since the `v` indecomposable projectives lie in `K_S(B)`,

```text
v≤d(B)≤3.                                                (4.2)
```

If `v=d(B)`, every indecomposable torsionless module is projective.  Every
right ideal is a submodule of the regular module and decomposes into
indecomposable torsionless modules, so every right ideal is projective.
Therefore `B` is hereditary.  A connected basic representation-finite
hereditary algebra over an algebraically closed field is a Dynkin path
algebra.  For `v≤2` it is Nakayama; for `v=3` its Dynkin type is `A₃`.

If `v=1`, representation-finiteness permits at most one loop: two independent
loop classes give infinitely many pairwise nonisomorphic nonsplit
length-two self-extensions, parametrized by a projective line.  Thus the
ordinary quiver has at most one loop, and an admissible quotient of its path
algebra is `k[x]/(x^ℓ)` for some `ℓ`; this is Nakayama.

The only remaining numerical possibility is

```text
v=2,   d(B)=3.                                           (4.3)
```

There is then a unique nonprojective indecomposable torsionless module `T`.
For every Gabriel arrow `α:i→j`, the cyclic ideal `αB` has simple top `S_j`,
so it is indecomposable and torsionless; hence it is either `P_j` or `T`.
This arrow-ideal restriction proves that a loopless quiver gives a Nakayama
algebra.  If a loop occurs, it is unique and its ideal is `T`; loops at both
vertices are therefore impossible.  A loop together with arrows in both
directions has the explicit six-dimensional representation-infinite factor

```text
k( x:1→1, a:1→2, b:2→1 )/(x²,xa,bx,ba,J³),              (4.4)
```

in which `ab≠0`.  The one-parameter indecomposable family proving that (4.4)
is representation-infinite is given in Section 4 of
[`2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md`](2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md),
and the survival of `ab` and the family were independently checked in
[`2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md`](2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md).
Thus exactly one cross-arrow remains.  Finally, `x²B` would be a second
nonprojective indecomposable torsionless module if `x²≠0`; hence `x²=0`.
Depending on whether the only possible length-two path `xa` vanishes, one
obtains precisely `L₀` or `L₁`, up to opposite.  This proves the connected
classification.

Now write an arbitrary `B` as a product of its nonzero connected blocks
`B₁×⋯×B_r`.  The two cores split componentwise, so

```text
d(B)=∑_i d(B_i),             d(B_i)≥1.                   (4.5)
```

If `r≥2` and `d(B)≤3`, then every `d(B_i)≤2`.  The connected classification
just proved shows that every `B_i` is Nakayama.  A finite product of Nakayama
algebras is again Nakayama because each indecomposable projective and
injective lies in one block and remains uniserial.  Hence every disconnected
case belongs to alternative 1.  ∎

The connected residual classification in this proof is exactly the surviving
small-core package from Sections 2--5 of the 0455 note.  Its independent audit
and its independence from the refuted level-three five-family classification
are recorded in
[`2026-08-01-004106-faithful-core-bottom-coefficient-repair-independent-audit.md`](2026-08-01-004106-faithful-core-bottom-coefficient-repair-independent-audit.md).

## 5. The exceptional faithful four-sets

It remains to record the only calculation not supplied by a quotient-stable
full-profile theorem.  For `X∉K_Q(B)` and `Y∉K_S(B)`, put

```text
Δ_Q(X)=ind Fac(add(K_Q(B)∪{X}))\K_Q(B),
Δ_S(Y)=ind Sub(add(K_S(B)∪{Y}))\K_S(B).                  (5.1)
```

Because the full additive closures occur in (5.1), these are trace and joint-
kernel calculations and include collective generation or embedding.

For `L₀`, with indecomposables `S₁,S₂,X,A,P` denoting the two simples, loop
string, arrow string, and first projective, respectively, one has

```text
K_Q={X,A,S₁},             Δ_Q(P)={P},   Δ_Q(S₂)={S₂};
K_S={P,S₂,S₁},            Δ_S(X)={X},   Δ_S(A)={A}.       (5.2)
```

Hence exactly two outsiders can be adjoined singly on either side.

For `L₁`, use the string labels

```text
S₁,S₂,X=x,A=a,U=xa,W=x⁻¹a,P=a⁻¹xa.
```

Then

```text
K_Q={X,U,S₁},
Δ_Q(P)={P,W,A},  Δ_Q(W)={W,A},  Δ_Q(A)={A},  Δ_Q(S₂)={S₂};

K_S={P,S₂,A},
Δ_S(X)={X,W,S₁}, Δ_S(W)={W,S₁}, Δ_S(S₁)={S₁}, Δ_S(U)={U}.
                                                               (5.3)
```

Thus the legal Q-side outsiders are `A,S₂`, and the legal S-side outsiders
are `S₁,U`.  Equations (5.2)--(5.3) follow by solving all arrow-commutation
equations, summing the images of all maps on the Q-side, and intersecting the
kernels of all maps on the S-side.  The complete matrix verification is in
Section 5 of the 0455 note and was independently audited in the 0507 and 004106
notes cited above.  It is direct-sum-safe and field-independent.

Since both lollipop cores have size three, (5.2)--(5.3) give

```text
f_Q^4(L_e)=f_S^4(L_e)=2,             e∈{0,1}.            (5.4)
```

Finite-dimensional duality exchanges Q-closure for `B` with S-closure for
`Bᵒᵖ`; hence (5.4) also holds for both opposite lollipops.

## 6. Pointwise faithful equality

### Theorem 6.1

For every finite-dimensional representation-finite algebra `B` over an
algebraically closed field,

```text
f_Q^4(B)=f_S^4(B).                                      (6.1)
```

### Proof

The zero algebra is immediate, so assume `B≠0` and pass to a basic Morita
equivalent algebra.  Let `d=d(B)`.

- If `d>4`, both sides vanish by (2.3).
- If `d=4`, both sides equal one by (2.3).
- If `d≤3`, Proposition 4.1 applies.  In the Nakayama case, Lemma 3.1 and
  `op-invariance:1` give equality of the entire faithful profiles.  In the
  hereditary `A₃` case, `B` and all its factors are Dynkin quotients, so
  Lemma 3.1 and `op-invariance:6` again give equality of the entire faithful
  profiles.  In the four lollipop cases, equality in degree four is (5.4).

These cases exhaust all integer values of `d`, proving (6.1).  ∎

## 7. Bottom-level-four equality

Apply Theorem 6.1 separately to every factor `A/I` in Lemma 1.1.  Termwise,

```text
f_Q^4(A/I)=f_S^4(A/I).
```

Therefore

```text
c_Q^4(A)
 = ∑_{I◁A} f_Q^4(A/I)
 = ∑_{I◁A} f_S^4(A/I)
 = c_S^4(A),                                             (7.1)
```

which is (0.1).

This organization isolates the entire representation-theoretic content in
the faithful statement.  The theorem itself is then the one-line
annihilator sum (7.1).  In particular, the proof does not use bottom-level-
three equality, block convolution, or the old simultaneous coefficient
induction.  Lemma 3.1 is only the formal descent from already known full OP
for the quotient-stable Nakayama and Dynkin-quotient classes.

## 8. Hypotheses and evidence boundary

Annihilator localization, the faithful normal form, and Ringel's equality of
the two core cardinalities hold over arbitrary Artin bases in their stated
forms.  The Nakayama theorem and the lollipop tables are also
field-independent.  Algebraic closedness and representation-finiteness enter
the present proof in Proposition 4.1:

- representation-finiteness makes the cores and closure systems finite and
  excludes the representation-infinite factors;
- algebraic closedness makes the Gabriel quiver split, rules out multiple
  arrows by projective families of extensions, supplies infinitely many
  parameters for the forbidden loop-plus-two-cycle factor, and places the
  hereditary case in the audited Dynkin-quotient theorem.

No non-algebraically-closed or general Artin extension of (0.1) is asserted.

## Canonical implications

- The preferred proof of bottom-level-four equality is the pointwise faithful
  equality of Theorem 6.1 followed by annihilator summation.
- The proof needs neither level-three equality, a simultaneous level-four
  coefficient induction, nor a separate disconnected coefficient argument.
  Disconnected algebras with `d≤3` are already Nakayama in Proposition 4.1.
- The numerical bottom-level-four part of [`op-invariance:7`](../CLAIMS.md)
  retains status `proved/agent`; this note streamlines, but does not upgrade,
  the independently audited faithful-core repair.
