Date: 2026-07-13 11:35 JST
Agent: codex
Type: correction

# Independent one-through factorization and the nonwall-endpoint gap

## 0. Verdict

I independently rederived the one-through formula in
`2026-07-13-0822-codex-adjacent-full-boundary-enumerator-and-h1-theorem.md`.
The formula is correct for the packet actually defined there: the central
translation source `a` is projective and the second endpoint `z` is
injective, with the first available wall attached to every other nonwall
arm.  In notation defined below its polynomial is

```text
F_Q=r(1+tr) B_alpha(c,v) B_beta(d,u),                    (0.1)
```

and reversal just interchanges the two `B` factors.  This is an unbounded
symbolic proof, independent of the six-cell table in the 08:22 note.

There is, however, a scope gap in the proposed passage from this packet to
an arbitrary actual adjacent two-branch core.  The A5 pruning theorem does
**not** force `a` projective or `z` injective.  Full Q/S coverage forces a
nonwall endpoint only into an extreme arm-status sector, but it does not
remove it:

```text
a not projective  => every first-fan arm is projective,
z not injective   => every second-fan arm is injective.  (0.2)
```

In these sectors the endpoint lies on an external singleton sigma string.
No existing two-branch normalization theorem proves that this string may be
replaced by the free wall endpoint in `(0.1)` with a common multiplicative
factor.  The one-branch normalization theorem cannot simply be invoked in a
two-branch packet.  Thus the wall-ended one-through algebra is closed, but
the arbitrary actual adjacent algebraic gate is not yet closed.

The same warning applies at `h=3`: the minimally wall-completed packet is
proved, but the extreme all-inner-projective or all-outer-injective sectors
may have a nonwall central endpoint and an attached singleton sigma string.
Special simple-injective attachments are covered by the separate
compensation theorem; arbitrary attachments are not covered by that special
case.

## 1. Exact wall-ended topology

The matched rail is

```text
a -> x -> m -> y -> z,
tau(m)=a,              tau(y)=x,             tau(z)=m.   (1.1)
```

Here `a` is projective and `z` injective.  Put

```text
alpha=1_(x projective),          beta=1_(y injective).   (1.2)
```

If `alpha=0`, attach the projective singleton tail forced by
`tau(x)`; if `beta=0`, attach the injective singleton successor forced by
`tau^(-1)(y)`.  The unmatched first fan has `c` PI arms and `v`
injective-only arms, each latter arm having its forced projective tail.  The
unmatched second fan has `d` PI arms and `u` projective-only arms, each
latter arm having its forced injective successor.  All counts are arbitrary
nonnegative integers.  No full-coverage hypothesis is needed for the local
identity.

Fix a selected set.  Let `i,j` be the selected counts among the first PI and
I-only arms, let `xi` be the selection bit of `x`, and let `sigma` be the
selection bit of `a`.  Put

```text
p=i+alpha xi,                k=j+(1-alpha)xi.             (1.3)
```

The exact first-fan clauses reduce to

```text
k>0                       => sigma=1,
m selected                => p>0 or (sigma=1 and k>=2),
y selected                => m selected and
                              [i>0 or (sigma=1 and j>=2)]. (1.4)
```

The last line is the first-fan test after deleting the matched inner arm.
At the second fan there is only one matched outer arm.  Therefore it cannot
cover `z` without an unmatched selected second-fan wall arm.  If `w` is the
number of selected PI/P-only second arms, then

```text
z selected       => w>0.                                 (1.5)
```

When `z` is selected, the matched successor (if present) is always eligible.
The successor of a P-only arm `g` is eligible precisely when

```text
w-1_(g selected)>0.                                      (1.6)
```

Thus the first and second blocks have disjoint choices.  Equations
`(1.4)`--`(1.6)` are also an independent derivation of the `h=1`
specialization of the complete clauses in the 08:22 note.

## 2. The terminal wall-star polynomial

For `e in {0,1}`, define `B_e(c,v)` to be the second-block polynomial with
`c` PI arms, `v` P-only arms, and a matched immediate successor exactly when
`e=0`.  Put `r=1+t`.  Omitting the endpoint gives `r^(c+v)`.  If the endpoint
is selected, a nonempty arm set is required.  All `v+1-e` successors are
then eligible except when the unique selected arm is P-only: its own
successor is lost.  Therefore

```text
B_e(c,v)
 =r^(c+v)
  +t r^(v+1-e)(r^(c+v)-1)
  -v t^3 r^(v-e).                                        (2.1)
```

When `e=1,v=0`, the last term is read as zero, so `(2.1)` is an ordinary
polynomial.  This agrees term by term with the notation of the 08:22 note:

```text
B_e(c,v)=B(c,v;1-e).                                     (2.2)
```

Indeed its bracketed correction is
`t r^(1-e){r^v(r^(c+v)-1)-v t^2 r^(v-1)}`.

## 3. Independent first-block sum

Let `L_e(c,v)` count the vertices

```text
a, the c+v first arms, x, m, y,                         (3.1)
```

but not the `v+1-e` free projective tails.  Before choosing `m,y`, define:

```text
Z_0 = weight of every state satisfying the first line of (1.4),
Z_1 = weight of the states in which m is eligible,
Z_2 = weight of the states in which y is eligible.       (3.2)
```

Directly separating `a` absent/present gives

```text
Z_0=r^(c+e)+t r^(c+v+1).                                 (3.3)
```

The states in `Z_0-Z_1` have no selected PI/projective arm and at most one
selected nonprojective arm.  Hence

```text
Z_1=Z_0-r-(v+1-e)t^2.                                    (3.4)
```

