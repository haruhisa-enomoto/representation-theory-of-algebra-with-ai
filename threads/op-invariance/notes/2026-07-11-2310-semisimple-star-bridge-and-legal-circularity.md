Date: 2026-07-11 23:10 JST
Agent: codex
Type: proof

# Semisimple star bridges and the exact strength of the legal-pair theorem

## 0. Outcome

Let `B` be split basic over an arbitrary field and let

```text
M=M_1 direct-sum ... direct-sum M_r
```

be a multiplicity-free sum of pairwise nonisomorphic split simple injective
right `B`-modules.  For `r<=3`, form the source extension

```text
                [ k  M ]
T=B[M] =        [ 0  B ].                            (0.1)
```

The one-simple compensation theorem extends to an exact star theorem.

> **Semisimple-injective star theorem.**  For `1<=r<=3`, `T` is
> representation-finite exactly when `B` is, and
>
> ```text
> R_Q(T;q)=L_r(q)R_Q(B;q),
> R_S(T;q)=L_r(q)R_S(B;q),                            (0.2)
> ```
>
> where
>
> ```text
> L_1=[3]_q,
> L_2=[3]_q(1+q^2),
> L_3=[6]_q(1+q^2)^2.                                (0.3)
> ```
>
> If `(P,I)` is a legal inverse-rejection pair in `B` and
>
> ```text
> Hom_B(M,I)=0,                                      (0.4)
> ```
>
> then the inflated pair is legal in `T` and the marked identities refine
> (0.2):
>
> ```text
> Phi_Q(T,P;q)=L_r(q)Phi_Q(B,P;q),
> Phi_S(T,I;q)=L_r(q)Phi_S(B,I;q).                    (0.5)
> ```

The dual theorem holds for a multiplicity-free sum of split simple
projectives and a one-point coextension, with the marked orthogonality
`Hom_B(P,M)=0`.

For `r=2`, (0.1) is an `A3` star bridge: if the two simple summands of `M`
lie in different connected components of `B`, the new source joins those
components while preserving finite representation type and multiplying both
rooted profiles by the same factor.

This makes the strength of the proposed general legal-pair theorem precise.

> **Legal-rooted circularity theorem.**
>
> 1. Over arbitrary representation-finite bases, rooted equality for every
>    legal pair is equivalent in strength to OP (respectively weak OP): a
>    fixed legal component can be multiplied by an arbitrary algebra.
> 2. Requiring the base to be connected and the legal heart to be nonzero
>    does not remove the global difficulty.  A connected legal-rooted theorem
>    would imply OP (respectively weak OP) for every connected
>    representation-finite split basic algebra having a split simple
>    injective or, dually, a split simple projective.  In particular it already
>    contains the full acyclic representation-finite scope.

The connected reduction uses the radical-square-zero `A3` legal base and the
`r=2` bridge.  At `q=1` its multiplier is exactly `36`.  Consequently the
unrestricted legal-pair identity is not an independent rejection lemma: it is
a target-strength reformulation.  The relative Heller core theorem remains
genuine information, but no argument using only legality can bridge from its
forced cores to all rooted filters without also solving weak OP in the scope
above.

## 1. Object classification for a semisimple-injective star

Use the triple model for (0.1).  A right `T`-module is

```text
(V,X,phi),             phi:V tensor_k M -> X.         (1.1)
```

Because every `M_a` is simple injective and `End_B(M_a)=k`, the trace of
`M` in any `B`-module splits.  Thus

```text
X=X_0 direct-sum (direct-sum_a M_a^(n_a)),
Hom_B(M,X_0)=0.                                      (1.2)
```

The image of `phi` lies in the second summand.  Hence (1.1) splits as the
old module `(0,X_0,0)` and a triple whose old part belongs to `add M`.
The latter triples are exactly representations of the outward star

```text
              * -> 1, ..., * -> r,                   (1.3)
```

with vector space `V` at the center and the multiplicity space of `M_a` at
leaf `a`.  This is an equivalence of the full star subcategory, not only a
dimension-vector comparison.  The old module `M_a` is the leaf simple.

For `r=1,2,3`, (1.3) has Dynkin type `A2,A3,D4`, respectively.  Therefore

```text
ind T = (ind B minus {M_1,...,M_r})
        disjoint-union ind kQ_r,                     (1.4)
```

where the leaf simples in `kQ_r` are identified with the omitted `M_a`.
This proves the representation-finite assertion.  It also shows why `r=4`
is the sharp uniform boundary: the star is affine `D4` and already supplies
infinitely many indecomposables.

No algebraic-closure hypothesis is used.  The three split Dynkin stars have
the displayed finite lists over every field.

## 2. Quotient closure separates from the old category

Call a star indecomposable **new** if its center is nonzero.  In every new
indecomposable other than the central simple, each nonzero arrow map

```text
V -> W_a                                             (2.1)
```

