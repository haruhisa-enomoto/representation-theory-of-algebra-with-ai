Date: 2026-07-14T18:47:46+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: primitive suspended hook; projective-marker current; rank-changing contact incidence

# The remaining two-marker current is a rank-changing color residue

## 1. Outcome

Continue the generic clean six-role packet from the 18:37 note:

```text
d -> p -> s -> q -> a -> x,
tau(s)=d,       tau(x)=q,
p,q Q-projective,       a Q-injective,              (1.1)

W={p,s,q,a,x},       G={p,s,q,a}.                   (1.2)
```

The earlier once-only allocation has already spent

```text
N_W=-1/6([p]+[q]+[pq]),
+1/2[pqa]_Q,       +1/2[psq]_Q.                    (1.3)
```

Here `N_W+[pqa]/2=partial J_a`, while `[psq]_Q/2` is paired with the
left primitive S atom.  None of the cells in (1.3) is reused below.

The complete unallocated marker-window current is

```text
R_W=
 +1/6[ps;Q,x:S]+1/6[qa;Q,x:L]
 -1/6[qa;S,x:S]-1/2[sqa;S,x:S].                    (1.4)
```

The central four-role reflection pairs the first and third terms of (1.4)
once-only:

```text
[ps;W]_Q  <----central flag---->  [qa;W]_S.         (1.5)
```

Both have weight `1/6`, raw opposite signs, one available continuation,
and endpoint color `x:S`.  After this cancellation, the exact raw residue is

```text
C_W=+1/6[qa;W]_Q^{x:L}
    -1/2[sqa;W]_S^{x:S}.                            (1.6)
```

This is a genuine rank-changing and color-changing contact packet: its
bases have ranks two and three, its coefficients are `+1/6,-1/2`, and its
endpoint colors are `L,S`.  It is not any existing matched-wall,
primitive-`H_sus`, exterior-pair, or marker-cone current.

The S cell has the actual unique cover

```text
e_S=[sqa->G]_S,       x:S->S.                       (1.7)
```

Therefore

```text
C_W=+(1/2)partial e_S+E_W,                          (1.8)

E_W=+1/6[qa;W]_Q^{x:L}
    -1/2[G;W]_S^{x:S}.                              (1.9)
```

The Q rank-two cell cannot be lifted without using its unique cover
`qa->pqa`, whose top `pqa` is already owned by `J_a`.  Thus (1.9) is the
minimal support-labelled residue compatible with the previous allocation.
It has augmentation `-1/3`, so no chain internal to this marker window can
close it.  A global differential must import `+1/3` through a new contact or
claimant packet.

## 2. Complete remaining availability and color table

The complete Q family on `W` is

```text
empty;
p,q;
ps,pq,qa;
psq,pqa;
G.                                                   (2.1)
```

The 18:37 allocation removes the negative marker triple, `pqa`, and `psq`.
Exactly two nonzero Q cells remain:

| Q base | available role | endpoint `x` color | coefficient |
|---|---|---|---:|
| `ps` | `q` | `S` | `+1/6` |
| `qa` | `p` | `L` | `+1/6` |

The color difference is forced by the factor word

```text
x,a,(q-tau(x))_+=0.                                 (2.2)
```

At `ps`, the predecessor `a` of `x` is absent, so `x` is inaccessible and
has color `S`.  At `qa`, the word (2.2) is exposed, so `x` is rooted but
killed and has color `L`.

The complete S family, in the same Q role labels, is

```text
empty < a < aq=qa < aqs=sqa < aqsp=G.              (2.3)
```

The role `x` is inaccessible from the S root `a`: the Q arrow `a->x`
reverses to `x->a`, not to a path from `a` to `x`.  Hence `x:S` throughout
the S family.  Its nonzero cells are

| S base | available role | endpoint `x` color | coefficient in `K_S` |
|---|---|---|---:|
| `qa` | `s` | `S` | `+1/6` |
| `sqa` | `p` | `S` | `+1/2` |

Subtracting the S current gives exactly (1.4).  Every unallocated weighted
cell of the complete Q and S marker families occurs in that equation.

## 3. The unique same-color `1/6` pairing

On the central four-role path

```text
p -> s -> q -> a,                                   (3.1)
```

Q/S reversal exchanges the two rooted end prefixes

```text
ps  <->  aq=qa.                                     (3.2)
```

The full marker support `W`, the outside role `x`, and the six-role fence
label are retained.  Both bases in (3.2) have one available role and weight
`1/6`, and Section 2 shows that `x:S` on both.  Conversely, these are the
only remaining opposite-sign cells of equal weight and equal color.  Thus
(1.5) is the unique color-preserving raw pairing internal to the marker
window.

There is one ownership qualification.  In the full left primitive window
`D`, the incoming S seat is also based at `qa`.  The definition of the
primitive excess `Omega_H` removes that `1/6` seat into the already separate
endpoint-transport sector before the 18:37 raw-atom pairing.  Equation (1.5)
is once-only under that established convention.  If the incoming `D` seat
has not already been assigned, then `[ps;W]_Q` has two possible S claimants,
one in `D` and one in `W`; full labels expose the conflict but do not choose
an owner.  In that enlarged packet, a claimant differential is still needed.

## 4. Why the residual is not an existing local primitive

### 4.1 Not another marker cone

Both exact marker cones require the common negative triple `N_W`.  The
alternative cone `J_a` has already spent `N_W` and `pqa`; the other cone
would spend `N_W` and the already paired `psq`.  Reusing either is forbidden.

