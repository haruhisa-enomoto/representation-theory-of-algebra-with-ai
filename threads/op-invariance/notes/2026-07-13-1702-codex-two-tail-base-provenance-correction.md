Date: 2026-07-13 17:02 JST
Agent: codex
Type: correction

# Two-tail transfer: mandatory correction of the `X`-sector base provenance

## Correction

Section 5 of
`2026-07-13-1700-codex-two-tail-double-fork-transfer.md` obtains the correct
formula

```text
X_(0,s)=[s+5][s+5]!.                                    (0.1)
```

However, its provenance should **not** be the formerly withdrawn
arbitrary-overlap theorem or its later `16:30/16:35` repair chain.  The
needed overlap is equioriented, so the correct, strictly earlier proved
input is the uniform-overlap mixed-arm theorem

```text
2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md
```

with independent audit

```text
2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md.
```

Those notes include the direct-sum-safe two-walk gluing argument and reduce
the profile to the equioriented beta-transfer theorem.  No
arbitrary-overlap statement is needed here.

## Correct application, in every `r`

Deleting vertex `4` from `A_(r,s)` leaves two maximal hereditary lines.
Their common equioriented terminal overlap is

```text
v-w-5-y_1-...-y_s
```

with

```text
e=s+3
```

vertices.  The exterior arm on the first line has

```text
k=r+1
```

vertices (`x_r,...,x_1,2`), while the second exterior arm has

```text
m=1
```

vertex (`3`).  The attachment arrows are `2->v->3`, and their composite is
the killed relation `bc`.  Formula `(3.2)` of the `10:32` theorem therefore
gives directly

```text
X_(r,s)
 =[e+k+1]![e+m+1]!/[e+1]!
 =[r+s+5]![s+5]!/[s+4]!
 =[s+5][r+s+5]!.                                        (0.2)
```

At `r=0`, `(0.2)` is `(0.1)`, and at `r-1` it is exactly the formula used
in the scalar recurrence:

```text
X_(r-1,s)=[s+5][r+s+4]!.                                (0.3)
```

It also independently confirms the `X` transition
`X_(r,s)=[r+s+5]X_(r-1,s)`.

## Effect on the theorem

No equation, trace rule, recurrence, profile, opposite isomorphism, or
field scope in the `17:00` note changes.  Only the provenance paragraph in
its Section 5 and the corresponding proposed citation at its end are
superseded.  The valid proof chain for `(0.2)` is:

```text
incoming four-sector trace transfer (17:00)
+ reflected one-arm base (16:38)
+ uniform-overlap X-sector profile (10:32, audited 10:41). (0.4)
```

## Proposed ledger changes

- None without owner instruction.  If the two-tail theorem is later
  consolidated, cite `17:00`, this correction, the reflected one-arm
  theorem at `16:38`, and the uniform-overlap theorem/audit at
  `10:32/10:41`.  Do not cite an arbitrary-overlap theorem for the
  `X`-sector input.