is surjective.  Otherwise a complement to its image at leaf `a` splits off
an old leaf simple.

First, a new indecomposable has no nonzero map to an old indecomposable
`X_0` from (1.2): its old component is in `add M`, while
`Hom_B(M,X_0)=0`.  In particular new objects cannot generate an old target.

Conversely, consider maps from arbitrary old and star objects to a new
target `Y=(V,(W_a),phi)`.  Old sources have zero central component.  If the
sum of the central images of the star-source maps is all of `V`, then for
every leaf

```text
W_a=phi_a(V)
   subset sum of the leaf images of those star maps, (2.2)
```

by compatibility of a morphism with (2.1).  Thus those star maps are already
jointly epic; old maps cannot complete a deficient star trace.  This is the
arbitrary-direct-sum Fac criterion, not a list of single-module quotients.

It follows that a Q-closed state of `T` is uniquely a Q-closed old state
`D` together with a choice from one fixed closure system on the new star
objects, independent of `D`.  The leaf simples are projective in the outward
star and are free Q-coordinates, so if `K_r(q)` is the polynomial of that
fixed new-object system, then

```text
R_Q(T;q)=K_r(q)R_Q(B;q),
R_Q(kQ_r;q)=(1+q)^r K_r(q).                          (2.3)
```

The same argument is unaffected by requiring an old projective `P` to lie in
the state:

```text
Phi_Q(T,P;q)=K_r(q)Phi_Q(B,P;q).                     (2.4)
```

## 3. Submodule closure and the free injective coordinates

A map from a new star object to an old `X_0` is zero, as above.  Hence old
objects cannot help separate vectors in a new target.  In the other
direction, if an old indecomposable embeds into a direct sum of star objects,
its image in the old components lies in `add M`; it must therefore be one of
the leaf simples `M_a`.

There is also a direct-sum issue when old and star targets are used together.
A map from an old module `iX` to a star object has zero central component and
lands in its old submodule `i(add M)`.  Hence an embedding into a sum of old
and star targets induces a `B`-embedding

```text
X -> Y direct-sum M^n.
```

Intersect its image with the injective summand `M^n`; this intersection is
injective and splits from the image, while the complement embeds into `Y`.
Consequently, if the old state containing `Y` is S-closed, the mixed sum
forces no old indecomposable beyond that state and its leaf simples.  Thus
S-closure really separates for arbitrary direct sums, except that leaf
membership is shared between the old and star states.

Each `M_a` is a free coordinate of `L_S(B)`.  Indeed an embedding of the
injective simple `M_a` into an indecomposable splits, so adding or removing
`M_a` preserves submodule closure, including closure under submodules of
arbitrary finite direct sums.  The `r` toggles are independent.

For `U subset {1,...,r}`, let `F_U(q)` count the S-closed star states whose
leaf trace is exactly `U`, grading only the new objects.  Deleting all `M_a`
from an old state gives

```text
R_S(T;q)
 = R_S(B;q)/(1+q)^r * sum_U q^|U| F_U(q)
 = R_S(B;q)/(1+q)^r * R_S(kQ_r;q).                   (3.1)
```

The split Dynkin star is hereditary and its Q and S profiles agree.  Combining
(2.3) and (3.1) gives

```text
R_S(T;q)=K_r(q)R_S(B;q).                             (3.2)
```

If an old injective root `I` satisfies (0.4), none of the free coordinates is
`I`.  The same toggles therefore act inside the rooted filter, and (3.1)--
(3.2) give

```text
Phi_S(T,I;q)=K_r(q)Phi_S(B,I;q).                     (3.3)
```

The small-star profiles recorded in
`2026-07-11-1726-source-sink-peeling-cage.md`, equations (3.2)--(3.3), give

```text
K_1=[3]_q,
K_2=[3]_q(1+q^2),
K_3=[6]_q(1+q^2)^2,                                  (3.4)
```

which proves (0.2)--(0.3) and (0.5).

## 4. Survival of the legal pair

Let `(P,I)` be legal over `B`:

```text
P=e_iB,       I=D(Be_j),       rad P isomorphic to I/soc I.  (4.1)
```

The inflated `P` remains projective over the source extension.  Condition
(0.4) makes the inflated `I` injective.  Explicitly, given a monomorphism of
triples and a map from its source to `I`, extend the old component using
`B`-injectivity; the compatibility obstruction is a map `M->I`, hence
vanishes by (0.4).  This is the same lifting argument as in
`2026-07-11-2157-marked-simple-attachment-no-go.md`, now applied to the direct
sum `M`.

The old radical of `P` and the old socle quotient of `I` are unchanged.
Thus (4.1) remains true over `T`, proving legality and completing the star
theorem.  Vector-space duality proves the coextension version.

## 5. Disconnected legal pairs already contain global OP

Let `C` be any split basic representation-finite algebra and let `H` be any
fixed representation-finite algebra with a legal pair `(P_H,I_H)` and common
nonzero rooted polynomial

