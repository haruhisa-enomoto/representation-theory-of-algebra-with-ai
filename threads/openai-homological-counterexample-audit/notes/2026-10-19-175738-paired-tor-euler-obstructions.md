# Paired Tor groups with a persistent Euler class

Date: 2026-10-19T17:57:38.181511+09:00
Agent: /root

Status: `proved/agent` for the criterion and infinite-projective-dimension
consequences; `verified-computationally` for the stated rational Tor and
isomorphism calculations. This constructing-agent result is not independently
audited or owner-checked. It gives no finitistic-dimension bound.

## Criterion

Let Gamma be a finite-dimensional split basic algebra over a field, of finite
global dimension, with n simple modules. Let J be a finite Gamma-bimodule and
B=Gamma ⋉ J its split square-zero extension. Use finite right modules and row
dimension vectors. Let G be the Cartan matrix of Gamma, and let K have entries
K_ij=dim e_i J e_j. Set D=G^(-1)K, the matrix of the Euler action of
F=- tensor^L_Gamma J on dimension vectors.

Suppose M and R are finite Gamma-modules satisfying

```text
Tor_0(M,J) ~= R ~= Tor_1(M,J),
Tor_d(M,J) = 0 for d>=2,
dimvec(R) D^n != 0.
```

Then the inflation of M to B has infinite projective dimension.
The module isomorphisms in the first line are essential; equality of dimension
vectors alone is insufficient. No splitting or formality of F(M) is assumed.

To prove the assertion, put h=dimvec R. The increasing sequence of kernels of
right multiplication by D stabilizes by the n-th power. Therefore h D^n != 0
implies h D^r != 0 for every r>=0. The Euler class of F^r(R) is h D^r, so these
complexes are nonzero. Each is bounded, because Gamma has finite global
dimension. The two homology modules of F(M) give a truncation triangle

```text
R[1] -> F(M) -> R -> R[2].
```

Here [d] puts a module in homological degree d. Apply F^r to this triangle.
If F^(r+1)(M) were zero, the resulting triangle would identify the nonzero
bounded complex F^r(R) with its shift by two. This is impossible. Thus every
positive derived tensor power of M is nonzero.

