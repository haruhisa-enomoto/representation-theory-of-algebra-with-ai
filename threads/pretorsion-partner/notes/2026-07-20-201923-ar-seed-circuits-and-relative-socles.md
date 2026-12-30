Date: 2026-07-20 20:19:23 JST
Agent: codex
Type: proof and certified computation
Strand: fixed-half AR-seed geometry

# AR-seed circuits and relative-socle separation

## Outcome

This note turns the seeded minimum-partner formula into a concrete circuit
calculus for one fixed first half.  The proof is valid for every
representation-finite finite-dimensional algebra over an arbitrary field; no
Dynkin type or quiver orientation is assumed.

Fix

```text
T=Gen M,
```

where `M` is the basic Gen-minimal generator, equivalently the direct sum of
the indecomposable split projectives of `T`.  Put

```text
t=t_T,
W=t(τM),
Z₀=T∩Cogen W,
B=ind Z₀,
E=ind T\B.
```

For `C⊆E`, define the contracted AR-seed closure

```text
c_W(C)=ind(T∩Cogen(W⊕add C))\B.                     (0.1)
```

For modules `U,X`, write

```text
r_U(X)=⋂{ker f:f:X→U}.
```

For `X,Y∈E`, define

```text
S_W(X)=soc r_W(X),
K_Y(X)=S_W(X)∩r_Y(X).                               (0.2)
```

Then `S_W(X)≠0`, and the central formula is

```text
X∈c_W(C)  ⇔  ⋂_{Y∈C}K_Y(X)=0,                      (0.3)
```

where the empty intersection is taken inside `S_W(X)`.  Thus every rooted
circuit is exactly a minimal zero-intersection family of actual submodules of
the relative socle `S_W(X)`.

Define the seed order by

```text
X≼_T Y  ⇔  X∈c_W({Y})  ⇔  K_Y(X)=0.                (0.4)
```

It is a partial order.  If `Φ_X` denotes the least partner of `T` containing
the seed `X`, then

```text
X≼_T Y  ⇔  Φ_X⊆Φ_Y.                                (0.5)
```

For the natural inclusion order on the partners of `T`, the following are
equivalent:

1. the fixed-`T` partner lattice is distributive;
2. `c_W` has no junction circuit;
3. collective cogeneration over `W` always has a one-seed witness;
4. `c_W(C)=↓C` for every `C⊆E`;
5. for every `X∈E`, all nonzero `K_Y(X)` have nonzero total intersection;
6. the fixed-`T` partner lattice is the order-ideal lattice
   `Idl(E,≼_T)`.

In particular,

```text
soc r_W(X) simple for every X∈E
⇒ the fixed-T partner lattice is distributive.       (0.6)
```

Every junction `(C,X)` satisfies the quantitative bound

```text
2≤|C|≤length(soc r_W(X)).                            (0.7)
```

There is a precise dual statement using the relative top
`top(X/t_V(X))` for `V=Q_N(τ⁻¹N)` when the second half
`F=Cogen N` is fixed.

## 1. The contracted geometry

The closure

```text
s_T(C)=ind(T∩Cogen(add C))       (C⊆ind T)
```

is the restriction of the submodule convex geometry to `ind T`.  The set
`B` is closed.  Moreover,

```text
s_T(B∪C)=ind(T∩Cogen(W⊕add C)).                      (1.1)
```

Indeed, `W∈add B`, since every indecomposable summand of `W` belongs to
`T∩Cogen W`.  Conversely, every member of `B` embeds into a finite direct sum
of copies of `W`.  Hence

```text
Cogen(add(B∪C))=Cogen(W⊕add C).                      (1.2)
```

Thus `(E,c_W)` is exactly the contraction of the restricted submodule convex
geometry at its closed base `B`.  Claims 42 and 59 identify its closed-set
lattice with the second-half partners of `T`, ordered naturally by inclusion.

The whole base, not only the indecomposable summands of `W`, is automatic.
If `Y∈B`, then

```text
r_W(X)⊆r_Y(X),
```

because an embedding `Y→W^n` detects every map `X→Y` componentwise.  Hence a
base object would contribute only the neutral factor
`S_W(X)∩r_Y(X)=S_W(X)` in (0.3).

## 2. The reject-socle formula

For a finite family `C`, componentwise detection of maps into direct sums
gives

```text
r_(W⊕add C)(X)=r_W(X)∩⋂_{Y∈C}r_Y(X).                (2.1)
```

For finite-dimensional modules,

```text
X∈Cogen U  ⇔  r_U(X)=0.                             (2.2)
```

For the reverse implication in (2.2), choose a basis of the finite-dimensional
space `Hom(X,U)` and use the associated evaluation map `X→U^n`.

Now put `R=r_W(X)` and

```text
L=R∩⋂_{Y∈C}r_Y(X).
```

Since `X∉Cogen W`, one has `R≠0` and `soc R≠0`.  A nonzero finite-length
submodule of `R` contains a simple submodule, necessarily inside `soc R`.
Therefore

