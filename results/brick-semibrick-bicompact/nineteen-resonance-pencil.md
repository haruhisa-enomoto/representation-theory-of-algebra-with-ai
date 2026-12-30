# Finite sanity checks for the nineteen-dimensional resonance pencil

Date: 2026-10-17T18:09:10+09:00
Agent: OpenAI coding assistant
Status: verified-computationally at the specified finite-field scope

## Mathematical question and scope

Check the displayed dimension-(9,6) modules and ordinary Hom formula in
[the constructing proof](../../threads/brick-semibrick-bicompact/notes/2026-10-17-180910-excess-kernel-resonance-in-the-nineteen-dimensional-family.md).
That note proves the relations, stability, faithfulness and infinite-semibrick
conclusion symbolically over every algebraically closed field when
h^2-h+1=0. These computations are finite sanity checks, not the source of
that arbitrary-characteristic conclusion.

There are six specified algebras, 34 modules and 214 ordered Hom spaces:

| Field | h | (u,v,ell) |
|---|---:|---|
| F3 | 2 | (0,0,0) |
| F3 | 2 | (1,2,1) |
| F7 | 3 | (0,0,0) |
| F7 | 3 | (2,4,1) |
| F7 | 5 | (0,0,0) |
| F7 | 5 | (2,4,1) |

For each case all prime-field values of lambda are used. No claim about
closed points over finite extensions is inferred from this list.

## Regeneration

```bash
uv run python experiments/brick-semibrick-bicompact/verify_nineteen_resonance_pencil.py
```

Program: `experiments/brick-semibrick-bicompact/verify_nineteen_resonance_pencil.py`.
Output: `data/brick-semibrick-bicompact/nineteen-resonance-pencil.json`.
Engine: qpa-rust 0.2.1; recorded Python 3.12.11. The output reads the installed
engine version at runtime. No randomness, retries, search or scratch input
is used. No project dependencies are changed.

## Encoding

Right modules over the opposite algebra, row actions, traversal-order paths.
The source has loop y with y^6=0; the old vertex has x,w,z with all pairwise
products zero. There is an arrow a:s->r with relations

    y a x=a w+y^3a+u*y^4a+v*y^5a,
    y a w=a z+(h-1)*y^4a+(ell-u)*y^5a,
    y a z=-h*y^5a.

Every algebra has dimension 19 and projective dimensions (6,9),(0,4).
The source module is C6+C3, of dimension nine. The old module has basis
e1,...,e5,f. The program and JSON give all loop and arrow matrices explicitly.

Writing A=(1-h)*ell-u, the checked formula is

    dim Hom(X_lambda,X_mu) = 1 if lambda(lambda-A)^2=mu(mu-A)^2,
                            0 otherwise.

All 214 dimensions agree with this formula, and every diagonal dimension
is one. Equal cubic values at different parameters are permitted: they
represent isomorphic modules, not distinct semibrick members.

## Evidence boundary

The JSON records field parameters, all action matrices, cubic invariants,
and complete Hom tables, with `all_checks_passed: true`.
The all-characteristic stability proof uses bounds for B-spans of every
line and plane in the kernel subspace, not finite submodule enumeration.
The resulting infinite stable semibrick consists of parameters with distinct
cubic values over the algebraically closed field.

This excludes the resonant models from E-finite or U counterexamples.
It is not a refutation of an authorized conjecture. Computational and
structural checks are not independent proof audits.
