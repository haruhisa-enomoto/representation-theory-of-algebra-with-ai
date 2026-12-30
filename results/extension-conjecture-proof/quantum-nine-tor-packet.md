# Finite checks of the quantum Tor packet and its prefix obstruction

Date: 2026-10-08T01:28:03+09:00
Agent: /root
Status: verified-computationally for the fixed degree ranges below over Q

The algebra is `R=Q<x,y>/(x³,y³,xy-2yx)`, of dimension nine. The four
three-dimensional modules are specified in the
[all-degree proof](../../threads/extension-conjecture-proof/notes/2026-10-08-005708-a-nine-dimensional-corner-with-compatible-tor-tails.md).
The fixed right-action matrices are included in the verifier and its JSON
output. All paths and matrix actions follow QPA's right-module convention.
The left modules V and X are represented by their right duals, using
`D Tor_n^R(M,N) = Ext_R^n(M,D(N))`.

Run from the repository root:

```bash
uv run python experiments/extension-conjecture-proof/check_quantum_nine_tor_packet.py \
  --through 12 --output data/extension-conjecture-proof/quantum-nine-tor-packet.json
```

The run used qpa-rust 0.1.0 through its Python binding, Python 3.12.11,
and exact rational arithmetic. Inputs are fixed; there is no sampling.

The 48 checked dimensions, grouped at each positive degree n<=12, are

    [dim Tor_n(U,V), dim Tor_n(U,X), dim Tor_n(Y,V), dim Tor_n(Y,X)]
        = [2,0,0,0].

The source syzygies used to compute odd-degree Tor have dimension three,
and those used for even-degree Tor have dimension six. Their tops all
have dimension one. The checked quotient has dimension nine.

The expanded run also checks the detecting families from the
[finite-prefix obstruction](../../threads/extension-conjecture-proof/notes/2026-10-08-012803-tor-tests-obstruct-the-quantum-packet-prefix.md).
For m=0, n=1,2, and for m=4, 1<=n<=10, it verifies

    [dim Tor_n(W_m,V), dim Tor_n(W_m,X),
     dim Tor_n(U,Z_m), dim Tor_n(Y,Z_m)] = [0,h,0,h],

where h=1 exactly when n belongs to {2m,2m+1}. These are 48 further
dimensions, for 96 checked dimensions in total. W_m is the right linear
module of parameter 6*8^(-m), and Z_m is the left linear module of
parameter 8^m. The program uses equivalent integral matrices, including
scalings of the x-block, as specified explicitly in its tester loop.
The schema-2 output records both tester indices and every checked row.
The expanded run completed at 2026-10-08T01:19:49+09:00 with the same
backend and exact field stated above.

The local, untracked output is
`data/extension-conjecture-proof/quantum-nine-tor-packet.json`.
The program asserts the expected invariants before writing this output.

These computations do not certify an eventual pattern by extrapolation.
The notes prove the all-degree Tor assertions and the obstruction
explicitly. This package does not construct an ambient looped simple or
refute the Extension Conjecture.