The Q cell `qa` has the unique upward cover

```text
qa -> pqa.                                          (4.1)
```

There is no alternate Q Hasse path avoiding the allocated top.  Thus it is
locally terminal relative to the exact-once decomposition.

### 4.2 Not the matched-wall primitive

The matched-wall packet has the signed shape

```text
-1/6[qa]-1/3[Pq]+1/2[Pqa].                          (4.2)
```

Our surviving `qa` has the opposite sign `+1/6`, its color is already `L`,
and both the `Pq` and `Pqa` owner cells in (4.2) are absent or allocated.
No relabelling preserving the six-role fence changes these facts.

### 4.3 Not a primitive suspended hook

The S seat `sqa` has coefficient `1/2`, but the omitted marker `x` remains
`S` even after the actual edge `sqa->G`.  A primitive suspended hook would
have the terminal transition `S->L`.  Hence (1.7) is an ordinary maximal
chain edge, not an `H_sus` hook birth.

Its natural same-weight reflected Q cell would be `psq`.  That cell is
already paired with the left primitive atom.  This is the exact claimant
collision which prevents a second `1/2` cancellation.

### 4.4 Not an exterior pair bridge

The exterior bridge has two rank-two pair seats with coefficients `+/-1/6`
and full rail/cap provenance.  Equation (1.6) has ranks two and three and no
second exterior pair role.  Supplying such a role would be genuinely new
contact data, not an instance of the proved bridge.

## 5. Minimal actual-Hasse reduction

The only unallocated upward edge from the negative `1/2` cell is (1.7).
With the convention `partial e_S=[G]-[sqa]`, one has

```text
-1/2[sqa]_S
 =+1/2 partial e_S-1/2[G]_S,                        (5.1)
```

which proves (1.8)--(1.9).  The terminal S occurrence in (1.9) retains

```text
support W,
base G,
side S,
outside role x,
color x:S,
both projective-marker and six-fence provenance.     (5.2)
```

The other endpoint retains the same support and fence but has

```text
base qa,
side Q,
color x:L,
available marker p.                                 (5.3)
```

Thus the terminal pair changes both rank and color.  It is not refuted by
the maximal-endpoint rank warning; rather, it is an explicit local source of
the rank-changing incidence that warning requires.

The augmentation calculation is decisive:

```text
epsilon(C_W)=epsilon(E_W)=1/6-1/2=-1/3.             (5.4)
```

Every ordinary Hasse boundary has augmentation zero.  Therefore no choice
of additional internal Hasse paths in `W` can close this packet, even if one
were willing to abandon the minimal reduction.

## 6. Exact `poset_n5_a` specialization

For `i=1,2`, put

```text
(d,p,s,q,a,x)=(3,i,13,0,8,12),
W_i={i,13,0,8,12},       G_i={i,13,0,8}.             (6.1)
```

After the 18:37 allocation, the full unallocated marker current is

```text
+1/6[i,13;W_i]_Q^{12:S}
+1/6[0,8;W_i]_Q^{12:L}
-1/6[0,8;W_i]_S^{12:S}
-1/2[0,8,13;W_i]_S^{12:S}.                          (6.2)
```

The first and third terms pair by (1.5).  Hence

```text
C_i=+1/6[0,8;W_i]_Q^{12:L}
    -1/2[0,8,13;W_i]_S^{12:S}.                      (6.3)
```

Using the actual S edge `[0,8,13]->G_i` gives

```text
C_i=+1/2 partial[0,8,13->G_i]_S
    +1/6[0,8;W_i]_Q^{12:L}
    -1/2[G_i;W_i]_S^{12:S}.                         (6.4)
```

The two supports `W_1,W_2` are distinct occurrences, so their residues are
not silently identified despite sharing the underlying Q base `{0,8}`.
Together they have augmentation `-2/3`.  Other supports in the full exact
control must provide the compensating current; the local marker packet does
not.

## 7. Closed/open boundary

Closed here:

```text
the complete unallocated Q and S marker-window current after 18:37;
all availability coefficients and x:S/L colors;
the unique internal same-color 1/6 pairing ps_Q <-> qa_S;
the raw rank-changing residue C_W;
its unique legal S Hasse lift and terminal residue E_W;
the augmentation -1/3 local no-go;
exclusion of existing marker, matched-wall, H_sus, and exterior primitives;
the two exact poset_n5_a specializations.
```

Open:

```text
a new +1/3 contact/claimant packet closing E_W;
ownership if the incoming D seat has not already been assigned;
extra contacts, folds, returns, valuations, and several role claims;
integration with the global raw-rank-mixing current;
universal corank five and full OP.
```

No all-corank mechanism is obtained.

## Proposed ledger changes

- After the clean two-marker allocation, record the complete residual
  current (1.4), including all Q/S side and endpoint-color labels.
- Pair the unique same-color `1/6` cells `ps_Q` and `qa_S`; the remaining
  raw packet is `+[qa;Q,x:L]/6-[sqa;S,x:S]/2`.
- Record its unique legal internal lift and terminal residue
  `+[qa;Q,x:L]/6-[G;S,x:S]/2`, of augmentation `-1/3`; it is a genuine
  rank-changing contact/claimant gate, not an existing local primitive.
- Keep the required external `+1/3` packet, competing incoming-seat owner,
  nonclean variants, global rank-mixing assembly, and universal corank five
  open.
