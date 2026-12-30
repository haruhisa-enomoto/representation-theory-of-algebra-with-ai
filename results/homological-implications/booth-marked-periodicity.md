# Booth marked-periodicity certificate manifest

Date: 2026-09-27T16:15:03+09:00
Agent: /root/paper_candidates; source manifest integrated by /root
Status: fixed author-run certificate passed. No independent audit or
owner check was performed. This accompanies the complete agent proof in
[the full constructing proof](../../threads/homological-implications/notes/2026-09-27-161503-counterexample-to-marked-periodicity-recovery.md); the finite calculation alone does not assert the dg conclusion.

The maintained CAS is Singular4.2.1 (4212,64bit), Debian4.2.1-p3,
with Python3.12.11 used only for orchestration and JSON records.
Singular's exact local standard-basis algorithm over Q is suited to this
commutative Jacobian/Hessian computation. No custom finite-dimensional
algebra or module engine is used. Since the computed quotients have finite
length, the local polynomial calculation agrees with its formal completion.

Fixed polynomial:

    f=x^8+y^8+x^5*y^4+x^3*y^6.

The coefficient field is Q and variables are x,y, with Singular local order
`ds`. Matrices act on columns. The matrix factorization is

    φ=[[x,y],[-y^7,x^7+x^4*y^4+x^2*y^6]],
    ψ=[[x^7+x^4*y^4+x^2*y^6,-y],[y^7,x]].

Verified results:

- φψ=ψφ=fI₂.
- B=Q[[x,y]]/(f_x,f_y) has dimension49 and maximal-ideal thirteenth power0.
- x f_x+y f_y=8f+x^5y^4+x^3y^6.
- The cokernel of Hess(f):B²→B² has dimension72.
- Adjoining the vector(f,0) to its image lowers that cokernel dimension to71.
- The standard-basis normal form of(f,0) is
  (−x^3y^6/32,3x^4y^5/80), and hence is nonzero.

The checker reports ten successful checks. It replays only this fixed
calculation; there is no candidate search. Singular's local standard bases
are the computational evidence, while the accompanying proof independently
supplies a symbolic coefficient argument authored during construction. This
is not an independent-agent audit.

Program:
`experiments/homological-implications/verify_booth_marked_periodicity.py`

Local data (ignored by Git):
`data/homological-implications/booth-marked-periodicity/certificate.json`

From the repository root, generate the fixed certificate with:

```bash
uv run python experiments/homological-implications/verify_booth_marked_periodicity.py --write-certificate
```

Verify an existing certificate with:

```bash
uv run python experiments/homological-implications/verify_booth_marked_periodicity.py
```

Both generation and verification completed successfully in this session.

SHA256:

- Verifier:
  `bc6c1289f4d532c6ff6fa43bab17c86dfc4a888bdb6210c385f74793c8f4d685`
- Certificate:
  `792e043e52c2a40934f79312f151f5ccaea1d280207fc3a67b81e4ebf3ad49eb`
- Embedded Singular source:
  `306eb0e0c857ec78a973c1458e325129e1df2c9b09ee1366242c35faf017af16`
- Singular transcript:
  `cf7b3cef5d57625617fc72197cd156ab2f938cbea94553c198cf1c6a1657daa5`
- Complete constructing proof in this directory:
  `4ebf3cdfa34bbf9d5a4acd99d63e1f11a47b916af1cb5a7035164fccdf1b0b29`

The theoretical counterexample takes k=C and a transcendental t over Q,
g=(1+t x)f, and the MCM module defined by φ. The generic nonisomorphism of
Jacobian algebras and the marked dg comparison are established in the proof;
they are outside the finite computation's asserted scope.

The lead preserved the frozen mathematical argument without a proof recheck.
The source eligibility appendix identifies the current conjecture and later
primary sources screened.

## Citation snapshot

The local forward snapshot is
`data/homological-implications/booth-marked-periodicity/citations.json`.
Both providers resolve the intended article correctly: Semantic Scholar12,
OpenAlex9, merged13, complete pagination. Complete pagination is not exhaustive
literature coverage. Its exact query was:

```sh
uv run python tools/reference_citations.py arxiv:2003.05439v2 --json
```

The query uses the earlier article version's shared bibliographic identity;
the actual conjecture was read in current2003.05439v3.

Citation snapshot SHA256: `f5ca581a548892bb2d35b9b5a46ef287d5c10a8635e1fd1cb01383da499f39ce`.