For `Z_2`, either a PI arm is selected, or no PI arm is selected and `a`
and at least two I-only arms are selected.  Thus

```text
Z_2=(r^c-1)(r^e+t r^(v+1))
       +t r(r^v-1-vt).                                   (3.5)
```

Selecting neither `m` nor `y`, selecting only `m`, or selecting both now
gives

```text
L_e=Z_0+tZ_1+t^2Z_2.                                     (3.6)
```

Using `r=1+t` and `r^e=1+et`, equations `(3.3)`--`(3.6)` collect to

```text
L_e(c,v)=(1+tr)K_e(c,v),                                 (3.7)

K_e(c,v)=r^(c+e)+tr(r^(c+v)-1)-v t^3.                   (3.8)
```

On the other hand `(2.1)` says, in harmless Laurent shorthand,

```text
B_e(c,v)=r^(v-e)K_e(c,v).                                (3.9)
```

For the sole negative-exponent display `e=1,v=0`, `K_e` is divisible by
`r`, so `(3.9)` is still a polynomial identity.  The `v+1-e` projective
tails consequently give the normalization

```text
r^(v+1-e)L_e(c,v)=r(1+tr)B_e(c,v).                       (3.10)
```

Multiplying `(3.10)` by the independent terminal block proves

```text
F_Q=r(1+tr)B_alpha(c,v)B_beta(d,u).                      (3.11)
```

Reversal sends

```text
(alpha,c,v) <-> (beta,d,u),                              (3.12)
```

so `(3.11)` proves the wall-ended one-through profile identity.  For
`alpha=beta=1` and `v=u=0`, it becomes

```text
r(1+tr)(r^(c+1)-t)(r^(d+1)-t),                           (3.13)
```

the ST1 formula.

As a diagnostic independent of the algebra above, a literal subset checker
implemented `(1.4)`--`(1.6)` and compared with `(3.11)` for all 64 parameter
tuples

```text
alpha,beta,c,v,d,u in {0,1}.                             (3.14)
```

Every coefficient agreed.  The checker is in the ignored scratch file
`.research-scratch/op-invariance/one-through-full-boundary-20260713/literal_h1_audit.py`;
the bounded check is not proof input.

## 4. Why A5 does not supply the missing endpoint walls

Let the two adjacent branches end at `b,z`, with

```text
tau(b)=a,                    tau(z)=b.                    (4.1)
```

Assume full Q/S coverage and that these are the only branching meshes.  If
`w in pred(b)` is nonprojective, its mesh is the singleton `{a}`.  If `a`
were also nonprojective, exact incidence would put `tau(w)` in `pred(a)`;
the latter mesh is singleton, so the full Q ladder from `w` would be

```text
w,             a,             tau(w)-tau(w)=0.           (4.2)
```

It would not reach the projective wall.  Hence

```text
pred(b)-P nonempty       => a in P.                       (4.3)
```

The dual ladder gives

```text
pred(z)-I nonempty       => z in I.                       (4.4)
```

For `h=1`, `(4.3)`--`(4.4)` become exactly

```text
a notin P  => alpha=1 and v=0,
z notin I  => beta =1 and u=0.                           (4.5)
```

The branching condition then forces the remaining unmatched arms on that
side to be PI, but it does not force the endpoint itself onto the wall.
For `h=3`, the A5 theorem has no unmatched arms, and the corresponding
conclusion is only

```text
a notin P  => every x_j is projective,
z notin I  => every y_j is injective.                    (4.6)
```

The proof of the A5 pruning theorem explicitly allows nonprojective `a` and
noninjective `z`; neither `(4.5)` nor `(4.6)` is a contradiction.

## 5. The remaining normalization problem

When `a` is nonprojective in `(4.5)` or `(4.6)`, the branch test is indeed
independent of the selection of `a`, because every first-fan arm is already
projective.  This observation is not yet a multiplicative reduction to the
wall-ended packet.  In the simplest external completion, `a` is one of `q`
singleton leaves of a projective root.  The root block contributes

```text
A_q(t)=1+t r^q,                                           (5.1)
```

whereas the wall-ended packet treats `a` as a free projective coordinate
and contributes `r`.  Replacing one by the other has formal ratio

```text
A_q(t)/r,                                                 (5.2)
```

which is not in general a polynomial factor.  Compensation can occur only
after the complete sigma string and its reverse root block are assembled.
The one-branch normalized tensor identity proves such an assembly with one
exceptional mesh; it is not a theorem for a string incident with a packet
containing two exceptional meshes.

Dually, a noninjective `z` has an external singleton continuation on the
S side.  The same normalization issue occurs there.  For `h=3`, the only
possible nonwall sectors are the extreme status rows in `(4.6)`, but the
attached strings create exactly the same missing normalization.  The
minimal H-simple calculation in the A5 note does not exclude them, because
H-simple must be tested on the complete TQ and a boundary attachment can
supply a missing simple column.

Therefore the safe campaign state is:

```text
wall-ended h=1, all four unmatched boundary types:       proved;
wall-ended h=3 and general wall-ended ATF packets:        proved;
A5 pruning to h=1 or h=3:                                proved;
arbitrary singleton strings at nonwall a or z:           open normalization gap.
                                                                  (5.3)
```

The claim in the 08:22 outcome that the new factorization removes the
unmatched-arm residue should be read only after imposing `a in P` and
`z in I`, or after a future two-branch sigma-normalization lemma.  No
counterexample is asserted.

## Proposed ledger changes

None without owner instruction.  Preserve the one-through factorization as
`proved/agent` with the wall-ended packet scope; keep the arbitrary actual
adjacent two-branch gate open because of the endpoint sigma-normalization
gap.
