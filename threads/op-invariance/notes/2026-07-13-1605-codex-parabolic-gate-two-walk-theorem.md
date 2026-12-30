Date: 2026-07-13 16:05 JST
Agent: codex
Type: proof

# The parabolic gate theorem: arbitrary overlap orientations and arbitrary two-walk arms

## 0. Outcome

Let `eta` be an arbitrary orientation of the path on
`z_1,...,z_e`.  Attach an entering path of length `k>=1` and a leaving
path of length `m>=1` at the terminal overlap vertex `z_1`, with boundary
arrows

```text
y_1 -> z_1 -> w_1,
```

and impose the single dead-turn relation

```text
(y_1 -> z_1 -> w_1)=0.                                  (0.1)
```

The internal orientations of the two exterior arms may be arbitrary.  There
are no other relations.

> **Arbitrary-overlap two-walk theorem.**  Over an algebraically closed
> field, every algebra above satisfies graded OP, and
>
> ```text
> R_Q(A;q)=R_S(A;q)
>   =[e+k+1]!_q [e+m+1]!_q/[e+1]!_q.                    (0.2)
> ```

This simultaneously extends the uniform-overlap theorem
`2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md`
and the arbitrary-overlap one-step type-`D` atom
`2026-07-13-1525-codex-arbitrary-overlap-one-step-tbi.md`, with its
mandatory marked-word repair
`2026-07-13-1107-codex-arbitrary-overlap-dn-proof-independent-audit.md`.
The new mechanism is an exact **parabolic gate lemma**: after deleting all
entering-arm strands from an ORT sorting network, the resulting overlap
state need not be the literal restriction state, but the two states admit
exactly the same leaving-arm exterior subsets, for every leaving-arm length.

## 1. Lines, states, and the exact gluing formula

First equiorient the entering arm toward the overlap and the leaving arm
away from it:

```text
y_k -> ... -> y_1 -> z_1,       z_1 -> w_1 -> ... -> w_m. (1.1)
```

Write `H` for the hereditary overlap line, `U_k` for the hereditary line
consisting of the entering arm and `H`, and `V_m` for the hereditary line
consisting of `H` and the leaving arm.  The two maximal strings of `A` are
exactly `U_k,V_m`; every indecomposable is an interval on one of them and
their common indecomposables are exactly `ind H`.

I independently rechecked the specialized two-walk Gluing Lemma used here.
Restriction of a quotient-closed category to either line is quotient-closed.
Conversely, for line categories agreeing on `ind H`, every cross-line map
has image supported on `H`; its indecomposable image summands are quotients
of the source, hence belong to the common overlap category.  Replacing all
cross-line components of an epimorphism by these overlap summands reduces it
to an epimorphism inside the target line.  This handles epimorphisms from
arbitrary finite direct sums and proves

```text
L_Q(A)=L_Q(U_k) times_(L_Q(H)) L_Q(V_m).                  (1.2)
```

For `E in L_Q(H)`, define the literal exterior-support system

```text
Sigma_m(E)={T subset ind(V_m)-ind(H): E union T in L_Q(V_m)}.  (1.3)
```

Thus, if `C in L_Q(U_k)` has restriction `F=C intersect ind H`, its
contribution to the gluing sum is

```text
q^|C| sum_(T in Sigma_m(F)) q^|T|.                        (1.4)
```

Notice that `(1.3)` retains the exact exterior subsets, not only their
cardinalities or a scalar fiber polynomial.

## 2. Exact left-parabolic coordinates

Put

```text
W=S_(e+k+1),                 W_J=S_(e+1),
J={s_(k+1),...,s_(k+e)}.                                   (2.1)
```

ORT labels `L_Q(U_k)` by `w in W`.  In the complement convention,

```text
|C_w(U_k)|=D_k-ell(w),       D_k=binom(e+k+1,2).           (2.2)
```

Every `w` has the unique length-additive left-parabolic decomposition

```text
w=tilde(u) x,          u in W_J, x in ^J W,
ell(w)=ell(u)+ell(x).                                       (2.3)
```

In one-line notation, `u` is especially concrete: delete the values
`1,...,k` from `w` and subtract `k` from the remaining values.  This is the
standardized pattern of the terminal `e+1` values.  Sorting those terminal
values into increasing order removes exactly their internal inversions, so
the inversion partition also gives a direct proof of the length equality in
`(2.3)`.

Let

```text
F_w=C_w(U_k) intersect ind H,       E_u=C_u(H).            (2.4)
```

Generally `F_w != E_u`; the failure already occurs for a mixed three-vertex
overlap.  Pointwise restriction transport is therefore false.  The exact
replacement is the following.