The [reduced derived bar argument](2026-10-19-155003-derived-tensor-return-on-gamma208.md#why-persistent-derived-tensors-imply-infinite-pd)
for B=Gamma ⋉ J gives

```text
M tensor^L_B Gamma ~= direct_sum_(r>=0) F^r(M)[r].
```

Every F^r(M) has nonnegative homological degrees. Infinitely many nonzero
summands consequently give homology in arbitrarily large degrees; summands
with distinct r cannot cancel. This contradicts finite pd_B M and proves
the criterion.

For completeness, the matrix convention follows from a finite projective
Gamma-resolution. If X has Euler dimension row h_X, its alternating
projective multiplicities are h_X G^(-1). Tensoring the projectives with J
gives Euler row h_X G^(-1)K. Thus the operator is G^(-1)K, in this order.
The criterion detects persistence even when the Euler class of F(M) itself
is zero because its two homology classes cancel.

## The loop quotients

Use the audited A of dimension 336 over Q in its opposite presentation with
right modules. The base Gamma has dimension 80, global dimension four and
five simple modules. The source family is N_m from the PDF audit. For a
linear expression x in E,F,H,t,s and a subset L of {0,1,2,3}, form

```text
B(x,L) = A/(u_i x_i, v_i x_i : i in L).
```

Products use traversal order. These quotients preserve Gamma and remain
split square-zero extensions. The label `all-x` uses all four levels;
`partial-x-mask` uses the levels whose bits occur in the decimal mask.
For x=s+a t, x_i means s_i+a t_i.

For each of the following 23 labels, the verifier constructs the induced
Gamma-module structures on Tor_0(N_1,J) and Tor_1(N_1,J), checks an actual
isomorphism, and checks that Tor_2 through Tor_4 vanish. Higher degrees vanish
by global dimension four. Each Hom space between the two modules has dimension
one, and its computed basis map is an isomorphism. The table gives h=dimvec R
and the nonzero Euler row h D^5, so the criterion proves pd_B N_1=infinity.
Labels include repeated algebras and are not a count of isomorphism classes.

| Quotient label | Dimension | h | h D^5 |
| --- | ---: | --- | --- |
| all-E | 224 | [0, 1, 3, 3, 1] | ['0', '-32', '-96', '-96', '-32'] |
| all-F | 224 | [0, 1, 3, 3, 1] | ['0', '-32', '-96', '-96', '-32'] |
| all-H | 192 | [0, 0, 2, 3, 1] | ['0', '-672', '928', '1216', '160'] |
| all-t | 208 | [0, 1, 3, 3, 1] | ['0', '-32', '-96', '-96', '-32'] |
| all-s-3t | 168 | [0, 0, 0, 3, 1] | ['0', '-27808', '15520', '4800', '-1760'] |
| all-s-2t | 168 | [0, 0, 0, 3, 1] | ['0', '-27808', '15520', '4800', '-1760'] |
| all-s-1t | 168 | [0, 0, 0, 3, 1] | ['0', '-27808', '15520', '4800', '-1760'] |
| all-s+1t | 168 | [0, 0, 0, 3, 1] | ['0', '-27808', '15520', '4800', '-1760'] |
| all-s+2t | 168 | [0, 0, 0, 3, 1] | ['0', '-27808', '15520', '4800', '-1760'] |
| all-s+3t | 168 | [0, 0, 0, 3, 1] | ['0', '-27808', '15520', '4800', '-1760'] |
| partial-E-15 | 224 | [0, 1, 3, 3, 1] | ['0', '-32', '-96', '-96', '-32'] |
| partial-F-15 | 224 | [0, 1, 3, 3, 1] | ['0', '-32', '-96', '-96', '-32'] |
| partial-H-1 | 276 | [0, 4, 6, 4, 1] | ['0', '128', '192', '128', '32'] |
| partial-H-3 | 232 | [0, 1, 6, 4, 1] | ['0', '-160', '-672', '-160', '-32'] |
| partial-H-5 | 208 | [0, 0, 3, 4, 1] | ['0', '4704', '1440', '-5600', '-1568'] |
| partial-H-7 | 200 | [0, 0, 3, 4, 1] | ['0', '-576', '160', '-2944', '-1120'] |
| partial-H-11 | 208 | [0, 0, 2, 3, 1] | ['0', '224', '800', '-96', '-160'] |
| partial-H-13 | 200 | [0, 0, 2, 3, 1] | ['0', '-1216', '1984', '480', '-160'] |
| partial-H-15 | 192 | [0, 0, 2, 3, 1] | ['0', '-672', '928', '1216', '160'] |
| partial-t-1 | 276 | [0, 4, 6, 4, 1] | ['0', '128', '192', '128', '32'] |
| partial-t-3 | 232 | [0, 1, 6, 4, 1] | ['0', '-160', '-672', '-160', '-32'] |
| partial-t-7 | 212 | [0, 1, 3, 4, 1] | ['0', '32', '-64', '-1152', '-672'] |
| partial-t-15 | 208 | [0, 1, 3, 3, 1] | ['0', '-32', '-96', '-96', '-32'] |

The computation also verifies all Tor_d(N_0,J) vanish, and checks the Euler
operator's orientation against the actual Tor groups of R. It calibrates the
Tor-module construction against Tor_0(N_1,J_A) ~= N_0 ~= Tor_1(N_1,J_A) for
the original algebra. These checks supplement the earlier pd_B N_0=4 record;
they do not extend the conclusion to N_m with m>=2.

## Canonical implications

The [33-case all-level screen](2026-10-19-152252-simultaneous-loop-quotients.md)
had eleven passing labels. Ten are covered here; the remaining right-s case
already has an infinite-pd N_1 summand certificate. Every other all-level
case fails the necessary graded test for the original family. Therefore no
case in that complete 33-case screen carries the complete original family
as finite-pd witnesses.

The partial-level labels in the table also have certified N_1 obstructions.
Other partial-level cases, later N_m or subsequences, and different module
families remain open. In particular, this is not a proof that any listed
algebra has finite finitistic dimension. The best established counterexample
dimension remains 336, and the below-336 goal remains active.

The [computation manifest](../../../results/openai-homological-counterexample-audit/gamma336-loop-euler-obstructions.md)
gives the exact input, command and output. The criterion replaces the need
for explicit returning summands when a homology module already has a
persistent Euler class; it may also apply to other square-zero candidates.