```text
L=0  ⇔  soc R∩⋂_{Y∈C}r_Y(X)=0
     ⇔  ⋂_{Y∈C}K_Y(X)=0.                            (2.3)
```

Equations (2.1)--(2.3) prove (0.3).

A rooted `W`-circuit `(C,X)` is consequently characterized by

```text
X∈E\C,
⋂_{Y∈C}K_Y(X)=0,
⋂_{Y∈C'}K_Y(X)≠0 for every proper C'⊊C.             (2.4)
```

This uses the actual positions and multiplicities of simple submodules inside
`S_W(X)`.  Replacing them by a set of simple isomorphism types would lose
information, including over a non-algebraically-closed field.

## 3. Seed order and distributivity

Define `X≼_T Y` by (0.4).  Reflexivity and transitivity follow from closure.
If distinct `X,Y` forced one another, anti-exchange for the contracted convex
geometry over its empty closed set would be violated.  Thus `≼_T` is a
partial order.

The middle of the one-seed partner `Φ_X` is `add(B∪c_W({X}))`.  Hence

```text
Φ_X⊆Φ_Y
⇔ c_W({X})⊆c_W({Y})
⇔ X∈c_W({Y}),                                       (3.1)
```

which proves (0.5).  The forced object is below the forcing seed.  In the
ambient pretorsion lattice the fixed-`T` interval is reversed, so the same
order appears with the opposite variance there.

A rooted circuit is a **cone** when its stem has one member and a
**junction** when its stem has at least two members.  A finite convex
geometry has a distributive closed-set lattice exactly when it has no
junctions.  In the present geometry, absence of junctions is equivalent to

```text
X∈Cogen(W⊕add C)
⇒ X∈Cogen(W⊕Y) for some Y∈C                         (3.2)
```

for all `X∈E` and `C⊆E`.  To see this, choose a minimal subset of `C`
cogenerating `X` over `W`; unless `X` itself is chosen, it is a rooted
circuit, so in the absence of junctions it is a singleton.  Conversely, a
junction directly violates (3.2).

Condition (3.2) says exactly

```text
c_W(C)=⋃_{Y∈C}c_W({Y})=↓C.                          (3.3)
```

Thus the closed sets are precisely the order ideals of `(E,≼_T)`.  The
explicit isomorphism is

```text
F ↦ ind(T∩F)\B.                                     (3.4)
```

Its inverse sends an order ideal `I` to the unique partner

```text
F_I={U:t(U)∈add(B∪I)}.                              (3.5)
```

For the local version, put

```text
N_X={Y∈E:K_Y(X)≠0},
H_X=⋂_{Y∈N_X}K_Y(X),                                (3.6)
```

with `H_X=S_W(X)` if `N_X=∅`.  A junction rooted at `X` exists exactly when
`H_X=0`: one direction is immediate, and in the other direction a minimal
zero-intersection subfamily of the finite family in (3.6) has at least two
members.  Hence the exact local criterion is

```text
the fixed-T partner lattice is distributive
⇔ H_X≠0 for every X∈E.                              (3.7)
```

Equivalently, for each `X` there is a simple submodule of `S_W(X)` contained
in every nonzero `K_Y(X)`.

If `S_W(X)` is simple, every nonzero `K_Y(X)` equals `S_W(X)`, so (3.7) is
automatic at `X`.  This proves (0.6).  Since `r_W(X)` is a nonzero submodule
of `X`, simple `soc X` also forces simple `soc r_W(X)`.  Therefore the more
familiar but weaker sufficient condition is

```text
soc X simple for every X∈ind(T\Z₀)
⇒ the fixed-T partner lattice is distributive.       (3.8)
```

The exact criterion (3.7) is formally weaker than simple relative socles:
abstractly, a nonsimple semisimple module can have several nonzero submodules
with a common simple intersection.  It is not currently known whether such a
configuration is realizable by all the reject kernels of a distributive
fixed-half partner geometry.

## 4. Junction arity and the quotient dichotomy

Let `(C,X)` be a junction and abbreviate `K_Y=K_Y(X)`.  For each `Y∈C`,
minimality gives

```text
H_Y=⋂_{Z∈C\{Y}}K_Z≠0,
H_Y∩K_Y=0.                                          (4.1)
```

Choose a simple `L_Y⊆H_Y`.  If `Y≠Z`, then `L_Z⊆K_Y`, while
`L_Y∩K_Y=0`.  It follows that

```text
⊕_{Y∈C}L_Y ⊆ S_W(X).                                (4.2)
```

This proves the arity bound (0.7), over an arbitrary field.

There is also a useful quotient dichotomy.  Suppose `S_W(X)` is nonsimple.
Choose nonzero submodules `U,V⊆S_W(X)` with `U∩V=0`.  The diagonal map

```text
X→X/U⊕X/V                                           (4.3)
```