```text
rho_H(q)=Phi_Q(H,P_H;q)=Phi_S(H,I_H;q).               (5.1)
```

For the direct product `B=C times H`, closure systems are Cartesian products,
so

```text
Phi_Q(B,P_H;q)=R_Q(C;q)rho_H(q),
Phi_S(B,I_H;q)=R_S(C;q)rho_H(q).                      (5.2)
```

Since `Z[q]` is an integral domain and `rho_H` is nonzero, polynomial rooted
equality in (5.2) holds exactly when OP holds for `C`.  At `q=1`, the common
positive integer `rho_H(1)` cancels, so the same statement holds for weak OP.

One may take `H` to be semisimple with a zero-heart pair.  More decisively,
one may take the connected nonzero-heart control

```text
H=k(i -> u -> j)/(the length-two path),               (5.3)
P_H=P_i,       I_H=I_j,
rad P_i=S_u=I_j/soc I_j.                             (5.4)
```

Its two rooted totals are both `6`, as calculated explicitly in
`2026-07-11-2117-relative-heller-core-and-nakayama-obstruction.md`.
Thus excluding zero hearts does not weaken the product reduction.

Equations (5.1)--(5.2) prove the first part of the legal-rooted circularity
theorem.  In the terminology of the session contract, the unrestricted
legal-pair theorem is an equivalent reduction, not a smaller rejection
lemma.

## 6. Connected nonzero-heart reduction

Now let `C` be connected and suppose it has a split simple injective `M_C`.
Use `H` from (5.3), and let `S_i` be its simple at the source `i`.  Then

```text
M_H=S_i is split simple injective,
Hom_H(M_H,I_H)=0.                                    (6.1)
```

Put

```text
B_0=C times H,       M=M_C direct-sum M_H,
T=B_0[M].                                             (6.2)
```

This is the `r=2` star bridge.  Its new source has one arrow into each old
component, so `T` is connected.  Sections 1 and 4 show that it is
representation-finite and that the old pair `(P_H,I_H)` remains legal with
the same nonzero heart `S_u`.  Equations (0.5) and (5.2) give

```text
Phi_Q(T,P_H;q)=L_2(q) R_Q(C;q) rho_H(q),
Phi_S(T,I_H;q)=L_2(q) R_S(C;q) rho_H(q).              (6.3)
```

Consequently rooted equality for this connected legal pair is equivalent to
OP for `C`.  At `q=1`,

```text
L_2(1)=6,        rho_H(1)=6,                         (6.4)
```

so the two rooted totals differ by exactly

```text
36 ( |L_Q(C)| - |L_S(C)| ).                          (6.5)
```

The dual coextension construction applies when `C` has a split simple
projective.  Every split basic acyclic algebra has both a source and a sink in
its ordinary quiver, hence a split simple injective and a split simple
projective in the right-module convention.  This proves the connected clause
of the circularity theorem.

The genuinely smaller connected residue is therefore not merely
"connected, nonzero heart."  Any independent legal-rooted theorem must at
least exclude the semisimple star-bridge decomposition above; otherwise it
already contains weak OP for the full acyclic representation-finite class.

## 7. Adversarial audit

1. **Direct sums.**  Sections 2--3 use trace and joint-kernel criteria.  The
   key surjectivity argument (2.2) rules out mixed generation by an old sum;
   no single-module quotient oracle is substituted.
2. **Field scope.**  The result is over an arbitrary field for split basic
   algebras, with `End(M_a)=k` stated explicitly.  Only split Dynkin stars of
   types `A2,A3,D4` enter.
3. **Legality.**  The Hom-orthogonality (0.4), injectivity of the old root, and
   the unchanged radical/socle quotient are all checked.  Equality of mere
   dimensions is not used.
4. **Connectedness.**  In Section 6 the new source has nonzero arrows to both
   old components, so the constructed algebra really is connected; the marked
   heart remains nonzero.
5. **Equivalent-strength warning.**  Equations (5.2) and (6.3) explicitly
   retain the unknown factor `R_Q(C)-R_S(C)`.  They are recorded as a
   circularity theorem, not as progress toward proving that factor zero.

## Proposed ledger changes

1. Record the semisimple-injective star theorem as `proved/agent`: for
   `r<=3`, a source extension by a multiplicity-free sum of split simple
   injectives multiplies both profiles by `L_r`; under `Hom(M,I)=0`, it
   multiplies both legal rooted profiles by the same factor.  Record the dual
   coextension statement.
2. Record that the unrestricted legal-rooted theorem is equivalent-strength
   to OP/weak OP by the product reduction (5.2).
3. Record the sharper connected obstruction (6.3): even connected,
   nonzero-heart legal rooted equality contains OP/weak OP for every
   representation-finite split basic base with a simple injective or simple
   projective, including the full acyclic scope.
