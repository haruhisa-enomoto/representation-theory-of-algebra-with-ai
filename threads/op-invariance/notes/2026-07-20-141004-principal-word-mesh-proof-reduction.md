Date: 2026-07-20T14:10:04+09:00
Agent: codex
Type: proof simplification and TeX revision
Strand: representation-directed OP proof simplification
Campaign: proof-followability simplification follow-up

# Principal word meshes remove the ideal-factor detour

## Outcome

The representation-directed proof of claim 124 admits a further genuine
simplification.  Its sorted-positive direction needs only claim 122's
interval-word inverse positivity, not claim 127's stronger realization of
principal inverses as Hom matrices of actual ideal factors.  After replacing
that detour and consolidating the occurrence calculation, the load-bearing
chain is

```text
intrinsic two-orbit ladders and mesh windows                 (claim 121)
        |
split segments + interval-word inverse positivity           (claim 122)
        |
row transport to C_a={a} union D_(>a)                       (claim 129)
        |
sorted <=> mixed-coordinate positivity
        |
restricted-Yoneda lifting <=> quotient closure              (claim 126)
        |
one corrected first-cancellation identity                   (claim 123).
```

This leaves claim 124 at `proved/agent` with exactly the same scope.  Claim
127 remains a correct independent strengthening, but is no longer a
dependency of the preferred proof or the manuscript.

## 1. Direct principal positivity

For a word `Q=(j_1,...,j_m)` satisfying the two-label condition, let its
upper-unitriangular word-mesh matrix have column

```text
e_q - sum_(r in mid_Q(q)) e_r + [p(q) exists] e_(p(q)).      (1.1)
```

The word quiver has arrows `r->q` for `r in mid_Q(q)` and translation
`tau q=p(q)`.  Interval alternation gives the translation pairing

```text
p(q)->r  iff  r->q.                                         (1.2)
```

For a reduced word, inversion-root heights are positive, have zero defect at
repeated occurrences, and have positive defect at first occurrences.  They
therefore form a positive right-additive function.  Iyama's mesh-category
and strictness results make the finite word-mesh category strict, so its Hom
matrix `H_Q` satisfies

```text
H_Q K_Q=I,       hence K_Q^(-1)=H_Q>=0.                     (1.3)
```

The converse is the short first-bad-column argument from claim 122.  If `q`
is the first cancellation, the preceding prefix is reduced.  If `h` is the
new inverse column above the diagonal, inversion-root telescoping gives

```text
K_0 h=sum_(r in mid_Q(q))e_r-e_(p(q)).                      (1.4)
```

Pairing with the positive prefix heights gives `b^T h=ht(beta_q)<0`, where
`b>=0` is supported on first occurrences.  Hence a first-occurrence entry of
`h` is negative.  Thus

```text
Q reduced  iff  K_Q^(-1)>=0.                               (1.5)
```

For the full AR word, the mesh identities give
`K_R^(-1)=H_A>=0`, so (1.5) proves directly that the full word is reduced.
For an old-label reduced selected set `D`, splitting its maximal selected
orbit runs produces a reduced interval word `Q_D` with
`K_(Q_D)=K_DD`.  Consequently

```text
(mu_D(a,x))_(a,x in D)=K_DD^(-1)>=0.                       (1.6)
```

This is exactly the principal positivity used after row transport.  No
actual ideal factor is required.

## 2. The main equivalence after the reduction

For each row `a`, row transport identifies

```text
mu_D(a,x)=mu_(C_a)(a,x),       C_a={a} union D_(>a).        (2.1)
```

Armstrong's recognition criterion says that `D` is sorted exactly when every
`C_a` is reduced.  Equations (1.6) and (2.1) therefore prove the whole sorted
positive direction.

The categorical middle remains essential.  Restriction kills the deleted
simple functors, so mixed positivity gives positive restricted Euler
classes.  The directed restricted-Yoneda induction represents every
restricted representable and assembles the representing objects into a
right adjoint.  The dimension wall excludes an omitted quotient.  Conversely,
the trace exact sequence of a quotient-closed kept subcategory gives the
effective mixed expansion.  This is claim 126's load-bearing residue; it is
not a formal consequence of matrix positivity.

The negative direction now states only the identity actually used.  Compare
the honest Coxeter root walk with the pruned mixed-coordinate recurrence.
At an unselected reset `e`, the error is `-c_e alpha_(j_e)` with `c_e>0`.
At a first cancellation, the one-side ladder property kills every
missing-neighbor mask, including the output mask.  The operator telescope
therefore gives

```text
mu_D(a,x)=-1-sum_e c_e mu_D(e,x).                          (2.2)
```

If all mixed coordinates were nonnegative, (2.2) would be impossible.  This
proves positivity implies sortedness and retains the filed output-mask and
antiparallel-ladder corrections.

## 3. Saturation and obstruction to a further formal collapse

The first-cancellation identity cannot be replaced by principal inverse
positivity.  In the manuscript's bound-quiver example, selecting positions
`D={3,8}` spells the old-label word `s_3s_3`, but an unselected occurrence at
position `5` splits the two selected positions into different new segment
labels.  The selected principal inverse is the identity and sees no negative
entry, while the omitted row has `mu_D(5,8)=-1`.  This is precisely the old-
label folding information transported by (2.2).

Likewise, deleting the restricted-Yoneda step would confuse positivity of a
Grothendieck class with projectivity of the represented functor.  The
directed induction and its AR-duality cycle contradiction are what justify
that passage.  Thus the present proof is shorter, but it does not claim a
transport-free or purely Coxeter-theoretic closure theorem.

## 4. Manuscript revision and checks

The file
`representation-directed-graded-op-categorical-proof.tex` was rewritten in
place.

- The section on actual ideal factors was replaced by the interval-word
  inverse lemma and direct reduced principal positivity.
- Full-word reducedness now follows immediately from `K_R^(-1)=H_A>=0`.
- The general factor example, trace-factor formula, per-position appendix to
  the proof, and shelling remark were removed because they were not used.
- The generic restricted-Yoneda/right-adjoint proposition and the separate
  one-object extension lemma were folded into the lifting argument.
- The two update-sequence definition and coordinate lemma were consolidated
  into the single corrected first-cancellation identity.
- All three running examples, completed rank calculations, and the appendix
  support table were retained.

The TeX diff removes substantially more than it adds (`645` deletions and
`248` additions).  Two consecutive
`pdflatex -interaction=nonstopmode -halt-on-error` passes completed without
undefined references or citations.  The compiled PDF has 30 A4 pages,
reduced from 34.  Pages 1, 16, and 22 were visually inspected; they contain
the abstract, interval-word lemma, and main-equivalence proof respectively,
with no layout failure.  Remaining small overfull-box warnings are inherited
draft/showkeys effects and do not obscure the text.

## Canonical implications

- Keep claim 124 at `proved/agent`; add this note and the revised TeX/PDF as
  evidence.
- In the preferred proof of claim 124, use claim 122 directly for principal
  positivity and remove claim 127 from the dependency list.
- Update claim 129's positive direction and dependencies in the same way.
- Retain claim 127 unchanged as an independent stronger theorem.
- Record that the preferred TeX proof is 30 pages and still retains claim
  123's occurrence-sensitive first-cancellation identity and claim 126's
  restricted-Yoneda lifting.
