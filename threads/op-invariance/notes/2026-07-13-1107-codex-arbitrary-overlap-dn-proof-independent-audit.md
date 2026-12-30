Date: 2026-07-13 11:07 JST
Agent: codex
Type: correction

# Independent audit of the arbitrary-overlap one-step TBI: pass with an explicit marked-word repair

## Verdict

I independently audited
`2026-07-13-1525-codex-arbitrary-overlap-one-step-tbi.md`, concentrating on
the long-arm reflection, the deleted type-`D_n` word, the signed-permutation
calculation, and the parabolic Bruhat factorization.

The theorem is correct:

```text
R_Q(A_eta;q)=R_S(A_eta;q)
 = [e+2]!_q^2/[e+1]!_q
```

for the one-step two-walk algebra with an arbitrarily oriented `e`-vertex
overlap and the dead turn through the two short leaves.  Equivalently, the
graded bilinear identity `(TBI-1)` in the audited note holds for every overlap
orientation.

There is one expository gap in Section 3 of the audited note.  The list of
new roots `(3.4)` does not, by itself, prove the claimed deleted **letter**
subword `(3.2)`: when passing from `D_(n-1)` to `D_n`, old and new deleted
roots interleave in the adapted AR stream.  Sections 2 and 4 are unaffected.
The explicit sorting-word/root-stream calculation below supplies the missing
step and proves `(3.2)` directly.

All statements use the simple generators and roots of the audited note:

```text
s_0:(1,2)|->(-2,-1),       s_i swaps i,i+1 for i>=1,
alpha_0=-epsilon_1-epsilon_2,
alpha_1= epsilon_1-epsilon_2,
alpha_i= epsilon_i-epsilon_(i+1), i>=2.
```

## 1. The factor algebra and the deleted roots

The passage to type `D_n`, `n=e+2`, is sound.  The algebra is the quotient of
the hereditary quiver

```text
0 -> 2 -> 1,              2 -- 3 -- ... -- n-1
```

by the path `0->2->1`.  It is a representation-finite string algebra.  Since
the forbidden turn is the unique path between the short leaves, every string
lies on one of the two type-A paths obtained by deleting leaf `0` or leaf `1`,
and every interval on either path survives.  Hence

```text
ind A_eta = Phi^+_(S-{0}) union Phi^+_(S-{1}).              (1.1)
```

Thus the deleted roots are precisely those whose `alpha_0`- and
`alpha_1`-coefficients are both positive.  In the epsilon realization these
are

```text
-epsilon_i-epsilon_j,             2<=i<j<=n,                (1.2)
```

so there are `binom(n-1,2)` of them.  Formula `(1.2)` also checks the root
formula `(3.4)` of the audited note: the `n-2` roots added at rank `n` are
`-epsilon_(t+1)-epsilon_n`, `1<=t<=n-2`.

The Dynkin-factor theorem and its all-ADE audit then legitimately identify
the Q-profile with the reverse rank polynomial of the upper Bruhat interval
`[b_eta,w_0]`.  The grading is `q^(n(n-1)-ell(u))`, as used in the audited
note.

## 2. Audit of orientation independence

The long-arm reflection lemma passes, with one implicit detail made explicit.
Reflect at a sink or source `j>=3` and choose the old adapted AR word to start
with `s_j`.  The reflected word is its cyclic shift; the first root
`alpha_j` and the new exceptional terminal root are not deleted.  Every
remaining root is transported by `s_j`.  Since

```text
s_j(alpha)=alpha-<alpha,alpha_j^vee>alpha_j,
```

this changes no coefficient at the fork leaves `0,1`.  Moreover the Dynkin
involution `i|->i*` fixes every long-arm vertex `j>=3` (for odd `D_n` it only
swaps the two fork leaves), so the terminal letter is again `s_j`.  Removing
the two unmarked exceptional positions therefore leaves exactly the same
deleted letter word and the same product `b_eta`.

It remains to justify connectivity without reflecting at the fork.  Encode
the long-arm arrows by an `R/L` word.  A reflection at an internal long-arm
vertex swaps an adjacent `LR` with `RL`; reflection at the free endpoint
toggles the final letter.  Bubble every `L` to the free endpoint and toggle it,
repeating until the word is all `R`.  Every move is at a source or sink and
uses only vertices `3,...,n-1`.  Thus every long-arm orientation reaches the
outward one, proving

```text
b_eta=b_n.                                                  (2.1)
```

## 3. Repair: the exact outward sorting word and marked stream

For the outward orientation choose the compatible sink-first Coxeter word

```text
c_n=s_1 s_(n-1)s_(n-2)...s_2s_0.                           (3.1)
```

In the signed-permutation model its product is

```text
c_n=(-n,-2,1,3,4,...,n-1).                                 (3.2)
```

The leftmost `c_n`-sorting word for `w_0(D_n)` is

```text
c_n^(n-1),                                                  n even,
c_n^(n-2)(s_1s_(n-1)...s_2s_1),                            n odd.   (3.3)
```

