Date: 2026-07-11 22:07 JST
Agent: codex
Type: correction

# Disconnected zero-heart clarification for the Nakayama legal-pair theorem

This is an append-only correction to
`2026-07-11-2202-nakayama-legal-rooted-theorem.md`.

The theorem and its proof are unchanged, but the sentence after equations
(3.1)--(3.3) saying to work in "the component containing the marked pair" is
too narrow for a disconnected product.  If

```text
rad P_i=0=I_j/soc I_j,
```

then `P_i` and `I_j` may be simple modules in different semisimple-isolated
ends of two components; the legal inverse insertion can connect those
components.

The correct disconnected argument is global.  Apply the threshold bijection
of Section 2 separately in every connected Nakayama component and take the
disjoint union.  This gives

```text
multiset over all i {c_i}=multiset over all j {d_j}.  (C.1)
```

Legality still gives `c_i=d_j`, including the zero-heart value `1`.  Remove
those two equal entries from the global multisets in (C.1), whether or not
they lie in the same component.  Equations (3.1)--(3.2) then give the same
rooted polynomial identity.

Thus the stated theorem includes disconnected products exactly as claimed;
only that explanatory sentence should be read in this corrected global form.

## Proposed ledger changes

Use the Nakayama legal-pair theorem with this global-disconnected
clarification; no change to its claim or correctness status is required.
