Date: 2026-07-15T18:14:59+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: factor-ladders, restricted-representables, signed-morse-matching

# Restricted-representable radical-top gates imply bypass ladder neutrality

## Outcome

The two positive factor-ladder hypotheses `(OD)/(FS)` in the mandatory
bypass-frame theorem admit genuinely local sufficient conditions on restricted
representables.  They are checked in the factor category before enumerating
terminal packets.

For a base `C` not containing the optional nonwall leg `x`, put

```text
B = add(ind A - (C union {x})),
U = (mod A)/[B],
Ubar = U/[x],
P = direct sum of the original projectives belonging to C,
E = End_U(P)^op,
M_y = U(P,y),
N_y = [x](P,y) subset M_y,
J = rad E.
```

Then the two one-boundary conditions

```text
v_x M_x subset J M_b,                                  (RT-OD)
ker(g_x : M_a -> M_x) subset J M_a                    (RT-FS)
```

imply `(OD)` and `(FS)`, respectively, for the AR frame

```text
a --(g_x,g_z)--> x+z --(v_x,v_z)--> b.
```

The first condition propagates from the single successor `b` to every old
target: unique left-almost-split factorization through `v_x` gives

```text
N_w subset J M_w                                      (all old w).   (1)
```

Nakayama then says that killing `x` cannot erase the entire nonzero
restricted representable at any old `w`.  The second condition says that if
`x` is invisible from the old wall, then `M_a=J M_a`, hence `M_a=0` by
Nakayama; this is frame-shadowing.

On the complete Kupisch `(2,3,4,3)` frame slices, `(RT-OD)` and `(RT-FS)`
hold on all `100/104` Q/S bases.  This is strictly sharper on those controls
than literal mesh annihilation, which holds on only `72/76` bases, and
componentwise monicity of `M_a -> M_x`, which holds on only `82/92` bases.
At the `kC3/J^3` mask-`459` obstruction, `(RT-OD)` fails exactly at `b=8`:
the one-dimensional `x`-trace is an `E`-top class, not a radical class.

No universal terminal reversal, weak OP theorem, or graded OP theorem is
claimed.

## 1. Factor-Hom dictionary at a toggle

The positive factor-ladder dictionary was independently rechecked here in the
form needed for the proof.  For the top packet `C union {x}`, the killed
subcategory is `B`, so a nonprojective survivor `y` reaches the surviving old
projective wall exactly when

```text
M_y = U(P,y) != 0.                                      (2)
```

Indeed the radical-layer theorem for the finite artinian factor tau-category
`U` says that an old projective occurs in a positive ladder layer at `y`
exactly when the corresponding factor Hom is nonzero.  For the base packet
`C`, the factor category is `Ubar=U/[x]`, and

```text
Ubar(P,w) = M_w/N_w,             w in C.                (3)
```

The optional coordinate is nonwall, so the old source object `P` is the same
on both sides.  Consequently

```text
w in Dead(C union {x})  iff M_w=0,
w in Dead(C)            iff M_w/N_w=0.                  (4)
```

Thus `(OD)` is exactly support preservation under the quotient maps

```text
M_w -> M_w/N_w,                  w in C.                (5)
```

This already corrects a possible handedness error: the top category is `U`,
while the base death is computed in `U/[x]`, and the sources are the old
projectives, not all projectives of the top packet.

There are two algebraic readings of (5).  For nonzero `M_w`, ordinary support
preservation is equivalent to

```text
N_w != M_w.                                             (6)
```

Since `N_w` is an `E`-submodule, Nakayama gives the equivalent top-escape
condition

```text
N_w + J M_w != M_w.                                    (TE)
```

Indeed equality in `(TE)` would give
`M_w/N_w = J(M_w/N_w)`, hence `M_w/N_w=0`; the converse is immediate.
Therefore `(TE)` is a tool-bearing reformulation of `(OD)`, not an
independent solution of it.  The stronger condition

```text
N_w subset J M_w                                       (RC)
```

is not equivalent: it says that the entire top of `M_w` survives.  The point
of `(RT-OD)` is that one boundary inclusion at `b` forces `(RC)` for every old
target.

For `(FS)`, observe that `M_x=0` forces `N_a=0`, because every map in `N_a`
starts with a map `P->x`.  Hence

