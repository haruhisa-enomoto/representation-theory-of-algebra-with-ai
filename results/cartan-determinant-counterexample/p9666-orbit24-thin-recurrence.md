# P9666 orbit 24 thin-module recurrence

Date: 2026-07-30T12:29:31+09:00

Agent: codex

Status: verified-computationally over `GF(2)`.

## Question and scope

The computation checks every filtered completion of homogeneous orbit 24 in
`D36-S042-(2,4)-P9666`. The orbit has `2^43` raw tail assignments. Exact
flatness leaves a 22-parameter family of `2^22=4,194,304` presentations.

## Conventions and encoding

The algebras are split basic over `GF(2)` with arrows `(2,4)`, right modules,
and left-to-right path multiplication. The fixed module `M` has dimension
vector `(2,2)` and arrow matrices

```text
x0=[[0,1],[0,1]],  x1=[[1,0],[0,0]],  y0=[[0,1],[0,0]],
y1=y2=y3=0.
```

All paths of length four act as zero on `M`, so filtered relation tails do not
alter the declared module.

## Implementation

- Program:
  `experiments/cartan-determinant-counterexample/p9666-orbit24-thin-recurrence/verify.py`
- Backend: CPython 3.12.11 and the `qpa` Python binding to the source-faithful
  Rust QPA port, package version 0.1.0.
- Exact command:

  ```text
  uv run python \
    experiments/cartan-determinant-counterexample/\
  p9666-orbit24-thin-recurrence/verify.py
  ```

- The computation is deterministic. All work limits are completion-safe and a
  limit miss cannot produce a closure.

## Output

- Ignored machine-readable certificate:
  `data/cartan-determinant-counterexample/p9666-orbit24-thin-recurrence/certificate.json`
- The completed run recorded `201.861` verification seconds.
- Decisive invariants: quotient dimension 36; projective-cover dimension
  `(8,9)`; `dim M=(2,2)`; `dim Omega(M)=(6,7)`; `End(M)=GF(2)`.

## Result

Put

```text
p=z7+z9+z11*z16+z13*z18.
```

The two exact Boolean charts `p=0` and `p=1` contain `2^21` tails each. Exact
symbolic Hom bases give

```text
p=0: dim Hom(M,Omega(M))=3, dim Hom(Omega(M),M)=2,
     composition pairing = [[0,0],[0,0],[0,1]];

p=1: dim Hom(M,Omega(M))=2, dim Hom(Omega(M),M)=2,
     composition pairing = [[0,0],[0,1]].
```

Thus the composition pairing has a literal unit on both complete charts, so
`M` is a direct summand of `Omega(M)` for every flat completion. Four
source-faithful QPA oracle fibers reproduce the two Hom-dimension patterns
and pairing rank one.

Consequently every flat algebra in homogeneous orbit 24 has infinite global
dimension. Every raw tail assignment is therefore either outside the profile
or defines an algebra of infinite global dimension.

## Canonical implications

Claim 56 expands from thirteen to fourteen exact P9666 recurrence-closed
homogeneous orbits, leaving 61 outside the current certificates. The hunter
now recognizes orbit 24 from its exact homogeneous fingerprint before
constructing ideal templates or enumerating its `2^43` raw tail cube.
