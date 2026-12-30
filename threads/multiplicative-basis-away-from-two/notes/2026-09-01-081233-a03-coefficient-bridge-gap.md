# The A03 maximal-branch table does not yet imply ordinary-algebra coefficient naturality

Date: 2026-09-01T08:12:33+09:00
Agent: Codex
Status: unverified load-bearing bridge

## Scope

This note checks the formalization audit
`2026-09-01-074714-a03-claim4-coefficient-bridge-audit.md`
against the live manuscript, its frozen source, the finite certificate, and
the earlier human proof notes.  Here `A03/F01` is the six-object reverse-seam
occurrence used in Claim 4 of Proposition 4.3, not Claim 4 of the compact claim
catalog.

## Verified part

Let `S` be the free path category of the displayed affine `Dtilde5` tree and
let `F:S -> A` send its five arrows to the two occurrences of `delta` and to
`alpha`, `beta`, and `h`.  Every source path has nonzero image.  The following
four terminal coefficient statements in the manuscript are valid:

```text
[sigma](q alpha) = 0,    q in A(c,b),
[h](q alpha) = 0,        q in A(d,b),
[h](beta q) = 0,         q in A(a,c),
[rho](beta q) = 0,       q in A(a,d).
```

The finite certificate correctly enumerates four maximal branch
factorization alternatives for this tree.  The formalization has checked the
four displayed coefficient statements under the actual local hypotheses, as
well as stronger endpoint-span versions where they are valid.

## Missing implication

Coefficient projection onto the selected source-path images is natural only
after proving the following statement for every source path pair `p,q`, every
ambient ray-transversal basis vector `theta`, and every selected output path
`nu`:

```text
if (p,theta,q) is a bad triple, then
[F(nu)](F(p) theta F(q)) = 0.                            (*)
```

The manuscript passes from the four terminal rows to `(*)` through the tree
criterion.  That criterion is proved for a functor into a ray linearization
`kP`.  In `kP`, a nonzero failure of coefficient projection is equality of
basis rays; common rays can be cancelled and the offending path can be
extended to a maximal branch.  This proves that the finite list of maximal
branch factorizations is exhaustive in that setting.

The A03 occurrence instead targets the ordinary algebra category `A` before a
multiplicative ray basis has been constructed.  A ray-transversal basis of
`A` need not be multiplicative.  A nonzero coefficient at `F(nu)` in an
ordinary product does not give an equality of rays which can be cancelled,
and an ordinary product may be nonzero even when its ray product is zero.  The
truncated-chain and Riedtmann examples in Section 2 of the manuscript show
that this distinction is real.  Therefore the `kP` maximal-extension proof
cannot simply be applied to `A`.

The certificate supplies the terminal source combinatorics; it does not prove
the universal ordinary-algebra reduction `(*)`.  The four rows by themselves
also do not quantify over all ambient basis vectors `theta`.

## Earlier notes do not close the bridge

The earlier reverse-seam note calls the four-row naturality audit complete,
but it states rather than proves the reduction of all coefficient triples to
those rows.  The protected-occurrence lemma gives the correct sufficient
condition by quantifying over every forbidden ordinary-algebra sandwich, but
the reverse-seam note does not verify that condition universally.  The typed
maximal-branch lemma proves the desired reduction only after passing to a
genuine ray linearization.

Thus no earlier human note contains the missing argument.  The formalization
did not create a stronger requirement; it exposed a quantifier and codomain
change which the written proof suppresses.

## Expected repair boundary

No counterexample to `(*)` or to the reverse-seam claim is known.  The
available ingredients make a local repair plausible:

1. if `theta` is an existing source-path image, badness and functoriality give
   zero directly;
2. common first and last factors can be propagated using the proved
   endpoint-span cancellation lemmas on their valid branches;
3. repeated-object identity vectors and the shorter `delta` require literal
   representative orthogonality rather than global endpoint nonmembership;
4. the remaining cross-branch cases should reduce to the four verified rows.

The exact assembly of these statements into `(*)` is not yet proved.  A
previous proposal to replace it by global endpoint nonmembership is false:
at one repeated-object pair the long selected output can belong to the
endpoint span of a sandwich on the shorter `delta` ray while still having
zero exact coefficient in the protected basis.

## Canonical implications

- The current self-contained proof of zero detection, and hence the present
  manuscript proof of the normed multiplicative-basis theorem, has an
  unverified load-bearing bridge.
- The four A03 coefficient rows and the finite certificate remain valid.
- The issue is independent of characteristic two.
- Closing A03 is the first target, followed by an audit of every other use of
  a maximal-branch tree table with an ordinary-algebra target rather than a
  genuine ray linearization.