```text
(FS) iff (M_x=0 implies M_a=0)
     iff (M_a != 0 implies M_x != 0).                   (7)
```

This support implication is exactly equivalent to `(FS)`; the radical-kernel
gate below is the stronger one-map certificate.

## 2. Radical-top bypass theorem

### Theorem 2.1

Let `U` be a Hom-finite Krull--Schmidt factor of a finite module category,
let `P` be a finite old-wall object, and put `E=End_U(P)^op`.  Let

```text
a --(g_x,g_z)--> x+z --(v_x,v_z)--> b                  (8)
```

be a surviving AR mesh.  Assume every map `x->w` to an old indecomposable
`w != x` factors through `v_x`.  This holds when `v_x` is the unique component
of the minimal left almost-split map out of `x`; it also follows directly from
the unique ambient successor in a bypass frame, because `b` survives the
factor.

1. If `(RT-OD)` holds, then

   ```text
   [x](P,w) subset J U(P,w)                            (9)
   ```

   for every old `w`.  In particular `(OD)` holds.
2. If `(RT-FS)` holds, then `(FS)` holds.

### Proof

Write `M_w=U(P,w)`.  Precomposition makes every `M_w` a finite left
`E`-module, and postcomposition by a morphism `s:w->w'` is `E`-linear.

For (1), an element of `[x](P,w)` is a sum of composites

```text
P --f--> x --h--> w.
```

The factorization hypothesis writes `h=s v_x` for some `s:b->w`.  Thus

```text
h f = s(v_x f).
```

Condition `(RT-OD)` puts `v_x f` in `J M_b`, and the `E`-linear map
`s_*:M_b->M_w` sends `J M_b` into `J M_w`.  This proves (9).  If `M_w` is
nonzero, Nakayama makes `J M_w` a proper submodule.  Hence `[x](P,w)` cannot
equal `M_w`, so `M_w/[x](P,w)` is nonzero.  Equations (4)--(5) give `(OD)`.

For (2), suppose `M_x=0`.  Then the map `g_x:M_a->M_x` is zero and its kernel
is all of `M_a`.  Condition `(RT-FS)` yields

```text
M_a subset J M_a.
```

The reverse inclusion is automatic, so Nakayama forces `M_a=0`.  Equation
(7) gives `(FS)`.  QED

### Corollary 2.2 (literal mesh condition)

The stronger boundary condition

```text
v_x M_x=0                                               (10)
```

implies `(RT-OD)`.  If evaluation of the AR mesh (8) at `P` is exact at
`M_x+M_z`, then (10) is equivalent to

```text
g_x : ker(g_z:M_a->M_z) -> M_x  is surjective.          (MK)
```

Indeed `(MK)` and the mesh relation give `v_x M_x=0`.  Conversely, if
`v_x f=0`, exactness puts `(f,0)` in the image of `(g_x,g_z)`, producing a
preimage in `ker g_z`.

Similarly, injectivity of `g_x:M_a->M_x` implies `(RT-FS)`.  The computation
below shows why these literal zero/monic conditions are too strong even on
the successful Kupisch toggle: their kernels and images need not vanish, but
they live entirely in the old-wall radical.

## 3. Exact Kupisch and `kC3/J^3` audit

The permanent verifier and paired records are

```text
experiments/op-invariance/factor_hom_bypass_top_gates.py
data/op-invariance/factor_hom_bypass_top_gates.json
results/op-invariance/factor_hom_bypass_top_gates.md
```

run by

```text
uv run python experiments/op-invariance/factor_hom_bypass_top_gates.py
```

It constructs the named thin uniserial modules, computes their exact `GF(2)`
Hom spaces, divides by the full ideals generated by the killed objects, and
computes `J(E)M_w`.  All ambient Hom spaces in these controls have dimension
at most one.  On every tested base, the surviving old projectives remain
pairwise nonisomorphic and have scalar endomorphism rings in `U`; consequently
`J(E)M_w` is exactly the span of composites through distinct old-wall
projectives.  The opposite shore is computed as
`Hom_(A^op)(s,t)=Hom_A(t,s)`, with original injective envelopes serving as
opposite projective covers.

The exact counts are