is monic.  Every indecomposable summand `Q` of the two targets is a proper
quotient of `X`, hence belongs to `T` and has smaller composition length.
Discard any summands in `B`; their embeddings into powers of `W` absorb them
into the automatic base.  A minimal subset of the remaining summands which
still cogenerates `X` over `W` gives exactly one of:

- a junction rooted at `X`, with a stem of proper quotients of `X`;
- a singleton `Q`, giving `X≺_T Q` with `length Q<length X`.

Consequently, if the fixed-`T` partner lattice is distributive, every `X`
with nonsimple relative socle has a strict upper element of smaller length in
the seed order.  In particular, every maximal element of `(E,≼_T)` has simple
relative socle.  “Strict upper element” is intentional: this argument does
not show that `Q` covers `X`.

## 5. Dual relative-top theorem

Fix a second half

```text
F=Cogen N,
```

where `N` is basic Cogen-minimal.  Put

```text
Q_N(X)=X/r_N(X),
V=Q_N(τ⁻¹N),
Z₀∨=F∩Gen V,
B∨=ind Z₀∨,
E∨=ind F\B∨.
```

For `X∈E∨`, set

```text
C_V(X)=X/t_V(X),
T_V(X)=top C_V(X),
J_Y(X)=image(t_Y(X)→C_V(X)→T_V(X)).                 (5.1)
```

Trace additivity gives

```text
t_(V⊕add C)(X)=t_V(X)+∑_{Y∈C}t_Y(X).                (5.2)
```

After quotienting by `t_V(X)`, Nakayama's lemma shows that (5.2) equals `X`
exactly when its image fills the top.  Therefore

```text
X∈Gen(V⊕add C)
⇔ ∑_{Y∈C}J_Y(X)=T_V(X).                             (5.3)
```

Thus dual rooted circuits are minimal spanning families of the actual
semisimple relative top.  For a fixed root `X`, a junction exists exactly
when the sum of all proper target images `J_Y(X)⊊T_V(X)` equals the whole
top.  Hence the natural fixed-`F` first-half partner lattice is distributive
exactly when

```text
∑{J_Y(X):J_Y(X)⊊T_V(X)} ⊊ T_V(X)                   (5.4)
```

for every `X∈E∨`.  In particular, simple `top(X/t_V(X))` for every nonbase
`X` is sufficient.  A dual junction rooted at `X` has stem size at most
`length T_V(X)`.

## 6. Computational discriminator and ordinary-socle warning

The exact read-only audit

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.py
```

checks all `2,108` fixed first halves in the three existing complete `GF(2)`
censuses.  It validates the explicit module models against stored dimension,
top, and socle vectors, and validates every base and singleton-seed closure
against the complete stored middle families.  The result is

```text
fixed first halves tested                         2,108
distributive fixed-T lattices                    1,840
all relative reject socles simple                1,840
mismatches                                           0.
```

This is `verified-computationally` only in the displayed scope.  It supports
the open converse to (0.6), but does not prove it.

Ordinary socles are demonstrably too coarse.  For the alternating hereditary
quiver

```text
1→2←3→4,
```

take

```text
T=Gen(P₃⊕S₁),
Z₀=add M₃₂.
```

The module `P₃` has `soc P₃=S₂⊕S₄`, but `W` basicizes to `M₃₂` and

```text
r_W(P₃)=S₄,
r_M₃₄(P₃)=S₂,
r_(W⊕M₃₄)(P₃)=0.                                   (6.1)
```

The diagonal representation map gives an explicit monomorphism
`P₃→M₃₂⊕M₃₄`.  After contracting the base, the only strict seed relation is

```text
P₃≼_T M₃₄.
```

The fixed-`T` lattice is the distributive lattice of order ideals of this
four-point seed poset.  Thus simple ordinary socles are sufficient by (3.8)
but not necessary; the relative reject socle correctly removes the branch
already handled by the automatic AR base.

## Audit and scope

Two independent proof audits checked the contraction, order variance,
reject-socle formula, total-intersection criterion, ideal-lattice inverse,
arity bound, quotient dichotomy, and dual relative-top statement.  The audits
also caught two necessary qualifications incorporated above:

- the proper quotient in the dichotomy is a strict upper element, not
  necessarily a cover;
- formal weakness of (3.7) does not by itself prove that simple relative
  socles are nonnecessary.

No representation-finiteness is used in the pointwise formulas (2.1)--(2.3),
but finiteness of `E` is used for the finite convex geometry, minimal circuit
families, and the order-ideal description as stated.  No algebraic-closure,
Dynkin, hereditary, or orientation hypothesis is used in the theorem.

## Canonical implications

- Record the theorem as a new `proved/agent` claim, with the bounded census
  agreement recorded separately as `verified-computationally`.
- Add the open converse—whether distributivity forces all relative reject
  socles to be simple—as a new structural discriminator for fixed-half
  lattices.
- Replace ordinary-socle heuristics by the relative reject socle
  `soc r_W(X)`, which removes exactly the part already separated by the
  minimum-partner base.