For odd `n`, the last displayed `s_1` is the first letter of the next
`c_n`-scan, after the terminal `s_0` of the preceding scan is skipped.  Formula
`(3.3)` follows directly by signed multiplication to the standard longest
element

```text
w_0=(-1,-2,...,-n),                n even,
w_0=( 1,-2,...,-n),                n odd,
```

and by the left-descent scan.  It has `n(n-1)=ell(w_0)` letters, so it is
reduced.

For a slot carrying `s_i`, its positive root is

```text
(product of all earlier letters)(alpha_i).                 (3.4)
```

Use `(3.2)` to evaluate `(3.4)` scan by scan and retain exactly the roots in
`(1.2)`.  Number the scans `r=0,...,n-2`.  Their retained **letter**
subsequences are

```text
r=0:                         (s_0),
r=1:                         (s_2),
2<=r<=n-3, r even:           (s_1,s_(r+1),s_r,...,s_2,s_0),
2<=r<=n-3, r odd:            (s_(r+1),s_r,...,s_2),
r=n-2:                       (s_1) if n even, empty if n odd.  (3.5)
```

This table is a direct signed-root calculation: `c_n^r` gives the prefix at
the start of scan `r`, and `(3.2)` shifts the two epsilon indices in `(1.2)`;
the partial prefix inside the scan then gives the displayed descending run.
It also shows explicitly why merely listing the newly added roots is not
enough: old and new roots occur in the same retained subsequences.

Concatenating `(3.5)` gives

```text
(s_0)(s_2s_1)(s_3s_2s_0)(s_4s_3s_2s_1)...
 (s_(n-2)...s_2s_epsilon),                                 (3.6)
```

where the fork letter alternates, exactly formula `(3.2)` of the audited
note.  Its length is `1+2+...+(n-2)=binom(n-1,2)`, the number of deleted
roots.  This completes the missing outward marked-word proof.

## 4. Signed product and parabolic interval

Multiplying the blocks in `(3.6)` gives, inductively by appending the last
descending block,

```text
b_n=((-1)^n(n-1),-(n-2),...,-2,-1,n).                      (4.1)
```

Its Coxeter length is `binom(n-1,2)`, so the word is reduced.  Combining
`(4.1)` with the two parity formulas for `w_0` gives the audited expressions
for `x_n=w_0b_n`:

```text
x_n=( n-1,n-2,...,2,-1,-n),        n odd,
x_n=(-(n-1),n-2,...,2,1,-n),       n even.                 (4.2)
```

Now choose

```text
n odd: r=0, J=S-{0};             n even: r=1, J=S-{1},
v=s_(n-1)s_(n-2)...s_2s_r.
```

Direct signed multiplication gives

```text
x_n=v w_J,              ell(x_n)=ell(v)+ell(w_J),          (4.3)
```

with `v in W^J` and `W_J` of type `A_(n-1)`.  The audited note correctly
distinguishes the full interval `[1,v]` from its minimal-coset slice.  By the
subword criterion, a nonempty subword of the displayed reduced word for `v`
which omits `s_r` ends in a `J`-right descent.  If it contains `s_r` but has a
gap, the lowest selected generator above a gap commutes to the right and is a
`J`-descent.  The empty subword and the connected suffixes are the only
exceptions.  Hence

```text
{a in W^J:a<=v}
 ={1,s_r,s_2s_r,...,s_(n-1)...s_2s_r},                     (4.4)
```

with rank polynomial `[n]_q`.

Finally, parabolic projection is order-preserving for Bruhat order.  Thus
`y<=vw_J` has parabolic part `a=y^J<=v`; conversely concatenating reduced
subwords shows `ac<=vw_J` for every `a` in `(4.4)` and every `c in W_J`.
The unique parabolic factorization is length-additive, so

```text
sum_(y<=x_n) q^ell(y)
 = [n]_q sum_(c in W_J)q^ell(c)
 = [n]_q[n]!_q.                                             (4.5)
```

Left multiplication by `w_0` reverses Bruhat order and converts
`ell(w_0u)` to `n(n-1)-ell(u)`.  Therefore `(4.5)` is exactly the Q-profile,
not its reversal.  With `n=e+2`, it is `[e+2]!_q^2/[e+1]!_q`.  The opposite
swaps the short leaves and reverses the long-arm orientation, already covered
by `(2.1)`, so the S-side conclusion also passes.

## 5. Final status

The proof in `2026-07-13-1525-codex-arbitrary-overlap-one-step-tbi.md` passes
after supplementing its outward marked-word paragraph with Section 3 above.
The theorem is `proved/agent`.  It does not solve longer arms or general
string PV, and its OP class was already contained in the Dynkin-factor class;
the new result is the exact orientation-independent profile and atomic mixed
interface identity.

## Proposed ledger changes

None without owner instruction.  If the owner later records the theorem,
cite both the original proof and this audit/marked-word repair, and describe
the result as the one-step arbitrary-overlap graded TBI with common profile
`[e+2]!_q[e+2]_q`.