> **Parabolic gate lemma.**  For every orientation `eta`, every `k,m>=0`,
> and every decomposition `(2.3)`,
>
> ```text
> Sigma_m(F_w)=Sigma_m(E_u).                               (PGL)
> ```
>
> Here `m=0` means the tautological overlap line.  Equality in `(PGL)` is
> literal equality of sets of exterior root subsets.  In particular it is
> graded and is stronger than equality of normalized restriction fibers.

## 3. Proof of the parabolic gate lemma

### 3.1 ORT as a root-labelled sorting network

For type `A`, take the `c`-sorting reduced word for `w_0` used by ORT and
draw its adjacent-comparator wiring diagram.  Its slots are labelled by the
positive roots: the crossing of initial wires `a` and `b+1` is the interval
root `[a,b]`.  On input `w`, activate a comparator exactly when the
corresponding left simple reflection decreases length.  The activated slots
are the missing ORT modules, so the **unactivated** slots are `C_w`.

The equioriented entering arm permits the compatible Coxeter word, up to
commuting letters,

```text
c(U_k)=d^[k] (s_k s_(k-1) ... s_1),                       (3.1)
```

where `d` is the compatible word for the oriented overlap and `d^[k]`
shifts all indices by `k`.  Delete the first `k` initial wires and every
slot incident with one of them.  The input left on the terminal wires is
precisely the standardized pattern `u` in `(2.3)`.  Zipping the deleted
strands out of the diagram leaves the `d`-sorting network for `u`.

The important point is that zipping can change the activated status of
overlap slots.  Those changes turn `F_w` into `E_u`.  We must show that each
change is invisible from the oppositely attached leaving arm.

### 3.2 The complete rank-two table

Every nontrivial zipper move is the type-`A_2` braid

```text
121 <-> 212.                                               (3.2)
```

Let `a` be the root on the exterior strand, `b` the overlap root, and
`h=a+b` the mixed root.  The root orders of the two words are respectively

```text
121: (a,h,b),                    212: (b,h,a).             (3.3)
```

Running the six possible relative input orders through the conditional
comparators gives the following complete table of **kept** roots:

| input order | kept for `121` | kept for `212` |
|---|---|---|
| `123` | `{a,h,b}` | `{a,h,b}` |
| `132` | `{a,b}` | `{a,h}` |
| `213` | `{h,b}` | `{a,b}` |
| `231` | `{b}` | `{b}` |
| `312` | `{a}` | `{a}` |
| `321` | `empty` | `empty` |

Equivalently, the activated-bit rows are

```text
121: 000,010,100,110,011,111,
212: 000,100,010,011,110,111.                              (3.4)
```

On the leaving side the local word is `212`: its boundary comparator occurs
before the overlap comparator.  Projection to the exterior roots `{a,h}`
has the exact paired fibers

```text
exterior {a,h}:   {a,h,b} <-> {a,h},
exterior {a}:     {a,b}   <-> {a},
exterior empty:   {b}     <-> empty,
exterior {h}:     no state.                               (3.5)
```

Thus the overlap coordinate `b` may change under the `121` zipper, but the
complete set of compatible exterior selections in the opposite `212` tile
is unchanged.  Table `(3.4)` also records the carrier state entering and
leaving the tile, so this is a correspondence of conditional sorting
states, not merely an equality after summing six cases.

### 3.3 Composition, all leaving-arm lengths, and braid-order independence

Follow one deleted entering wire through the diagram.  Commuting it past a
disjoint comparator changes nothing.  Passing it through an adjacent
overlap comparator uses `(3.2)` and changes the overlap state by exactly one
of the paired moves `(3.5)`.  The outgoing carrier state in `(3.4)` is the
incoming state for the next tile.  Induction along the wire therefore zips
it out while preserving the literal leaving exterior subset.  Repeat for
the `k` deleted wires.  The surviving input pattern is `u`, so the final
overlap state is exactly `E_u`; the initial one is `F_w`.  This proves
`(PGL)` for a one-vertex leaving arm.

For a longer leaving arm, attach its strands one at a time.  Roots supported
entirely on the leaving arm never enter a zipper tile and are fixed.  For
each new leaving strand, the roots in a tile are again its exterior root
`a`, the same overlap root `b`, and the crossing root `h`; `(3.5)` fixes the
selection of `a,h` simultaneously.  Induction on the number of leaving
strands therefore preserves **every** exterior root selection, including
all crossing layers, while roots from earlier layers remain fixed.  This
proves `(PGL)` for every `m`.

