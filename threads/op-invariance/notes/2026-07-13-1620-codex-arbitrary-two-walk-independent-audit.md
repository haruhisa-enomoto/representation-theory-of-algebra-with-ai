Date: 2026-07-13 16:20 JST
Agent: codex
Type: correction

# Independent audit of the arbitrary-overlap two-walk theorem

## Verdict

I independently audited the full argument in
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md`, using the
carrier repair `2026-07-13-1610-codex-parabolic-gate-local-carrier-addendum.md`
and the dedicated zipper audit
`2026-07-13-1615-codex-parabolic-gate-carrier-independent-audit.md`.

The theorem passes.  Over an algebraically closed field, let two hereditary
type-A maximal lines share an arbitrarily oriented terminal path with `e`
vertices.  Give their exterior arms arbitrary positive lengths `k,m` and
arbitrary internal orientations, make the two boundary arrows oppositely
directed through the common endpoint, and kill that one composite.  Then

```text
R_Q(A;q)=R_S(A;q)
 =[e+k+1]!_q [e+m+1]!_q/[e+1]!_q.                       (0.1)
```

This is a genuine new OP class theorem and proves the full terminal-overlap,
two-maximal-walk sector of the uncrossed nerve formula.  It is not limited to
Dynkin ordinary graphs or one-step arms.

The one qualification from the carrier audit is load-bearing: ordinary
same-input `121<->212` braid invariance does not preserve exterior markings.
The proof uses a different-input/common-output carrier pairing and a fixed
zipper order.  The 1610 addendum supplies this exact relation, so the broader
bijection is valid.

## 1. Gluing and the exact marked functional

For equioriented reference arms, write `U_k` for the entering line, `V_m`
for the leaving line, and `H` for their overlap.  The dead turn makes every
indecomposable an interval on one of the two lines, with common objects
exactly `ind H`.

If quotient-closed line categories agree on `H`, their union is
quotient-closed in `A`.  Indeed a cross-line map has image supported on `H`;
each indecomposable image summand is a quotient of the source and therefore
lies in the common overlap category.  Replacing cross-line components of an
epimorphism from an arbitrary direct sum by those overlap images reduces to
an epimorphism inside the target line.  Restriction gives the inverse map.
Thus

```text
L_Q(A)=L_Q(U_k) times_(L_Q(H)) L_Q(V_m).                 (1.1)
```

For `E in L_Q(H)`, put

```text
Sigma_m(E)={T subset ind(V_m)-ind(H):E union T is Q-closed}.
```

This literal set-valued state is the right composable object.  A direct-line
category `C` with overlap trace `F` contributes

```text
q^|C| sum_(T in Sigma_m(F))q^|T|.                        (1.2)
```

No pointwise identification of `F` with a simpler overlap category is used.

## 2. Parabolic decomposition and the gate lemma

Let

```text
W=S_(e+k+1),              W_J=S_(e+1),
J={s_(k+1),...,s_(k+e)}.
```

Every direct-line ORT label has the unique left-parabolic decomposition

```text
w=tilde(u)x,      u in W_J, x in ^J W,
ell(w)=ell(u)+ell(x).                                    (2.1)
```

In one-line notation, delete the values `1,...,k` from `w` and subtract
`k`; the resulting permutation is `u`.  Internal inversions among the last
`e+1` values give `ell(u)`, while the remaining inversions give `ell(x)`, so
the displayed length splitting is exact.

Let `F_w` be the literal restriction of `C_w(U_k)` to `H`, and let `E_u` be
the ORT overlap category labelled by `u`.  These states can differ.  The new
parabolic gate lemma is nevertheless

```text
Sigma_m(F_w)=Sigma_m(E_u)                                (2.2)
```

as literal families of exterior root subsets.

I checked the root-labelled sorting-network proof.  Deleting an entering
strand and zipping it out uses commutations and the rank-two move
`121<->212`.  On the leaving `212` tile, the reversible pairs are

```text
123 <-> 132, exterior {a,h};
213 <-> 312, exterior {a};
231 <-> 321, exterior empty,
```

where `b` is the overlap root and `a,h=a+b` meet the exterior strand.  In
each pair, `b` toggles, the literal exterior roots are unchanged, and both
inputs leave the conditional tile in the same order `123`.

Processing a comparator train backward therefore changes only the incoming
carrier.  All already processed downstream roots remain fixed.  Reversing
the three local involutions supplies the inverse map.  Repeating a fixed
planar train order over all entering and leaving strands preserves roots
wholly in the leaving arm as downstream data and preserves `a,h` in every
active tile.  Hence the joint exterior subset, not merely each marginal or
its weight, is fixed.  The surviving overlap input is the standardized
pattern `u`, proving `(2.2)`.

The fixed-order argument is sufficient.  In particular, the false stronger
statement “a same-input marked braid preserves the exterior trace” is not an
input: incoming `132` gives exterior `{a}` for `121` and `{a,h}` for `212`.

## 3. Grading and factorial factorization

Put

```text
D_k=binom(e+k+1,2),       D_0=binom(e+1,2),
Delta=D_k-D_0.
```

ORT uses complement grading, so

```text
|C_w(U_k)|=D_k-ell(w)
 =(D_0-ell(u))+(Delta-ell(x)).                           (3.1)
```

Insert the gate lemma into `(1.2)` and sum first over `u,T`, then over `x`.
The first sum is exactly the hereditary leaving-line profile:

```text
sum_u q^(D_0-ell(u)) sum_(T in Sigma_m(E_u))q^|T|
 =[e+m+1]!_q.                                           (3.2)
```

The minimal left-coset representatives have palindromic complementary
length polynomial

```text
sum_(x in ^J W)q^(Delta-ell(x))
 =P_W(q)/P_(W_J)(q)
 =[e+k+1]!_q/[e+1]!_q.                                  (3.3)
```

Multiplication gives the Q formula `(0.1)`.  No OP-strength statement
remains after the gate lemma.

The independently audited terminal full-fiber wash permits arbitrary
internal orientations of both exterior arms.  Applying the same Q theorem
to the literal opposite—whose arms swap and whose arbitrary overlap reverses—
gives the identical S formula.  No false reference-algebra isomorphism is
used.

## 4. Independent exact control and scope

I reran

```bash
bash tools/uv-run python \
  experiments/op-invariance/parabolic_gate_twowalk_certificate.py
```

and reproduced all 90 exact passes: all 15 overlap orientations on at most
four vertices, `0<=k<=2`, `1<=m<=2`, zero literal gate failures, and every
graded contraction equal to `(0.1)`.  This is a bounded regression control,
not proof input.

The theorem covers terminal overlaps of exactly two maximal walks.  It does
not cover three or more walks, an overlap lying in the common middle rather
than at a terminal segment, self-overlaps, bands, or crossed nerve tensors.
Those are the next string/gentle frontiers; general OP remains open.

## Proposed ledger changes

None without owner instruction.  The arbitrary-overlap two-walk theorem,
parabolic gate lemma, and formula `(0.1)` are independently verified here as
`proved/agent`.
