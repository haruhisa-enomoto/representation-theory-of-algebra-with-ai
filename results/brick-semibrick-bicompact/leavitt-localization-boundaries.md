# Finite checks for the Leavitt-localization boundary constructions

Date: 2026-10-10T19:16:15+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally, at the finite scope below

## Question and scope

Check the displayed finite Hom controllers over the three-arrow Kronecker
algebra and the finite algebra/resolution data for the 29-dimensional
quadratic Leavitt encoding. This is a deterministic verification of fixed
inputs, not a search for counterexamples or an indecomposable census.

The all-field and infinite-dimensional arguments are in the
[proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-10-191615-leavitt-categories-and-hom-controller-obstructions.md).
In particular, computation does not prove the absence of all finite or
endofinite localized modules, the closed-point obstruction to cocompactness,
or the general injective-dimension-two formula. Those have separate proofs.

## Reproduction

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_leavitt_localization_boundaries.py \
  --output data/brick-semibrick-bicompact/leavitt-localization-boundaries.json
```

Program:
`experiments/brick-semibrick-bicompact/verify_leavitt_localization_boundaries.py`.
Its SHA-256 at the recorded run was
`47bb589150feb3ab97cc2d19f6ef4c8b48e07dd45db9dd479bc007be3345db1b`.

Local, untracked output:
`data/brick-semibrick-bicompact/leavitt-localization-boundaries.json`.
The program records its own hash and the backend release in that output.

Backend: Python binding of the source-faithful QPA Rust port, `qpa-rust`
0.2.0. The binding preflight passed. All operations use exact coefficients,
separately over Q, F_2 and F_3. Modules are right modules; matrices act on
rows; products of paths are in traversal order. No random choices are used.

## Checked Kronecker data

The quiver has vertices u,v and arrows a,b,c:u->v, with no relations. Its
path algebra has dimension five. The program stores the four input modules'
dimension vectors and arrow matrices in the output. In the order

    M_c, M_rho, N_c, N_rho,

their dimensions are (1,2), (2,5), (2,1), (1,1), and the Hom matrix is

    [1 0 2 0]
    [0 1 3 2]
    [0 0 1 0]
    [0 0 0 1].

The Ext-one matrix is

    [2  3 1 0]
    [0  2 0 1]
    [8 21 2 3]
    [3  8 0 2].

Every displayed controller is a brick with self-Ext-one dimension two.
In particular the cross-Hom matrix for left controllers M_c,M_rho and
right controllers N_c,N_rho is

    [2 0]
    [3 2].

The program also constructs and checks the explicit epimorphism
M_rho->N_c, including its zero cokernel.

For each field it checks the modules of dimension (1,2) with

    a=(1,0), b=(0,1), c=(1,lambda),     lambda=0,1,2.

Their End dimensions are one and self-Ext-one dimensions are two.
Hom(M_c,P), Hom(M_rho,P), and Hom(P,N_rho) all vanish. The parameter
integers are reduced in the selected field, so the lambda=0 and lambda=2
inputs coincide over F_2. These are nine input instances, not nine asserted
distinct isomorphism classes. The proof note supplies the unrestricted
closed-point family, including higher-degree irreducibles over finite fields.

## Checked quadratic encoding

There are three vertices and five arrows t,x_1,x_2,y_1,y_2 between each
successive pair. The program builds the nine quadratic relations displayed
in the proof note directly in the path algebra and takes the QPA quotient.
Over all three tested fields:

- the quotient dimension is 29;
- the source simple's projective resolution has dimension vectors
  (1,5,16), (0,5,25), (0,0,9), 0;
- the three finite prefix modules of dimensions (m,2m,4m), m=1,2,3,
  satisfy all nine relations;
- these three modules have End dimension one and self-Ext-one dimensions
  2,5,10, respectively.

The last three values are only the measured sample values. They are not
asserted as a formula for arbitrary m. The prefix modules are not localized
objects, since their t maps are not surjective. Their construction checks
path conventions and the algebra presentation, not existence of a nonzero
finite-dimensional Leavitt module.

## Outcome

All assertions passed in the recorded run. The fixed computations support
rather than replace the constructing-agent proofs. No conjecture refutation
and no independent proof audit are claimed.