| condition | Kupisch Q | Kupisch S |
|---|---:|---:|
| full-zone wall frame bases | 100 | 104 |
| literal `v_x M_x=0`, equivalently `(MK)` | 72 | 76 |
| full faithfulness on every `U(P,w)->Ubar(P,w)` | 72 | 76 |
| componentwise monicity `M_a->M_x` | 82 | 92 |
| `(RT-OD)` | 100 | 104 |
| `(RT-FS)` | 100 | 104 |
| all-target radical containment `(RC)` | 100 | 104 |
| top escape `(TE)`, hence `(OD)` | 100 | 104 |
| `(FS)` | 100 | 104 |

Thus the radical gates are the first one-boundary categorical conditions in
this lineage that certify every named Kupisch frame base.  On the 28 Q bases
where literal annihilation fails, the lost `P_3` component at target `9` is
replaced by an old-wall `P_2` top witness; on 16 of those bases the lost
`P_3` component at target `1` also has `P_1/P_2` witnesses.  Algebraically,
the killed component is not zero but lies in `J(E)M_w`, exactly as Theorem 2.1
requires.

For the actual `kC3/J^3` obstruction, retain the old source wall
`P=P_0+P_1` in

```text
U=(mod A)/[4,5],        C=459,        x=2,        b=8.
```

The verifier obtains

```text
dim U(P_0,b)=1,
Ubar(P_0,b)=0,
[x](P_0,b)=U(P_0,b),
J(E)M_b=0,
rank(v_x:M_x->M_b)=1.                                (11)
```

Hence `(RT-OD)`, `(RC)`, and `(TE)` all fail.  This failure occurs even if
one artificially holds the old wall fixed; in the actual toggle, `x=P_2` is
itself the new projective and is the projective cover of `b`, making the
revival even more transparent.  The `(RT-FS)` condition still holds, so the
witness sharply obstructs old-death invariance rather than frame-shadowing.

## 4. Status and adversarial audit

- **Proved/agent:** Theorem 2.1 and Corollary 2.2 at the stated finite
  Hom-factor/left-almost-split scope.  The proof uses the factor-Hom dictionary,
  `E`-linearity, and Nakayama; it does not enumerate ladders or terminal cells.
- **Verified computationally:** `(RT-OD)/(RT-FS)` on exactly the `100/104`
  complete Kupisch Q/S frame slices; literal conditions on exactly `72/76`
  and `82/92`; the radical-top failure (11) at the fixed `kC3/J^3` mask `459`.
- The exact top-escape formula `(TE)` is equivalent to `(OD)` at a live
  target.  It remains useful as an `E`-top formulation, but is not counted as
  progress by renaming.  The new mathematical content is the strictly stronger
  propagation `(RT-OD) => (RC)` from the single boundary `b`, together with
  the radical-kernel FS certificate.
- The theorem does not say every mandatory bypass satisfies the two radical
  gates.  It isolates the next categorical target: derive the two inclusions
  from an exact/module-theoretic boundary hypothesis, or find the first actual
  nonwall bypass where an `x`-trace reaches the `E`-top.
- The theorem preserves the warning that a bare mesh is insufficient:
  `kC3/J^3` fails at the top, while exact translation incidence and seriality
  still hold.

## Proposed ledger changes

1. Extend row 70/O10 with the restricted-representable radical-top bypass
   theorem: `v_xM_x subset J(E)M_b` implies `(OD)` by unique-successor
   propagation, and `ker(g_x) subset J(E)M_a` implies `(FS)` by Nakayama.
2. Record the exact Kupisch discriminator: the two radical gates hold on all
   `100/104` Q/S bases, whereas literal mesh annihilation holds on only
   `72/76` and component monicity on only `82/92`.
3. Record the sharp `kC3/J^3` boundary: at mask `459`, the nonzero trace
   `U(P_0,b)=[x](P_0,b)` survives in the `E`-top, so the OD radical gate fails;
   the FS radical-kernel gate still holds.
4. Keep top escape active as a tool-bearing equivalent formulation, not
   completion: `N_w+J(E)M_w!=M_w` is equivalent to the support part of `(OD)`.
   The genuine next mechanism is to force the stronger single-boundary radical
   inclusions from categorical data without packetwise Hom enumeration.