Finally, the result is independent of the order in which strands are
zipped.  Conditional comparators are the standard 0-Hecke operators: they
satisfy the disjoint commutation and braid relations.  Any two strand-
deletion orders are connected by these local moves; commutations fix all
labels and the complete six-row table shows that a braid fixes the exterior
trace relation.  Both orders end with the standardized terminal pattern
`u`.  Hence their composites may give different intermediate overlap
states, but they give the same final state and preserve the same literal
exterior subset throughout.  This completes the proof of the parabolic gate
lemma.

## 4. The factorial factorization

Use `(1.4)`, `(2.3)`, and `(PGL)`:

```text
R_Q(A;q)
 = sum_(u in W_J) sum_(x in ^J W)
     q^(D_k-ell(u)-ell(x))
       sum_(T in Sigma_m(E_u)) q^|T|.                      (4.1)
```

Put

```text
D_0=binom(e+1,2),       Delta=D_k-D_0=max{ell(x):x in ^J W}. (4.2)
```

The exponent splits exactly as

```text
D_k-ell(u)-ell(x)
 =(D_0-ell(u))+(Delta-ell(x)).                             (4.3)
```

The first term is `|E_u|`.  Therefore the `u,T` sum is the ordinary ORT
profile of the hereditary leaving line:

```text
sum_u q^(D_0-ell(u)) sum_(T in Sigma_m(E_u))q^|T|
 =R_Q(V_m;q)=[e+m+1]!_q.                                  (4.4)
```

The finite parabolic quotient is palindromic, so

```text
sum_(x in ^J W) q^(Delta-ell(x))
 =P_W(q)/P_(W_J)(q)
 =[e+k+1]!_q/[e+1]!_q.                                    (4.5)
```

Multiplying `(4.4)` and `(4.5)` proves the Q formula `(0.2)`.  This is a
genuine rank-one interface eigenvector: the leaving exterior-support
functional is constant on each parabolic gate class, and the entering arm
contributes only the parabolic Poincare quotient.

## 5. Arbitrary arm senses and the opposite side

The full terminal-fiber orientation wash was independently audited in
`2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md`.
Changing orientations strictly inside either exterior arm, while fixing the
overlap and its attachment arrow, preserves every exact graded restriction
fiber.  Applying it separately to `U_k,V_m` transports the equioriented Q
formula above to arbitrary internal arm senses.

The literal opposite algebra has the same form after swapping the two arm
lengths, reversing all overlap arrows, and reversing the internal arm
senses.  The overlap orientation is still arbitrary, so the Q theorem
applied to `A^op` gives

```text
R_S(A;q)=R_Q(A^op;q)
 =[e+m+1]!_q[e+k+1]!_q/[e+1]!_q=R_Q(A;q).                 (5.1)
```

No isomorphism between a reference algebra and its opposite is assumed.

## 6. Exact bounded certificate and scope

The proof is unbounded.  An independent exact ORT certificate is retained
in

```text
experiments/op-invariance/parabolic_gate_twowalk_certificate.py
data/op-invariance/parabolic_gate_twowalk_certificate.json
results/op-invariance/parabolic_gate_twowalk_certificate.md.
```

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/parabolic_gate_twowalk_certificate.py
```

It checks all 15 overlap orientations on at most four vertices, every
`0<=k<=2`, and `1<=m<=2`: 90 exact contractions.  For every direct ORT
label it compares the literal leaving exterior-support sets over `F_w` and
`E_u`; there are zero gate failures, and every graded profile matches
`(0.2)`.  This is a control, not proof input.

For sufficiently long arms and a mixed overlap, the ordinary trivalent graph
is not Dynkin.  Mixed internal arm turns can also give indegree two on both
`A` and `A^op`.  Hence the theorem is not subsumed by the Dynkin-factor,
in-degree-one, branch-separated, shared-arrow, uniform-overlap, or one-step
rows.  It proves the full two-maximal-walk terminal-overlap sector of the
uncrossed nerve formula.  It does not cover three or more maximal walks,
nonterminal/common-middle overlaps, self-overlaps, or crossing nerves.

All ORT uses are in the algebraically closed Dynkin type-`A` scope.  Direct
sums are handled by the exact ORT closure systems and by the independently
rechecked gluing argument in Section 1.  The ORT complement grading is
explicit in `(2.2)` and `(4.3)`.

## Proposed ledger changes

None without owner instruction.  If later recorded, add the arbitrary-
overlap two-walk theorem `(0.2)` as `proved/agent`, with the parabolic gate
lemma as the load-bearing mechanism, and cite this note plus the existing
terminal-fiber wash audit and the exact certificate above.
